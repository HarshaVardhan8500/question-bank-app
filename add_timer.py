import glob, os, re, shutil, sqlite3
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def edit(name, old, new):
    s = open(name, encoding="utf-8").read()
    if new in s: return
    if old not in s: raise SystemExit(f"Could not update {name}. Send a screenshot.")
    open(name, "w", encoding="utf-8").write(s.replace(old, new, 1))

shutil.copy("app.py", "app_backup.py") if not os.path.exists("app_backup.py") else None
s = open("app.py", encoding="utf-8").read()
s = re.sub(r'a\["total"\] \* \d+', 'a["total"] * a["seconds"]', s)
open("app.py", "w", encoding="utf-8").write(s)
edit("app.py", "total,started) VALUES(?,?,?,?,?,?)", "total,started,seconds) VALUES(?,?,?,?,?,?,(SELECT seconds FROM settings))")
edit("app.py", "            else: raise ValueError", '''            elif f["what"] == "time" and 10 <= int(f["value"]) <= 600:
                run("UPDATE settings SET seconds=?", int(f["value"]))
            else: raise ValueError''')
edit("app.py", 'units=units(),\n                passing=', 'units=units(), seconds=one("SELECT seconds FROM settings")[0],\n                passing=')
edit("templates/manage.html", '<h1 class="h4">Subjects and settings</h1>', '''<h1 class="h4">Subjects and settings</h1>
<form method="post" class="input-group mb-3">{{token()}}<input type="hidden" name="what" value="time"><span class="input-group-text">Seconds per question</span><input class="form-control" type="number" name="value" min="10" max="600" value="{{seconds}}" required><button class="btn btn-primary">Save</button></form>''')
edit("schema.sql", "CREATE TABLE settings(pass_percent INT);", "CREATE TABLE settings(pass_percent INT, seconds INT DEFAULT 60);")
edit("schema.sql", "percent REAL, passed INT);", "percent REAL, passed INT, seconds INT DEFAULT 60);")
edit("init_db.py", "INSERT INTO settings VALUES(40)", "INSERT INTO settings(pass_percent) VALUES(40)")
if os.path.exists("qbank.db"):
    db = sqlite3.connect("qbank.db")
    for table in ("settings", "quiz_attempts"):
        if "seconds" not in [c[1] for c in db.execute(f"PRAGMA table_info({table})")]:
            db.execute(f"ALTER TABLE {table} ADD COLUMN seconds INT DEFAULT 60")
    db.commit()
print("TIMER ADDED")
