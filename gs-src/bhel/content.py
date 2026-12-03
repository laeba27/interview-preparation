from h import S, key, trap, note, h, p, ul, table

HI = '<span class="pill hard">High</span>'
MED = '<span class="pill medium">Medium</span>'
LOW = '<span class="pill easy">Low</span>'

EXAM = [
S("bh-facts", "Key Facts from the Notice", (
table(["Item", "Detail"],
  ["IT/CS posts", "<b>10</b>: UR 4, EWS 1, OBC 3, SC 1, ST 1 (200 Engineer/Executive Trainee posts in all)"],
  ["Posting", "Delhi"],
  ["Qualification", "Full-time B.E./B.Tech (or 5-year integrated / dual degree) in IT, CS, Software Engg, AI &amp; ML, AI &amp; Data Science or an allied branch with IT/CS as the main subject. Final-year students can apply"],
  ["Minimum marks", "None stated for Engineer Trainees"],
  ["Upper age (on 1 Nov 2026)", "27 years: born on or after 1 Nov 1999. 29 with a 2-year full-time PG in engineering or MBA. OBC +3, SC/ST +5"],
  ["Application", "careers.bhel.in, 25 Nov – <b>28 Dec 2026, 11:45 PM</b>. Fee ₹1,072 (UR/EWS/OBC), ₹472 (SC/ST/PwD/Ex-SM). Up to 5 exam-centre choices"],
  ["Exam (CBE)", "<b>27 January 2027</b> (tentative). Hindi or English, except the English section"],
  ["Selection", "CBE → interview (1:5, by discipline and category) → final merit = <b>75% CBE + 25% interview</b>"],
  ["Qualifying marks in CBE", "40% UR/EWS, 30% OBC/SC/ST (PwD: 30% / 22.5%)"],
  ["Pay", "Training year: basic ₹50,000 (scale ₹50,000–1,60,000). After training: basic ₹60,000 (₹60,000–1,80,000). CTC about ₹12 lakh a year"],
  ["Bond", "3 years after training, ₹5 lakh if you leave early"],
  ["Transfer", "No transfer request for the first 10 years"],
  ["If you work in a govt body or PSU", "Apply through proper channel or bring an NOC to the interview (private employers: not needed)"])
+ key("Only 10 IT/CS seats and 4 UR seats. About 20 UR candidates get an interview. Clearing 40% is not enough; you need a rank in the top few, so the technical section decides your selection.")
)),

S("bh-pattern", "Exam Pattern", (
p("The notice does not print the pattern. This is the pattern of the previous Engineer Trainee CBE (Advt. 03/2025), which coaching sites report for this cycle too. Check it again when the admit card is out.")
+ table(["Section", "Questions", "Marks", "Share of paper"],
  ["Technical (IT/CS)", "120", "120", "50%"],
  ["Reasoning", "50", "50", "21%"],
  ["General English", "50", "50", "21%"],
  ["General Knowledge", "20", "20", "8%"],
  ["<b>Total</b>", "<b>240</b>", "<b>240</b>", "150 minutes"])
+ table(["Rule", "Detail"],
  ["Marking", "+1 for a right answer, −0.25 for a wrong one, 0 if left"],
  ["Time per question", "About 37 seconds on average"],
  ["Merit score", "CBE marks are counted out of 100 for merit"])
+ trap("With 4 options and −0.25, a guess is worth it if you can cut even one option. Leave a question only when you cannot rule out anything.")
)),

S("bh-level", "Level of the Paper", (
table(["Section", "Level", "Closest exam to practise from"],
  ["Technical", "Easy to moderate. One-line concept and fact questions, short numericals; no time for long GATE-style sums", "UGC NET Computer Science (Paper 2) and easy GATE CS questions"],
  ["Reasoning", "Moderate. Verbal and non-verbal", "SSC CGL Tier 1, bank PO prelims"],
  ["General English", "Moderate. Grammar, vocabulary, reading comprehension", "SSC CGL Tier 1"],
  ["General Knowledge", "Easy to moderate. Static GK, current affairs, BHEL and power sector", "SSC GK + last 6–8 months of current affairs"])
+ note("BHEL has not published IT/CS cut-offs. For the previous cycle, coaching sites reported Mechanical UR at about 50 out of 100. With only 4 UR seats in IT/CS, aim for <b>60+ out of 100</b> (about 145+ out of 240).")
)),
]

