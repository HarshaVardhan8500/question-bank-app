import os, random, sqlite3
from werkzeug.security import generate_password_hash as h

# Format: question|correct|wrong|wrong|wrong|level (E, M, H)
DATA = {
"Java Programming": """Which component runs Java bytecode?|JVM|JDK compiler|Javadoc|JAR|E
Which keyword creates an object?|new|class|this|make|E
Default value of an int field?|0|null|1|undefined|E
Which is not a primitive type?|String|int|char|boolean|E
Which keyword inherits a class?|extends|implements|inherits|super|M
Which method is the program entry point?|main|start|init|run|E
What does final on a variable mean?|It cannot be reassigned|It is static|It is private|It is deleted early|M
Which compares String contents?|equals()|==|=|same()|M
Same method name with different parameters is|Overloading|Overriding|Hiding|Casting|M
Which can a class NOT do?|Extend two classes|Implement two interfaces|Have two constructors|Be abstract|H""",
"Python Programming": """Which keyword defines a function?|def|func|function|lambda only|E
Which type is immutable?|tuple|list|dict|set|E
What is len([1,2,3])?|3|2|4|6|E
Comment symbol in Python?|#|//|--|;|E
Result of 7 // 2?|3|3.5|4|1|M
Which creates a dictionary?|{'a': 1}|['a', 1]|('a', 1)|{'a', 1}|E
What does range(3) yield?|0, 1, 2|1, 2, 3|0, 1, 2, 3|3 only|M
Which handles exceptions?|try/except|do/catch|try/catch|if/error|M
What is self in a method?|The current instance|The class module|A keyword for static data|The parent class|M
A mutable default argument is created|Once, at definition|On every call|At import of caller|Never|H""",
"DBMS": """Which key uniquely identifies a row?|Primary key|Foreign key|Index name|View|E
SQL command to read data?|SELECT|UPDATE|INSERT|GRANT|E
A foreign key refers to|A key in another or the same table|A file path|Any text column|A trigger|E
Which removes a table definition?|DROP|DELETE|TRUNCATE|REMOVE|M
The A in ACID is|Atomicity|Availability|Accuracy|Access|E
1NF requires|Atomic values|No transitive dependency|No foreign keys|One table only|M
2NF removes|Partial dependencies|Transitive dependencies|All joins|Null values|M
Which filters grouped rows?|HAVING|WHERE|ORDER BY|DISTINCT|M
Which join keeps all left rows?|LEFT OUTER JOIN|INNER JOIN|CROSS JOIN|SELF JOIN only|M
BCNF requires every determinant to be a|Superkey|Foreign key|Non-prime attribute|Index|H""",
}

def create(path):
    db = sqlite3.connect(path)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")) as f:
        db.executescript(f.read())
    db.execute("INSERT INTO settings(pass_percent) VALUES(40)")
    for name, pw, role in [("admin","Admin@123","admin"), ("student","Student@123","student")]:
        db.execute("INSERT INTO users(username,password,role) VALUES(?,?,?)", (name, h(pw), role))
    for subject, block in DATA.items():
        sid = db.execute("INSERT INTO subjects(name) VALUES(?)", (subject,)).lastrowid
        ids = [db.execute("INSERT INTO units(subject_id,number) VALUES(?,?)", (sid, n)).lastrowid for n in (1,2,3)]
        for line in block.split("\n"):
            text, *opts, lv = line.split("|")
            right = opts[0]; random.shuffle(opts)
            db.execute("INSERT INTO questions(unit_id,text,a,b,c,d,answer,level,explanation) VALUES(?,?,?,?,?,?,?,?,?)",
              (ids[0], text, *opts, "abcd"[opts.index(right)], {"E":"Easy","M":"Medium","H":"Hard"}[lv], f"Correct answer: {right}."))
    db.commit(); db.close()
