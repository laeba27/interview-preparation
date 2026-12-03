from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 7 — India's Neighbours"
NAV = "Neighbours"

SECTIONS = [

# ---------------------------------------------------------------------------
S("an-location", "India's Location, Land Border and Coastline", (
plain("India is a large country with <b>land on its northern, eastern and western sides</b> and <b>sea on three sides</b> in the south "
      "(Arabian Sea in the west, Bay of Bengal in the east, Indian Ocean in the south). That is why India has two kinds of neighbours: "
      "<b>land neighbours</b> (countries that touch India on the ground) and <b>maritime neighbours</b> (countries we share a sea boundary with).",
      "India has <b>7 land neighbours</b>: Pakistan, Afghanistan, China, Nepal, Bhutan, Myanmar and Bangladesh. "
      "<b>Sri Lanka</b> and the <b>Maldives</b> touch India only by sea.",
      analogy="Picture India as a house: the land border is the compound wall shared with seven neighbours' houses, and the coastline is the long verandah facing the sea, where the neighbours across the water (Sri Lanka, Maldives, Indonesia, Thailand) can be seen.")
+ h("Basic location facts (needed to understand borders)")
+ table(["Fact", "Value", "Why it matters for borders"],
  ["Latitude (mainland)", "8°4′ N to 37°6′ N", "The north lies in the Himalaya and Karakoram — mountain borders with China and Pakistan"],
  ["Longitude", "68°7′ E to 97°25′ E", "The east is hilly Purvanchal — border with Myanmar"],
  ["Area", "32.87 lakh km² (7th largest country)", "India is the largest country of South Asia"],
  ["Northernmost point", "<b>Indira Col</b> (Siachen, Ladakh) — on India's map", "Lies in the Siachen area; see [[an-lines]]"],
  ["Southernmost point", "<b>Indira Point</b>, Great Nicobar (about 6°45′ N)", "Close to Indonesia; see [[an-sea]]"],
  ["Southernmost point of mainland", "Kanyakumari (Cape Comorin)", "Faces Sri Lanka and the Gulf of Mannar"],
  ["Easternmost point", "Near <b>Kibithu</b>, Anjaw district, Arunachal Pradesh", "Close to the India–China–Myanmar tri-junction"],
  ["Westernmost point", "<b>Guhar Moti</b>, Kachchh, Gujarat", "Close to Sir Creek and Pakistan"])
+ h("Land border: 15,106.7 km")
+ p("The Ministry of Home Affairs (MHA), Department of Border Management, gives India's total land border as <b>15,106.7 km</b>. "
    "It is simply the sum of the seven country borders: Bangladesh 4,096.7 + China 3,488 + Pakistan 3,323 + Nepal 1,751 + Myanmar 1,643 + Bhutan 699 + Afghanistan 106 = <b>15,106.7 km</b>. "
    "Many guidebooks round it to <b>about 15,200 km</b>; if both appear in options, choose <b>15,106.7 km</b>.")
+ h("Coastline: the old figure and the new figure")
+ table(["", "Old figure", "New (revised) figure"],
  ["Length", "<b>7,516.6 km</b> (mainland about 6,100 km + islands about 1,416 km)", "<b>11,098.81 km</b> (about 48% more)"],
  ["Made when / by whom", "Measured around 1970–71; used for 50 years in MHA and textbooks", "Re-measured by the <b>National Hydrographic Office</b> with the <b>Survey of India</b>; accepted by the Coastal Protection and Development Advisory Committee; notified by the <b>Ministry of Ports, Shipping and Waterways</b> (circular of <b>29 April 2025</b>); told to Parliament in Dec 2025"],
  ["Method", "Small-scale charts (few bends counted)", "Larger-scale, digital maps that count many more creeks, bays and bends"],
  ["Longest coastline (state)", "Gujarat (1,214.7 km in MHA tables; ~1,600 km in many books)", "<b>Gujarat 2,340.62 km</b>"],
  ["2nd and 3rd", "Andhra Pradesh (973.7), Tamil Nadu (906.9)", "<b>Tamil Nadu 1,068.69</b>, then <b>Andhra Pradesh 1,053.07</b>"])
+ plain("Why did the coast 'grow' with no new land? This is the <b>coastline paradox</b>: a wiggly line gets longer the more closely you measure it. "
        "A rough map draws a bay as one straight stroke; a detailed map follows every bend of it. So the land is the same; only the measuring scale changed.")
+ trap("The new 11,098.81 km figure was <b>re-measured</b>, not gained. Older exam keys still use <b>7,516.6 km</b>. "
       "If the question says 'as per the revised figure / 2025', answer 11,098.81 km; otherwise 7,516.6 km is the standard textbook answer. "
       "West Bengal showed the biggest <b>percentage</b> jump (because the Sundarbans has thousands of creeks).")
+ h("Islands")
+ ul("India has roughly <b>1,382 offshore islands</b> (Survey of India count, widely quoted; a later count is slightly higher at about 1,389 including inshore islands).",
     "<b>Andaman &amp; Nicobar</b> (Bay of Bengal): commonly given as <b>572 islands</b>, of which about <b>38 are inhabited</b>. They are the tops of an undersea mountain chain (continuation of Myanmar's Arakan Yoma).",
     "<b>Lakshadweep</b> (Arabian Sea): <b>36 islands</b>, about <b>10 inhabited</b>; all are <b>coral</b> islands (atolls). Capital: Kavaratti. Minicoy is the southernmost island.",
     "Coastal states: <b>9</b> (Gujarat, Maharashtra, Goa, Karnataka, Kerala, Tamil Nadu, Andhra Pradesh, Odisha, West Bengal). Coastal UTs: <b>4</b> (Dadra &amp; Nagar Haveli and Daman &amp; Diu, Puducherry, Lakshadweep, Andaman &amp; Nicobar).")
+ h("Which states and UTs touch a foreign country?")
+ p("<b>16 states and 2 Union Territories</b> (Jammu &amp; Kashmir and Ladakh) touch an international land border. The full state-by-state list is in [[an-states]].")
+ table(["Group", "States / UTs"],
  ["Touch a foreign land border (16 states)", "Gujarat, Rajasthan, Punjab, Himachal Pradesh, Uttarakhand, Uttar Pradesh, Bihar, West Bengal, Sikkim, Assam, Arunachal Pradesh, Nagaland, Manipur, Mizoram, Tripura, Meghalaya"],
  ["Touch a foreign land border (2 UTs)", "Jammu &amp; Kashmir, Ladakh"],
  ["No international land border (12 states)", "Haryana, Madhya Pradesh, Chhattisgarh, Jharkhand, Odisha, Telangana, Andhra Pradesh, Maharashtra, Goa, Karnataka, Kerala, Tamil Nadu"],
  ["<b>Neither</b> a foreign border <b>nor</b> a coastline (5 states)", "<b>Haryana, Madhya Pradesh, Chhattisgarh, Jharkhand, Telangana</b> (plus Delhi, a UT)"])
+ h("Who guards which border")
+ table(["Border", "Guarding force", "Under"],
  ["Pakistan (International Border) and Bangladesh", "<b>BSF</b> — Border Security Force (1965)", "MHA"],
  ["China (LAC)", "<b>ITBP</b> — Indo-Tibetan Border Police (1962)", "MHA"],
  ["Nepal and Bhutan (open borders)", "<b>SSB</b> — Sashastra Seema Bal", "MHA"],
  ["Myanmar", "<b>Assam Rifles</b> (oldest paramilitary, 1835)", "MHA (operational control: Army)"],
  ["Line of Control (J&amp;K)", "<b>Indian Army</b> (BSF helps)", "Ministry of Defence"],
  ["Coast", "<b>Indian Coast Guard</b> (1977/1978), Navy, state marine police", "Ministry of Defence"])
+ h("The Siliguri Corridor ('Chicken's Neck')")
+ p("A narrow strip of land in <b>West Bengal</b>, only about <b>20–22 km wide</b> at its narrowest, that joins the Northeast to the rest of India. "
    "Nepal lies on its west, Bangladesh on its south, Bhutan to the north, and China's <b>Chumbi valley</b> is close by. This is why Doklam ([[an-disputes]]) matters so much.")
+ key("Nepal and Bhutan are open borders (no visa needed for Indians). Bhutan, Nepal and Afghanistan are <b>landlocked</b>. "
      "Bangladesh is the <b>only</b> land neighbour of India that does <b>not</b> touch China.")
+ key("1. Land border <b>15,106.7 km</b> (MHA); 7 land neighbours.<br>2. Coastline <b>7,516.6 km</b> (old) / <b>11,098.81 km</b> (revised, 2025); Gujarat longest in both.<br>"
      "3. <b>16 states + 2 UTs</b> touch a foreign border.<br>4. Neither border nor coast: Haryana, MP, Chhattisgarh, Jharkhand, Telangana.<br>"
      "5. BSF – Pakistan &amp; Bangladesh; ITBP – China; SSB – Nepal &amp; Bhutan; Assam Rifles – Myanmar.<br>6. Siliguri Corridor (West Bengal) ≈ 20–22 km wide.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-land", "The Seven Land Neighbours: Master Tables", (
plain("Learn the seven land neighbours in <b>descending order of border length</b>: "
      "<b>B</b>angladesh, <b>C</b>hina, <b>P</b>akistan, <b>N</b>epal, <b>M</b>yanmar, <b>B</b>hutan, <b>A</b>fghanistan.",
      analogy="A memory line: '<b>B</b>ig <b>C</b>ats <b>P</b>lay <b>N</b>ear <b>M</b>y <b>B</b>ig <b>A</b>pple' = Bangladesh, China, Pakistan, Nepal, Myanmar, Bhutan, Afghanistan (longest to shortest).")
+ h("Table A — Border length, states and boundary line (MHA figures)")
+ table(["Country", "Border (km)", "Indian states / UTs on that border", "Boundary line / name"],
  ["<b>Bangladesh</b>", "<b>4,096.7</b> — longest", "West Bengal, Assam, Meghalaya, Tripura, Mizoram (5)", "Bengal part of the <b>Radcliffe Line</b> (1947)"],
  ["<b>China</b>", "3,488", "Ladakh (UT), Himachal Pradesh, Uttarakhand, Sikkim, Arunachal Pradesh", "<b>Line of Actual Control (LAC)</b>; <b>McMahon Line</b> in the east"],
  ["<b>Pakistan</b>", "3,323", "Gujarat, Rajasthan, Punjab, J&amp;K (UT), Ladakh (UT)", "<b>Radcliffe Line</b> (International Border) + <b>Line of Control</b> in J&amp;K + <b>AGPL</b> at Siachen"],
  ["<b>Nepal</b>", "1,751", "Uttarakhand, Uttar Pradesh, Bihar, West Bengal, Sikkim (5)", "Mostly fixed by the <b>Treaty of Sugauli</b> (1815–16); open border"],
  ["<b>Myanmar</b>", "1,643", "Arunachal Pradesh, Nagaland, Manipur, Mizoram (4)", "1967 India–Burma boundary agreement; McMahon Line's eastern end"],
  ["<b>Bhutan</b>", "699", "Sikkim, West Bengal, Assam, Arunachal Pradesh (4)", "Open border; Indo-Bhutan treaties 1949 / 2007"],
  ["<b>Afghanistan</b>", "106 — shortest", "Ladakh (UT) — through Gilgit-Baltistan (PoK), along the <b>Wakhan Corridor</b>", "Area under Pakistan's control; India counts it on its map"])
+ h("Table B — Capital, currency, language, parliament")
+ table(["Country", "Capital", "Currency", "Official language(s)", "Parliament"],
  ["Bangladesh", "<b>Dhaka</b>", "<b>Taka</b>", "Bangla (Bengali)", "<b>Jatiya Sangsad</b> (House of the Nation)"],
  ["China", "<b>Beijing</b>", "<b>Renminbi</b> (unit: Yuan)", "Mandarin (Standard Chinese)", "<b>National People's Congress</b>"],
  ["Pakistan", "<b>Islamabad</b>", "Pakistani <b>Rupee</b>", "Urdu (national), English (official)", "<b>Majlis-e-Shoora</b> (National Assembly + Senate)"],
  ["Nepal", "<b>Kathmandu</b>", "Nepalese <b>Rupee</b>", "Nepali", "<b>Federal Parliament</b> (House of Representatives + National Assembly)"],
  ["Myanmar", "<b>Naypyidaw</b> (since 2005–06; earlier Yangon/Rangoon)", "<b>Kyat</b>", "Burmese (Myanmar)", "<b>Pyidaungsu Hluttaw</b>"],
  ["Bhutan", "<b>Thimphu</b>", "<b>Ngultrum</b> (pegged 1:1 to the Indian rupee)", "Dzongkha", "Parliament (Chi Tshog): National Council + National Assembly (<b>Tshogdu</b>)"],
  ["Afghanistan", "<b>Kabul</b>", "<b>Afghani</b>", "Pashto and Dari", "None functioning since 2021 (earlier: Wolesi Jirga + Meshrano Jirga)"])
+ h("Table C — Heads of state and government (as of Nov 2026)")
+ table(["Country", "Head of state", "Head of government", "What changed recently"],
  ["Bangladesh", "President <b>Mirza Fakhrul Islam Alamgir</b> (elected by Parliament 20 Aug 2026)", "Prime Minister <b>Tarique Rahman</b> (BNP; sworn in 17 Feb 2026)",
   "Sheikh Hasina resigned 5 Aug 2024 → interim government under Chief Adviser <b>Muhammad Yunus</b> → election 12 Feb 2026 (BNP won) → President Mohammed Shahabuddin resigned July 2026"],
  ["Nepal", "President <b>Ram Chandra Paudel</b> (since March 2023)", "Prime Minister <b>Balendra (Balen) Shah</b> (Rastriya Swatantra Party; sworn in 27 Mar 2026)",
   "'Gen Z' protests Sept 2025 → <b>Sushila Karki</b> interim PM (Nepal's first woman PM) → election 5 Mar 2026 → Balen Shah, former Kathmandu mayor"],
  ["Myanmar", "President <b>Min Aung Hlaing</b> (elected by Parliament 3 Apr 2026)", "The President also heads the government",
   "Military coup Feb 2021 → phased elections Dec 2025–Jan 2026 → coup leader became President"],
  ["Pakistan", "President <b>Asif Ali Zardari</b> (since March 2024)", "Prime Minister <b>Shehbaz Sharif</b> (since March 2024)", "—"],
  ["China", "President <b>Xi Jinping</b>", "Premier <b>Li Qiang</b> (since March 2023)", "—"],
  ["Bhutan", "King (Druk Gyalpo) <b>Jigme Khesar Namgyel Wangchuck</b> (5th King)", "Prime Minister <b>Tshering Tobgay</b> (since Jan 2024)", "—"],
  ["Afghanistan", "Supreme Leader <b>Hibatullah Akhundzada</b> (Taliban)", "Acting PM <b>Mohammad Hassan Akhund</b>",
   "Taliban took Kabul Aug 2021. India has <b>not formally recognised</b> the Taliban government, but upgraded its Kabul mission to an <b>embassy</b> in Oct 2025"])
+ note("Political posts change. These are as of Nov 2026 — check the news a month before the exam. For India's sea neighbours (Sri Lanka, Maldives) see [[an-sea]].")
+ h("Table D — National symbols that are commonly asked")
+ table(["Country", "National animal", "National sport / game", "Other often-asked symbol"],
  ["Bangladesh", "Royal Bengal Tiger", "<b>Kabaddi</b>", "Flower: water lily (shapla); river Padma = Ganga"],
  ["Pakistan", "<b>Markhor</b> (wild goat)", "Field hockey (traditionally named)", "Bird: chukar partridge"],
  ["Nepal", "<b>Cow</b>", "<b>Volleyball</b> (declared 2017)", "Bird: Danfe (Himalayan monal); only non-rectangular national flag"],
  ["Bhutan", "<b>Takin</b>", "<b>Archery</b>", "'Land of the Thunder Dragon' (Druk Yul); Gross National Happiness"],
  ["China", "Giant panda (unofficial)", "Table tennis (unofficial)", "—"],
  ["Myanmar", "—", "<b>Chinlone</b> (cane ball)", "Old name Burma; separated from British India in <b>1937</b>"],
  ["Afghanistan", "Snow leopard (commonly listed)", "<b>Buzkashi</b> (horse game)", "—"])
+ h("Useful one-line facts")
+ ul("Neighbours that touch <b>both India and China</b>: Pakistan, Afghanistan, Nepal, Bhutan, Myanmar. <b>Bangladesh does not</b> touch China.",
     "Nepal and Bhutan each touch <b>only two</b> countries: India and China.",
     "India surrounds Bangladesh on three sides; Bangladesh's only other land neighbour is <b>Myanmar</b>.",
     "Myanmar is India's gateway to South-East Asia ('<b>Act East</b>' policy); it is a member of ASEAN and BIMSTEC but <b>not of SAARC</b>.",
     "Afghanistan is the <b>newest SAARC member</b> (2007); see [[an-groups]].")
+ trap("The <b>106 km</b> Afghanistan border is in the part of Ladakh that is under <b>Pakistan's control</b> (Gilgit-Baltistan). India does not physically touch Afghanistan today, but on India's official map it is a neighbour. "
       "The <b>Durand Line</b> is the Pakistan–Afghanistan border, <b>not</b> an India border.")
+ trap("Bhutan's currency is the <b>Ngultrum</b>, Myanmar's the <b>Kyat</b>, Bangladesh's the <b>Taka</b>, Afghanistan's the <b>Afghani</b>. China's currency is the <b>Renminbi</b>; the <b>Yuan</b> is its unit — both answers can appear, pick Renminbi if both are options with 'official name'.")
+ key("1. Order by length: Bangladesh &gt; China &gt; Pakistan &gt; Nepal &gt; Myanmar &gt; Bhutan &gt; Afghanistan.<br>"
      "2. Capitals: Dhaka, Beijing, Islamabad, Kathmandu, <b>Naypyidaw</b>, Thimphu, Kabul.<br>"
      "3. Currencies: Taka, Renminbi/Yuan, Rupee, Rupee, Kyat, Ngultrum, Afghani.<br>"
      "4. Parliaments: Jatiya Sangsad, NPC, Majlis-e-Shoora, Federal Parliament, Pyidaungsu Hluttaw, Tshogdu.<br>"
      "5. Bangladesh PM Tarique Rahman, Nepal PM Balen Shah, Myanmar President Min Aung Hlaing (all 2026 changes).<br>"
      "6. Bhutan: national animal Takin, sport archery; Nepal: cow, volleyball; Bangladesh: tiger, kabaddi; Pakistan: markhor.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-states", "State-by-State Border Table", (
plain("Exams love to flip the question: instead of 'which states touch Nepal?', they ask 'which countries does Sikkim touch?'. "
      "This section lists every border state from <b>west to east</b> with the countries it touches.",
      analogy="Walk along India's land border starting at the Rann of Kutch in Gujarat and ending at the Bay of Bengal near the Sundarbans — every state you cross appears below in that order.")
+ table(["State / UT (west → east)", "Neighbour countries", "Approx. length (km)", "Hook to remember"],
  ["Gujarat", "Pakistan", "~506", "Sir Creek and the Rann of Kutch"],
  ["Rajasthan", "Pakistan", "~1,170", "<b>Longest stretch of the India–Pakistan International Border</b> (Thar desert)"],
  ["Punjab", "Pakistan", "~425–553 (sources differ)", "Attari–Wagah, Kartarpur corridor"],
  ["Jammu &amp; Kashmir (UT)", "Pakistan", "~1,222 incl. the LoC", "IB in the Jammu sector + Line of Control"],
  ["<b>Ladakh (UT)</b>", "<b>China, Pakistan, Afghanistan</b> (3)", "China 1,597; Afghanistan 106", "Longest India–China stretch; LoC in Kargil; Siachen; Wakhan"],
  ["Himachal Pradesh", "China", "200", "Shipki La; Sutlej enters here"],
  ["Uttarakhand", "China, Nepal (2)", "China 345; Nepal ~275", "Lipulekh, Kalapani; river Kali/Mahakali is the Nepal border"],
  ["Uttar Pradesh", "Nepal", "~551", "Terai belt; Sunauli–Bhairahawa crossing"],
  ["Bihar", "Nepal", "~726", "<b>Longest India–Nepal border</b> (by most sources); Raxaul–Birgunj"],
  ["<b>West Bengal</b>", "<b>Bangladesh, Nepal, Bhutan</b> (3)", "Bangladesh 2,216.7; Bhutan 183; Nepal ~100", "<b>Longest border of any state with any country</b> (with Bangladesh)"],
  ["<b>Sikkim</b>", "<b>China, Nepal, Bhutan</b> (3)", "China 220; Nepal ~99; Bhutan 32", "Nathu La; Kanchenjunga on the Nepal side; touches only one Indian state (West Bengal)"],
  ["Assam", "Bangladesh, Bhutan (2)", "Bhutan 267; Bangladesh 263", "Longest India–Bhutan border; shortest India–Bangladesh border"],
  ["<b>Arunachal Pradesh</b>", "<b>China, Bhutan, Myanmar</b> (3)", "China 1,126; Myanmar 520; Bhutan 217", "McMahon Line; longest India–Myanmar border"],
  ["Nagaland", "Myanmar", "215", "Saramati peak on the border"],
  ["Manipur", "Myanmar", "398", "Moreh–Tamu crossing"],
  ["Mizoram", "Myanmar, Bangladesh (2)", "Myanmar 510; Bangladesh 318", "Only state touching both Myanmar and Bangladesh"],
  ["Tripura", "Bangladesh", "856", "Bangladesh surrounds it on three sides"],
  ["Meghalaya", "Bangladesh", "443", "Dawki–Tamabil crossing"])
+ note("MHA gives only the total for Nepal (1,751 km) and Pakistan (3,323 km); the state splits for those two are approximate and differ between books. The China, Bangladesh, Myanmar and Bhutan splits above add up exactly to the MHA totals.")
+ h("Country → longest and shortest Indian stretch")
+ table(["Country", "Longest with", "Shortest with", "No. of Indian states / UTs"],
  ["Bangladesh (4,096.7)", "<b>West Bengal</b> (2,216.7)", "Assam (263)", "5 states"],
  ["China (3,488)", "<b>Ladakh</b> (1,597); among states: <b>Arunachal</b> (1,126)", "Himachal Pradesh (200)", "4 states + 1 UT"],
  ["Pakistan (3,323)", "<b>Rajasthan</b> on the International Border (J&amp;K is longer only if the LoC is counted)", "Punjab / Gujarat (sources differ)", "3 states + 2 UTs"],
  ["Nepal (1,751)", "<b>Bihar</b> (~726)", "Sikkim (~99)", "5 states"],
  ["Myanmar (1,643)", "<b>Arunachal Pradesh</b> (520), Mizoram a close second (510)", "Nagaland (215)", "4 states"],
  ["Bhutan (699)", "<b>Assam</b> (267)", "Sikkim (32)", "4 states"],
  ["Afghanistan (106)", "Ladakh only", "—", "1 UT"])
+ h("Small lists that come up again and again")
+ ul("States touching <b>3 countries</b>: <b>West Bengal</b> (Bangladesh, Nepal, Bhutan), <b>Sikkim</b> (China, Nepal, Bhutan), <b>Arunachal Pradesh</b> (China, Bhutan, Myanmar). UT: <b>Ladakh</b> (China, Pakistan, Afghanistan).",
     "States touching <b>2 countries</b>: Uttarakhand (China, Nepal), Assam (Bangladesh, Bhutan), Mizoram (Bangladesh, Myanmar).",
     "States touching <b>Nepal</b>: Uttarakhand, UP, Bihar, West Bengal, Sikkim — memory: '<b>U-U-B-W-S</b>'. Himachal Pradesh does <b>not</b> touch Nepal.",
     "States touching <b>Bhutan</b>: Sikkim, West Bengal, Assam, Arunachal — 'SWAA'.",
     "States touching <b>Myanmar</b>: Arunachal, Nagaland, Manipur, Mizoram — '<b>ANMM</b>'. Tripura and Meghalaya do <b>not</b> touch Myanmar.",
     "States touching <b>Bangladesh</b>: West Bengal, Assam, Meghalaya, Tripura, Mizoram — 'We Are Making Their Map'.",
     "All <b>eight Northeastern states</b> (the Seven Sisters + Sikkim) have an international border: Arunachal, Assam, Meghalaya, Manipur, Mizoram, Nagaland, Tripura and Sikkim.")
+ trap("Himachal Pradesh touches <b>China only</b> (not Pakistan, not Nepal). Uttar Pradesh touches <b>Nepal only</b>. Punjab touches <b>Pakistan only</b>. Many options mix these up.")
+ trap("Since 2019 Ladakh is a separate UT. Most of the old 'J&amp;K–China border' (1,597 km) is now the <b>Ladakh</b>–China border. The Afghanistan border is also in Ladakh on India's map.")
+ key("1. West Bengal, Sikkim, Arunachal (and UT Ladakh) touch 3 countries each.<br>"
      "2. Longest state–country border: <b>West Bengal–Bangladesh</b> (2,216.7 km).<br>"
      "3. Longest with China: Ladakh (UT) / Arunachal (state); with Nepal: Bihar; with Bhutan: Assam; with Myanmar: Arunachal; with Pakistan (IB): Rajasthan.<br>"
      "4. Mizoram is the only state touching both Bangladesh and Myanmar.<br>"
      "5. Sikkim touches 3 countries but only 1 Indian state (West Bengal).<br>"
      "6. Every Northeastern state has an international border.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-lines", "Boundary Lines: Who Drew Them and When", (
plain("A <b>boundary line</b> is the line that separates two countries. Some were drawn by British officials before 1947; "
      "others are <b>ceasefire lines</b> — places where armies stopped fighting, which later became working borders.",
      analogy="A boundary line is like a property line on a land deed. A ceasefire line is more like the spot where two people stopped arguing and each kept what was in his hand — it works, but neither fully accepts it.")
+ h("Master table")
+ table(["Line", "Between", "Drawn / fixed by", "Year", "Key point"],
  ["<b>Radcliffe Line</b>", "India–Pakistan and India–Bangladesh (then East Pakistan)", "<b>Sir Cyril Radcliffe</b>, chairman of the Punjab and Bengal Boundary Commissions", "Award published <b>17 Aug 1947</b>", "Drawn in about 5 weeks; he had never visited India before"],
  ["<b>Durand Line</b>", "Afghanistan–Pakistan (then British India)", "<b>Sir Mortimer Durand</b> and Afghan Amir <b>Abdur Rahman Khan</b>", "<b>1893</b>", "About 2,640 km; Afghanistan has never fully accepted it; not an India border today"],
  ["<b>McMahon Line</b>", "India–China (Tibet), eastern sector", "<b>Sir Henry McMahon</b> (British India) with Tibet's <b>Lonchen Shatra</b>", "<b>Simla Convention, 1914</b>", "China's delegate (Ivan Chen) did not sign the final deal; China rejects the line. Runs from Bhutan to the Myanmar tri-junction"],
  ["<b>Line of Control (LoC)</b>", "India–Pakistan in J&amp;K", "Ceasefire Line by the <b>Karachi Agreement (27 July 1949)</b>; renamed LoC by the <b>Simla Agreement (2 July 1972)</b>", "1949 / 1972", "About 740 km (some sources ~776 km); ends at point <b>NJ9842</b>"],
  ["<b>Line of Actual Control (LAC)</b>", "India–China, whole border", "Not drawn on an agreed map; the line where each side actually holds ground after the <b>1962 war</b>", "1962 onward", "India counts it as 3,488 km; China says about 2,000 km"],
  ["<b>AGPL</b> (Actual Ground Position Line)", "India–Pakistan in the <b>Siachen</b> area", "Positions held after India's <b>Operation Meghdoot</b> (13 April 1984)", "1984", "About 110 km, from NJ9842 north to Indira Col along the <b>Saltoro Ridge</b>"],
  ["<b>International Border (IB)</b>", "India–Pakistan in Gujarat, Rajasthan, Punjab and Jammu", "Radcliffe Line", "1947", "Pakistan calls the Jammu stretch the 'Working Boundary'; India calls it IB"],
  ["<b>Johnson Line</b>", "Ladakh–Xinjiang (Aksai Chin)", "<b>W. H. Johnson</b>, Survey of India", "<b>1865</b>", "Puts Aksai Chin inside Kashmir — basis of India's claim"],
  ["<b>Macartney–MacDonald Line</b>", "Ladakh–Xinjiang", "British proposal to China", "<b>1899</b>", "Leaves most of Aksai Chin with China; China never replied"])
+ h("Radcliffe Line in a little more detail")
+ ul("Two boundary commissions were set up in 1947 — <b>Punjab</b> and <b>Bengal</b> — both chaired by Radcliffe.",
     "The award was ready before 15 August but published on <b>17 August 1947</b>, two days after independence.",
     "The western part is today's India–Pakistan IB; the eastern part is today's India–<b>Bangladesh</b> border (Bangladesh became independent in <b>1971</b>).",
     "Sylhet (Assam) went to East Pakistan after a <b>referendum</b> (1947) — except most of Karimganj, which stayed in India (Karimganj district was renamed <b>Sribhumi</b> in 2024).")
+ h("LAC: three sectors")
+ table(["Sector", "Indian territory", "Length (km)", "Hot spots"],
  ["<b>Western</b>", "Ladakh", "<b>1,597</b>", "Aksai Chin, Galwan, Pangong Tso, Depsang, Demchok, Hot Springs"],
  ["<b>Middle</b> (Central)", "Himachal Pradesh, Uttarakhand", "<b>545</b>", "Barahoti (Uttarakhand) — least tense sector"],
  ["<b>Eastern</b>", "Sikkim, Arunachal Pradesh", "<b>1,346</b>", "McMahon Line, Tawang, Yangtse, Asaphila; Doklam near the Sikkim tri-junction"])
+ p("Sum: 1,597 + 545 + 1,346 = <b>3,488 km</b>. The eastern sector (Sikkim + Arunachal = 220 + 1,126) is largely the <b>McMahon Line</b>; Sikkim's border with Tibet was fixed earlier by the <b>Anglo-Chinese Convention of 1890</b>, which China accepts.")
+ h("Siachen, NJ9842 and the AGPL")
+ ul("The 1949 and 1972 agreements took the line only up to grid point <b>NJ9842</b> and then said it ran 'thence north to the glaciers' — the area beyond was left vague.",
     "In <b>April 1984</b> India launched <b>Operation Meghdoot</b> and took the <b>Saltoro Ridge</b>, west of the Siachen Glacier.",
     "<b>Siachen Glacier</b> (about 76 km long) is in the <b>Karakoram</b> range, Ladakh; it is the world's highest battlefield and the source of the <b>Nubra</b> river.",
     "<b>Indira Col</b>, at the top of the glacier, is India's northernmost point.")
+ trap("<b>McMahon Line</b> = 1914, India–<b>China</b> (east). <b>Durand Line</b> = 1893, <b>Afghanistan–Pakistan</b>. <b>Radcliffe Line</b> = 1947, India–Pakistan/Bangladesh. "
       "A favourite match-the-following: McMahon–Simla–Arunachal; Durand–Kabul–Afghanistan; Radcliffe–Partition–Punjab/Bengal.")
+ trap("The LoC came from the <b>Karachi Agreement 1949</b> (as Ceasefire Line) and was renamed by the <b>Simla Agreement 1972</b> — <b>not</b> by the Tashkent Declaration (1966). Simla was signed by <b>Indira Gandhi and Zulfikar Ali Bhutto</b>.")
+ key("1. Radcliffe Line — Sir Cyril Radcliffe — published 17 Aug 1947.<br>"
      "2. Durand Line — Sir Mortimer Durand — 1893 — Pakistan–Afghanistan.<br>"
      "3. McMahon Line — Sir Henry McMahon — Simla Convention 1914 — India–China (Arunachal).<br>"
      "4. LoC — Karachi 1949 → Simla 1972; ends at NJ9842.<br>"
      "5. LAC sectors: Western 1,597 (Ladakh), Middle 545 (HP + UK), Eastern 1,346 (Sikkim + Arunachal).<br>"
      "6. AGPL — Siachen — Operation Meghdoot 1984 — Saltoro Ridge.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-sea", "Maritime Neighbours, Straits and Channels", (
plain("A <b>maritime neighbour</b> is a country with which India shares a <b>sea boundary</b>. India has fixed sea boundaries by agreement with most of them. "
      "Between islands lie <b>channels</b> — stretches of sea named after the line of latitude they lie on (Ten Degree, Nine Degree, Eight Degree).",
      analogy="If land borders are walls, sea boundaries are invisible lines drawn on water — like lanes painted on a swimming pool. Channels are the gaps between the 'islands' in that pool.")
+ h("India's maritime neighbours")
+ table(["Country", "Capital", "Currency", "Sea link with India", "Head (as of Nov 2026)"],
  ["<b>Sri Lanka</b>", "<b>Sri Jayawardenepura Kotte</b> (legislative); <b>Colombo</b> (commercial/executive)", "Sri Lankan <b>Rupee</b>", "Palk Strait, Gulf of Mannar; boundary agreements 1974 and 1976", "President <b>Anura Kumara Dissanayake</b> (since Sept 2024); PM <b>Harini Amarasuriya</b>"],
  ["<b>Maldives</b>", "<b>Malé</b>", "<b>Rufiyaa</b>", "Eight Degree Channel separates it from Minicoy (Lakshadweep); boundary agreement 1976", "President <b>Mohamed Muizzu</b> (since Nov 2023)"],
  ["<b>Indonesia</b>", "<b>Jakarta</b> (a new capital, <b>Nusantara</b>, is being built in Borneo)", "<b>Rupiah</b>", "Great Channel (Six Degree Channel) between Great Nicobar and Sumatra; boundary agreement 1974", "President <b>Prabowo Subianto</b> (since Oct 2024)"],
  ["<b>Thailand</b>", "<b>Bangkok</b>", "<b>Baht</b>", "Andaman Sea; boundary agreement 1978 (India–Thailand–Indonesia tri-junction also 1978)", "—"],
  ["<b>Myanmar</b>", "Naypyidaw", "Kyat", "<b>Coco Channel</b>; Coco Islands lie just north of North Andaman", "See [[an-land]]"],
  ["<b>Bangladesh</b>", "Dhaka", "Taka", "Bay of Bengal; boundary set by an international tribunal in <b>2014</b>", "See [[an-land]]"],
  ["<b>Pakistan</b>", "Islamabad", "Rupee", "Arabian Sea; depends on the unresolved <b>Sir Creek</b> ([[an-disputes]])", "See [[an-land]]"])
+ h("India and Sri Lanka: Palk Strait, Gulf of Mannar, Ram Setu, Katchatheevu")
+ table(["Feature", "What it is"],
  ["<b>Palk Strait</b>", "Narrow sea between <b>Tamil Nadu</b> and the <b>Jaffna</b> (Northern) region of Sri Lanka; about 53–80 km wide. It links the Bay of Bengal (north-east) with Palk Bay (south-west). Named after Robert Palk, a Madras Governor (1755–63)"],
  ["<b>Palk Bay</b>", "The shallow bay north of Ram Setu, between the two coasts"],
  ["<b>Gulf of Mannar</b>", "Sea <b>south</b> of Ram Setu; India's first <b>marine biosphere reserve</b> (1989); coral reefs, dugongs (sea cows)"],
  ["<b>Adam's Bridge / Ram Setu</b>", "A chain of limestone shoals about 48 km long between <b>Pamban (Rameswaram) Island</b> in India and <b>Mannar Island</b> in Sri Lanka; separates Palk Bay from the Gulf of Mannar"],
  ["<b>Katchatheevu</b>", "Small uninhabited island (about 1.15 km²) in the Palk Strait, north-east of Rameswaram. India accepted it as Sri Lankan in the <b>1974 agreement</b> (Indira Gandhi – Sirimavo Bandaranaike). St Anthony's church there holds an annual festival Indian pilgrims may attend"],
  ["<b>Wadge Bank</b>", "Rich fishing ground near <b>Kanyakumari</b>; recognised as Indian by the <b>1976</b> agreement"],
  ["<b>Pamban Bridge</b>", "Joins Rameswaram island to the mainland; the <b>new Pamban rail bridge</b> (India's first vertical-lift sea bridge) opened in April 2025"])
+ h("Channels in the Indian Ocean (west to east)")
+ table(["Channel", "Separates", "Remember"],
  ["<b>Nine Degree Channel</b>", "<b>Minicoy</b> from the main Lakshadweep group (Kalpeni etc.)", "Both sides Indian"],
  ["<b>Eight Degree Channel</b>", "<b>Minicoy</b> (India) from the <b>Maldives</b>", "India–Maldives sea gap"],
  ["<b>Duncan Passage</b>", "South Andaman from Little Andaman", "Both sides Indian"],
  ["<b>Ten Degree Channel</b>", "<b>Andaman</b> group (Little Andaman) from <b>Nicobar</b> group (Car Nicobar)", "Both sides Indian; about 150 km wide"],
  ["<b>Coco Channel</b>", "North Andaman (India) from <b>Coco Islands</b> (Myanmar)", "India–Myanmar sea gap; Coco Islands are barely about 20 km from India's Landfall Island"],
  ["<b>Great Channel / Six Degree Channel</b>", "Great Nicobar (India) from Sumatra (Indonesia)", "Indira Point to Indonesia's <b>Rondo Island</b> ≈ <b>145 km</b> (books give 145–163 km); busy shipping lane to the Malacca Strait"])
+ h("Other sea facts")
+ ul("<b>Coco Islands</b> belong to <b>Myanmar</b>; the British ran them from Burma, and they stayed with Burma when it was separated from British India in 1937. They are close to India's Andamans and lie on the route to the Malacca Strait.",
     "<b>New Moore / South Talpatti</b> island, at the mouth of the Hariabhanga river (West Bengal–Bangladesh), was claimed by both; it has since <b>sunk</b>. The India–Bangladesh sea boundary was fixed by the <b>Permanent Court of Arbitration in 2014</b> (Bangladesh got about 19,467 km² of the 25,602 km² disputed area).",
     "India's <b>EEZ</b> (Exclusive Economic Zone) runs <b>200 nautical miles</b> from the coast; territorial waters <b>12 nautical miles</b>; contiguous zone 24 nautical miles (UNCLOS 1982).",
     "<b>Operation Cactus</b> (1988): Indian forces stopped a coup attempt in the <b>Maldives</b>.",
     "<b>Indo-Sri Lanka Accord</b> (29 July 1987, Rajiv Gandhi – J. R. Jayewardene) → Indian Peace Keeping Force (IPKF) in Sri Lanka; led to Sri Lanka's 13th Amendment (provincial councils).")
+ trap("Ten Degree Channel = Andaman vs <b>Nicobar</b> (both Indian). Eight Degree = Minicoy vs <b>Maldives</b>. Nine Degree = Minicoy vs <b>Lakshadweep main islands</b>. The number does <b>not</b> tell you which countries — learn the pairs.")
+ trap("Sri Lanka's official capital is <b>Sri Jayawardenepura Kotte</b>, not Colombo (Colombo is the largest city and commercial capital). "
       "Maldives' currency is the <b>Rufiyaa</b>, Indonesia's the <b>Rupiah</b> — do not mix them up. Rupee countries nearby: India, Pakistan, Nepal, Sri Lanka, Mauritius, Seychelles.")
+ key("1. Palk Strait: Tamil Nadu ↔ Jaffna (Sri Lanka). Gulf of Mannar lies south of Ram Setu.<br>"
      "2. Ram Setu: Pamban (Rameswaram) ↔ Mannar Island.<br>"
      "3. Katchatheevu → Sri Lanka by the <b>1974</b> agreement; Wadge Bank → India by the 1976 agreement.<br>"
      "4. Ten Degree: Andaman–Nicobar; Nine Degree: Minicoy–Lakshadweep; Eight Degree: Minicoy–Maldives; Coco Channel: Andaman–Coco Is. (Myanmar).<br>"
      "5. Indira Point ↔ Indonesia (Rondo Island) ≈ 145 km.<br>"
      "6. Sri Lanka capital: Sri Jayawardenepura Kotte; Maldives: Malé, Rufiyaa.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-passes", "Mountain Passes, Shared Peaks and Shared Rivers", (
plain("A <b>mountain pass</b> (in Tibetan/Ladakhi, <b>'La'</b> means pass) is a low gap between mountains through which a road or trade route can cross. "
      "Most of India's northern border runs over the Himalaya and Karakoram, so passes decide where trade, pilgrims and armies can move.",
      analogy="If the Himalaya is a huge wall, the passes are its gates. Whoever controls a gate controls who comes in.")
+ h("Passes on or near the border (west → east)")
+ table(["Pass", "State / UT", "Connects / leads to", "Why it is famous"],
  ["<b>Karakoram Pass</b>", "Ladakh", "Ladakh ↔ <b>Xinjiang (China)</b>", "Old Silk Road caravan route; near Daulat Beg Oldi"],
  ["<b>Khardung La</b>", "Ladakh", "Leh ↔ <b>Nubra</b> and Shyok valleys (internal)", "Road towards Siachen; once called the highest motorable pass"],
  ["<b>Umling La</b>", "Ladakh", "Internal road near Demchok", "<b>World's highest motorable road</b> (about 5,800 m; built by BRO)"],
  ["Chang La", "Ladakh", "Leh ↔ <b>Pangong Tso</b> (internal)", "Route to the Pangong lake on the LAC"],
  ["<b>Zoji La</b>", "Ladakh (at the J&amp;K border)", "<b>Srinagar ↔ Kargil / Leh</b> (NH-1)", "Gateway of Ladakh; Zojila road tunnel being built under it"],
  ["<b>Banihal</b>", "Jammu &amp; Kashmir", "Jammu ↔ Srinagar, across the <b>Pir Panjal</b>", "<b>Jawahar Tunnel</b> (1956) and newer road and rail tunnels"],
  ["Pir Panjal Pass", "Jammu &amp; Kashmir", "Poonch/Rajouri ↔ Kashmir (Mughal Road)", "Old Mughal route"],
  ["<b>Shipki La</b>", "Himachal Pradesh (Kinnaur)", "Himachal ↔ <b>Tibet (China)</b>", "<b>Sutlej enters India here</b>; border-trade point"],
  ["<b>Rohtang</b>", "Himachal Pradesh", "Kullu ↔ Lahaul–Spiti (internal)", "<b>Atal Tunnel</b> (9.02 km, opened Oct 2020) bypasses it"],
  ["<b>Baralacha La</b>", "Himachal Pradesh", "Lahaul ↔ Ladakh (Manali–Leh road)", "Rivers Chandra and Bhaga rise nearby"],
  ["<b>Lipulekh</b>", "Uttarakhand (Pithoragarh)", "Uttarakhand ↔ <b>Tibet</b> (Taklakot)", "<b>Kailash–Mansarovar Yatra</b>; near India–Nepal–China tri-junction; Nepal claims it"],
  ["<b>Mana</b>", "Uttarakhand (Chamoli)", "Uttarakhand ↔ Tibet", "Near Badrinath; Mana is now called the 'first village' of India"],
  ["<b>Niti</b>", "Uttarakhand (Chamoli)", "Uttarakhand ↔ Tibet", "Old trade route"],
  ["<b>Nathu La</b>", "Sikkim", "Sikkim (Gangtok) ↔ <b>Chumbi valley, Tibet</b>", "Border trade reopened <b>2006</b>; Kailash yatra route since 2015; 1967 clash"],
  ["<b>Jelep La</b>", "Sikkim", "Sikkim ↔ Chumbi valley (Lhasa route)", "Old Kalimpong–Lhasa trade route"],
  ["<b>Se La</b>", "Arunachal Pradesh", "Road to Tawang (internal)", "<b>Sela Tunnel</b> opened March 2024"],
  ["<b>Bomdi La</b>", "Arunachal Pradesh (West Kameng)", "Exam books: Arunachal ↔ <b>Lhasa (Tibet)</b>", "On the Tezpur–Tawang road; the actual border crossing beyond Tawang is <b>Bum La</b>"],
  ["Bum La", "Arunachal Pradesh (Tawang)", "Tawang ↔ Tibet", "Chinese troops came through here in 1962"],
  ["<b>Diphu Pass</b>", "Arunachal Pradesh", "India–<b>China–Myanmar</b> tri-junction", "Eastern end of the McMahon Line"],
  ["<b>Pangsau Pass</b>", "Arunachal Pradesh (Changlang)", "India ↔ <b>Myanmar</b>", "<b>Stilwell (Ledo) Road</b> of World War II"])
+ h("Border trade points with China")
+ p("India–China border trade runs through three passes: <b>Lipulekh</b> (Uttarakhand), <b>Shipki La</b> (Himachal) and <b>Nathu La</b> (Sikkim). Trade stopped in 2020 (Covid and Galwan); in <b>August 2025</b> the two countries agreed to reopen it. "
    "The Kailash–Mansarovar Yatra (via Lipulekh and Nathu La) resumed in <b>2025</b>.")
+ h("Peaks on or near the borders")
+ table(["Peak", "Height", "Location / border", "Exam angle"],
  ["<b>K2</b> (Godwin-Austen)", "8,611 m", "Karakoram; Gilgit-Baltistan (PoK)–Xinjiang (China)", "India counts it as <b>India's highest peak</b> (on India's map); 2nd highest in the world"],
  ["<b>Kanchenjunga</b>", "8,586 m", "<b>Sikkim–Nepal</b> border", "Highest peak <b>actually in India's control</b>; 3rd highest in the world"],
  ["<b>Mount Everest</b>", "8,849 m (2020 Nepal–China joint measure)", "<b>Nepal–China (Tibet)</b> border", "Does <b>not</b> touch India. Nepali name <b>Sagarmatha</b>; Tibetan <b>Chomolungma</b>"],
  ["<b>Nanda Devi</b>", "7,816 m", "Uttarakhand (fully inside India)", "Highest peak <b>entirely within</b> India"],
  ["Kamet", "7,756 m", "Uttarakhand, near Tibet", "—"],
  ["Kangto", "about 7,060 m", "Arunachal Pradesh, near the China border", "Highest peak of Arunachal"],
  ["<b>Saramati</b>", "3,826 m", "<b>Nagaland–Myanmar</b> border", "Highest peak of Nagaland"],
  ["Sandakphu", "3,636 m", "West Bengal–Nepal border (Singalila ridge)", "Highest point of West Bengal; view of Everest and Kanchenjunga"])
+ h("Shared rivers")
+ table(["Neighbour", "Rivers", "Key facts"],
  ["<b>China (Tibet)</b>", "Brahmaputra, Sutlej, Indus", "Brahmaputra = <b>Yarlung Tsangpo</b> in Tibet → <b>Siang/Dihang</b> in Arunachal → Brahmaputra in Assam. Sutlej rises near <b>Rakas Tal</b>, enters at Shipki La. Indus rises near Mansarovar and enters Ladakh near Demchok. China began a giant dam on the lower Yarlung Tsangpo (Medog) in July 2025"],
  ["<b>Nepal</b>", "Kosi, Gandak, Ghaghara, Sharda/Mahakali, Mechi, Bagmati, Rapti", "<b>Kosi</b> = 'Sorrow of Bihar'. Gandak = Narayani in Nepal. Ghaghara = Karnali. <b>Mahakali (Kali/Sharda)</b> forms the <b>western</b> India–Nepal border; <b>Mechi</b> forms part of the <b>eastern</b> border"],
  ["<b>Bhutan</b>", "Manas, Sankosh, Raidak, Torsa, Jaldhaka", "Flow south into Assam/West Bengal and join the Brahmaputra. <b>Manas</b> NP (Assam) faces Royal Manas NP (Bhutan). Bhutan's big hydro projects (Chukha, Tala, Mangdechhu) sell power to India"],
  ["<b>Bangladesh</b>", "54 shared rivers, incl. Ganga, Brahmaputra, Teesta, Barak, Feni", "Ganga = <b>Padma</b>; Brahmaputra = <b>Jamuna</b>; combined flow = <b>Meghna</b>. Barak splits into <b>Surma</b> and <b>Kushiyara</b>. <b>Teesta</b> rises in Sikkim, flows through West Bengal into Bangladesh. Joint Rivers Commission since 1972"],
  ["<b>Pakistan</b>", "Indus, Jhelum, Chenab, Ravi, Sutlej (+ Beas)", "Covered by the Indus Waters Treaty ([[an-treaties]]). <b>Beas</b> joins the Sutlej at <b>Harike</b> inside India — it never enters Pakistan"],
  ["<b>Myanmar</b>", "Kaladan, Tiau", "Kaladan (Chhimtuipui) flows from Mizoram into Myanmar — used by the Kaladan project ([[an-links]]). <b>Tiau</b> river forms part of the Mizoram–Myanmar border"])
+ trap("Everest is on the <b>Nepal–China</b> border, not on India's border. Kanchenjunga is on the <b>India (Sikkim)–Nepal</b> border. "
       "'Highest peak of India' = <b>K2</b> on India's map, <b>Kanchenjunga</b> if the question says 'in Indian control', <b>Nanda Devi</b> if it says 'entirely within India'.")
+ trap("Bomdi La is in <b>Arunachal Pradesh</b> (not Sikkim); Nathu La and Jelep La are in <b>Sikkim</b>; Shipki La is in <b>Himachal</b>; Lipulekh, Mana and Niti are in <b>Uttarakhand</b>; Zoji La and Khardung La are in <b>Ladakh</b>.")
+ key("1. Karakoram Pass: Ladakh ↔ Xinjiang. Khardung La: Leh ↔ Nubra.<br>"
      "2. Zoji La: Srinagar ↔ Leh. Banihal: Jammu ↔ Srinagar (Jawahar Tunnel).<br>"
      "3. Shipki La: HP ↔ Tibet, Sutlej enters. Lipulekh: Uttarakhand ↔ Tibet, Kailash yatra.<br>"
      "4. Nathu La &amp; Jelep La: Sikkim ↔ Chumbi valley. Bomdi La / Se La: Arunachal (Tawang road).<br>"
      "5. Pangsau: Arunachal ↔ Myanmar (Stilwell Road). Diphu: India–China–Myanmar tri-junction.<br>"
      "6. Kanchenjunga: Sikkim–Nepal. Everest: Nepal–China. Saramati: Nagaland–Myanmar.<br>"
      "7. Mahakali = western India–Nepal border; Mechi = eastern. Brahmaputra = Yarlung Tsangpo / Siang / Jamuna.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-disputes", "Disputed Areas Explained Simply", (
plain("A <b>disputed area</b> is land (or sea) that two countries both claim. India's official map shows all of the old princely state of Jammu &amp; Kashmir as Indian, so some parts India claims are actually held by Pakistan or China.",
      analogy="Think of two neighbours who both have old papers saying a strip of the garden belongs to them. One is standing on it; the other keeps showing his papers. Exams ask: which strip, who stands on it, which paper each side shows.")
+ h("Master table")
+ table(["Area", "Between", "Who holds it now", "In simple words"],
  ["<b>Aksai Chin</b>", "India–China", "China (since the 1950s; confirmed by the 1962 war)", "High, cold desert in eastern Ladakh, about <b>38,000 km²</b>. China built a road (Xinjiang–Tibet highway, G219) through it in the 1950s. India's claim rests on the Johnson Line (1865)"],
  ["<b>Shaksgam Valley</b> (Trans-Karakoram Tract)", "India–China–Pakistan", "China", "About <b>5,180 km²</b> north of the Karakoram, handed by Pakistan to China in the <b>1963 Sino-Pakistan Boundary Agreement</b>. India says Pakistan had no right to give it"],
  ["<b>PoK and Gilgit-Baltistan</b>", "India–Pakistan", "Pakistan", "About <b>78,000 km²</b> of old J&amp;K held by Pakistan since 1947–48. On India's map: Muzaffarabad/Mirpur area in J&amp;K UT; Gilgit-Baltistan in Ladakh UT. The China–Pakistan Economic Corridor (CPEC) passes through it — India objects"],
  ["<b>Siachen / Saltoro</b>", "India–Pakistan", "India (since 1984)", "Line beyond NJ9842 was never drawn; India holds the Saltoro Ridge. See [[an-lines]]"],
  ["<b>Sir Creek</b>", "India–Pakistan", "Unresolved", "A <b>96 km</b> tidal estuary in the <b>Rann of Kutch</b> between <b>Gujarat</b> and <b>Sindh</b>. Pakistan says the border is the creek's east bank; India says the <b>mid-channel (thalweg)</b>. Important for fixing the sea boundary and EEZ"],
  ["<b>Kalapani–Lipulekh–Limpiyadhura</b>", "India–Nepal", "India (Pithoragarh, Uttarakhand)", "The Sugauli Treaty (1816) made the <b>Kali river</b> the border, but the two sides disagree on which stream is the river's source. Nepal issued a <b>new political map in May 2020</b> showing the area as Nepali (and amended its constitution in June 2020) after India opened the road to Lipulekh"],
  ["<b>Susta</b>", "India–Nepal", "Disputed", "Area in West Champaran (Bihar) where the <b>Gandak</b> river changed its course"],
  ["<b>Doklam</b> (Doka La)", "<b>Bhutan–China</b> (India involved)", "Disputed between Bhutan and China", "Plateau near the India–Bhutan–China tri-junction, close to Sikkim and the <b>Siliguri Corridor</b>. In <b>2017</b> Indian troops stopped Chinese road-building → <b>73-day stand-off</b> (June–Aug 2017)"],
  ["<b>Arunachal Pradesh / Tawang</b>", "India–China", "India", "China rejects the McMahon Line and claims about <b>90,000 km²</b> — almost all of Arunachal — calling it 'Zangnan' ('South Tibet'). It periodically issues Chinese names for places there; India rejects them. <b>Tawang</b> has India's largest Buddhist monastery and was the birthplace of the 6th Dalai Lama"],
  ["<b>Katchatheevu</b>", "India–Sri Lanka", "Sri Lanka", "Settled by the <b>1974</b> agreement; still a political issue in Tamil Nadu because of fishing rights. See [[an-sea]]"])
+ h("India–China flashpoints on the LAC (Ladakh)")
+ ul("<b>Galwan Valley</b>: clash on <b>15 June 2020</b> — 20 Indian soldiers died; first deadly clash on the LAC since 1975.",
     "<b>Pangong Tso</b>: a long lake, roughly 60% in Tibet and the rest in Ladakh; the LAC crosses it. Its north bank 'Fingers' were a major stand-off point in 2020.",
     "<b>Depsang plains</b> and <b>Demchok</b>: last two friction points; an agreement on patrolling was reached in <b>October 2024</b>.",
     "<b>Yangtse</b> (Tawang, Arunachal): clash in December 2022.",
     "Old wars: <b>1962</b> India–China war (Aksai Chin and NEFA/Arunachal); <b>1967</b> clashes at Nathu La and Cho La.")
+ h("India–Pakistan wars and key events (for context)")
+ table(["Year", "Event", "Border result"],
  ["1947–48", "First Kashmir war", "Karachi Agreement 1949 → Ceasefire Line"],
  ["1965", "Second war", "<b>Tashkent Declaration</b> (Jan 1966; Shastri–Ayub Khan; Soviet mediation) — back to pre-war positions"],
  ["1971", "Bangladesh Liberation War", "Bangladesh born; <b>Simla Agreement 1972</b> → LoC"],
  ["1984", "Operation Meghdoot", "India takes Saltoro Ridge (Siachen)"],
  ["1999", "<b>Kargil War</b> (Operation Vijay)", "Pakistani intruders pushed back across the LoC in Kargil (Ladakh)"],
  ["2025", "Pahalgam attack (22 April) → <b>Operation Sindoor</b> (7 May)", "India put the Indus Waters Treaty 'in abeyance', closed Attari ICP and suspended the Kartarpur corridor ([[an-treaties]], [[an-links]])"])
+ trap("Doklam is a dispute between <b>Bhutan and China</b>, not India and China — India stepped in because of its treaty ties with Bhutan and the nearby Siliguri Corridor. "
       "Shaksgam was given to China <b>by Pakistan</b> (1963), not captured by China in 1962.")
+ trap("Sir Creek is in <b>Gujarat</b> (Rann of Kutch), not Rajasthan. Kalapani–Lipulekh is in <b>Uttarakhand</b> (Pithoragarh), not Himachal. Galwan and Pangong are in <b>Ladakh</b>; Tawang and Yangtse are in <b>Arunachal</b>.")
+ key("1. Aksai Chin — China holds — Ladakh — about 38,000 km².<br>"
      "2. Shaksgam — ceded by Pakistan to China, 1963.<br>"
      "3. Sir Creek — 96 km — Gujarat/Sindh — Rann of Kutch.<br>"
      "4. Kalapani–Lipulekh–Limpiyadhura — India–Nepal — Uttarakhand; Nepal's new map 2020.<br>"
      "5. Doklam — Bhutan–China; 73-day stand-off 2017.<br>"
      "6. Galwan clash 15 June 2020; China calls Arunachal 'Zangnan'.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-treaties", "Key Treaties and Water-Sharing Agreements", (
plain("A <b>treaty</b> is a written agreement between countries. With neighbours, treaties settle three kinds of things: "
      "<b>where the border is</b>, <b>how people and goods cross it</b>, and <b>how shared river water is divided</b>.",
      analogy="Treaties are the 'house rules' agreed between neighbours — where the fence goes, who can walk through the gate, and how the shared tap water is split.")
+ h("Treaties by country")
+ table(["Year", "Treaty / agreement", "Between (signed by)", "What it did"],
  ["1815–16", "<b>Treaty of Sugauli</b>", "British East India Company – Nepal", "Ended the Anglo-Nepal war; fixed Nepal's western border on the <b>Kali (Mahakali)</b> river"],
  ["1949", "<b>Indo-Bhutan Treaty of Friendship</b> (8 Aug, Darjeeling)", "India – Bhutan", "Bhutan to be 'guided by' India in foreign affairs"],
  ["2007", "<b>Revised Indo-Bhutan Treaty</b> (Feb 2007)", "India – Bhutan", "Removed the 'guided by' clause; equal partnership, open border kept"],
  ["1950", "<b>Indo-Nepal Treaty of Peace and Friendship</b> (31 July)", "India – Nepal (Rana regime)", "<b>Open border</b>; citizens of each can live, work and own property in the other. Nepal wants it revised"],
  ["1950", "Nehru–Liaquat Pact (8 April)", "Nehru – Liaquat Ali Khan", "Protection of minorities in both countries"],
  ["1954", "<b>Panchsheel</b> (29 April, Beijing)", "India – China (Nehru – Zhou Enlai)", "Agreement on trade with the <b>Tibet region</b>; five principles of peaceful coexistence"],
  ["1960", "<b>Indus Waters Treaty</b> (19 Sept, Karachi)", "Nehru – Ayub Khan; <b>World Bank</b> also signed", "Divided the six Indus rivers (details below)"],
  ["1963", "Sino-Pakistan Boundary Agreement", "China – Pakistan", "Pakistan gave the <b>Shaksgam Valley</b> to China"],
  ["1966", "<b>Tashkent Declaration</b> (10 Jan)", "Shastri – Ayub Khan (USSR mediated)", "Ended the 1965 war; Shastri died in Tashkent the next day"],
  ["1972", "<b>Simla Agreement</b> (2 July)", "Indira Gandhi – Z. A. Bhutto", "Ceasefire Line → <b>LoC</b>; disputes to be settled bilaterally"],
  ["1972", "Indo-Bangladesh Treaty of Friendship (25 years)", "Indira Gandhi – Sheikh Mujibur Rahman", "Friendship and cooperation after 1971"],
  ["1974", "India–Sri Lanka maritime agreement", "Indira Gandhi – Sirimavo Bandaranaike", "<b>Katchatheevu</b> recognised as Sri Lankan"],
  ["1974", "<b>Land Boundary Agreement</b> (16 May)", "Indira Gandhi – Sheikh Mujibur Rahman", "Plan to swap enclaves — carried out only in <b>2015</b>"],
  ["1987", "Indo-Sri Lanka Accord", "Rajiv Gandhi – J. R. Jayewardene", "IPKF sent to Sri Lanka"],
  ["1993", "Agreement on Peace and Tranquillity along the LAC", "India – China", "First agreement to keep the LAC calm"],
  ["1996", "<b>Ganga Water Treaty</b> (12 Dec)", "H. D. Deve Gowda – Sheikh Hasina", "Sharing Ganga water at <b>Farakka</b>; 30 years"],
  ["1996", "<b>Mahakali Treaty</b> (Feb)", "India – Nepal", "Integrated development of the Mahakali river: Sarada barrage, Tanakpur barrage, <b>Pancheshwar</b> project"],
  ["1999", "Lahore Declaration", "Vajpayee – Nawaz Sharif", "Followed the Delhi–Lahore bus; then came Kargil"],
  ["2015", "<b>LBA implemented</b> (100th Constitutional Amendment)", "India – Bangladesh (Modi – Hasina)", "Enclaves exchanged on <b>31 July 2015</b> (details below)"],
  ["2019", "Kartarpur Corridor agreement (24 Oct)", "India – Pakistan", "Visa-free pilgrim route; renewed for 5 years in Oct 2024"])
+ h("Indus Waters Treaty (1960)")
+ table(["Rivers", "Given to", "Note"],
  ["<b>Eastern</b>: Ravi, Beas, Sutlej", "<b>India</b> — full use", "About 33 million acre-feet (MAF) a year"],
  ["<b>Western</b>: Indus, Jhelum, Chenab", "<b>Pakistan</b> — India allowed limited use (run-of-river hydropower, some irrigation)", "About 135 MAF a year — roughly 80% of the system's water goes to Pakistan"])
+ ul("Brokered by the <b>World Bank</b>; a <b>Permanent Indus Commission</b> (one commissioner from each side) handles routine issues.",
     "Disputes over Indian projects: <b>Kishanganga</b> (on a Jhelum tributary) and <b>Ratle</b> (on the Chenab).",
     "<b>Status (as of Nov 2026)</b>: after the Pahalgam attack, India announced on <b>23 April 2025</b> that it holds the treaty <b>'in abeyance'</b> (suspended in practice). "
     "A Court of Arbitration at The Hague ruled on <b>31 Aug 2026</b> that the treaty is still legally in force; <b>India rejects</b> that court and continues to hold the treaty in abeyance.")
+ h("Ganga Water Treaty (1996)")
+ ul("Signed <b>12 December 1996</b> for <b>30 years</b>; it shares the dry-season (1 January – 31 May) flow of the Ganga at the <b>Farakka Barrage</b> (Murshidabad, West Bengal; built 1975 to push water into the Hooghly for Kolkata port).",
     "<b>Status (as of Nov 2026)</b>: the treaty <b>expires on 12 December 2026</b>. Bangladesh has asked for a new or revised deal with guaranteed dry-season water; no renewal had been signed by the end of November 2026. Watch the news for the outcome.")
+ h("Other water agreements")
+ table(["Agreement", "Year", "River / project", "Note"],
  ["Kosi Agreement", "1954", "<b>Kosi</b> (India–Nepal)", "Bhimnagar barrage on the Nepal side; flood control for Bihar"],
  ["Gandak Agreement", "1959", "<b>Gandak</b> (India–Nepal)", "Valmikinagar barrage"],
  ["Mahakali Treaty", "1996", "<b>Mahakali / Sharda</b> (India–Nepal)", "Pancheshwar multipurpose project — still not built"],
  ["<b>Teesta</b> water-sharing", "Draft 2011 — <b>never signed</b>", "Teesta (India–Bangladesh)", "Blocked by West Bengal's objections; Bangladesh has also discussed a Teesta river project with China"],
  ["Indo-Bhutan hydropower", "1961 onward", "Jaldhaka, Chukha, Tala, Kurichhu, Mangdechhu, Punatsangchhu", "India builds; Bhutan sells surplus power to India — Bhutan's biggest export"])
+ h("Land Boundary Agreement 2015 (India–Bangladesh)")
+ ul("<b>Enclave</b> = a piece of one country completely surrounded by the other (like an island of land). There were 162 of them.",
     "India transferred <b>111 enclaves</b> (about 17,160 acres) to Bangladesh; Bangladesh transferred <b>51 enclaves</b> (about 7,110 acres) to India.",
     "Most enclaves were in <b>Cooch Behar</b> district (West Bengal). The swap took effect at midnight of <b>31 July 2015</b>; residents could choose their citizenship.",
     "Legal step: the <b>100th Constitutional Amendment Act, 2015</b> (amended the First Schedule). It carried out the <b>1974</b> Indira–Mujib agreement and its 2011 protocol.",
     "<b>Tin Bigha Corridor</b> (Cooch Behar): leased to Bangladesh in <b>1992</b> to connect its Dahagram–Angarpota enclave; open 24 hours since 2011.")
+ h("Panchsheel — the five principles (1954)")
+ ol("Mutual respect for each other's territorial integrity and sovereignty", "Mutual non-aggression", "Mutual non-interference in internal affairs", "Equality and mutual benefit", "Peaceful co-existence")
+ trap("Indus Waters Treaty: <b>eastern</b> rivers (Ravi, Beas, Sutlej) → <b>India</b>; <b>western</b> rivers (Indus, Jhelum, Chenab) → <b>Pakistan</b>. Signed in <b>Karachi</b>, 1960, with the <b>World Bank</b> — not the UN.")
+ trap("The 2015 LBA was the <b>100th</b> Amendment (not the 101st — that was GST). Panchsheel was signed with <b>China</b> in 1954 about <b>Tibet</b>; the Indo-Nepal friendship treaty is <b>1950</b>; the first Indo-Bhutan treaty is <b>1949</b>.")
+ key("1. Indus Waters Treaty — 1960 — Nehru &amp; Ayub Khan — World Bank; in 'abeyance' by India since 23 April 2025.<br>"
      "2. Ganga Treaty — 12 Dec 1996 — Farakka — 30 years — expires 12 Dec 2026.<br>"
      "3. Mahakali Treaty 1996 (Pancheshwar); Kosi 1954; Gandak 1959.<br>"
      "4. LBA 2015 — 100th Amendment — India gave 111 enclaves, got 51.<br>"
      "5. Panchsheel 29 April 1954 (Nehru–Zhou Enlai); Simla 1972; Tashkent 1966.<br>"
      "6. Indo-Nepal treaty 1950; Indo-Bhutan 1949, revised 2007. Teesta deal never signed.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-links", "Border Crossings, Corridors and Connectivity Projects", (
plain("Questions ask which <b>border post</b> sits opposite which town, and what big <b>road, rail, port or pipeline</b> project links India with a neighbour. "
      "An <b>Integrated Check Post (ICP)</b> is a modern border post where customs, immigration and security sit under one roof (run by the Land Ports Authority of India, set up 2012).",
      analogy="Border posts are the 'gates' in the compound wall; connectivity projects are the roads and pipes laid through those gates.")
+ h("Pakistan")
+ table(["Link", "Indian side", "Other side", "Facts and status"],
  ["<b>Attari–Wagah</b>", "Attari, <b>Amritsar</b> (Punjab)", "Wagah, near Lahore", "On the old <b>Grand Trunk Road</b>; India's first ICP (2012); daily <b>Beating Retreat</b> ceremony. The ICP was <b>closed by India in April 2025</b> after the Pahalgam attack"],
  ["<b>Kartarpur Corridor</b>", "<b>Dera Baba Nanak</b>, Gurdaspur (Punjab)", "Gurdwara Darbar Sahib, <b>Kartarpur</b> (Narowal, Pakistan)", "About 4.1 km; opened <b>9 Nov 2019</b> for the 550th birth anniversary of <b>Guru Nanak</b> (where he spent his last years); visa-free. <b>Suspended by India since May 2025</b> (still closed from the Indian side as of Nov 2026)"],
  ["Samjhauta Express", "Delhi / Attari", "Lahore", "Started 1976; suspended 2019"],
  ["Thar Express", "<b>Munabao</b> (Barmer, Rajasthan)", "Khokhrapar (Sindh)", "2006–2019; suspended"],
  ["Sada-e-Sarhad bus", "Delhi", "Lahore", "Started 1999 (Vajpayee's bus diplomacy); suspended 2019"])
+ h("Bangladesh")
+ table(["Link", "Indian side", "Other side", "Facts"],
  ["<b>Petrapole–Benapole</b>", "Petrapole, North 24 Parganas (West Bengal)", "Benapole (Jessore)", "<b>Largest land port in South Asia</b>; on the Kolkata–Dhaka road"],
  ["<b>Agartala–Akhaura rail link</b>", "Agartala (Tripura)", "Akhaura (Brahmanbaria)", "About 12 km; inaugurated <b>Nov 2023</b>; first rail link between the Northeast and Bangladesh"],
  ["<b>Maitri Setu</b>", "Sabroom (Tripura)", "Ramgarh", "Bridge over the <b>Feni</b> river (2021); gives Tripura access to <b>Chittagong</b> port"],
  ["Dawki–Tamabil", "Dawki (Meghalaya)", "Tamabil (Sylhet)", "Umngot river crossing"],
  ["Passenger trains", "Kolkata / New Jalpaiguri", "Dhaka / Khulna", "<b>Maitree Express</b> (2008), <b>Bandhan Express</b> (2017), <b>Mitali Express</b> (2022); services were suspended during the 2024 unrest"],
  ["Gede–Darsana, Haldibari–Chilahati", "West Bengal", "Bangladesh", "Old pre-1965 rail routes revived"])
+ h("Nepal and Bhutan")
+ table(["Link", "Indian side", "Other side", "Facts"],
  ["<b>Raxaul–Birgunj</b> ICP", "Raxaul (Bihar)", "Birgunj", "Main trade gateway to Nepal"],
  ["Jogbani–Biratnagar ICP", "Jogbani (Bihar)", "Biratnagar", "Second ICP with Nepal"],
  ["Sunauli–Bhairahawa", "Sunauli (UP)", "Bhairahawa", "Route to <b>Lumbini</b> (Buddha's birthplace, in Nepal)"],
  ["<b>Motihari–Amlekhgunj pipeline</b>", "Motihari (Bihar)", "Amlekhgunj", "<b>South Asia's first cross-border petroleum pipeline</b> (2019)"],
  ["Jaynagar–Kurtha rail", "Jaynagar (Bihar)", "Kurtha / Janakpur", "Broad-gauge passenger train since 2022"],
  ["<b>Jaigaon–Phuentsholing</b>", "Jaigaon (West Bengal)", "Phuentsholing", "Main gateway into Bhutan"],
  ["Rail links to Bhutan", "Kokrajhar (Assam), Banarhat (West Bengal)", "Gelephu, Samtse", "First rail links with Bhutan, agreed in 2025 (under construction)"])
+ h("Myanmar")
+ table(["Link", "Route", "Facts"],
  ["<b>Moreh–Tamu</b>", "Moreh (Manipur) ↔ Tamu (Sagaing)", "Main road crossing; start of the Trilateral Highway"],
  ["Zokhawthar–Rikhawdar", "Champhai (Mizoram) ↔ Myanmar", "Second land crossing"],
  ["<b>Kaladan Multi-Modal Transit Transport Project</b>", "Kolkata → (sea) → <b>Sittwe port</b> (Rakhine) → (Kaladan river boat) → <b>Paletwa</b> → (road) → <b>Zorinpui</b> (Mizoram)", "Bypasses the Siliguri Corridor; Sittwe port opened 2023; road part still incomplete due to fighting in Myanmar"],
  ["<b>India–Myanmar–Thailand Trilateral Highway</b>", "Moreh (India) → Mandalay → Mae Sot (Thailand)", "About 1,360 km; part of Act East"],
  ["Free Movement Regime (FMR)", "Hill people could move ~16 km either side without visa", "India decided in 2024 to scrap it and to fence the whole 1,643 km Myanmar border"])
+ h("China and Afghanistan")
+ ul("<b>China</b>: trade through <b>Nathu La, Shipki La and Lipulekh</b> (see [[an-passes]]). Kailash–Mansarovar Yatra through Lipulekh and Nathu La.",
     "<b>Afghanistan</b>: India built the <b>Zaranj–Delaram highway</b> (218 km, 2009, by the Border Roads Organisation), the <b>Salma Dam</b> ('Afghan–India Friendship Dam', Herat, 2016) and the <b>Afghan Parliament building</b> in Kabul (2015). Trade goes via Iran's <b>Chabahar port</b> because Pakistan blocks land transit.",
     "<b>Sri Lanka</b>: passenger ferry <b>Nagapattinam – Kankesanthurai</b> (Jaffna) restarted in 2023.")
+ trap("Petrapole is in <b>India</b> (West Bengal); Benapole is in <b>Bangladesh</b>. Attari is in <b>India</b>; Wagah is in <b>Pakistan</b>. Moreh is in India (Manipur); Tamu is in Myanmar. Raxaul is in India (Bihar); Birgunj is in Nepal.")
+ trap("Kartarpur Sahib is in <b>Pakistan</b> (Narowal district); the Indian end is <b>Dera Baba Nanak</b> in Gurdaspur. The Kaladan project ends in <b>Mizoram</b>, not Manipur.")
+ key("1. Attari (Amritsar) – Wagah (Lahore); India's first ICP 2012.<br>"
      "2. Kartarpur Corridor: Dera Baba Nanak ↔ Kartarpur Sahib; opened 9 Nov 2019; suspended since May 2025.<br>"
      "3. Petrapole–Benapole: largest land port of South Asia.<br>"
      "4. Agartala–Akhaura rail (2023); Maitri Setu on the Feni (2021).<br>"
      "5. Kaladan: Kolkata → Sittwe → Paletwa → Mizoram.<br>"
      "6. Motihari–Amlekhgunj: first cross-border oil pipeline in South Asia.<br>"
      "7. Moreh (Manipur) – Tamu (Myanmar); Trilateral Highway to Mae Sot (Thailand).",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("an-groups", "Regional Groupings and Other Asian Capitals", (
plain("India's neighbours meet in a few <b>regional groups</b>. SSC-level questions ask: when was it formed, where is its headquarters (<b>secretariat</b>), and who are the members — and, most of all, who is <b>not</b> a member.",
      analogy="These are like residents' welfare associations: SAARC is the whole South Asian colony; BIMSTEC is the 'Bay of Bengal' block that also includes two houses across the road (Myanmar, Thailand).")
+ h("Groupings at a glance")
+ table(["Group", "Formed", "Secretariat", "Members", "Not a member (trap)"],
  ["<b>SAARC</b> (South Asian Association for Regional Cooperation)", "<b>8 Dec 1985</b>, Dhaka", "<b>Kathmandu</b> (1987)", "<b>8</b>: Afghanistan, Bangladesh, Bhutan, India, Maldives, Nepal, Pakistan, Sri Lanka", "<b>Myanmar</b> (only an observer), China (observer)"],
  ["<b>BIMSTEC</b> (Bay of Bengal Initiative for Multi-Sectoral Technical and Economic Cooperation)", "<b>6 June 1997</b>, Bangkok", "<b>Dhaka</b> (2014)", "<b>7</b>: Bangladesh, Bhutan, India, Myanmar, Nepal, Sri Lanka, Thailand", "Pakistan, Afghanistan, <b>Maldives</b>"],
  ["<b>BBIN</b>", "Motor Vehicles Agreement signed <b>June 2015</b>, Thimphu", "—", "Bangladesh, Bhutan, India, Nepal", "Bhutan's Parliament did not ratify the MVA, so the others went ahead"],
  ["<b>Colombo Security Conclave</b>", "Began 2011 as India–Sri Lanka–Maldives maritime talks; renamed 2020", "<b>Colombo</b>", "<b>6</b> (as of Nov 2026): India, Sri Lanka, Maldives, Mauritius (2022), Bangladesh (2024), Seychelles (Nov 2025)", "Pakistan, Myanmar"],
  ["<b>Mekong–Ganga Cooperation</b>", "2000, Vientiane", "—", "India + Thailand, Myanmar, Cambodia, Laos, Vietnam", "China (it is in the separate Lancang–Mekong group)"])
+ h("SAARC — details")
+ ul("Idea first proposed by Bangladesh's President <b>Ziaur Rahman</b> (1980). Founded with <b>7</b> members at the Dhaka summit; <b>Afghanistan</b> joined as the 8th in <b>2007</b>.",
     "SAARC Charter Day: <b>8 December</b>. Secretariat set up in <b>Kathmandu</b> on 16 Jan 1987.",
     "Observers (9): Australia, China, EU, Iran, Japan, Mauritius, Myanmar, South Korea, USA.",
     "<b>SAFTA</b> (South Asian Free Trade Area): signed 2004 (Islamabad summit), in force 2006.",
     "Bodies in India: <b>South Asian University</b> (New Delhi); SAARC Disaster Management Centre (interim unit at Gandhinagar, Gujarat). SAARC Development Fund: <b>Thimphu</b>.",
     "Last summit: <b>18th, Kathmandu, 2014</b>. The 19th (Islamabad, 2016) was cancelled after India and others pulled out after the Uri attack — SAARC has been largely inactive since.")
+ h("BIMSTEC — details")
+ ul("Started in 1997 as <b>BIST-EC</b> (Bangladesh, India, Sri Lanka, Thailand); <b>Myanmar</b> joined later in 1997; <b>Nepal and Bhutan</b> in 2004, when it took its present name.",
     "Bridges <b>South Asia</b> (5 members) and <b>South-East Asia</b> (Myanmar, Thailand) — key to India's 'Neighbourhood First' and 'Act East' policies.",
     "BIMSTEC <b>Charter</b> adopted at the 5th summit (Colombo, 2022). The <b>6th summit</b> was held in <b>Bangkok</b> in April 2025; Bangladesh took over the chair.",
     "BIMSTEC Day: <b>6 June</b>.")
+ h("Capitals and currencies of other Asian countries (often asked)")
+ table(["Country", "Capital", "Currency"],
  ["Japan", "Tokyo", "Yen"], ["South Korea", "Seoul", "Won"], ["North Korea", "Pyongyang", "Won"],
  ["Mongolia", "Ulaanbaatar", "Tugrik"], ["Vietnam", "Hanoi", "Dong"], ["Laos", "Vientiane", "Kip"],
  ["Cambodia", "Phnom Penh", "Riel"], ["Malaysia", "Kuala Lumpur (government offices at Putrajaya)", "Ringgit"],
  ["Singapore", "Singapore", "Singapore Dollar"], ["Philippines", "Manila", "Peso"], ["Brunei", "Bandar Seri Begawan", "Brunei Dollar"],
  ["Timor-Leste", "Dili", "US Dollar"], ["Iran", "Tehran", "Rial"], ["Iraq", "Baghdad", "Dinar"],
  ["Saudi Arabia", "Riyadh", "Riyal"], ["UAE", "Abu Dhabi", "Dirham"], ["Qatar", "Doha", "Riyal"],
  ["Kuwait", "Kuwait City", "Dinar"], ["Oman", "Muscat", "Rial"], ["Türkiye (Turkey)", "Ankara", "Lira"],
  ["Kazakhstan", "Astana", "Tenge"], ["Uzbekistan", "Tashkent", "Som"], ["Tajikistan", "Dushanbe", "Somoni"],
  ["Kyrgyzstan", "Bishkek", "Som"], ["Turkmenistan", "Ashgabat", "Manat"])
+ trap("<b>Myanmar</b> is in BIMSTEC but <b>not in SAARC</b>; <b>Maldives</b> and <b>Afghanistan</b> are in SAARC but <b>not in BIMSTEC</b>; <b>Pakistan</b> is in SAARC only. "
       "SAARC's secretariat is in <b>Kathmandu</b> though it was founded in <b>Dhaka</b>; BIMSTEC's secretariat is in <b>Dhaka</b> though it was founded in <b>Bangkok</b> — a classic swap.")
+ trap("Kazakhstan's capital is <b>Astana</b> (it was called Nur-Sultan from 2019 to 2022; Almaty was the capital until 1997). Myanmar's capital is <b>Naypyidaw</b>, not Yangon. Sri Lanka's is <b>Sri Jayawardenepura Kotte</b>, not Colombo.")
+ key("1. SAARC: 8 Dec 1985, Dhaka; HQ <b>Kathmandu</b>; 8 members; Afghanistan joined 2007; Myanmar only observer.<br>"
      "2. BIMSTEC: 6 June 1997, Bangkok; HQ <b>Dhaka</b>; 7 members; no Pakistan, Afghanistan, Maldives.<br>"
      "3. BBIN = Bangladesh, Bhutan, India, Nepal (MVA 2015).<br>"
      "4. Colombo Security Conclave: India, Sri Lanka, Maldives, Mauritius, Bangladesh, Seychelles; HQ Colombo.<br>"
      "5. Mekong–Ganga Cooperation (2000): India + 5 Mekong countries.<br>"
      "6. Kazakhstan – Astana – Tenge; Mongolia – Ulaanbaatar – Tugrik; Vietnam – Hanoi – Dong.",
      "Most likely to be asked")
)),
]
