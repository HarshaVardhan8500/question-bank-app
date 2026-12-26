import os, re, sqlite3, tempfile, unittest
os.environ["QBANK_DB"] = path = os.path.join(tempfile.mkdtemp(), "t.db")
import init_db; init_db.create(path)
from app import app

def sql(s): 
    c = sqlite3.connect(path); r = c.execute(s).fetchall(); c.close(); return r

def client(user=None, pw=None):
    c = app.test_client(); c.get("/login")
    def post(url, **data):
        with c.session_transaction() as s: data["csrf"] = s["csrf"]
        return c.post(url, data=data, follow_redirects=True)
    if user: post("/login", username=user, password=pw); c.get("/login")
    return c, post

class Tests(unittest.TestCase):
    def test_accounts_and_roles(self):
        c, post = client()
        post("/register", username="ravi", password="secret1")
        post("/login", username="ravi", password="secret1")
        self.assertEqual(c.get("/").status_code, 200)
        self.assertEqual(c.get("/questions").status_code, 403)
        self.assertNotIn("secret1", sql("SELECT password FROM users WHERE username='ravi'")[0][0])

    def test_admin_crud_and_pages(self):
        c, post = client("admin", "Admin@123")
        d = dict(unit_id=2, text="Zebra?", a="1", b="2", c="3", d="4", answer="a", level="Easy")
        post("/questions/0", **{**d, "a": ""})
        self.assertFalse(sql("SELECT 1 FROM questions WHERE text='Zebra?'"))
        post("/questions/0", **d)
        i = sql("SELECT id FROM questions WHERE text='Zebra?'")[0][0]
        post(f"/questions/{i}", **{**d, "text": "Yak?"})
        self.assertIn(b"Yak?", c.get("/questions?search=Yak&level=Easy&unit=2").data)
        post(f"/delete/questions/{i}")
        self.assertFalse(sql("SELECT 1 FROM questions WHERE text='Yak?'"))
        post("/manage", what="subject", name="Networks")
        for url in ["/", "/manage", "/students", "/history", "/questions/0", "/questions/1"]:
            self.assertEqual(c.get(url).status_code, 200, url)

    def test_quiz_flow(self):
        c, post = client("student", "Student@123")
        self.assertIn(b"Only 10", post("/quiz", unit=1, level="Any", count=11).data)
        seen = []
        for _ in range(2):
            page = post("/quiz", unit=1, level="Any", count=5).data
            self.assertNotIn(b"Correct answer", page)
            aid = sql("SELECT MAX(id) FROM quiz_attempts")[0][0]
            rows = sql(f"SELECT id,answer,question_id FROM quiz_questions WHERE attempt_id={aid}")
            seen.append({r[2] for r in rows})
            res = post(f"/quiz/{aid}", **{f"q{r[0]}": r[1] for r in rows[:4]})
            self.assertIn(b"Percentage: 80.0%", res.data)
            self.assertIn(b"Unanswered: 1", res.data)
        self.assertEqual(len(seen[0] | seen[1]), 10)
        self.assertIn(b"80.0%", c.get("/history").data)
        # expired timer: answers are not counted
        post("/quiz", unit=1, level="Any", count=2)
        aid = sql("SELECT MAX(id) FROM quiz_attempts")[0][0]
        c2 = sqlite3.connect(path); c2.execute("UPDATE quiz_attempts SET started=started-999 WHERE id=?", (aid,)); c2.commit(); c2.close()
        r = sql(f"SELECT id,answer FROM quiz_questions WHERE attempt_id={aid}")
        self.assertIn(b"Correct: 0", post(f"/quiz/{aid}", **{f"q{i}": a for i, a in r}).data)

if __name__ == "__main__": unittest.main(verbosity=2)
