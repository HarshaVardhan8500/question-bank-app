import os, random, secrets, sqlite3, time
from functools import wraps
from flask import Flask, g, request, session, redirect, url_for, render_template as page, flash, abort
from werkzeug.security import generate_password_hash as hashpw, check_password_hash

app = Flask(__name__)
DB = os.environ.get("QBANK_DB", os.path.join(app.root_path, "qbank.db"))
LEVELS = ["Easy", "Medium", "Hard"]

def key():
    """Random secret key, created once and kept beside the app."""
    path = os.path.join(app.root_path, "secret.key")
    if not os.path.exists(path):
        with open(path, "w") as f: f.write(secrets.token_hex(32))
    with open(path) as f: return f.read()
app.secret_key = key()
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db

@app.teardown_appcontext
def close(_):
    if "db" in g: g.db.close()

def q(sql, *a): return db().execute(sql, a).fetchall()       # ? placeholders block SQL injection
def one(sql, *a): return db().execute(sql, a).fetchone()
def run(sql, *a):
    cur = db().execute(sql, a); db().commit(); return cur.lastrowid

@app.before_request
def csrf():
    session.setdefault("csrf", secrets.token_hex(16))
    if request.method == "POST" and request.form.get("csrf") != session["csrf"]: abort(400)

def role(*roles):
    def deco(f):
        @wraps(f)
        def wrapper(*a, **k):
            if "uid" not in session: return redirect(url_for("login"))
            if session["role"] not in roles: abort(403)
            return f(*a, **k)
        return wrapper
    return deco

@app.route("/login", methods=["GET", "POST"])
@app.route("/register", methods=["GET", "POST"], endpoint="register")
def login():
    reg = request.path == "/register"
    if request.method == "POST":
        name, pw = request.form["username"].strip().lower(), request.form["password"]
        if reg:
            if len(name) < 3 or len(pw) < 6: flash("Username needs 3+ characters, password 6+.")
            elif one("SELECT 1 FROM users WHERE username=?", name): flash("Username already taken.")
            else:
                run("INSERT INTO users(username,password,role) VALUES(?,?,'student')", name, hashpw(pw))
                flash("Account created. Please log in."); return redirect(url_for("login"))
        else:
            u = one("SELECT * FROM users WHERE username=?", name)
            if u and check_password_hash(u["password"], pw):
                session.clear(); session.update(uid=u["id"], role=u["role"], name=name)
                return redirect(url_for("home"))
            flash("Wrong username or password.")
    return page("login.html", reg=reg)

@app.post("/logout")
def logout():
    session.clear(); return redirect(url_for("login"))

def units():
    return q("SELECT u.id,u.number,s.id sid,s.name FROM units u JOIN subjects s ON s.id=u.subject_id ORDER BY s.name,u.number")

@app.route("/")
@role("admin", "student")
def home():
    if session["role"] == "student":
        return page("student.html", subjects=q("SELECT * FROM subjects ORDER BY name"),
                    units=[dict(u) for u in units()], levels=LEVELS)
    count = lambda t: one(f"SELECT COUNT(*) FROM {t}")[0]   # table names are fixed below
    stats = {"Questions": count("questions"), "Subjects": count("subjects"),
             "Students": count("users WHERE role='student'"),
             "Quizzes": count("quiz_attempts WHERE submitted IS NOT NULL")}
    by_subject = q("SELECT s.name, COUNT(x.id) v FROM subjects s LEFT JOIN units u ON u.subject_id=s.id LEFT JOIN questions x ON x.unit_id=u.id GROUP BY s.id")
    perf = q("SELECT subject name, ROUND(AVG(percent),1) v FROM quiz_attempts WHERE submitted IS NOT NULL GROUP BY subject")
    return page("admin.html", stats=stats, recent=attempts(limit=5),
                by_subject=[list(r) for r in by_subject], perf=[list(r) for r in perf])

