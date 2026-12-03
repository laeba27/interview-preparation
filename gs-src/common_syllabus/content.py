from h import S, plain, key, trap, note, h, p, ul, table

HI = '<span class="pill hard">High</span>'
MED = '<span class="pill medium">Medium</span>'
LOW = '<span class="pill easy">Low</span>'

HEAD = ["Topic", "What to study", "Priority", "Asked in"]


def rows(*items):
    return table(HEAD, *items)


# ---------------------------------------------------------------- start here
START = [
S("cs-read", "How to Read This Page", (
plain("Every table below has four columns: the <b>topic</b>, <b>what to study</b> in it, its <b>priority</b>, and the exams that <b>ask</b> it. "
      "Start with the High topics, which come up in almost every exam. In the 'Asked in' column, an exam in <b>bold</b> asks this topic the most.")
+ table(["Priority", "Meaning"],
  [HI, "Asked in most exams, every year, often several questions. Do these first."],
  [MED, "Asked regularly but fewer questions, or only in some exams."],
  [LOW, "Occasional. Do last, after the High and Medium topics are strong."])
+ h("Exam short names used in the tables")
+ table(["Short name", "Exams"],
  ["<b>Bank</b>", "SBI PO, SBI Clerk, IBPS PO, IBPS Clerk, IBPS RRB (Officer and Assistant)"],
  ["<b>RBI</b>", "RBI Grade B, RBI Assistant"],
  ["<b>SEBI</b> / <b>NABARD</b>", "SEBI Grade A, NABARD Grade A (PFRDA Grade A is close to SEBI)"],
  ["<b>Insurance</b>", "LIC, NIACL, UIIC, NICL Administrative Officer"],
  ["<b>IT</b>", "IBPS SO IT Officer, SBI SO (Systems), RCF Management Trainee (IT)"],
  ["<b>SSC</b>", "CGL, CHSL, CPO, MTS, GD Constable, Selection Posts"],
  ["<b>Railways</b>", "RRB NTPC, Group D, ALP, JE (non-technical part)"],
  ["<b>UPSC</b>", "Civil Services Prelims (GS + CSAT), EPFO"],
  ["<b>Defence</b>", "CDS, AFCAT"],
  ["<b>CAT</b>", "MBA entrance (VARC, DILR, QA)"],
  ["<b>GATE</b>", "GATE CS / DA and PSU jobs through GATE"],
  ["<b>ICAR</b>", "ICAR / ASRB posts and IBPS Agriculture Field Officer"])
)),

S("cs-map", "Which Subjects Each Exam Has", (
table(["Exam", "Subjects in the paper"],
  ["Bank PO (SBI / IBPS)", "Prelims: English, Quant, Reasoning. Mains: Reasoning &amp; Computer, Data Analysis, General / Banking / Economy Awareness, English, Descriptive. Then interview"],
  ["Bank Clerk", "Prelims: English, Quant, Reasoning. Mains: General / Financial Awareness, English, Reasoning &amp; Computer, Quant"],
  ["RBI Grade B", "Phase I: General Awareness, Reasoning, English, Quant. Phase II: Economic &amp; Social Issues, English writing, Finance &amp; Management. Then interview"],
  ["SEBI Grade A", "Phase I: General Awareness, English, Quant, Reasoning + Commerce, Accounts, Management, Finance, Costing, Companies Act, Economics. Phase II: English writing + the same specialist paper"],
  ["NABARD Grade A", "Phase I: Reasoning, Quant, English, Computer, General Awareness, Economic &amp; Social Issues, Agriculture &amp; Rural Development. Phase II: English writing, ESI and ARD"],
  ["Insurance AO", "Prelims: English, Quant, Reasoning. Mains: Reasoning, General / Insurance Awareness, English, Quant, Descriptive. Then interview"],
  ["IT Officer", "English, Reasoning, Quant (prelims or aptitude part) + IT Professional Knowledge"],
  ["SSC CGL / CHSL / CPO / MTS", "Reasoning, General Awareness, Quant, English (CGL Tier 2 adds Computer Knowledge)"],
  ["Railways (RRB)", "Maths, Reasoning, General Awareness, General Science. <b>No English</b>"],
  ["UPSC Prelims", "GS Paper I (history, geography, polity, economy, environment, science, current affairs) + CSAT (comprehension, reasoning, basic maths; qualifying)"],
  ["CDS / AFCAT", "English, General Knowledge, Elementary Maths (AFCAT adds reasoning and military aptitude)"],
  ["CAT", "Verbal Ability &amp; Reading Comprehension, Data Interpretation &amp; Logical Reasoning, Quantitative Ability"],
  ["GATE CS / DA", "General Aptitude (15 marks) + the core subject"],
  ["ICAR / ASRB", "Assistant and Technician: General Awareness, Reasoning, Quant, English. ASRB NET / ARS / SMS: your agriculture discipline subject"])
+ note("Not covered here: engineering branch papers (RRB JE, SSC JE), typing and shorthand skills, UPSC Mains optional subjects. See the individual syllabus pages for those.")
)),
]

