"""PYQs: Database Management Systems.

Sources: ISRO Scientist/Engineer 'SC' (CS) papers 2014, 2015, 2016, 2017 (May = Paper I, Dec = Paper II) and 2018
(question text from the papers as reproduced by cracku.in, keys as listed on testbook.com, which follows the ISRO keys);
UGC NET CS Paper II (Dec 2018, Dec 2019, 26 Nov 2021, 8 Oct 2022, 17 June 2023, 7 Dec 2023) and Paper III (Nov 2017);
GATE CS 2012-2022 official papers and keys; IBPS SO IT Officer Mains memory-based papers (Adda247: exam of 28 Jan 2024
for the 2023 cycle, 14 Dec 2024, 9 Nov 2025). Every computed answer was re-checked with a script (sqlite3 for the SQL
output questions, closure / chase code for the FD questions, brute force for the schedule count).
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 1 — DBMS"
NAV = "DBMS"


def rev(anchor, text):
    """Link to the matching section of the DBMS notes."""
    return note(f'Revise: <a href="dbms-competitive.html#{anchor}">{text}</a>')


def tbl(head, rows, title=""):
    """Small data table inside a question (the question sits in <summary>, so keep it compact)."""
    cap = f"<b>{title}</b><br>" if title else ""
    th = "".join(f"<th>{c}</th>" for c in head)
    body = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows)
    return (f'<div style="display:inline-block;vertical-align:top;margin:6px 14px 4px 0;font-weight:400">{cap}'
            '<table style="border-collapse:collapse;font-size:.88em" border="1" cellpadding="3">'
            f"<tr>{th}</tr>{body}</table></div>")


def pre(text):
    """Code block inside a question; text must already be HTML-escaped."""
    return f'<pre style="font-weight:400">{text}</pre>'


SECTIONS = [
    # ------------------------------------------------------------------ 1
    S("p-dbms-er", "ER Model, Keys and Integrity",
      plain("These PYQs test three things: reading cardinality and participation, turning an ER diagram into the "
            "minimum number of tables, and the key family (super key, candidate key, foreign key). The one idea: "
            "a candidate key is a <b>minimal</b> super key, and a 1:N or N:1 relationship folds into the table on "
            "the <b>many</b> side.")
      + q("GATE CS 2018", "In an Entity-Relationship (ER) model, suppose R is a many-to-one relationship from entity "
          "set E1 to entity set E2. Assume that E1 and E2 participate totally in R and that the cardinality of E1 is "
          "greater than the cardinality of E2. Which one of the following is true about R?",
          ["Every entity in E1 is associated with exactly one entity in E2.",
           "Some entity in E1 is associated with more than one entity in E2.",
           "Every entity in E2 is associated with exactly one entity in E1.",
           "Every entity in E2 is associated with at most one entity in E1."],
          "(a) Every entity in E1 is associated with exactly one entity in E2.",
          p("Many-to-one from E1 to E2 means: each E1 entity is linked to <b>at most one</b> E2 entity.")
          + p("Total participation of E1 means: each E1 entity is linked to <b>at least one</b> E2 entity. "
              "At most one + at least one = <b>exactly one</b>. So (a) is true.")
          + p("(b) breaks the 'at most one' rule, so it is false.")
          + p("(c) and (d): E1 has more entities than E2, and every E1 entity needs a partner in E2. By the pigeonhole "
              "idea, some E2 entity must get two or more E1 entities. So 'exactly one' and 'at most one' on the E2 "
              "side both fail.")
          + rev("d-er2", "cardinality and participation"), level="i")
      + q("GATE CS 2015 (Set 1)", "Consider an Entity-Relationship (ER) model in which entity sets E1 and E2 are "
          "connected by an m : n relationship R12. E1 and E3 are connected by a 1 : n (1 on the side of E1 and n on "
          "the side of E3) relationship R13. E1 has two single-valued attributes a11 and a12 of which a11 is the key "
          "attribute. E2 has two single-valued attributes a21 and a22 of which a21 is the key attribute. E3 has two "
          "single-valued attributes a31 and a32 of which a31 is the key attribute. The relationships do not have any "
          "attributes. If a relational model is derived from the above ER model, then the minimum number of "
          "relations that would be generated if all the relations are in 3NF is ______.",
          None, "4",
          p("Every strong entity set needs its own table: E1(a11, a12), E2(a21, a22), E3(a31, a32). That is 3.")
          + p("R13 is 1 : n with the n side on E3. Fold it into the many side: E3(a31, a32, a11) with a11 as a foreign "
              "key. No new table.")
          + p("R12 is m : n. It cannot be folded into either side, so it needs its own table R12(a11, a21). That makes "
              "<b>4</b>.")
          + p("All four tables have a single key and no other dependencies, so they are already in 3NF.")
          + rev("d-er3", "ER diagram to tables"), level="i")
      + q("ISRO 2014", "Let x, y, z, a, b, c be the attributes of an entity set E. If {x}, {x, y}, {a, b}, {a, b, c}, "
          "{x, y, z} are superkeys then which of the following are the candidate keys?",
          ["{x, y} and {a, b}", "{x} and {a, b}", "{x, y, z} and {a, b, c}", "{z} and {c}"],
          "(b) {x} and {a, b}",
          p("A candidate key is a super key with no extra attribute, that is, no smaller super key inside it.")
          + p("{x, y} and {x, y, z} both contain {x}, which is already a super key. So they are not minimal.")
          + p("{a, b, c} contains {a, b}. So it is not minimal.")
          + p("{x} and {a, b} have no smaller super key inside them in the given list. So they are the candidate keys.")
          + p("Trap: (d) {z} and {c} are not even shown to be super keys.")
          + rev("d-keys", "super key vs candidate key"), level="b")
      + q("ISRO 2016", "Let R(a, b, c) and S(d, e, f) be two relations in which d is the foreign key of S that refers "
          "to the primary key of R. Consider the following four operations in R and S<br>I. Insert into R<br>"
          "II. Insert into S<br>III. Deletion from R<br>IV. Deletion from S<br>Which of the following can cause "
          "violation of the relational integrity constraint above?",
          ["Both I and IV", "Both II and III", "All of these", "None of these"], "(b) Both II and III",
          p("R is the parent (it owns the primary key). S is the child (it holds the foreign key d).")
          + p("II. Insert into S: the new row may carry a d value that is not in R. That breaks the rule.")
          + p("III. Delete from R: some S rows may still point to the deleted key. They become orphans. That breaks the "
              "rule (unless CASCADE or SET NULL is declared).")
          + p("I. Insert into R and IV. Delete from S can never leave a dangling reference. So the answer is II and III.")
          + rev("d-refact", "referential actions"), level="b")
      + q("IBPS SO IT Mains 2023 (memory-based)", "Which of the following statements regarding Super Key and Primary "
          "Key is incorrect?",
          ["Every primary key is a super key.",
           "A super key may contain additional attributes not required for unique identification.",
           "A table can have multiple super keys.",
           "Every super key is selected as the primary key of a table.",
           "A primary key uniquely identifies each record in a table."],
          "(d) Every super key is selected as the primary key of a table.",
          p("The chain is: primary key ⊆ candidate keys ⊆ super keys. Only <b>one</b> candidate key is picked as the "
              "primary key.")
          + p("So every primary key is a super key (a is true), but most super keys are never chosen as the primary "
              "key. Statement (d) is the wrong one.")
          + rev("d-keys", "key types"), level="b")
      + key("Pattern: 1:N folds into the N side, M:N always needs its own table, and a candidate key is the smallest "
            "super key. For foreign keys, only 'insert into child' and 'delete from parent' can break integrity.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-dbms-ra", "Relational Algebra and Relational Calculus",
      plain("These PYQs test what an expression returns, not how to write it. The favourites are division ('for "
            "all' queries), join sizes, and what calculus can or cannot do. The one idea: R ÷ S keeps the R values "
            "that are paired with <b>every</b> row of S.")
      + q("GATE CS 2012", "Suppose R1(A, B) and R2(C, D) are two relation schemas. Let r1 and r2 be the corresponding "
          "relation instances. B is a foreign key that refers to C in R2. If data in r1 and r2 satisfy referential "
          "integrity constraints, which of the following is ALWAYS TRUE?",
          ["Π<sub>B</sub>(r1) − Π<sub>C</sub>(r2) = ∅", "Π<sub>C</sub>(r2) − Π<sub>B</sub>(r1) = ∅",
           "Π<sub>B</sub>(r1) = Π<sub>C</sub>(r2)", "Π<sub>B</sub>(r1) − Π<sub>C</sub>(r2) ≠ ∅"],
          "(a) Π<sub>B</sub>(r1) − Π<sub>C</sub>(r2) = ∅",
          p("Referential integrity says: every B value in r1 must appear as some C value in r2.")
          + p("So the set of B values is a subset of the set of C values: Π<sub>B</sub>(r1) ⊆ Π<sub>C</sub>(r2).")
          + p("Subset minus superset is empty. So (a) is always true.")
          + p("(b) and (c) would need every C value to be used by some B. That is not required: a parent row may have "
              "no child.")
          + rev("d-keys", "foreign keys"), level="b")
      + q("GATE CS 2017 (Set 1)", "Consider a database that has the relation schema CR(StudentName, CourseName). "
          "An instance of the schema CR is as given below."
          + tbl(["StudentName", "CourseName"],
                [("SA", "CA"), ("SA", "CB"), ("SA", "CC"), ("SB", "CB"), ("SB", "CC"), ("SC", "CA"),
                 ("SC", "CB"), ("SC", "CC"), ("SD", "CA")], "CR")
          + tbl(["StudentName", "CourseName"],
                [("SD", "CB"), ("SD", "CC"), ("SD", "CD"), ("SE", "CD"), ("SE", "CA"), ("SE", "CB"),
                 ("SF", "CA"), ("SF", "CB"), ("SF", "CC")], "CR (contd.)")
          + "<br>The following query is made on the database.<br>T1 ← π<sub>CourseName</sub>"
          "(σ<sub>StudentName='SA'</sub>(CR))<br>T2 ← CR ÷ T1<br>The number of rows in T2 is ______.",
          None, "4",
          p("Step 1, T1: the courses of SA are CA, CB, CC.")
          + p("Step 2, T2 = CR ÷ T1: keep each student who has taken <b>all</b> of CA, CB and CC.")
          + table(["Student", "Courses", "Has CA, CB, CC?"],
                  ["SA", "CA, CB, CC", "Yes"], ["SB", "CB, CC", "No (no CA)"], ["SC", "CA, CB, CC", "Yes"],
                  ["SD", "CA, CB, CC, CD", "Yes (extra CD is fine)"], ["SE", "CD, CA, CB", "No (no CC)"],
                  ["SF", "CA, CB, CC", "Yes"])
          + p("T2 = {SA, SC, SD, SF}, so <b>4</b> rows. Extra courses do not matter in division; missing ones do.")
          + rev("d-div", "division"), level="i")
      + q("ISRO 2017 (Dec)", "Consider the following schema:<br>Sailors(sid, sname, rating, age)<br>"
          "Boats(bid, bname, colour)<br>Reserves(sid, bid, day)<br>Two boats can have the same name but the colour "
          "differentiates them. The two relations<br>ρ(Tempsids, (π<sub>sid, bid</sub> Reserves) / "
          "(π<sub>bid</sub>(σ<sub>bname = 'Ganga'</sub> Boats))),<br>π<sub>sname</sub>(Tempsids ⋈ Sailors)<br>"
          "If / is division operation, the above set of relations represents the query",
          ["Names of sailors who have reserved all boats called Ganga",
           "Names of sailors who have not reserved any Ganga boat",
           "Names of sailors who have reserved at least one Ganga boat",
           "Names of sailors who have reserved at most one Ganga boat"],
          "(a) Names of sailors who have reserved all boats called Ganga",
          p("The divisor is the set of bids of boats named Ganga (there can be several, of different colours).")
          + p("The dividend is (sid, bid) pairs from Reserves. Division keeps a sid only if it is paired with "
              "<b>every</b> bid in the divisor.")
          + p("The join with Sailors just turns those sids into names. So: sailors who reserved <b>all</b> Ganga boats.")
          + p("Trap: 'at least one' (c) would be a plain join + projection, with no division.")
          + rev("d-div", "division"), level="b")
      + q("ISRO 2016", "Consider Join of a relation R with a relation S. If R has m tuples and S has n tuples, then "
          "maximum and minimum sizes of the Join respectively are",
          ["m + n and 0", "mn and 0", "m + n and |m − n|", "mn and m + n"], "(b) mn and 0",
          p("Largest case: every tuple of R matches every tuple of S (or there is no common attribute, so the join "
            "becomes a cross product). That gives m × n tuples.")
          + p("Smallest case: no tuple of R matches any tuple of S. That gives 0 tuples.")
          + p("Remember: the size of a join is never more than the cross product and never less than 0.")
          + rev("d-rajoin", "join row counts"), level="b")
      + q("IBPS SO IT Mains 2025 (memory-based)", "Which of the following operations cannot be directly performed "
          "using Tuple Relational Calculus, compared to operations on relational tables?",
          ["Projection", "Selection", "Join", "Aggregation", "Cartesian Product"], "(d) Aggregation",
          p("Tuple relational calculus is as powerful as basic relational algebra (σ, π, ×, ∪, −, ρ). So selection, "
            "projection, join and Cartesian product can all be written in it.")
          + p("Aggregates such as SUM, COUNT and AVG are <b>not</b> part of basic algebra or calculus. They need the "
              "extended algebra (the γ operator) or SQL.")
          + rev("d-power", "expressive power"), level="b")
      + key("Pattern: 'for all' means division; a join has between 0 and m×n tuples; basic algebra and safe "
            "calculus have the same power and neither can do aggregates.", "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-dbms-sql", "SQL Output Prediction: GROUP BY, Joins and Nested Queries",
      plain("Most SQL PYQs give small tables and ask how many rows come out. Work the query by hand in the order "
            "SQL runs it: FROM (and joins) → WHERE → GROUP BY → HAVING → SELECT. The one idea: a FROM list with "
            "no join condition is a cross product, and a correlated subquery runs once per outer row.")
      + q("ISRO 2017 (May)", "Database table by name Overtime_allowance is given below:"
          + tbl(["Employee", "Department", "OT_allowance"],
                [("RAMA", "Mechanical", "5000"), ("GOPI", "Electrical", "2000"), ("SINDHU", "Computer", "4000"),
                 ("MAHESH", "Civil", "1500")])
          + "<br>What is the output of the following SQL query?"
          + pre("select count(*) from\n((select Employee, Department from Overtime_allowance) as S\n"
                "natural join (select Department, OT_allowance from Overtime_allowance) as T);"),
          ["16", "4", "8", "None of the above"], "(b) 4",
          p("S has columns (Employee, Department). T has columns (Department, OT_allowance).")
          + p("Natural join matches rows on the common column <b>Department</b>.")
          + p("Each department appears only once in each side, so each S row matches exactly one T row. "
              "The result has 4 rows, the same as the original table.")
          + p("Trap: 16 would be the cross product (4 × 4). That happens only if there were no common column.")
          + rev("d-join", "natural join"), level="b")
      + q("ISRO 2017 (Dec)", "Consider the schema Sailors(sid, sname, rating, age) with the following data"
          + tbl(["sid", "sname", "rating", "age"],
                [("22", "Dustin", "7", "45"), ("29", "Borg", "1", "33"), ("31", "Pathy", "8", "55"),
                 ("32", "Robert", "8", "25"), ("58", "Raghu", "10", "17"), ("64", "Herald", "7", "35")])
          + tbl(["sid", "sname", "rating", "age"],
                [("71", "Vishnu", "10", "16"), ("74", "King", "9", "35"), ("85", "Archer", "3", "26"),
                 ("84", "Bob", "3", "64"), ("96", "Flinch", "3", "17")])
          + "<br>For the query"
          + pre("SELECT S.rating, AVG(S.age) AS avgage FROM Sailors S\nWHERE S.age &gt;= 18\nGROUP BY S.rating\n"
                "HAVING 1 &lt; (SELECT COUNT(*) FROM Sailors S2 WHERE S.rating = S2.rating)")
          + "The number of rows returned is",
          ["6", "5", "4", "3"], "(d) 3",
          p("Step 1, WHERE age ≥ 18 removes Raghu (17), Vishnu (16) and Flinch (17).")
          + p("Step 2, GROUP BY rating on the 8 rows left gives groups 1, 3, 7, 8, 9. Rating 10 has no row left, so "
              "it has no group at all.")
          + p("Step 3, HAVING: the subquery counts sailors of that rating in the <b>whole</b> table (the WHERE does "
              "not apply inside it).")
          + table(["rating", "rows in whole table", "1 &lt; count?"],
                  ["1", "1 (Borg)", "No"], ["3", "3 (Archer, Bob, Flinch)", "Yes"], ["7", "2", "Yes"],
                  ["8", "2", "Yes"], ["9", "1 (King)", "No"])
          + p("Groups 3, 7 and 8 survive, so <b>3</b> rows (averages 45, 40, 40).")
          + trap("Rating 3 passes because Flinch is counted by the subquery even though WHERE removed him from the "
                 "group. Rating 10 never forms a group, so HAVING never sees it.")
          + rev("d-group", "GROUP BY and HAVING"), level="i")
      + q("ISRO 2016", "The relation book (title, price) contains the titles and prices of different books. Assuming "
          "that no two books have the same price, what does the following SQL query list?"
          + pre("select title from book as B\nwhere (select count(*) from book as T where T.price &gt; B.price) &lt; 5"),
          ["Titles of the four most expensive books", "Title of the fifth most inexpensive book",
           "Title of the fifth most expensive book", "Titles of the five most expensive books"],
          "(d) Titles of the five most expensive books",
          p("For each book B, the inner query counts how many books cost more than B.")
          + p("The costliest book has 0 books above it, the 2nd costliest has 1, ..., the 5th costliest has 4.")
          + p("The condition count &lt; 5 keeps counts 0, 1, 2, 3, 4. That is the top <b>five</b> books.")
          + p("Rule of thumb: 'count of bigger values &lt; N' gives the top N; '= N − 1' gives exactly the N-th.")
          + rev("d-sub", "correlated subqueries"), level="i")
      + q("GATE CS 2019", "A relational database contains two tables Student and Performance as shown below:"
          + tbl(["Roll_no", "Student_name"],
                [("1", "Amit"), ("2", "Priya"), ("3", "Vinit"), ("4", "Rohan"), ("5", "Smita")], "Student")
          + tbl(["Roll_no", "Subject_code", "Marks"],
                [("1", "A", "86"), ("1", "B", "95"), ("1", "C", "90"), ("2", "A", "89"), ("2", "C", "92"),
                 ("3", "C", "80")], "Performance")
          + "<br>The primary key of the Student table is Roll_no. For the Performance table, the columns Roll_no and "
          "Subject_code together form the primary key. Consider the SQL query given below:"
          + pre("SELECT S.Student_name, sum(P.Marks)\nFROM Student S, Performance P\nWHERE P.Marks &gt; 84\n"
                "GROUP BY S.Student_name;")
          + "The number of rows returned by the above SQL query is ______.",
          None, "5",
          p("Look closely: there is <b>no</b> join condition (no S.Roll_no = P.Roll_no). So FROM makes a cross "
            "product: 5 × 6 = 30 rows.")
          + p("WHERE Marks &gt; 84 keeps the 5 Performance rows 86, 95, 90, 89, 92 (it drops 80). Each of these is "
              "paired with all 5 students: 25 rows.")
          + p("GROUP BY Student_name makes one group per student name: 5 groups. Each sum is 86 + 95 + 90 + 89 + 92 "
              "= 452.")
          + p("So <b>5</b> rows. Trap: answering 2 (only Amit and Priya) assumes a join that the query never wrote.")
          + rev("d-group", "GROUP BY"), level="i")
      + q("GATE CS 2020", "Consider a relational database containing the following schemas."
          + tbl(["sno", "pno", "cost"],
                [("S1", "P1", "150"), ("S1", "P2", "50"), ("S1", "P3", "100"), ("S2", "P4", "200"),
                 ("S2", "P5", "250"), ("S3", "P1", "250"), ("S3", "P2", "150"), ("S3", "P5", "300"),
                 ("S3", "P4", "250")], "Catalogue")
          + tbl(["sno", "sname", "location"],
                [("S1", "M/s Royal furniture", "Delhi"), ("S2", "M/s Balaji furniture", "Bangalore"),
                 ("S3", "M/s Premium furniture", "Chennai")], "Suppliers")
          + tbl(["pno", "pname", "part_spec"],
                [("P1", "Table", "Wood"), ("P2", "Chair", "Wood"), ("P3", "Table", "Steel"),
                 ("P4", "Almirah", "Steel"), ("P5", "Almirah", "Wood")], "Parts")
          + "<br>The primary key of each table is indicated by underlining the constituent fields."
          + pre("SELECT s.sno, s.sname\nFROM Suppliers s, Catalogue c\nWHERE s.sno = c.sno AND\n"
                "      cost &gt; (SELECT AVG (cost)\n              FROM Catalogue\n              WHERE pno = 'P4'\n"
                "              GROUP BY pno);")
          + "The number of rows returned by the above SQL query is",
          ["4", "5", "0", "2"], "(a) 4",
          p("Inner query: P4 rows cost 200 (S2) and 250 (S3). Average = 225. It is a single value.")
          + p("Outer query: join each catalogue row with its supplier and keep cost &gt; 225.")
          + table(["Catalogue row", "cost", "&gt; 225?"],
                  ["S2, P5", "250", "Yes"], ["S3, P1", "250", "Yes"], ["S3, P5", "300", "Yes"],
                  ["S3, P4", "250", "Yes"], ["all others", "≤ 200", "No"])
          + p("4 rows come out: (S2, Balaji) once and (S3, Premium) three times. There is no DISTINCT, so the "
              "duplicates stay. Answer <b>4</b>.")
          + p("Trap: 2 is the answer only with SELECT DISTINCT.")
          + rev("d-sub", "subqueries"), level="i")
      + q("GATE CS 2022", "Consider the relational database with the following four schemas and their respective "
          "instances.<br>Student(sNo, sName, dNo) Dept(dNo, dName) Course(cNo, cName, dNo) Register(sNo, cNo)"
          + tbl(["sNo", "sName", "dNo"],
                [("S01", "James", "D01"), ("S02", "Rocky", "D01"), ("S03", "Jackson", "D02"), ("S04", "Jane", "D01"),
                 ("S05", "Milli", "D02")], "Student")
          + tbl(["dNo", "dName"], [("D01", "CSE"), ("D02", "EEE")], "Dept")
          + tbl(["cNo", "cName", "dNo"],
                [("C11", "DS", "D01"), ("C12", "OS", "D01"), ("C21", "DE", "D02"), ("C22", "PT", "D02"),
                 ("C23", "CV", "D03")], "Course")
          + tbl(["sNo", "cNo"],
                [("S01", "C11"), ("S01", "C12"), ("S02", "C11"), ("S03", "C21"), ("S03", "C22"),
                 ("S03", "C23"), ("S04", "C11"), ("S04", "C12"), ("S05", "C11"), ("S05", "C21")], "Register")
          + "<br>SQL Query:"
          + pre("SELECT * FROM Student AS S WHERE NOT EXISTS\n(SELECT cNo FROM Course WHERE dNo = 'D01'\nEXCEPT\n"
                "SELECT cNo FROM Register WHERE sNo = S.sNo)")
          + "The number of rows returned by the above SQL query is ______.",
          None, "2",
          p("The inner query is 'D01 courses minus the courses this student registered for'. NOT EXISTS is true when "
            "that difference is <b>empty</b>, that is, when the student took <b>every</b> D01 course. This is "
            "division written in SQL.")
          + p("D01 courses = {C11, C12}.")
          + table(["Student", "Registered", "{C11, C12} − registered", "Kept?"],
                  ["S01", "C11, C12", "∅", "Yes"], ["S02", "C11", "{C12}", "No"],
                  ["S03", "C21, C22, C23", "{C11, C12}", "No"], ["S04", "C11, C12", "∅", "Yes"],
                  ["S05", "C11, C21", "{C12}", "No"])
          + p("S01 and S04 survive: <b>2</b> rows.")
          + rev("d-sqlpatterns", "SQL patterns (division with NOT EXISTS)"), level="a")
      + q("IBPS SO IT Mains 2024 (memory-based)", "In MySQL, which query correctly returns the salary appearing in "
          "the nth row after sorting all salaries in descending order from the Employees table?",
          ["<code>SELECT SALARY FROM Employees ORDER BY SALARY DESC LIMIT n, 1;</code>",
           "<code>SELECT SALARY FROM Employees ORDER BY SALARY ASC LIMIT n-1, 1;</code>",
           "<code>SELECT SALARY FROM Employees ORDER BY SALARY DESC LIMIT 1, n-1;</code>",
           "<code>SELECT SALARY FROM Employees ORDER BY SALARY DESC LIMIT n-1, 1;</code>",
           "<code>SELECT MAX(SALARY) FROM Employees WHERE SALARY &lt; n;</code>"],
          "(d) ... ORDER BY SALARY DESC LIMIT n-1, 1;",
          p("In MySQL, <code>LIMIT a, b</code> means: skip a rows, then return b rows. The skip count starts from 0.")
          + p("To get the n-th row of a descending list, skip n − 1 rows and take 1: <code>LIMIT n-1, 1</code>.")
          + p("(a) skips n rows, so it returns row n + 1. (b) sorts ascending. (c) has the two numbers swapped.")
          + p("Note: if salaries repeat, the n-th <i>row</i> is not the n-th <i>distinct</i> salary. Add DISTINCT for "
              "that version.")
          + rev("d-orderby", "ORDER BY and LIMIT"), level="b")
      + key("Pattern: run the clauses in order (FROM → WHERE → GROUP BY → HAVING → SELECT); check for a missing join "
            "condition; count duplicates unless DISTINCT is written; 'NOT EXISTS (A EXCEPT B)' means 'all of A'.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-dbms-norm", "Functional Dependencies, Keys, Normal Forms and Decomposition",
      plain("This is the most-asked DBMS block in every exam. The method is always the same: find the attribute "
            "closures, find all candidate keys, mark the prime attributes, then test each FD. The one idea: an FD "
            "X → A is fine for BCNF only if X is a super key, and fine for 3NF if X is a super key <b>or</b> A is "
            "prime.")
      + q("GATE CS 2013", "Relation R has eight attributes ABCDEFGH. Fields of R contain only atomic values. "
          "F = {CH → G, A → BC, B → CFH, E → A, F → EG} is a set of functional dependencies (FDs) so that F<sup>+</sup> "
          "is exactly the set of FDs that hold for R. How many candidate keys does the relation R have?",
          ["3", "4", "5", "6"], "(b) 4",
          p("Step 1: D is on no right-hand side, so D must be in every key.")
          + p("Step 2: D<sup>+</sup> = {D} only, so D alone is not a key. Try D with one more attribute:")
          + table(["Closure", "Working", "Key?"],
                  ["AD<sup>+</sup>", "A → BC, B → CFH, F → EG: gets everything", "Yes"],
                  ["BD<sup>+</sup>", "B → CFH, F → EG, E → A: everything", "Yes"],
                  ["ED<sup>+</sup>", "E → A, then as AD", "Yes"],
                  ["FD<sup>+</sup>", "F → EG, E → A, then as AD", "Yes"],
                  ["CD<sup>+</sup>, GD<sup>+</sup>, HD<sup>+</sup>", "C, G, H alone determine nothing new "
                   "(CH → G needs both, and still no A)", "No"])
          + p("Step 3: could a bigger key avoid A, B, E and F? Even CGHD<sup>+</sup> = {C, G, H, D}, which never "
              "reaches A. And any set that has A, B, E or F together with D already contains one of the four keys "
              "above, so it is not minimal.")
          + p("So exactly <b>4</b> candidate keys: AD, BD, ED, FD.")
          + rev("d-ckeys", "finding candidate keys"), level="a")
      + q("UGC NET CS Dec 2018", "Consider the schema R = (A, B, C, D, E, F) on which the following functional "
          "dependencies hold:<br>A → B<br>B, C → D<br>E → C<br>D → A<br>What are the candidate keys of R?",
          ["AEF, BEF and DEF", "AEF, BEF and BCF", "AE and BE", "AE, BE and DE"], "(a) AEF, BEF and DEF",
          p("E and F never appear on a right-hand side, so both are in every key. EF<sup>+</sup> = {E, F, C}: not "
            "a key yet.")
          + p("Add one more attribute: AEF<sup>+</sup> = A, B, C (E → C), D (BC → D) → all. Key.")
          + p("BEF<sup>+</sup> = B, C, D (BC → D), A (D → A) → all. Key. DEF<sup>+</sup> = D, A, B, C → all. Key.")
          + p("CEF<sup>+</sup> = {C, E, F}: not a key.")
          + p("So the keys are AEF, BEF, DEF. Options (c) and (d) miss F, which can never be derived; (b) has BCF "
              "without E, which also can never be derived.")
          + rev("d-ckeys", "candidate keys"), level="i")
      + q("ISRO 2015", "Let R = (A, B, C, D, E, F) be a relation scheme with the following dependencies "
          "C → F, E → A, EC → D, A → B. Which of the following is a key for R?",
          ["CD", "EC", "AE", "AC"], "(b) EC",
          p("C and E are on no right-hand side, so every key must contain both.")
          + p("EC<sup>+</sup>: start {E, C}; C → F adds F; E → A adds A; EC → D adds D; A → B adds B. All six. So EC is "
              "a key.")
          + p("The other options lack E or C, so they can never reach everything.")
          + note("The same question (same FDs, same options) was asked again in UGC NET CS June 2023 with the same "
                 "answer.")
          + rev("d-closure", "attribute closure"), level="b")
      + q("UGC NET CS Dec 2019", "An organization needs to maintain database having five attributes A, B, C, D, E. "
          "These attributes are functionally dependent on each other for which functional dependency set F is given "
          "as: F : {A → BC, D → E, BC → D, A → D}. Consider a universal relation R(A, B, C, D, E) with functional "
          "dependency set F. Also all attributes are simple and take atomic values only.<br>Minimal cover F′ of "
          "functional dependency set F is",
          ["F′ = {A → B, A → C, BC → D, D → E}", "F′ = {A → BC, B → D, D → E}",
           "F′ = {A → B, A → C, A → D, D → E}", "F′ = {A → B, A → C, B → D, C → D, D → E}"],
          "(a) F′ = {A → B, A → C, BC → D, D → E}",
          p("Step 1, single right side: A → B, A → C, D → E, BC → D, A → D.")
          + p("Step 2, extra left attributes: in BC → D, is B alone enough? B<sup>+</sup> = {B}. C<sup>+</sup> = {C}. "
              "No, so BC → D stays as it is.")
          + p("Step 3, redundant FDs: A → D is redundant, because A → B, A → C and BC → D already give A → D. Drop it.")
          + p("Result: {A → B, A → C, BC → D, D → E}, which is (a).")
          + p("(c) is wrong because it loses BC → D (from BC you could no longer get D). (b) and (d) invent B → D or "
              "C → D, which F does not imply.")
          + rev("d-cover", "minimal cover"), level="i")
      + q("ISRO 2018", "For a database relation R(a, b, c, d) where the domains of a, b, c and d include only atomic "
          "values, only the following functional dependencies and those that can be inferred from them hold<br>"
          "a → c<br>b → d<br>The relation is in",
          ["First normal form but not in second normal form", "Second normal form but not in third normal form",
           "Third normal form", "None of the above"],
          "(a) First normal form but not in second normal form",
          p("Atomic values, so it is in 1NF.")
          + p("Key: a and b are on no right side, and ab<sup>+</sup> = {a, b, c, d}. So the only key is ab. Prime "
              "attributes: a, b.")
          + p("a → c: c (non-prime) depends on a, which is only <b>part</b> of the key. That is a partial dependency, "
              "so 2NF fails. (b → d is the same.)")
          + p("So: 1NF but not 2NF.")
          + rev("d-nf12", "1NF and 2NF"), level="b")
      + q("ISRO 2017 (Dec)", "Consider the following table: Faculty (facName, dept, office, rank, dateHired)"
          + tbl(["facName", "dept", "office", "rank", "dateHired"],
                [("Ravi", "Art", "A101", "Professor", "1975"), ("Murali", "Math", "M201", "Assistant", "2000"),
                 ("Narayanan", "Art", "A101", "Associate", "1992"), ("Lakshmi", "Math", "M201", "Professor", "1982"),
                 ("Mohan", "CSC", "C101", "Professor", "1980"), ("Sreeni", "Math", "M203", "Associate", "1990"),
                 ("Tanuja", "CSC", "C101", "Instructor", "2001"), ("Ganesh", "CSC", "C105", "Associate", "1995")])
          + "<br>(Assume that no faculty member within a single department has same name. Each faculty member has only "
          "one office identified in office). 3NF refers to third normal form and BCNF refers to Boyce Codd normal "
          "form. Then Faculty is",
          ["Not in 3NF, in BCNF", "In 3NF, not in BCNF", "In 3NF, in BCNF", "Not in 3NF, not in BCNF"],
          "(b) In 3NF, not in BCNF",
          p("Step 1, the FDs: (facName, dept) → office, rank, dateHired (the stated assumptions). From the data, each "
            "office belongs to one department: office → dept (A101 is only Art, M201 only Math, C101 only CSC).")
          + p("Step 2, the keys: (facName, dept) is a key. Also (facName, office) is a key, because office gives dept. "
              "So prime attributes are facName, dept, office.")
          + p("Step 3, test office → dept. office is not a super key, so BCNF fails. But dept is prime, so 3NF allows "
              "it. The other FD has a key on the left.")
          + p("So the table is in 3NF but not in BCNF.")
          + note("This answer rests on reading office → dept from the sample data and the room numbering. Several "
                 "offices are shared by two people, so office → facName does not hold.")
          + rev("d-nfcheck", "finding the highest normal form"), level="i")
      + q("IBPS SO IT Mains 2024 (memory-based)", "Consider the relation: R(Roll_No, Student_ID, Course_ID) with the "
          "following functional dependencies:<br>· {Roll_No, Course_ID} → {Student_ID}<br>· {Student_ID, Course_ID} → "
          "{Roll_No}<br>· Student_ID → Roll_No<br>The above dependencies completely describe all functional "
          "dependencies of the relation. Identify the highest normal form satisfied by the relation.",
          ["First Normal Form", "Second Normal Form", "Third Normal Form", "Boyce-Codd Normal Form",
           "Fourth Normal Form"], "(c) Third Normal Form",
          p("Keys: {Roll_No, Course_ID} and {Student_ID, Course_ID}. Every attribute appears in some key, so "
            "<b>all three attributes are prime</b>.")
          + p("When every attribute is prime, 2NF and 3NF can never fail (they only restrict non-prime attributes).")
          + p("BCNF check: Student_ID → Roll_No has a left side that is not a super key. So BCNF fails.")
          + p("Highest form: <b>3NF</b>. This is the classic 'all prime but not BCNF' case.")
          + rev("d-nf3", "3NF vs BCNF"), level="i")
      + q("ISRO 2014", "Consider the schema R(A, B, C, D) and the functional dependencies A → B and C → D. If the "
          "decomposition is made as R<sub>1</sub>(A, B) and R<sub>2</sub>(C, D), then which of the following is TRUE?",
          ["Preserves dependency but cannot perform lossless join", "Preserves dependency and performs lossless join",
           "Does not preserve dependency and cannot perform lossless join",
           "Does not preserve dependency but performs lossless join"],
          "(a) Preserves dependency but cannot perform lossless join",
          p("Dependency preservation: A → B lives inside R1, C → D lives inside R2. Both are kept.")
          + p("Lossless test for two pieces: the common attributes must be a key of one piece. Here R1 ∩ R2 = ∅. "
              "With nothing in common, joining them gives a cross product with spurious rows. So it is lossy.")
          + rev("d-decomp", "lossless join and dependency preservation"), level="b")
      + q("UGC NET CS Nov 2017 (Paper III)", "Consider a schema R(A, B, C, D) and following functional dependencies."
          "<br>A → B<br>B → C<br>C → D<br>D → B<br>Then decomposition of R into R1(A, B), R2(B, C) and R3(B, D) is ______",
          ["Dependency preserving and lossless join.", "Lossless join but not dependency preserving.",
           "Dependency preserving but not lossless join.", "Not dependency preserving and not lossless join."],
          "(a) Dependency preserving and lossless join.",
          p("Note the cycle B → C → D → B: B, C and D all determine each other.")
          + p("Lossless: join R2 and R3 on B. B is a key of R2 (B → C), so this step is lossless and gives (B, C, D). "
              "Join with R1 on B. B is a key of (B, C, D), so again lossless.")
          + p("Dependency preserving: A → B is in R1, B → C is in R2, D → B is in R3. The only one not inside a "
              "piece is C → D. But R2 gives C → B (since C → D → B) and R3 gives B → D. Together: C → B → D. "
              "So C → D is preserved.")
          + p("Both properties hold.")
          + note("The same question was asked again in UGC NET CS June 2023. Some answer listings for that paper mark "
                 "'lossless but not dependency preserving'. That is a slip: the C → B → D chain above shows the "
                 "dependency is preserved.")
          + rev("d-decomp", "dependency preservation"), level="i")
      + q("GATE CS 2019", "Let the set of functional dependencies F = {QR → S, R → P, S → Q} hold on a relation schema "
          "X = (PQRS). X is not in BCNF. Suppose X is decomposed into two schemas Y and Z, where Y = (PR) and "
          "Z = (QRS).<br>Consider the two statements given below.<br>I. Both Y and Z are in BCNF<br>"
          "II. Decomposition of X into Y and Z is dependency preserving and lossless<br>"
          "Which of the above statements is/are correct?",
          ["Both I and II", "I only", "II only", "Neither I nor II"], "(c) II only",
          p("Y = (P, R) with R → P. Any 2-attribute table is in BCNF. Fine.")
          + p("Z = (Q, R, S) with QR → S and S → Q. Keys of Z: QR and RS. In S → Q, S is not a super key, so Z is "
              "<b>not</b> in BCNF (it is in 3NF, since Q is prime). So statement I is false.")
          + p("Lossless: Y ∩ Z = {R}, and R → P makes R a key of Y. So lossless.")
          + p("Dependency preserving: R → P is in Y; QR → S and S → Q are in Z. All kept. Statement II is true.")
          + p("Answer: II only.")
          + rev("d-decomp", "decomposition"), level="a")
      + key("Pattern: attributes never on a right side are in every key; all-prime relations are always 3NF; "
            "a two-way split is lossless when the common attributes are a key of one side; check preservation "
            "through chains, not just FDs that sit inside one piece.", "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-dbms-index", "Indexing, B / B+ Trees and Hashing",
      plain("Two question types repeat: (1) order of a B+ tree node from block, key and pointer sizes, and (2) which "
            "index suits which query. The one idea: fill the block — n pointers × pointer size + (n − 1) keys × key "
            "size ≤ block size — and take the largest whole n.")
      + q("GATE CS 2015 (Set 3)", "Consider a B+ tree in which the search key is 12 bytes long, block size is 1024 "
          "bytes, record pointer is 10 bytes long and block pointer is 8 bytes long. The maximum number of keys that "
          "can be accommodated in each non-leaf node of the tree is ______.",
          None, "50",
          p("A non-leaf node holds keys and <b>block</b> pointers only (no record pointers). With k keys it has "
            "k + 1 child pointers.")
          + p("12k + 8(k + 1) ≤ 1024 → 20k + 8 ≤ 1024 → 20k ≤ 1016 → k ≤ 50.8.")
          + p("So at most <b>50</b> keys.")
          + p("Trap: using the record pointer (10 bytes) here is the usual mistake. Record pointers live in leaves.")
          + rev("d-btree", "B+ tree order numericals"), level="i")
      + q("UGC NET CS Nov 2021", "Suppose a B+ tree is used for indexing a database file. Consider the following "
          "information: size of the search key field = 10 bytes, block size = 1024 bytes, size of the record pointer = "
          "9 bytes, size of the block pointer = 8 bytes. Let K be the order of internal node and L be the order of "
          "leaf node of B+ tree, then (K, L) = ______.",
          ["(57, 53)", "(50, 52)", "(60, 64)", "(34, 31)"], "(a) (57, 53)",
          p("Internal node of order K: K block pointers and K − 1 keys. 8K + 10(K − 1) ≤ 1024 → 18K ≤ 1034 → "
            "K ≤ 57.4. So K = 57.")
          + p("Leaf of order L: L (key, record pointer) pairs plus one block pointer to the next leaf. "
              "L(10 + 9) + 8 ≤ 1024 → 19L ≤ 1016 → L ≤ 53.4. So L = 53.")
          + p("(K, L) = (57, 53).")
          + rev("d-btree", "B+ tree order"), level="i")
      + q("ISRO 2015", "Given a block can hold either 3 records or 10 key pointers. A database contains n records, then "
          "how many blocks do we need to hold the data file and the dense index",
          ["13n/30", "n/3", "n/10", "n/30"], "(a) 13n/30",
          p("Data file: 3 records per block → n/3 blocks.")
          + p("Dense index: one entry per record, so n entries; 10 per block → n/10 blocks.")
          + p("Total = n/3 + n/10 = 10n/30 + 3n/30 = <b>13n/30</b>.")
          + p("Trap: n/3 counts only the data, n/10 only the index. The question asks for both.")
          + rev("d-index", "dense and sparse index numericals"), level="b")
      + q("ISRO 2017 (Dec)", "Consider a table that describes the customers: Customers(custid, name, gender, rating). "
          "The rating value is an integer in the range 1 to 5 and only two values (male and female) are recorded for "
          "gender. Consider the query \"how many male customers have a rating of 5\"? The best indexing mechanism "
          "appropriate for the query is",
          ["Linear hashing", "Extendible hashing", "B+ tree", "Bit-mapped index"], "(d) Bit-mapped index",
          p("Both columns have very few distinct values: gender has 2, rating has 5. This is called low "
            "cardinality.")
          + p("A bitmap index keeps one bit-vector per value. 'Male AND rating 5' is a bitwise AND of two vectors, "
              "and the count is the number of 1-bits. No table rows are read.")
          + p("Hashing and B+ trees work best when the column has many distinct values. With only 2 or 5 values, "
              "each key points to a huge list of rows.")
          + rev("d-mlindex", "bitmap indexes"), level="b")
      + q("UGC NET CS Dec 2023", "Which of the following is/are NOT CORRECT statement?<br>(A) The first record in each "
          "block of the data file is known as actor record.<br>(B) Dense index has index entries for every search key "
          "value in the data file.<br>(C) Searching is harder in the B+ tree than B− tree as the all external nodes "
          "linked to each other.<br>(D) In extendible hashing the size of directory is just an array of 2<sup>d−1</sup>, "
          "where d is global depth.<br>Choose the correct answer from the options given below:",
          ["(A), (B) and (C) Only", "(A), (C) and (D) Only", "(A), (B) and (D) Only", "(A), (B), (C) and (D) Only"],
          "(b) (A), (C) and (D) Only",
          p("(A) is wrong: the first record of each block is the <b>anchor</b> record (block anchor), used by a "
            "sparse primary index.")
          + p("(B) is correct: that is the definition of a dense index.")
          + p("(C) is wrong: linked leaves make range search <b>easier</b> in a B+ tree, not harder.")
          + p("(D) is wrong: with global depth d the directory has <b>2<sup>d</sup></b> entries.")
          + p("So the incorrect ones are A, C and D.")
          + rev("d-dynhash", "extendible hashing"), level="i")
      + key("Pattern: non-leaf order uses block pointers only; leaf order uses (key + record pointer) plus one "
            "next-leaf pointer; dense index = one entry per record; low-cardinality columns → bitmap index.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-dbms-txn", "Transactions: Serializability, Recoverability, Locking, Timestamps and Recovery",
      plain("Schedule questions ask: is it conflict serializable (draw the precedence graph, look for a cycle), is it "
            "recoverable or cascadeless (look for dirty reads), and which protocol gives which guarantee. The one "
            "idea: two operations conflict only if they are from different transactions, touch the same item, and "
            "at least one is a write.")
      + q("GATE CS 2017 (Set 2)", "Two transactions T1 and T2 are given as<br>T1: r1(X) w1(X) r1(Y) w1(Y)<br>"
          "T2: r2(Y) w2(Y) r2(Z) w2(Z)<br>where ri(V) denotes a read operation by transaction Ti on a variable V and "
          "wi(V) denotes a write operation by transaction Ti on a variable V. The total number of conflict "
          "serializable schedules that can be formed by T1 and T2 is ______.",
          None, "54",
          p("Total interleavings of two 4-step transactions: C(8, 4) = 70.")
          + p("Only Y is shared, so the only conflicts are between T1's r1(Y), w1(Y) (its 3rd and 4th steps) and T2's "
              "r2(Y), w2(Y) (its 1st and 2nd steps).")
          + p("Order T2 → T1 is safe when both Y-steps of T2 come before r1(Y), i.e. w2(Y) is before T1's 3rd step. "
              "Count the opposite: T1's 3rd step comes before T2's 2nd step. If k of T2's steps (k = 0 or 1) come "
              "before T1's 3rd step, the count is C(2 + k, k) × (5 − k) = 1 × 5 + 3 × 4 = 17. So 70 − 17 = 53 "
              "schedules follow T2 → T1.")
          + p("Order T1 → T2 needs w1(Y) before r2(Y). w1(Y) is T1's last step and r2(Y) is T2's first, so only the "
              "serial schedule T1 T2 works: 1 schedule.")
          + p("Total = 53 + 1 = <b>54</b>. (The other 16 have both Y-orders mixed and form a cycle.)")
          + rev("d-schedcount", "counting schedules"), level="a")
      + q("UGC NET CS Nov 2017 (Paper III)", "Consider the following four schedules due to three transactions "
          "(indicated by the subscript) using read and write on a data item X, denoted by r(X) and w(X) respectively. "
          "Which one of them is conflict serializable?<br>S1: r1(X); r2(X); w1(X); r3(X); w2(X)<br>"
          "S2: r2(X); r1(X); w2(X); r3(X); w1(X)<br>S3: r3(X); r2(X); r1(X); w2(X); w1(X)<br>"
          "S4: r2(X); w2(X); r3(X); r1(X); w1(X)",
          ["S1", "S2", "S3", "S4"], "(d) S4",
          p("All steps are on X, so every read-write or write-write pair from different transactions is an edge.")
          + table(["Schedule", "Edges", "Cycle?"],
                  ["S1", "r1 before w2: T1→T2; r2 before w1: T2→T1", "Yes"],
                  ["S2", "r2 before w1: T2→T1; r1 before w2: T1→T2", "Yes"],
                  ["S3", "r2 before w1: T2→T1; r1 before w2: T1→T2", "Yes"],
                  ["S4", "T2→T3, T2→T1, T3→T1", "No"])
          + p("Only S4 is acyclic. Its serial order is T2 → T3 → T1.")
          + rev("d-precg", "precedence graphs"), level="i")
      + q("GATE CS 2016 (Set 2)", "Consider the following database schedule with two transactions, T1 and T2.<br>"
          "S = r2(X); r1(X); r2(Y); w1(X); r1(Y); w2(X); a1; a2<br>where ri(Z) denotes a read operation by transaction "
          "Ti on a variable Z, wi(Z) denotes a write operation by Ti on a variable Z and ai denotes an abort by "
          "transaction Ti. Which one of the following statements about the above schedule is TRUE?",
          ["S is non-recoverable", "S is recoverable, but has a cascading abort", "S does not have a cascading abort",
           "S is strict"], "(c) S does not have a cascading abort",
          p("Look for dirty reads (a read of a value written by another transaction that has not committed).")
          + p("T1 writes X (w1(X)) but T2 never reads X after that. T2 writes nothing that T1 reads. So there is "
              "<b>no</b> dirty read.")
          + p("No dirty read → T1's abort forces nobody else to abort → no cascading abort. (Such a schedule is also "
              "recoverable.)")
          + p("Not strict: w2(X) overwrites X while T1, which wrote X, has not yet committed or aborted.")
          + rev("d-recov", "recoverable, cascadeless and strict"), level="i")
      + q("GATE CS 2019", "Consider the following two statements about database transaction schedules:<br>"
          "I. Strict two-phase locking protocol generates conflict serializable schedules that are also recoverable."
          "<br>II. Timestamp-ordering concurrency control protocol with Thomas' Write Rule can generate view "
          "serializable schedules that are not conflict serializable.<br>Which of the above statements is/are TRUE?",
          ["I only", "II only", "Both I and II", "Neither I nor II"], "(c) Both I and II",
          p("I: any 2PL gives conflict serializability. Strict 2PL also holds write locks until commit, so nobody "
            "reads uncommitted data. That makes it recoverable (in fact cascadeless). True.")
          + p("II: Thomas' rule silently skips an outdated write. The resulting schedule may contain blind writes "
              "that are view serializable but not conflict serializable. True.")
          + rev("d-ts", "timestamp ordering and Thomas' write rule"), level="i")
      + q("GATE CS 2016 (Set 1)", "Consider the following two-phase locking protocol. Suppose a transaction T accesses "
          "(for read or write operations), a certain set of objects {O1, …, Ok}. This is done in the following "
          "manner:<br>Step 1. T acquires exclusive locks to O1, …, Ok in increasing order of their addresses.<br>"
          "Step 2. The required operations are performed.<br>Step 3. All locks are released.<br>This protocol will",
          ["guarantee serializability and deadlock-freedom", "guarantee neither serializability nor deadlock-freedom",
           "guarantee serializability but not deadlock-freedom", "guarantee deadlock-freedom but not serializability"],
          "(a) guarantee serializability and deadlock-freedom",
          p("All locks are taken before any unlock, so this is two-phase locking → serializable.")
          + p("Every transaction asks for locks in the same global order (by address). Then a cycle of waiting is "
              "impossible: nobody can hold a higher-address lock and wait for a lower one. No circular wait → no "
              "deadlock.")
          + rev("d-2plvar", "2PL variants and deadlock"), level="i")
      + q("ISRO 2017 (May)", "Which of the following concurrency control protocol ensures both conflict "
          "serializability and free from deadlock?",
          ["Time stamp ordering", "2 Phase locking", "Both (a) and (b)", "None of the above"],
          "(a) Time stamp ordering",
          p("Basic 2PL gives conflict serializability but can deadlock (T1 holds A and waits for B, T2 holds B and "
            "waits for A).")
          + p("Timestamp ordering uses no locks. A transaction that would break timestamp order is rolled back and "
              "restarted, never made to wait. No waiting → no deadlock. And it follows timestamp order → conflict "
              "serializable.")
          + note("Asked again as a two-statement question in UGC NET CS June 2023 (answer: 2PL incorrect, timestamp "
                 "ordering correct) and in IBPS SO IT Mains 2025 (memory-based).")
          + rev("d-ts", "timestamp ordering"), level="b")
      + q("UGC NET CS 2022 (8 Oct)", "Consider the following statements:<br>Statement I: Conservative 2 PL is a "
          "deadlock-free protocol.<br>Statement II: Thomas's write rule enforces conflict serializability.<br>"
          "Statement III: Timestamp ordering protocol ensures serializability based on the order of transaction "
          "timestamps.<br>Which of the following is correct?",
          ["Statement I, Statement II true and Statement III false",
           "Statement I, Statement III true and Statement II false",
           "Statement I, Statement II false and Statement III true",
           "Statement I, Statement II and Statement III true"],
          "(b) Statement I, Statement III true and Statement II false",
          p("I: conservative 2PL locks everything it needs before it starts. It never waits while holding a lock, "
            "so no deadlock. True.")
          + p("II: Thomas' rule <b>relaxes</b> the timestamp rule by ignoring obsolete writes. It allows view "
              "serializable schedules that are not conflict serializable. False.")
          + p("III: the equivalent serial order is the timestamp order. True.")
          + rev("d-2plvar", "conservative 2PL"), level="i")
      + q("ISRO 2015", "Consider the following log sequence of two transactions on a bank account, with initial "
          "balance 12000, that transfer 2000 to a mortgage payment and, then apply a 5% interest<br>(i) T1 start<br>"
          "(ii) T1 B old = 12000 new = 10000<br>(iii) T1 M old = 0 new = 2000<br>(iv) T1 commit<br>(v) T2 start<br>"
          "(vi) T2 B old = 10000 new = 10500<br>(vii) T2 commit<br>Suppose the database system crashed just before "
          "log record 7 is written. When the system is restarted, which one statement is true of the recovery "
          "procedure?",
          ["We must redo log record 6 to set B to 10500",
           "We must undo log record 6 to set B to 10000 and then redo log records 2 and 3",
           "We need not redo log records 2 and 3 because transaction T1 has committed",
           "We can apply redo and undo operations in arbitrary order because they are idempotent"],
          "(b) We must undo log record 6 to set B to 10000 and then redo log records 2 and 3",
          p("At the crash, T1's commit (record 4) is in the log, but T2's commit (record 7) is not.")
          + p("T1 committed → <b>redo</b> its changes (records 2 and 3), because they may not have reached the disk.")
          + p("T2 did not commit → <b>undo</b> its change (record 6): put B back to the old value 10000.")
          + p("(a) redoes an uncommitted transaction. (c) gets it backwards: committed work is exactly what we redo. "
              "(d) is wrong: each single step is idempotent, but undo and redo of the same item must still be done in "
              "the right order.")
          + rev("d-wal", "undo/redo logging"), level="i")
      + key("Pattern: precedence graph acyclic ⇔ conflict serializable; no dirty read ⇒ cascadeless; 2PL ⇒ "
            "serializable but deadlock-prone (unless conservative or ordered locking); timestamp ordering ⇒ "
            "serializable and deadlock-free; after a crash, redo committed and undo uncommitted.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-dbms-dw", "Data Warehousing and Data Mining",
      plain("IBPS SO IT and UGC NET ask one or two direct questions here every year. The one idea: a warehouse has a "
            "central <b>fact</b> table (numbers) surrounded by <b>dimension</b> tables (who, what, where, when); "
            "star = dimensions not normalised, snowflake = dimensions normalised, constellation = several fact "
            "tables sharing dimensions.")
      + q("ISRO 2017 (Dec)", "Which of the following related to snowflake schema is true?",
          ["Each dimension is represented by a single dimensional table", "Maintenance efforts are less",
           "Dimension tables are normalised", "It is not an extension of star schema"],
          "(c) Dimension tables are normalised",
          p("A snowflake schema starts from a star schema and splits each dimension into several normalised tables "
            "(for example City → State → Country).")
          + p("So (a) describes a star schema, (d) is false (it is an extension of star), and (b) is false: more "
              "tables mean more joins and more upkeep.")
          + rev("d-dimmodel", "star, snowflake and constellation"), level="b")
      + q("UGC NET CS Dec 2018", "Data Scrubbing is",
          ["A process to upgrade the quality of data after it is moved into a data warehouse",
           "A process to upgrade the quality of data before it is moved into a data warehouse",
           "A process to lead the data in the warehouse and to create the necessary indexes",
           "A process to reject data from the data warehouse and to create necessary indexes"],
          "(b) A process to upgrade the quality of data before it is moved into a data warehouse",
          p("Scrubbing (cleaning) fixes errors, fills gaps and removes duplicates. It happens in the ETL stage, "
            "<b>before</b> loading, so that bad data never enters the warehouse.")
          + p("Option (c) describes the load step, not scrubbing.")
          + rev("d-dw", "ETL"), level="b")
      + q("UGC NET CS June 2023", "Consider the following statements<br>A. C-Fuzzy means clustering is a supervised "
          "method of learning<br>B. PCA is used for dimension reduction<br>C. Apriori is not a supervised technique<br>"
          "D. When a machine learning model becomes so specially tuned to its exact input data that it fails to "
          "generalize to other similar data it is called underfitting<br>Choose the correct answer from the options "
          "given below:",
          ["A and B", "B and C", "C and D", "D and A"], "(b) B and C",
          p("A is false: fuzzy c-means is clustering, which needs no labels, so it is <b>unsupervised</b>.")
          + p("B is true: PCA (principal component analysis) reduces the number of dimensions.")
          + p("C is true: Apriori finds frequent itemsets and association rules from data without labels.")
          + p("D is false: fitting the training data too closely is <b>overfitting</b>. Underfitting is the opposite.")
          + rev("d-assoc", "association rules and Apriori"), level="b")
      + q("IBPS SO IT Mains 2024 (memory-based)", "Which OLAP operation is used to extract a smaller subset of data "
          "from a multidimensional data cube by selecting specific dimension values?",
          ["Drill-up", "Roll-up", "Slice", "Pivot", "Drill-through"], "(c) Slice",
          p("Slice fixes one dimension to a single value (for example Year = 2024) and returns the sub-cube.")
          + p("Dice is the same idea on two or more dimensions. Roll-up (drill-up) summarises to a higher level. "
              "Pivot only rotates the view. Drill-through goes down to the source rows.")
          + rev("d-olap", "OLAP operations"), level="b")
      + q("IBPS SO IT Mains 2024 (memory-based)", "Which data warehouse schema is designed such that multiple fact "
          "tables share common dimension tables?",
          ["Star Schema", "Snowflake Schema", "Hierarchical Schema", "Fact Constellation Schema", "Relational Schema"],
          "(d) Fact Constellation Schema",
          p("Star and snowflake have <b>one</b> fact table. When several fact tables (say Sales and Shipping) share "
            "dimensions such as Time and Product, it is a fact constellation, also called a galaxy schema.")
          + rev("d-dimmodel", "fact constellation"), level="b")
      + key("Pattern: star vs snowflake vs constellation, OLAP verbs (roll-up, drill-down, slice, dice, pivot), "
            "ETL steps (scrubbing happens before loading), and which mining tasks are supervised.",
            "What these PYQs test")),
]
