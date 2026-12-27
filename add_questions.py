import os, random, sqlite3
# Format: question|correct answer|wrong|wrong|wrong
D = {}
D["Java Programming","Easy"] = """Java source files use which extension?|.java|.class|.jar|.js
Which command compiles Java code?|javac|java|javadoc|jar
Which type stores true or false?|boolean|int|char|String
Which keyword declares a class?|class|Class|struct|define
Index of the first array element?|0|1|-1|2
Which statement prints a line?|System.out.println()|print.line()|echo()|printf.out()
Which symbol ends a statement?|;|:|.|,
Which starts a single-line comment?|//|#|--|<!--
Which type stores a single character?|char|String|byte|text
Which loop always runs at least once?|do-while|while|for|for-each
Which keyword exits a loop?|break|stop|exit|continue
Which gives the length of array a?|a.length|a.length()|a.size()|len(a)
Which keyword returns a value from a method?|return|yield back|send|give
Which keyword means a method returns nothing?|void|null|empty|none
Which operator gives the remainder?|%|/|*|^
Which package is imported automatically?|java.lang|java.util|java.io|java.net
Which is a valid variable name?|total_1|1total|class|my-total
Which keyword refers to the current object?|this|self|me|super
Which block handles an exception?|catch|final|throws|error
Which is a decimal number type?|double|int|long|short"""
D["Java Programming","Medium"] = """Which collection rejects duplicate elements?|HashSet|ArrayList|LinkedList|Vector
Which class is mutable?|StringBuilder|String|Integer|Double
Which keyword implements an interface?|implements|extends|inherits|uses
A static method belongs to the|Class|Object|Package only|Constructor
Which stores key and value pairs?|HashMap|ArrayList|TreeSet|Stack
Method overriding is resolved at|Runtime|Compile time|Load time only|Link time
Private members are visible|Only inside their class|In the whole package|In subclasses|Everywhere
Which is a checked exception?|IOException|NullPointerException|ArithmeticException|ClassCastException
Which block normally runs after try, error or not?|finally|catch|else|throws
A constructor's name must match the|Class name|File path|Package name|First method
Which keyword calls a parent constructor?|super|this|parent|base
An abstract class|Cannot be instantiated|Has no methods|Has no fields|Cannot be extended
Which method starts a new thread?|start()|run()|init()|execute()
Converting int to Integer automatically is|Autoboxing|Casting down|Unboxing|Serialization
Which interface allows use in for-each?|Iterable|Comparable|Runnable|Cloneable
Value of 5 / 2 with int operands?|2|2.5|3|1
Which keyword throws an exception explicitly?|throw|throws|catch|raise
Which keeps elements in insertion order?|ArrayList|HashSet|HashMap|TreeSet
A final method cannot be|Overridden|Called|Overloaded|Inherited
Which reclaims unused objects?|Garbage collector|Compiler|Class loader|Debugger"""
D["Java Programming","Hard"] = """What does volatile guarantee?|Visibility of writes across threads|Atomicity of all operations|Mutual exclusion|Faster loops
Equal objects must have|The same hashCode|The same reference|Different hashCodes|The same toString
Which HashMap operation averages O(1)?|get|Sorting keys|containsValue|Iterating all entries
Generic type information at runtime is mostly|Erased|Duplicated|Encrypted|Stored per object
Which is not thread safe?|ArrayList|Vector|Hashtable|ConcurrentHashMap
wait() must be called while holding the|Object's monitor|Class loader|Thread pool|File lock
Which interface returns a result from a task?|Callable|Runnable|Cloneable|Serializable
A deadlock occurs when threads|Wait on each other's locks forever|Finish together|Share no data|Run on one core
A transient field is|Skipped by serialization|Constant|Shared by all objects|Thread local
Which member type can a top-level class not be?|private|public|abstract|final
Stream intermediate operations are|Lazy|Eager|Parallel by default|Terminal
Which exception can a fail-fast iterator throw?|ConcurrentModificationException|IOException|InterruptedException|CloneNotSupportedException
Default method bodies in interfaces arrived in|Java 8|Java 5|Java 6|Java 7
Static nested classes can be created|Without an outer instance|Only by the JVM|Only inside main|Only once
Which area stores objects?|Heap|Stack|Program counter|Register
try-with-resources needs resources to implement|AutoCloseable|Runnable|Comparable|Iterable
TreeMap keeps keys|Sorted|In insertion order|Unordered|Reversed by default
Which is evaluated first when a class loads?|Static initializer|Constructor|Instance block|main body
new String("a") == "a" gives|false|true|A compile error|An exception
Which gives atomic increment?|AtomicInteger|volatile int|Integer|final int"""
D["Python Programming","Easy"] = """Python files use which extension?|.py|.pt|.python|.p
Which function shows output?|print()|echo()|show()|write()
Which function reads user input?|input()|read()|scan()|get()
Type of 3.5?|float|int|str|complex only
Which creates a list?|[1, 2]|(1, 2)|{1, 2}|<1, 2>
Which is the power operator?|**|^|//|%
Which keyword starts a condition?|if|when|cond|case only
Which keyword loops over items?|for|loop|each|repeat
Result of "ab" + "c"?|abc|ab c|c ab|An error
Which value means nothing?|None|null|nil|void
Which adds an item to a list?|append()|add()|push()|insert_end()
What defines a code block?|Indentation|Braces|Semicolons|begin and end
Which loads a module?|import|include|using|require
Which is a boolean value?|True|true|TRUE|yes
Which converts "5" to a number?|int("5")|num("5")|"5".int|cast("5")
Result of 10 / 4?|2.5|2|3|2.0
Which creates a class?|class|def|object|struct
Which keyword exits a loop?|break|pass|skip|end
Index of the last item in a list?|-1|0|len|last
Which creates an empty set?|set()|{}|[]|()"""
D["Python Programming","Medium"] = """What does [0,1,2,3][1:3] give?|[1, 2]|[1, 2, 3]|[0, 1, 2]|[2, 3]
Which builds a list of squares?|[x*x for x in n]|{x*x in n}|(for x*x in n)|list x*x n
What does *args collect?|Extra positional arguments|Keyword arguments|Return values|Global names
What does **kwargs collect?|Extra keyword arguments|Positional arguments|Local variables|Modules
Which is the class initializer?|__init__|__str__|__main__|__start__
dict.get() on a missing key returns by default|None|0|An error|False
What does enumerate() provide?|Index and item pairs|Only indexes|Sorted items|Unique items
Which opens a file and closes it automatically?|with open(f) as x|open(f) only|using f|file(f).auto
A lambda body is|A single expression|Many statements|A class|A loop block
What does zip() do?|Pairs items from iterables|Compresses files|Sorts lists|Removes duplicates
Which keyword raises an exception?|raise|throw|except|error
Which block always runs?|finally|else|except|then
Which removes duplicates from a list?|set()|tuple()|sorted()|list()
What does "a,b".split(",") return?|['a', 'b']|('a', 'b')|"ab"|['a,b']
Which tests identity?|is|==|=|in
Which changes a global inside a function?|global|extern|public|static
What does list.sort() return?|None|A new list|The same list|True
Which creates a generator?|yield|return all|emit|async only
Which keyword does nothing?|pass|skip|none|void
Which installs packages?|pip|npm|apt-python|gem"""
D["Python Programming","Hard"] = """A decorator is a|Callable that wraps another|Type of comment|Loop construct|Data type
The GIL in standard CPython builds limits|Parallel bytecode in threads|File size|Recursion only|Module imports
Dictionary lookup averages|O(1)|O(n)|O(log n)|O(n log n)
Which can be a dictionary key?|A tuple of integers|A list|A set|A dict
Generators produce values|Lazily|All at once|In parallel|In sorted order
[[0]*2]*2 creates rows that are|The same object|Independent copies|Tuples|Read only
Which method makes an object iterable?|__iter__|__list__|__loop__|__each__
MRO stands for|Method Resolution Order|Memory Read Operation|Module Run Order|Main Return Object
copy.copy() makes a|Shallow copy|Deep copy|Reference only|Frozen copy
__slots__ is mainly used to|Save memory per instance|Add threads|Hide the class|Sort attributes
A closure remembers|Variables of the enclosing scope|Only globals|The call stack text|Imported files
Which decorator passes the class as first argument?|@classmethod|@staticmethod|@property|@abstractmethod
0.1 + 0.2 == 0.3 evaluates to|False|True|None|An error
CPython frees most objects using|Reference counting|Manual free|Stack unwinding only|Reboots
__enter__ and __exit__ define a|Context manager|Iterator|Decorator|Metaclass
The default metaclass is|type|object|class|meta
Which is used to define coroutines?|async def|def async*|co def|await def
After a generator is exhausted, next() raises|StopIteration|IndexError|ValueError|KeyError
is on two equal but separate lists gives|False|True|None|TypeError
Membership testing is fastest on average in a|set|list|tuple|str"""
D["DBMS","Easy"] = """DBMS stands for|Database Management System|Data Backup Management Service|Digital Base Main Server|Data Block Memory System
A table row is also called a|Tuple|Attribute|Domain|Schema
A table column is also called an|Attribute|Tuple|Instance|Index
SQL command to add a row?|INSERT|ADD|APPEND|CREATE
SQL command to change rows?|UPDATE|ALTER|CHANGE|MODIFY ROW
SQL command to remove rows?|DELETE|DROP|REMOVE|ERASE
Which creates a table?|CREATE TABLE|MAKE TABLE|NEW TABLE|ADD TABLE
Which clause filters rows?|WHERE|ORDER BY|FROM|GROUP BY
Which sorts results?|ORDER BY|SORT BY|GROUP BY|ARRANGE
Which counts rows?|COUNT(*)|SUM(*)|TOTAL()|NUMBER()
ER diagrams show entities and their|Relationships|Passwords|Backups|Queries
In an ER diagram, a rectangle is an|Entity|Attribute|Relationship|Key
In an ER diagram, a diamond is a|Relationship|Entity|Attribute|Table space
SQL stands for|Structured Query Language|Simple Question List|Stored Queue Logic|System Quality Level
Which key links two tables?|Foreign key|Super key only|Sort key|Hash key
Which value means unknown?|NULL|0|Empty table|FALSE
The design of a database is its|Schema|Instance|Cursor|Log
Which removes duplicate results?|DISTINCT|UNIQUE ROWS|SINGLE|FILTER
Which is a relational database?|SQLite|HTML|JSON|CSS
Who manages a database system?|DBA|Compiler|Browser|Router"""
D["DBMS","Medium"] = """Which join returns only matching rows?|INNER JOIN|FULL JOIN|LEFT JOIN|CROSS JOIN
The C in ACID is|Consistency|Concurrency|Commit|Control
The I in ACID is|Isolation|Integrity|Indexing|Input
The D in ACID is|Durability|Distribution|Deletion|Dependency
Which makes changes permanent?|COMMIT|ROLLBACK|SAVEPOINT|GRANT
Which undoes a transaction?|ROLLBACK|COMMIT|REVOKE|TRUNCATE
Which gives permissions?|GRANT|REVOKE|ALTER|SELECT
A view is a|Virtual table from a query|Copy of the database|Type of index|Backup file
An index mainly speeds up|Searching|Dropping tables|Granting rights|Typing queries
A candidate key is a|Minimal super key|Any column|Foreign key|Nullable key
3NF mainly removes|Transitive dependencies|Atomic values|Primary keys|All redundancy
A primary key cannot be|NULL|Numeric|Composite|Indexed
Which are DDL commands?|CREATE and ALTER|SELECT and INSERT|COMMIT and ROLLBACK|GRANT and REVOKE
Which is a DML command?|INSERT|CREATE|DROP|ALTER
Which returns the average?|AVG()|MEAN()|MID()|AVERAGE ROW()
LIKE 'A%' matches text that|Starts with A|Ends with A|Is only A%|Contains no A
A many-to-many relationship needs a|Junction table|Single column|View|Trigger only
A trigger runs|Automatically on an event|Only by the DBA manually|At install only|Never twice
A weak entity depends on an|Owner entity|Index|View|Attribute
Data independence means changing one level without|Changing the level above|Saving data|Using SQL|Any schema"""
D["DBMS","Hard"] = """Two-phase locking guarantees|Conflict serializability|No deadlocks|No waiting|Durability
A schedule is conflict serializable if its precedence graph|Has no cycle|Has a cycle|Is complete|Is empty
A dirty read means reading|Uncommitted data|Deleted tables|Encrypted data|Old backups
Which isolation level is strictest?|Serializable|Read uncommitted|Read committed|Repeatable read
Write-ahead logging requires|Log saved before the data page|Data saved before the log|No log|Log after shutdown
4NF deals with|Multivalued dependencies|Partial dependencies|Null values|Join speed
5NF deals with|Join dependencies|Transitive dependencies|Data types|Index order
A B+ tree stores data records or pointers in|Leaf nodes|Root only|Internal nodes only|A separate list only
Strict 2PL holds exclusive locks until|Commit or abort|First read|The query is parsed|Lock upgrade
A phantom read involves|New rows appearing in a repeated query|Uncommitted updates|Lost logs|Wrong types
Lossless decomposition ensures|The original relation can be rebuilt|No keys are needed|Less storage always|No joins
Armstrong's axioms reason about|Functional dependencies|Lock modes|Disk blocks|Backups
Which is an Armstrong axiom?|Transitivity|Commutativity of rows|Isolation|Atomicity
The wait-for graph is used to|Detect deadlocks|Normalize tables|Build indexes|Sort results
Relational algebra selection is written as|Sigma|Pi|Rho|Gamma
Relational algebra projection is written as|Pi|Sigma|Delta|Omega
A correlated subquery|Refers to the outer query|Runs before parsing|Uses no tables|Returns nothing
Checkpoints mainly reduce|Recovery time|Table size|Number of users|Query length
Thomas' write rule ignores|Obsolete writes|All reads|Every commit|Deadlocked tables
Hash indexes are poor for|Range queries|Equality search|Exact keys|Single rows"""

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qbank.db")
if not os.path.exists(path): raise SystemExit("qbank.db not found. Put this file in the question-bank-app folder.")
db = sqlite3.connect(path)
added = 0
for (subject, level), block in D.items():
    db.execute("INSERT OR IGNORE INTO subjects(name) VALUES(?)", (subject,))
    sid = db.execute("SELECT id FROM subjects WHERE name=?", (subject,)).fetchone()[0]
    for i, line in enumerate(block.split("\n")):
        text, *opts = line.split("|")
        right = opts[0]
        if db.execute("SELECT 1 FROM questions x JOIN units u ON u.id=x.unit_id WHERE u.subject_id=? AND x.text=? AND x.a||x.b||x.c||x.d LIKE ?", (sid, text, f"%{right}%")).fetchone():
            continue   # already added, so running twice is safe
        db.execute("INSERT OR IGNORE INTO units(subject_id,number) VALUES(?,?)", (sid, i % 3 + 1))
        uid = db.execute("SELECT id FROM units WHERE subject_id=? AND number=?", (sid, i % 3 + 1)).fetchone()[0]
        random.shuffle(opts)
        db.execute("INSERT INTO questions(unit_id,text,a,b,c,d,answer,level,explanation) VALUES(?,?,?,?,?,?,?,?,?)",
                   (uid, text, *opts, "abcd"[opts.index(right)], level, "Correct answer: " + right))
        added += 1
db.commit()
print("Added", added)
for row in db.execute("SELECT s.name,x.level,COUNT(*) FROM questions x JOIN units u ON u.id=x.unit_id JOIN subjects s ON s.id=u.subject_id GROUP BY 1,2"):
    print(*row)