# ---------------------------------------------------------------- common core
CORE = [
S("cs-quant", "Quantitative Aptitude", rows(
  ["Simplification &amp; approximation", "BODMAS, squares to 50, cubes to 25, surds and powers, approximate calculation", HI, "<b>Bank</b>, RBI, Insurance, SSC, Railways"],
  ["Number system", "Types of numbers, divisibility, HCF and LCM, remainders, unit digit, factors", HI, "<b>SSC</b>, Railways, <b>CAT</b>, Defence, UPSC CSAT, Bank"],
  ["Percentage", "Percentage change, successive change, population and expenditure problems", HI, "All"],
  ["Ratio, proportion &amp; partnership", "Ratios, variation, dividing amounts, profit share by capital × time", HI, "All"],
  ["Average &amp; ages", "Simple and weighted average, adding or removing members, age equations", MED, "All"],
  ["Profit, loss &amp; discount", "Cost, selling and marked price, successive discount, false weights", HI, "All"],
  ["Simple &amp; compound interest", "SI, CI (yearly, half-yearly), difference between SI and CI, instalments", HI, "<b>Bank</b>, SSC, Railways, Defence, CAT"],
  ["Mixture &amp; alligation", "Alligation rule, replacement, mixing three quantities", MED, "Bank, Insurance, CAT, SSC"],
  ["Time &amp; work, pipes &amp; cisterns", "Work rate, efficiency, wages, leaks", HI, "All"],
  ["Time, speed &amp; distance", "Relative speed, trains, boats and streams, races, circular tracks", HI, "All"],
  ["Number series", "Missing number, wrong number, two-step patterns", HI, "<b>Bank</b>, RBI, Insurance"],
  ["Quadratic equations", "Solving two equations and comparing x and y", HI, "<b>Bank</b> prelims, RBI Assistant, Insurance"],
  ["Data interpretation", "Tables, bar, line and pie charts, caselets, missing-data DI, mixed graphs", HI, "<b>Bank</b> mains, <b>RBI</b>, SEBI, NABARD, Insurance, CAT, SSC CGL, UPSC CSAT"],
  ["Data sufficiency &amp; quantity comparison", "Is the data enough? Compare quantity I and II", MED, "Bank mains, RBI, CAT"],
  ["Permutation, combination &amp; probability", "Arrangements, selections, basic probability", MED, "Bank mains, RBI, <b>CAT</b>, SSC"],
  ["Mensuration", "Area and perimeter of 2D shapes; volume and surface of cube, cylinder, cone, sphere", HI, "<b>SSC</b>, Railways, Defence, Bank mains, CAT"],
  ["Algebra", "Identities, linear and quadratic equations, inequalities, logarithms, progressions (AP, GP), functions", HI, "<b>SSC CGL</b>, <b>CAT</b>, Defence"],
  ["Geometry", "Lines and angles, triangles (similarity, centres), circles, polygons", HI, "<b>SSC CGL</b>, <b>CAT</b>, Defence"],
  ["Trigonometry, heights &amp; distances", "Ratios, identities, standard angles, maximum and minimum values", HI, "<b>SSC CGL</b>, Defence, Railways"],
  ["Coordinate geometry", "Distance, section formula, slope, equation of a line", MED, "SSC CGL, CAT, Defence"],
  ["Statistics", "Mean, median, mode, standard deviation, simple graphs", MED, "SSC CGL, Defence, Railways"],
  ["Set theory &amp; Venn problems", "Union, intersection, two- and three-set counting", LOW, "CAT, Defence"],
)),

S("cs-reason", "Reasoning", rows(
  ["Puzzles &amp; seating arrangement", "Linear, circular, square, floor, box, month and day scheduling, comparison puzzles", HI, "<b>Bank</b>, <b>RBI</b>, SEBI, NABARD, Insurance, IT"],
  ["Syllogism", "All / some / no statements, possibility cases, only-a-few type", HI, "<b>Bank</b>, RBI, Insurance, SSC, Railways"],
  ["Inequality", "Direct and coded inequalities (>, ≥, =)", HI, "<b>Bank</b> prelims, Insurance"],
  ["Blood relations", "Family trees, coded relations", HI, "Bank, SSC, Railways, RBI"],
  ["Direction &amp; distance", "Turns, shadows, final position and distance", MED, "Bank, SSC, Railways, Defence"],
  ["Coding-decoding", "Letter and number coding, new-pattern sentence coding", HI, "Bank, <b>SSC</b>, Railways"],
  ["Order, ranking &amp; alphanumeric series", "Positions in a row, letter/number/symbol series", MED, "Bank, SSC, Railways"],
  ["Input–output", "Machine rearrangement step by step", MED, "Bank mains"],
  ["Data sufficiency (reasoning)", "Which statements are enough to answer", MED, "Bank mains, RBI"],
  ["Critical reasoning", "Statement and assumption, conclusion, course of action, argument strength, cause and effect, inference", HI, "<b>Bank</b> mains, <b>RBI</b>, SEBI, NABARD, UPSC CSAT"],
  ["Analogy, classification &amp; series", "Word, number, letter and figure analogies, odd one out", HI, "<b>SSC</b>, <b>Railways</b>, Defence"],
  ["Non-verbal reasoning", "Mirror and water images, paper folding and cutting, embedded figures, figure counting, pattern completion", HI, "<b>SSC</b>, <b>Railways</b>, Defence (AFCAT)"],
  ["Venn diagrams", "Relating groups with circles", MED, "SSC, Railways"],
  ["Clock, calendar, dice &amp; cube", "Angles between hands, day of the week, opposite faces, cut cubes", MED, "SSC, Railways, Defence, Bank"],
  ["Mathematical operations", "Symbol substitution, balancing equations", MED, "SSC, Railways"],
  ["DILR sets", "Games and tournaments, routes and networks, arrangements with data, Venn sets, quant-based logic", HI, "<b>CAT</b>"],
)),

S("cs-english", "English", rows(
  ["Grammar basics", "Tenses, subject–verb agreement, articles, prepositions, modals, conjunctions — the base for every English question", HI, "All with English"],
  ["Reading comprehension", "Passages on economy, science, society; main idea, inference, tone, vocabulary in context", HI, "<b>CAT</b>, <b>Bank</b>, RBI, SEBI, NABARD, Insurance, SSC, Defence, UPSC CSAT"],
  ["Cloze test &amp; fillers", "Single and double fillers, passage with blanks", HI, "Bank, Insurance, SSC, Defence"],
  ["Error spotting &amp; sentence improvement", "Find the wrong part, choose the better phrase", HI, "Bank, <b>SSC</b>, Defence, Insurance"],
  ["Para jumbles", "Arrange sentences into a paragraph", HI, "Bank, SSC, <b>CAT</b>, Defence"],
  ["Vocabulary", "Synonyms, antonyms, one-word substitution, idioms and phrases, spelling", HI, "<b>SSC</b>, <b>Defence</b>, Bank (less)"],
  ["New-pattern questions", "Word swap, word usage, phrase replacement, sentence connectors", MED, "Bank mains, RBI"],
  ["Para summary, odd sentence, para completion", "Pick the summary, find the sentence that does not fit", HI, "<b>CAT</b>, Bank mains"],
  ["Voice &amp; narration", "Active–passive, direct–indirect speech", MED, "SSC, Defence"],
  ["Descriptive writing", "Essay, letter, précis, report (see the Descriptive table below)", MED, "Bank PO, RBI, SEBI, NABARD, Insurance"],
)),

S("cs-ga", "General Awareness &amp; Current Affairs", rows(
  ["Current affairs (last 6–12 months)", "National and international news, appointments, awards, sports, summits, defence exercises, reports and rankings", HI, "All except CAT and GATE"],
  ["Banking &amp; financial awareness", "RBI and monetary policy, banking terms, regulators, payment systems, financial institutions, recent RBI rules", HI, "<b>Bank</b>, <b>RBI</b>, SEBI, NABARD, Insurance"],
  ["Government schemes &amp; Budget", "Major schemes with year and amounts, Union Budget and Economic Survey highlights", HI, "Bank, RBI, NABARD, SSC, UPSC, ICAR"],
  ["Insurance awareness", "IRDAI, types of insurance, insurance terms, government insurance schemes", MED, "<b>Insurance</b>, Bank"],
  ["Static GK", "Capitals and currencies, headquarters of organisations, books and authors, important days, national parks, dances, firsts in India", HI, "<b>SSC</b>, <b>Railways</b>, Bank, Defence"],
  ["Sports &amp; awards", "Trophies, venues, Nobel, Bharat Ratna, Padma, Booker, sports awards", MED, "SSC, Railways, Bank"],
)),
]