def attempts(uid=None, limit=-1):
    return q("SELECT a.*,u.username FROM quiz_attempts a JOIN users u ON u.id=a.user_id WHERE submitted IS NOT NULL AND (? IS NULL OR u.id=?) ORDER BY a.id DESC LIMIT ?", uid, uid, limit)

@app.route("/history")
@role("admin", "student")
def history():
    return page("history.html", rows=attempts(None if session["role"] == "admin" else session["uid"]))

@app.route("/students")
@role("admin")
def students():
    return page("students.html", rows=q("SELECT u.username,COUNT(a.id) n,ROUND(AVG(a.percent),1) avg,MAX(a.percent) best FROM users u LEFT JOIN quiz_attempts a ON a.user_id=u.id AND a.submitted IS NOT NULL WHERE u.role='student' GROUP BY u.id"))

@app.route("/questions")
@role("admin")
def questions():
    f = {k: request.args.get(k, "") for k in ("search", "subject", "unit", "level")}
    rows = q("""SELECT x.*,s.name,u.number FROM questions x JOIN units u ON u.id=x.unit_id JOIN subjects s ON s.id=u.subject_id
      WHERE x.text LIKE ? AND (?='' OR s.id=?) AND (?='' OR u.number=?) AND (?='' OR x.level=?) ORDER BY x.id DESC""",
      f"%{f['search']}%", f["subject"], f["subject"], f["unit"], f["unit"], f["level"], f["level"])
    return page("questions.html", rows=rows, f=f, levels=LEVELS, subjects=q("SELECT * FROM subjects"))

@app.route("/questions/<int:qid>", methods=["GET", "POST"])   # 0 = new question
@role("admin")
def question(qid):
    row = one("SELECT * FROM questions WHERE id=?", qid)
    if qid and not row: abort(404)
    if request.method == "POST":
        fields = ["unit_id", "text", "a", "b", "c", "d", "answer", "level", "explanation"]
        v = {k: request.form.get(k, "").strip() for k in fields}
        if (all(v[k] for k in fields[:-1]) and v["answer"] in ("a","b","c","d") and v["level"] in LEVELS
                and one("SELECT 1 FROM units WHERE id=?", v["unit_id"])):
            if qid: run(f"UPDATE questions SET {','.join(k+'=?' for k in fields)} WHERE id=?", *v.values(), qid)
            else: run(f"INSERT INTO questions({','.join(fields)}) VALUES({','.join('?'*9)})", *v.values())
            flash("Question saved."); return redirect(url_for("questions"))
        flash("Fill in every field except the explanation."); row = v
    return page("question.html", r=row or {}, units=units(), levels=LEVELS)

@app.post("/delete/<kind>/<int:i>")
@role("admin")
def delete(kind, i):
    if kind not in ("questions", "subjects", "units"): abort(404)
    run(f"DELETE FROM {kind} WHERE id=?", i); flash("Deleted.")
    return redirect(url_for("questions" if kind == "questions" else "manage"))

@app.route("/manage", methods=["GET", "POST"])
@role("admin")
def manage():
    if request.method == "POST":
        f = request.form
        try:
            if f["what"] == "subject" and f["name"].strip():
                run("INSERT INTO subjects(name) VALUES(?)", f["name"].strip())
            elif f["what"] == "rename" and f["name"].strip():
                run("UPDATE subjects SET name=? WHERE id=?", f["name"].strip(), f["id"])
            elif f["what"] == "unit" and int(f["number"]) > 0:
                run("INSERT INTO units(subject_id,number) VALUES(?,?)", f["id"], int(f["number"]))
            elif f["what"] == "pass" and 0 <= int(f["value"]) <= 100:
                run("UPDATE settings SET pass_percent=?", int(f["value"]))
            elif f["what"] == "time" and 10 <= int(f["value"]) <= 600:
                run("UPDATE settings SET seconds=?", int(f["value"]))
            else: raise ValueError
            flash("Saved.")
        except (ValueError, sqlite3.IntegrityError): flash("Invalid or duplicate value.")
        return redirect(url_for("manage"))
    return page("manage.html", subjects=q("SELECT * FROM subjects"), units=units(), seconds=one("SELECT seconds FROM settings")[0],
                passing=one("SELECT pass_percent FROM settings")[0])

