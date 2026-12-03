from h import S, plain, key, trap, note, h, p, ul, ol, table, example

INTRO_PART = "Part 0 — How DBMS Is Asked"
INTRO_NAV = "Start Here"

INTRO_SECTIONS = [

S("d-map", "DBMS in Your Exams: Pattern, Weightage and Study Order", (
plain("DBMS is the <b>highest-scoring</b> computer-science subject in almost every IT officer and PSU paper. Most questions are short facts. The rest are a few <b>fixed types of numericals</b>, such as keys, normal forms, schedules and B+ tree order. Learn the facts once, then practise each numerical type until you can do it in under two minutes.",
      analogy="It is like a driving test. The examiner checks the same few manoeuvres every time, so practise exactly those.")
+ table(["Exam", "Where DBMS comes", "Question style"],
  ["<b>BHEL Engineer Trainee (CS/IT)</b>", "Technical section (120 questions). 'Database &amp; Information Systems' is a High-priority unit", "GATE-like: facts plus numericals on FDs, normal forms, SQL output, transactions, B+ trees"],
  ["<b>RCF MT (IT)</b> and other PSU IT tests", "One of the biggest shares of the 50 IT questions", "Facts plus easy numericals"],
  ["<b>IBPS SO IT Officer</b> mains, SBI SO, RBI / NABARD / SEBI IT", "One of the largest topics in the professional-knowledge paper", "Facts, SQL commands, keys, normal forms, data warehousing and mining"],
  ["<b>ASRB / ICAR</b> (IT domain paper)", "Core unit of the computer-science domain syllabus", "Theory and short numericals"],
  ["<b>GATE CS</b>", "Usually about 5–8 marks out of 100", "Numericals: keys, normal forms, serializability, B+ trees, SQL / relational algebra output"],
  ["<b>UGC NET CS</b> Paper 2", "A full unit", "Theory and numericals, plus data warehousing, data mining and big data"])
+ h("Question types that come back every year")
+ p("Section numbers below are links. The first reference is the main section; the others hold the harder cases.")
+ table(["Type", "Sections here", "Time it takes"],
  ["Definitions and facts (degree, cardinality, schema levels, DDL vs DML, components)", "[[d-intro]]–[[d-central]], [[d-rel]], [[d-codd]]", "15–30 s"],
  ["ER diagram → minimum number of tables", "[[d-er3]], [[d-erdeg]], [[d-eer]]", "1 min"],
  ["Count super keys; maximum candidate keys", "[[d-skcount]], [[d-ckeys]]", "1 min"],
  ["Referential actions: how many rows are deleted", "[[d-refact]]", "1 min"],
  ["Relational algebra output: how many rows, division, outer joins", "[[d-ra]]–[[d-raeq]]", "1–3 min"],
  ["Tuple / domain calculus: what does the query return", "[[d-rc]], [[d-4lang]], [[d-power]]", "1–2 min"],
  ["SQL output: NULLs, GROUP BY, joins, subqueries, ANY/ALL", "[[d-group]], [[d-null]], [[d-join]], [[d-sub]]", "1–3 min"],
  ["SQL: window functions, ROLLUP/CUBE, recursive CTE, Nth highest", "[[d-rollup]], [[d-cte]], [[d-window]], [[d-sqlpatterns]]", "1–2 min"],
  ["Attribute closure, candidate keys, minimal cover, FD equivalence", "[[d-closure]]–[[d-cover2]]", "1–2 min"],
  ["Highest normal form of a relation", "[[d-nf3]], [[d-nfcheck]], [[d-proj]]", "1–2 min"],
  ["Lossless join and dependency preservation", "[[d-decomp]], [[d-chase]], [[d-proj]]", "1–2 min"],
  ["Disk access time, RAID capacity, blocking factor", "[[d-file]], [[d-raid]], [[d-fileorg]]", "1–2 min"],
  ["Index and B / B+ tree numericals: block accesses, order, height", "[[d-index]]–[[d-bplusops]]", "2–3 min"],
  ["Extendible / linear hashing", "[[d-dynhash]]", "2 min"],
  ["External sort passes, join cost, join orders", "[[d-extsort]], [[d-joinalg]], [[d-qopt]]", "2–3 min"],
  ["Schedules: conflict / view serializable, counting schedules", "[[d-sched]]–[[d-viewser]]", "1–3 min"],
  ["Recoverable, cascadeless, strict", "[[d-recov]]", "1 min"],
  ["2PL variants, intention locks, wait-die / wound-wait, timestamp ordering", "[[d-locks]]–[[d-ccsum]]", "1–2 min"],
  ["Undo / redo lists after a crash; ARIES", "[[d-ckpt]], [[d-aries]]", "1–2 min"],
  ["Semijoin, 2PC, quorum R + W &gt; N", "[[d-dqp]], [[d-2pc]], [[d-cap]]", "1 min"],
  ["Data warehouse, SCD, OLAP operations, cuboid counts", "[[d-dw]]–[[d-olap]]", "30 s – 1 min"],
  ["Support, confidence, lift, Apriori; entropy, k-means, precision / recall", "[[d-assoc]]–[[d-cluster]]", "1–2 min"])
+ h("Study order (about 15 days at 3–4 hours a day)")
+ table(["Days", "Topics", "Sections"],
  ["1", "Basics, architecture, internals, data models, languages", "[[d-intro]]–[[d-central]]"],
  ["2", "ER model, EER and ER → tables", "[[d-er]]–[[d-erdesign]]"],
  ["3", "Relational model, constraints, referential actions, keys, Codd", "[[d-rel]]–[[d-codd]]"],
  ["4", "Relational algebra, division, extended RA, calculus", "[[d-ra]]–[[d-power]]"],
  ["5", "SQL: DDL, types, constraints, DML, SELECT, ORDER BY, functions", "[[d-ddl]]–[[d-sqlfunc]]"],
  ["6", "SQL: grouping, NULLs, joins, subqueries, CTEs, window functions, patterns, views, PL/SQL", "[[d-group]]–[[d-plsql]]"],
  ["7", "FDs, closure, candidate keys, minimal cover", "[[d-fd]]–[[d-cover2]]"],
  ["8", "Normal forms, lossless join, chase, projection, algorithms, 4NF / 5NF", "[[d-nf12]]–[[d-denorm]]"],
  ["9", "Disk, buffer, RAID, file organisation, indexes", "[[d-file]]–[[d-mlindex]]"],
  ["10", "B / B+ trees, hashing, query processing and optimisation", "[[d-btree]]–[[d-qopt]]"],
  ["11", "Transactions, schedules, serializability, recoverability, isolation", "[[d-txn]]–[[d-problems]]"],
  ["12", "Concurrency control: locks, 2PL, MGL, deadlock, timestamps, OCC, MVCC", "[[d-locks]]–[[d-ccsum]]"],
  ["13", "Recovery: log, WAL, checkpoints, shadow paging, ARIES, backups", "[[d-rec]]–[[d-backup]]"],
  ["14", "Distributed DB, NoSQL, CAP, security", "[[d-dist]]–[[d-sqli]]"],
  ["15", "Data warehousing, OLAP, data mining, big data; revision sheet", "[[d-dw]]–[[d-facts]]"])
+ key("Facts questions take 20 seconds, so do them first. A numerical takes 1–3 minutes. Attempt one only if you know the method, because a wrong answer costs marks (−0.25 in BHEL).", "Exam strategy")
)),
]