# ---------------------------------------------------------------- general studies
GS = [
S("cs-gs", "General Studies (Static)", rows(
  ['<a href="../notes/indian-history.html">Indian history</a>', "Ancient, medieval, modern, freedom struggle, important personalities", HI, "<b>SSC</b>, <b>UPSC</b>, Railways, Defence, ICAR"],
  ["Art &amp; culture", "Architecture, painting, music, dance, festivals, religions", MED, "<b>UPSC</b>, SSC"],
  ['<a href="../notes/indian-geography.html">Geography</a>', "Physical, Indian and world geography, rivers, climate, soils, agriculture, minerals", HI, "<b>UPSC</b>, SSC, Railways, Defence, ICAR"],
  ['<a href="../notes/indian-polity.html">Polity</a>', "Constitution, rights and duties, President, Parliament, courts, Election Commission, amendments", HI, "<b>UPSC</b>, <b>SSC</b>, Railways, Defence, ICAR"],
  ['<a href="../notes/indian-economy.html">Economy</a>', "GDP, inflation, banking, RBI, Budget, taxation, poverty, schemes", HI, "<b>UPSC</b>, <b>RBI</b>, SSC, Bank, NABARD, ICAR"],
  ["General science", "Physics (motion, light, sound, electricity), chemistry (elements, acids, everyday chemistry), biology (human body, diseases, nutrition, plants)", HI, "<b>Railways</b>, <b>SSC</b>, Defence, UPSC"],
  ["Environment &amp; ecology", "Ecosystems, biodiversity, climate change, pollution, protected areas, international agreements", HI, "<b>UPSC</b>, NABARD, SSC, Railways"],
  ["Science &amp; technology", "Space missions, defence technology, IT, biotechnology, health", MED, "UPSC, SSC, Railways"],
)),

S("cs-computer", "Computer Knowledge (Basic)", rows(
  ["Computer basics", "Generations, hardware and software, input and output devices, memory types, number systems", HI, "Bank mains, RBI Assistant, NABARD, SSC CGL Tier 2, Railways"],
  ["MS Office &amp; operating systems", "Word, Excel, PowerPoint basics, file types, shortcut keys, Windows", MED, "Bank, SSC CGL Tier 2, Railways"],
  ["Internet &amp; networking", "Network types, internet terms, email, browsers, IP and URL", MED, "Bank, SSC, NABARD"],
  ["Security basics", "Virus, malware, phishing, firewall, encryption", MED, "Bank, SSC, NABARD"],
  ["Abbreviations", "Common computer full forms", LOW, "Bank, SSC, Railways"],
)),
]

