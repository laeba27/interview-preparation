from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 1 — The Exam and India at a Glance"
NAV = "The Exam &amp; Basics"

SECTIONS = [

S("g-exam", "What the Exams Ask From Geography", (
plain("Geography is the second big block of General Awareness after history. For Indian geography, exams mostly ask <b>where</b> things are (rivers, passes, parks, minerals), <b>which is the largest / longest / highest</b>, and <b>why</b> (monsoon, soils, crops).",
      analogy="Think of it as knowing your own house well: which room is where (physical features), where the water comes from (rivers, rain), what grows in the garden (soils, crops) and what's stored in the basement (minerals).")
+ table(["Exam", "Typical share", "Style"],
  ["<b>UPSC CSE Prelims</b>", "Roughly 8–15 of 100 (Indian + world + environment overlap)", "Map-based ('which of these rivers flow west'), statements, match the pairs"],
  ["<b>SSC CGL / CHSL / MTS / CPO</b>", "Usually 2–4 of 25 GA questions", "One-liners: which state, which river, which is largest"],
  ["<b>ICAR Assistant / ASRB GK papers</b>", "A few, plus agriculture GK", "Soils, crops, seasons, irrigation, ICAR institutes"])
+ note("Shares are rough patterns from past papers, not official numbers. Keep an atlas open while you read this page — every place name sticks better when you have seen it on a map.")
+ h("Syllabus → where it is on this page")
+ table(["Syllabus topic", "Covered in"],
  ["Location, size, borders, states", "<a href=\"#g-glance\">Part 1</a>"],
  ["Physiography (mountains, plains, plateau, desert, coasts, islands)", "<a href=\"#g-himalaya\">Part 2</a>"],
  ["Drainage (rivers, lakes, waterfalls)", "<a href=\"#g-himalayan-rivers\">Part 3</a>"],
  ["Climate, soils, vegetation, wildlife", "<a href=\"#g-climate\">Part 4</a>"],
  ["Agriculture, irrigation, minerals, energy, industries, transport", "<a href=\"#g-agri\">Part 5</a>"],
  ["Population, census, tribes", "<a href=\"#g-population\">Part 6</a>"],
  ["Important facts: largest, longest, nicknames", "<a href=\"#g-superlatives\">Part 7</a>"])
+ ul("Every section: <b>In plain words</b> → key tables and lists → <b>Remember</b> and <b>Exam trap</b> boxes.",
     "Numbers that change (forest cover, Ramsar sites, tiger reserves, top producer states) are marked with their year — check the latest report before the exam.")
+ note("Preparing for <b>ASRB–ICAR T-3 / T-4</b>? Rivers, monsoon, soils, crops and states, national parks, minerals and neighbours are covered in much more depth on <a href=\"asrb-geography.html\">Geography in Depth — ASRB–ICAR</a>.")
)),

S("g-glance", "India at a Glance: Location, Size and Borders", (
plain("India lies entirely in the <b>northern and eastern hemispheres</b>. The <b>Tropic of Cancer</b> cuts it roughly in half: the south is tropical, the north sub-tropical.")
+ table(["Fact", "Value"],
  ["Latitudes (mainland)", "8°4′ N to 37°6′ N"], ["Longitudes", "68°7′ E to 97°25′ E"],
  ["Area", "32.87 lakh km² — <b>7th largest</b> country; about <b>2.4%</b> of the world's land"],
  ["Population", "Most populous country since 2023 (about 17–18% of the world)"],
  ["North–south / east–west extent", "About 3,214 km / 2,933 km"],
  ["Land border", "15,106.7 km (MHA)"],
  ["Coastline", "7,516.6 km (traditional figure: mainland + islands). A 2024–25 re-measurement with a finer method gives <b>11,098.81 km</b> — newer questions may use this"],
  ["Standard Meridian (IST)", "<b>82°30′ E</b>, through <b>Mirzapur</b> (UP); IST = GMT + 5:30"],
  ["States / UTs", "28 states, 8 Union Territories"])
+ h("Lines that pass through India")
+ ul("<b>Tropic of Cancer</b> (23°30′ N) passes through <b>8 states</b>: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram.",
     "<b>82°30′ E</b> passes through 5 states: Uttar Pradesh, Madhya Pradesh, Chhattisgarh, Odisha, Andhra Pradesh.",
     "The sun rises in Arunachal Pradesh about <b>2 hours</b> earlier than in Gujarat (30° of longitude × 4 minutes).")
+ h("Extreme points")
+ table(["Direction", "Point"],
  ["North", "Indira Col (Siachen, Ladakh)"], ["South (whole country)", "<b>Indira Point</b>, Great Nicobar (about 6°45′ N)"],
  ["South (mainland)", "Kanyakumari (Cape Comorin)"], ["East", "Kibithu area, Anjaw district, Arunachal Pradesh"],
  ["West", "Guhar Moti, Kachchh (Gujarat)"])
+ h("Neighbours")
+ table(["Country", "Border length (approx.)", "Remember"],
  ["<b>Bangladesh</b>", "4,096 km — <b>longest</b>", "States: West Bengal, Assam, Meghalaya, Tripura, Mizoram"],
  ["China", "3,488 km", "<b>McMahon Line</b> in the east; LAC overall"],
  ["Pakistan", "3,323 km", "<b>Radcliffe Line</b> (1947); LoC in J&amp;K"],
  ["Nepal", "1,751 km", "Uttarakhand, UP, Bihar, West Bengal, Sikkim; open border"],
  ["Myanmar", "1,643 km", "Arunachal, Nagaland, Manipur, Mizoram"],
  ["Bhutan", "699 km", "Sikkim, West Bengal, Assam, Arunachal"],
  ["Afghanistan", "106 km — <b>shortest</b>", "Through PoK (Wakhan corridor)"])
+ h("Sea neighbours and channels")
+ ul("<b>Sri Lanka</b> is separated by the <b>Palk Strait</b> and the <b>Gulf of Mannar</b>; <b>Adam's Bridge (Ram Setu)</b> lies between them.",
     "<b>Ten Degree Channel</b> — between Andaman and Nicobar. <b>Nine Degree Channel</b> — Minicoy from the main Lakshadweep group. <b>Eight Degree Channel</b> — Minicoy from the Maldives.",
     "<b>Duncan Passage</b> — South Andaman and Little Andaman. <b>Coco Channel</b> — North Andaman and Myanmar's Coco Islands.")
+ h("States: quick facts")
+ ul("Largest state by area: <b>Rajasthan</b>; smallest: <b>Goa</b>. Largest UT: <b>Ladakh</b>; smallest: <b>Lakshadweep</b>.",
     "Most populous: <b>Uttar Pradesh</b>; least: <b>Sikkim</b>.",
     "Longest coastline (state): <b>Gujarat</b>. Second: <b>Andhra Pradesh</b> by the old figures, <b>Tamil Nadu</b> by the 2024–25 re-measurement.",
     "UP touches the most states: <b>8 states</b> + Delhi.",
     "Coastal states (9): Gujarat, Maharashtra, Goa, Karnataka, Kerala, Tamil Nadu, Andhra Pradesh, Odisha, West Bengal.",
     "Landlocked by other countries on three sides: <b>Tripura</b> (Bangladesh); Sikkim borders three countries (China, Nepal, Bhutan).")
+ trap("The Tropic of Cancer does <b>not</b> pass through Odisha, Bihar or UP. Some older books link IST with Allahabad (Prayagraj), but the 82°30′ E line itself passes through <b>Mirzapur</b>, east of Prayagraj — go with Mirzapur.")
)),
]