PART = "Part 1 — Basics"
NAV = "Basics"

ARCH_SVG = """<figure class="diagram">
<svg viewBox="0 0 740 300" role="img" aria-label="Three-schema architecture: external views on top, conceptual schema in the middle, internal schema at the bottom, joined by two mappings">
  <rect class="d-box" x="60" y="20" width="160" height="44" rx="5"/><text class="d-label" x="140" y="40" text-anchor="middle">View 1</text><text class="d-sub" x="140" y="56" text-anchor="middle">e.g. student portal</text>
  <rect class="d-box" x="280" y="20" width="160" height="44" rx="5"/><text class="d-label" x="360" y="40" text-anchor="middle">View 2</text><text class="d-sub" x="360" y="56" text-anchor="middle">e.g. accounts office</text>
  <rect class="d-box" x="500" y="20" width="160" height="44" rx="5"/><text class="d-label" x="580" y="40" text-anchor="middle">View n</text><text class="d-sub" x="580" y="56" text-anchor="middle">e.g. exam cell</text>
  <text class="d-accent-text" x="672" y="46">External</text>
  <path class="d-line" d="M140 64V120M360 64V120M580 64V120"/>
  <text class="d-sub" x="370" y="88">external / conceptual mapping</text><text class="d-sub" x="370" y="103">→ logical data independence</text>
  <rect class="d-fill-accent" x="60" y="120" width="600" height="50" rx="5"/><rect class="d-box-accent" x="60" y="120" width="600" height="50" rx="5"/>
  <text class="d-label" x="360" y="142" text-anchor="middle">Conceptual schema</text><text class="d-sub" x="360" y="160" text-anchor="middle">all tables, columns, keys, relationships, constraints (what is stored)</text>
  <path class="d-line" d="M360 170V220"/>
  <text class="d-sub" x="372" y="200">conceptual / internal mapping → physical data independence</text>
  <rect class="d-box" x="60" y="220" width="600" height="50" rx="5"/>
  <text class="d-label" x="360" y="242" text-anchor="middle">Internal schema</text><text class="d-sub" x="360" y="260" text-anchor="middle">files, blocks, indexes, record layout (how it is stored)</text>
  <text class="d-sub" x="360" y="292" text-anchor="middle">Stored database on disk</text>
</svg>
<figcaption>ANSI/SPARC three-schema architecture. Each mapping hides the level below from the level above.</figcaption>
</figure>
"""

STRUCT_SVG = """<figure class="diagram">
<svg viewBox="0 0 740 370" role="img" aria-label="Structure of a DBMS: users at the top send requests to the query processor, which passes them to the storage manager, which reads and writes the disk">
  <rect class="d-box" x="20" y="10" width="160" height="42" rx="5"/><text class="d-label" x="100" y="28" text-anchor="middle">Naive users</text><text class="d-sub" x="100" y="44" text-anchor="middle">forms, ATM apps</text>
  <rect class="d-box" x="200" y="10" width="160" height="42" rx="5"/><text class="d-label" x="280" y="28" text-anchor="middle">App programmers</text><text class="d-sub" x="280" y="44" text-anchor="middle">embedded SQL, JDBC</text>
  <rect class="d-box" x="380" y="10" width="160" height="42" rx="5"/><text class="d-label" x="460" y="28" text-anchor="middle">Sophisticated users</text><text class="d-sub" x="460" y="44" text-anchor="middle">their own SQL queries</text>
  <rect class="d-box" x="560" y="10" width="160" height="42" rx="5"/><text class="d-label" x="640" y="28" text-anchor="middle">DBA</text><text class="d-sub" x="640" y="44" text-anchor="middle">DDL, GRANT, tuning</text>
  <path class="d-line" d="M100 52V80M280 52V80M460 52V80M640 52V80"/>
  <rect class="d-fill-accent" x="20" y="80" width="700" height="92" rx="5"/><rect class="d-box-accent" x="20" y="80" width="700" height="92" rx="5"/>
  <text class="d-accent-text" x="32" y="98">Query processor</text>
  <rect class="d-box" x="35" y="108" width="210" height="52" rx="5"/><text class="d-label" x="140" y="129" text-anchor="middle">DDL interpreter</text><text class="d-sub" x="140" y="147" text-anchor="middle">writes the data dictionary</text>
  <rect class="d-box" x="265" y="108" width="210" height="52" rx="5"/><text class="d-label" x="370" y="129" text-anchor="middle">DML compiler + optimiser</text><text class="d-sub" x="370" y="147" text-anchor="middle">SQL → cheapest plan</text>
  <rect class="d-box" x="495" y="108" width="210" height="52" rx="5"/><text class="d-label" x="600" y="129" text-anchor="middle">Query evaluation engine</text><text class="d-sub" x="600" y="147" text-anchor="middle">runs the plan</text>
  <path class="d-line" d="M370 172V200"/>
  <rect class="d-box-accent" x="20" y="200" width="700" height="92" rx="5"/>
  <text class="d-accent-text" x="32" y="218">Storage manager</text>
  <rect class="d-box" x="35" y="228" width="160" height="52" rx="5"/><text class="d-label" x="115" y="249" text-anchor="middle">Authorisation</text><text class="d-sub" x="115" y="267" text-anchor="middle">and integrity checks</text>
  <rect class="d-box" x="208" y="228" width="160" height="52" rx="5"/><text class="d-label" x="288" y="249" text-anchor="middle">Transaction manager</text><text class="d-sub" x="288" y="267" text-anchor="middle">concurrency + recovery</text>
  <rect class="d-box" x="381" y="228" width="160" height="52" rx="5"/><text class="d-label" x="461" y="249" text-anchor="middle">File manager</text><text class="d-sub" x="461" y="267" text-anchor="middle">disk space, files</text>
  <rect class="d-box" x="554" y="228" width="160" height="52" rx="5"/><text class="d-label" x="634" y="249" text-anchor="middle">Buffer manager</text><text class="d-sub" x="634" y="267" text-anchor="middle">disk ↔ memory cache</text>
  <path class="d-line" d="M370 292V316"/>
  <rect class="d-box" x="20" y="316" width="700" height="44" rx="5"/>
  <text class="d-label" x="370" y="335" text-anchor="middle">Disk storage</text><text class="d-sub" x="370" y="351" text-anchor="middle">data files · data dictionary · indexes · statistics</text>
</svg>
<figcaption>Overall structure of a DBMS (Korth style). The query processor works out what to do; the storage manager does it on disk safely.</figcaption>
</figure>
"""

