from h import S, plain, key, trap, note, h, p, ul, ol, table, example, code

PART = "Part 4 — SQL"
NAV = "SQL"

EMP = table(["eid", "name", "dept", "salary"],
  ["1", "Asha", "CS", "50000"],
  ["2", "Ravi", "IT", "40000"],
  ["3", "Meena", "CS", "70000"],
  ["4", "John", "IT", "30000"],
  ["5", "Sara", "HR", "60000"],
  ["6", "Kabir", "CS", "NULL"])

# A second table with a tie at the top, used for ranking questions.
PAY = table(["name", "dept", "salary"],
  ["Asha", "CS", "70000"],
  ["Meena", "CS", "70000"],
  ["Kabir", "CS", "50000"],
  ["Ravi", "IT", "40000"],
  ["John", "IT", "30000"],
  ["Sara", "HR", "60000"])

# Employee-manager table for self joins and recursive queries.
STAFF = table(["eid", "name", "mgr", "salary"],
  ["1", "Asha", "NULL", "90000"],
  ["2", "Ravi", "1", "60000"],
  ["3", "Meena", "1", "95000"],
  ["4", "John", "2", "65000"],
  ["5", "Sara", "2", "50000"],
  ["6", "Kabir", "4", "40000"])

SECTIONS = [

S("d-ddl", "SQL Basics: History, Standards and DDL Commands", (
plain("<b>SQL</b> (Structured Query Language) was developed at <b>IBM</b> in the 1970s by <b>Donald Chamberlin and Raymond Boyce</b>. It was first called <b>SEQUEL</b> (Structured English Query Language) and was used in IBM's research database <b>System R</b>. The name was later shortened to SQL because 'SEQUEL' was already a trademark of another company. It became an ANSI standard in <b>1986</b> and an ISO standard in <b>1987</b>.",
      "SQL is <b>declarative</b> (non-procedural): you say <i>what</i> you want, not <i>how</i> to get it. The DBMS's optimiser decides the how. Keywords are <b>not case-sensitive</b> (select = SELECT), but text inside quotes ('Asha') usually is.",
      analogy="Ordering food in a restaurant is declarative: you say 'one dosa', not 'heat the pan, pour the batter…'. The kitchen (the optimiser) decides the steps.")
+ h("Timeline and SQL standards")
+ table(["Year / version", "What it added (the parts exams ask)"],
  ["1970", "E. F. Codd's paper on the relational model (IBM)"],
  ["1974", "SEQUEL designed by Chamberlin and Boyce for System R"],
  ["1979", "<b>Oracle</b> (then Relational Software Inc.) ships the first commercial SQL database"],
  ["<b>SQL-86</b> (SQL-87 in ISO)", "First standard: basic SELECT, INSERT, UPDATE, DELETE, CREATE"],
  ["SQL-89", "Integrity constraints: PRIMARY KEY, FOREIGN KEY, CHECK, DEFAULT"],
  ["<b>SQL-92</b> (SQL2)", "The big one: JOIN … ON syntax, OUTER JOINs, CASE, CAST, isolation levels, domains, schema changes with ALTER"],
  ["<b>SQL:1999</b> (SQL3)", "Recursive queries (WITH RECURSIVE), <b>triggers</b>, BOOLEAN, ROLLUP / CUBE / GROUPING SETS, object-relational types"],
  ["<b>SQL:2003</b>", "<b>Window functions</b> (OVER), <b>MERGE</b>, identity columns, sequence generators, SQL/XML"],
  ["SQL:2006", "More XML support (XQuery)"],
  ["SQL:2008", "TRUNCATE TABLE, FETCH FIRST, INSTEAD OF triggers"],
  ["SQL:2011", "Temporal (time-period and system-versioned) tables"],
  ["SQL:2016", "JSON functions, row pattern matching (MATCH_RECOGNIZE)"],
  ["SQL:2023", "Property-graph queries (SQL/PGQ), a JSON data type"])
+ p("The groups of SQL commands (DDL, DML, DCL, TCL, DQL) are listed in section [[d-lang]]. This part covers each group in detail.")
+ h("CREATE, ALTER, DROP")
+ code("""
CREATE TABLE Dept (
  did    INT PRIMARY KEY,
  dname  VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE Emp (
  eid     INT PRIMARY KEY,
  name    VARCHAR(50) NOT NULL,
  did     INT REFERENCES Dept(did) ON DELETE SET NULL,
  salary  DECIMAL(10,2) CHECK (salary > 0),
  joined  DATE DEFAULT CURRENT_DATE
);

ALTER TABLE Emp ADD email VARCHAR(80);         -- add a column
ALTER TABLE Emp DROP COLUMN email;             -- remove a column
ALTER TABLE Emp RENAME TO Employee;            -- rename (syntax varies)
DROP TABLE Employee;                           -- remove the table
""")
+ h("ALTER TABLE across products")
+ table(["Task", "Oracle", "MySQL", "SQL Server", "PostgreSQL"],
  ["Add column", "ADD col type", "ADD col type", "ADD col type", "ADD COLUMN col type"],
  ["Change type / size", "<b>MODIFY</b> col type", "<b>MODIFY</b> col type", "<b>ALTER COLUMN</b> col type", "ALTER COLUMN col TYPE type"],
  ["Rename column", "RENAME COLUMN a TO b", "RENAME COLUMN a TO b", "sp_rename procedure", "RENAME COLUMN a TO b"],
  ["Rename table", "RENAME old TO new / ALTER TABLE … RENAME TO", "RENAME TABLE old TO new", "sp_rename", "ALTER TABLE … RENAME TO"],
  ["Drop column", "DROP COLUMN col", "DROP COLUMN col", "DROP COLUMN col", "DROP COLUMN col"])
+ ul("You can make a column <b>bigger</b> at any time. Making it <b>smaller</b> or changing its type usually fails if existing data does not fit.",
     "Adding a NOT NULL column to a table that already has rows fails in most products unless you also give a DEFAULT.",
     "<b>CREATE TABLE new AS SELECT …</b> (CTAS) makes a new table and copies the rows. It copies column types and NOT NULL, but <b>not</b> the primary key, foreign keys or indexes.",
     "CREATE TABLE new AS SELECT * FROM old <b>WHERE 1 = 0</b> copies only the structure, because the condition is never true, so no rows come across.",
     "<b>DROP TABLE Dept</b> fails while another table's foreign key points at it. Oracle's <b>DROP TABLE Dept CASCADE CONSTRAINTS</b> drops those foreign-key constraints (not the child rows).",
     "Oracle 10g and later put a dropped table in the <b>recycle bin</b>; FLASHBACK TABLE Dept TO BEFORE DROP brings it back. DROP TABLE … PURGE skips the bin.")
+ h("Other schema objects")
+ code("""
CREATE SEQUENCE emp_seq START WITH 100 INCREMENT BY 1;   -- Oracle, PostgreSQL
INSERT INTO Emp (eid, name) VALUES (emp_seq.NEXTVAL, 'Neha');   -- Oracle
SELECT emp_seq.CURRVAL FROM DUAL;          -- last value given in THIS session

CREATE SYNONYM staff FOR hr.Emp;           -- Oracle: another name for an object
COMMENT ON TABLE Emp IS 'All employees';   -- stored in the data dictionary
""")
+ table(["Auto-numbering", "Product"],
  ["AUTO_INCREMENT", "MySQL"],
  ["IDENTITY(1,1)", "SQL Server"],
  ["GENERATED ALWAYS AS IDENTITY", "SQL standard (2003), Oracle 12c+, PostgreSQL"],
  ["SERIAL", "PostgreSQL (older shortcut)"],
  ["SEQUENCE object + NEXTVAL", "Oracle, PostgreSQL, SQL Server 2012+"])
+ ul("Using CURRVAL before NEXTVAL in a session gives an error, because the session has not taken a value yet.",
     "Sequence values are <b>not rolled back</b>. If a transaction takes 101 and then rolls back, 101 is lost and the next row gets 102. So gaps in IDs are normal.",
     "Unquoted names are case-insensitive (Oracle stores them in capitals). A quoted name such as \"Emp\" becomes case-sensitive.")
+ p("<b>Sample table used in this part.</b> Unless a section says otherwise, every example starts from this table <b>Emp</b>. Kabir's salary is <b>NULL</b> on purpose, because NULL is behind most trick questions.")
+ EMP
+ trap("SQL-92 is the version that brought JOIN … ON, outer joins and CASE; SQL:1999 brought recursion and triggers; SQL:2003 brought window functions and MERGE. TRUNCATE became standard only in SQL:2008, even though products had it much earlier. A sequence gap after a ROLLBACK is expected, not a bug.")
)),

S("d-sqltypes", "SQL Data Types in Depth", (
plain("A <b>data type</b> tells the DBMS what kind of value a column holds, how much space it needs and which operations make sense. Choosing the right type catches bad data early (you cannot store 'abc' in a number column).",
      analogy="A data type is like the shape of a slot in a toy box: a round slot takes only round blocks.")
+ h("Character types")
+ table(["Type", "How it stores 'ab' in a size-5 column", "Max size (common figures)", "Use"],
  ["<b>CHAR(n)</b>", "'ab&nbsp;&nbsp;&nbsp;' — padded with 3 spaces to 5", "Oracle 2000 bytes, MySQL 255 characters", "Fixed-length codes: PIN code, gender 'M'/'F', country code"],
  ["<b>VARCHAR(n)</b>", "'ab' — only what you give (+ 1 or 2 bytes for the length)", "MySQL up to 65,535 bytes per row", "Names, addresses"],
  ["<b>VARCHAR2(n)</b> (Oracle)", "'ab'", "4000 bytes (32,767 with extended size)", "Oracle's recommended text type"],
  ["NCHAR / NVARCHAR(2)", "Unicode versions", "—", "Hindi, Urdu, Tamil text"],
  ["CLOB / TEXT", "Large text kept apart from the row", "Oracle CLOB: gigabytes; MySQL LONGTEXT: 4 GB", "Articles, logs"])
+ ul("Oracle currently treats VARCHAR as a synonym for VARCHAR2, but warns that VARCHAR may change meaning, so VARCHAR2 is preferred.",
     "CHAR wastes space for short values but can be slightly faster for truly fixed-length data.",
     "<b>Oracle treats an empty string '' as NULL.</b> So in Oracle, WHERE name = '' returns nothing. Other products treat '' as a real (empty) value.")
+ h("Number types")
+ table(["Type", "Meaning", "Example"],
  ["INT / INTEGER, SMALLINT, BIGINT", "Whole numbers of different sizes", "Ages, counts"],
  ["<b>DECIMAL(p, s)</b> = NUMERIC(p, s)", "<b>Exact</b>. p = total digits (precision), s = digits after the point (scale)", "DECIMAL(5,2): −999.99 to 999.99"],
  ["<b>NUMBER(p, s)</b> (Oracle)", "Oracle's exact number; p from 1 to 38", "NUMBER(8,2) for salary"],
  ["FLOAT, REAL, DOUBLE PRECISION", "<b>Approximate</b> (binary floating point)", "Scientific readings"])
+ example("Column NUMBER(5,2) (Oracle), so 3 digits before the point and 2 after:<br>"
          "• insert 123.456 → stored as <b>123.46</b> (extra decimals are <b>rounded</b>, no error)<br>"
          "• insert 12.3 → accepted (it fits easily)<br>"
          "• insert 1234.5 → <b>error</b> (ORA-01438: value larger than specified precision), because 4 digits do not fit before the point<br>"
          "• NUMBER(4) means NUMBER(4,0): 12.6 is stored as <b>13</b><br>"
          "• NUMBER(5,-2) rounds to hundreds: 12345 is stored as <b>12300</b>", "Worked example: precision and scale")
+ ul("Use DECIMAL / NUMBER for <b>money</b>. FLOAT cannot store 0.1 exactly, so 0.1 + 0.2 may not equal 0.3 exactly.",
     "Integer division: 7 / 2 gives <b>3</b> in SQL Server, PostgreSQL and SQLite (both sides are integers) but <b>3.5</b> in Oracle and MySQL.")
+ h("Date and time types")
+ table(["Type", "Holds", "Note"],
  ["<b>DATE</b> (standard, MySQL)", "Only the date: 2026-11-29", "—"],
  ["<b>DATE</b> (Oracle)", "Date <b>and time</b> to the second", "A common trap: Oracle DATE has a time part. TRUNC(d) removes it"],
  ["TIME", "Only the time of day", "Not in Oracle"],
  ["<b>TIMESTAMP</b>", "Date + time + fractional seconds", "TIMESTAMP WITH TIME ZONE also stores the zone"],
  ["DATETIME (MySQL, SQL Server)", "Date + time", "MySQL TIMESTAMP is stored in UTC and has a smaller range (1970–2038)"],
  ["INTERVAL", "A length of time: 3 days, 2 months", "Oracle INTERVAL DAY TO SECOND / YEAR TO MONTH"])
+ h("Large objects and others")
+ table(["Type", "Meaning"],
  ["<b>BLOB</b>", "Binary Large Object: images, audio, video, PDF"],
  ["<b>CLOB</b> / NCLOB", "Character Large Object: very long text (NCLOB for Unicode)"],
  ["<b>BFILE</b> (Oracle)", "A pointer to a file kept <b>outside</b> the database; read-only"],
  ["LONG / LONG RAW (Oracle)", "Old large types; only one LONG column per table; replaced by CLOB / BLOB"],
  ["RAW(n) (Oracle), BINARY / VARBINARY", "Small binary data"],
  ["BOOLEAN", "TRUE, FALSE, UNKNOWN (SQL:1999). MySQL BOOLEAN is really TINYINT(1). Oracle had BOOLEAN only in PL/SQL until version 23ai added it to SQL"],
  ["ENUM, SET (MySQL)", "A value (or set of values) from a fixed list"],
  ["XML, JSON", "Semi-structured data (SQL:2003 / SQL:2016 support)"])
+ trap("CHAR(10) storing 'abc' uses 10 characters; VARCHAR(10) uses 3 (+ length bytes). DECIMAL(5,2) allows only <b>3</b> digits before the point. Extra decimal places are rounded, but extra whole digits cause an error. Oracle DATE contains time; BLOB is binary, CLOB is character.")
)),

S("d-constraints", "Constraints in Depth: Keys, CHECK, Foreign-Key Actions and Deferred Checks", (
plain("A <b>constraint</b> is a rule the DBMS enforces on every INSERT, UPDATE and DELETE. If a statement would break a rule, the DBMS rejects the <b>whole statement</b>. Constraints keep data correct even when many programs write to the same table.",
      analogy="A constraint is like the gatekeeper at an exam hall: no admit card, no entry, no matter who sent you.")
+ h("The constraints")
+ table(["Constraint", "Meaning", "How many per table"],
  ["<b>NOT NULL</b>", "The column must have a value", "Any"],
  ["<b>UNIQUE</b>", "No two rows have the same (non-NULL) value", "Many"],
  ["<b>PRIMARY KEY</b>", "UNIQUE + NOT NULL; identifies each row", "<b>Exactly one</b> (may be composite)"],
  ["<b>FOREIGN KEY / REFERENCES</b>", "The value must exist in the referenced table's primary key or unique column", "Many"],
  ["<b>CHECK</b>", "A condition each row must not violate", "Many"],
  ["<b>DEFAULT</b>", "The value used when none is given (strictly a column property, not a rule)", "One per column"],
  ["ASSERTION", "A condition across many rows or tables (CREATE ASSERTION). In the standard, but almost no product supports it; triggers are used instead", "—"])
+ h("Column-level vs table-level, and named constraints")
+ code("""
CREATE TABLE Emp (
  eid     INT,
  name    VARCHAR(50) CONSTRAINT nn_emp_name NOT NULL,      -- column level
  email   VARCHAR(80),
  did     INT,
  mgr     INT,
  salary  DECIMAL(10,2),
  CONSTRAINT pk_emp      PRIMARY KEY (eid),                 -- table level
  CONSTRAINT uq_emp_mail UNIQUE (email),
  CONSTRAINT fk_emp_dept FOREIGN KEY (did) REFERENCES Dept(did) ON DELETE SET NULL,
  CONSTRAINT fk_emp_mgr  FOREIGN KEY (mgr) REFERENCES Emp(eid),   -- self-reference
  CONSTRAINT ck_emp_sal  CHECK (salary BETWEEN 10000 AND 500000)
);

ALTER TABLE Emp ADD CONSTRAINT ck_name_len CHECK (LENGTH(name) >= 2);
ALTER TABLE Emp DROP CONSTRAINT ck_name_len;
ALTER TABLE Emp DISABLE CONSTRAINT fk_emp_dept;   -- Oracle: switch off for a bulk load
ALTER TABLE Emp ENABLE  CONSTRAINT fk_emp_dept;
""")
+ ul("A constraint that involves <b>two or more columns</b> (composite primary key, composite unique, a CHECK comparing two columns) must be written at <b>table level</b>.",
     "NOT NULL is written at column level (or added later with ALTER TABLE … MODIFY).",
     "<b>Naming</b> a constraint (CONSTRAINT pk_emp …) lets you drop, disable or recognise it in error messages. An unnamed one gets a system name such as SYS_C0012345 in Oracle.",
     "Adding a constraint to a table whose existing rows break it <b>fails</b> (Oracle can skip the old rows with ENABLE NOVALIDATE).",
     "A PRIMARY KEY or UNIQUE constraint creates a <b>unique index</b> automatically. A FOREIGN KEY does not in Oracle or PostgreSQL (MySQL InnoDB does create one).",
     "A CHECK cannot look at other rows or other tables, and usually cannot contain a subquery or SYSDATE. Rules like 'total salary of a department ≤ budget' need a trigger.")
+ h("CHECK and UNIQUE with NULL")
+ p("A CHECK <b>rejects</b> a row only when the condition is <b>FALSE</b>. If the condition is UNKNOWN (because of a NULL), the row is <b>accepted</b>. This is the opposite of WHERE, which keeps a row only when the condition is TRUE.")
+ example("Table K(id, v) with CHECK (v &gt; 0).<br>"
          "• INSERT (1, 5) → accepted (TRUE)<br>"
          "• INSERT (2, −1) → <b>rejected</b> (FALSE)<br>"
          "• INSERT (3, NULL) → <b>accepted</b>, because NULL &gt; 0 is UNKNOWN, not FALSE. Add NOT NULL if NULL must be blocked.", "Worked example: CHECK with NULL")
+ ul("UNIQUE allows <b>many NULLs</b> in Oracle, MySQL, PostgreSQL and SQLite, because NULL is not equal to NULL. <b>SQL Server</b> allows only <b>one</b> NULL in a UNIQUE column.",
     "A FOREIGN KEY value may be NULL (unless NOT NULL is also given). A NULL foreign key passes the check: it simply means 'no parent yet'.")
+ h("Foreign-key actions (what happens to children when the parent changes)")
+ p("Dept 10 (CS) has two employees in Emp2: Asha and John. Now run DELETE FROM Dept WHERE did = 10.")
+ table(["Rule on the foreign key", "Result", "Supported by"],
  ["<b>NO ACTION</b> (default)", "Delete <b>rejected</b>, because children exist (checked at the end of the statement)", "All"],
  ["<b>RESTRICT</b>", "Delete rejected (checked immediately; differs from NO ACTION only with deferred checks)", "MySQL, PostgreSQL, SQL standard"],
  ["<b>ON DELETE CASCADE</b>", "Dept 10 <b>and</b> Asha and John are deleted", "All, including Oracle"],
  ["<b>ON DELETE SET NULL</b>", "Dept 10 deleted; Asha's and John's did become NULL", "All, including Oracle"],
  ["ON DELETE SET DEFAULT", "Children get the column's default value (which must exist in Dept)", "Standard, PostgreSQL, SQL Server"],
  ["ON UPDATE CASCADE", "Changing a parent key value changes the children too", "Not in Oracle"])
+ ul("Inserting a child with did = 99 (no such department) is rejected. Inserting a child with did = NULL is accepted.",
     "Deleting a <b>child</b> row never breaks a foreign key.",
     "A self-referencing foreign key (mgr REFERENCES Emp(eid)) needs the manager's row to exist first, or the manager column to be NULL at first.")
+ h("Deferred constraints")
+ plain("Normally a constraint is checked <b>after every statement</b> (IMMEDIATE). A <b>DEFERRABLE INITIALLY DEFERRED</b> constraint is checked only at <b>COMMIT</b>. This is needed for circular references, for example a department whose manager is an employee who belongs to that department: neither row can go in first.")
+ code("""
ALTER TABLE Emp ADD CONSTRAINT fk_emp_dept2
  FOREIGN KEY (did) REFERENCES Dept(did)
  DEFERRABLE INITIALLY DEFERRED;          -- Oracle, PostgreSQL (not MySQL or SQL Server)

INSERT INTO Emp (eid, name, did) VALUES (7, 'Neha', 40);  -- Dept 40 does not exist yet: allowed for now
INSERT INTO Dept VALUES (40, 'Sales');
COMMIT;                                   -- checked here: passes

SET CONSTRAINTS ALL IMMEDIATE;            -- switch a deferrable constraint back for this transaction
""")
+ ul("If the rule is still broken at COMMIT, the <b>whole transaction</b> is rolled back.",
     "Constraints are NOT DEFERRABLE by default. A NOT DEFERRABLE constraint can never be deferred, even with SET CONSTRAINTS.")
+ trap("CHECK passes on UNKNOWN, WHERE drops on UNKNOWN. One table has one PRIMARY KEY but can have many UNIQUE, FOREIGN KEY and CHECK constraints. ON DELETE CASCADE deletes child <b>rows</b>; DROP TABLE … CASCADE CONSTRAINTS removes only the <b>constraints</b>. Oracle has no ON UPDATE CASCADE.")
)),

S("d-dml", "DML in Depth: INSERT, UPDATE, DELETE, MERGE; DELETE vs TRUNCATE vs DROP", (
plain("<b>DML</b> (Data Manipulation Language) changes the <b>rows</b>, not the structure. Every DML statement is <b>atomic</b>: if one row fails a constraint, the whole statement is undone, not just that row. Each example below starts from the original Emp table.")
+ h("INSERT: four forms")
+ code("""
-- 1. All columns, in table order
INSERT INTO Dept VALUES (40, 'Sales');

-- 2. Named columns: the others get their DEFAULT, or NULL
INSERT INTO Emp (eid, name) VALUES (7, 'Neha');

-- 3. Many rows at once (MySQL, PostgreSQL, SQL Server, SQLite; Oracle from 23ai)
INSERT INTO Dept VALUES (50, 'Legal'), (60, 'Admin');

-- Older Oracle way for many rows
INSERT ALL
  INTO Dept VALUES (50, 'Legal')
  INTO Dept VALUES (60, 'Admin')
SELECT * FROM DUAL;

-- 4. INSERT ... SELECT: copy rows from a query (no VALUES keyword)
INSERT INTO HighPaid (eid, name)
SELECT eid, name FROM Emp WHERE salary > 55000;     -- 2 rows: Meena, Sara
""")
+ ul("Form 2 fails if a column left out is NOT NULL and has no DEFAULT.",
     "INSERT … SELECT adds as many rows as the SELECT returns (0 is fine, not an error). The target table must already exist; CREATE TABLE … AS SELECT makes a new one.",
     "The number and types of values must match the column list.")
+ h("UPDATE")
+ code("""
UPDATE Emp SET salary = salary + 5000 WHERE dept = 'CS';   -- 3 rows matched

UPDATE Emp                                                 -- subquery in WHERE
SET    salary = salary * 1.10
WHERE  salary < (SELECT AVG(salary) FROM Emp);             -- Ravi and John

UPDATE Emp e                                               -- correlated subquery in SET
SET    bonus = (SELECT d.bonus FROM DeptBonus d WHERE d.dept = e.dept);
""")
+ example("UPDATE Emp SET salary = salary + 5000 WHERE dept = 'CS' matches <b>3 rows</b>: Asha becomes 55000, Meena 75000, and Kabir stays <b>NULL</b> (NULL + 5000 = NULL). "
          "UPDATE without WHERE changes <b>every</b> row.", "Worked example: rows affected")
+ ul("All SET expressions use the row's <b>old</b> values. So UPDATE T SET a = b, b = a <b>swaps</b> a and b in Oracle, PostgreSQL, SQL Server and SQLite. <b>MySQL</b> is the odd one: it applies assignments left to right, so both columns end up equal to the old b.",
     "In the subquery example the average (50000) is worked out <b>once, before</b> any row changes, so raising Ravi's salary does not change the average used for John.",
     "In the correlated SET example, if DeptBonus has no row for HR, the subquery returns no row and Sara's bonus becomes <b>NULL</b> (not unchanged). Add WHERE EXISTS (…) to update only matching rows.",
     "MySQL does not allow the table being updated or deleted to appear directly in a subquery's FROM (error 1093). Wrap it in a derived table to get round this.")
+ h("DELETE")
+ code("""
DELETE FROM Emp WHERE salary < 45000;          -- Ravi and John: 2 rows
DELETE FROM Emp2 WHERE did IN (SELECT did FROM Dept WHERE dname = 'CS');
DELETE FROM Emp;                               -- all rows; the table stays
""")
+ p("The first DELETE removes <b>2 rows</b>. Kabir is <b>not</b> deleted, because NULL &lt; 45000 is UNKNOWN.")
+ h("MERGE and UPSERT (update if present, insert if not)")
+ p("Stock(item, qty) = (A, 10), (B, 20). Ship(item, qty) = (B, 5), (C, 7). Goal: add shipped quantities, creating new items when needed.")
+ code("""
-- Standard SQL:2003, Oracle 9i+, SQL Server 2008+
MERGE INTO Stock s
USING Ship h
ON (s.item = h.item)
WHEN MATCHED THEN
  UPDATE SET s.qty = s.qty + h.qty
WHEN NOT MATCHED THEN
  INSERT (item, qty) VALUES (h.item, h.qty);

-- MySQL
INSERT INTO Stock (item, qty) VALUES ('B', 5), ('C', 7)
ON DUPLICATE KEY UPDATE qty = qty + VALUES(qty);

-- PostgreSQL, SQLite
INSERT INTO Stock (item, qty) SELECT item, qty FROM Ship
ON CONFLICT (item) DO UPDATE SET qty = Stock.qty + EXCLUDED.qty;
""")
+ table(["item", "qty after"], ["A", "10 (no shipment)"], ["B", "<b>25</b> (matched → updated)"], ["C", "<b>7</b> (not matched → inserted)"])
+ ul("MySQL's <b>REPLACE INTO</b> is different: it <b>deletes</b> the old row and inserts a new one, so columns you did not give are lost and DELETE triggers fire.",
     "MERGE fails if two source rows match the same target row, because the DBMS cannot decide which update wins.",
     "ON CONFLICT … DO NOTHING (PostgreSQL) and INSERT IGNORE (MySQL) silently skip duplicates.")
+ h("DELETE vs TRUNCATE vs DROP: the full comparison")
+ table(["Point", "DELETE", "TRUNCATE", "DROP"],
  ["Language group", "DML", "<b>DDL</b>", "DDL"],
  ["What goes", "Rows matching WHERE (all rows if no WHERE)", "All rows", "Rows + structure + indexes + constraints + triggers + privileges"],
  ["WHERE allowed?", "Yes", "No", "No"],
  ["Rollback", "Yes, until COMMIT", "Oracle, MySQL: <b>no</b> (implicit commit). PostgreSQL, SQL Server: yes inside a transaction", "Oracle, MySQL: no (Oracle can FLASHBACK it from the recycle bin). PostgreSQL, SQL Server: yes inside a transaction"],
  ["DELETE triggers", "<b>Fire</b>", "Do <b>not</b> fire (PostgreSQL has separate ON TRUNCATE triggers)", "Do not fire; the triggers are dropped too"],
  ["Logging", "Every row written to the undo / redo log", "Minimal: only freed pages are logged", "Minimal"],
  ["Speed on a big table", "Slow", "Fast", "Fast"],
  ["Identity / AUTO_INCREMENT counter", "Not reset (next id continues)", "<b>Reset</b> to the start (MySQL, SQL Server; PostgreSQL with RESTART IDENTITY)", "Gone with the table"],
  ["Space", "Kept by the table (Oracle's high-water mark stays)", "Released; high-water mark reset", "Released"],
  ["Locking", "Row locks", "Whole-table lock", "Whole-table lock"],
  ["Table referenced by a foreign key", "Allowed; each row checked, CASCADE rules apply", "Refused while an enabled foreign key points at it (PostgreSQL: TRUNCATE … CASCADE)", "Refused unless CASCADE CONSTRAINTS / CASCADE"],
  ["Views on the table afterwards", "Still work", "Still work (show no rows)", "Become invalid"])
+ p("See also the short version in section [[d-lang]].")
+ trap("DELETE without WHERE empties the table but keeps it; TRUNCATE also keeps it; only DROP removes it. TRUNCATE cannot be rolled back in Oracle or MySQL, but it can in PostgreSQL and SQL Server. TRUNCATE resets AUTO_INCREMENT; DELETE does not. One bad row makes the whole UPDATE fail.")
)),

S("d-select", "SELECT: Clauses, Operators and Execution Order", (
plain("A SELECT statement is written in one order but <b>run</b> in another. Knowing the run order explains most 'why is this an error?' questions.",
      analogy="Think of cooking: you write the recipe title first (SELECT), but in the kitchen you first fetch ingredients (FROM), throw away bad ones (WHERE), sort them into bowls (GROUP BY), drop bowls that are too small (HAVING), and only then plate the dish (SELECT) and arrange the plates (ORDER BY).")
+ code("""
SELECT   dept, AVG(salary) AS avg_sal      -- 5  pick columns
FROM     Emp                               -- 1  take the table(s)
WHERE    salary > 20000                    -- 2  filter rows
GROUP BY dept                              -- 3  make groups
HAVING   AVG(salary) > 45000               -- 4  filter groups
ORDER BY avg_sal DESC;                     -- 6  sort
""")
+ ul("Written order: SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY.",
     "<b>Run order: FROM (and JOINs) → WHERE → GROUP BY → HAVING → window functions → SELECT → DISTINCT → ORDER BY → LIMIT / FETCH</b>.",
     "So a column <b>alias</b> made in SELECT can be used in ORDER BY but <b>not</b> in WHERE. (Some products accept it in GROUP BY or HAVING as an extension, e.g. MySQL and SQLite; the standard does not, so do not rely on it in exams.)",
     "An aggregate such as AVG() can appear in SELECT, HAVING and ORDER BY but <b>not in WHERE</b>.")
+ example("Step 1, FROM: all 6 rows. Step 2, WHERE salary &gt; 20000: Kabir drops out (NULL &gt; 20000 is UNKNOWN), 5 rows left. "
          "Step 3, GROUP BY: CS {50000, 70000}, IT {40000, 30000}, HR {60000}. Step 4, HAVING AVG &gt; 45000: CS (60000) and HR (60000) stay; IT (35000) goes. "
          "Step 5–6: <b>2 rows</b>, CS 60000 and HR 60000 (their order between themselves is not fixed, because they tie).", "Worked example: tracing the query above")
+ h("SQL and relational algebra")
+ table(["SQL", "Relational algebra (section [[d-ra]])"],
  ["SELECT a, b (the column list)", "π (projection), but <b>duplicates are kept</b>"],
  ["SELECT DISTINCT a, b", "π exactly (sets have no duplicates)"],
  ["WHERE condition", "σ (selection)"],
  ["FROM R, S", "R × S (Cartesian product)"],
  ["R JOIN S ON …", "⋈ (theta / equi join)"],
  ["UNION, INTERSECT, EXCEPT", "∪, ∩, −"])
+ p("SQL tables are <b>bags</b> (multisets): the same row may appear many times. Relational algebra uses <b>sets</b>. That is why SQL needs DISTINCT.")
+ example("SELECT R.a FROM R, S WHERE R.a &gt; 5. If S is <b>empty</b>, the result is <b>empty</b>, even though the condition never mentions S, because R × (empty) is empty. "
          "If S has 3 rows, each qualifying R row appears <b>3 times</b>.", "GATE-style trap: FROM with an unused table")
+ h("Operators in WHERE")
+ table(["Operator", "Example", "Note"],
  ["=, &lt;&gt; or !=, &lt;, &gt;, &lt;=, &gt;=", "salary &gt;= 40000", "—"],
  ["<b>BETWEEN</b> a AND b", "salary BETWEEN 30000 AND 50000", "<b>Inclusive</b> of both ends; a must be the smaller value"],
  ["<b>IN</b> (list)", "dept IN ('CS', 'IT')", "Same as several ORs"],
  ["<b>LIKE</b>", "name LIKE 'A%'", "<b>%</b> = any number of characters (even 0); <b>_</b> = exactly one character"],
  ["<b>IS NULL</b> / IS NOT NULL", "salary IS NULL", "Never write salary = NULL"],
  ["AND, OR, NOT", "—", "Precedence: NOT, then AND, then OR"])
+ example("salary BETWEEN 40000 AND 60000 → <b>3 rows</b> (Ravi 40000, Asha 50000, Sara 60000: both ends included). "
          "salary BETWEEN 60000 AND 40000 → <b>0 rows</b>, because it means salary &gt;= 60000 AND salary &lt;= 40000. "
          "salary NOT BETWEEN 40000 AND 60000 → 2 rows (Meena, John); Kabir is in neither result.", "Worked example: BETWEEN")
+ example("WHERE dept = 'CS' OR dept = 'IT' AND salary &gt; 45000. AND binds first, so it means dept = 'CS' OR (dept = 'IT' AND salary &gt; 45000). "
          "Result: <b>3 rows</b>, Asha, Meena and <b>Kabir</b> (TRUE OR UNKNOWN = TRUE). No IT employee earns over 45000.<br>"
          "With brackets, (dept = 'CS' OR dept = 'IT') AND salary &gt; 45000 → <b>2 rows</b>, Asha and Meena. Kabir drops out (TRUE AND UNKNOWN = UNKNOWN).", "Worked example: AND before OR")
+ h("LIKE patterns")
+ table(["Pattern", "Matches", "Rows from Emp"],
  ["'A%'", "Starts with A", "Asha"],
  ["'%a'", "Ends with a", "Asha, Meena, Sara (3)"],
  ["'%an%'", "Contains 'an' anywhere", "none"],
  ["'_a%'", "Second letter is a", "Ravi, Sara, Kabir (3)"],
  ["'____'", "Exactly 4 characters", "Asha, Ravi, John, Sara (4)"],
  ["'10\\%%' ESCAPE '\\'", "Starts with '10%' (escaped %)", "—"])
+ ul("Whether LIKE is case-sensitive depends on the product: Oracle and PostgreSQL are case-sensitive ('a%' does not match 'Asha'); MySQL (default collation), SQL Server and SQLite are not. PostgreSQL has ILIKE for case-insensitive matching.",
     "NULL LIKE 'anything' is UNKNOWN, so NULL names never match, even with '%'.",
     "A pattern starting with % (LIKE '%a') cannot use a normal index, so it is slow on big tables.")
+ h("DISTINCT and other clauses")
+ ul("<b>DISTINCT</b> applies to the <b>whole row</b> of the result, not to one column. SELECT DISTINCT dept → 3 rows; SELECT DISTINCT dept, salary → 6 rows, because every (dept, salary) pair is different.",
     "DISTINCT is written once, right after SELECT. SELECT name, DISTINCT dept is a syntax error.",
     "DISTINCT treats NULLs as equal: many NULLs become one NULL row.",
     "<b>AS</b> gives an alias to a column or table; AS is optional for columns and not allowed for tables in Oracle (FROM Emp e, not FROM Emp AS e).",
     "Expressions are allowed: SELECT name, salary * 12 AS annual. Kabir's annual is NULL.",
     "Sorting and row limits (ORDER BY, LIMIT, TOP, FETCH) are covered in section [[d-orderby]].")
+ trap("BETWEEN is <b>inclusive</b>, and BETWEEN 60000 AND 40000 returns nothing. You cannot use an aggregate in WHERE; use HAVING. '_' is exactly <b>one</b> character, '%' is zero or more. AND is evaluated before OR. A table in FROM that is empty makes the whole result empty.")
)),

S("d-orderby", "ORDER BY, NULL Ordering and Row Limits (LIMIT, TOP, FETCH, ROWNUM)", (
plain("<b>ORDER BY</b> sorts the final result. It is the <b>last</b> step before row limits. Without ORDER BY, the order of rows is <b>not guaranteed</b>: the same query may return rows in a different order tomorrow.")
+ code("""
SELECT dept, name, salary
FROM Emp
ORDER BY dept ASC, salary DESC;     -- first by dept; inside each dept, highest salary first

SELECT dept, name FROM Emp ORDER BY 1 DESC, 2;   -- positional: 1 = dept, 2 = name
""")
+ table(["dept", "name", "salary"],
  ["CS", "Meena", "70000"], ["CS", "Asha", "50000"], ["CS", "Kabir", "NULL *"],
  ["HR", "Sara", "60000"], ["IT", "Ravi", "40000"], ["IT", "John", "30000"])
+ p("* Shown as in MySQL / SQL Server / SQLite. In Oracle and PostgreSQL, Kabir comes <b>first</b> inside CS (see NULL ordering below).")
+ ul("ASC is the default. Each key has its own direction: ORDER BY dept, salary DESC means dept ASC, salary DESC.",
     "The second key only matters when the first key ties.",
     "<b>Positional</b> ORDER BY 2 means 'the second column in the SELECT list'. ORDER BY 5 when only 3 columns are selected is an error.",
     "You may sort by a column that is <b>not</b> selected (ORDER BY salary while selecting only name), <b>except</b> with SELECT DISTINCT, where the sort column must be in the list.",
     "You may sort by an alias (ORDER BY annual), an expression (ORDER BY salary * 12) or an aggregate (ORDER BY COUNT(*) DESC).",
     "With UNION, ORDER BY is written <b>once</b>, at the very end, and refers to the columns of the first query.")
+ h("Where do NULLs go?")
+ table(["Product", "NULL is treated as", "ORDER BY x ASC", "ORDER BY x DESC", "NULLS FIRST / LAST syntax"],
  ["<b>Oracle</b>", "Larger than any value", "NULLs <b>last</b>", "NULLs <b>first</b>", "Yes"],
  ["<b>PostgreSQL</b>", "Larger than any value", "NULLs last", "NULLs first", "Yes"],
  ["<b>MySQL</b>", "Smaller than any value", "NULLs <b>first</b>", "NULLs <b>last</b>", "No (use ORDER BY x IS NULL, x)"],
  ["<b>SQL Server</b>", "Smaller than any value", "NULLs first", "NULLs last", "No"],
  ["SQLite", "Smaller than any value", "NULLs first", "NULLs last", "Yes (3.30+)"])
+ p("The SQL standard leaves the default to the product, but gives the clause ORDER BY salary DESC <b>NULLS LAST</b> to fix it.")
+ h("Taking only some rows")
+ table(["Product", "First 3 rows", "Skip 2, then take 3 (rows 3–5)"],
  ["MySQL, PostgreSQL, SQLite", "LIMIT 3", "LIMIT 3 OFFSET 2; MySQL also LIMIT <b>2, 3</b> (offset first!)"],
  ["SQL Server", "SELECT <b>TOP 3</b> …", "OFFSET 2 ROWS FETCH NEXT 3 ROWS ONLY (2012+, needs ORDER BY)"],
  ["Oracle 12c+, SQL standard (2008)", "FETCH FIRST 3 ROWS ONLY", "OFFSET 2 ROWS FETCH NEXT 3 ROWS ONLY"],
  ["Old Oracle", "WHERE ROWNUM &lt;= 3", "Nested query with ROWNUM (below)"])
+ ul("SQL Server TOP 50 PERCENT on 6 rows returns 3 rows. TOP 1 <b>WITH TIES</b> (SQL Server) and FETCH FIRST 1 ROWS <b>WITH TIES</b> (Oracle, standard) also return rows that tie with the last one.",
     "On the Pay table of section [[d-window]] (Asha and Meena both 70000), ORDER BY salary DESC FETCH FIRST 1 ROWS ONLY returns <b>1</b> row; … WITH TIES returns <b>2</b>.",
     "Paging: page p of size s → OFFSET (p − 1) × s. Page 3 with 10 rows per page → OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY → rows 21–30.")
+ h("Oracle ROWNUM traps")
+ plain("<b>ROWNUM</b> is a number Oracle gives each row <b>as it passes the WHERE clause</b>, starting at 1, <b>before</b> ORDER BY runs. A row gets ROWNUM 2 only after some row has got ROWNUM 1.")
+ code("""
SELECT * FROM Emp WHERE ROWNUM = 1;      -- works: one row
SELECT * FROM Emp WHERE ROWNUM = 2;      -- NO rows: the first row is tested as 1, fails, so nobody ever gets 2
SELECT * FROM Emp WHERE ROWNUM > 1;      -- NO rows, same reason

-- Wrong "top 3 salaries": picks any 3 rows, THEN sorts them
SELECT * FROM Emp WHERE ROWNUM <= 3 ORDER BY salary DESC;

-- Right: sort inside, number outside (and keep NULLs out, since DESC puts them first in Oracle)
SELECT * FROM (SELECT * FROM Emp WHERE salary IS NOT NULL ORDER BY salary DESC)
WHERE ROWNUM <= 3;                       -- Meena, Sara, Asha
""")
+ ul("<b>ROWNUM</b> is temporary, per query. <b>ROWID</b> is the physical address of the row and stays the same while the row stays put.",
     "To get rows 3 to 5 with ROWNUM you need two levels: number the rows in an inner query (SELECT e.*, ROWNUM rn …), then filter WHERE rn BETWEEN 3 AND 5 outside.")
+ trap("Without ORDER BY there is no 'first' row. MySQL LIMIT 2, 3 means skip <b>2</b>, take <b>3</b>. ROWNUM = 2 and ROWNUM &gt; 1 return nothing. In Oracle, ORDER BY salary DESC puts NULL salaries at the <b>top</b>, so a 'highest salary' query can return a NULL.")
)),

S("d-sqlfunc", "CASE, NULL Functions and Built-in String, Number and Date Functions", (
plain("Built-in functions work on <b>one row at a time</b> (single-row or scalar functions), unlike aggregates, which squeeze many rows into one. Exams ask for the exact output of a function call, and for the Oracle vs MySQL names.")
+ h("CASE: if-then-else inside SQL")
+ code("""
-- Searched CASE: any condition
SELECT name,
       CASE WHEN salary >= 60000 THEN 'High'
            WHEN salary >= 40000 THEN 'Mid'
            ELSE 'Low'
       END AS band
FROM Emp;

-- Simple CASE: compares one expression with values (uses =)
SELECT name, CASE dept WHEN 'CS' THEN 'Computer' WHEN 'IT' THEN 'Info Tech' ELSE 'Other' END
FROM Emp;
""")
+ table(["name", "salary", "band"],
  ["Asha", "50000", "Mid"], ["Ravi", "40000", "Mid"], ["Meena", "70000", "High"],
  ["John", "30000", "Low"], ["Sara", "60000", "High"], ["Kabir", "NULL", "<b>Low</b> (every WHEN is UNKNOWN, so ELSE is used)"])
+ ul("CASE checks the WHEN parts <b>top to bottom</b> and stops at the first TRUE one. Meena (70000) is 'High', not 'Mid', even though 70000 &gt;= 40000 too.",
     "With <b>no ELSE</b>, an unmatched row gets <b>NULL</b>. Without the ELSE above, John and Kabir would get NULL.",
     "Simple CASE uses =, so CASE x WHEN NULL THEN … <b>never</b> matches. Write CASE WHEN x IS NULL THEN … instead.",
     "CASE works in SELECT, WHERE, ORDER BY, GROUP BY and inside aggregates: SUM(CASE WHEN dept = 'CS' THEN 1 ELSE 0 END) counts CS rows.",
     "Oracle's older <b>DECODE</b>(dept, 'CS', 'Computer', 'IT', 'Info Tech', 'Other') works like simple CASE, but DECODE treats two NULLs as equal.")
+ h("NULL-handling functions")
+ table(["Function", "Result", "Example → output"],
  ["<b>COALESCE</b>(a, b, c, …) (standard)", "First non-NULL argument", "COALESCE(NULL, NULL, 3, 4) → 3"],
  ["<b>NVL</b>(a, b) (Oracle)", "b if a is NULL, else a", "NVL(salary, 0) → 0 for Kabir"],
  ["IFNULL(a, b) (MySQL), ISNULL(a, b) (SQL Server)", "Same as NVL", "—"],
  ["<b>NVL2</b>(a, x, y) (Oracle)", "x if a is <b>not</b> NULL, else y", "NVL2(salary, 'Paid', 'Unpaid')"],
  ["<b>NULLIF</b>(a, b)", "NULL if a = b, else a", "NULLIF(5, 5) → NULL; NULLIF(5, 3) → 5"])
+ ul("NULLIF is used to avoid division by zero: total / NULLIF(count, 0) gives NULL instead of an error when count is 0.",
     "COALESCE(SUM(x), 0) turns 'no rows' (SUM = NULL) into 0.")
+ h("String functions (results as in Oracle)")
+ table(["Call", "Output", "Why"],
  ["UPPER('dbms'), LOWER('DBMS')", "'DBMS', 'dbms'", "—"],
  ["INITCAP('data base')", "'Data Base'", "First letter of each word in capitals (Oracle)"],
  ["LENGTH('GATE 2027')", "9", "The space counts"],
  ["<b>SUBSTR('DATABASE', 3, 4)</b>", "<b>'TABA'</b>", "Start at position 3 (positions start at <b>1</b>), take 4 characters"],
  ["SUBSTR('DATABASE', -4)", "'BASE'", "Negative start counts from the end"],
  ["INSTR('DATABASE', 'A')", "2", "Position of the first 'A'; 0 if not found"],
  ["INSTR('DATABASE', 'A', 1, 3)", "6", "Third 'A', searching from position 1 (A's are at 2, 4, 6)"],
  ["LPAD('42', 5, '*'), RPAD('42', 5, '0')", "'***42', '42000'", "Pad to length 5 on the left / right"],
  ["TRIM('  hi  '), LTRIM('xxhixx', 'x')", "'hi', 'hixx'", "LTRIM removes from the left only"],
  ["REPLACE('banana', 'an', 'AN')", "'bANANa'", "Every occurrence is replaced"],
  ["'ab' || 'cd', CONCAT('ab', 'cd')", "'abcd'", "|| is the standard operator"])
+ h("Number functions")
+ table(["Call", "Output", "Note"],
  ["ROUND(123.456, 2)", "123.46", "Round to 2 decimals"],
  ["ROUND(123.456, -1)", "120", "Negative = round to tens"],
  ["ROUND(-2.5)", "−3", "Oracle and MySQL round halves away from zero"],
  ["TRUNC(123.456, 1)", "123.4", "Cut, do not round (MySQL: TRUNCATE(123.456, 1))"],
  ["CEIL(4.1), CEIL(−4.1)", "5, −4", "Smallest whole number ≥ x"],
  ["FLOOR(4.9), FLOOR(−4.1)", "4, −5", "Largest whole number ≤ x"],
  ["MOD(10, 3), MOD(−10, 3)", "1, −1", "The sign follows the first number"],
  ["ABS(−7), POWER(2, 10), SQRT(16), SIGN(−5)", "7, 1024, 4, −1", "—"])
+ h("Date functions")
+ ul("Oracle: <b>SYSDATE</b> (current date and time), ADD_MONTHS(d, n), MONTHS_BETWEEN(d1, d2), LAST_DAY(d), NEXT_DAY(d, 'MONDAY'), TO_CHAR(d, 'DD-MM-YYYY'), TO_DATE('29-11-2026', 'DD-MM-YYYY').",
     "Oracle date arithmetic: SYSDATE + 1 = this time tomorrow; d2 − d1 = number of <b>days</b> (may have a fraction because DATE holds time).",
     "ADD_MONTHS('31-JAN-2024', 1) gives <b>29-FEB-2024</b>: when the day does not exist, Oracle uses the last day of the month.",
     "Standard: CURRENT_DATE, CURRENT_TIMESTAMP, <b>EXTRACT</b>(YEAR FROM d), CAST(x AS type).",
     "MySQL: NOW(), CURDATE(), DATEDIFF('2024-03-10', '2024-03-01') = <b>9</b> (first minus second, in days), DATE_ADD(d, INTERVAL 1 MONTH), DATE_FORMAT(d, '%d-%m-%Y').")
+ h("Same task, different names")
+ table(["Task", "Oracle", "MySQL", "SQL Server"],
  ["Join strings", "|| or CONCAT(a, b) (only 2 arguments)", "CONCAT(a, b, …) (|| means OR by default)", "+ or CONCAT"],
  ["Length", "LENGTH", "LENGTH (bytes), CHAR_LENGTH (characters)", "LEN (ignores trailing spaces)"],
  ["Substring", "SUBSTR", "SUBSTR / SUBSTRING", "SUBSTRING"],
  ["Find position", "INSTR(s, sub)", "INSTR(s, sub), LOCATE(sub, s)", "CHARINDEX(sub, s)"],
  ["Replace NULL", "NVL", "IFNULL", "ISNULL"],
  ["Now", "SYSDATE", "NOW()", "GETDATE()"],
  ["Add to a date", "ADD_MONTHS, d + n", "DATE_ADD", "DATEADD"],
  ["If-then", "DECODE, CASE", "IF(cond, a, b), CASE", "IIF, CASE"],
  ["Select without a table", "FROM DUAL (required before 23ai)", "FROM DUAL optional", "No FROM needed"])
+ trap("Oracle: 'abc' || NULL = <b>'abc'</b> (NULL acts like an empty string), but in the standard, PostgreSQL and SQLite it is <b>NULL</b>; MySQL CONCAT('abc', NULL) is also NULL. SUBSTR positions start at 1, not 0. CASE without ELSE gives NULL. NULLIF(a, a) is NULL. ROUND rounds, TRUNC cuts.")
)),

S("d-group", "Aggregate Functions, GROUP BY and HAVING", (
plain("Aggregate functions turn many rows into one value: <b>COUNT, SUM, AVG, MIN, MAX</b>. GROUP BY makes groups, so you get one value per group. HAVING filters those groups.",
      analogy="GROUP BY is like sorting exam answer sheets into piles by school; COUNT tells you how many sheets are in each pile, and HAVING throws away piles that are too small.")
+ p("Using the sample Emp table (section [[d-ddl]]):")
+ code("""
SELECT dept, COUNT(*), COUNT(salary), AVG(salary)
FROM Emp
GROUP BY dept
HAVING COUNT(*) > 1;
""")
+ table(["dept", "COUNT(*)", "COUNT(salary)", "AVG(salary)"],
  ["CS", "3", "2", "60000 (= 120000 / 2, NULL ignored)"],
  ["IT", "2", "2", "35000"])
+ p("HR has only one row, so HAVING removes it.")
+ h("The COUNT family on Emp")
+ table(["Expression", "Value", "Reason"],
  ["COUNT(*)", "<b>6</b>", "Counts rows, NULLs or not"],
  ["COUNT(1), COUNT('x')", "6", "Same as COUNT(*): the constant is never NULL"],
  ["COUNT(salary)", "<b>5</b>", "Skips Kabir's NULL"],
  ["COUNT(dept)", "6", "No NULL in dept"],
  ["COUNT(DISTINCT dept)", "<b>3</b>", "CS, IT, HR"],
  ["COUNT(NULL)", "0", "Every value is NULL"],
  ["SUM(salary)", "250000", "—"],
  ["AVG(salary)", "<b>50000</b>", "250000 / <b>5</b>, not / 6"])
+ h("Rules")
+ ul("<b>COUNT(*)</b> counts every row, including rows with NULLs. <b>COUNT(column)</b> skips NULLs. COUNT(DISTINCT column) counts distinct non-NULL values.",
     "SUM, AVG, MIN and MAX <b>ignore NULLs</b>. SUM(DISTINCT x) and AVG(DISTINCT x) first remove duplicates.",
     "On an <b>empty</b> table or group: COUNT gives <b>0</b>; SUM, AVG, MIN and MAX give <b>NULL</b>.",
     "Every column in SELECT must either be inside an aggregate or appear in GROUP BY. (SQL:1999 also allows a column that is functionally dependent on the grouped key, e.g. grouping by a primary key; PostgreSQL and MySQL 5.7+ support this.)",
     "GROUP BY puts all NULLs in one group.",
     "GROUP BY a, b makes one group per distinct (a, b) pair.",
     "WHERE filters <b>rows before</b> grouping; HAVING filters <b>groups after</b> grouping. HAVING without GROUP BY treats the whole table as one group.",
     "HAVING may use an aggregate that is not in SELECT: … GROUP BY dept HAVING MAX(salary) &gt; 60000 is fine.",
     "A condition on a grouping column (dept &lt;&gt; 'HR') can go in WHERE or HAVING with the same result, but WHERE is faster because rows are dropped before grouping.",
     "MIN and MAX also work on text and dates: MIN(name) = 'Asha' (alphabetical).")
+ example("T(x) = {1, 2, 2, NULL}: SUM(x) = 5, SUM(DISTINCT x) = <b>3</b>, AVG(x) = 5 / 3 ≈ 1.67, AVG(DISTINCT x) = 3 / 2 = <b>1.5</b>, COUNT(DISTINCT x) = 2.", "Worked example: DISTINCT inside aggregates")
+ example("SELECT dept, COUNT(*) FROM Emp WHERE salary &gt; 45000 GROUP BY dept.<br>"
          "WHERE keeps Asha (CS), Meena (CS), Sara (HR). Result: CS 2, HR 1 → <b>2 rows</b>. "
          "IT does <b>not</b> appear with 0; it disappears, because no IT row reached GROUP BY.<br>"
          "To show IT with 0, count conditionally: SELECT dept, COUNT(CASE WHEN salary &gt; 45000 THEN 1 END) FROM Emp GROUP BY dept → CS 2, HR 1, <b>IT 0</b> (3 rows).", "Worked example: groups that vanish")
+ example("SELECT COUNT(*), SUM(salary) FROM Emp WHERE dept = 'Sales' → <b>1 row</b>: (0, NULL). An aggregate with no GROUP BY always returns exactly one row.<br>"
          "SELECT dept, COUNT(*) FROM Emp WHERE dept = 'Sales' GROUP BY dept → <b>0 rows</b>. With GROUP BY there are no groups to report.", "Worked example: empty input")
+ h("Illegal and product-specific queries")
+ code("""
SELECT dept, name, MAX(salary) FROM Emp GROUP BY dept;
-- Standard / Oracle: ERROR (ORA-00979 not a GROUP BY expression): name is neither grouped nor aggregated.
-- MySQL with ONLY_FULL_GROUP_BY off (old default): runs and shows SOME name from each group.
-- SQLite: runs and shows the name from the row that has the MAX.

SELECT MAX(AVG(salary)) FROM Emp GROUP BY dept;
-- Oracle only: nested aggregate allowed, gives 60000. Elsewhere use a derived table:
SELECT MAX(avg_sal) FROM (SELECT AVG(salary) AS avg_sal FROM Emp GROUP BY dept) t;
""")
+ p("Ranking functions (ROW_NUMBER, RANK, DENSE_RANK) are covered with other window functions in section [[d-window]]; subtotals and grand totals (ROLLUP, CUBE) in section [[d-rollup]].")
+ trap("AVG(salary) is not SUM(salary) / COUNT(*) when there are NULLs: it divides by COUNT(salary). COUNT(*) never ignores rows, even if every column is NULL. An aggregate without GROUP BY gives 1 row even on an empty table; with GROUP BY it gives 0 rows. Groups emptied by WHERE vanish, they do not show 0.")
)),

S("d-rollup", "ROLLUP, CUBE and GROUPING SETS", (
plain("Reports often need <b>subtotals</b> and a <b>grand total</b> as well as the normal group rows. ROLLUP, CUBE and GROUPING SETS (SQL:1999) produce all of them in one query instead of several queries joined with UNION ALL. They are the SQL side of the OLAP roll-up operation in section [[d-olap]].",
      analogy="A shop's bill shows each item, then a subtotal per category, then the grand total at the bottom. ROLLUP builds exactly that bill.")
+ p("Table R(region, product, amt):")
+ table(["region", "product", "amt"], ["N", "A", "10"], ["N", "B", "20"], ["S", "A", "30"], ["S", "B", "40"])
+ code("""
SELECT region, product, SUM(amt)
FROM R
GROUP BY ROLLUP (region, product);
-- MySQL form: GROUP BY region, product WITH ROLLUP
""")
+ table(["region", "product", "SUM(amt)", "Row type"],
  ["N", "A", "10", "detail"], ["N", "B", "20", "detail"], ["N", "NULL", "<b>30</b>", "subtotal for N"],
  ["S", "A", "30", "detail"], ["S", "B", "40", "detail"], ["S", "NULL", "<b>70</b>", "subtotal for S"],
  ["NULL", "NULL", "<b>100</b>", "grand total"])
+ p("<b>7 rows</b> = 4 (region, product) groups + 2 region subtotals + 1 grand total.")
+ h("CUBE: every combination")
+ p("GROUP BY CUBE (region, product) gives all 7 rows above <b>plus</b> the product subtotals (NULL, A, 40) and (NULL, B, 60) → <b>9 rows</b>.")
+ h("GROUPING SETS: pick exactly the groups you want")
+ code("""
SELECT region, product, SUM(amt)
FROM R
GROUP BY GROUPING SETS ((region), (product));
""")
+ table(["region", "product", "SUM(amt)"], ["N", "NULL", "30"], ["S", "NULL", "70"], ["NULL", "A", "40"], ["NULL", "B", "60"])
+ p("4 rows: region totals and product totals only, no detail rows and no grand total. The empty set () means 'grand total'.")
+ h("Which groups each one makes")
+ table(["Clause", "Grouping sets produced", "How many sets for n columns"],
  ["GROUP BY a, b", "(a, b)", "1"],
  ["<b>ROLLUP</b>(a, b, c)", "(a, b, c), (a, b), (a), ()", "<b>n + 1</b>"],
  ["<b>CUBE</b>(a, b, c)", "All subsets: (a,b,c), (a,b), (a,c), (b,c), (a), (b), (c), ()", "<b>2<sup>n</sup></b>"],
  ["GROUPING SETS ((a), (b))", "Exactly (a) and (b)", "As listed"],
  ["GROUP BY a, ROLLUP(b)", "(a, b), (a): no grand total", "—"])
+ ul("Number of <b>rows</b> = sum, over each grouping set, of the number of distinct value combinations. For R: ROLLUP = 4 + 2 + 1 = 7; CUBE = 4 + 2 + 2 + 1 = 9.",
     "<b>Order matters for ROLLUP</b>: ROLLUP(product, region) gives product subtotals, not region subtotals. Order does not matter for CUBE (same groups, different row order).",
     "The NULLs in subtotal rows are 'all values', not real NULLs. The function <b>GROUPING(col)</b> returns 1 when the NULL means 'all' and 0 otherwise. GROUPING_ID (Oracle, SQL Server) packs these bits into one number.",
     "Support: Oracle, SQL Server, PostgreSQL 9.5+ and DB2 have all three; MySQL has only WITH ROLLUP; SQLite has none.")
+ trap("ROLLUP on n columns gives n + 1 grouping levels; CUBE gives 2<sup>n</sup>. CUBE(a, b) = GROUPING SETS ((a, b), (a), (b), ()). In ROLLUP the column order changes the result; in CUBE it does not. Use GROUPING() to tell a subtotal NULL from a data NULL.")
)),

S("d-null", "NULL and Three-Valued Logic: SQL Output Questions", (
plain("<b>NULL</b> means 'unknown' or 'not applicable'. It is not zero and not an empty string. Any comparison with NULL gives <b>UNKNOWN</b>, not TRUE or FALSE. WHERE, ON and HAVING keep a row only when the condition is <b>TRUE</b>.",
      analogy="If a student's marks are not yet entered, you cannot say they passed, and you cannot say they failed. The honest answer is 'unknown'. SQL answers the same way.")
+ h("Truth tables")
+ table(["A", "B", "A AND B", "A OR B"],
  ["TRUE", "UNKNOWN", "UNKNOWN", "TRUE"],
  ["FALSE", "UNKNOWN", "FALSE", "UNKNOWN"],
  ["UNKNOWN", "UNKNOWN", "UNKNOWN", "UNKNOWN"])
+ table(["A", "NOT A"], ["TRUE", "FALSE"], ["FALSE", "TRUE"], ["UNKNOWN", "UNKNOWN"])
+ p("Easy way to remember: treat TRUE = 1, UNKNOWN = ½, FALSE = 0. AND takes the <b>minimum</b>, OR takes the <b>maximum</b>, NOT x = 1 − x.")
+ h("Rules that produce trick questions")
+ ul("NULL = NULL is UNKNOWN, so WHERE x = NULL returns <b>no rows</b>. Use IS NULL.",
     "Arithmetic with NULL gives NULL: 5 + NULL = NULL, NULL * 0 = NULL.",
     "<b>x NOT IN (1, 2, NULL)</b> is never TRUE, so it returns <b>no rows</b>, because x &lt;&gt; NULL is UNKNOWN.",
     "x IN (1, 2, NULL) still works for x = 1 or 2 (TRUE OR UNKNOWN = TRUE); for x = 3 it is UNKNOWN.",
     "x NOT IN (<i>empty subquery</i>) is <b>TRUE</b> for every row, even when x is NULL.",
     "<b>UNION, INTERSECT, EXCEPT, DISTINCT and GROUP BY treat NULLs as equal</b> to each other, unlike =.",
     "<b>Joins do not</b>: a row whose join column is NULL never matches anything in an inner join, not even another NULL.",
     "Null-safe comparison: x IS DISTINCT FROM y / IS NOT DISTINCT FROM (standard, PostgreSQL); &lt;=&gt; in MySQL; IS / IS NOT in SQLite.",
     "A primary key column can never be NULL; a UNIQUE column can.",
     "A CHECK constraint accepts UNKNOWN (section [[d-constraints]]).",
     "COALESCE(a, b, c) returns the first non-NULL value; NVL (Oracle) and IFNULL (MySQL) do the same for two values (section [[d-sqlfunc]]).")
+ example("On Emp: WHERE salary &gt; 40000 → 3 rows (Asha, Meena, Sara). WHERE NOT (salary &gt; 40000) → 2 rows (Ravi, John). "
          "WHERE salary &gt; 40000 <b>OR</b> salary &lt;= 40000 → <b>5 rows, not 6</b>. Kabir is in none of them, because for him every part is UNKNOWN. "
          "'A condition OR its opposite' is not always TRUE in SQL.", "Worked example: the missing row")
+ example("Table T(x) = {1, 2, 2, NULL}. COUNT(*) = <b>4</b>; COUNT(x) = <b>3</b>; COUNT(DISTINCT x) = <b>2</b>; SUM(x) = <b>5</b>; AVG(x) = 5 / 3 ≈ <b>1.67</b>. "
          "SELECT * FROM T WHERE x &lt;&gt; 2 returns <b>1 row</b> (only 1; NULL &lt;&gt; 2 is UNKNOWN). SELECT DISTINCT x returns <b>3 rows</b> (1, 2, NULL).")
+ example("T(x) = {1, 2, 3} and U(y) = {2, NULL}. SELECT x FROM T WHERE x NOT IN (SELECT y FROM U) returns <b>0 rows</b>. "
          "With NOT EXISTS (… WHERE y = x) it returns <b>1 and 3</b>, because NOT EXISTS does not get confused by NULL.")
+ example("N(x) = {1, NULL, 2}. SELECT … FROM N a JOIN N b ON a.x = b.x → <b>2 rows</b> (1–1 and 2–2); the NULL row does not join with itself. "
          "But SELECT x FROM N UNION SELECT x FROM N → <b>3 rows</b> (1, 2, NULL): UNION treats the two NULLs as duplicates.", "Worked example: NULL in joins vs set operations")
+ h("Three ways to write 'not in the other table'")
+ table(["Form", "If the other column has a NULL", "Safe?"],
  ["WHERE x NOT IN (SELECT y FROM U)", "Returns <b>nothing</b>", "No (add WHERE y IS NOT NULL inside)"],
  ["WHERE NOT EXISTS (SELECT 1 FROM U WHERE U.y = T.x)", "Works correctly", "Yes"],
  ["T LEFT JOIN U ON U.y = T.x WHERE U.y IS NULL", "Works correctly (anti-join)", "Yes"])
+ ul("SUM of a column that is entirely NULL (or of no rows) is NULL, not 0.",
     "MAX, MIN and AVG of no rows are NULL; COUNT is 0.",
     "In ORDER BY, NULLs come first or last depending on the product (section [[d-orderby]]).",
     "Oracle stores the empty string '' as NULL, so in Oracle LENGTH('') is NULL, not 0.")
+ trap("The most-asked NULL question: <b>NOT IN with a NULL in the list returns nothing</b>. Second most: AVG ignores NULLs and so does COUNT(column), but COUNT(*) does not. Third: 'x &gt; 5 OR x &lt;= 5' misses the NULL rows. GROUP BY and UNION treat NULLs as equal; = and joins do not.")
)),

S("d-join", "Joins in SQL and Set Operations", (
plain("A join combines rows from two tables using a matching column. The kind of join decides what happens to rows that have <b>no match</b>.",
      analogy="Matching students to hostel rooms: an inner join lists only students who got a room; a left join lists every student, with 'no room' for some; a full join also lists empty rooms.")
+ p("Emp2(eid, name, did): (1, Asha, 10), (2, Ravi, 20), (3, Meena, NULL), (4, John, 10). Dept(did, dname): (10, CS), (20, IT), (30, HR).")
+ code("""
SELECT e.name, d.dname
FROM Emp2 e INNER JOIN Dept d ON e.did = d.did;
""")
+ table(["Join", "Rows returned", "Count"],
  ["<b>INNER JOIN</b>", "Only matches: Asha–CS, Ravi–IT, John–CS", "<b>3</b>"],
  ["<b>LEFT OUTER JOIN</b>", "All Emp2 rows; Meena gets dname NULL", "<b>4</b>"],
  ["<b>RIGHT OUTER JOIN</b>", "All Dept rows; HR gets name NULL", "<b>4</b>"],
  ["<b>FULL OUTER JOIN</b>", "Matches + Meena + HR", "<b>5</b>"],
  ["<b>CROSS JOIN</b>", "Every pair", "4 × 3 = <b>12</b>"],
  ["NATURAL JOIN", "Inner join on all same-named columns (here did), one copy kept", "3"])
+ p("FULL OUTER JOIN output in full:")
+ table(["name", "dname"], ["Asha", "CS"], ["Ravi", "IT"], ["Meena", "NULL"], ["John", "CS"], ["NULL", "HR"])
+ ul("<b>Self join</b>: a table joined with itself using aliases, e.g. employees and their managers in the same table (section [[d-sqlpatterns]]).",
     "<b>Equi join</b> uses =; <b>non-equi (theta) join</b> uses &lt;, &gt;, BETWEEN, etc. Example: Emp JOIN Grade ON salary BETWEEN low AND high.",
     "<b>USING (did)</b> joins on the named column only and shows it once; NATURAL JOIN uses <b>every</b> column with the same name, which can surprise you if both tables also have, say, a 'name' column.",
     "A NATURAL JOIN between tables with <b>no</b> common column becomes a CROSS JOIN.",
     "Old-style join: FROM Emp2 e, Dept d WHERE e.did = d.did. Forgetting the WHERE gives a Cartesian product.",
     "Oracle's old outer-join mark: WHERE e.did = d.did<b>(+)</b> is a <b>left</b> join of e; the (+) goes on the side that may be missing.",
     "LEFT JOIN = RIGHT JOIN with the tables swapped. MySQL has no FULL OUTER JOIN; it is written as LEFT JOIN UNION RIGHT JOIN.")
+ h("ON vs WHERE in an outer join")
+ code("""
-- Condition in ON: still a left join, every Emp2 row survives
SELECT e.name, d.dname FROM Emp2 e
LEFT JOIN Dept d ON e.did = d.did AND d.dname = 'CS';

-- Condition in WHERE: runs after the join and throws away the NULL rows
SELECT e.name, d.dname FROM Emp2 e
LEFT JOIN Dept d ON e.did = d.did
WHERE d.dname = 'CS';
""")
+ table(["Query", "Result", "Rows"],
  ["ON … AND d.dname = 'CS'", "Asha–CS, Ravi–NULL, Meena–NULL, John–CS", "<b>4</b>"],
  ["WHERE d.dname = 'CS'", "Asha–CS, John–CS", "<b>2</b> (behaves like an inner join)"])
+ h("Duplicates multiply in joins")
+ example("A(k) = {1, 1, 2}, B(k) = {1, 1, 1, 3}. Key 1 appears 2 times in A and 3 times in B, so it makes 2 × 3 = 6 pairs.<br>"
          "• A INNER JOIN B ON A.k = B.k → <b>6 rows</b><br>"
          "• A LEFT JOIN B → 6 + 1 (the unmatched 2) = <b>7 rows</b><br>"
          "• A FULL JOIN B → 6 + 1 + 1 (the unmatched 3) = <b>8 rows</b>", "Worked example: how many rows?")
+ table(["R has m rows, S has n rows (both ≥ 1)", "Minimum rows", "Maximum rows"],
  ["CROSS JOIN", "m × n", "m × n"],
  ["INNER / NATURAL JOIN", "0 (nothing matches)", "m × n (all have the same key)"],
  ["LEFT OUTER JOIN", "m", "m × n"],
  ["FULL OUTER JOIN", "max(m, n)", "the larger of m × n and m + n"])
+ p("If the join column is a <b>primary key</b> of S, each R row matches at most one S row, so R INNER JOIN S has at most m rows and R LEFT JOIN S has <b>exactly</b> m rows.")
+ h("Semi-join and anti-join")
+ ul("<b>Semi-join</b>: rows of R that have <b>at least one</b> match in S, each R row shown once. Written with EXISTS or IN (a plain join could repeat rows).",
     "<b>Anti-join</b>: rows of R with <b>no</b> match. SELECT d.dname FROM Dept d LEFT JOIN Emp2 e ON e.did = d.did WHERE e.eid IS NULL → <b>HR</b> (the department with no employee).")
+ h("Set operations (columns must be union-compatible)")
+ table(["Operator", "Result", "Duplicates"],
  ["<b>UNION</b>", "Rows in either query", "<b>Removed</b>"],
  ["<b>UNION ALL</b>", "Rows in either query", "<b>Kept</b> (faster, no sorting)"],
  ["INTERSECT", "Rows in both", "Removed"],
  ["<b>EXCEPT</b> (standard) / <b>MINUS</b> (Oracle)", "Rows in the first but not the second", "Removed"],
  ["INTERSECT ALL / EXCEPT ALL", "Bag versions: keep counts", "Kept by count (PostgreSQL, standard)"])
+ example("A = {1, 1, 2, 3}, B = {2, 3, 3, 4}. A UNION B = {1, 2, 3, 4} → <b>4 rows</b>. A UNION ALL B → <b>8 rows</b>. A INTERSECT B = {2, 3} → <b>2</b>. A EXCEPT B = {1} → <b>1</b>.<br>"
          "Bag versions: A INTERSECT ALL B keeps min(count in A, count in B) of each value → {2, 3} → 2 rows. "
          "A EXCEPT ALL B keeps (count in A − count in B) → 1 appears 2 − 0 = 2 times, 3 appears 1 − 2 → 0 times → {1, 1} → <b>2 rows</b>.")
+ ul("Both queries must have the <b>same number of columns</b> with compatible types, in the same order. Column names come from the <b>first</b> query.",
     "ORDER BY may appear only once, after the last query.",
     "B EXCEPT A is not the same as A EXCEPT B: here B EXCEPT A = {4}.",
     "In the standard (and PostgreSQL, SQL Server), INTERSECT is done before UNION and EXCEPT. Oracle gives all set operators equal priority and runs them left to right. Use brackets to be safe.",
     "A join adds <b>columns</b> side by side; a UNION adds <b>rows</b> one below the other.")
+ trap("A LEFT JOIN returns <b>at least</b> as many rows as the left table (more if a row matches several). A WHERE condition on the right table turns a LEFT JOIN into an inner join. UNION removes duplicates; UNION ALL does not. MINUS is Oracle's name for EXCEPT. Rows with NULL in the join column never match.")
)),

S("d-sub", "Subqueries: IN, EXISTS, ANY, ALL and Correlated Queries", (
plain("A <b>subquery</b> (nested query) is a SELECT inside another statement. A <b>correlated</b> subquery uses a column from the outer query, so it runs again for <b>every outer row</b>.",
      analogy="A normal subquery is like checking the class average once and comparing everyone with it. A correlated subquery is like checking each student against the average of <i>their own</i> section, so you recompute for each student.")
+ code("""
-- 1. Employees earning more than the company average (simple subquery)
SELECT name FROM Emp
WHERE salary > (SELECT AVG(salary) FROM Emp);

-- 2. Employees earning more than THEIR department's average (correlated)
SELECT name FROM Emp e
WHERE salary > (SELECT AVG(salary) FROM Emp x WHERE x.dept = e.dept);

-- 3. Departments that have at least one employee (EXISTS)
SELECT dname FROM Dept d
WHERE EXISTS (SELECT 1 FROM Emp2 e WHERE e.did = d.did);
""")
+ p("On the Emp table, query 1 (average 50000) returns Meena and Sara. Query 2 returns Meena (CS average 60000) and Ravi (IT average 35000). Sara is alone in HR, so she equals her department's average but does not exceed it. Query 3 returns CS and IT.")
+ h("How the correlated query 2 runs, row by row")
+ table(["Outer row", "Inner query computes", "Test", "Kept?"],
  ["Asha (CS, 50000)", "AVG of CS = 60000", "50000 &gt; 60000", "No"],
  ["Ravi (IT, 40000)", "AVG of IT = 35000", "40000 &gt; 35000", "<b>Yes</b>"],
  ["Meena (CS, 70000)", "60000", "70000 &gt; 60000", "<b>Yes</b>"],
  ["John (IT, 30000)", "35000", "30000 &gt; 35000", "No"],
  ["Sara (HR, 60000)", "60000", "60000 &gt; 60000", "No"],
  ["Kabir (CS, NULL)", "60000", "NULL &gt; 60000 → UNKNOWN", "No"])
+ h("Kinds of subquery")
+ table(["Kind", "Returns", "Where used", "Example"],
  ["<b>Scalar</b>", "One row, one column", "Anywhere a value fits: SELECT list, WHERE, SET", "(SELECT MAX(salary) FROM Emp)"],
  ["Row", "One row, several columns", "WHERE (a, b) = (…)", "WHERE (dept, salary) = (SELECT …)"],
  ["<b>Table / multi-row</b>", "Many rows", "With IN, ANY, ALL, EXISTS", "WHERE dept IN (SELECT …)"],
  ["<b>Derived table</b> (inline view)", "A table", "In FROM; needs an alias in most products", "FROM (SELECT dept, AVG(salary) a FROM Emp GROUP BY dept) t"],
  ["<b>Correlated</b>", "Depends on the outer row", "WHERE, SELECT list, HAVING", "Query 2 above"])
+ ul("A scalar subquery that returns <b>more than one row</b> is a run-time error (Oracle ORA-01427 'single-row subquery returns more than one row'). WHERE salary = (SELECT salary FROM Emp WHERE dept = 'CS') fails; use IN.",
     "A scalar subquery that returns <b>no row</b> gives NULL.",
     "A subquery in the SELECT list: SELECT name, (SELECT COUNT(*) FROM Emp x WHERE x.dept = e.dept) AS dept_size FROM Emp e → Asha 3, Ravi 2, Meena 3, John 2, Sara 1, Kabir 3.",
     "A subquery can use columns of the outer query, but the outer query cannot see columns of the subquery (unless it is a derived table in FROM).")
+ h("Comparison operators with subqueries")
+ table(["Form", "Means", "Same as (when no NULLs and not empty)"],
  ["x <b>IN</b> (subquery)", "x equals some value", "x = ANY (…)"],
  ["x <b>NOT IN</b> (subquery)", "x equals no value (careful with NULL)", "x &lt;&gt; ALL (…)"],
  ["x &gt; <b>ANY</b> / SOME (…)", "x is greater than <b>at least one</b> value", "x &gt; MIN(…)"],
  ["x &gt; <b>ALL</b> (…)", "x is greater than <b>every</b> value", "x &gt; MAX(…)"],
  ["x &lt; ALL (…)", "x is smaller than every value", "x &lt; MIN(…)"],
  ["x &lt; ANY (…)", "x is smaller than at least one value", "x &lt; MAX(…)"],
  ["<b>EXISTS</b> (subquery)", "The subquery returns at least one row", "—"])
+ example("IT salaries are {40000, 30000}.<br>"
          "• salary &gt; ALL (IT) = more than 40000 → Asha, Meena, Sara → <b>3 rows</b><br>"
          "• salary &gt; ANY (IT) = more than 30000 → Asha, Ravi, Meena, Sara → <b>4 rows</b><br>"
          "CS salaries are {50000, 70000, NULL}.<br>"
          "• salary &gt; ANY (CS) → more than 50000 → Meena, Sara → <b>2 rows</b> (one TRUE is enough)<br>"
          "• salary &gt; ALL (CS) → <b>0 rows</b>: every comparison with the NULL is UNKNOWN, so ALL can never be TRUE<br>"
          "No 'Sales' employees exist (empty subquery).<br>"
          "• salary &gt; ALL (Sales) → <b>all 6 rows</b>, even Kabir: ALL over an empty set is TRUE<br>"
          "• salary &gt; (SELECT MAX(salary) … 'Sales') → <b>0 rows</b>, because MAX of nothing is NULL", "Worked example: ANY and ALL, including the edge cases")
+ ul("x &gt; ALL (<i>empty set</i>) is <b>TRUE</b>; x &gt; ANY (<i>empty set</i>) is <b>FALSE</b>.",
     "EXISTS only checks whether rows exist, so SELECT * or SELECT 1 inside makes no difference. EXISTS is never UNKNOWN: it is TRUE or FALSE.",
     "SQLite does not support ANY / ALL; Oracle, PostgreSQL, MySQL and SQL Server do.")
+ h("IN vs EXISTS")
+ table(["", "IN (subquery)", "EXISTS (correlated subquery)"],
  ["Checks", "Is the value in the list?", "Does at least one matching row exist?"],
  ["NULL in the subquery", "NOT IN breaks (returns nothing)", "NOT EXISTS is safe"],
  ["Usually better when", "The subquery result is small", "The outer table is small and the inner one is indexed"],
  ["Stops early?", "Builds the whole list (optimisers may rewrite)", "Stops at the first match"])
+ p("Modern optimisers often turn both into the same semi-join plan, but the NULL difference in NOT IN vs NOT EXISTS is about <b>meaning</b>, not speed, and never goes away.")
+ p("Nth highest salary, duplicates, 'more than the manager' and relational division with NOT EXISTS are in section [[d-sqlpatterns]]. The WITH clause (CTE) is in section [[d-cte]].")
+ trap("&gt; ANY means 'more than the <b>smallest</b>'; &gt; ALL means 'more than the <b>largest</b>'. = ANY is the same as IN. A NULL in the list makes &gt; ALL and NOT IN return nothing. ALL over an empty set is TRUE. A correlated subquery cannot run on its own, because it needs the outer row.")
)),

S("d-cte", "CTEs (WITH) and Recursive Queries", (
plain("A <b>CTE</b> (Common Table Expression) is a named temporary result written with <b>WITH</b> at the start of a query. It exists only for that one statement. It makes long queries readable, like naming a step in a calculation.",
      analogy="A CTE is like rough work on the side of your answer sheet: you work out 'department averages' once, give it a name, and use it in the final answer.")
+ code("""
WITH dept_avg AS (
  SELECT dept, AVG(salary) AS avg_sal
  FROM Emp
  GROUP BY dept
)
SELECT e.name, e.salary, d.avg_sal
FROM Emp e JOIN dept_avg d ON e.dept = d.dept
WHERE e.salary > d.avg_sal;          -- Ravi (40000 > 35000), Meena (70000 > 60000)
""")
+ ul("Several CTEs: WITH a AS (…), b AS (SELECT … FROM a) SELECT …; a later CTE can use an earlier one.",
     "A CTE can be used <b>more than once</b> in the main query; a derived table would have to be written again each time.",
     "Support: Oracle 9i+ (as 'subquery factoring'), SQL Server 2005+, PostgreSQL, MySQL 8.0+, SQLite.")
+ table(["", "Derived table (in FROM)", "CTE (WITH)", "View"],
  ["Has a name?", "Only an alias", "Yes", "Yes"],
  ["Lives for", "One query", "One statement", "Until dropped (stored in the catalogue)"],
  ["Reusable within the query?", "No", "Yes", "Yes"],
  ["Can be recursive?", "No", "<b>Yes</b>", "Only by wrapping a recursive CTE"])
+ h("Recursive CTE")
+ plain("A <b>recursive CTE</b> refers to itself. It is the SQL way to walk a <b>hierarchy</b> (manager → employee, category → sub-category, part → sub-part) whose depth you do not know. It has two parts joined by <b>UNION ALL</b>: the <b>anchor</b> (starting rows) and the <b>recursive member</b> (how to get the next level from the previous one). It stops when the recursive member adds no new rows.")
+ p("Staff table (mgr = the eid of the manager):")
+ STAFF
+ code("""
WITH RECURSIVE chain (eid, name, lvl, path) AS (
  SELECT eid, name, 1, name                    -- anchor: the top boss
  FROM Staff WHERE mgr IS NULL
  UNION ALL
  SELECT s.eid, s.name, c.lvl + 1, c.path || ' > ' || s.name   -- next level down
  FROM Staff s JOIN chain c ON s.mgr = c.eid
)
SELECT * FROM chain ORDER BY lvl, eid;
""")
+ table(["eid", "name", "lvl", "path"],
  ["1", "Asha", "1", "Asha"],
  ["2", "Ravi", "2", "Asha &gt; Ravi"],
  ["3", "Meena", "2", "Asha &gt; Meena"],
  ["4", "John", "3", "Asha &gt; Ravi &gt; John"],
  ["5", "Sara", "3", "Asha &gt; Ravi &gt; Sara"],
  ["6", "Kabir", "4", "Asha &gt; Ravi &gt; John &gt; Kabir"])
+ example("Round 0 (anchor): {Asha}. Round 1: people whose mgr is Asha → {Ravi, Meena}. Round 2: people whose mgr is Ravi or Meena → {John, Sara}. "
          "Round 3: mgr is John or Sara → {Kabir}. Round 4: nobody reports to Kabir → <b>no new rows, stop</b>. Total <b>6 rows</b>, 4 levels.", "Worked example: how it runs")
+ code("""
-- Everyone under Ravi (direct and indirect): John, Sara, Kabir
WITH RECURSIVE sub (eid, name) AS (
  SELECT eid, name FROM Staff WHERE mgr = 2
  UNION ALL
  SELECT s.eid, s.name FROM Staff s JOIN sub ON s.mgr = sub.eid
)
SELECT name FROM sub;

-- Numbers 1 to 5 (no table needed); SELECT SUM(i) FROM n would give 15
WITH RECURSIVE n (i) AS (
  SELECT 1
  UNION ALL
  SELECT i + 1 FROM n WHERE i < 5
)
SELECT i FROM n;
""")
+ ul("The recursive member must have a stopping condition (WHERE i &lt; 5, or running out of children). If the data has a <b>cycle</b> (A manages B, B manages A), it loops for ever. SQL Server stops after 100 levels by default (OPTION (MAXRECURSION n)); PostgreSQL and Oracle offer a CYCLE clause.",
     "The keyword RECURSIVE is required in PostgreSQL, MySQL and SQLite; Oracle (11g R2+) and SQL Server write plain WITH.",
     "Walking <b>up</b> from Kabir instead (join on s.eid = up.mgr) gives Kabir, John, Ravi, Asha.")
+ h("Oracle's older CONNECT BY")
+ code("""
SELECT LEVEL, name
FROM Staff
START WITH mgr IS NULL            -- the root row(s)
CONNECT BY PRIOR eid = mgr;       -- a child's mgr = its parent's eid
""")
+ p("LEVEL is 1 for the root. PRIOR marks the parent side. Writing CONNECT BY eid = PRIOR mgr walks the other way (upwards). SYS_CONNECT_BY_PATH(name, '/') builds the path.")
+ trap("A CTE lasts for one statement only; a view is stored. A recursive CTE = anchor UNION ALL recursive part, and stops when a round adds no rows. In CONNECT BY PRIOR eid = mgr, the PRIOR side is the parent, so it goes top-down.")
)),

S("d-window", "Window (Analytic) Functions: Ranking, LAG/LEAD and Running Totals", (
plain("A <b>window function</b> computes a value from a group of related rows (the <b>window</b>) but, unlike GROUP BY, it <b>keeps every row</b>. It is written function(…) <b>OVER</b> (PARTITION BY … ORDER BY … frame). Added in SQL:2003; Oracle calls them analytic functions. MySQL has them from 8.0.",
      analogy="GROUP BY is like reading out only each class's average. A window function is like writing each class's average next to every student's name on the full list.")
+ p("Table Pay (note the tie at 70000):")
+ PAY
+ h("Ranking")
+ code("""
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS rn,
       RANK()       OVER (ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS drnk,
       NTILE(3)     OVER (ORDER BY salary DESC) AS bucket
FROM Pay;
""")
+ table(["name", "salary", "ROW_NUMBER", "RANK", "DENSE_RANK", "NTILE(3)"],
  ["Asha", "70000", "1", "1", "1", "1"],
  ["Meena", "70000", "2", "1", "1", "1"],
  ["Sara", "60000", "3", "<b>3</b>", "<b>2</b>", "2"],
  ["Kabir", "50000", "4", "4", "3", "2"],
  ["Ravi", "40000", "5", "5", "4", "3"],
  ["John", "30000", "6", "6", "5", "3"])
+ table(["Function", "Rule", "For values 100, 100, 90"],
  ["ROW_NUMBER()", "1, 2, 3, … always unique; among ties the order is arbitrary (Asha and Meena may swap)", "1, 2, 3"],
  ["<b>RANK()</b>", "Ties share a rank, then a <b>gap</b> (next rank = 1 + number of rows ahead)", "1, 1, <b>3</b>"],
  ["<b>DENSE_RANK()</b>", "Ties share a rank, <b>no gap</b>", "1, 1, <b>2</b>"],
  ["NTILE(k)", "Splits rows into k nearly equal buckets; earlier buckets get the extra rows", "—"],
  ["PERCENT_RANK()", "(RANK − 1) / (rows − 1), from 0 to 1", "0, 0, 1"],
  ["CUME_DIST()", "(rows with value ≤ this one in sort order) / rows", "0.67, 0.67, 1"])
+ p("NTILE(4) on these 6 rows gives 1, 1, 2, 2, 3, 4: 6 = 4 × 1 + 2, so the first 2 buckets get 2 rows each and the last 2 get 1.")
+ h("PARTITION BY: restart for each group")
+ code("""
SELECT name, dept, salary,
       RANK()      OVER (PARTITION BY dept ORDER BY salary DESC) AS rank_in_dept,
       SUM(salary) OVER (PARTITION BY dept)                      AS dept_total
FROM Pay;
""")
+ table(["name", "dept", "salary", "rank_in_dept", "dept_total"],
  ["Asha", "CS", "70000", "1", "190000"],
  ["Meena", "CS", "70000", "1", "190000"],
  ["Kabir", "CS", "50000", "3", "190000"],
  ["Sara", "HR", "60000", "1", "60000"],
  ["Ravi", "IT", "40000", "1", "70000"],
  ["John", "IT", "30000", "2", "70000"])
+ table(["", "GROUP BY dept", "OVER (PARTITION BY dept)"],
  ["Rows out", "One per group: <b>3</b>", "One per input row: <b>6</b>"],
  ["Can show name next to the total?", "No (name is not grouped)", "Yes"],
  ["Where allowed", "Its own clause", "Only in SELECT and ORDER BY"])
+ h("LAG, LEAD and running totals")
+ p("Sales(mon_no, mon, amt): (1, Jan, 100), (2, Feb, 150), (3, Mar, 120), (4, Apr, 200).")
+ code("""
SELECT mon, amt,
       SUM(amt) OVER (ORDER BY mon_no)                     AS running_total,
       LAG(amt)  OVER (ORDER BY mon_no)                    AS prev_amt,
       LEAD(amt) OVER (ORDER BY mon_no)                    AS next_amt,
       amt - LAG(amt) OVER (ORDER BY mon_no)               AS change,
       AVG(amt) OVER (ORDER BY mon_no
                      ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS moving_avg_2,
       SUM(amt) OVER ()                                    AS grand_total
FROM Sales;
""")
+ table(["mon", "amt", "running_total", "prev_amt", "next_amt", "change", "moving_avg_2", "grand_total"],
  ["Jan", "100", "100", "NULL", "150", "NULL", "100", "570"],
  ["Feb", "150", "250", "100", "120", "50", "125", "570"],
  ["Mar", "120", "370", "150", "200", "−30", "135", "570"],
  ["Apr", "200", "570", "120", "NULL", "80", "160", "570"])
+ ul("LAG(amt, k, default) looks k rows back (k = 1 by default) and returns the default instead of NULL at the edge: LAG(amt, 1, 0) gives 0 for Jan.",
     "FIRST_VALUE(x) and LAST_VALUE(x) give the first and last value in the window frame.",
     "OVER () with nothing inside means 'the whole result is one window', so every row gets the grand total.")
+ h("The window frame (ROWS vs RANGE)")
+ ul("With ORDER BY and no frame, the default frame is <b>RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW</b>: from the start up to the current row <b>and all rows that tie with it</b>.",
     "Without ORDER BY, the frame is the whole partition.",
     "<b>ROWS</b> counts physical rows; <b>RANGE</b> groups tied values together.")
+ example("Values 10, 20, 20, 30.<br>"
          "SUM(v) OVER (ORDER BY v) → 10, <b>50, 50</b>, 80 (RANGE: both 20s are peers and are added together).<br>"
          "SUM(v) OVER (ORDER BY v ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) → 10, <b>30, 50</b>, 80.", "Worked example: why a running total can jump")
+ ul("LAST_VALUE trap: with the default frame, LAST_VALUE(name) OVER (ORDER BY salary) returns the <b>current</b> row's value (or its last tie), not the last row of the partition. Add ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING.")
+ h("Filtering on a window result")
+ p("Window functions run <b>after</b> WHERE, GROUP BY and HAVING, so WHERE RANK() OVER (…) = 2 is an error. Compute the rank in a subquery or CTE and filter outside:")
+ code("""
SELECT name, dept, salary
FROM (SELECT p.*, DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS r
      FROM Pay p) t
WHERE r = 2;            -- second-highest salary in each department: Kabir (CS), John (IT)
""")
+ p("HR has only one person, so it has no second-highest row.")
+ trap("RANK leaves gaps after ties (1, 1, 3); DENSE_RANK does not (1, 1, 2); ROW_NUMBER never ties. PARTITION BY keeps all rows; GROUP BY collapses them. A window function cannot be used in WHERE, GROUP BY or HAVING. The default frame with ORDER BY is RANGE … CURRENT ROW, which includes ties.")
)),

S("d-sqlpatterns", "Classic SQL Query Patterns (Nth Highest, Duplicates, Manager, Division)", (
plain("A small set of query patterns appears again and again in exams and interviews. Learn each with its edge cases (ties, NULLs, empty results).")
+ h("1. Second and Nth highest salary")
+ p("On Emp, the distinct salaries in descending order are 70000, 60000, 50000, 40000, 30000 (and Kabir's NULL).")
+ code("""
-- (a) Second highest with MAX
SELECT MAX(salary) FROM Emp
WHERE salary < (SELECT MAX(salary) FROM Emp);                 -- 60000

-- (b) Nth highest, correlated: exactly N-1 distinct salaries are bigger
SELECT DISTINCT salary FROM Emp e1
WHERE N - 1 = (SELECT COUNT(DISTINCT salary) FROM Emp e2
               WHERE e2.salary > e1.salary);

-- (c) LIMIT / OFFSET (MySQL, PostgreSQL); N = 3
SELECT DISTINCT salary FROM Emp
ORDER BY salary DESC LIMIT 1 OFFSET 2;                        -- 50000

-- (d) Standard / Oracle 12c+
SELECT DISTINCT salary FROM Emp WHERE salary IS NOT NULL
ORDER BY salary DESC OFFSET 2 ROWS FETCH NEXT 1 ROW ONLY;     -- 50000

-- (e) Window function; N = 3
SELECT DISTINCT salary
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS r
      FROM Emp WHERE salary IS NOT NULL) t
WHERE r = 3;                                                  -- 50000

-- (f) SQL Server: smallest of the top 3 distinct salaries
SELECT MIN(salary) FROM (SELECT DISTINCT TOP 3 salary FROM Emp ORDER BY salary DESC) t;
""")
+ example("• <b>Ties</b>: on Pay (70000, 70000, 60000, …), ORDER BY salary DESC LIMIT 1 OFFSET 1 <b>without DISTINCT</b> returns 70000 again, not 60000. Always use DISTINCT or DENSE_RANK.<br>"
          "• <b>Only one distinct salary</b> (5, 5): method (a) returns <b>one row containing NULL</b>; method (c) returns <b>no row</b>.<br>"
          "• <b>NULL salary</b>: method (b) with N = 1 returns <b>two rows, 70000 and NULL</b>. For Kabir, e2.salary &gt; NULL is never TRUE, the count is 0, and 0 = 0. Add WHERE e1.salary IS NOT NULL.<br>"
          "• In Oracle and PostgreSQL, ORDER BY salary DESC puts NULL first, so DENSE_RANK would give the NULL rank 1. That is why (d) and (e) filter NULLs out.", "Edge cases that decide the answer")
+ h("2. Duplicates: find them, delete them")
+ p("Person(id, email): (1, a@x), (2, b@x), (3, a@x), (4, c@x), (5, b@x).")
+ code("""
-- Which values are duplicated, and how often?
SELECT email, COUNT(*) FROM Person GROUP BY email HAVING COUNT(*) > 1;   -- a@x 2, b@x 2

-- The extra copies (a smaller id exists with the same email): ids 3 and 5
SELECT * FROM Person p
WHERE EXISTS (SELECT 1 FROM Person q WHERE q.email = p.email AND q.id < p.id);

-- Delete the extras, keep the smallest id of each email
DELETE FROM Person
WHERE id NOT IN (SELECT MIN(id) FROM Person GROUP BY email);              -- ids 1, 2, 4 remain

-- Oracle, when there is no id column: use ROWID
DELETE FROM Person a
WHERE ROWID > (SELECT MIN(ROWID) FROM Person b WHERE b.email = a.email);
""")
+ p("The NOT IN here is safe because MIN(id) is never NULL when id has no NULLs. In MySQL wrap the subquery in a derived table (error 1093 otherwise).")
+ h("3. Self join: employees and managers")
+ p("Using the Staff table from section [[d-cte]]:")
+ STAFF
+ code("""
-- Employees who earn more than their manager
SELECT e.name, e.salary, m.name AS manager, m.salary AS mgr_salary
FROM Staff e JOIN Staff m ON e.mgr = m.eid
WHERE e.salary > m.salary;              -- Meena (95000 > Asha 90000), John (65000 > Ravi 60000)

-- Everyone with their manager's name (LEFT JOIN keeps the top boss)
SELECT e.name, m.name AS manager
FROM Staff e LEFT JOIN Staff m ON e.mgr = m.eid;   -- 6 rows; Asha's manager is NULL

-- Number of direct reports per manager: Asha 2, Ravi 2, John 1
SELECT m.name, COUNT(*) FROM Staff e JOIN Staff m ON e.mgr = m.eid GROUP BY m.name;
""")
+ example("Who manages nobody? SELECT name FROM Staff WHERE eid NOT IN (SELECT mgr FROM Staff) → <b>0 rows</b>, because Asha's mgr is NULL and it sits in the list. "
          "Correct: … NOT IN (SELECT mgr FROM Staff WHERE mgr IS NOT NULL), or NOT EXISTS (SELECT 1 FROM Staff x WHERE x.mgr = s.eid) → <b>Meena, Sara, Kabir</b>.", "Worked example: NOT IN strikes again")
+ h("4. Top earner in each department (with the name)")
+ code("""
-- (a) Correlated subquery
SELECT name, dept, salary FROM Emp e
WHERE salary = (SELECT MAX(salary) FROM Emp x WHERE x.dept = e.dept);

-- (b) Join with a grouped derived table
SELECT e.name, e.dept, e.salary
FROM Emp e JOIN (SELECT dept, MAX(salary) AS mx FROM Emp GROUP BY dept) d
  ON e.dept = d.dept AND e.salary = d.mx;

-- (c) Window function (RANK keeps ties; ROW_NUMBER would keep only one)
SELECT name, dept, salary
FROM (SELECT e.*, RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS r FROM Emp e) t
WHERE r = 1;
""")
+ p("Result for (a) and (b): Meena (CS, 70000), Ravi (IT, 40000), Sara (HR, 60000). For method (c) in Oracle or PostgreSQL, add NULLS LAST, or Kabir's NULL ranks first in CS. A plain SELECT dept, name, MAX(salary) … GROUP BY dept is <b>wrong</b> (section [[d-group]]).")
+ p("'Top 2 per department' (ties included): WHERE 2 &gt; (SELECT COUNT(DISTINCT salary) FROM Emp x WHERE x.dept = e.dept AND x.salary &gt; e.salary), or DENSE_RANK … WHERE r &lt;= 2.")
+ h("5. Students who took ALL courses (relational division)")
+ p("Course(cid) = {C1, C2, C3}. Enrol(sid, cid): S1 → C1, C2, C3; S2 → C1, C2; S3 → C1, C2, C3; S4 → C3. Answer: <b>S1 and S3</b>. This is the ÷ operator of relational algebra (section [[d-ra]]).")
+ code("""
-- (a) Double NOT EXISTS: "there is no course that this student has not taken"
SELECT DISTINCT e.sid FROM Enrol e
WHERE NOT EXISTS (
        SELECT * FROM Course c
        WHERE NOT EXISTS (
                SELECT * FROM Enrol e2
                WHERE e2.sid = e.sid AND e2.cid = c.cid));

-- (b) Counting: the student's distinct courses = all courses
SELECT sid FROM Enrol
GROUP BY sid
HAVING COUNT(DISTINCT cid) = (SELECT COUNT(*) FROM Course);

-- (c) EXCEPT form: all students minus those missing some course
SELECT sid FROM Enrol
EXCEPT
SELECT sid FROM ( SELECT s.sid, c.cid FROM (SELECT DISTINCT sid FROM Enrol) s, Course c
                  EXCEPT
                  SELECT sid, cid FROM Enrol ) missing;
""")
+ example("Read the double NOT EXISTS from inside out. For S2: is there a course with no Enrol row for S2? Yes, C3. So the middle NOT EXISTS finds a row, the outer NOT EXISTS is FALSE, and S2 is dropped. "
          "For S1: every course has a matching row, the middle query is empty, the outer NOT EXISTS is TRUE, and S1 is kept.", "Worked example: tracing division")
+ ul("Method (b) needs DISTINCT if a student can enrol in the same course twice, and it breaks if Enrol may contain a cid that is not in Course.",
     "If Course is <b>empty</b>, method (a) returns <b>every</b> student (nothing to miss), which matches the algebra definition.")
+ h("6. Other quick patterns")
+ table(["Task", "Query idea"],
  ["Departments with no employees", "Dept LEFT JOIN Emp2 … WHERE e.eid IS NULL (or NOT EXISTS) → HR"],
  ["Departments with more than 2 employees", "GROUP BY dept HAVING COUNT(*) &gt; 2 → CS"],
  ["Employees above their department's average", "Correlated subquery (section [[d-sub]]) → Ravi, Meena"],
  ["Even-numbered rows", "WHERE MOD(eid, 2) = 0 (only if ids have no gaps; otherwise ROW_NUMBER first)"],
  ["Running total", "SUM(amt) OVER (ORDER BY date) (section [[d-window]])"],
  ["Count per category in one row", "SUM(CASE WHEN dept = 'CS' THEN 1 ELSE 0 END) AS cs, SUM(CASE WHEN dept = 'IT' …) AS it"],
  ["Copy a table's structure only", "CREATE TABLE t2 AS SELECT * FROM t WHERE 1 = 0"])
+ trap("Nth highest: use DISTINCT (ties) and remove NULLs. MAX &lt; MAX returns NULL (one row) when there is no second value, while LIMIT/OFFSET returns no row. Division ('all courses') = double NOT EXISTS or GROUP BY … HAVING COUNT = total. A self join needs two aliases of the same table.")
)),

S("d-view", "Views, Materialised Views, Indexes, DCL and TCL in SQL", (
h("Views")
+ plain("A <b>view</b> is a saved SELECT that behaves like a <b>virtual table</b>: it stores no data, only the query. Each time you use it, the query runs again on the current base tables.",
        analogy="A view is like a window into a room: you see part of the room, and when someone moves the furniture, you see the change at once. A materialised view is a photograph: fast to look at, but it shows the room as it was when taken.")
+ code("""
CREATE OR REPLACE VIEW cs_staff AS
  SELECT eid, name, dept, salary FROM Emp WHERE dept = 'CS'
  WITH CHECK OPTION;   -- changes through the view must keep dept = 'CS'

SELECT * FROM cs_staff;          -- Asha, Meena, Kabir
DROP VIEW cs_staff;
""")
+ ul("Uses: <b>security</b> (show only some columns or rows), simpler queries, hiding joins, and <b>logical data independence</b> (programs keep working when base tables are split or renamed).",
     "A query on a view is usually answered by <b>view resolution</b> (query modification): the DBMS merges the view's SELECT into your query. The other way, building the view's rows first, is <b>view materialisation</b>.",
     "A view can be built on other views. If a base table is dropped, Oracle marks the view <b>invalid</b>; PostgreSQL refuses the DROP unless you add CASCADE.",
     "Oracle's WITH READ ONLY blocks all changes through the view.")
+ h("When can you INSERT / UPDATE / DELETE through a view?")
+ table(["View defined as", "Updatable?", "Why"],
  ["SELECT eid, name, dept FROM Emp WHERE dept = 'CS'", "<b>Yes</b>", "One table, plain columns; each view row is one base row"],
  ["SELECT dept, AVG(salary) FROM Emp GROUP BY dept", "No", "One view row comes from many base rows"],
  ["SELECT DISTINCT dept FROM Emp", "No", "Same reason"],
  ["SELECT eid, salary * 12 AS annual FROM Emp", "Partly", "You can DELETE rows, but cannot set 'annual': there is no column to put it in"],
  ["Emp JOIN Dept", "Usually no", "Oracle allows changes to the 'key-preserved' table only; MySQL allows some single-table updates"],
  ["… UNION …, or with window functions", "No", "Rows have no single source"])
+ ul("For INSERT through a view, every base column left out of the view must allow NULL or have a DEFAULT. A view that leaves out the primary key column cannot accept inserts (unless the key has a default or is an identity column).",
     "An <b>INSTEAD OF</b> trigger (section [[d-plsql]]) can make any view updatable: you write the code that changes the base tables.")
+ h("WITH CHECK OPTION")
+ example("Without CHECK OPTION: UPDATE cs_staff SET dept = 'IT' WHERE eid = 1 <b>succeeds</b> and Asha disappears from the view (a 'migrating row'). "
          "INSERT INTO cs_staff VALUES (7, 'Neha', 'IT', 45000) also succeeds, but Neha is invisible through the view.<br>"
          "With CHECK OPTION: both statements are <b>rejected</b>, because the new row would not satisfy dept = 'CS'.", "Worked example")
+ p("<b>CASCADED</b> (the default) also checks the conditions of the views underneath; <b>LOCAL</b> checks only this view's condition.")
+ h("View vs materialised view vs table")
+ table(["", "View", "Materialised view", "Table"],
  ["Stores rows?", "<b>No</b>, only the query", "<b>Yes</b>, the query result", "Yes"],
  ["Up to date?", "Always", "Only after a refresh", "Always"],
  ["Read speed", "As slow as the query", "Fast (like a table; can be indexed)", "Fast"],
  ["Refresh", "—", "Oracle: COMPLETE, FAST (only changes, needs MV logs) or FORCE; ON COMMIT or ON DEMAND. PostgreSQL: REFRESH MATERIALIZED VIEW", "—"],
  ["Typical use", "Security, simplicity", "Data warehouse summaries, query rewrite, replication", "Base data"])
+ p("SQL Server's version is the <b>indexed view</b>. MySQL has no materialised views.")
+ h("Indexes")
+ code("""
CREATE INDEX idx_emp_dept ON Emp(dept);
CREATE UNIQUE INDEX idx_emp_email ON Emp(email);
CREATE INDEX idx_dept_sal ON Emp(dept, salary);     -- composite
CREATE INDEX idx_upper_name ON Emp(UPPER(name));    -- function-based (Oracle, PostgreSQL)
DROP INDEX idx_emp_dept;            -- syntax varies by DBMS
""")
+ ul("PRIMARY KEY and UNIQUE create an index automatically.",
     "A composite index (dept, salary) helps WHERE dept = … and WHERE dept = … AND salary &gt; …, but usually <b>not</b> WHERE salary &gt; … alone (the <b>leftmost-prefix</b> rule), like a phone book sorted by surname cannot find everyone called 'Ravi'.",
     "An index is usually <b>not used</b> when the column is wrapped in a function (WHERE UPPER(name) = 'ASHA', unless there is a function-based index), with LIKE '%abc', with a type mismatch, or when most rows match anyway.",
     "Indexes speed up reads but slow down INSERT, UPDATE and DELETE, and use space.",
     "One <b>clustered</b> index per table (it decides the physical row order; SQL Server's primary key and MySQL InnoDB's primary key are clustered by default); many <b>non-clustered</b> indexes. Theory and numericals: sections [[d-index]] and [[d-btree]].")
+ h("DCL: permissions")
+ code("""
GRANT SELECT, INSERT ON Emp TO ravi WITH GRANT OPTION;  -- ravi may pass it on
GRANT UPDATE (salary) ON Emp TO hr_clerk;               -- column-level privilege
CREATE ROLE clerk;
GRANT SELECT ON Emp TO clerk;                           -- give rights to a role ...
GRANT clerk TO meena;                                   -- ... and the role to users
GRANT SELECT ON Dept TO PUBLIC;                         -- every user
REVOKE INSERT ON Emp FROM ravi CASCADE;                 -- also from those ravi gave it to
""")
+ ul("<b>Object privileges</b> (SELECT, INSERT, UPDATE, DELETE, REFERENCES, EXECUTE) apply to one object. <b>System privileges</b> (CREATE TABLE, CREATE SESSION) apply to the whole database.",
     "WITH <b>GRANT</b> OPTION is for object privileges; Oracle uses WITH <b>ADMIN</b> OPTION for system privileges and roles.",
     "REVOKE … <b>CASCADE</b> also removes the privilege from everyone who got it through that user; REVOKE … <b>RESTRICT</b> fails if such grants exist. A user who also received the privilege from someone else keeps it.",
     "A <b>role</b> is a named bundle of privileges; changing the role changes it for all its members. More in section [[d-sec]].")
+ h("TCL: transactions")
+ code("""
INSERT INTO Dept VALUES (40, 'Sales');
SAVEPOINT s1;
INSERT INTO Dept VALUES (50, 'Legal');
ROLLBACK TO s1;     -- undoes only the 'Legal' insert
COMMIT;             -- 'Sales' is saved permanently
""")
+ example("Dept starts with 10, 20, 30. Run: INSERT 40; SAVEPOINT a; INSERT 50; SAVEPOINT b; DELETE did 10; ROLLBACK TO a; INSERT 60; COMMIT.<br>"
          "ROLLBACK TO a undoes the INSERT 50 and the DELETE, and also <b>removes savepoint b</b> (ROLLBACK TO b afterwards is an error). "
          "Final Dept: <b>10, 20, 30, 40, 60</b>.", "Worked example: savepoints")
+ ul("<b>COMMIT</b> makes changes permanent. <b>ROLLBACK</b> undoes all changes since the last commit. <b>SAVEPOINT</b> marks a point you can roll back to; reusing a savepoint name moves it.",
     "In Oracle and MySQL, any <b>DDL statement</b> (CREATE, ALTER, DROP, TRUNCATE) causes an <b>automatic COMMIT</b>. So INSERT 70; CREATE TABLE X(…); ROLLBACK; leaves 70 saved. In PostgreSQL and SQL Server, DDL is part of the transaction and is rolled back too.",
     "<b>Autocommit</b>: MySQL and SQL Server commit each statement by default; Oracle SQL*Plus does not (SET AUTOCOMMIT ON). In SQL*Plus a normal exit commits; a crash or abnormal end rolls back.",
     "SET TRANSACTION ISOLATION LEVEL … chooses the isolation level (section [[d-problems]]); transaction theory is in section [[d-txn]].")
+ trap("A normal view stores <b>no data</b>; a materialised view does. A view with GROUP BY, DISTINCT, aggregates or UNION is not updatable. Without CHECK OPTION a row can be changed so that it leaves the view. WITH GRANT OPTION lets the receiver grant the same right to others. ROLLBACK TO a savepoint does not end the transaction, and it wipes later savepoints.")
)),

S("d-plsql", "PL/SQL: Procedures, Functions, Triggers, Cursors and Embedded SQL", (
plain("<b>PL/SQL</b> is Oracle's procedural extension of SQL. It adds variables, IF, loops and error handling. Others are <b>T-SQL</b> (SQL Server) and <b>PL/pgSQL</b> (PostgreSQL). A PL/SQL <b>block</b> has the parts DECLARE (optional) → BEGIN → EXCEPTION (optional) → END.",
      analogy="Plain SQL is like giving one instruction at a time to a clerk. PL/SQL is like handing the clerk a whole written procedure with 'if this, then that' steps, so the work is done inside the office without phoning you for each step.")
+ code("""
DECLARE
  v_name  Emp.name%TYPE;          -- same type as the column
  v_row   Emp%ROWTYPE;            -- a record shaped like one Emp row
BEGIN
  SELECT name INTO v_name FROM Emp WHERE eid = 3;
  DBMS_OUTPUT.PUT_LINE('Name: ' || v_name);       -- Name: Meena
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('No such employee');
END;
""")
+ ul("An <b>anonymous block</b> (as above) is not stored. A <b>named block</b> (procedure, function, package, trigger) is compiled and stored in the database.",
     "<b>%TYPE</b> copies a column's type; <b>%ROWTYPE</b> copies a whole row's structure. If the column type changes, the code still fits.",
     "Assignment is := (not =). Strings join with ||.")
+ h("Stored procedure vs function")
+ code("""
CREATE OR REPLACE PROCEDURE raise_sal (p_dept IN VARCHAR2, p_pct IN NUMBER, p_count OUT NUMBER) AS
BEGIN
  UPDATE Emp SET salary = salary * (1 + p_pct / 100) WHERE dept = p_dept;
  p_count := SQL%ROWCOUNT;              -- for 'CS': 3
END;

CREATE OR REPLACE FUNCTION annual (p_eid IN NUMBER) RETURN NUMBER AS
  v_sal Emp.salary%TYPE;
BEGIN
  SELECT salary INTO v_sal FROM Emp WHERE eid = p_eid;
  RETURN v_sal * 12;
EXCEPTION
  WHEN NO_DATA_FOUND THEN RETURN NULL;
END;

-- Calling them
EXEC raise_sal('CS', 10, :n);                -- SQL*Plus; or CALL / inside a block
SELECT name, annual(eid) FROM Emp;          -- a function can sit inside SQL
""")
+ table(["", "Procedure", "Function"],
  ["Returns", "Zero or many values through OUT parameters", "<b>Exactly one</b> value (RETURN)"],
  ["RETURN statement", "Optional; just exits", "<b>Required</b>, with a value"],
  ["Used in SELECT / WHERE?", "No", "Yes (if it has no side effects)"],
  ["Called by", "EXEC / CALL / from a block", "Inside an expression"],
  ["Parameters", "IN, OUT, IN OUT", "Usually IN only"],
  ["DML inside", "Allowed", "Allowed, but a function that does DML cannot be called from a SELECT"],
  ["Typical use", "Perform an action (process payroll)", "Compute a value (tax, age)"])
+ table(["Parameter mode", "Direction", "Inside the subprogram"],
  ["<b>IN</b> (default)", "Caller → subprogram", "Read-only; may have a default value"],
  ["<b>OUT</b>", "Subprogram → caller", "Starts as NULL; you assign it"],
  ["<b>IN OUT</b>", "Both ways", "Has the caller's value; can be changed"])
+ ul("Both are <b>stored</b> and <b>pre-compiled</b>, so they cut network traffic (one call instead of many statements) and can be granted with EXECUTE.",
     "A <b>package</b> groups related procedures, functions, variables and cursors: a <b>specification</b> (the public part) and a <b>body</b> (the code). Packages allow <b>overloading</b> (same name, different parameters).")
+ h("Triggers")
+ plain("A <b>trigger</b> runs automatically when an event happens on a table. It follows the <b>ECA model</b>: <b>Event</b> (INSERT / UPDATE / DELETE), <b>Condition</b>, <b>Action</b>.")
+ code("""
CREATE TRIGGER trg_salary_check
BEFORE UPDATE ON Emp
FOR EACH ROW                       -- row-level; omit for statement-level
WHEN (NEW.salary < OLD.salary)     -- no colon inside WHEN
BEGIN
  RAISE_APPLICATION_ERROR(-20001, 'Salary cannot be reduced');
END;
""")
+ ul("Timing: <b>BEFORE</b>, <b>AFTER</b>, or <b>INSTEAD OF</b> (used on views).",
     "<b>Row-level</b> (FOR EACH ROW) fires once per affected row; <b>statement-level</b> fires once per statement.",
     "<b>:NEW</b> holds the new values (INSERT, UPDATE); <b>:OLD</b> holds the old values (UPDATE, DELETE). Inside the WHEN clause they are written without the colon.",
     "Uses: auditing, complex rules, keeping derived columns in sync.")
+ h("Trigger timing × level")
+ table(["", "BEFORE", "AFTER", "INSTEAD OF"],
  ["<b>Statement-level</b>", "Once, before the statement. E.g. block changes outside office hours", "Once, after. E.g. write one audit line per statement", "—"],
  ["<b>Row-level</b>", "Per row, before the change. <b>Can change :NEW</b> (fill defaults, fix case)", "Per row, after the change. Audit each row; cannot change :NEW", "Views only; always row-level"])
+ table(["Event", ":OLD", ":NEW"],
  ["INSERT", "NULL (no old row)", "The new row"],
  ["UPDATE", "Values before", "Values after"],
  ["DELETE", "The deleted row", "NULL (no new row)"])
+ example("Emp has a BEFORE-statement, a BEFORE-row, an AFTER-row and an AFTER-statement trigger on UPDATE.<br>"
          "UPDATE Emp SET salary = salary * 1.1 WHERE dept = 'CS' changes <b>3 rows</b>. Firing order: BEFORE statement (1) → for each row: BEFORE row, change, AFTER row (3 + 3) → AFTER statement (1) = <b>8 firings</b>.<br>"
          "UPDATE … WHERE dept = 'Sales' changes <b>0 rows</b>: the two statement triggers still fire (2 firings); the row triggers fire 0 times.", "Worked example: how many times do triggers fire?")
+ ul("Statement-level triggers cannot use :NEW or :OLD (there is no single row).",
     "<b>Mutating table error</b> (ORA-04091): a <b>row-level</b> trigger on Emp that reads or changes Emp itself (e.g. SELECT AVG(salary) FROM Emp) fails, because the table is half-changed and the result would depend on row order. Fixes: use a statement-level trigger, an Oracle 11g <b>compound trigger</b>, or move the logic into a procedure.",
     "A trigger cannot COMMIT or ROLLBACK (it is part of the statement's transaction), unless it is declared an autonomous transaction.",
     "If a trigger raises an error, the triggering statement is undone.",
     "Other kinds: <b>DDL triggers</b> (BEFORE CREATE, AFTER DROP) and <b>database event triggers</b> (LOGON, LOGOFF, STARTUP, SHUTDOWN, SERVERERROR).",
     "Prefer a constraint when one exists (NOT NULL, CHECK, FOREIGN KEY): it is simpler and always enforced. Use triggers for rules constraints cannot express.")
+ h("Cursors")
+ plain("A <b>cursor</b> is a pointer that walks through a query's result <b>one row at a time</b>. It is needed because programs handle one row at a time, while SQL returns a whole set (the <b>impedance mismatch</b>).")
+ ul("<b>Implicit</b> cursor: created by Oracle for every DML statement and single-row SELECT (attributes SQL%ROWCOUNT, SQL%FOUND).",
     "<b>Explicit</b> cursor: declared by you for a multi-row query. Steps: <b>DECLARE → OPEN → FETCH → CLOSE</b>.",
     "Attributes: <b>%FOUND</b>, <b>%NOTFOUND</b>, <b>%ROWCOUNT</b>, <b>%ISOPEN</b>.")
+ code("""
DECLARE
  CURSOR c_emp IS SELECT name, salary FROM Emp WHERE dept = 'CS';
  v_name Emp.name%TYPE;
  v_sal  Emp.salary%TYPE;
BEGIN
  OPEN c_emp;
  LOOP
    FETCH c_emp INTO v_name, v_sal;
    EXIT WHEN c_emp%NOTFOUND;          -- must come right after FETCH
    DBMS_OUTPUT.PUT_LINE(v_name || ' ' || v_sal);
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Rows: ' || c_emp%ROWCOUNT);   -- Rows: 3
  CLOSE c_emp;
END;

-- Cursor FOR loop: opens, fetches and closes by itself
BEGIN
  FOR r IN (SELECT name FROM Emp WHERE dept = 'CS') LOOP
    DBMS_OUTPUT.PUT_LINE(r.name);
  END LOOP;
END;
""")
+ table(["Attribute", "Explicit cursor c", "Implicit cursor SQL"],
  ["%ISOPEN", "TRUE after OPEN, FALSE after CLOSE", "<b>Always FALSE</b> (Oracle closes it at once)"],
  ["%FOUND", "NULL after OPEN, before the first FETCH; then TRUE if the last FETCH got a row", "TRUE if the last DML changed ≥ 1 row or SELECT INTO found a row"],
  ["%NOTFOUND", "Opposite of %FOUND (NULL before the first FETCH)", "Opposite of %FOUND"],
  ["%ROWCOUNT", "Rows fetched so far (0 right after OPEN)", "Rows changed by the last DML"],
  ["Before OPEN / after CLOSE", "%FOUND, %NOTFOUND, %ROWCOUNT raise <b>INVALID_CURSOR</b>", "—"])
+ ul("If EXIT WHEN c%NOTFOUND is placed <b>after</b> the PUT_LINE, the last row is printed <b>twice</b>: the failed fetch leaves the old values in the variables.",
     "OPEN on a cursor that is already open raises CURSOR_ALREADY_OPEN.",
     "A <b>parameterised cursor</b>: CURSOR c(p_dept VARCHAR2) IS SELECT … WHERE dept = p_dept; OPEN c('IT').",
     "<b>FOR UPDATE</b> locks the selected rows; UPDATE … <b>WHERE CURRENT OF</b> c changes the row the cursor is on.",
     "A <b>REF CURSOR</b> (SYS_REFCURSOR) is a cursor variable that can point to different queries and be passed between programs.")
+ h("Exceptions (Oracle)")
+ table(["Exception", "Error code", "Raised when"],
  ["NO_DATA_FOUND", "ORA-01403", "SELECT INTO returns no row"],
  ["TOO_MANY_ROWS", "ORA-01422", "SELECT INTO returns more than one row"],
  ["ZERO_DIVIDE", "ORA-01476", "Division by zero"],
  ["DUP_VAL_ON_INDEX", "ORA-00001", "Duplicate value in a unique column"],
  ["INVALID_CURSOR", "ORA-01001", "Illegal cursor action, e.g. FETCH from a closed cursor"],
  ["CURSOR_ALREADY_OPEN", "ORA-06511", "OPEN on an open cursor"],
  ["VALUE_ERROR", "ORA-06502", "Conversion or size error in PL/SQL (e.g. 'abc' into a NUMBER variable, string too long)"],
  ["INVALID_NUMBER", "ORA-01722", "Text-to-number conversion fails inside a SQL statement"])
+ ul("<b>User-defined</b>: declare e_low EXCEPTION; then RAISE e_low; and handle WHEN e_low THEN ….",
     "<b>RAISE_APPLICATION_ERROR</b>(code, message) sends a custom error to the caller; the code must be between <b>−20000 and −20999</b>.",
     "<b>WHEN OTHERS</b> catches everything else and must be the last handler. SQLCODE and SQLERRM give the error number and text.",
     "An aggregate SELECT INTO (SELECT COUNT(*) INTO …) never raises NO_DATA_FOUND, because an aggregate always returns one row.")
+ h("SQL from programs")
+ ul("<b>Embedded SQL</b>: SQL written inside a host language (C, COBOL), marked with EXEC SQL. Host variables are prefixed with a colon (:var). A precompiler converts it.",
     "Host variables are declared between EXEC SQL BEGIN DECLARE SECTION and END DECLARE SECTION. An <b>indicator variable</b> (:sal :sal_ind) tells the program a value is NULL (indicator = −1), since C has no NULL.",
     "Errors are reported through the <b>SQLCA</b> (SQL Communication Area): SQLCODE 0 = success, 100 = no (more) rows, negative = error. The standard's SQLSTATE is a 5-character code: '00000' success, '02000' no data.",
     "Multi-row results in embedded SQL also need a cursor: EXEC SQL DECLARE c CURSOR FOR …; OPEN; FETCH … INTO :var; CLOSE.",
     "<b>Static SQL</b>: the statement text is fixed when the program is compiled, so it can be checked and optimised early. <b>Dynamic SQL</b>: the SQL text is built at run time (EXECUTE IMMEDIATE, PREPARE / EXECUTE); flexible, but checked only at run time.",
     "<b>ODBC</b> (Open Database Connectivity, Microsoft) and <b>JDBC</b> (Java Database Connectivity) are standard APIs for connecting programs to any DBMS.")
+ table(["JDBC driver type", "How it talks to the database"],
  ["Type 1", "JDBC–ODBC bridge (goes through an ODBC driver)"],
  ["Type 2", "Native-API: Java calls the database's own client library"],
  ["Type 3", "Network protocol: talks to a middleware server, which talks to the database"],
  ["Type 4", "<b>Thin</b>, pure Java: speaks the database's own network protocol directly (most used today)"])
+ ul("<b>Statement</b> runs a fixed SQL string; <b>PreparedStatement</b> is pre-compiled with ? placeholders, is faster when repeated, and <b>prevents SQL injection</b> because values are never pasted into the SQL text; <b>CallableStatement</b> calls stored procedures.",
     "Query results come back in a <b>ResultSet</b>, which is read row by row with next(), much like a cursor.")
+ trap("A function must return exactly one value; a procedure need not return any. INSTEAD OF triggers are for <b>views</b>. Cursor order is DECLARE → OPEN → FETCH → CLOSE. SQL%ISOPEN is always FALSE. Statement triggers fire even when 0 rows change; row triggers do not. A row trigger that queries its own table gives the mutating-table error. Custom error codes are −20000 to −20999.")
)),
]
