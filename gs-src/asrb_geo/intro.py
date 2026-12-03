from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 0 — How Geography Is Asked"
NAV = "Start Here"

SECTIONS = [

S("ag-map", "Syllabus → Where It Is", (
plain("In the ASRB–ICAR T-3 / T-4 General Knowledge paper, geography questions are short one-liners: <b>which state</b> leads in a crop or mineral, "
      "<b>which river</b> a dam or city stands on, <b>which park</b> is famous for an animal, <b>which soil</b> suits a crop, <b>which country</b> borders a state. "
      "Because ICAR is an agriculture body, the questions lean towards soils, crops, monsoon and irrigation. This page follows the syllabus lines you have, one part each.",
      analogy="Think of each part as a drawer: rivers in one, rain in the next, then soil, crops, parks, minerals and neighbours. The exam opens one drawer at a time and asks for one item from it.")
+ table(["Syllabus line", "Where it is", "What to study first", "Priority"],
  ["<b>Rivers</b>", "[[ar-basics]]–[[ar-disputes]]", "Tributaries in order, origins, dams by river, cities on rivers, lakes, Indus and Ganga treaties", "High"],
  ["<b>Climate, monsoon</b>", "[[ac-controls]]–[[ac-zones]]", "Monsoon dates and mechanism, El Niño / IOD, local winds, rainfall extremes, agro-climatic zones", "High"],
  ["<b>Soil types</b>", "[[as-soil-formation]]–[[as-soil-schemes]]", "8 ICAR soil groups (master table), pH and reclamation, nutrient deficiencies, Soil Health Card", "High (agriculture link)"],
  ["<b>Crops and their states</b>", "[[acr-seasons]]–[[acr-policy]]", "Kharif / rabi / zaid, top states per crop (dated), revolutions, GI tags, MSP, institutes", "High (agriculture link)"],
  ["<b>National parks</b>", "[[ap-pa]]–[[ap-law]]", "State-wise parks, animal → park, tiger and biosphere reserves, Ramsar count", "High"],
  ["<b>Minerals</b>", "[[am-basics]]–[[am-master]]", "Top states and famous mines per mineral, coal fields, oil fields, fertilizer minerals, power plants", "Medium–High"],
  ["<b>Neighbours: capitals, borders</b>", "[[an-location]]–[[an-groups]]", "Border lengths, states touching each country, boundary lines, capitals and currencies, straits, passes", "High"])
+ h("How each section is built")
+ ul("<b>In plain words</b> explains the idea; tables hold the facts you need to recall.",
     "<b>Remember</b> boxes hold the core facts; <b>Exam trap</b> boxes hold the answers people usually get wrong.",
     "Every section ends with a <b>Most likely to be asked</b> box. If you are short of time, read only those boxes plus the master tables: [[ar-master]], [[as-soil-compare]], [[acr-master]], [[ap-quick]], [[am-master]], [[an-land]].",
     "Facts that change (production rankings, counts of parks, tiger reserves, Ramsar sites, office holders, treaty status) carry their date or data year. If the exam paper is older than the date shown, the question may expect the older answer.")
+ h("Study order (7 days, about 2 hours a day)")
+ table(["Day", "Part", "Sections"],
  ["1", "Rivers: systems and tributaries", "[[ar-basics]]–[[ar-master]]"],
  ["2", "Rivers: dams, lakes, disputes; Climate: controls, seasons, monsoon mechanism", "[[ar-dams]]–[[ar-disputes]], [[ac-controls]]–[[ac-mechanism]]"],
  ["3", "Climate: monsoon progress, rainfall, cyclones, IMD, agro-climatic zones", "[[ac-progress]]–[[ac-zones]]"],
  ["4", "Soils", "[[as-soil-formation]]–[[as-soil-schemes]]"],
  ["5", "Crops and their states", "[[acr-seasons]]–[[acr-policy]]"],
  ["6", "National parks and wildlife; minerals", "[[ap-pa]]–[[ap-law]], [[am-basics]]–[[am-master]]"],
  ["7", "Neighbours; then revise every 'Most likely to be asked' box", "[[an-location]]–[[an-groups]]"])
+ note("The older <a href=\"indian-geography.html\">Indian Geography</a> page covers physiography, population, industry and transport, which this page leaves out.")
)),
]
