from h import S, plain, key, trap, note, h, p, ul, ol, table, example

PART = "Part 2 — ER Model"
NAV = "ER Model"

SECTIONS = [

S("d-er", "ER Model: Entities, Attributes and Relationships", (
plain("The <b>Entity–Relationship (ER) model</b> (Peter Chen, 1976) is a picture of the data before you build tables. You draw the <b>things</b> (entities), their <b>properties</b> (attributes) and how they are <b>connected</b> (relationships).",
      "It is a <b>conceptual</b> model: it describes what the data means, not how it is stored. Later the diagram is turned into tables (section [[d-er3]]).",
      analogy="An ER diagram is the architect's sketch. The tables are the building.")
+ h("Basic terms")
+ table(["Term", "Meaning", "Example"],
  ["<b>Entity</b>", "A real-world thing that can be told apart from others", "The student Asha"],
  ["<b>Entity type</b>", "The definition: a name plus a list of attributes (like a class)", "STUDENT(Roll_No, Name, DOB)"],
  ["<b>Entity set</b>", "All entities of one type in the database at a moment (like the objects of a class)", "All 2,000 students now enrolled"],
  ["<b>Attribute</b>", "A property of an entity", "Name, Roll_No"],
  ["<b>Domain</b> (value set)", "The set of allowed values of an attribute", "Age: 17–60"],
  ["<b>Relationship</b>", "An association between entities", "Asha ENROLS IN DBMS"],
  ["<b>Relationship set</b>", "All relationships of the same kind", "All (student, course) enrolment pairs"],
  ["<b>Degree</b> of a relationship", "Number of entity sets taking part", "Unary (recursive) = 1, binary = 2, ternary = 3 (section [[d-erdeg]])"],
  ["<b>Role</b>", "The part an entity plays in a relationship", "In SUPERVISES, one employee is 'supervisor', the other 'subordinate'"])
+ p("The entity type is like the schema (it changes rarely). The entity set is like the instance (it changes as students join and leave). See section [[d-schema]].")
+ h("Types of attributes and how they are drawn (Chen notation)")
+ table(["Attribute", "Meaning", "Example", "Symbol"],
  ["<b>Simple</b> (atomic)", "Cannot be split", "Roll_No", "Ellipse"],
  ["<b>Composite</b>", "Made of smaller parts", "Name = First + Middle + Last; Address", "Ellipse with child ellipses"],
  ["<b>Single-valued</b>", "One value per entity", "Date of birth", "Ellipse"],
  ["<b>Multi-valued</b>", "Many values per entity", "Phone numbers, email IDs", "<b>Double ellipse</b>"],
  ["<b>Derived</b>", "Calculated from another attribute", "Age (from DOB)", "<b>Dashed ellipse</b>"],
  ["Stored", "Actually stored; others are derived from it", "DOB", "Ellipse"],
  ["<b>Key</b> attribute", "Identifies each entity uniquely", "Roll_No", "<b>Underlined</b> name"],
  ["Complex", "Composite and multi-valued together", "Several addresses, each with parts", "{ ( ) } in text notation"])
+ p("Two pairs are independent of each other. <b>Simple / composite</b> is about whether a value can be split. <b>Single / multi-valued</b> is about how many values one entity has. So an attribute can be, for example, composite and single-valued (one Address with parts) or simple and multi-valued (several phone numbers).")
+ h("Why derived attributes are not stored")
+ p("Age changes every year, but DOB never does. If you stored Age, it would be wrong next year unless someone updated it. So store the <b>stable</b> value (DOB) and compute the changing one (Age) when needed. Other examples: number of employees in a department (count the rows), total bill (sum of the items).")
+ example("Classify the attributes of STUDENT: Roll_No, Name (First, Last), Phones (a student can have several), DOB, Age, Addresses (several, each with House, City, PIN).<br>"
          "Roll_No: simple, single-valued, <b>key</b>. Name: <b>composite</b>, single-valued. Phones: simple, <b>multi-valued</b>. DOB: simple, stored. Age: <b>derived</b>. Addresses: <b>complex</b> (composite and multi-valued).")
+ h("NULL values in attributes")
+ ul("<b>Not applicable</b>: the value does not exist, e.g. 'Apartment number' for someone who lives in a house.",
     "<b>Unknown</b>: the value exists but is missing (the student has a phone but did not give it), or we do not even know whether it exists.",
     "A <b>key</b> attribute can never be NULL.")
+ h("Attributes of a relationship")
+ p("A relationship can have its own attributes, called <b>descriptive attributes</b>. Example: in STUDENT —ENROLS— COURSE, the attribute <b>Grade</b> belongs to the pair (student, course). It is not a property of the student alone (a student has many grades) or of the course alone (a course has many grades).")
+ table(["Relationship type", "Can its attribute move to an entity?"],
  ["1 : 1", "Yes, to either entity"],
  ["1 : N", "Yes, but <b>only to the N side</b> entity (each N-side entity takes part once)"],
  ["M : N", "<b>No</b>. It must stay on the relationship (it becomes a column of the relationship table)"])
+ h("Other symbols")
+ table(["Symbol", "Meaning"],
  ["Rectangle", "Strong entity set"],
  ["<b>Double rectangle</b>", "Weak entity set"],
  ["Diamond", "Relationship set"],
  ["<b>Double diamond</b>", "Identifying relationship (links a weak entity to its owner)"],
  ["Single line", "Partial participation"],
  ["<b>Double line</b>", "<b>Total</b> participation"],
  ["Dashed underline", "Partial key (discriminator) of a weak entity"],
  ["Arrow towards an entity", "'One' side of a relationship (Chen / Korth style)"],
  ["Triangle labelled ISA", "Specialisation / generalisation"])
+ trap("Multi-valued = <b>double</b> ellipse; derived = <b>dashed</b> ellipse. A weak entity is a double rectangle and its relationship a double diamond. Total participation is a double <i>line</i>, not a double diamond. An attribute of an M:N relationship (like Grade) cannot be moved to either entity.")
)),

S("d-erdeg", "Degree of a Relationship: Unary, Binary, Ternary", (
plain("The <b>degree</b> of a relationship is the number of entity sets that take part in it. Most relationships are <b>binary</b> (two entity sets). A <b>unary</b> (recursive) relationship links an entity set to itself. A <b>ternary</b> relationship links three entity sets at once.")
+ table(["Degree", "Name", "Example", "Becomes (minimum tables, besides entity tables)"],
  ["1", "<b>Unary / recursive</b>", "EMPLOYEE SUPERVISES EMPLOYEE", "1 : 1 or 1 : N: no new table (a self-referencing FK). M : N: 1 new table"],
  ["2", "<b>Binary</b>", "STUDENT ENROLS COURSE", "M : N: 1 new table. 1 : N, 1 : 1: none"],
  ["3", "<b>Ternary</b>", "SUPPLIER supplies PART to PROJECT", "Always 1 new table"],
  ["n", "n-ary", "Any n entity sets", "Always 1 new table"])
+ h("Recursive (unary) relationships and roles")
+ plain("In a recursive relationship the <b>same</b> entity set appears twice, so you must say which part each one plays. These names are called <b>role names</b>.",
        analogy="In a family tree, the same 'person' box plays the role of 'parent' at one end of the line and 'child' at the other.")
+ table(["Relationship", "Roles", "Cardinality", "Mapping"],
  ["EMPLOYEE SUPERVISES EMPLOYEE", "Supervisor, subordinate", "1 : N", "EMPLOYEE(Emp_ID, Name, <b>Supervisor_ID</b>) where Supervisor_ID refers to Emp_ID. <b>1 table</b>"],
  ["PERSON MARRIED_TO PERSON", "Husband, wife (or spouse 1, spouse 2)", "1 : 1", "PERSON(P_ID, Name, Spouse_ID). <b>1 table</b>"],
  ["COURSE IS_PREREQUISITE_OF COURSE", "Prerequisite, main course", "M : N", "COURSE(C_ID, Title) + PREREQ(C_ID, Prereq_ID), both FKs to COURSE. <b>2 tables</b>"])
+ h("Ternary relationships")
+ p("A ternary relationship records a fact that needs all three entities at once. Example: SUPPLY(Supplier, Part, Project, Quantity) means 'supplier S supplies part P to project J, in this quantity'. Quantity belongs to the whole triple.")
+ h("Why a ternary cannot always be replaced by three binaries")
+ p("Suppose you replace SUPPLY by three binary relationships: CAN_SUPPLY(Supplier, Part), USES(Project, Part) and SUPPLIES_TO(Supplier, Project). The binaries remember the pairs but forget which pairs go together.")
+ example("SUPPLY has 3 triples: (S1, P1, J2), (S1, P2, J1), (S2, P1, J1).<br>"
          "Pairs kept by the binaries: Supplier–Part: S1P1, S1P2, S2P1. Supplier–Project: S1J2, S1J1, S2J1. Part–Project: P1J2, P2J1, P1J1.<br>"
          "Now ask: does S1 supply P1 to J1? Every pair is present (S1P1 ✓, S1J1 ✓, P1J1 ✓), so the binaries say <b>yes</b>. But the triple (S1, P1, J1) was <b>never</b> in SUPPLY. It is a false (spurious) fact.<br>"
          "<b>Conclusion: the three binaries lose information. Keep the ternary.</b> Also, Quantity has no home in any one binary.")
+ ul("A ternary <b>can</b> always be replaced by a new (artificial) entity SUPPLY_ID that is linked by three binary relationships to SUPPLIER, PART and PROJECT. This keeps all the information; it is how some tools without ternary support draw it.",
     "Use binaries only if the fact really splits into independent pairs. The formal test for this is the <b>join dependency</b> and 5NF (section [[d-nf45]]).")
+ h("Cardinality in a ternary relationship")
+ ul("If nothing is limited (M : N : P), the key of the relationship table is <b>all three keys</b>.",
     "If 'each (Project, Part) pair gets that part from <b>only one</b> Supplier', draw an arrow (or '1') to SUPPLIER. Then the key is just <b>(Project, Part)</b>.",
     "Korth's rule: allow <b>at most one arrow</b> out of a ternary relationship, because two arrows can be read in two different ways.")
+ h("How many relationship instances are possible?")
+ example("E1 has 10 entities and E2 has 20 entities, joined by relationship R.<br>"
          "<b>M : N</b>: any pair is allowed, so at most 10 × 20 = <b>200</b> instances.<br>"
          "<b>1 : N</b> (one E1 with many E2): each E2 can appear at most once, so at most <b>20</b>.<br>"
          "<b>1 : 1</b>: each entity at most once on both sides, so at most min(10, 20) = <b>10</b>.<br>"
          "Minimum is 0 when participation is partial. If E2 has <b>total</b> participation in the 1 : N, every E2 must appear once, so the minimum is <b>20</b> (and the maximum is still 20).")
+ example("A ternary relationship joins A (5 entities), B (4) and C (3), with no limits. Maximum number of instances = 5 × 4 × 3 = <b>60</b>.")
+ trap("A recursive relationship has degree <b>1</b> even though two lines are drawn. Without role names a recursive relationship is ambiguous. A ternary relationship is <b>not</b> equal to three binary relationships.")
)),

S("d-er2", "Cardinality, Participation and Weak Entities", (
plain("Two kinds of rules sit on every relationship. <b>Cardinality</b> says the <i>maximum</i> number of partners an entity can have (one or many). <b>Participation</b> says the <i>minimum</i>: must every entity take part (total), or may some stay out (partial)?",
      analogy="'A student can join many clubs' is cardinality. 'Every student must join at least one club' is participation.")
+ h("Cardinality ratio (mapping cardinality)")
+ table(["Ratio", "Meaning", "Example"],
  ["<b>1 : 1</b>", "One A goes with at most one B, and the reverse", "Person — Passport; HOD — Department"],
  ["<b>1 : N</b>", "One A goes with many B; each B with one A", "Department — Employees"],
  ["<b>N : 1</b>", "The reverse of 1 : N", "Employees — Department"],
  ["<b>M : N</b>", "Many with many", "Students — Courses"])
+ h("Finding the ratio from a sentence: ask two questions")
+ ol("For one A, how many B can there be? (one or many)",
     "For one B, how many A can there be? (one or many)",
     "Combine: one and one = 1 : 1; many and one = 1 : N; many and many = M : N.")
+ example("'A department has many employees. An employee works in only one department.' One department → many employees; one employee → one department. <b>Department : Employee = 1 : N.</b><br>"
          "'A doctor treats many patients. A patient can see many doctors.' <b>M : N.</b><br>"
          "'A country has one capital. A capital belongs to one country.' <b>1 : 1.</b>")
+ h("Participation constraint")
+ ul("<b>Total</b> (existence dependency): every entity must take part. 'Every loan must belong to a customer.' Drawn with a double line.",
     "<b>Partial</b>: some entities may not take part. 'Not every customer has a loan.' Drawn with a single line.",
     "Participation is set <b>separately for each side</b>. In 'EMPLOYEE MANAGES DEPARTMENT' (1 : 1), DEPARTMENT is <b>total</b> (every department has a manager) and EMPLOYEE is <b>partial</b> (most employees manage nothing).")
+ h("(min, max) notation")
+ p("Instead of 1 / N and double lines, write a pair <b>(min, max)</b> on each line. In the Navathe style, the pair next to an entity E means: <b>each E takes part in R at least min times and at most max times</b>. min = 0 means partial; min ≥ 1 means total. max = 1 means 'one'; max = N means 'many'.")
+ example("EMPLOYEE (1, 1) —WORKS_FOR— (4, N) DEPARTMENT.<br>"
          "Next to EMPLOYEE, (1, 1): every employee works for exactly one department (total, one).<br>"
          "Next to DEPARTMENT, (4, N): every department has at least 4 and any number of employees (total, many).<br>"
          "<b>Cardinality: DEPARTMENT : EMPLOYEE = 1 : N, with total participation on both sides.</b>")
+ trap("The positions look <b>swapped</b>. In Chen 1 / N notation, the 'N' near EMPLOYEE describes how many employees a department has (you read <i>across</i> the line). In (min, max) notation, the pair near EMPLOYEE describes how many departments an <i>employee</i> has (you read <i>here</i>). So the (1, 1) sits where the 'N' would be.")
+ h("Weak entity sets")
+ plain("A <b>weak entity</b> has no key of its own. It is identified by joining the key of its <b>owner (identifying) entity</b> with its own <b>partial key</b> (discriminator).",
        analogy="A flat number '101' means nothing alone. 'Building B, flat 101' does. The building is the owner, '101' is the partial key.")
+ ul("Example: LOAN (strong) and PAYMENT (weak). Payment_No 1, 2, 3 restarts for every loan, so the key of PAYMENT is (Loan_No, Payment_No).",
     "A weak entity always has <b>total</b> participation in its identifying relationship. It cannot exist without its owner: delete the loan and its payments go too.",
     "The identifying relationship is 1 : N (or 1 : 1) from owner to weak entity. In a binary identifying relationship it can never be M : N, because each weak entity must have exactly one owner.",
     "A weak entity can itself be the owner of another weak entity (a chain: BUILDING → FLAT → ROOM).",
     "The partial key can have more than one attribute, e.g. (Semester, Year, Section_No) for SECTION of a COURSE.")
+ table(["", "Strong entity", "Weak entity"],
  ["Own primary key?", "Yes", "No, only a partial key"],
  ["Depends on another entity?", "No", "Yes, on its owner"],
  ["Symbol", "Rectangle", "Double rectangle"],
  ["Relationship to owner", "Ordinary diamond", "Double diamond (identifying)"],
  ["Participation in that relationship", "Total or partial", "Always total"],
  ["Primary key of its table", "Its own key", "Owner key + partial key"])
+ h("More weak-entity examples")
+ table(["Owner (strong)", "Weak entity", "Partial key", "Full key"],
  ["EMPLOYEE", "DEPENDENT (family member for insurance)", "Dep_Name", "(Emp_ID, Dep_Name)"],
  ["HOTEL", "ROOM", "Room_No", "(Hotel_ID, Room_No)"],
  ["COURSE", "SECTION", "(Sec_No, Semester, Year)", "(Course_ID, Sec_No, Semester, Year)"],
  ["ORDER", "ORDER_LINE", "Line_No", "(Order_ID, Line_No)"])
+ p("<b>Design choice:</b> if each payment were given a globally unique Payment_ID, PAYMENT would become a <b>strong</b> entity. Being weak is about the chosen identifier, not about the real-world object.")
+ trap("Every weak entity is existence-dependent on its owner, but <b>not</b> every existence-dependent entity is weak. A LOAN with total participation in BORROWS still has its own key Loan_No, so it is strong. A weak entity's key is formed with the owner's key; total participation alone does not make an entity weak.")
)),

S("d-eer", "Extended ER: Specialisation, Generalisation and Aggregation", (
plain("The <b>Extended (Enhanced) ER</b> model adds ideas from object-oriented design: super-classes, sub-classes and inheritance. It is used when some entities of a type have <b>extra attributes or relationships</b> that the others do not have.",
      analogy="All vehicles have a registration number. Only trucks have a load capacity, and only buses have a seat count. So VEHICLE is the super-class; TRUCK and BUS are sub-classes.")
+ table(["Feature", "Direction", "Meaning", "Example"],
  ["<b>Specialisation</b>", "<b>Top-down</b>", "Split one entity set into sub-classes with extra attributes", "EMPLOYEE → ENGINEER, MANAGER"],
  ["<b>Generalisation</b>", "<b>Bottom-up</b>", "Combine similar entity sets into one super-class", "CAR, TRUCK → VEHICLE"],
  ["<b>Inheritance</b>", "—", "A sub-class gets all attributes and relationships of its super-class", "ENGINEER has Emp_ID too"],
  ["<b>Aggregation</b>", "—", "Treat a relationship as if it were an entity, so it can join another relationship", "(Employee WORKS-ON Project) is MONITORED BY Manager"],
  ["Category / union type", "—", "A sub-class of several different super-classes", "OWNER is a PERSON or a BANK or a COMPANY"])
+ p("Specialisation and generalisation give the <b>same diagram</b>. Only the design process differs: in specialisation you start from the general class and find sub-groups; in generalisation you start from the specific classes and notice what they share. The relationship between a sub-class and its super-class is called <b>IS-A</b> (an engineer IS A employee).")
+ h("Constraints on specialisation / generalisation")
+ ul("<b>Disjoint</b> (d): an entity belongs to at most one sub-class. <b>Overlapping</b> (o): it can belong to several.",
     "<b>Total</b>: every super-class entity must be in some sub-class (double line from the super-class). <b>Partial</b>: it need not be (single line).",
     "<b>Condition-defined</b> (predicate-defined, attribute-defined): membership is decided by a value, e.g. Job_Type = 'Engineer'. <b>User-defined</b>: the user puts each entity in a sub-class by hand.")
+ table(["Combination", "Meaning", "Example"],
  ["<b>Disjoint, total</b>", "Every entity is in exactly one sub-class", "ACCOUNT → SAVINGS, CURRENT (every account is one of them)"],
  ["<b>Disjoint, partial</b>", "At most one sub-class; some in none", "EMPLOYEE → ENGINEER, MANAGER (a clerk is neither)"],
  ["<b>Overlapping, total</b>", "At least one sub-class; maybe several", "UNIVERSITY_PERSON → STUDENT, STAFF (a teaching assistant is both)"],
  ["<b>Overlapping, partial</b>", "Any number of sub-classes, including none", "NGO contact PERSON → DONOR, VOLUNTEER (some are neither, some both)"])
+ h("Mapping a specialisation to tables: four options")
+ p("Example: EMPLOYEE(Emp_ID, Name, Salary) with sub-classes ENGINEER(Skill), MANAGER(Bonus), CLERK(Typing_Speed).")
+ table(["Option", "Tables", "Works when", "Downside"],
  ["<b>A. Super-class table + one table per sub-class</b>", "EMPLOYEE(Emp_ID, Name, Salary); ENGINEER(Emp_ID, Skill); MANAGER(Emp_ID, Bonus); CLERK(Emp_ID, Typing_Speed). Emp_ID is PK and FK. <b>n + 1 tables</b>", "<b>Always</b> (any constraints)", "A join is needed to get all of an engineer's details"],
  ["<b>B. Only sub-class tables</b>", "ENGINEER(Emp_ID, Name, Salary, Skill), and so on. <b>n tables</b>", "Only for <b>total</b> specialisation; best when <b>disjoint</b>", "If partial, employees in no sub-class are lost. If overlapping, data is copied"],
  ["<b>C. One table with a type column</b>", "EMPLOYEE(Emp_ID, Name, Salary, Job_Type, Skill, Bonus, Typing_Speed). <b>1 table</b>", "<b>Disjoint</b>", "Many NULLs"],
  ["<b>D. One table with a yes/no flag per sub-class</b>", "EMPLOYEE(…, Is_Eng, Skill, Is_Mgr, Bonus, Is_Clerk, Typing_Speed). <b>1 table</b>", "<b>Overlapping</b> (also disjoint)", "Many NULLs"])
+ example("100 employees, specialisation disjoint and total: 60 engineers, 30 managers, 10 clerks. Use option C. How many NULLs are in the three sub-class columns (Skill, Bonus, Typing_Speed)?<br>"
          "Each row fills exactly 1 of the 3 sub-class columns, so 2 are NULL. NULLs = 100 × 2 = <b>200</b> (60 × 2 + 30 × 2 + 10 × 2).<br>"
          "Tables needed: option A = 4, option B = 3, option C = <b>1</b>. So the minimum number of tables is 1, but the usual textbook mapping is A.")
+ example("Same EMPLOYEE, but the specialisation is <b>partial</b> (20 of the 100 employees are in no sub-class). Can option B be used?<br>"
          "No. Option B has no EMPLOYEE table, so the 20 employees who are not engineers, managers or clerks would have nowhere to be stored. <b>Use A, C or D.</b>")
+ h("Aggregation in depth")
+ plain("In a plain ER diagram, a relationship can join only <b>entities</b>, never another relationship. <b>Aggregation</b> draws a box around a relationship and its entities and treats the whole box as one entity. Then that box can take part in another relationship.",
        analogy="A 'project team' is the combination of employees and a project. You can then say 'a manager supervises this team', treating the team as one thing.")
+ ul("Example: EMPLOYEE —WORKS_ON— PROJECT. A MANAGER monitors each (employee, project) assignment, not the employee alone or the project alone.",
     "Why not a ternary MONITORS(Employee, Project, Manager)? Because some assignments may have no manager yet, and the WORKS_ON fact (with its Hours attribute) should exist on its own. A ternary would repeat every (employee, project) pair and could not show an assignment without a manager.",
     "Mapping: WORKS_ON(Emp_ID, Proj_ID, Hours) with PK (Emp_ID, Proj_ID). MONITORS(Emp_ID, Proj_ID, Mgr_ID) where (Emp_ID, Proj_ID) is a foreign key to WORKS_ON. If each assignment has at most one manager, the key of MONITORS is (Emp_ID, Proj_ID).")
+ example("EMPLOYEE, PROJECT, MANAGER are entities. WORKS_ON (M : N between EMPLOYEE and PROJECT) is aggregated, and the aggregate takes part in MONITORS with MANAGER (each assignment has at most one manager). Minimum tables?<br>"
          "EMPLOYEE, PROJECT, MANAGER = 3; WORKS_ON = 1 (M : N). MONITORS is N : 1 from assignment to manager, so Mgr_ID can be put inside WORKS_ON as a nullable column. <b>Minimum = 4.</b> (With a separate MONITORS table it would be 5.)")
+ h("Category (union type) vs shared sub-class")
+ table(["", "Shared sub-class (multiple inheritance)", "Category (union type)"],
  ["Meaning", "An entity that is in <b>all</b> its super-classes", "An entity that is in <b>one of</b> its super-classes"],
  ["Set idea", "Intersection", "<b>Union</b>"],
  ["Example", "ENGINEERING_MANAGER is both an ENGINEER and a MANAGER", "OWNER of a vehicle is a PERSON or a BANK or a COMPANY"],
  ["Inherits", "Attributes of all super-classes", "Attributes of the one super-class it belongs to (selective inheritance)"],
  ["Mapping", "Shares the common key", "Usually a new <b>surrogate key</b> (Owner_ID), because the super-classes have different keys"])
+ trap("Specialisation is <b>top-down</b>; generalisation is <b>bottom-up</b>. <b>Aggregation</b> is the answer when a question asks how to show a relationship <i>between a relationship and an entity</i>. Option B (sub-class tables only) needs a <b>total</b> specialisation. A category is a <b>union</b>; a shared sub-class is an <b>intersection</b>.")
)),

S("d-er3", "ER Diagram to Tables: Rules and Minimum-Table Numericals", (
plain("Exams often draw an ER diagram and ask for the <b>minimum number of tables</b> needed. Use the rules below. The idea is: an M:N relationship always needs its own table, while a 1:N or 1:1 relationship can be <i>merged</i> into one side.",
      "<b>Why can 1 : N be merged?</b> Each entity on the N side has at most one partner, so one extra column (a foreign key) in the N-side table is enough. On the 1 side, one entity has many partners, which would need many values in one cell; that breaks 1NF. In M : N both sides have many partners, so neither side can hold the foreign key, and a separate table is needed.")
+ table(["ER element", "Becomes", "Primary key of the table"],
  ["Strong entity", "Its own table with all simple attributes (break composites into parts; drop derived ones)", "Its key"],
  ["<b>Multi-valued attribute</b>", "A <b>separate table</b> (entity key + the attribute)", "Entity key + attribute"],
  ["Weak entity", "Its own table with the owner's key added as a foreign key", "Owner key + partial key"],
  ["Identifying relationship", "<b>No table</b> (already inside the weak entity table)", "—"],
  ["<b>1 : N</b> relationship", "No new table. Put the key of the '1' side as a foreign key in the <b>'N' side</b>", "—"],
  ["<b>1 : 1</b> relationship", "No new table. Put either key in the other. Prefer the side with <b>total</b> participation", "—"],
  ["1 : 1 with <b>total participation on both sides</b>", "Both entities and the relationship merge into <b>one</b> table", "Either key"],
  ["<b>M : N</b> relationship", "<b>Separate table</b>: both keys + relationship attributes", "Both keys together"],
  ["n-ary (ternary) relationship", "Separate table with all participating keys", "Keys of the 'many' sides"],
  ["Recursive 1 : 1 / 1 : N", "No new table: a second column in the same table refers to its own key", "—"],
  ["Recursive M : N", "Separate table with the key twice (under two role names)", "Both columns together"],
  ["Aggregation", "The aggregated relationship's table; the outer relationship refers to its key", "As for the outer relationship"],
  ["Specialisation", "Option A: one table per sub-class + super-class (key repeated). Option B: only sub-class tables (if total). Option C / D: one big table with a type column or flags (section [[d-eer]])", "Super-class key"])
+ h("Mapping attribute types")
+ table(["Attribute type", "What to do", "Example"],
  ["Simple", "One column", "Roll_No → column Roll_No"],
  ["<b>Composite</b>", "One column per <b>leaf</b> part; the composite name itself is not a column", "Name(First, Last) → columns First, Last"],
  ["<b>Multi-valued</b>", "New table (owner key, value); PK = both", "Phones → STUDENT_PHONE(Roll_No, Phone)"],
  ["<b>Derived</b>", "<b>Not stored</b> (compute with a query or view)", "Age → no column"],
  ["Complex (multi-valued + composite)", "New table with owner key + all leaf parts", "Addresses → STUDENT_ADDR(Roll_No, House, City, PIN)"],
  ["Key", "Becomes the primary key", "Roll_No"])
+ example("STUDENT has Roll_No (key), Name(First, Last), Phones (multi-valued), DOB and Age (derived). How many tables and columns?<br>"
          "STUDENT(Roll_No, First, Last, DOB): <b>4 columns</b> (Name is split, Age dropped, Phones moved out).<br>"
          "STUDENT_PHONE(Roll_No, Phone): 2 columns, PK (Roll_No, Phone).<br>"
          "<b>Answer: 2 tables, 6 columns in total.</b>")
+ h("Step-by-step method for 'minimum number of tables'")
+ ol("Count one table for every <b>strong</b> entity and every <b>weak</b> entity.",
     "Add one table for every <b>multi-valued</b> attribute.",
     "Add one table for every <b>M : N</b> relationship and every <b>ternary / n-ary</b> relationship (also for a recursive M : N).",
     "Add nothing for 1 : N and 1 : 1 relationships, or for identifying relationships.",
     "<b>Subtract</b> one for every 1 : 1 relationship with <b>total participation on both sides</b> (the two entity tables merge).")
+ h("Numericals, easy to hard")
+ example("E1 —(1 : N)— E2. E1 has a multi-valued attribute. "
          "Tables: E1, E2 (holds E1's key as FK), and one table for the multi-valued attribute. <b>Minimum = 3.</b>")
+ example("E1 —(M : N)— E2 —(1 : N)— E3, no multi-valued attributes. "
          "E1, E2, E3 = 3 tables; the M : N needs 1 more; the 1 : N merges into E3. <b>Minimum = 4.</b>")
+ example("A strong entity, a weak entity with its identifying relationship, and nothing else. "
          "Strong entity table + weak entity table (owner key + partial key). <b>Minimum = 2.</b>")
+ example("Two entities in a 1 : 1 relationship with total participation on both sides. "
          "Both can be stored in <b>one</b> table. With partial participation on even one side, use <b>2</b> tables to avoid many NULLs.")
+ example("PERSON —(1 : 1)— PASSPORT. PASSPORT has total participation (every passport belongs to a person); PERSON is partial (not everyone has a passport).<br>"
          "2 tables. Put the foreign key on the <b>total</b> side: PASSPORT(Passport_No, Issue_Date, <b>P_ID</b> NOT NULL UNIQUE). If you put Passport_No inside PERSON instead, it would be NULL for everyone without a passport.<br>"
          "<b>Minimum = 2.</b> The UNIQUE on P_ID keeps the relationship 1 : 1.")
+ example("E1 —(1 : 1)— E2 with partial participation on <b>both</b> sides. Why not one table?<br>"
          "A merged table would hold E1-only rows (E2 columns NULL) and E2-only rows (E1 columns NULL). Neither key can be the primary key, because each can be NULL. <b>Minimum = 2</b> (FK on either side, allowed to be NULL).")
+ example("STUDENT —(M : N)— COURSE, with total participation of both sides and an attribute Grade on the relationship.<br>"
          "Participation does not change an M : N. STUDENT, COURSE, ENROLS(Roll_No, Course_ID, Grade). <b>Minimum = 3.</b>")
+ example("EMPLOYEE has a multi-valued attribute Phone. DEPENDENT is a weak entity owned by EMPLOYEE.<br>"
          "EMPLOYEE, EMP_PHONE, DEPENDENT(Emp_ID, Dep_Name, …). The identifying relationship adds nothing. <b>Minimum = 3.</b>")
+ example("SUPPLIER, PART and PROJECT joined by one ternary relationship SUPPLY (no limits).<br>"
          "3 entity tables + 1 table SUPPLY(S_ID, P_ID, J_ID, Quantity) with PK (S_ID, P_ID, J_ID). <b>Minimum = 4.</b>")
+ example("EMPLOYEE SUPERVISES EMPLOYEE (1 : N recursive) and COURSE IS_PREREQUISITE_OF COURSE (M : N recursive), with no other relationship.<br>"
          "EMPLOYEE with a Supervisor_ID column (1 table). COURSE + PREREQ(C_ID, Prereq_ID) (2 tables). <b>Minimum = 3.</b>")
+ example("Entities A, B, C, D. A —(M : N)— B; B —(1 : N)— C; C —(1 : 1, total on both sides)— D. A has a multi-valued attribute.<br>"
          "Step 1: entities A, B, C, D = 4. Step 2: multi-valued = +1 → 5. Step 3: one M : N = +1 → 6. Step 4: 1 : N adds nothing. Step 5: the 1 : 1 total–total merges C and D = −1 → <b>5</b>.<br>"
          "Final tables: A, A_MV, B, AB, CD (where CD also holds B's key, because C is on the N side of B —(1 : N)— C).")
+ example("A GATE-style chain: E1 —(1 : N)— E2 —(M : N)— E3 —(1 : 1, partial)— E4, and E2 is weak with E1 as its owner (so E1 —(1 : N)— E2 is identifying). E3 has two multi-valued attributes.<br>"
          "Entities: 4. Multi-valued: +2. M : N: +1. The identifying 1 : N and the 1 : 1 add nothing. <b>Minimum = 7.</b>")
+ trap("Do not make a table for a 1 : N relationship. The foreign key goes on the <b>N (many) side</b>, never the 1 side. Remember that every multi-valued attribute adds one table. Total participation changes nothing for M : N and 1 : N; it only matters for a 1 : 1 with total participation on <b>both</b> sides.")
)),

S("d-ernot", "ER Notations: Chen, Crow's Foot, UML and (min, max)", (
plain("The same design can be drawn in several notations. Exam books mostly use <b>Chen</b> notation. Industry tools (MySQL Workbench, ERwin) use <b>crow's foot</b>. Software engineers use <b>UML class diagrams</b>. The ideas are the same; only the symbols differ.")
+ table(["Concept", "Chen", "Crow's foot (IE)", "UML class diagram"],
  ["Entity", "Rectangle", "Rectangle with attributes listed inside", "Class box"],
  ["Attribute", "Ellipse joined to the entity", "Listed inside the box", "Listed in the class's attribute section"],
  ["Key", "Underlined attribute", "Marked PK", "Often marked {id} or PK"],
  ["Relationship", "Diamond", "A line labelled with a verb", "Association line"],
  ["Exactly one", "'1' on the line", "Two bars ||", "1 (or 1..1)"],
  ["Zero or one", "'1' + single line", "Circle and bar o|", "0..1"],
  ["One or many", "'N' + double line", "Bar and crow's foot |&lt;", "1..*"],
  ["Zero or many", "'N' + single line", "Circle and crow's foot o&lt;", "0..* (or *)"],
  ["M : N with attributes", "Diamond with attributes", "A separate <b>associative entity</b>", "<b>Association class</b> (dashed line to a class)"],
  ["Weak entity", "Double rectangle", "Identifying relationship drawn as a <b>solid</b> line (non-identifying = dashed)", "Composition (filled diamond) or qualified association"],
  ["Specialisation", "Triangle (ISA) or circle with d / o", "Sub-type boxes, sometimes inside the super-type", "Hollow triangle arrow pointing to the super-class"])
+ h("Reading the symbols at the end of a line")
+ ul("Crow's foot: the symbol nearest an entity tells how many of <b>that</b> entity go with one entity at the other end. The inner symbol is the minimum (circle = 0, bar = 1); the outer symbol is the maximum (bar = 1, crow's foot = many).",
     "UML multiplicity works the same way: the number near a class is how many of that class go with one object at the other end.",
     "Chen 1 / N labels also read across the line.",
     "<b>(min, max)</b> is the odd one out: the pair near an entity tells how many times <b>that</b> entity takes part (section [[d-er2]]).")
+ example("Crow's foot: DEPARTMENT ||———o&lt; EMPLOYEE. What does it say?<br>"
          "Near EMPLOYEE: circle + crow's foot = a department has <b>zero or many</b> employees. Near DEPARTMENT: two bars = an employee belongs to <b>exactly one</b> department.<br>"
          "<b>So: DEPARTMENT : EMPLOYEE = 1 : N; DEPARTMENT participation partial, EMPLOYEE participation total.</b>")
+ trap("In crow's foot and UML, the symbol <b>near</b> an entity counts <b>that</b> entity. In (min, max), the pair near an entity counts that entity's <b>partners</b>. UML's hollow triangle means generalisation; a filled diamond means composition (strong ownership, close to a weak entity).")
)),

S("d-erdesign", "ER Design Guidelines and Common Mistakes", (
plain("ER design is a set of choices. The same reality can be drawn in several ways, and some ways cause trouble later (lost facts, repeated data, many NULLs). These guidelines help you pick well, and they also appear as theory questions.")
+ h("Steps of ER design")
+ ol("Collect <b>requirements</b>: talk to users, read forms and reports.",
     "Find the <b>entities</b>: the important nouns that have their own facts (STUDENT, COURSE).",
     "Find the <b>relationships</b>: the verbs between them (ENROLS, TEACHES).",
     "Set <b>cardinality and participation</b> for every relationship.",
     "Add <b>attributes</b> and choose a <b>key</b> for every entity. Mark weak entities.",
     "Look for <b>specialisation</b> or generalisation if some entities have extra facts.",
     "<b>Check</b> the diagram with users, then map it to tables (section [[d-er3]]) and normalise.")
+ h("Key design choices")
+ table(["Choice", "Use the first when…", "Use the second when…"],
  ["<b>Entity vs attribute</b>", "Entity: it has its own attributes, or takes part in relationships (PHONE with type and provider)", "Attribute: it is a single value describing something else (just a phone number)"],
  ["<b>Entity vs relationship</b>", "Entity: the thing has its own identity and its own relationships (LOAN with loan number, payments, branch)", "Relationship: it is only an action linking two entities (ENROLS)"],
  ["<b>Binary vs ternary</b>", "Binary: the fact really splits into independent pairs", "Ternary: the fact needs all three together (SUPPLY), section [[d-erdeg]]"],
  ["<b>Strong vs weak entity</b>", "Strong: a natural unique key exists", "Weak: the identifier only makes sense inside an owner (flat number in a building)"],
  ["<b>Relationship attribute placement</b>", "On the entity: only for 1 : 1, or on the N side for 1 : N", "On the relationship: always for M : N"])
+ h("Common mistakes")
+ table(["Mistake", "Why it is wrong", "Fix"],
  ["Putting a foreign key as an attribute in the ER diagram (Dept_ID inside EMPLOYEE)", "The relationship WORKS_IN already says this; the FK is added only when mapping to tables", "Draw the relationship; leave FKs out of the ER diagram"],
  ["Storing a derived value (Age, Total)", "It goes out of date", "Store the base value; mark the derived one with a dashed ellipse"],
  ["Using a multi-valued attribute where an entity is needed", "If each phone has a type and a provider, a plain list cannot hold them", "Make PHONE an entity (or a weak entity)"],
  ["Replacing a ternary with three binaries", "Creates false facts (spurious combinations)", "Keep the ternary, or add an associative entity"],
  ["Redundant relationship", "A relationship that can be derived from others (STUDENT —TAUGHT_BY— TEACHER when STUDENT ENROLS COURSE and TEACHER TEACHES COURSE already give it) can disagree with them", "Drop it, unless it carries a different meaning"],
  ["Plural or vague names (STUDENTS, DATA)", "Confusing", "Singular nouns for entities, verbs for relationships"])
+ h("Connection traps (Connolly and Begg)")
+ ul("<b>Fan trap</b>: two 1 : N relationships 'fan out' from the same entity, so a path between the two N-side entities is unclear. Example: DIVISION —(1 : N)— BRANCH and DIVISION —(1 : N)— STAFF. You cannot tell which <b>branch</b> a staff member works at. Fix: restructure as DIVISION —(1 : N)— BRANCH —(1 : N)— STAFF.",
     "<b>Chasm trap</b>: a path exists, but <b>partial participation</b> leaves gaps. Example: BRANCH —(1 : N)— STAFF —(1 : N)— PROPERTY, where some properties are not yet assigned to any staff member. For those properties you cannot find the branch. Fix: add a direct relationship BRANCH —(1 : N)— PROPERTY.")
+ h("A full design worked example")
+ p("<b>Requirements:</b> a college has departments. Each instructor works in one department and has several phone numbers. Each student majors in one department. Each course is offered by one department. A course runs as sections; a section is identified by section number, semester and year within its course. Each section is taught by one instructor. Students take sections and get a grade. Some courses are prerequisites of other courses.")
+ table(["ER element", "Decision", "Table(s) produced"],
  ["DEPARTMENT, INSTRUCTOR, STUDENT, COURSE", "Strong entities", "DEPARTMENT(Dept_ID, Name); INSTRUCTOR(Ins_ID, Name, <b>Dept_ID</b>); STUDENT(Roll_No, Name, DOB, <b>Dept_ID</b>); COURSE(Course_ID, Title, Credits, <b>Dept_ID</b>)"],
  ["Instructor phones", "Multi-valued attribute", "INSTRUCTOR_PHONE(Ins_ID, Phone)"],
  ["SECTION", "Weak entity of COURSE, partial key (Sec_No, Semester, Year)", "SECTION(Course_ID, Sec_No, Semester, Year, <b>Ins_ID</b>)"],
  ["WORKS_IN, MAJORS_IN, OFFERED_BY, TEACHES", "All N : 1, so FKs on the N side", "No new tables (the bold columns above)"],
  ["TAKES (student–section, with Grade)", "M : N", "TAKES(Roll_No, Course_ID, Sec_No, Semester, Year, Grade)"],
  ["PREREQUISITE (course–course)", "Recursive M : N", "PREREQ(Course_ID, Prereq_ID)"])
+ example("How many tables does this college design need?<br>"
          "Strong entities 4 + weak entity 1 + multi-valued attribute 1 + M : N (TAKES) 1 + recursive M : N (PREREQ) 1 = <b>8 tables</b>.<br>"
          "The four N : 1 relationships and the identifying relationship add no tables.")
+ trap("Foreign keys do <b>not</b> appear as attributes in a correct ER diagram; they appear only after mapping to tables. A <b>fan trap</b> comes from two 1 : N relationships leaving the same entity; a <b>chasm trap</b> comes from partial participation on a path.")
)),
]