SECTIONS = [

S("d-intro", "Data, Database and DBMS; File System vs DBMS", (
plain("<b>Data</b> is raw facts (marks: 78). <b>Information</b> is processed data that has meaning ('Asha topped the class'). A <b>database</b> is an organised collection of related data. A <b>DBMS</b> (Database Management System) is the software that creates, stores, finds, updates and protects that data. Examples are Oracle, MySQL, PostgreSQL, SQL Server, IBM DB2 and SQLite.",
      "A <b>database system</b> = database + DBMS + application programs + users.",
      analogy="The database is the library's books. The DBMS is the librarian, who knows where every book is, lends it safely and stops two people from writing in it at once.")
+ table(["Word", "Meaning", "Example"],
  ["<b>Data</b>", "Raw, unprocessed facts", "78, 'Asha', 2024-03-01"],
  ["<b>Information</b>", "Data that has been processed and has meaning", "'Asha scored 78, the highest in the class'"],
  ["<b>Knowledge</b>", "Patterns and rules learnt from information", "'Students who attend 90% of classes score more'"],
  ["<b>Database</b>", "An organised, shared collection of related data", "The college's student, course and fee records"],
  ["<b>DBMS</b>", "Software that manages the database", "MySQL, Oracle"],
  ["<b>Database system</b>", "Database + DBMS + programs + users together", "The whole college ERP"])
+ h("Why not just use files? Problems of the file-processing system")
+ p("Before DBMSs, each department wrote its own programs and kept its own files. For example, the library, the hostel and the accounts office each kept a file with the student's name and address. This caused the problems below.")
+ table(["Problem", "Meaning", "How a DBMS solves it"],
  ["<b>Data redundancy</b>", "The same data is copied in many files", "Single shared database, controlled redundancy"],
  ["<b>Inconsistency</b>", "The copies disagree after one is updated", "One copy, constraints"],
  ["Difficulty in accessing data", "A new program is needed for every new question", "Query language (SQL)"],
  ["Data isolation", "Data scattered in different files and formats", "One integrated schema"],
  ["<b>Integrity problems</b>", "Rules (balance ≥ 0) are buried in program code", "Constraints declared in the schema"],
  ["<b>Atomicity problems</b>", "A crash midway through a transfer leaves half-done work", "Transactions and recovery"],
  ["Concurrent-access anomalies", "Two users update together and one update is lost", "Concurrency control (locks)"],
  ["Security problems", "Hard to give each user only part of the data", "Authorisation, views, GRANT / REVOKE"])
+ p("<b>Why redundancy leads to inconsistency:</b> redundancy means 'the same fact stored twice'. If one copy is changed and the other is forgotten, the two copies now disagree. That disagreement is <b>inconsistency</b>. So redundancy is the cause; inconsistency is the effect.")
+ example("A college has 10,000 students. Each student's address (60 bytes) is stored in 3 separate files: library, hostel and accounts.<br>"
          "Storage used = 10,000 × 60 × 3 = <b>1,800,000 bytes (1.8 MB)</b>. With one shared copy it would be 10,000 × 60 = 600,000 bytes (0.6 MB).<br>"
          "Wasted space = <b>1.2 MB</b>. Worse, every change of address must be made in 3 places. If a clerk updates only the hostel file, the library still has the old address: an inconsistency.")
+ h("Four characteristics of the database approach (Navathe)")
+ ol("<b>Self-describing nature</b>: the database stores its own description (metadata) in the catalog. A file-based program carries the file layout inside its own code instead.",
     "<b>Insulation between programs and data</b> (<b>program–data independence</b>): the structure of the data is kept in the catalog, not inside programs. So you can change the storage without rewriting programs.",
     "<b>Support for multiple views</b>: each user can see a different part or shape of the same data.",
     "<b>Sharing of data and multi-user transaction processing</b>: many users work at the same time, and the DBMS keeps their work correct (concurrency control).")
+ h("Terms asked as one-liners")
+ table(["Term", "Meaning"],
  ["<b>Metadata</b>", "Data about data: table names, column types, constraints"],
  ["<b>Data dictionary / system catalog</b>", "Where the DBMS keeps the metadata (section [[d-catalog]])"],
  ["<b>Schema</b>", "The design or structure of the database. It changes rarely (also called the <b>intension</b>)"],
  ["<b>Instance / state</b>", "The data in the database at one moment. It changes all the time (also called the <b>extension</b>)"],
  ["<b>Data independence</b>", "Changing the schema at one level without changing the level above"],
  ["<b>Data abstraction</b>", "Hiding storage details from users and showing only what they need"],
  ["<b>Query</b>", "A request to read or change data"],
  ["<b>Transaction</b>", "A group of operations that must succeed or fail together, like a money transfer"],
  ["<b>DBA</b>", "Database Administrator: the person in charge of the whole database"])
+ trap("Schema = <b>intension</b> (design); instance = <b>extension</b> (current data). Metadata is kept in the <b>data dictionary</b>, not in user tables. 'Redundancy' and 'inconsistency' are different words: redundancy is duplication, inconsistency is copies that disagree.")
)),

S("d-adv", "Advantages, Disadvantages and When Not to Use a DBMS", (
plain("A DBMS fixes the problems of files, but it is not free. It costs money, needs trained people and adds overhead to every operation. For a small, simple, single-user job, plain files can be the better choice.",
      analogy="A DBMS is like a bank locker. It is very safe and well organised, but you would not use a bank locker to keep your house keys that you need every five minutes.")
+ h("Advantages, with the reason behind each")
+ table(["Advantage", "Why it happens"],
  ["<b>Controlled redundancy</b>", "Data is stored once in an integrated schema. Some copies are kept on purpose (indexes, replicas) but the DBMS keeps them in step"],
  ["<b>Consistency</b>", "With one copy there is nothing to disagree with"],
  ["<b>Data sharing</b>", "Many programs and users read the same database"],
  ["<b>Integrity</b>", "Rules such as NOT NULL, CHECK and FOREIGN KEY are declared once and checked on every change"],
  ["<b>Security</b>", "Users get only the rights they need (GRANT, views); see section [[d-sec]]"],
  ["<b>Backup and recovery</b>", "The log lets the DBMS undo half-done work and redo committed work after a crash"],
  ["<b>Concurrency control</b>", "Locks or timestamps stop users from overwriting each other's work"],
  ["<b>Data independence</b>", "Programs do not depend on how data is stored (section [[d-arch]])"],
  ["<b>Standards</b>", "SQL, naming rules and formats can be enforced across the organisation"],
  ["<b>Faster development</b>", "A new report is a new query, not a new program"],
  ["<b>Better decisions</b>", "Integrated data gives one true picture for the whole organisation"])
+ h("Disadvantages")
+ ul("<b>Cost</b>: software licences, stronger hardware, trained staff (a DBA).",
     "<b>Complexity</b>: a DBMS is a large, complex program; designers must understand it well.",
     "<b>Size</b>: it needs a lot of disk and memory.",
     "<b>Performance overhead</b>: security checks, concurrency control, recovery logging and the catalog add work to every operation. A hand-written file program for one simple task can be faster.",
     "<b>Higher impact of a failure</b>: all users depend on one system, so a failure affects everyone (a single point of failure, unless it is replicated).",
     "<b>Conversion cost</b>: moving old file-based systems into a DBMS takes time and money.")
+ h("When not to use a DBMS")
+ ul("The data and the programs are <b>simple, well-defined and not expected to change</b>.",
     "There is <b>only one user</b> and no need for sharing or concurrency.",
     "<b>Strict real-time</b> needs that the DBMS overhead cannot meet, such as some embedded controllers.",
     "<b>Very limited storage</b>, such as small embedded devices where a full DBMS will not fit (a tiny embedded library like SQLite may still fit).",
     "The data does not fit tables well and is only appended and read in order, such as <b>log files</b> or large video files (usually the file stays on disk and only its path is stored in the database).")
+ example("Decide: (a) a bank's core accounts system; (b) a washing machine's control chip storing 10 settings; (c) one person's monthly grocery list; (d) a railway reservation system.<br>"
          "(a) DBMS: many users, money, needs ACID and recovery. (b) No DBMS: tiny storage, real-time control, data never changes in shape. (c) No DBMS: a simple file or spreadsheet is enough; single user. (d) DBMS: heavy concurrency (two people must not get the same berth).<br>"
          "<b>Answer: DBMS for (a) and (d); files for (b) and (c).</b>")
+ trap("'Performance overhead' and 'cost' are disadvantages; 'reduced redundancy' is an advantage. Note the exact phrase: a DBMS gives <b>controlled</b> redundancy, not <b>zero</b> redundancy. Foreign keys, indexes and replicas are deliberate redundancy.")
)),

S("d-schema", "Schema, Instance and Database States", (
plain("The <b>schema</b> is the plan of the database: which tables, which columns, which types and which rules. The <b>instance</b> is the actual data in it right now. The schema is written once and changed rarely. The instance changes with every INSERT, UPDATE and DELETE.",
      analogy="The schema is the printed form with blank boxes: Name, Roll No, Marks. The instance is the pile of filled-in forms on the desk today.")
+ table(["", "Schema", "Instance"],
  ["Also called", "<b>Intension</b>, database description", "<b>Extension</b>, database state, snapshot, occurrence"],
  ["What it is", "Structure: names, types, constraints", "The rows present at one moment"],
  ["How often it changes", "Rarely (by DDL such as ALTER TABLE)", "Often (by DML such as INSERT)"],
  ["Where it is kept", "Data dictionary (catalog)", "Data files"],
  ["Analogy in programming", "A variable's type declaration", "The value the variable holds now"])
+ h("Database states")
+ ul("<b>Empty state</b>: the schema has been defined but no data loaded yet.",
     "<b>Initial state</b>: the database right after the data is first loaded.",
     "<b>Current state</b>: the data at this moment. Every update creates a new state.",
     "<b>Valid state</b>: a state that satisfies every rule (constraint) in the schema. The DBMS's job is to make sure the database moves only from one valid state to another valid state.")
+ h("Schemas at each level")
+ ul("<b>Physical schema</b>: how data is stored (internal level). One per database.",
     "<b>Logical schema</b>: the tables and constraints (conceptual level). One per database.",
     "<b>Subschema / view schema</b>: what one user group sees (external level). There can be many.",
     "<b>Schema diagram</b>: a drawing of the schema (table names with their columns, keys underlined). It shows structure only, never the data.",
     "<b>Schema evolution</b>: the rare event of changing the schema, for example adding a new column for Aadhaar number.")
+ example("Table STUDENT(Roll, Name) is created. Then 3 rows are inserted, 1 row is deleted and 1 column 'Email' is added.<br>"
          "CREATE TABLE → the <b>schema</b> is defined; the instance is empty (empty state).<br>"
          "3 INSERTs and 1 DELETE → the <b>instance</b> changes 4 times (4 new states); the schema does not change.<br>"
          "ALTER TABLE ADD Email → the <b>schema</b> changes (schema evolution).<br>"
          "<b>Answer: schema changed twice (create, alter); instance changed 4 times; final instance has 2 rows.</b>")
+ example("A database has a three-level architecture with 4 user groups, each with its own view. How many schemas are there?<br>"
          "External schemas = 4 (one per view); conceptual = 1; internal = 1.<br>"
          "<b>Total = 6 schemas.</b> There are only <b>two kinds</b> of mapping (external/conceptual and conceptual/internal), although each of the 4 views has its own external/conceptual mapping.")
+ trap("Only the <b>external</b> level can have many schemas. Conceptual and internal are one each. A schema diagram never shows rows. 'Snapshot' and 'extension' mean instance, not schema.")
)),

S("d-arch", "Three-Schema Architecture and Data Independence", (
plain("The <b>ANSI/SPARC</b> architecture (1975) splits a database into three levels. Users see only their own <b>view</b>, never the files. The aim is <b>data independence</b>: you can change a lower level without breaking the level above.",
      analogy="Think of a car. The driver sees the steering and pedals (external). The design drawing shows all the parts and how they connect (conceptual). The mechanic sees the actual bolts and wires (internal). The company can change the engine without changing how you drive.")
+ ARCH_SVG
+ table(["Level", "Also called", "Describes", "Who uses it"],
  ["<b>External</b>", "View level, user level, subschema", "Only the part of the data one user group needs. There can be many", "End users"],
  ["<b>Conceptual</b>", "Logical level", "The whole database: entities, attributes, relationships, constraints. There is only one", "DBA, designers"],
  ["<b>Internal</b>", "Physical level", "How data is stored: files, record formats, indexes, access paths. There is only one", "DBMS, system programmers"])
+ h("Why three levels?")
+ ul("Different users need different <b>views</b>: the exam cell needs marks, the accounts office needs fees. Neither should see everything.",
     "Users should not need to know <b>storage details</b> such as blocks, pointers or indexes.",
     "The DBA should be able to <b>change storage</b> (for example move to faster disks) without disturbing anyone.",
     "The DBA should be able to <b>add to the logical design</b> (a new table) without breaking old programs.")
+ h("What a mapping does")
+ p("A <b>mapping</b> is the translation between two levels. When a user queries a view, the DBMS uses the <b>external/conceptual mapping</b> to turn it into a query on the real tables. Then it uses the <b>conceptual/internal mapping</b> to find the actual records on disk. When a lower level changes, only the mapping is updated; the level above is untouched. That is exactly what 'data independence' means.")
+ h("Two kinds of data independence")
+ table(["Type", "Change made at", "Without changing", "Example", "Difficulty"],
  ["<b>Physical</b>", "Internal level", "Conceptual schema", "Add an index, move files to a new disk, change the record layout", "Easier"],
  ["<b>Logical</b>", "Conceptual level", "External views and programs", "Add a column or table, split a table into two", "<b>Harder</b>"])
+ p("<b>Why is logical independence harder?</b> Programs and views are written in terms of tables and columns, which belong to the conceptual level. If a column used by a program is removed or renamed, the program must change. Programs almost never mention files or indexes, so internal changes are easy to hide.")
+ example("Classify each change: (1) create a B+ tree index on Roll_No; (2) add a column Email to STUDENT; (3) move the data files from HDD to SSD; (4) split EMPLOYEE into EMP_PERSONAL and EMP_PAY; (5) change the file organisation from heap to hashed; (6) compress the data blocks.<br>"
          "Internal-level changes (need <b>physical</b> independence): 1, 3, 5, 6.<br>"
          "Conceptual-level changes (need <b>logical</b> independence): 2, 4. For 4, old programs still work if a view EMPLOYEE is defined as the join of the two new tables.<br>"
          "<b>Answer: physical = 1, 3, 5, 6; logical = 2, 4.</b>")
+ example("A bank: the teller's external view is ACCOUNT(Acc_No, Name, Balance). The loan officer's view is LOAN(Loan_No, Name, Amount). The conceptual schema has CUSTOMER, ACCOUNT, LOAN and BORROWER tables with keys. The internal schema says ACCOUNT is stored as a B+ tree on Acc_No in 4 KB blocks.<br>"
          "If the DBA rebuilds ACCOUNT as a hash file, only the conceptual/internal mapping changes. The teller's screen is the same. <b>This is physical data independence.</b>")
+ note("Korth's book calls the three levels of <b>data abstraction</b> the <b>physical, logical and view</b> levels. They are the same as internal, conceptual and external. Many real DBMSs do not separate the three levels fully, because each mapping costs time at run time.")
+ trap("<b>Logical</b> data independence is <b>harder</b> to achieve than physical, because programs depend on the logical structure. There are three schema levels but only <b>two mappings</b>. 'Adding an index' is physical; 'adding a column' is logical.")
)),

S("d-models", "Data Models: Hierarchical, Network, Relational and Others", (
plain("A <b>data model</b> is a set of ideas for describing data, relationships and rules. It is the 'shape' the database takes. Every data model has three parts: the <b>structures</b> (how data is arranged), the <b>operations</b> (how you read and change it) and the <b>constraints</b> (rules the data must obey).")
+ table(["Model", "Structure", "Relationship", "Examples / facts"],
  ["<b>Hierarchical</b>", "Tree (parent → children)", "<b>1:N</b> only, each child has one parent", "IBM <b>IMS</b> (1960s). Windows Registry and XML look like this"],
  ["<b>Network</b>", "Graph of records joined by links (owner–member <b>sets</b>)", "M:N possible (through a link record; each set is 1:N)", "<b>CODASYL</b> / DBTG standard; IDMS"],
  ["<b>Relational</b>", "Tables (relations)", "Through keys (foreign keys)", "<b>E. F. Codd, 1970</b>, IBM. Oracle, MySQL, DB2, PostgreSQL"],
  ["<b>Entity–Relationship</b>", "Entities, attributes, relationships (diagram)", "Any cardinality", "<b>Peter Chen, 1976</b>. A <i>conceptual</i> (design) model"],
  ["Object-oriented", "Objects, classes, inheritance", "References between objects", "db4o, ObjectDB; good for CAD and multimedia"],
  ["Object-relational", "Tables plus user-defined types and inheritance", "Keys and references", "PostgreSQL, Oracle"],
  ["Semi-structured", "Self-describing data, flexible structure", "Nesting", "XML, JSON"],
  ["NoSQL", "Document, key-value, column-family, graph", "Varies", "MongoDB, Redis, Cassandra, Neo4j (section [[d-nosql]])"])
+ h("Hierarchical model in more detail")
+ ul("Data is a <b>tree</b>. The top record is the <b>root</b>. Each child record has exactly <b>one parent</b>; a parent can have many children.",
     "To reach a record you start at the root and walk down. This is called <b>navigational</b> access: the program must know the path.",
     "An M:N relationship cannot be stored directly. The child records are <b>duplicated</b> under every parent, or IMS uses <b>virtual (pointer) records</b> to avoid the copies.",
     "Deleting a parent deletes all its children.")
+ h("Network model in more detail")
+ ul("Data is a <b>graph</b>. A child (member) can have <b>several parents</b> (owners), so it is more flexible than a tree.",
     "Relationships are <b>set types</b>: one owner record type and one member record type, linked by pointers. Each set is 1:N.",
     "An M:N relationship is stored with an extra <b>link (junction) record</b> that is a member of two sets.",
     "Proposed by Charles Bachman's IDS; standardised by the <b>CODASYL DBTG</b> report (1971). Access is still navigational.")
+ h("Comparing the three record-based models")
+ table(["Feature", "Hierarchical", "Network", "Relational"],
  ["Structure", "Tree", "Graph", "Tables"],
  ["Links stored as", "Physical pointers", "Physical pointers", "Matching values (keys)"],
  ["M:N relationships", "Not directly (duplicates)", "Yes, via link records", "Yes, via a separate table"],
  ["Access style", "Navigational, procedural", "Navigational, procedural", "Declarative (SQL)"],
  ["Data independence", "Poor", "Poor", "<b>Good</b>"],
  ["Ease of use", "Hard", "Hard", "Easy"],
  ["Speed for fixed, known paths", "Very fast", "Fast", "Slower (joins), but optimiser helps"])
+ example("An M:N relationship: 100 students, each taking 3 of 5 courses. How many student records are stored?<br>"
          "<b>Hierarchical</b> (tree rooted at COURSE): each student appears under each course taken, so 100 × 3 = <b>300 student records</b> (each student's details copied 3 times).<br>"
          "<b>Relational</b>: STUDENT has <b>100</b> rows, COURSE has 5 rows, and ENROLS has 300 small rows of (Roll, Course_ID) only. Each student's details are stored once.")
+ h("Levels of data models")
+ ul("<b>Conceptual (high-level)</b>: close to how users think, e.g. the ER model.",
     "<b>Representational (implementation)</b>: what a DBMS actually implements, e.g. the relational, network or hierarchical model. These are also called <b>record-based</b> models.",
     "<b>Physical (low-level)</b>: how data is stored on disk.")
+ trap("The relational model was proposed by <b>Codd (1970)</b> in the paper 'A Relational Model of Data for Large Shared Data Banks'. The ER model is by <b>Peter Chen (1976)</b>. The hierarchical model supports only <b>one-to-many</b>. The ER model is a <b>conceptual</b> model, not an implementation model: no DBMS stores data 'as ER'.")
)),

S("d-struct", "DBMS Internals: Query Processor and Storage Manager", (
plain("Inside a DBMS there are two big parts. The <b>query processor</b> understands your SQL and decides the best way to run it. The <b>storage manager</b> reads and writes the disk safely. Every SQL statement passes through both.",
      analogy="In a restaurant, the waiter and head chef (query processor) take your order and plan how to cook it. The kitchen staff and store room (storage manager) actually fetch the ingredients and cook.")
+ STRUCT_SVG
+ h("Query processor components")
+ table(["Component", "Job"],
  ["<b>DDL interpreter</b>", "Reads DDL statements (CREATE, ALTER) and records the definitions in the data dictionary"],
  ["<b>DML compiler</b>", "Turns a DML statement into a low-level <b>evaluation plan</b> and picks the cheapest plan (<b>query optimisation</b>)"],
  ["DML pre-compiler", "In embedded SQL (SQL inside a C or Java program), replaces the SQL statements with ordinary function calls of the host language"],
  ["<b>Query evaluation engine</b>", "Runs the low-level plan chosen by the DML compiler"])
+ h("Storage manager components")
+ table(["Component", "Job"],
  ["<b>Authorisation and integrity manager</b>", "Checks that the user has permission and that constraints are not broken"],
  ["<b>Transaction manager</b>", "Keeps the database consistent despite failures (recovery) and stops concurrent transactions from clashing (concurrency control). It contains the <b>concurrency-control manager</b> and the <b>recovery manager</b>"],
  ["<b>File manager</b>", "Allocates space on disk and manages the files and data structures"],
  ["<b>Buffer manager</b>", "Brings blocks from disk into main memory and decides which blocks stay in the memory cache (buffer pool)"])
+ h("What the storage manager keeps on disk")
+ ul("<b>Data files</b>: the tables themselves.",
     "<b>Data dictionary</b>: the metadata (section [[d-catalog]]).",
     "<b>Indexes</b>: fast lookup structures such as B+ trees (section [[d-index]]).",
     "<b>Statistics</b>: number of rows, number of distinct values and so on. The optimiser uses them to estimate the cost of each plan.")
+ h("The life of one query, step by step")
+ ol("<b>Parsing and translation</b>: the parser checks the syntax and checks the names against the catalog, then turns the SQL into a relational-algebra expression.",
     "<b>Optimisation</b>: the optimiser builds several equivalent plans and picks the one with the lowest estimated cost (mostly disk-block reads), using catalog statistics.",
     "<b>Evaluation</b>: the evaluation engine runs the plan. It asks the storage manager for blocks.",
     "<b>Storage access</b>: the buffer manager returns the block from memory if it is cached; otherwise the file manager reads it from disk.",
     "<b>Result</b>: rows go back to the user. Section [[d-query]] covers the optimisation rules.")
+ h("Why the buffer manager matters")
+ p("A disk read is roughly a thousand to a hundred thousand times slower than a memory read. So the DBMS keeps recently used blocks in memory. When memory is full, the buffer manager must throw one block out (the <b>replacement policy</b>, often LRU: least recently used). It can also <b>pin</b> a block (not allowed to be thrown out while in use) and <b>force</b> a block (write it to disk now, needed for recovery).")
+ example("A query needs 20 blocks. 15 are already in the buffer pool. A memory access takes 0.0001 ms and a disk read takes 10 ms. Ignore other costs.<br>"
          "Time = 15 × 0.0001 + 5 × 10 = 0.0015 + 50 = <b>about 50 ms</b>.<br>"
          "With no blocks cached it would be 20 × 10 = 200 ms. So the cache saves 150 ms, which is why the buffer manager exists.")
+ trap("The <b>DML compiler</b> does query optimisation. The <b>buffer manager</b> decides what is cached in memory. The <b>DDL interpreter</b> writes to the data dictionary. Concurrency control and recovery both live inside the <b>transaction manager</b>, which is part of the storage manager, not the query processor.")
)),

S("d-catalog", "Data Dictionary and System Catalog", (
plain("The <b>data dictionary</b> (or <b>system catalog</b>) is the DBMS's own notebook about the database. It stores <b>metadata</b>: the names of tables and columns, their types, keys, constraints, views, indexes, users and their rights. In a relational DBMS the catalog is itself a set of <b>tables</b>, so you can query it with SQL.",
      analogy="A library's card catalogue does not contain the books. It tells you which books exist, who wrote them and which shelf they are on.")
+ h("What is stored in the catalog")
+ table(["Kind of metadata", "Examples"],
  ["Structure", "Table names, column names, data types, sizes"],
  ["Constraints", "Primary keys, foreign keys, NOT NULL, CHECK, UNIQUE"],
  ["Views", "The name and the defining query of every view"],
  ["Storage", "Which file holds each table, file organisation, indexes on each table"],
  ["Security", "User names, passwords (hashed), roles, granted privileges"],
  ["Statistics", "Number of rows, number of blocks, distinct values per column (used by the optimiser)"])
+ h("Kinds of data dictionary")
+ table(["Type", "Meaning"],
  ["<b>Active</b> (integrated)", "Updated <b>automatically</b> by the DBMS whenever the schema changes. Always correct. All modern relational DBMSs have one"],
  ["<b>Passive</b> (non-integrated, stand-alone)", "Kept separately, often <b>by hand</b> or by a separate tool. It can go out of date"])
+ h("Who uses it")
+ ul("The <b>DDL interpreter</b> writes to it after every CREATE, ALTER or DROP.",
     "The <b>parser</b> reads it to check that the tables and columns in a query exist.",
     "The <b>optimiser</b> reads its statistics to choose a plan.",
     "The <b>authorisation manager</b> reads it to check privileges.",
     "The DBA and users read it to learn about the database.")
+ h("Real examples")
+ table(["DBMS", "Catalog views"],
  ["Oracle", "USER_TABLES, ALL_TABLES, DBA_TABLES, USER_TAB_COLUMNS, USER_CONSTRAINTS; DESCRIBE table shows a table's columns"],
  ["MySQL, PostgreSQL, SQL Server", "<b>INFORMATION_SCHEMA</b> (the SQL-standard catalog): TABLES, COLUMNS, VIEWS. PostgreSQL also has pg_catalog"])
+ p("Codd's rule 4 says the catalog must be stored in tables and be queryable with the same language as user data (section [[d-codd]]).")
+ example("Which of these is stored in the data dictionary? (a) the salary of employee 101; (b) the fact that Salary is NUMBER(8,2); (c) the definition of view HIGH_PAID; (d) the rows the view HIGH_PAID returns; (e) the fact that user RAVI may SELECT from EMP.<br>"
          "(a) is data. (d) is not stored at all: a view's rows are computed when it is queried. (b), (c) and (e) are metadata.<br>"
          "<b>Answer: (b), (c) and (e).</b>")
+ trap("Users normally only <b>read</b> the catalog. It changes automatically when you run DDL or GRANT, never by INSERT into catalog tables. An ordinary view's data is <b>not</b> stored; only its definition is in the catalog (a materialised view is the exception).")
)),

S("d-users", "The DBA and Database Users", (
plain("Many kinds of people work with a database. Some <b>design and run</b> it (the DBA, designers). Some <b>use</b> it (end users). Some <b>build software</b> on it (application programmers). Exams often ask you to match a person to a category.")
+ h("Duties of the DBA")
+ ul("<b>Schema definition</b>: creates the conceptual schema using DDL.",
     "<b>Storage structure and access-method definition</b>: decides file organisation and indexes.",
     "<b>Schema and physical-organisation modification</b>: changes the design when needs change.",
     "<b>Granting authorisation</b>: decides who may see or change which data (GRANT, REVOKE).",
     "<b>Routine maintenance</b>: backups, checking free disk space, monitoring and tuning performance, applying upgrades.",
     "<b>Integrity</b>: sets the constraints that keep data correct.",
     "<b>Recovery</b>: restores the database after failures.")
+ h("Data administrator (DA) vs database administrator (DBA)")
+ table(["", "Data administrator (DA)", "Database administrator (DBA)"],
  ["Focus", "Business and policy: what data the organisation needs and who owns it", "Technical: how the database is built, run and protected"],
  ["Typical work", "Data standards, data definitions, data policies", "Schema, storage, security, backup, tuning"],
  ["Level", "Manager-level, often non-technical", "Technical expert"])
+ h("Kinds of users")
+ table(["User", "How they use the database", "Example"],
  ["<b>Naive / parametric</b> end users", "Use ready-made forms and apps, repeating the same type of task", "Bank clerk, ATM user, railway booking clerk"],
  ["<b>Casual</b> end users", "Query now and then, each time differently", "Middle and senior managers"],
  ["<b>Sophisticated</b> end users", "Write their own queries using SQL or analysis tools", "Analysts, engineers, scientists"],
  ["<b>Stand-alone</b> users", "Keep personal databases with ready-made packages", "A shopkeeper using a billing app"],
  ["<b>Specialised</b> users", "Write special non-traditional applications", "CAD, expert systems, multimedia"],
  ["Application programmers", "Write programs with embedded SQL, JDBC or ODBC", "Software developers"],
  ["System analysts", "Find out end users' needs and write specifications for canned transactions", "Business analysts"])
+ h("People behind the scenes (they do not use the database's data)")
+ ul("<b>DBMS designers and implementers</b>: build the DBMS software itself (for example, the Oracle developers).",
     "<b>Tool developers</b>: build tools for design, performance monitoring and testing.",
     "<b>Operators and maintenance staff</b>: run and look after the hardware and software.")
+ example("Match: (1) an IRCTC booking clerk; (2) a data scientist writing SQL; (3) a developer writing a Java billing program with JDBC; (4) the person who decides indexes and backups; (5) a CEO who checks a report once a month.<br>"
          "<b>Answer: (1) naive / parametric; (2) sophisticated; (3) application programmer; (4) DBA; (5) casual.</b>")
+ trap("Bank tellers and ATM users are <b>naive</b> (parametric) users, not casual. Managers who query occasionally are <b>casual</b>. Defining the schema, granting access and planning backups are DBA jobs. DBMS designers are 'workers behind the scene', not database users.")
)),

S("d-lang", "Database Languages: DDL, DML, DCL, TCL", (
plain("SQL commands fall into groups. Exams love asking 'Which group does this command belong to?' The group tells you what the command touches: the <b>structure</b> (DDL), the <b>data</b> (DML), the <b>permissions</b> (DCL) or the <b>transaction</b> (TCL).")
+ table(["Group", "Full form", "Commands", "Purpose"],
  ["<b>DDL</b>", "Data Definition Language", "CREATE, ALTER, DROP, <b>TRUNCATE</b>, RENAME, COMMENT", "Define or change structure"],
  ["<b>DML</b>", "Data Manipulation Language", "SELECT, INSERT, UPDATE, DELETE, MERGE", "Work with the data"],
  ["DQL", "Data Query Language", "SELECT", "Some books put SELECT in its own group"],
  ["<b>DCL</b>", "Data Control Language", "<b>GRANT, REVOKE</b>", "Permissions"],
  ["<b>TCL</b>", "Transaction Control Language", "<b>COMMIT, ROLLBACK, SAVEPOINT</b>, SET TRANSACTION", "Control transactions"],
  ["SDL / VDL", "Storage / View Definition Language", "(part of DDL in practice)", "Internal schema / external views"])
+ p("In theory (Navathe) there is a separate language for each level: <b>SDL</b> for the internal schema, <b>DDL</b> for the conceptual schema and <b>VDL</b> for views. In practice SQL does all three: CREATE INDEX (storage), CREATE TABLE (conceptual), CREATE VIEW (view).")
+ h("Procedural vs non-procedural DML")
+ ul("<b>Procedural</b> (low-level): you say <i>what</i> data you want <b>and how</b> to get it. Relational algebra is procedural. Old navigational DMLs work one record at a time ('record-at-a-time').",
     "<b>Non-procedural / declarative</b> (high-level): you say only <i>what</i> you want. SQL and relational calculus are declarative. They work on a whole set of rows at once ('set-at-a-time').",
     "A DML used inside a programming language (C, Java) is a <b>data sublanguage</b>; the programming language is the <b>host language</b>. See section [[d-plsql]] for embedded SQL.")
+ h("DELETE vs TRUNCATE vs DROP")
+ table(["", "DELETE", "TRUNCATE", "DROP"],
  ["Group", "DML", "<b>DDL</b>", "DDL"],
  ["Removes", "Chosen rows (WHERE allowed)", "All rows", "The whole table: data and structure"],
  ["Rollback", "Yes, before commit", "Not in Oracle / MySQL (auto-commit)", "Not in Oracle / MySQL"],
  ["Triggers fire?", "Yes (row triggers)", "No", "No"],
  ["Speed", "Slow (logs each row)", "Fast (frees whole pages)", "Fast"],
  ["Table still exists?", "Yes", "Yes, empty", "No"],
  ["Indexes, constraints, grants", "Kept", "Kept", "Removed with the table"])
+ h("Auto-commit and DDL")
+ p("In Oracle and MySQL, every DDL statement does an <b>implicit COMMIT</b> before and after it runs. So any earlier uncommitted DML is made permanent, and the DDL itself cannot be rolled back. This is why TRUNCATE (a DDL) cannot be undone with ROLLBACK there. (PostgreSQL and SQL Server allow DDL inside a transaction, but the exam answer is 'TRUNCATE cannot be rolled back'.)")
+ example("Table T is empty. Run in order: INSERT 1; SAVEPOINT A; INSERT 2; SAVEPOINT B; INSERT 3; ROLLBACK TO A; INSERT 4; COMMIT. Which rows are in T?<br>"
          "After ROLLBACK TO A, rows 2 and 3 are undone (everything after savepoint A). Row 1 stays. Then row 4 is inserted, and COMMIT makes 1 and 4 permanent.<br>"
          "<b>Answer: rows 1 and 4.</b>")
+ example("In Oracle, table T is empty. Run: INSERT 1; COMMIT; INSERT 2; CREATE TABLE T2 (x INT); INSERT 3; ROLLBACK. Which rows are in T?<br>"
          "CREATE TABLE is DDL, so it commits row 2 automatically. ROLLBACK then undoes only row 3.<br>"
          "<b>Answer: rows 1 and 2.</b>")
+ example("Table EMP has 100 rows. (a) DELETE FROM EMP WHERE Salary &gt; 50000 removes 40 rows, then ROLLBACK. (b) TRUNCATE TABLE EMP, then ROLLBACK (Oracle).<br>"
          "(a) DELETE is DML, so ROLLBACK brings the 40 rows back: <b>100 rows</b>.<br>"
          "(b) TRUNCATE is DDL with auto-commit: <b>0 rows</b>, and the table still exists.")
+ example("Classify: CREATE VIEW, MERGE, REVOKE, SAVEPOINT, RENAME, SELECT, ALTER, COMMIT.<br>"
          "<b>DDL</b>: CREATE VIEW, RENAME, ALTER. <b>DML</b>: MERGE, SELECT (SELECT is DQL in some books). <b>DCL</b>: REVOKE. <b>TCL</b>: SAVEPOINT, COMMIT.")
+ note("More on GRANT, REVOKE and the TCL commands in SQL is in section [[d-view]].")
+ trap("TRUNCATE is <b>DDL</b>, not DML, even though it removes data. SELECT is DML (or DQL). GRANT and REVOKE are DCL. COMMIT, ROLLBACK and SAVEPOINT are TCL. ROLLBACK TO a savepoint undoes only the work after that savepoint and does <b>not</b> end the transaction.")
)),

S("d-tier", "Client–Server and 1-Tier, 2-Tier, 3-Tier Architectures", (
plain("A <b>tier</b> is a separate layer (often a separate machine) that does one job. There are three jobs in any database application: the <b>user interface</b> (presentation), the <b>business logic</b> (the rules, like 'no withdrawal above balance') and the <b>data</b> (the DBMS). The tier architecture tells you where each job runs.",
      analogy="In a 2-tier restaurant you walk into the kitchen and talk to the cook directly. In a 3-tier restaurant you talk to a waiter, and only the waiter talks to the kitchen. The kitchen is safer and less crowded.")
+ table(["Architecture", "Where things run", "Example", "Good points", "Weak points"],
  ["<b>1-tier</b> (single-tier)", "Interface, logic and database all on one machine", "A desktop app using SQLite; MS Access on one PC", "Simple, fast, no network", "One user, no sharing"],
  ["<b>2-tier</b> (client–server)", "Client: interface + business logic. Server: DBMS. The client talks to the DBMS directly via <b>ODBC / JDBC</b>", "A college billing app on office PCs connected to one MySQL server", "Easy to build; good for a small number of users inside one office", "Poor scaling (each client holds a DB connection); logic copied on every client; less secure (clients reach the DB directly)"],
  ["<b>3-tier</b>", "Client (browser) → <b>application server</b> (business logic) → database server", "Internet banking, IRCTC, any web app", "Scales to many users; logic in one place; DB hidden from users (more secure)", "More complex; one more hop adds a little delay"],
  ["n-tier", "3-tier with more layers: web server, app server, cache, DB, etc.", "Large e-commerce sites", "Very scalable, each layer can grow alone", "Most complex"])
+ h("Client–server words")
+ ul("<b>Client</b>: the machine or program that asks for a service. <b>Server</b>: the one that provides it.",
     "<b>Thin client</b>: does little except show the screen (a browser in 3-tier). <b>Fat (thick) client</b>: also runs business logic (common in 2-tier).",
     "<b>Middleware</b>: software in between that connects them, such as ODBC, JDBC or an application server.",
     "<b>ODBC</b> (Open Database Connectivity) is a standard API from Microsoft for any language. <b>JDBC</b> is the Java version.")
+ example("A 2-tier app has 1,000 users, and each client keeps one database connection open. In a 3-tier design, the application server keeps a shared <b>connection pool</b> of 50 connections.<br>"
          "2-tier: the DBMS must manage 1,000 connections. 3-tier: only 50, shared by all users in turn.<br>"
          "<b>This is the main reason 3-tier scales better.</b>")
+ trap("In <b>3-tier</b> the client <b>never</b> talks to the database directly; the application server does. In 2-tier the business logic usually sits in the client (fat client) or in stored procedures on the server. A web application is the standard example of 3-tier.")
)),

S("d-central", "Centralised, Distributed and Parallel Databases", (
plain("Databases also differ by <b>how many computers</b> hold the data and why. A <b>centralised</b> database runs on one computer. A <b>parallel</b> database uses many processors and disks close together to run faster. A <b>distributed</b> database spreads data over sites in different places, joined by a network.",
      analogy="Centralised: one shop. Parallel: one big shop with 10 billing counters. Distributed: a chain of shops in different cities that share one stock list.")
+ table(["Type", "Machines", "Main aim", "Example"],
  ["<b>Centralised</b>", "One computer (users may connect over a network)", "Simplicity", "A small college server"],
  ["<b>Client–server</b>", "One DB server, many clients", "Sharing", "Section [[d-tier]]"],
  ["<b>Parallel</b>", "Many CPUs and disks in <b>one place</b>, fast interconnect", "<b>Performance</b> (speed)", "Data-warehouse appliances, Teradata"],
  ["<b>Distributed</b>", "Several <b>sites</b> far apart, slower network", "Availability, local control, local speed", "A bank with data at each regional office (section [[d-dist]])"],
  ["Cloud", "Rented machines from a provider", "Pay-as-you-go, elastic size", "Amazon RDS, Google Cloud SQL"])
+ h("Parallel database architectures")
+ table(["Architecture", "What is shared", "Notes"],
  ["<b>Shared memory</b>", "All CPUs share the same memory and disks", "Fast communication, but does not scale beyond a few dozen CPUs (the memory bus is a bottleneck)"],
  ["<b>Shared disk</b>", "Each CPU has its own memory; all share the disks", "Good fault tolerance (if a CPU fails, others reach the disks). Oracle RAC"],
  ["<b>Shared nothing</b>", "Each node has its own CPU, memory and disk; nodes talk over the network", "<b>Scales best</b>; used by Teradata, most big-data and NoSQL systems"],
  ["Hierarchical (hybrid)", "Mix: shared-nothing between groups, shared memory inside a group", "Used in large systems"])
+ h("Speed-up and scale-up")
+ ul("<b>Speed-up</b>: the <i>same</i> job on a <i>bigger</i> system. Speed-up = time on small system ÷ time on large system. <b>Linear</b> speed-up means N times the hardware gives N times faster.",
     "<b>Scale-up</b>: an N times <i>bigger</i> job on an N times <i>bigger</i> system. Scale-up = time of small job on small system ÷ time of big job on big system. <b>Linear</b> scale-up = 1 (the time stays the same).",
     "Both are usually <b>sub-linear</b> because of start-up costs, interference (fighting for shared resources) and skew (one part of the job is bigger than the rest).")
+ example("A query takes 120 s on 1 processor and 40 s on 4 processors.<br>"
          "Speed-up = 120 ÷ 40 = <b>3</b>. Linear would be 4, so this is <b>sub-linear</b> speed-up.")
+ example("A job takes 60 s on 2 nodes. A job 4 times as big takes 75 s on 8 nodes (4 times as many).<br>"
          "Scale-up = 60 ÷ 75 = <b>0.8</b>. Linear scale-up would be 1, so this is sub-linear.")
+ h("Parallel vs distributed")
+ table(["", "Parallel database", "Distributed database"],
  ["Location", "One place (one data centre)", "Sites far apart"],
  ["Network", "Very fast interconnect", "Slower, may fail"],
  ["Main goal", "Speed", "Availability, local autonomy"],
  ["Administration", "One", "Each site may have its own"],
  ["Main cost in queries", "Disk and CPU", "<b>Data sent over the network</b>"])
+ trap("Speed-up keeps the <b>job fixed</b>; scale-up grows the <b>job and the system together</b>. Linear speed-up = N; linear scale-up = 1. <b>Shared nothing</b> scales best. A parallel database aims at speed; a distributed database aims at availability and local control.")
)),
]
