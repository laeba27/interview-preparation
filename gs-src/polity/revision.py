from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 9 — Quick Revision"
NAV = "Quick Revision"

SECTIONS = [

S("p-articles", "Important Articles at a Glance", (
table(["Article", "Subject"],
  ["1", "India, that is Bharat, shall be a Union of States"], ["3", "Formation of new states, changes in boundaries"],
  ["12", "Definition of 'State' for Part III"], ["13", "Laws inconsistent with Fundamental Rights are void"],
  ["14", "Equality before law"], ["17", "Abolition of untouchability"], ["19", "Six freedoms"],
  ["21", "Life and personal liberty"], ["21A", "Right to education (6–14)"], ["32", "Constitutional remedies"],
  ["40", "Village panchayats"], ["44", "Uniform Civil Code"], ["48A", "Environment, forests, wildlife"], ["50", "Separation of judiciary from executive"],
  ["51A", "Fundamental Duties"], ["52", "The President"], ["61", "Impeachment of the President"], ["63", "The Vice-President"],
  ["72", "President's pardoning power"], ["74", "Council of Ministers to advise the President"], ["76", "Attorney General"],
  ["79", "Parliament"], ["108", "Joint sitting"], ["110", "Money bill"], ["112", "Annual Financial Statement (budget)"],
  ["123", "President's ordinances"], ["124", "Supreme Court"], ["143", "Advisory opinion of the Supreme Court"],
  ["148", "Comptroller and Auditor General"], ["153", "Governor"], ["161", "Governor's pardoning power"],
  ["213", "Governor's ordinances"], ["214", "High Courts"], ["226", "High Courts' writs"],
  ["239AA", "Special provisions for Delhi"], ["243", "Panchayats (Part IX)"], ["262", "Inter-state river water disputes"],
  ["263", "Inter-State Council"], ["265", "No tax without authority of law"], ["266", "Consolidated Fund"], ["267", "Contingency Fund"],
  ["270", "Sharing of central taxes"], ["279A", "GST Council"], ["280", "Finance Commission"], ["300A", "Right to property (legal right)"],
  ["312", "All-India Services"], ["315", "Public Service Commissions"], ["324", "Election Commission"], ["326", "Adult suffrage"],
  ["338 / 338A / 338B", "National Commissions for SCs / STs / Backward Classes"], ["343", "Hindi in Devanagari as the official language of the Union"],
  ["352", "National Emergency"], ["356", "President's Rule"], ["360", "Financial Emergency"], ["368", "Amendment of the Constitution"],
  ["370", "Temporary provisions for J&amp;K (made inoperative in 2019)"]))
),

S("p-bodies", "Other Constitutional Bodies", (
plain("'Constitutional' bodies are created by the Constitution itself; 'statutory' bodies by an Act of Parliament; 'executive' bodies by a government order. Exams love asking which is which.")
+ table(["Body", "Article", "Remember"],
  ["<b>Comptroller and Auditor General (CAG)</b>", "148–151", "Audits all government spending; reports go to the President → <b>PAC</b>. Term 6 years or age 65. Removed like a Supreme Court judge. Ambedkar: 'most important officer'"],
  ["<b>Union Public Service Commission</b>", "315–323", "Recruits for All-India and central services; members serve 6 years or till 65; appointed by the President"],
  ["<b>Finance Commission</b>", "280", "Every 5 years; recommends how central taxes are shared with states. The <b>16th</b> (chair Arvind Panagariya) covers 2026–31"],
  ["<b>GST Council</b>", "279A", "Chaired by the Union Finance Minister; state finance ministers are members"],
  ["National Commission for SCs / STs / BCs", "338 / 338A / 338B", "BC commission made constitutional by the 102nd Amendment (2018)"],
  ["Attorney General", "76", "Highest law officer"], ["Advocate General (state)", "165", "State's highest law officer"],
  ["State Election Commission", "243K", "Panchayat and municipal elections"], ["Special Officer for Linguistic Minorities", "350B", ""])
+ table(["Not constitutional (common trap)", "Type"],
  ["NITI Aayog (2015)", "Executive"], ["National Human Rights Commission (1993)", "Statutory"],
  ["Central Information Commission (2005)", "Statutory"], ["Central Vigilance Commission", "Statutory (2003)"],
  ["Lokpal (2013 Act)", "Statutory"], ["National Commission for Women (1992)", "Statutory"],
  ["CBI", "Neither — set up by a resolution (1963)"])
+ trap("NITI Aayog, NHRC, CVC, CIC and Lokpal are <b>not</b> constitutional bodies. The CAG, UPSC, Finance Commission, Election Commission and GST Council <b>are</b>.")
)),

S("p-holders", "Who Holds the Office Now", (
note("Correct as of November 2026. Office holders change — check the news before the exam.")
+ table(["Office", "Holder", "Since"],
  ["President", "Droupadi Murmu (15th)", "July 2022"], ["Vice-President", "C.P. Radhakrishnan (15th)", "Sept 2025"],
  ["Prime Minister", "Narendra Modi", "May 2014 (third term from June 2024)"], ["Speaker, Lok Sabha", "Om Birla", "2019 (re-elected 2024)"],
  ["Chief Justice of India", "Justice Surya Kant (53rd)", "Nov 2025"], ["Chief Election Commissioner", "Gyanesh Kumar", "Feb 2025"],
  ["Attorney General", "R. Venkataramani", "Oct 2022 (term extended to Sept 2027)"])
+ h("Firsts")
+ table(["First…", "Person"],
  ["President", "Dr Rajendra Prasad"], ["Vice-President", "Dr S. Radhakrishnan"], ["Prime Minister", "Jawaharlal Nehru"],
  ["Speaker of the Lok Sabha", "G.V. Mavalankar"], ["Chief Justice of India", "H.J. Kania"], ["Chief Election Commissioner", "Sukumar Sen"],
  ["Woman President", "Pratibha Patil"], ["Woman Prime Minister", "Indira Gandhi"], ["Woman Speaker", "Meira Kumar"],
  ["Woman Supreme Court judge", "Fathima Beevi"], ["Woman Governor", "Sarojini Naidu (UP)"], ["Woman Chief Minister", "Sucheta Kripalani (UP)"]))
),

S("p-plan", "How to Study This (15-Day Plan)", (
table(["Days", "Do this"],
  ["1–2", "Parts 1–2: making, sources, Preamble (learn it word for word), schedules."],
  ["3–5", "Part 3: Fundamental Rights article by article, the writs, the duties list, DPSP by type."],
  ["6–7", "Part 4: President, Vice-President, PM — compare elections and removal side by side."],
  ["8–9", "Part 5: Parliament — bills, joint sitting, motions, committees."],
  ["10–11", "Parts 6–7: courts and the Election Commission."],
  ["12–13", "Part 8: amendments and cases — make a one-page list from memory."],
  ["14–15", "Part 9 + every Exam trap box. Then real past papers."])
+ h("Books that match this page")
+ ul("<b>NCERT</b> Class 11 <i>Indian Constitution at Work</i>; Class 9–10 Democratic Politics for basics.",
     "<b>M. Laxmikanth</b>, <i>Indian Polity</i> — the standard UPSC book.",
     "<b>SSC</b>: Lucent's polity chapters with this page are enough.",
     "Keep a bare copy of the Constitution (legislative.gov.in) to look up articles.")
)),
]