@app.post("/quiz")
@role("student")
def generate():
    f = request.form
    n, level = f.get("count", 0, type=int), f.get("level", "")
    unit = one("SELECT u.*,s.name FROM units u JOIN subjects s ON s.id=u.subject_id WHERE u.id=?", f.get("unit"))
    if not unit or n < 1 or level not in LEVELS + ["Any"]:
        flash("Choose a subject, unit, difficulty and number."); return redirect(url_for("home"))
    # Questions this student has seen least come first; ties are random.
    rows = q("""SELECT * FROM questions x WHERE unit_id=? AND (?='Any' OR level=?) ORDER BY
      (SELECT COUNT(*) FROM quiz_questions z JOIN quiz_attempts a ON a.id=z.attempt_id WHERE z.question_id=x.id AND a.user_id=?), RANDOM()""",
      unit["id"], level, level, session["uid"])
    if len(rows) < n:
        flash(f"Only {len(rows)} matching questions are available. Choose fewer or change difficulty."); return redirect(url_for("home"))
    aid = run("INSERT INTO quiz_attempts(user_id,subject,unit,level,total,started,seconds) VALUES(?,?,?,?,?,?,(SELECT seconds FROM settings))",
              session["uid"], unit["name"], unit["number"], level, n, time.time())
    for r in random.sample(rows[:n], n):   # keep a copy so later edits don't change old results
        run("INSERT INTO quiz_questions(attempt_id,question_id,text,a,b,c,d,answer,explanation) VALUES(?,?,?,?,?,?,?,?,?)",
            aid, r["id"], r["text"], r["a"], r["b"], r["c"], r["d"], r["answer"], r["explanation"])
    return redirect(url_for("quiz", aid=aid))

def mine(aid):
    a = one("SELECT * FROM quiz_attempts WHERE id=?", aid)
    if not a: abort(404)
    if session["role"] != "admin" and a["user_id"] != session["uid"]: abort(403)
    return a

@app.route("/quiz/<int:aid>", methods=["GET", "POST"])
@role("student")
def quiz(aid):
    a = mine(aid)
    if a["submitted"]: return redirect(url_for("result", aid=aid))
    rows = q("SELECT id,text,a,b,c,d,answer FROM quiz_questions WHERE attempt_id=? ORDER BY id", aid)
    left = a["total"] * a["seconds"] - (time.time() - a["started"])   # 1 minute per question
    if request.method == "POST":
        right = skipped = 0
        for r in rows:
            sel = request.form.get(f"q{r['id']}")
            if left < -10 or sel not in ("a","b","c","d"): sel = None   # too late or blank
            right += sel == r["answer"]; skipped += sel is None
            db().execute("INSERT INTO student_answers VALUES(?,?,?)", (r["id"], sel, sel == r["answer"]))
        pct = round(100 * right / a["total"], 2)
        passed = pct >= one("SELECT pass_percent FROM settings")[0]
        run("UPDATE quiz_attempts SET submitted=?,correct=?,skipped=?,percent=?,passed=? WHERE id=?",
            min(time.time(), a["started"] + a["total"] * a["seconds"]), right, skipped, pct, passed, aid)
        return redirect(url_for("result", aid=aid))
    safe = [{k: r[k] for k in ("id","text","a","b","c","d")} for r in rows]   # no answers sent
    return page("quiz.html", aid=aid, rows=safe, left=max(0, int(left)))

@app.route("/result/<int:aid>")
@role("admin", "student")
def result(aid):
    a = mine(aid)
    if not a["submitted"]: abort(403)
    rows = q("SELECT z.*,s.selected FROM quiz_questions z JOIN student_answers s ON s.quiz_question_id=z.id WHERE attempt_id=? ORDER BY z.id", aid)
    return page("result.html", a=a, rows=rows)

if __name__ == "__main__":
    if not os.path.exists(DB):
        import init_db; init_db.create(DB)
    app.run()
