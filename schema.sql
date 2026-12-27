CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT CHECK(role IN('admin','student')));
CREATE TABLE subjects(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE units(id INTEGER PRIMARY KEY, subject_id INT NOT NULL REFERENCES subjects ON DELETE CASCADE, number INT CHECK(number>0), UNIQUE(subject_id,number));
CREATE TABLE questions(id INTEGER PRIMARY KEY AUTOINCREMENT, unit_id INT NOT NULL REFERENCES units ON DELETE CASCADE, text TEXT NOT NULL, a TEXT NOT NULL, b TEXT NOT NULL, c TEXT NOT NULL, d TEXT NOT NULL, answer TEXT CHECK(answer IN('a','b','c','d')), level TEXT CHECK(level IN('Easy','Medium','Hard')), explanation TEXT);
CREATE TABLE quiz_attempts(id INTEGER PRIMARY KEY, user_id INT NOT NULL REFERENCES users, subject TEXT, unit INT, level TEXT, total INT, started REAL, submitted REAL, correct INT, skipped INT, percent REAL, passed INT, seconds INT DEFAULT 60);
CREATE TABLE quiz_questions(id INTEGER PRIMARY KEY, attempt_id INT NOT NULL REFERENCES quiz_attempts, question_id INT REFERENCES questions ON DELETE SET NULL, text TEXT, a TEXT, b TEXT, c TEXT, d TEXT, answer TEXT, explanation TEXT, UNIQUE(attempt_id,question_id));
CREATE TABLE student_answers(quiz_question_id INTEGER PRIMARY KEY REFERENCES quiz_questions, selected TEXT, is_correct INT);
CREATE TABLE settings(pass_percent INT, seconds INT DEFAULT 60);
