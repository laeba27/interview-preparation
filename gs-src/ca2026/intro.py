from h import S, plain, key, trap, note, h, p, ul, table

PART = "Start Here"
NAV = "Start Here"

SECTIONS = [

S("c-start", "2026 Current Affairs: How This Page Works", (
plain("This page covers the news of 2026 <b>month by month</b>. Every month has the same eight sections — national, economy, "
      "international, science and defence, environment and agriculture, people, sports, and important days — so you always know where "
      "to look. Each story says <b>what happened, when, the key numbers, why it matters</b>, and the <b>static facts</b> an examiner "
      "pairs with it (the body's headquarters, its head, the Article of the Constitution, the previous holder).",
      analogy="Think of it as a year's newspapers cut and filed into eight folders per month. In the exam you only open the right folder.")
+ h("If you are preparing for a particular exam")
+ table(["Exam", "Current-affairs focus", "Read first"],
  ["<b>RCF MT (IT)</b> (GA is part of aptitude)", "Economy, PSU and business news, appointments, awards, fertilizer and chemicals, tech", "Economy, national, people sections; also the <a href=\"rcf-ga.html\">RCF GA page</a>"],
  ["<b>BHEL Engineer Trainee</b> (20 GK questions)", "National, economy, defence and science, sports, awards", "All sections; science and defence carefully"],
  ["<b>ASRB–ICAR Technical Assistant</b>", "Agriculture schemes, MSP, ICAR news, environment, awards, sports, summits, days", "Environment and agriculture sections; also the <a href=\"asrb-gk.html\">ASRB GK page</a>"],
  ["Bank / insurance officer exams", "RBI policy, banking rules, economy data, schemes, appointments, indices", "Economy sections of every month"])
+ h("How to revise")
+ ul("First pass: read one month a day, slowly. Note anything new in a notebook.",
     "Second pass: read only the <b>Most likely to be asked</b> box at the end of every section — about 2 hours for the whole year.",
     "Last week: use the topic-wise revision part at the end (all appointments, awards, sports results, summits, schemes and indices of the year in single tables).",
     "Exams usually ask the last <b>6–8 months</b> most, so give extra time to May–December.")
+ note("Facts were checked against PIB, All India Radio, ministry and official sites in December 2026. If something changes later "
       "(a new appointment, a result), the newer fact wins in the exam.")
)),
]