# ---------------------------------------------------------------- specialist
SPECIAL = [
S("cs-it", "IT Professional Knowledge", (
note('Detailed notes: <a href="../notes/govt-it-officer.html">Govt IT Officer CS notes</a>.')
+ rows(
  ["DBMS &amp; SQL", "ER model, keys, normalisation, SQL queries, transactions, indexing", HI, "<b>IT</b>, GATE"],
  ["Computer networks", "OSI and TCP/IP, protocols, IP addressing and subnetting, routing, devices", HI, "<b>IT</b>, GATE"],
  ["Operating systems", "Processes, scheduling, deadlocks, memory management, paging, file systems", HI, "<b>IT</b>, GATE"],
  ["Data structures &amp; algorithms", "Arrays, linked lists, stacks, queues, trees, graphs, sorting, searching, complexity", HI, "IT, <b>GATE</b>"],
  ["Information &amp; cyber security", "Cryptography, attacks, firewalls, authentication, security standards", HI, "<b>IT</b> (IBPS SO favourite)"],
  ["Software engineering", "SDLC models, testing, UML, software metrics", MED, "IT"],
  ["Computer organisation &amp; digital logic", "Number systems, gates, flip-flops, CPU, cache, pipelining", MED, "IT, <b>GATE</b>"],
  ["Programming &amp; OOP", "C, C++, Java basics, OOP concepts, output questions", MED, "IT, GATE"],
  ["Theory of computation &amp; compilers", "Automata, grammars, parsing", HI, "<b>GATE</b> only"],
  ["Discrete &amp; engineering maths", "Logic, sets, graphs, combinatorics, linear algebra, probability", HI, "<b>GATE</b>"],
  ["Emerging technology", "Cloud, AI and ML, big data, blockchain, IoT", LOW, "IT"],
))),

S("cs-esi", "Economics, Finance &amp; Management", rows(
  ["Indian economy &amp; growth", "Growth and development, inflation, monetary and fiscal policy, Budget, industry, infrastructure", HI, "<b>RBI</b> (ESI), <b>NABARD</b>, SEBI, UPSC"],
  ["Globalisation &amp; external sector", "Balance of payments, trade, exchange rate, WTO, IMF, World Bank", HI, "<b>RBI</b>, NABARD, UPSC"],
  ["Social issues", "Population, poverty, unemployment, health, education, social justice, financial inclusion", HI, "<b>RBI</b>, <b>NABARD</b>"],
  ["Finance", "Financial system and markets, regulators, banking regulation, risk management, derivatives, FinTech, GST, corporate governance", HI, "<b>RBI</b> (F&amp;M), <b>SEBI</b>"],
  ["Management", "Management theories, leadership, motivation (Maslow, Herzberg, McGregor), communication, HRM, organisational behaviour, ethics, CSR", HI, "<b>RBI</b> (F&amp;M), SEBI"],
  ["Accounting, costing &amp; commerce", "Financial statements, ratios, cost accounting, Companies Act", MED, "<b>SEBI</b>"],
)),

S("cs-agri", "Agriculture &amp; Rural Development", rows(
  ["Agronomy &amp; soils", "Crops and seasons, soil types, irrigation, seeds, fertilisers, farm machinery", HI, "<b>NABARD</b>, <b>ICAR</b>, Bank (Agriculture Officer)"],
  ["Allied sectors", "Horticulture, animal husbandry, dairy, fisheries, forestry, plantations", MED, "NABARD, ICAR"],
  ["Agricultural economics", "MSP and procurement, farm credit, crop insurance, marketing (APMC, e-NAM), farm schemes", HI, "<b>NABARD</b>, ICAR, Bank"],
  ["Rural development", "Rural schemes, Panchayati Raj, self-help groups, rural credit, rural employment", HI, "<b>NABARD</b>"],
  ["Agriculture history &amp; institutes", "Green and other revolutions, ICAR institutes, key scientists", MED, "<b>ICAR</b>"],
)),

S("cs-writing", "Descriptive Writing &amp; Interview", rows(
  ["Essay", "250–300 words on economy, banking, technology or social topics", HI, "Bank PO mains, <b>RBI</b>, SEBI, NABARD, Insurance, UPSC Mains"],
  ["Letter &amp; précis", "Formal letter, email, précis or report", MED, "Bank PO mains, RBI, SEBI, NABARD"],
  ["Interview / personality test", "Bio-data, banking and current affairs, your job role, home state, hobbies", HI, "All officer exams; SSB interview for Defence"],
)),
]

PARTS = [
    ("Part 1 — Start Here", "Start Here", START),
    ("Part 2 — Common to Almost Every Exam", "Common Core", CORE),
    ("Part 3 — General Studies &amp; Computers", "General Studies", GS),
    ("Part 4 — Specialist Papers", "Specialist Papers", SPECIAL),
]
