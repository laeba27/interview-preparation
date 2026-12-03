from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 0 — What to Study"
NAV = "Start Here"

SECTIONS = [

S("k-map", "The Slide → Where It Is", (
plain("These notes follow the coaching slide <b>'GK: what to study (1/2)'</b> for the ASRB–ICAR Technical Assistant prelims. "
      "It has three columns: <b>current events, geography, economic science</b>. Each column is one part of this page, and "
      "each bullet on the slide is one section.",
      analogy="The prelims GK paper is a <b>qualifying</b> test. You only need to clear the cut-off, not top it. So study the "
              "high-yield facts below well; do not chase every detail.")
+ table(["Slide column", "Slide bullet", "Section", "Priority"],
  ["<b>Current events</b>", "Last 6–8 months", "All of Part 1 covers April – November 2026", "High"],
  ["", "Awards, sports, books, new appointments", "[[ca-awards]], [[ca-sports]], [[ca-appointments]]", "High"],
  ["", "Budget and schemes", "[[ca-budget]], [[ca-schemes]]", "High"],
  ["", "<b>PM-KISAN, PMFBY, e-NAM</b> (PMFBY circled)", "[[ca-farm]]", "Very high"],
  ["", "Summits and days", "[[ca-summits]], [[ca-days]]", "High"],
  ["<b>Geography</b>", "Rivers, climate, monsoon", "[[g-rivers]], [[g-climate]]", "High"],
  ["", "Soil types", "[[g-soils]]", "High"],
  ["", "Crops and their states", "[[g-crops]]", "Very high"],
  ["", "National parks and minerals", "[[g-parks-minerals]]", "Medium–High"],
  ["", "Neighbours: capitals, borders", "[[g-neighbours]]", "High"],
  ["<b>Economic science</b>", "GDP, inflation", "[[x-gdp]], [[x-inflation]]", "High"],
  ["", "Fiscal and monetary policy", "[[x-policy]]", "High"],
  ["", "Budget, GST, RBI, NABARD", "[[x-budget]], [[x-gst]], [[x-rbi]], [[x-nabard]]", "High"],
  ["", "NITI Aayog", "[[x-niti]]", "Medium"],
  ["", "Green and White Revolution", "[[x-revolutions]]", "High"],
  ["", "<b>MSP</b> (Minimum Support Price — circled)", "[[x-msp]], latest figures in [[ca-msp]]", "Very high"])
+ h("How to use this page")
+ ul("Every section ends with a <b>Most likely to be asked</b> box. If time is short, read only those boxes and [[x-numbers]].",
     "<b>Remember</b> boxes hold the core facts; <b>Exam trap</b> boxes hold the answers people usually get wrong.",
     "Facts that change are dated (as of <b>1 December 2026</b>). Refresh them in the last week: see the checklist in [[ca-refresh]].",
     "Geography here is a one-page revision of each line. The full notes are on <a href=\"asrb-geography.html\">Geography in Depth</a>; "
     "economy concepts are explained further on <a href=\"indian-economy.html\">Indian Economy</a>.")
+ h("Study order (6 days, about 2 hours a day)")
+ table(["Day", "What", "Sections"],
  ["1", "Farm schemes and MSP (the circled topics)", "[[ca-farm]], [[x-msp]], [[ca-msp]]"],
  ["2", "Budget, schemes, summits, days", "[[ca-budget]]–[[ca-schemes]], [[ca-summits]], [[ca-days]]"],
  ["3", "Awards, sports, appointments", "[[ca-awards]]–[[ca-appointments]]"],
  ["4", "Economy: GDP to GST", "[[x-gdp]]–[[x-gst]]"],
  ["5", "Economy: RBI to revolutions + latest numbers", "[[x-rbi]]–[[x-revolutions]], [[x-numbers]]"],
  ["6", "Geography revision", "[[g-rivers]]–[[g-neighbours]]"])
)),
]