SYL = [
S("bh-tech", "Technical Syllabus (IT/CS)", (
p("These topics are from BHEL's IT/CS syllabus for the previous cycle (Advt. 03/2025). The 2026 notice does not print a syllabus.")
+ table(["Subject", "Topics", "Priority"],
  ["Database &amp; Information Systems", "ER model, relational model, SQL, normalisation (1NF–BCNF), indexing, query optimisation, transactions, concurrency, recovery, data warehousing and mining", HI],
  ["Operating Systems", "Processes and threads, CPU scheduling, synchronisation (semaphores), deadlocks, memory management, paging, virtual memory, file systems", HI],
  ["Computer Networks", "OSI and TCP/IP, transmission media, data link layer, MAC (CSMA/CD), routing, congestion control, IP addressing and subnetting, TCP and UDP, application protocols", HI],
  ["Data Structures &amp; Algorithms", "Arrays, linked lists, stacks, queues, trees, BST, heaps, hashing, graphs; sorting and searching; BFS, DFS, shortest paths, MST; complexity; greedy, divide and conquer, DP; P and NP", HI],
  ["Computer Programming", "C data types, arrays, control statements, recursion, pointers; OOP concepts; type systems, programming paradigms, lambda calculus basics", HI],
  ["Software Engineering", "SDLC models, project management, estimation (COCOMO, function points), quality, requirements, design, testing (black box, white box, levels)", MED],
  ["Cryptography &amp; Network Security", "Threats, authentication, RC4, DES, AES, RSA, elliptic curve, Diffie-Hellman, hash functions, digital signatures, PKI", MED],
  ["Computer Architecture", "Instruction formats, addressing modes, 8085/x86 basics, microprogramming, ALU, memory hierarchy and cache, pipelining, I/O, interrupts, buses", MED],
  ["AI &amp; Machine Learning", "Search (BFS, DFS, A*), knowledge representation, neural networks, fuzzy sets, supervised and unsupervised learning, Bayesian learning, HMM, SVM, genetic algorithms", MED],
  ["Computer Graphics", "Scan conversion (DDA, Bresenham), filling, clipping, transformations, projections, 3D viewing, Z-buffer", LOW])
+ note("Also revise digital logic (number systems, gates, K-maps, flip-flops) and discrete maths (sets, relations, logic, graphs). Coaching lists include them, and questions on them are quick marks.")
)),

S("bh-general", "Reasoning, English and GK Syllabus", (
table(["Section", "Topics", "Priority"],
  ["Reasoning", "Coding-decoding, blood relations, direction, series (number, letter), analogy, classification, syllogism, seating arrangement, puzzles, inequalities, statement and conclusion, non-verbal (mirror, water image, figure series, paper folding, embedded figures)", HI],
  ["General English", "Error spotting, sentence improvement, fill in the blanks, synonyms and antonyms, idioms, one-word substitution, spelling, active and passive, direct and indirect speech, para jumbles, cloze test, reading comprehension", HI],
  ["General Knowledge", "Static GK, Indian polity, history, geography, economy, science basics, current affairs (last 6–8 months), awards, sports, books, BHEL and the power sector", MED])
+ key("For BHEL facts, read the About Us page on bhel.com once: founded 1964, HQ New Delhi, Maharatna PSU under the Ministry of Heavy Industries, product lines, and recent big orders.")
)),
]

