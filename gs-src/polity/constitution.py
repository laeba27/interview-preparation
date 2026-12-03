from h import S, plain, key, trap, note, h, p, ul, table

INTRO_PART = "Part 1 — The Exam"
INTRO_NAV = "The Exam"

INTRO_SECTIONS = [

S("p-exam", "What the Exams Ask From Polity", (
plain("Polity is the most <b>scoring</b> part of General Studies: the facts are fixed by the Constitution, so the same articles, bodies and amendments come back every year. SSC asks 'which article / which amendment / who appoints'; UPSC asks statements about powers, procedures and court cases.",
      analogy="The Constitution is the rulebook of a game. Exams ask who the players are (President, PM, judges), what each one may do (powers), and how the rules themselves get changed (amendments).")
+ table(["Exam", "Typical share", "Style"],
  ["<b>UPSC CSE Prelims</b>", "Roughly 12–20 of 100", "Statements on powers and procedures, 'which of these is a constitutional body', landmark cases"],
  ["<b>SSC CGL / CHSL / MTS / CPO</b>", "Usually 2–5 of 25 GA questions", "Article numbers, amendments, schedules, sources, firsts"],
  ["<b>ICAR / ASRB GK papers</b>", "A few", "SSC-like one-liners"])
+ h("Your syllabus → where it is on this page")
+ table(["Syllabus topic", "Covered in"],
  ["Indian Constitution", "<a href=\"#p-making\">Part 2</a> — making, sources, Preamble, parts, schedules, citizenship"],
  ["Fundamental Rights", "<a href=\"#p-fr\">Part 3</a>"], ["Fundamental Duties", "<a href=\"#p-fd\">Part 3</a>"],
  ["Directive Principles", "<a href=\"#p-dpsp\">Part 3</a>"],
  ["President and Vice President", "<a href=\"#p-president\">Part 4</a> (also emergency powers)"],
  ["Prime Minister and Council of Ministers", "<a href=\"#p-pm\">Part 4</a>"],
  ["Parliament", "<a href=\"#p-parliament\">Part 5</a>"],
  ["Supreme Court and High Courts", "<a href=\"#p-sc\">Part 6</a>"],
  ["Election Commission", "<a href=\"#p-eci\">Part 7</a>"],
  ["Constitutional amendments", "<a href=\"#p-amend-process\">Part 8</a> — procedure, important amendments, landmark cases"],
  ["Quick revision", "<a href=\"#p-articles\">Part 9</a> — important articles, other constitutional bodies, office holders"])
+ ul("Every section: <b>In plain words</b> → tables and lists → <b>Remember</b> and <b>Exam trap</b> boxes.",
     "Office holders and counts that change (judges, parties, latest amendment) are marked with a date — check the news before the exam.")
)),
]

PART = "Part 2 — The Indian Constitution"
NAV = "The Constitution"

