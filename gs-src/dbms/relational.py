from h import S, plain, key, trap, note, h, p, ul, ol, table, example, code

PART = "Part 3 — Relational Model, Algebra and Calculus"
NAV = "Relational Model"

# Small sample tables reused by several sections.
EMP_T = table(["Eid", "Name", "Dept", "Sal"],
  ["E1", "Asha", "CS", "50"],
  ["E2", "Ravi", "IT", "40"],
  ["E3", "Meena", "CS", "60"],
  ["E4", "Kiran", "HR", "30"])

DEPT_T = table(["Dept", "City"],
  ["CS", "Delhi"],
  ["IT", "Pune"],
  ["EE", "Chennai"])

SECTIONS = [

S("d-rel", "Relational Model: Terms, Properties and Integrity Constraints", (
plain("In the relational model, all data is kept in <b>relations</b> (tables). Each row is a <b>tuple</b>, and each column is an <b>attribute</b>. E. F. <b>Codd</b> of IBM proposed this model in <b>1970</b>.",
      "Why tables? A table is easy to understand, and it is backed by simple set mathematics. Because of that maths, a query can be rewritten into a faster but equivalent form (query optimisation).",
      analogy="A relation is like an attendance register. The printed column headings are the <b>schema</b>; the names written in on a given day are the <b>instance</b>.")
+ table(["Formal term", "Everyday term", "Meaning"],
  ["Relation", "Table", "A set of tuples"],
  ["Tuple", "Row / record", "One entry"],
  ["Attribute", "Column / field", "One property"],
  ["<b>Degree</b> (arity)", "Number of columns", "Student(Roll, Name, Dept) has degree 3"],
  ["<b>Cardinality</b>", "Number of rows", "A table with 50 rows has cardinality 50"],
  ["Domain", "Allowed values of a column", "Must be <b>atomic</b> (cannot be split)"],
  ["Relation schema (<b>intension</b>)", "Table heading", "Student(Roll, Name, Dept). Changes rarely"],
  ["Relation instance (<b>extension</b>)", "Table body", "The rows at one moment. Changes often"],
  ["Database schema", "All table headings together", "Student, Course, Enrol …"])
+ h("The mathematical definition")
+ p("If the attributes have domains D1, D2, …, Dn, a relation is a <b>subset of the Cartesian product</b> D1 × D2 × … × Dn. So a relation is just a chosen set of possible rows.")
+ example("R(A, B) with dom(A) = {1, 2} and dom(B) = {x, y, z}. Possible tuples = 2 × 3 = 6. Each of the 6 tuples is either in the relation or not, so the number of possible relation instances = 2<sup>6</sup> = <b>64</b> (this count includes the empty relation).", "Numerical")
+ h("Properties of a relation")
+ ul("No two tuples are the same (a relation is a <b>set</b>). SQL tables, however, allow duplicates (they are <b>multisets</b> or bags).",
     "The order of tuples does not matter, and neither does the order of attributes (when attributes are referred to by name).",
     "Every value is <b>atomic</b>, so there are no lists inside a cell. This is the condition for 1NF.",
     "Each attribute has a distinct name within the relation.",
     "A cell may hold <b>NULL</b>, meaning 'unknown' or 'not applicable'. NULL is not zero and not an empty string.")
+ note("Why does 'no duplicate rows' matter? Because rows are all different, the set of <b>all</b> attributes always identifies a row. So every relation has at least one super key, and therefore at least one candidate key.")
+ h("Integrity constraints")
+ table(["Constraint", "Rule", "Example"],
  ["<b>Domain</b>", "A value must come from the attribute's domain (type, range, format, NOT NULL)", "Age must be a number from 18 to 60"],
  ["<b>Key</b>", "Key values are unique", "Two students cannot share a Roll_No"],
  ["<b>Entity integrity</b>", "The <b>primary key cannot be NULL</b>", "Every student must have a Roll_No"],
  ["<b>Referential integrity</b>", "A foreign key must match an existing primary key in the referenced table, <b>or be NULL</b>", "Student.Dept must exist in Department"],
  ["Semantic / user-defined", "Business rules", "Salary &gt; 0 (CHECK), triggers, assertions"])
+ p("Why entity integrity? The primary key is how we point to a row. If it were NULL, we could not tell that row apart from another or refer to it from another table.")
+ h("Which operation can break which constraint")
+ p("Call the table that is referred to the <b>parent</b> (referenced) table, and the table holding the foreign key the <b>child</b> (referencing) table.")
+ table(["Operation", "Domain", "Key", "Entity", "Referential"],
  ["Insert into parent", "Yes", "Yes", "Yes", "<b>Never</b>"],
  ["Insert into child", "Yes", "Yes", "Yes", "Yes (FK value missing in parent)"],
  ["Delete from parent", "No", "No", "No", "Yes (children are left orphaned)"],
  ["Delete from child", "No", "No", "No", "<b>Never</b>"],
  ["Update parent's PK", "Yes", "Yes", "Yes", "Yes"],
  ["Update child's FK", "Yes", "Only if FK is part of a key", "Only if FK is part of the PK", "Yes"])
+ key("Delete can only ever break <b>referential</b> integrity. Insert can break all four. The full list of referential actions (CASCADE, SET NULL …) with chain numericals is in section [[d-refact]].")
+ trap("Entity integrity = PK not NULL. Referential integrity = FK matches a PK <b>or is NULL</b>. A foreign key <b>can</b> be NULL and can have duplicates. A relation's degree is its <b>columns</b>, cardinality its <b>rows</b>.")
+ trap("A foreign key need not have the same <b>name</b> as the key it refers to, but it must have the same <b>domain</b>. It may refer to the <b>same</b> table (self-reference), e.g. Emp.Mgr → Emp.Eid.")
)),

S("d-refact", "Referential Actions: CASCADE, SET NULL, RESTRICT and Chain Numericals", (
plain("When a parent row is deleted or its key is changed, the DBMS must decide what to do with the child rows that point to it. You choose this when you declare the foreign key.",
      analogy="A school closes a class section. It can send the students home too (CASCADE), mark them 'section not assigned' (SET NULL), move them to a default section (SET DEFAULT), or refuse to close the section while students are in it (RESTRICT).")
+ code("""
CREATE TABLE Emp (
  Eid  INT PRIMARY KEY,
  Dept CHAR(4) REFERENCES Dept(Dept)
       ON DELETE SET NULL
       ON UPDATE CASCADE
);
""")
+ table(["Action", "ON DELETE of parent row", "ON UPDATE of parent key"],
  ["<b>CASCADE</b>", "Delete all matching child rows (and their children, and so on)", "Change the child FKs to the new value"],
  ["<b>SET NULL</b>", "Set the child FK to NULL (the FK column must allow NULL)", "Set the child FK to NULL"],
  ["<b>SET DEFAULT</b>", "Set the child FK to its DEFAULT value (that value must exist in the parent)", "Same"],
  ["<b>RESTRICT</b>", "Reject the delete at once if any child row exists", "Reject the update"],
  ["<b>NO ACTION</b> (default in SQL standard)", "Reject the statement if, at the end of it, a child row is orphaned", "Same"])
+ ul("RESTRICT and NO ACTION usually give the <b>same</b> result. The difference: RESTRICT checks immediately; NO ACTION checks at the end of the statement (and can be <b>deferred</b> to commit time).",
     "ON DELETE and ON UPDATE are set separately. A key can be CASCADE on update but RESTRICT on delete.",
     "Actions apply only to changes in the <b>parent</b>. Inserting a bad FK in the child is always rejected; there is no 'action' for it.",
     "A statement is <b>atomic</b>: if any step of a cascade chain is rejected, the whole delete is rolled back and nothing is deleted.")
+ h("Chain numerical 1: self-referencing table with CASCADE")
+ p("Emp(Eid, Mgr), where Mgr is a foreign key to Eid with ON DELETE CASCADE.")
+ table(["Eid", "Mgr"], ["1", "NULL"], ["2", "1"], ["3", "1"], ["4", "2"], ["5", "2"], ["6", "4"], ["7", "3"], ["8", "NULL"])
+ example("Delete Eid = 2. Step 1: row 2 goes. Step 2: rows whose Mgr = 2 go: rows 4 and 5. Step 3: rows whose Mgr = 4 or 5 go: row 6. Step 4: rows whose Mgr = 6: none, so stop. "
          "Deleted rows = {2, 4, 5, 6} = <b>4 rows</b>. Remaining = {1, 3, 7, 8}.",
          "Worked example (step by step)")
+ example("Same table, delete Eid = 1. Children of 1: 2, 3. Children of 2: 4, 5; of 3: 7. Children of 4: 6. Everything except row 8 goes: <b>7 rows</b> deleted. Row 8 survives because it has no manager chain to 1.")
+ p("Method: think of the table as a tree (parent → child). Deleting a node with CASCADE deletes its <b>whole subtree</b>. Count the nodes in that subtree.")
+ h("Chain numerical 2: the same deletes with other actions")
+ table(["Action on Mgr", "Delete Eid = 2", "Delete Eid = 6 (a leaf)"],
  ["CASCADE", "4 rows deleted", "1 row deleted"],
  ["SET NULL", "1 row deleted; rows 4 and 5 get Mgr = NULL", "1 row deleted"],
  ["RESTRICT / NO ACTION", "<b>Rejected</b>; 0 rows deleted (rows 4, 5 point to 2)", "1 row deleted (nothing points to 6)"])
+ h("Chain numerical 3: three tables")
+ p("Dept(D) ← Emp(Eid, D) ← Assign(Eid, Proj). Emp.D refers to Dept; Assign.Eid refers to Emp.")
+ table(["Dept", "Emp (Eid, D)", "Assign (Eid, Proj)"],
  ["D1", "(e1, D1)", "(e1, P1)"],
  ["D2", "(e2, D1)", "(e1, P2)"],
  ["", "(e3, D2)", "(e2, P1)"],
  ["", "", "(e3, P3)"])
+ example("Both FKs ON DELETE CASCADE. Delete D1: D1 (1 row) → e1, e2 (2 rows) → (e1,P1), (e1,P2), (e2,P1) (3 rows). Total = <b>6 rows</b> deleted from three tables.")
+ example("Emp.D is CASCADE but Assign.Eid is RESTRICT. Delete D1: the cascade wants to delete e1 and e2, but Assign rows point to them, so that step is refused. The <b>whole</b> statement fails: <b>0 rows</b> deleted.")
+ example("Emp.D is SET NULL. Delete D1: only D1 is deleted (1 row). e1 and e2 now have D = NULL. Assign is untouched because no Emp row was deleted.")
+ example("Emp.D is ON UPDATE CASCADE. Change D1 to D9 in Dept: e1 and e2 now show D9. <b>2 child rows</b> are updated; nothing is deleted.")
+ trap("SET NULL fails if the FK column is NOT NULL or is part of the child's primary key (entity integrity). In a cascade question, keep going level by level until no new rows are hit; students often stop after the first level.")
+ trap("Deleting a <b>child</b> row never triggers any action on the parent. CASCADE flows only from parent to child.")
)),

S("d-keys", "Keys: Super, Candidate, Primary, Foreign and More", (
plain("A <b>key</b> is a set of attributes whose values identify each row. Keys come in a family, from the biggest (super key) to the one you pick (primary key).",
      analogy="In a class, 'roll number' identifies you. 'Roll number + name' also identifies you, but the name is extra baggage. The first is a candidate key; the second is only a super key.")
+ table(["Key", "Definition", "In Student(Roll, Email, Name, Phone)"],
  ["<b>Super key</b>", "Any set of attributes that identifies rows uniquely (extra attributes allowed)", "{Roll}, {Roll, Name}, {Email, Phone}…"],
  ["<b>Candidate key</b>", "A <b>minimal</b> super key: remove any attribute and it stops being unique", "{Roll}, {Email}"],
  ["<b>Primary key</b>", "The candidate key the designer chooses. Unique and NOT NULL. One per table", "{Roll}"],
  ["<b>Alternate key</b>", "Candidate keys not chosen as primary", "{Email}"],
  ["<b>Composite key</b>", "A key with two or more attributes", "{Student_ID, Course_ID} in Enrolment"],
  ["Compound key", "A composite key in which each part is itself a foreign key (some books use it as a plain synonym of composite)", "Enrolment(Student_ID → Student, Course_ID → Course)"],
  ["<b>Foreign key</b>", "Attribute(s) that refer to the primary key (or a unique key) of another or the same table", "Enrolment.Student_ID"],
  ["<b>Unique key</b>", "Values must be unique, but NULL is allowed", "Phone (UNIQUE)"],
  ["Surrogate key", "An artificial key with no business meaning", "Auto-increment ID"],
  ["Natural key", "A key that is real-world data", "Aadhaar, PAN"],
  ["Secondary key", "An attribute used for searching, not necessarily unique", "Name"],
  ["Minimal super key", "Another name for candidate key", "—"])
+ ul("Every candidate key is a super key, but not every super key is a candidate key.",
     "Every primary key is a candidate key. Candidate keys = primary key + alternate keys.",
     "<b>Prime attribute</b>: belongs to <i>some</i> candidate key. <b>Non-prime</b>: belongs to none. These terms decide 2NF and 3NF.",
     "The set of <b>all</b> attributes is always a super key (because a relation has no duplicate rows).",
     "Candidate keys may <b>overlap</b> (share attributes), e.g. {A, B} and {B, C}.",
     "A key is a property of the <b>schema</b> (the rules), not of today's data. Two rows that happen to have different names today do not make Name a key.")
+ h("Surrogate vs natural key")
+ table(["", "Natural key (e.g. PAN)", "Surrogate key (e.g. auto ID)"],
  ["Meaning", "Has business meaning", "No meaning; just a number"],
  ["Can change?", "Yes (people correct spellings, re-issue cards)", "Never needs to change"],
  ["Size", "Often long strings", "Small integer, fast joins"],
  ["Extra duplicate check", "Built in", "Need a separate UNIQUE on the natural column"])
+ h("How many candidate keys can a relation have?")
+ p("With n attributes, no candidate key can be a subset of another (each is minimal). The largest such family is all subsets of size ⌊n/2⌋, so the maximum number of candidate keys = <b>C(n, ⌊n/2⌋)</b>.")
+ example("n = 4: C(4, 2) = <b>6</b> candidate keys at most (AB, AC, AD, BC, BD, CD). n = 5: C(5, 2) = <b>10</b>. Minimum is always 1.", "Numerical")
+ p("To <b>find</b> the candidate keys from functional dependencies, use attribute closure (section [[d-closure]]). To <b>count</b> super keys once you know the candidate keys, see section [[d-skcount]].")
+ trap("A primary key cannot be NULL, but a UNIQUE key can (most systems allow several NULLs in a UNIQUE column; SQL Server allows only one). A table has <b>one</b> primary key but may have many candidate and unique keys. A primary key may be composite: 'one primary key' does not mean 'one column'.")
)),

S("d-skcount", "Counting Super Keys: All Cases with Inclusion–Exclusion", (
plain("A set is a super key if it <b>contains at least one candidate key</b>. So counting super keys means counting the subsets of the attributes that contain some candidate key.",
      "If one candidate key has k attributes, those k are fixed (must be present). Each of the other n − k attributes can be in or out: 2 choices each. That gives 2<sup>n−k</sup>.",
      analogy="A super key is 'the key plus any luggage you like'. Each extra attribute is a bag you may or may not carry.")
+ h("Formulas (relation with n attributes)")
+ table(["Situation", "Number of super keys"],
  ["One candidate key with k attributes", "<b>2<sup>n−k</sup></b>"],
  ["Two candidate keys K1, K2", "2<sup>n−|K1|</sup> + 2<sup>n−|K2|</sup> − 2<sup>n−|K1 ∪ K2|</sup>"],
  ["Three candidate keys K1, K2, K3", "S1 + S2 + S3 − S12 − S13 − S23 + S123, where S<sub>ij</sub> = 2<sup>n−|Ki ∪ Kj|</sup>"],
  ["Two single-attribute keys A and B", "2<sup>n</sup> − 2<sup>n−2</sup> (all subsets minus those with neither A nor B)"],
  ["t single-attribute keys", "2<sup>n</sup> − 2<sup>n−t</sup>"],
  ["Every attribute alone is a candidate key", "2<sup>n</sup> − 1 (every non-empty subset)"])
+ note("Why subtract the <b>union</b>? A set that contains both K1 and K2 has been counted twice. 'Contains K1 and contains K2' is the same as 'contains K1 ∪ K2', and there are 2<sup>n−|K1 ∪ K2|</sup> such sets.")
+ h("Worked examples (easy to hard)")
+ example("R(A, B, C, D), only candidate key A. The other 3 attributes may or may not be added: 2<sup>3</sup> = <b>8</b> super keys.")
+ example("R(A, B, C, D, E), only candidate key AB. Fixed: A, B. Free: C, D, E. 2<sup>3</sup> = <b>8</b> super keys.")
+ example("R(A, B, C, D), candidate keys A and B. Supersets of A = 2<sup>3</sup> = 8; of B = 8; of AB = 2<sup>2</sup> = 4. Total = 8 + 8 − 4 = <b>12</b>. Check by the short cut: 2<sup>4</sup> − 2<sup>2</sup> = 16 − 4 = 12.")
+ example("R(A, B, C, D), candidate keys AB and CD. Supersets of AB = 2<sup>2</sup> = 4; of CD = 4; of ABCD = 1. Total = 4 + 4 − 1 = <b>7</b>.")
+ example("R(A, B, C, D), candidate keys AB and BC (they overlap in B). Supersets of AB = 4; of BC = 4; union ABC → 2<sup>1</sup> = 2. Total = 4 + 4 − 2 = <b>6</b>.")
+ example("R(A, B, C, D), candidate keys A and BC. Supersets of A = 8; of BC = 4; union ABC → 2. Total = 8 + 4 − 2 = <b>10</b>.")
+ example("R(A, B, C, D, E), candidate keys A, B and C. Singles: 16 + 16 + 16 = 48. Pairs (AB, AC, BC): 8 each = 24. Triple ABC: 4. Total = 48 − 24 + 4 = <b>28</b>. Short cut: 2<sup>5</sup> − 2<sup>2</sup> = 32 − 4 = 28.", "Worked example (three keys)")
+ example("R(A, B, C, D), candidate keys AB, BC, CA. Singles: 4 + 4 + 4 = 12. Every pair has union ABC: 2 each, so 6. Triple ABC: 2. Total = 12 − 6 + 2 = <b>8</b>. Check: a super key must contain at least two of A, B, C (4 ways) and D is free (×2) = 8.")
+ example("R(A, B, C, D, E), candidate keys A, BC, CD. Singles: 16 + 8 + 8 = 32. Pairs: A∪BC = ABC → 4; A∪CD = ACD → 4; BC∪CD = BCD → 4; sum 12. Triple ABCD → 2. Total = 32 − 12 + 2 = <b>22</b>.", "Worked example (three mixed keys)")
+ h("From FDs to the count (GATE-style)")
+ example("R(A, B, C, D) with A → B, B → C, C → A. D appears on no right side, so it is in every key. A⁺ with D: AD → ABCD. Likewise BD and CD. Candidate keys: <b>AD, BD, CD</b>. "
          "Super keys = sets containing D and at least one of A, B, C = (2<sup>3</sup> − 1) × 1 = <b>7</b>.", "Numerical")
+ example("R(A, B, C, D, E) with A → B, BC → E, ED → A. C and D are never on a right side, so they are in every key. CD⁺ = CD only. Try adding one attribute: ACD⁺ = ABCDE, BCD⁺ = ABCDE, CDE⁺ = ABCDE. Candidate keys: <b>ACD, BCD, CDE</b>. "
          "Super keys: singles 4 + 4 + 4 = 12; pairs ABCD, ACDE, BCDE → 2 each = 6; triple ABCDE → 1. Total = 12 − 6 + 1 = <b>7</b>.", "Numerical")
+ trap("First check that the 'candidate keys' given are really minimal. If the question lists A and AB as keys, AB is not a candidate key, and supersets of AB are already inside supersets of A. Count only the minimal ones.")
+ trap("Do not forget that the full set of attributes is itself a super key, and that the empty set never is. With every attribute a key the answer is 2<sup>n</sup> − 1, not 2<sup>n</sup>.")
)),

S("d-codd", "Codd's 12 Rules", (
plain("In 1985 Codd wrote <b>13 rules (numbered 0 to 12)</b> that a DBMS must follow to call itself truly relational. No commercial product follows all of them fully.",
      "Why did he write them? In the early 1980s many vendors called their products 'relational' just for marketing. The rules were a test to separate real relational systems from old systems with a relational label.")
+ table(["No.", "Rule", "Meaning in one line"],
  ["0", "Foundation rule", "The system must manage the database entirely through its relational features"],
  ["1", "<b>Information rule</b>", "All data, including metadata, is stored as values in tables"],
  ["2", "<b>Guaranteed access</b>", "Every value can be reached by table name + primary key + column name"],
  ["3", "<b>Systematic treatment of NULLs</b>", "NULL means missing or not applicable, and is handled the same way everywhere"],
  ["4", "Dynamic online catalog", "The data dictionary is itself stored as tables and queried with the same language"],
  ["5", "Comprehensive data sub-language", "One language for definition, manipulation, constraints, authorisation and transactions (SQL)"],
  ["6", "View updating", "All views that can be updated in theory must be updatable by the system"],
  ["7", "High-level insert, update, delete", "Set-at-a-time operations, not just one row at a time"],
  ["8", "<b>Physical data independence</b>", "Changing storage does not affect programs"],
  ["9", "<b>Logical data independence</b>", "Changing table structure (without losing information) does not affect programs"],
  ["10", "Integrity independence", "Constraints are stored in the catalog, not in programs"],
  ["11", "Distribution independence", "Users need not know whether data is distributed"],
  ["12", "<b>Non-subversion</b>", "A low-level interface cannot be used to bypass integrity rules"])
+ h("Rules in groups (easier to remember)")
+ table(["Group", "Rules"],
  ["Foundation", "0"],
  ["How data is stored and reached", "1 information, 2 guaranteed access, 3 NULLs, 4 catalog"],
  ["Language", "5 sub-language, 6 view updating, 7 set-level insert/update/delete"],
  ["Independence (four kinds)", "8 physical, 9 logical, 10 integrity, 11 distribution"],
  ["Safety", "12 non-subversion"])
+ h("Which rule is broken? (scenario questions)")
+ table(["Scenario", "Rule broken"],
  ["Table definitions are kept in a hidden binary file that SQL cannot read", "1 (information) and 4 (catalog)"],
  ["A value can only be found by its physical disk address", "2 (guaranteed access)"],
  ["Some columns use 0 for 'unknown', others use −1", "3 (NULLs)"],
  ["Moving a table to a new disk forces programs to be rewritten", "8 (physical data independence)"],
  ["Splitting one table into two (with a view to rebuild it) breaks old programs", "9 (logical data independence)"],
  ["Salary &gt; 0 is checked only inside the application code", "10 (integrity independence)"],
  ["A record-at-a-time API lets users write rows that violate foreign keys", "12 (non-subversion)"])
+ trap("There are <b>13</b> rules even though they are called '12 rules', because rule <b>0</b> is the foundation rule. Rule 1 = information, rule 2 = guaranteed access, rule 3 = NULLs, rule 12 = non-subversion. The relational <b>model</b> is from 1970; the 12 rules are from <b>1985</b>.")
)),

S("d-ra", "Relational Algebra: Operators, Joins and Division", (
plain("<b>Relational algebra</b> is a <b>procedural</b> query language: each operator takes one or two relations and returns a new relation. That is why operators can be chained (the <b>closure</b> property). SQL is built on these ideas.",
      "Procedural means you say <i>how</i> to get the answer: first select these rows, then join, then project. The DBMS turns your SQL into an algebra expression like this before running it.",
      analogy="Relational algebra is like a recipe: step 1 chop, step 2 fry, step 3 serve. Relational calculus is like ordering in a restaurant: you describe the dish and the kitchen decides the steps.")
+ h("The six fundamental operators")
+ table(["Operator", "Symbol", "Type", "What it does", "Example"],
  ["<b>Select</b>", "σ<sub>condition</sub>(R)", "Unary", "Picks <b>rows</b>", "σ<sub>Dept='CS'</sub>(Student)"],
  ["<b>Project</b>", "π<sub>columns</sub>(R)", "Unary", "Picks <b>columns</b>; <b>removes duplicates</b>", "π<sub>Name</sub>(Student)"],
  ["<b>Rename</b>", "ρ<sub>S</sub>(R)", "Unary", "Renames a relation or its attributes", "ρ<sub>S2</sub>(Student)"],
  ["<b>Union</b>", "R ∪ S", "Binary", "Rows in R or S (duplicates removed)", "—"],
  ["<b>Set difference</b>", "R − S", "Binary", "Rows in R but not in S", "—"],
  ["<b>Cartesian product</b>", "R × S", "Binary", "Every row of R paired with every row of S", "—"])
+ p("<b>Derived</b> operators (can be written using the six): intersection R ∩ S = R − (R − S), the joins (θ, equi, natural, outer), division and assignment (←).")
+ p("Union, intersection and difference need <b>union-compatible</b> relations: the same number of attributes, with matching domains, in the same order.")
+ p("Rename is needed mainly for <b>self-joins</b>: to compare a table with itself, you need two names for it. ρ<sub>E2(Id, Boss)</sub>(Emp) renames both the table and its columns.")
+ h("Worked example: the basic operators on small tables")
+ table(["R: A", "R: B", "", "S: A", "S: B"],
  ["1", "x", "", "2", "y"],
  ["2", "y", "", "4", "z"],
  ["3", "x", "", "", ""])
+ example("σ<sub>B='x'</sub>(R) = {(1, x), (3, x)}: 2 rows.<br>"
          "π<sub>B</sub>(R) = {x, y}: <b>2 rows</b>, not 3, because the duplicate 'x' is removed.<br>"
          "R ∪ S = {(1, x), (2, y), (3, x), (4, z)}: 4 rows (the common row (2, y) is kept once).<br>"
          "R ∩ S = {(2, y)}. R − S = {(1, x), (3, x)}. S − R = {(4, z)}.<br>"
          "R × S has 3 × 2 = <b>6 rows</b> and degree 2 + 2 = <b>4</b> (columns R.A, R.B, S.A, S.B).",
          "Worked example")
+ h("Size of the result (R has m rows and degree a; S has n rows and degree b)")
+ table(["Operation", "Rows in result", "Degree"],
  ["σ(R)", "0 to m", "a"],
  ["σ<sub>key = value</sub>(R)", "0 or 1", "a"],
  ["π(R)", "1 to m (duplicates removed; 0 if R is empty)", "number of chosen columns"],
  ["π<sub>list containing a key</sub>(R)", "exactly m", "number of chosen columns"],
  ["R × S", "<b>m × n</b> exactly", "<b>a + b</b>"],
  ["R ∪ S", "max(m, n) to m + n", "a"],
  ["R ∩ S", "0 to min(m, n)", "a"],
  ["R − S", "<b>max(0, m − n)</b> to m", "a"],
  ["R ⋈ S (natural join)", "0 to m × n", "a + b − (common attributes)"],
  ["R ⟕ S (left outer join)", "m to m × n (for n ≥ 1); never fewer than m", "a + b − common"],
  ["R ⟗ S (full outer join)", "max(m, n) to max(m + n, m × n)", "a + b − common"],
  ["R ⋉ S, R ▷ S (semi / anti join)", "0 to m", "a"],
  ["R ÷ S (S not empty)", "0 to ⌊m / n⌋", "a − b"])
+ p("Useful identity: |R ∪ S| = m + n − |R ∩ S| and |R − S| = m − |R ∩ S|.")
+ example("R and S are union-compatible, R has 10 rows and S has 6 rows. "
          "R ∪ S: min 10 (S inside R), max 16 (disjoint). R ∩ S: 0 to 6. R − S: at least 10 − 6 = <b>4</b>, at most 10. S − R: 0 to 6. R × S: exactly <b>60</b> rows.", "Numerical")
+ h("Kinds of join")
+ table(["Join", "Symbol", "Meaning"],
  ["<b>Theta join</b>", "R ⋈<sub>θ</sub> S", "σ<sub>θ</sub>(R × S); θ can be =, &lt;, &gt;, ≤, ≥, ≠"],
  ["<b>Equi join</b>", "R ⋈<sub>R.A=S.A</sub> S", "Theta join using only =. Both copies of A stay"],
  ["<b>Natural join</b>", "R ⋈ S", "Equi join on <b>all</b> common attribute names, keeping <b>one</b> copy. With no common attribute, it becomes R × S"],
  ["Left / right / full outer join", "⟕ ⟖ ⟗", "Natural join plus unmatched rows from the left / right / both, padded with NULL"],
  ["Semi join", "R ⋉ S", "Rows of R that have a match in S (only R's columns)"],
  ["Anti join", "R ▷ S", "Rows of R with <b>no</b> match in S"])
+ p("Join worked examples and row-count numericals are in section [[d-rajoin]]; outer joins and aggregation in [[d-xra]]; division in full in [[d-div]].")
+ h("Division: the 'for all' operator")
+ plain("R(A, B) ÷ S(B) returns the A values that are paired in R with <b>every</b> B value in S. Use it when the question says <b>'all'</b>: students who took <i>all</i> courses, suppliers who supply <i>all</i> parts.",
        "R ÷ S = π<sub>A</sub>(R) − π<sub>A</sub>( (π<sub>A</sub>(R) × S) − R )")
+ example("Enrol(Student, Course) = {(Asha, DB), (Asha, OS), (Ravi, DB), (Meena, OS), (Meena, DB), (Meena, CN)}; Course = {DB, OS}. "
          "Enrol ÷ Course = students who took <b>both</b> DB and OS = <b>{Asha, Meena}</b>. Ravi lacks OS, so he is left out.")
+ h("Useful laws (used in query optimisation)")
+ ul("σ<sub>c1 ∧ c2</sub>(R) = σ<sub>c1</sub>(σ<sub>c2</sub>(R)) (cascade), and selections are <b>commutative</b>.",
     "π<sub>L1</sub>(π<sub>L2</sub>(R)) = π<sub>L1</sub>(R) when L1 ⊆ L2 (only the last projection matters).",
     "Natural joins and Cartesian products are commutative and associative (ignoring column order).",
     "Union and intersection are commutative; set difference is <b>not</b>.")
+ p("The full list of equivalence rules, with counter-examples for the ones that fail, is in section [[d-raeq]].")
+ trap("π removes duplicates in relational algebra, but SQL's SELECT does <b>not</b> (unless you write DISTINCT). Natural join with no common attribute = Cartesian product. The 'basic' set is σ, π, ρ, ∪, −, × — intersection and join are <b>not</b> fundamental.")
+ trap("Is the minimal set really six? Rename is sometimes left out because it does not change the data, so some books say <b>five</b> (σ, π, ∪, −, ×). If the options show five without ρ, pick that; if they show six, ρ is included.")
)),

S("d-rajoin", "Joins in Relational Algebra: Worked Examples and Row-Count Numericals", (
plain("A join glues two tables together using a matching condition. Every join is really 'Cartesian product, then select': R ⋈<sub>θ</sub> S = σ<sub>θ</sub>(R × S). The product makes all pairs; the selection keeps the pairs that match.",
      analogy="Pair every boy in a dance class with every girl (product), then keep only the pairs whose heights match (selection). That is a join.")
+ h("Natural join, step by step")
+ table(["R: A", "R: B", "", "T: B", "T: C"],
  ["1", "x", "", "x", "10"],
  ["2", "y", "", "x", "20"],
  ["3", "x", "", "z", "30"])
+ example("R ⋈ T joins on the common attribute B. Row (1, x) matches both x-rows of T → (1, x, 10), (1, x, 20). Row (2, y) matches nothing. Row (3, x) → (3, x, 10), (3, x, 20). T's row (z, 30) matches nothing. "
          "Result = <b>4 rows</b>, schema (A, B, C), degree 2 + 2 − 1 = 3.", "Worked example")
+ example("Theta join with R.A &lt; S.A, where R.A = {1, 2, 3} and S.A = {2, 3, 4}. Pairs: 1 with 2, 3, 4 (3 pairs); 2 with 3, 4 (2); 3 with 4 (1). Result = <b>6 rows</b>, and both A columns are kept.", "Worked example")
+ h("Natural join on a key or foreign key: exact counts")
+ p("R(A, B) has m rows and S(B, C) has n rows. The common attribute is B.")
+ table(["What we know about B", "Rows in R ⋈ S", "Why"],
  ["No constraint", "0 to m × n", "Every row may match every row (all same B), or none"],
  ["B is a key of S", "0 to m", "Each R row finds at most one partner"],
  ["B is a key of S <b>and</b> R.B is a NOT NULL foreign key to S", "<b>exactly m</b>", "Each R row finds exactly one partner"],
  ["B is a key of both R and S", "0 to min(m, n)", "One-to-one matching"],
  ["No common attribute", "<b>exactly m × n</b>", "Natural join becomes Cartesian product"],
  ["All attributes common (same schema)", "0 to min(m, n)", "Natural join becomes R ∩ S"])
+ example("Student(Roll PK, Name, Dept FK) has 500 rows; Dept(Dept PK, HOD) has 8 rows; Course(Cid PK, Title) has 50 rows; Enrol(Roll FK, Cid FK) has 2000 rows. All FKs are NOT NULL.<br>"
          "Student ⋈ Dept = <b>500</b> (each student has exactly one department).<br>"
          "Enrol ⋈ Student = <b>2000</b>; Enrol ⋈ Course = <b>2000</b>; Enrol ⋈ Student ⋈ Course = <b>2000</b>.<br>"
          "Student × Dept = 500 × 8 = <b>4000</b>.<br>"
          "If 20 students had Dept = NULL, Student ⋈ Dept = <b>480</b> (NULL matches nothing), but Student ⟕ Dept = still <b>500</b>.<br>"
          "If 40 students take no course, Student ⟕ Enrol = 2000 + 40 = <b>2040</b>.", "Numerical (key / foreign key)")
+ example("R(A, B) has 5 rows, S(B, C) has 4 rows. Maximum rows in R ⋈ S = 5 × 4 = <b>20</b> (all rows share one B value). Minimum = <b>0</b>. If B is the primary key of S, maximum = <b>5</b>. If additionally R.B is a NOT NULL FK to S, the answer is exactly <b>5</b>.", "Numerical")
+ h("Semijoin and antijoin")
+ ul("<b>R ⋉ S</b> (semijoin) = π<sub>attributes of R</sub>(R ⋈ S): the rows of R that have at least one partner in S. Only R's columns come out, and an R row appears once even if it has many partners.",
     "<b>R ▷ S</b> (antijoin) = R − (R ⋉ S): the rows of R with no partner in S.",
     "Every row of R lands in exactly one of the two, so |R ⋉ S| + |R ▷ S| = |R|.",
     "SQL: semijoin = WHERE EXISTS (or IN); antijoin = WHERE NOT EXISTS (or NOT IN, careful with NULLs).",
     "Neither is commutative: R ⋉ S gives R's rows, S ⋉ R gives S's rows.",
     "Used in distributed databases to send fewer rows over the network (section [[d-dist]]).")
+ example("Using Emp and Dept from section [[d-xra]] (E1 CS, E2 IT, E3 CS, E4 HR; departments CS, IT, EE): Emp ⋉ Dept = {E1, E2, E3}; Emp ▷ Dept = {E4}; Dept ⋉ Emp = {CS, IT}; Dept ▷ Emp = {EE}.")
+ trap("Natural join matches on <b>every</b> attribute with the same name. If Student and Course both have a column 'Name' (student name vs course name), Student ⋈ Course wrongly joins on it. Rename one column first.")
+ trap("Equi join keeps <b>both</b> copies of the joining column; natural join keeps <b>one</b>. So degree of equi join = a + b, degree of natural join = a + b − (number of common attributes).")
)),

S("d-div", "Division in Depth: Meaning, Formula and Worked Steps", (
plain("Division answers <b>'for all'</b> questions. R(A, B) ÷ S(B) gives every A value that appears in R together with <b>every</b> B value of S.",
      "Why the name? It is the opposite of a product: (R × S) ÷ S = R, just as (6 × 3) ÷ 3 = 6.",
      analogy="A student gets a 'full attendance' badge only if their name is ticked against <i>every</i> day in the list. Division finds the badge winners.")
+ h("Formula in basic operators")
+ p("R ÷ S = π<sub>A</sub>(R) − π<sub>A</sub>( (π<sub>A</sub>(R) × S) − R )")
+ ol("π<sub>A</sub>(R): all candidates (everyone who appears).",
     "π<sub>A</sub>(R) × S: what each candidate <i>would</i> have if they had everything.",
     "… − R: the pairs that are <b>missing</b> in reality.",
     "π<sub>A</sub>(…): the candidates who are missing at least one thing (the 'disqualified').",
     "Candidates − disqualified = the answer.")
+ example("Enrol = {(Asha, DB), (Asha, OS), (Ravi, DB), (Meena, OS), (Meena, DB), (Meena, CN)}; Course = {DB, OS}.<br>"
          "Step 1: π<sub>Student</sub>(Enrol) = {Asha, Ravi, Meena}.<br>"
          "Step 2: × Course = {(Asha, DB), (Asha, OS), (Ravi, DB), (Ravi, OS), (Meena, DB), (Meena, OS)}: 6 rows.<br>"
          "Step 3: − Enrol = {(Ravi, OS)} (the only missing pair).<br>"
          "Step 4: π<sub>Student</sub> = {Ravi} (disqualified).<br>"
          "Step 5: {Asha, Ravi, Meena} − {Ravi} = <b>{Asha, Meena}</b>.", "Worked example (all five steps)")
+ h("Same R, different divisors")
+ p("Supplies(Sno, Pno) = {(S1, P1), (S1, P2), (S1, P3), (S2, P1), (S2, P2), (S3, P2), (S3, P3), (S4, P1), (S4, P2), (S4, P3)}: 10 rows.")
+ table(["Divisor S", "Supplies ÷ S", "Rows"],
  ["{P1, P2}", "{S1, S2, S4}", "3"],
  ["{P2, P3}", "{S1, S3, S4}", "3"],
  ["{P1, P2, P3}", "{S1, S4}", "2"],
  ["{P3}", "{S1, S3, S4} (one part: same as 'who supplies P3')", "3"],
  ["{ } (empty)", "{S1, S2, S3, S4} (every supplier qualifies vacuously)", "4"])
+ p("Notice: a bigger divisor gives a smaller (or equal) answer, just like 12 ÷ 4 &lt; 12 ÷ 2.")
+ h("Bounds and properties")
+ ul("If R has m rows and S has n ≥ 1 rows, the answer has at most ⌊m / n⌋ rows, because each answer value needs n rows of its own in R. With m = 10, n = 3: at most 3.",
     "Degree of the answer = degree(R) − degree(S). The attributes of S must be a subset of those of R.",
     "Division with more columns: R(A, B, C, D) ÷ S(C, D) gives values of (A, B).",
     "(R ÷ S) × S ⊆ R always. (R × S) ÷ S = R when S is not empty.",
     "If S is empty, R ÷ S = π<sub>A</sub>(R) (by the formula, nothing is missing).")
+ h("Division in SQL (no DIVIDE keyword)")
+ p("Method 1, double negation: 'a student for whom there is <b>no</b> course that they have <b>not</b> taken'.")
+ code("""
SELECT S.Roll FROM Student S
WHERE NOT EXISTS (
    SELECT C.Cid FROM Course C
    WHERE NOT EXISTS (
        SELECT * FROM Enrol E
        WHERE E.Roll = S.Roll AND E.Cid = C.Cid));
""")
+ p("Method 2, counting: a student whose number of distinct courses equals the total number of courses.")
+ code("""
SELECT Roll FROM Enrol
GROUP BY Roll
HAVING COUNT(DISTINCT Cid) = (SELECT COUNT(*) FROM Course);
""")
+ note("The counting method assumes Enrol.Cid only holds valid course ids (a foreign key). Otherwise a student with one junk Cid could reach the right count without taking every real course.")
+ trap("Division is <b>derived</b>, not basic. It is the algebra version of ∀ in calculus. Words like 'all', 'every', 'each of' in a question point to division; 'some', 'any', 'at least one' point to a join.")
)),

S("d-xra", "Extended Relational Algebra: Outer Joins, Aggregation and Generalised Projection", (
plain("The basic operators cannot count, add up or keep unmatched rows. <b>Extended relational algebra</b> adds operators for these jobs, so that algebra can describe everything SQL does with GROUP BY and OUTER JOIN.")
+ p("Sample tables used below. <b>Emp</b>:")
+ EMP_T
+ p("<b>Dept</b>:")
+ DEPT_T
+ h("Outer joins")
+ p("A natural join drops rows that have no partner. An outer join keeps them and fills the missing side with NULL.")
+ table(["Expression", "Result rows", "Count"],
  ["Emp ⋈ Dept", "(E1, Asha, CS, 50, Delhi), (E2, Ravi, IT, 40, Pune), (E3, Meena, CS, 60, Delhi)", "3"],
  ["Emp ⟕ Dept (left)", "the 3 above + (E4, Kiran, HR, 30, <b>NULL</b>)", "4"],
  ["Emp ⟖ Dept (right)", "the 3 above + (<b>NULL, NULL</b>, EE, <b>NULL</b>, Chennai)", "4"],
  ["Emp ⟗ Dept (full)", "the 3 above + Kiran's row + the EE row", "5"])
+ ul("Left outer join keeps <b>all rows of the left</b> table. Right keeps all of the right. Full keeps all of both.",
     "R ⟕ S = S ⟖ R (same rows, different column order). Full outer join is commutative.",
     "Full outer join = left outer join ∪ right outer join.",
     "In basic operators: R ⟕ S = (R ⋈ S) ∪ ( (R − π<sub>R</sub>(R ⋈ S)) × {(NULL, …, NULL)} ). So an outer join needs a constant NULL row, which basic algebra does not have; that is why it is called 'extended'.")
+ example("|Emp ⟗ Dept| = |Emp ⋈ Dept| + (unmatched Emp rows) + (unmatched Dept rows) = 3 + 1 + 1 = <b>5</b>. This formula works for any full outer join.", "Numerical")
+ h("Aggregation and grouping: γ (or 𝒢)")
+ p("Written <sub>grouping attributes</sub>γ<sub>functions</sub>(R). Functions are SUM, AVG, COUNT, MIN, MAX. Like SQL's GROUP BY: one output row per group.")
+ table(["Expression", "Result"],
  ["γ<sub>MAX(Sal)</sub>(Emp) (no grouping)", "one row: 60"],
  ["γ<sub>COUNT(Eid)</sub>(Emp)", "one row: 4"],
  ["<sub>Dept</sub>γ<sub>COUNT(Eid), AVG(Sal)</sub>(Emp)", "(CS, 2, 55), (IT, 1, 40), (HR, 1, 30)"],
  ["<sub>Dept</sub>γ<sub>SUM(Sal)</sub>(σ<sub>Sal &gt; 35</sub>(Emp))", "(CS, 110), (IT, 40)"])
+ ul("With no grouping attributes, the result has exactly <b>one</b> row (even if R is empty, for COUNT: one row with 0).",
     "With grouping attributes G, the number of rows = the number of distinct values of G in R.",
     "Aggregates ignore NULL values (except COUNT(*), which counts rows).",
     "To filter groups (SQL's HAVING), apply σ <b>after</b> γ: σ<sub>cnt &gt; 1</sub>(<sub>Dept</sub>γ<sub>COUNT(Eid) → cnt</sub>(Emp)) = (CS, 2).")
+ h("Generalised projection")
+ p("Ordinary π can only pick columns. Generalised projection allows <b>expressions</b>: π<sub>Name, Sal × 12 → Annual</sub>(Emp) = (Asha, 600), (Ravi, 480), (Meena, 720), (Kiran, 360).")
+ h("Assignment and the other extras")
+ table(["Operator", "Symbol", "Use"],
  ["Assignment", "Temp ← expression", "Store a part result under a name, to write long queries in steps"],
  ["Rename", "ρ<sub>New(A1, A2)</sub>(R)", "New names for a table and its columns (basic, but used heavily here)"],
  ["Duplicate elimination", "δ(R)", "Used in bag (multiset) algebra, where π keeps duplicates, as SQL does"],
  ["Sorting", "τ<sub>list</sub>(R)", "Like ORDER BY; the result is a list, not a set"])
+ example("Names of employees in Delhi, written with assignment:<br>"
          "T1 ← Emp ⋈ Dept<br>T2 ← σ<sub>City='Delhi'</sub>(T1)<br>Result ← π<sub>Name</sub>(T2) = <b>{Asha, Meena}</b>.", "Worked example")
+ trap("Outer joins, aggregation and generalised projection are <b>not</b> part of basic relational algebra, so a question about 'basic relational algebra' cannot use COUNT. To find the maximum without γ, use the self-join trick in section [[d-raeq]].")
)),

S("d-raeq", "Writing Queries in Algebra and Checking Equivalence", (
plain("Two algebra expressions are <b>equivalent</b> if they give the same result on <b>every</b> possible database, not just on today's data. To prove two expressions are <b>not</b> equivalent, one small counter-example is enough.",
      "Why it matters: the query optimiser rewrites your query into an equivalent but cheaper one, for example by doing σ before a join so the join has fewer rows to handle (section [[d-query]]).")
+ h("Equivalence rules that always hold")
+ table(["Rule", "Statement"],
  ["Cascade of σ", "σ<sub>c1 ∧ c2</sub>(R) = σ<sub>c1</sub>(σ<sub>c2</sub>(R))"],
  ["σ is commutative", "σ<sub>c1</sub>(σ<sub>c2</sub>(R)) = σ<sub>c2</sub>(σ<sub>c1</sub>(R))"],
  ["OR splits into union", "σ<sub>c1 ∨ c2</sub>(R) = σ<sub>c1</sub>(R) ∪ σ<sub>c2</sub>(R)"],
  ["Cascade of π", "π<sub>L1</sub>(π<sub>L2</sub>(R)) = π<sub>L1</sub>(R) if L1 ⊆ L2"],
  ["Join from product", "σ<sub>θ</sub>(R × S) = R ⋈<sub>θ</sub> S"],
  ["Push σ into a join", "σ<sub>c</sub>(R ⋈ S) = σ<sub>c</sub>(R) ⋈ S, if c uses only R's attributes"],
  ["σ over set operations", "σ<sub>c</sub>(R ∪ S) = σ<sub>c</sub>(R) ∪ σ<sub>c</sub>(S); same for ∩ and −. Also σ<sub>c</sub>(R − S) = σ<sub>c</sub>(R) − S"],
  ["π over union", "π<sub>L</sub>(R ∪ S) = π<sub>L</sub>(R) ∪ π<sub>L</sub>(S)"],
  ["Intersection", "R ∩ S = R − (R − S) = S − (S − R) = R ⋈ S (same schema)"],
  ["Join order", "R ⋈ S = S ⋈ R; (R ⋈ S) ⋈ T = R ⋈ (S ⋈ T)"],
  ["Self-join", "R ⋈ R = R; R ∩ R = R; R − R = ∅"])
+ h("Rules that do NOT hold (with counter-examples)")
+ table(["Wrong claim", "Counter-example (R, S over (A, B))"],
  ["π<sub>A</sub>(R − S) = π<sub>A</sub>(R) − π<sub>A</sub>(S)", "R = {(1, a)}, S = {(1, b)}. Left = {1}; right = ∅"],
  ["π<sub>A</sub>(R ∩ S) = π<sub>A</sub>(R) ∩ π<sub>A</sub>(S)", "Same R, S. Left = ∅; right = {1}. (Left ⊆ right always holds)"],
  ["R − S = S − R", "R = {1}, S = ∅"],
  ["(R ∪ S) − T = R ∪ (S − T)", "R = {1}, S = ∅, T = {1}. Left = ∅; right = {1}"],
  ["π<sub>A</sub>(R ⋈ S) = π<sub>A</sub>(R)", "True only if every R row has a partner in S"])
+ key("Projection distributes over <b>union only</b>. It does not distribute over difference or intersection, because two different rows can become the same after projection.")
+ h("Classic query patterns in basic algebra")
+ p("Schema: Student(Roll, Name, Dept), Enrol(Roll, Cid), Course(Cid, Title).")
+ table(["Question", "Algebra"],
  ["Rolls of students in at least one course", "π<sub>Roll</sub>(Enrol)"],
  ["Rolls of students in <b>no</b> course", "π<sub>Roll</sub>(Student) − π<sub>Roll</sub>(Enrol)"],
  ["Rolls in <b>at least two</b> courses", "π<sub>E1.Roll</sub>(σ<sub>E1.Roll = E2.Roll ∧ E1.Cid ≠ E2.Cid</sub>(ρ<sub>E1</sub>(Enrol) × ρ<sub>E2</sub>(Enrol)))"],
  ["Rolls in <b>exactly one</b> course", "π<sub>Roll</sub>(Enrol) − (at least two)"],
  ["Rolls in <b>all</b> courses", "Enrol ÷ π<sub>Cid</sub>(Course)"],
  ["Rolls in course C1 <b>and</b> C2", "π<sub>Roll</sub>(σ<sub>Cid='C1'</sub>(Enrol)) ∩ π<sub>Roll</sub>(σ<sub>Cid='C2'</sub>(Enrol))"],
  ["Rolls in C1 <b>or</b> C2", "π<sub>Roll</sub>(σ<sub>Cid='C1' ∨ Cid='C2'</sub>(Enrol))"])
+ trap("'C1 <b>and</b> C2' cannot be written as σ<sub>Cid='C1' ∧ Cid='C2'</sub>(Enrol): one row cannot have two Cid values at once, so this returns nothing. Use intersection (or a self-join) instead.")
+ h("Maximum without aggregation (self-join trick)")
+ example("Emp salaries are {50, 40, 60, 30}. Find the highest salary using only basic operators.<br>"
          "Step 1: pair every salary with every salary: ρ<sub>E1</sub>(Emp) × ρ<sub>E2</sub>(Emp) (16 pairs).<br>"
          "Step 2: keep pairs where E1.Sal &lt; E2.Sal and project E1.Sal: {50, 40, 30}. These are the salaries that are <b>beaten</b> by someone.<br>"
          "Step 3: all salaries − beaten = {50, 40, 60, 30} − {50, 40, 30} = <b>{60}</b>.<br>"
          "For the minimum, use E1.Sal &gt; E2.Sal instead.", "Worked example")
+ h("The 'subtract on the key' rule")
+ example("Find the <b>names</b> of students in no course. Two students are both named 'Ravi': roll 1 is enrolled, roll 2 is not.<br>"
          "Wrong: π<sub>Name</sub>(Student) − π<sub>Name</sub>(Student ⋈ Enrol) = {Ravi} − {Ravi} = ∅. The unenrolled Ravi is lost.<br>"
          "Right: π<sub>Name</sub>(Student ⋈ (π<sub>Roll</sub>(Student) − π<sub>Roll</sub>(Enrol))) = <b>{Ravi}</b>.<br>"
          "Rule: do the difference on the <b>key</b>, then join back to get other columns.", "Worked example (GATE-style equivalence)")
+ trap("When an exam asks 'which expressions are equivalent', test each pair on a tiny instance with duplicates after projection (two rows with the same value in the projected column). Most wrong options fail on that case.")
)),

S("d-rc", "Relational Calculus (TRC and DRC)", (
plain("<b>Relational calculus</b> is <b>non-procedural</b>: you describe the rows you want, not the steps to get them. It comes from first-order logic (predicate logic).",
      analogy="Calculus is like telling a librarian 'give me every book by Premchand published before 1930'. You state the condition; how they search is their business.")
+ table(["", "Tuple Relational Calculus (TRC)", "Domain Relational Calculus (DRC)"],
  ["Variables range over", "<b>Tuples</b> (whole rows)", "<b>Domains</b> (single attribute values)"],
  ["Form", "{ t | P(t) }", "{ &lt;a, b, c&gt; | P(a, b, c) }"],
  ["Example: CS students", "{ t | t ∈ Student ∧ t.Dept = 'CS' }", "{ &lt;r, n, d&gt; | &lt;r, n, d&gt; ∈ Student ∧ d = 'CS' }"],
  ["Language based on it", "<b>SQL</b> (along with algebra)", "<b>QBE</b> (Query By Example)"])
+ h("Building blocks of a formula")
+ table(["Part", "TRC form", "DRC form"],
  ["Membership atom", "s ∈ R", "⟨x, y⟩ ∈ R"],
  ["Comparison atom", "s.A θ t.B or s.A θ constant", "x θ y or x θ constant"],
  ["Connectives", "∧ (and), ∨ (or), ¬ (not), ⇒ (implies)", "same"],
  ["Quantifiers", "∃s ∈ R (P), ∀s ∈ R (P)", "∃x (P), ∀x (P)"])
+ h("Quantifiers")
+ ul("<b>∃ (there exists)</b>: at least one tuple satisfies the condition. Like SQL's EXISTS.",
     "<b>∀ (for all)</b>: every tuple satisfies it. Like relational-algebra division.",
     "Free variable: not bound by ∃ or ∀; it appears in the result. Bound variable: tied to a quantifier.",
     "In { t | P(t) }, t must be the <b>only</b> free variable in P.")
+ h("Logic rules used to rewrite formulas")
+ table(["Rule", "Meaning"],
  ["∀x P ≡ ¬∃x ¬P", "'Everyone passed' = 'nobody failed'"],
  ["∃x P ≡ ¬∀x ¬P", "'Someone passed' = 'not everyone failed'"],
  ["P ⇒ Q ≡ ¬P ∨ Q", "'If course, then enrolled' = 'not a course, or enrolled'"],
  ["¬(P ∧ Q) ≡ ¬P ∨ ¬Q; ¬(P ∨ Q) ≡ ¬P ∧ ¬Q", "De Morgan's laws"])
+ note("SQL has no FOR ALL keyword. That is why 'for all' queries in SQL use NOT EXISTS twice: ∀ = ¬∃¬.")
+ h("Reading a TRC expression (GATE-style)")
+ example("{ t | t ∈ Student ∧ ∃e ∈ Enrol (e.Roll = t.Roll) ∧ ¬∃u ∈ Enrol (u.Roll = t.Roll ∧ u.Cid ≠ 'C1') }<br>"
          "Part 1: t is a student. Part 2: t has at least one enrolment. Part 3: t has no enrolment in any course other than C1.<br>"
          "Meaning: students enrolled in C1 and in <b>no other</b> course ('only C1'). Without part 2, students with no enrolment at all would also be returned (they have no 'other' course either).", "Worked example")
+ example("{ t | t ∈ Emp ∧ ¬∃u ∈ Emp (u.Sal &gt; t.Sal) }<br>"
          "Meaning: employees for whom no one earns more = employees with the <b>highest</b> salary (all of them, if tied).", "Worked example")
+ h("Safe expressions")
+ plain("An expression is <b>safe</b> if its result is finite and contains only values that appear in the database (or in the query). { t | ¬(t ∈ Student) } is <b>unsafe</b>, because 'every tuple that is not a student' is infinite. More on safety and expressive power in section [[d-power]].")
+ h("Expressive power")
+ ul("<b>Codd's theorem</b>: relational algebra, <b>safe</b> TRC and <b>safe</b> DRC have the <b>same</b> expressive power.",
     "A language that can express every relational-algebra query is called <b>relationally complete</b>. SQL is relationally complete, and with aggregates and recursion it can do more.",
     "None of these three can express transitive closure (e.g. 'all ancestors') without recursion.")
+ trap("Relational algebra = <b>procedural</b>; relational calculus = <b>non-procedural</b>. TRC → SQL; DRC → QBE. Unsafe expressions can give infinite answers.")
)),

S("d-4lang", "One Query, Four Languages: Algebra, SQL, TRC and DRC", (
plain("The same question can be written in relational algebra, SQL, tuple calculus and domain calculus. Seeing them side by side shows how each piece maps: σ ↔ WHERE ↔ a condition in the formula; ⋈ ↔ JOIN ↔ ∃ with an equality; − ↔ NOT EXISTS ↔ ¬∃; ÷ ↔ double NOT EXISTS ↔ ∀.")
+ p("Schema for all four queries: Student(Roll, Name, Dept), Enrol(Roll, Cid), Course(Cid, Title, Credits).")
+ h("Q1. Names of CS students")
+ table(["Language", "Query"],
  ["Algebra", "π<sub>Name</sub>(σ<sub>Dept='CS'</sub>(Student))"],
  ["SQL", "SELECT DISTINCT Name FROM Student WHERE Dept = 'CS';"],
  ["TRC", "{ t | ∃s ∈ Student (s.Dept = 'CS' ∧ t.Name = s.Name) }"],
  ["DRC", "{ ⟨n⟩ | ∃r ∃d (⟨r, n, d⟩ ∈ Student ∧ d = 'CS') }"])
+ h("Q2. Names of students enrolled in course C1 (a join)")
+ table(["Language", "Query"],
  ["Algebra", "π<sub>Name</sub>(Student ⋈ σ<sub>Cid='C1'</sub>(Enrol))"],
  ["SQL", "SELECT DISTINCT S.Name FROM Student S JOIN Enrol E ON S.Roll = E.Roll WHERE E.Cid = 'C1';"],
  ["TRC", "{ t | ∃s ∈ Student ∃e ∈ Enrol (s.Roll = e.Roll ∧ e.Cid = 'C1' ∧ t.Name = s.Name) }"],
  ["DRC", "{ ⟨n⟩ | ∃r ∃d (⟨r, n, d⟩ ∈ Student ∧ ⟨r, 'C1'⟩ ∈ Enrol) }"])
+ p("In DRC, the join happens simply by using the <b>same variable</b> r in both relations.")
+ h("Q3. Rolls of students enrolled in no course (difference)")
+ table(["Language", "Query"],
  ["Algebra", "π<sub>Roll</sub>(Student) − π<sub>Roll</sub>(Enrol)"],
  ["SQL", "SELECT Roll FROM Student S WHERE NOT EXISTS (SELECT * FROM Enrol E WHERE E.Roll = S.Roll);"],
  ["TRC", "{ t | ∃s ∈ Student (t.Roll = s.Roll ∧ ¬∃e ∈ Enrol (e.Roll = s.Roll)) }"],
  ["DRC", "{ ⟨r⟩ | ∃n ∃d (⟨r, n, d⟩ ∈ Student) ∧ ¬∃c (⟨r, c⟩ ∈ Enrol) }"])
+ h("Q4. Rolls of students enrolled in every course (division)")
+ table(["Language", "Query"],
  ["Algebra", "Enrol ÷ π<sub>Cid</sub>(Course)"],
  ["SQL", "Double NOT EXISTS (see section [[d-div]])"],
  ["TRC", "{ t | ∃s ∈ Student (t.Roll = s.Roll ∧ ∀c ∈ Course ∃e ∈ Enrol (e.Roll = s.Roll ∧ e.Cid = c.Cid)) }"],
  ["DRC", "{ ⟨r⟩ | ∃n ∃d (⟨r, n, d⟩ ∈ Student) ∧ ∀c ∀x ∀y (⟨c, x, y⟩ ∈ Course ⇒ ⟨r, c⟩ ∈ Enrol) }"])
+ note("Edge case: if Course is empty, the TRC, DRC and SQL versions return <b>every student</b> (the 'for all' is vacuously true), while Enrol ÷ π<sub>Cid</sub>(Course) returns only students who appear in Enrol. For non-empty Course they agree.")
+ h("Mapping table")
+ table(["Idea", "Algebra", "SQL", "Calculus"],
  ["Pick rows", "σ", "WHERE", "condition in P"],
  ["Pick columns", "π", "SELECT (DISTINCT)", "t.A = s.A for the output"],
  ["Join", "⋈", "JOIN / comma + WHERE", "∃ with equal attributes (or shared variable in DRC)"],
  ["Or", "∪", "UNION / OR", "∨"],
  ["And (same row)", "σ with ∧", "AND", "∧"],
  ["Not in", "−", "NOT EXISTS / EXCEPT", "¬∃"],
  ["For all", "÷", "NOT EXISTS … NOT EXISTS", "∀ (= ¬∃¬)"])
+ trap("In the TRC answer for Q1, writing { t | t ∈ Student ∧ t.Dept = 'CS' } returns whole student rows, not just names. If the question asks only for names, the output must be restricted to Name (with ∃s … t.Name = s.Name, or the shorthand { t.Name | … }).")
)),

S("d-power", "Safety, Relational Completeness and Expressive Power", (
plain("A query language should always give a <b>finite</b> answer built from values in the database. Calculus can accidentally describe infinite sets, so we restrict it to <b>safe</b> expressions. Once restricted, algebra and both calculi can ask exactly the same questions.",
      analogy="'List every person who is <i>not</i> in this classroom' has no sensible finite answer: it includes everyone on Earth and every name never yet given. 'List every person in this classroom who is not wearing a badge' is fine.")
+ h("When is an expression safe?")
+ ul("Every value in the result comes from the <b>domain of the expression</b>: values that appear in the relations used, or constants written in the query.",
     "Every ∃ and ∀ only needs to look at those values to decide true or false.",
     "Practical test: every free variable must be 'tied down' by a positive membership (t ∈ R) that is not under a ¬, on every branch of an ∨.")
+ table(["Expression", "Safe?", "Why"],
  ["{ t | t ∈ R ∧ t.A &gt; 5 }", "Safe", "t comes from R"],
  ["{ t | ¬(t ∈ R) }", "<b>Unsafe</b>", "Infinitely many tuples are not in R"],
  ["{ t | t ∈ R ∨ t ∈ S }", "Safe", "Each branch ties t to a relation"],
  ["{ t | t ∈ R ∨ t.A = 5 }", "<b>Unsafe</b>", "The second branch allows any tuple with A = 5"],
  ["{ t | t ∈ R ∧ ¬(t ∈ S) }", "Safe", "t is tied to R first; this is R − S"],
  ["{ ⟨x, y⟩ | ⟨x⟩ ∈ R }", "<b>Unsafe</b>", "y is not tied to anything"],
  ["{ ⟨x⟩ | ∀y (⟨x, y⟩ ∈ R) }", "<b>Unsafe</b>", "∀y ranges over the whole domain, so the answer depends on which values are assumed to exist (domain-dependent)"])
+ h("Expressive power")
+ table(["Language", "Power compared to relational algebra"],
  ["Basic relational algebra", "The yardstick"],
  ["Safe TRC", "<b>Equal</b>"],
  ["Safe DRC", "<b>Equal</b>"],
  ["Unrestricted TRC / DRC", "Can write unsafe (infinite) queries, so not a practical language. TRC and DRC are equal to each other"],
  ["SQL (basic SELECT without aggregates)", "Equal (relationally complete)"],
  ["SQL with GROUP BY, aggregates", "More (can count, sum)"],
  ["SQL with recursive WITH (SQL:1999)", "More still (transitive closure)"],
  ["Datalog with recursion", "Can express transitive closure"])
+ ul("<b>Relationally complete</b>: able to express every query of basic relational algebra. This is the minimum standard for a relational query language.",
     "Things basic relational algebra <b>cannot</b> do: counting or summing (no aggregates), arithmetic on values, sorting, transitive closure ('all ancestors', 'all reachable stations'), and returning a fixed number of top rows.",
     "Why no transitive closure? An algebra expression has a fixed number of joins, so it can only follow a chain of fixed length. A family tree can be of any depth.")
+ trap("The correct statement is 'relational algebra = <b>safe</b> TRC = <b>safe</b> DRC'. An option saying 'relational algebra is more powerful than relational calculus' or 'TRC is more powerful than DRC' is wrong. Relational completeness does <b>not</b> mean a language can do everything; it means it can do at least what algebra can.")
)),
]