PREP = [
S("bh-sources", "What to Study From", (
table(["Section", "Learn from", "Practise from"],
  ["Technical", "Gate Smashers or Knowledge Gate videos for quick theory. For reference only: Korth (DBMS), Galvin (OS), Forouzan (CN), Pressman (SE), Stallings (Security), Morris Mano (COA)", "<b>UGC NET CS Paper 2 previous papers</b> (same topic list, same MCQ style), GATE CS previous papers (GATE Overflow, free), BHEL / PSU IT mock tests"],
  ["Reasoning", "R. S. Aggarwal, <i>A Modern Approach to Verbal &amp; Non-Verbal Reasoning</i> (only the topics above)", "SSC CGL Tier 1 previous papers (chapter-wise), sectional tests"],
  ["General English", "S. P. Bakshi, <i>Objective General English</i>", "SSC CGL Tier 1 English previous papers, one RC a day"],
  ["General Knowledge", "<a href=\"../notes/static-gk-250.html\">Static GK — 250</a> and the GS notes on this site", "Monthly current affairs PDFs (June 2026 onwards), weekly quizzes"],
  ["Full mocks", "—", "One BHEL ET or PSU CS full-mock series (240 questions, 150 minutes)"])
+ trap("Do not read textbooks cover to cover. There are about 9 weeks left; use the books only to clear a doubt, and spend the rest of the time on MCQs.")
)),

S("bh-day", "Daily Routine — Office Days", (
p("Office 9:30 AM – 7:00 PM. At the office: videos and online MCQs on the computer. At home: practice by hand. About 5 hours a day.")
+ h("At the office")
+ table(["When", "Do", "Time"],
  ["First free slot (morning)", "Technical video: today's topic from the calendar below, at 1.5× speed. Write key points in a notebook", "45–60 min"],
  ["Lunch break", "GK: 15 items from the Static GK page, or one day of current affairs", "20 min"],
  ["Second free slot (afternoon)", "Technical video: finish today's topic", "45 min"],
  ["Before leaving", "30 online MCQs on today's topic (UGC NET CS / GATE previous papers). Mark the wrong ones", "30 min"])
+ h("At home (by hand)")
+ table(["Time", "Do", "Time taken"],
  ["8:15 – 9:15 PM", "Technical by hand: the numericals of today's topic (see the last column of the calendar), then redo the MCQs you got wrong. Make a half-page note", "60 min"],
  ["9:15 – 10:00 PM", "Reasoning: 25 questions of this week's topic, timed", "45 min"],
  ["10:00 – 10:30 PM", "English: 20 questions of this week's topic + 10 new words", "30 min"],
  ["10:30 – 10:40 PM", "Write tomorrow's topic on a sticky note. Stop", "10 min"])
)),

S("bh-weekend", "Daily Routine — Saturday and Sunday", (
table(["Time", "Saturday", "Sunday"],
  ["8:00 – 10:00 AM", "Technical videos: the calendar topics for the day", "Technical videos: the calendar topics for the day"],
  ["10:15 AM – 12:15 PM", "Technical by hand: numericals + 50 previous-year MCQs", "Technical by hand: numericals + 50 previous-year MCQs"],
  ["12:15 – 1:30 PM", "Lunch and rest", "Lunch and rest"],
  ["1:30 – 3:00 PM", "Reasoning: learn the new topic of the week + 30 questions", "Reasoning: 40 mixed questions from all topics done so far"],
  ["3:15 – 4:30 PM", "English: new grammar topic + one reading comprehension", "English: 2 reading comprehensions + cloze test"],
  ["5:00 – 6:00 PM", "GK: static GK", "GK: current affairs of the week"],
  ["6:00 – 7:00 PM", "Backlog: anything missed during the week", "Test: 50 technical questions in 35 minutes on the finished subject, then check mistakes"])
+ note("About 25 hours on weekdays and 16 on the weekend. If a weekday is lost to office work, move it to the Saturday 6–7 PM backlog slot. Do not shift the calendar.")
)),

S("bh-calendar", "Topic Calendar — Syllabus Done by 31 December", (
table(["Dates", "Technical (office videos + online MCQs)", "Technical by hand (home)", "Reasoning", "English"],
  ["27 Nov – 1 Dec", "<b>DBMS</b>: ER model, keys, relational algebra, SQL, functional dependency, normalisation, indexing (B/B+ tree), transactions, concurrency, recovery", "Write SQL queries, find candidate keys, attribute closure, normal form checks, conflict serializability", "Coding-decoding, number and letter series", "Error spotting: subject-verb, tenses"],
  ["2 – 7 Dec", "<b>Operating Systems</b>: processes, threads, CPU scheduling, synchronisation, semaphores, deadlock, memory, paging, virtual memory, file systems, disk scheduling", "Gantt charts (FCFS, SJF, RR), page replacement (FIFO, LRU, Optimal), Banker's algorithm, paging address sums, disk scheduling", "Analogy, classification, alphabet test", "Articles, prepositions, fill in the blanks"],
  ["8 – 13 Dec", "<b>Computer Networks</b>: OSI and TCP/IP, media, framing, error control, flow control, MAC, IP addressing, routing, TCP, UDP, congestion, DNS, HTTP, email", "Subnetting and CIDR, CRC and Hamming code, sliding window efficiency, header fields", "Blood relations, direction, order and ranking", "Synonyms, antonyms, idioms"],
  ["14 – 20 Dec", "<b>Data Structures &amp; Algorithms + Programming</b>: arrays, lists, stacks, queues, trees, heaps, hashing, graphs, sorting, searching, complexity, greedy, DP; C pointers, recursion, OOP", "Trace sorts and traversals, BST and heap operations, Dijkstra, Prim, Kruskal, recurrences and Big-O, C output questions", "Syllogism, inequalities, statement and conclusion", "Sentence improvement, active and passive voice"],
  ["21 – 24 Dec", "<b>Computer Architecture + Digital Logic</b>: number systems, gates, K-maps, flip-flops, instruction formats, addressing modes, cache, pipelining, I/O, interrupts", "Number conversions, K-maps, cache mapping sums, pipeline speed-up", "Seating arrangement (linear and circular)", "Direct and indirect speech, one-word substitution"],
  ["25 – 27 Dec", "<b>Software Engineering + Security</b>: SDLC models, COCOMO, function points, testing; threats, DES, AES, RSA, Diffie-Hellman, hashing, digital signatures, PKI", "COCOMO and cyclomatic complexity sums, small RSA and Diffie-Hellman sums", "Puzzles", "Para jumbles, cloze test"],
  ["28 – 30 Dec", "<b>AI &amp; ML, Graphics, Discrete Maths</b> (main topics only): search, A*, minimax, neural networks, Bayes, SVM; DDA, Bresenham, clipping, transformations; sets, relations, logic, graphs", "A* and minimax traces, DDA and Bresenham steps, truth tables", "Non-verbal: mirror and water image, paper folding, figure series, dice", "One reading comprehension a day"],
  ["31 Dec", "First full mock: 240 questions in 150 minutes", "Check every wrong answer and list the weak topics for January", "—", "—"])
+ trap("<b>Apply on careers.bhel.in before 28 December</b>, ideally this weekend. Keep a scan of your photo, signature, mark sheets and category certificate ready.")
+ key("DBMS, SQL, data structures and programming are part of your daily work, so those weeks can move faster. Use any spare day for Operating Systems and Networks, where most marks are.")
)),

S("bh-jan", "January — Mocks and Revision", (
table(["Dates", "Do"],
  ["1 – 10 Jan", "Revise DBMS, OS, Networks and DSA from your notes. A full mock every 2 days. Daily reasoning and English sets"],
  ["11 – 20 Jan", "A full mock every 2 days. Re-learn only the topics where mocks lose marks. Current affairs revision"],
  ["21 – 26 Jan", "2 full mocks, read your one-page notes and GK. No new topics. Rest on 26 Jan"])
+ key("Target: about 10 full mocks before 27 January, and 60+ out of 100 in the last 3.")
)),

S("bh-strategy", "In the Exam Hall", (
table(["Order", "Section", "Time", "Target"],
  ["1", "General Knowledge", "5 min", "Answer what you know; do not think long"],
  ["2", "Technical", "65 min", "90+ attempts, 75+ correct"],
  ["3", "General English", "30 min", "40+ correct"],
  ["4", "Reasoning", "40 min", "Skip long puzzles first; 35+ correct"],
  ["—", "Review marked questions", "10 min", "Guess where you can cut one option"])
+ note("If the exam has a timer for each section, follow that instead. Write the order and times on your rough sheet before you start.")
)),
]

PARTS = [
    ("The Exam", "The Exam", EXAM),
    ("Syllabus", "Syllabus", SYL),
    ("Preparation", "Preparation", PREP),
]