SECTIONS = [

S("p-making", "Making of the Constitution", (
plain("India's Constitution was written by a <b>Constituent Assembly</b> of Indians between December 1946 and November 1949. It is the <b>longest written constitution</b> in the world.")
+ table(["Fact", "Detail"],
  ["Idea first demanded", "M.N. Roy (1934); Congress made it an official demand in 1935"],
  ["Set up under", "<b>Cabinet Mission Plan</b> (1946)"],
  ["Members", "389 planned (296 from British India + 93 from princely states); <b>299</b> after Partition. British-India members were <b>indirectly elected</b> by provincial assemblies; princely-state members were <b>nominated</b> by the rulers"],
  ["First meeting", "<b>9 Dec 1946</b>; temporary chairman <b>Sachchidananda Sinha</b> (oldest member)"],
  ["President", "<b>Dr Rajendra Prasad</b> (elected 11 Dec 1946); vice-presidents H.C. Mukherjee and V.T. Krishnamachari"],
  ["Constitutional adviser", "<b>B.N. Rau</b>"],
  ["Objectives Resolution", "Moved by <b>Nehru</b> on 13 Dec 1946, adopted 22 Jan 1947 — later became the <b>Preamble</b>"],
  ["Drafting Committee", "Set up <b>29 Aug 1947</b>; chairman <b>Dr B.R. Ambedkar</b>; 7 members (incl. N. Gopalaswamy Ayyangar, Alladi Krishnaswamy Ayyar, K.M. Munshi, Syed Mohammad Saadulla, N. Madhava Rau, T.T. Krishnamachari)"],
  ["National flag adopted", "22 July 1947"],
  ["Constitution adopted", "<b>26 Nov 1949</b> — celebrated as <b>Constitution Day (Samvidhan Divas)</b> since 2015"],
  ["Came into force", "<b>26 Jan 1950</b> — Republic Day (chosen because Purna Swaraj Day was 26 Jan 1930)"],
  ["Time taken", "2 years, 11 months, 18 days; 11 sessions"],
  ["Last session", "24 Jan 1950 — adopted the national anthem and song; elected Rajendra Prasad as first President"],
  ["The original copy", "Hand-written by <b>Prem Behari Narain Raizada</b>; illustrated by <b>Nandalal Bose</b> and his students"])
+ trap("Some provisions (citizenship, elections, provisional Parliament) came into force on <b>26 Nov 1949</b> itself; the rest on 26 Jan 1950. The Assembly's symbol was the <b>elephant</b>.")
)),

S("p-sources", "Sources and Salient Features", (
plain("The makers borrowed good ideas from many constitutions and adapted them. The biggest single source is the <b>Government of India Act, 1935</b>.")
+ table(["Source", "What India took"],
  ["<b>GoI Act 1935</b>", "Federal scheme, office of Governor, judiciary, Public Service Commissions, emergency provisions, administrative details"],
  ["<b>Britain</b>", "<b>Parliamentary government</b>, rule of law, law-making procedure, single citizenship, cabinet system, writs, bicameralism"],
  ["<b>USA</b>", "<b>Fundamental Rights</b>, judicial review, independent judiciary, impeachment of the President, removal of judges, post of Vice-President"],
  ["<b>Ireland</b>", "<b>Directive Principles</b>, nomination of Rajya Sabha members, method of electing the President"],
  ["<b>Canada</b>", "Federation with a strong Centre, residuary powers with the Centre, Centre appoints Governors, advisory jurisdiction of the Supreme Court"],
  ["<b>Australia</b>", "<b>Concurrent List</b>, freedom of trade and commerce, <b>joint sitting</b> of Parliament"],
  ["Weimar Germany", "Suspension of Fundamental Rights during emergency"],
  ["<b>USSR</b>", "<b>Fundamental Duties</b>; ideals of social, economic and political justice in the Preamble"],
  ["France", "Republic; liberty, equality, fraternity"],
  ["South Africa", "Amendment procedure; election of Rajya Sabha members"],
  ["Japan", "'Procedure established by law'"])
+ h("Salient features")
+ ul("<b>Lengthiest</b> written constitution; originally 395 articles, 22 parts, 8 schedules; now about 470 articles in 25 parts and <b>12 schedules</b> (new articles get numbers like 21A, 243A, so the last number is still 395).",
     "<b>Parliamentary</b> form of government at the Centre and in the states.",
     "<b>Federal with a unitary bias</b> — K.C. Wheare called it 'quasi-federal'. Article 1 calls India a '<b>Union of States</b>'.",
     "Blend of <b>rigidity and flexibility</b> (three ways of amending).",
     "<b>Integrated and independent judiciary</b>; single citizenship; universal adult franchise (18 years).",
     "<b>Secular</b> state; <b>Fundamental Rights</b>, <b>Directive Principles</b> and <b>Fundamental Duties</b>; emergency provisions; three-tier government (73rd and 74th amendments).")
+ trap("Fundamental Rights came from the <b>USA</b>, Fundamental Duties from the <b>USSR</b>, Directive Principles from <b>Ireland</b>. Concurrent List and joint sitting from <b>Australia</b>; residuary powers with the Centre from <b>Canada</b>.")
)),

S("p-preamble", "The Preamble", (
plain("The Preamble is the introduction to the Constitution. It says <b>where the power comes from</b> ('We, the people of India'), <b>what kind of state</b> India is, and <b>what the Constitution aims for</b>.")
+ p("<i>WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a <b>SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC</b> and to secure to all its citizens: <b>JUSTICE</b>, social, economic and political; <b>LIBERTY</b> of thought, expression, belief, faith and worship; <b>EQUALITY</b> of status and of opportunity; and to promote among them all <b>FRATERNITY</b> assuring the dignity of the individual and the unity and integrity of the Nation; IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION.</i>")
+ ul("Based on Nehru's <b>Objectives Resolution</b>.",
     "Amended <b>only once</b> — the <b>42nd Amendment (1976)</b> added <b>socialist</b>, <b>secular</b> and <b>integrity</b>. In 2024 the Supreme Court upheld these additions.",
     "Is it part of the Constitution? <b>Berubari case (1960)</b>: no. <b>Kesavananda Bharati (1973)</b>: <b>yes</b>, and it can be amended but not its basic features. LIC case (1995): yes.",
     "It is <b>not enforceable</b> in court, but it helps courts interpret the Constitution.",
     "K.M. Munshi called it the 'horoscope' of the Constitution; Ernest Barker called it its 'key-note'.")
+ key("The Preamble's order: <b>S-S-S-D-R</b> (Sovereign, Socialist, Secular, Democratic, Republic) and <b>J-L-E-F</b> (Justice, Liberty, Equality, Fraternity). The ideal of justice came from the <b>Russian</b> revolution; liberty, equality, fraternity from the <b>French</b>.")
)),

S("p-structure", "Parts, Schedules and Citizenship", (
h("Important parts")
+ table(["Part", "Subject", "Articles"],
  ["I", "The Union and its territory", "1–4"], ["II", "Citizenship", "5–11"], ["<b>III</b>", "<b>Fundamental Rights</b>", "12–35"],
  ["<b>IV</b>", "<b>Directive Principles</b>", "36–51"], ["<b>IV-A</b>", "<b>Fundamental Duties</b>", "51A"],
  ["V", "The Union (President, Parliament, Supreme Court, CAG)", "52–151"], ["VI", "The States", "152–237"],
  ["VIII", "Union Territories", "239–242"], ["IX", "Panchayats", "243–243O"], ["IX-A", "Municipalities", "243P–243ZG"],
  ["IX-B", "Co-operative societies", "243ZH–243ZT"], ["XI", "Centre–state relations", "245–263"],
  ["XII", "Finance, property, contracts", "264–300A"], ["XIV", "Services (UPSC etc.)", "308–323"], ["XIV-A", "Tribunals", "323A–323B"],
  ["<b>XV</b>", "<b>Elections</b>", "324–329A"], ["XVII", "Official language", "343–351"], ["<b>XVIII</b>", "<b>Emergency</b>", "352–360"],
  ["<b>XX</b>", "<b>Amendment</b>", "368"])
+ h("The 12 Schedules")
+ table(["Schedule", "Contents"],
  ["1st", "Names of states and UTs, and their territory"], ["2nd", "Salaries and allowances of the President, Governors, judges, CAG, Speaker etc."],
  ["3rd", "Forms of oaths and affirmations"], ["4th", "Seats of each state/UT in the <b>Rajya Sabha</b>"],
  ["5th", "Administration of <b>Scheduled Areas</b> and Scheduled Tribes"], ["6th", "Tribal areas of <b>Assam, Meghalaya, Tripura, Mizoram</b>"],
  ["<b>7th</b>", "<b>Union, State and Concurrent Lists</b> — now about 98, 59 and 52 subjects (originally 97, 66, 47)"],
  ["<b>8th</b>", "<b>22 languages</b> (originally 14)"],
  ["9th", "Laws protected from court challenge (added by the 1st Amendment, 1951). Since <b>I.R. Coelho (2007)</b>, laws added after 24 April 1973 can be reviewed"],
  ["<b>10th</b>", "<b>Anti-defection</b> (52nd Amendment, 1985)"], ["11th", "<b>Panchayats</b> — 29 subjects (73rd Amendment)"],
  ["12th", "<b>Municipalities</b> — 18 subjects (74th Amendment)"])
+ h("Citizenship (Articles 5–11)")
+ ul("India has <b>single citizenship</b> (from Britain). Parliament regulates it under Article 11 through the <b>Citizenship Act, 1955</b>.",
     "Ways to acquire it: birth, descent, registration, naturalisation, incorporation of territory. Ways to lose it: renunciation, termination, deprivation.",
     "<b>Overseas Citizen of India (OCI)</b> is not dual citizenship. The <b>Citizenship (Amendment) Act, 2019</b> eases citizenship for certain persecuted minorities from Pakistan, Bangladesh and Afghanistan who came before 31 Dec 2014; its rules were notified in March 2024.")
+ trap("The <b>6th</b> Schedule covers only four north-eastern states: Assam, Meghalaya, Tripura, Mizoram. Languages are in the <b>8th</b>, anti-defection in the <b>10th</b>. Part VII was deleted in 1956.")
)),
]
