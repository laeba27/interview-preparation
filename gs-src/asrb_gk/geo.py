"""Part 2 — Geography (one-page revision of each slide line).

Facts are copied from the in-depth page (gs-src/asrb_geo/, notes/asrb-geography.html) so the two pages agree.
Each section links to the in-depth sections. If a fact changes there, change it here too.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 2 — Geography"
NAV = "Geography"

G = "asrb-geography.html"


def more(*pairs):
    links = ", ".join(f'<a href="{G}#{sid}">{label}</a>' for sid, label in pairs)
    return note(f"<b>Read in depth:</b> {links}.")


SECTIONS = [

S("g-rivers", "Rivers", (
plain("Questions on rivers are about <b>origins, tributaries, dams and cities on a river</b>. Learn the big river systems first. "
      "Then learn which dam is on which river.",
      analogy="A river system is a family tree. The main river is the parent and the tributaries are the children. "
              "Learn the parent first, then the children in order.")
+ table(["River", "Origin", "Length", "Must-know"],
  ["<b>Ganga</b>", "Bhagirathi (Gaumukh, Gangotri) + Alaknanda meet at <b>Devprayag</b>", "≈ 2,525 km (longest in India)",
   "National River (2008); <b>Yamuna</b> = longest tributary (joins at Prayagraj); <b>Ghaghara</b> = largest by volume; Farakka barrage 1975"],
  ["<b>Indus</b>", "Near Mansarovar / Kailash (Tibet)", "≈ 2,880 km", "Enters India in Ladakh; <b>Chenab</b> = largest tributary; Indus Waters Treaty 1960 — India put it in <b>abeyance (April 2025)</b>"],
  ["<b>Brahmaputra</b>", "Chemayungdung glacier (Tibet)", "≈ 2,900 km", "Tsangpo → Siang/Dihang → Brahmaputra → Jamuna (Bangladesh); <b>Majuli</b> = largest river island"],
  ["<b>Godavari</b>", "Trimbakeshwar (Nashik)", "1,465 km", "Longest Peninsular river, 'Dakshin Ganga', largest Peninsular basin"],
  ["<b>Krishna</b>", "Mahabaleshwar", "1,401 km", "Nagarjuna Sagar, Srisailam, Almatti dams; Tungabhadra is a tributary"],
  ["<b>Mahanadi</b>", "Sihawa (Chhattisgarh)", "851 km", "<b>Hirakud</b> = longest dam"],
  ["<b>Kaveri</b>", "Talakaveri (Kodagu)", "800 km", "Gets rain in both monsoons; Mettur, KRS dams; Cauvery dispute (SC verdict 2018)"],
  ["<b>Narmada</b>", "Amarkantak (MP)", "1,312 km", "Largest west-flowing river; flows through a <b>rift valley</b>; Sardar Sarovar dam"],
  ["<b>Tapi</b>", "Multai (Betul, MP)", "724 km", "West-flowing, rift valley; Ukai dam"])
+ h("Dams by river (asked every year)")
+ table(["Dam / project", "River", "State"],
  ["Bhakra Nangal", "Sutlej", "Himachal / Punjab"], ["Tehri (highest dam)", "Bhagirathi", "Uttarakhand"],
  ["Hirakud (longest dam)", "Mahanadi", "Odisha"], ["Sardar Sarovar", "Narmada", "Gujarat"],
  ["Nagarjuna Sagar", "Krishna", "Telangana / AP"], ["Mettur", "Kaveri", "Tamil Nadu"],
  ["Gandhi Sagar", "Chambal", "Madhya Pradesh"], ["Pong", "Beas", "Himachal"],
  ["DVC (first multipurpose project, 1948)", "Damodar", "Jharkhand / West Bengal"])
+ trap("<b>Kosi</b> = Sorrow of Bihar; <b>Damodar</b> = Sorrow of Bengal. The longest river is the <b>Ganga</b>, but the "
       "<b>Brahmaputra</b> carries the most water. The first river-linking project is <b>Ken–Betwa</b> (MP + UP).")
+ key("Ganga longest; Godavari longest Peninsular; Narmada largest west-flowing; Yamuna longest tributary; Chenab largest Indus tributary; "
      "Tehri highest dam; Hirakud longest dam; Wular largest freshwater lake; Chilika largest brackish lagoon; Majuli largest river island.",
      "Most likely to be asked")
+ more(("ar-master", "master river table"), ("ar-dams", "dams"), ("ar-lakes", "lakes and waterfalls"), ("ar-disputes", "water disputes"))
)),

S("g-climate", "Climate and Monsoon", (
plain("India has a <b>tropical monsoon</b> climate. Most rain (about <b>75%</b>) falls from June to September, from the "
      "<b>south-west monsoon</b>. Kharif crops are sown when this rain arrives. Rabi crops use winter rain from "
      "<b>western disturbances</b>.",
      analogy="The land heats up faster than the sea in summer, like a pan on a stove next to a bucket of water. "
              "Hot air over the land rises, and moist sea air rushes in to replace it. That moving air is the monsoon.")
+ table(["Fact", "Answer"],
  ["Normal onset over Kerala", "<b>1 June</b>"], ["Covers all of India", "<b>8 July</b>"],
  ["Withdrawal starts", "<b>17 September</b> (west Rajasthan)"], ["Leaves India", "<b>15 October</b>"],
  ["Long Period Average (LPA)", "<b>87 cm</b> (1971–2020)"], ["'Normal' monsoon", "96–104% of LPA (deficient below 90%)"],
  ["2026 monsoon", "87% of LPA — <b>deficient</b>"],
  ["Wettest place", "<b>Mawsynram</b> (Meghalaya)"], ["Driest places", "Jaisalmer (W. Rajasthan), Leh (Ladakh)"],
  ["Tamil Nadu coast", "Gets most rain in Oct–Dec from the <b>north-east (retreating) monsoon</b>"])
+ h("Terms and local winds")
+ table(["Term", "Meaning"],
  ["<b>El Niño</b>", "Warm water in the east Pacific → <b>weak</b> Indian monsoon"],
  ["<b>La Niña</b>", "Cold east Pacific → good monsoon"],
  ["<b>Positive IOD</b>", "Warm west Indian Ocean → helps the monsoon"],
  ["<b>Western disturbance</b>", "Storms from the Mediterranean → winter rain in north India → good for <b>wheat</b>"],
  ["<b>Mango showers</b>", "Pre-monsoon rain in Kerala and Karnataka (help mangoes ripen)"],
  ["<b>Blossom / cherry showers</b>", "Pre-monsoon rain for <b>coffee</b> flowers in Karnataka"],
  ["<b>Kalbaisakhi / Nor'westers</b>", "Evening thunderstorms in West Bengal and Assam (good for tea, jute, rice)"],
  ["<b>Loo</b>", "Hot, dry winds over the northern plains in May–June"])
+ trap("A <b>break in the monsoon</b> means dry spells in most of India but floods in the Himalayan foothills and Assam. "
       "Rainfall in the Ganga plain <b>falls from east to west</b> (Kolkata > Patna > Prayagraj > Delhi).")
+ key("Onset 1 June (Kerala); full cover 8 July; withdrawal 17 Sept–15 Oct; LPA 87 cm; El Niño = weak monsoon; "
      "western disturbances = wheat rain; Mawsynram wettest; TN rain from NE monsoon; ICAR NARP has 127 agro-climatic zones.",
      "Most likely to be asked")
+ more(("ac-mechanism", "monsoon mechanism"), ("ac-progress", "onset and withdrawal"), ("ac-forecast", "IMD and forecasts"), ("ac-zones", "agro-climatic zones"))
)),

S("g-soils", "Soil Types", (
plain("ICAR divides Indian soils into <b>8 groups</b>. For each one, learn three things: <b>what it is made from</b>, "
      "<b>which states</b> have it, and <b>which crop</b> it suits.",
      analogy="Soil is like a recipe. The rock is the flour, and climate is the oven. The same rock baked in heavy rain "
              "(laterite) comes out very different from the same rock in dry heat (red soil).")
+ table(["Soil", "Share", "Formed from", "Main states", "Best crops", "Remember"],
  ["<b>Alluvial</b>", "~40% (largest)", "River deposits", "UP, Punjab, Haryana, Bihar, WB, Assam", "Rice, wheat, sugarcane, jute",
   "Rich in potash, poor in phosphorus; khadar = new (fertile), bhangar = old"],
  ["<b>Red &amp; yellow</b>", "~18%", "Granite, gneiss; low rain", "TN, Karnataka, AP, Odisha, Chhattisgarh", "Groundnut, ragi, millets, pulses",
   "Red from iron oxide; yellow when hydrated"],
  ["<b>Black (regur)</b>", "~15%", "Basalt (Deccan Traps)", "Maharashtra, MP, Gujarat", "<b>Cotton</b>, soybean, jowar",
   "Holds most water; cracks when dry ('self-ploughing')"],
  ["<b>Laterite</b>", "~3.7%", "Heavy rain + heat (leaching)", "Kerala, Karnataka, Goa, Odisha, Meghalaya", "Cashew, tea, coffee, rubber",
   "Acidic; rich in iron and aluminium; used for bricks"],
  ["<b>Arid / desert</b>", "~4.4%", "Dry heat, wind-blown sand", "W. Rajasthan, Kachchh", "Bajra, guar", "Sandy, saline, low humus"],
  ["<b>Saline &amp; alkaline</b>", "~1.3%", "Evaporation, over-irrigation", "Gujarat, Rajasthan, Punjab, Haryana, UP", "Barley (after treatment)",
   "Called reh, kallar, usar; fixed with <b>gypsum</b>"],
  ["<b>Peaty / marshy</b>", "&lt;2%", "Waterlogging", "Kerala (kari soil), Sundarbans", "Rice", "40–50% organic matter"],
  ["<b>Forest / mountain</b>", "~8%", "Mountain slopes", "Himalaya, Western Ghats, NE", "Tea, coffee, spices, fruits", "Acidic at heights"])
+ h("Fixing problem soils")
+ table(["Problem", "Cure"],
  ["Acidic soil (pH below 6.5)", "<b>Lime</b> (dolomite if magnesium is short)"],
  ["Alkaline / sodic soil (pH above 8.5)", "<b>Gypsum</b> + leaching"],
  ["Saline soil", "Leaching with good water + drainage"])
+ trap("Black soil is <b>poor</b> in nitrogen and phosphorus even though it is fertile. Alluvial soil is rich in <b>potash</b>, "
       "poor in <b>phosphorus</b>. Zinc is the most common micronutrient deficiency in India (it causes <b>khaira</b> disease of rice).")
+ key("Largest = alluvial; black = cotton (regur, basalt); red = iron oxide; laterite = leaching, cashew; acidic → lime; alkaline → gypsum; "
      "Soil Health Card launched 19 Feb 2015 at Suratgarh (Rajasthan); World Soil Day 5 Dec; NBSS&amp;LUP Nagpur, CSSRI Karnal.",
      "Most likely to be asked")
+ more(("as-soil-compare", "master soil table"), ("as-soil-problems", "problem soils"), ("as-soil-nutrients", "nutrients"), ("as-soil-schemes", "Soil Health Card"))
)),

S("g-crops", "Crops and Their States", (
plain("This is the most-asked geography line for ICAR. Learn the <b>season</b> of each crop and the <b>top state</b>. "
      "Rankings change slightly every year, so learn the usual leader and note the year.")
+ table(["Season", "Sown → harvested", "Crops"],
  ["<b>Kharif</b>", "June–July → Sept–Oct", "Rice, maize, jowar, bajra, ragi, tur, moong, urad, groundnut, soybean, cotton, jute"],
  ["<b>Rabi</b>", "Oct–Dec → March–April", "Wheat, barley, gram, masoor, peas, mustard, linseed"],
  ["<b>Zaid</b>", "March → June", "Watermelon, muskmelon, cucumber, vegetables, summer moong"])
+ h("Crop → top state")
+ table(["Crop", "Top state", "Crop", "Top state"],
  ["Rice", "<b>Uttar Pradesh</b> (2024-25); Telangana in 2023-24; old answer West Bengal. Highest yield: Punjab", "Wheat", "<b>Uttar Pradesh</b> (highest yield: Punjab)"],
  ["Sugarcane", "<b>Uttar Pradesh</b>", "Cotton", "<b>Gujarat</b> (largest area: Maharashtra)"],
  ["Jute", "<b>West Bengal</b> (~80%)", "Tea", "<b>Assam</b>, then West Bengal"],
  ["Coffee", "<b>Karnataka</b> (~70%)", "Rubber", "<b>Kerala</b>, then Tripura"],
  ["Pulses (total)", "<b>Madhya Pradesh</b>", "Soybean", "<b>Madhya Pradesh</b> ('Soya State')"],
  ["Groundnut", "<b>Gujarat</b>", "Mustard", "<b>Rajasthan</b>"],
  ["Bajra", "<b>Rajasthan</b>", "Jowar", "<b>Maharashtra</b>"],
  ["Ragi", "<b>Karnataka</b>", "Maize", "Karnataka (usual answer; Bihar 1st in 2023-24)"],
  ["Potato", "<b>Uttar Pradesh</b>", "Onion", "<b>Maharashtra</b> (Lasalgaon)"],
  ["Mango", "Uttar Pradesh", "Banana", "Andhra Pradesh"],
  ["Apple, saffron", "Jammu &amp; Kashmir", "Spices (total)", "Madhya Pradesh"])
+ h("India's world rank")
+ ul("<b>1st</b> in milk, pulses, millets, jute, spices, mango, banana; largest rice <b>exporter</b> (and claimed largest rice producer since 2024-25).",
     "<b>2nd</b> in wheat, sugarcane, cotton, fruits, vegetables, tea, groundnut (China or Brazil is 1st).",
     "Foodgrains 2025-26 (final): <b>378.54 million tonnes</b> — a record (2024-25: 357.73 MT). Horticulture (386.92 MT, 2025-26) is now larger than foodgrains — see [[ca-schemes]].")
+ trap("Sugarcane gets an <b>FRP</b> (Fair and Remunerative Price), not an MSP. Maize and barley are coarse cereals but <b>not millets</b>. "
       "Groundnut and soybean are legumes but are counted as <b>oilseeds</b>.")
+ key("Wheat, sugarcane, potato — UP; pulses, soybean — MP; bajra, mustard — Rajasthan; cotton, groundnut — Gujarat; "
      "tea — Assam; coffee — Karnataka; rubber — Kerala; jute — West Bengal; Darjeeling tea = India's first GI tag (2004-05).",
      "Most likely to be asked")
+ more(("acr-master", "master crop tables"), ("acr-seasons", "crop seasons"), ("acr-systems", "revolutions and GI tags"), ("acr-policy", "MSP and institutes"))
)),

S("g-parks-minerals", "National Parks and Minerals", (
plain("Parks are asked as <b>park → state</b> or <b>animal → park</b>. Minerals are asked as <b>mineral → top state</b> or "
      "<b>mine → mineral</b>.")
+ h("National parks")
+ table(["Park", "State", "Famous for"],
  ["<b>Jim Corbett</b>", "Uttarakhand", "First NP (1936); Project Tiger launched here (1973)"],
  ["<b>Kaziranga</b>", "Assam", "One-horned rhino; UNESCO site"],
  ["<b>Gir</b>", "Gujarat", "Only home of the Asiatic lion (891 in 2025)"],
  ["<b>Sundarbans</b>", "West Bengal", "Mangrove tiger; largest Ramsar site"],
  ["<b>Kuno</b>", "Madhya Pradesh", "Cheetahs (Namibia 2022, South Africa 2023, Botswana 2026)"],
  ["<b>Hemis</b>", "Ladakh", "Largest NP; snow leopard"],
  ["<b>Keibul Lamjao</b>", "Manipur", "Only floating NP (on Loktak lake); sangai deer"],
  ["<b>Keoladeo (Bharatpur)</b>", "Rajasthan", "Birds; UNESCO site; first Ramsar site with Chilika"],
  ["<b>Silent Valley</b>", "Kerala", "Lion-tailed macaque"],
  ["<b>Dachigam</b>", "J&amp;K", "Hangul (Kashmir stag)"],
  ["<b>Bhitarkanika</b>", "Odisha", "Saltwater crocodile"],
  ["<b>Desert NP</b>", "Rajasthan", "Great Indian Bustard"])
+ table(["Count (as of Nov 2026)", "Number"],
  ["Tiger reserves", "<b>58</b> (58th = Madhav, MP, March 2025); largest = Nagarjunsagar–Srisailam"],
  ["Ramsar sites", "<b>103</b> (Oct 2026); most in Tamil Nadu"],
  ["Biosphere reserves", "18 (13 in UNESCO's list); first = Nilgiri (1986)"],
  ["State with most national parks / tiger reserves / tigers", "Madhya Pradesh"])
+ h("Minerals")
+ table(["Mineral", "Top state", "Famous mine / place"],
  ["Iron ore", "<b>Odisha</b>", "Bailadila (Chhattisgarh), Noamundi (Jharkhand), Barbil (Odisha)"],
  ["Coal", "<b>Odisha</b> (production 2025-26)", "Jharia (coking coal), Raniganj (oldest), Talcher, Korba, Singrauli"],
  ["Bauxite", "<b>Odisha</b>", "Panchpatmali (Koraput, NALCO)"],
  ["Manganese", "Maharashtra (production)", "Balaghat (MP)"],
  ["Chromite", "<b>Odisha</b> only", "Sukinda valley"],
  ["Copper", "MP (production), Rajasthan (resources)", "Malanjkhand (MP), Khetri (Rajasthan)"],
  ["Lead, zinc, silver", "<b>Rajasthan</b> only", "Zawar, Rampura Agucha"],
  ["Gold", "<b>Karnataka</b>", "Hutti (Kolar closed in 2001)"],
  ["Mica", "Andhra Pradesh", "Nellore; Koderma (Jharkhand)"],
  ["Diamond", "Madhya Pradesh", "Panna (Majhgawan)"],
  ["Gypsum, rock phosphate", "<b>Rajasthan</b>", "Bikaner (gypsum); Jhamarkotra (rock phosphate)"],
  ["Crude oil", "Offshore (Mumbai High), then Gujarat", "Digboi (Assam) = oldest refinery (1901)"],
  ["Lignite", "Tamil Nadu", "Neyveli"],
  ["Uranium", "Jharkhand / AP", "Jaduguda (first, 1967); Tummalapalle (largest reserve)"])
+ trap("Production leader and resource leader can differ: copper (MP vs Rajasthan), manganese (Maharashtra vs Odisha), gold "
       "(Karnataka vs Bihar). India imports <b>100% of its potash</b> — important for the fertilizer question.")
+ key("Corbett first NP; Kaziranga rhino; Gir lion; Kuno cheetah; Hemis largest; Keibul Lamjao floating; 58 tiger reserves; 103 Ramsar sites. "
      "Odisha = iron ore, bauxite, chromite, coal; Rajasthan = lead, zinc, silver, gypsum, rock phosphate; Karnataka = gold.",
      "Most likely to be asked")
+ more(("ap-quick", "animal → park tables"), ("ap-tiger", "tiger reserves"), ("ap-ramsar", "Ramsar sites"), ("am-master", "mineral master table"), ("am-agri", "fertilizer minerals"))
)),

S("g-neighbours", "Neighbours: Capitals and Borders", (
plain("India has <b>7 land neighbours</b> and 2 sea neighbours (Sri Lanka and the Maldives). Learn them from the longest "
      "border to the shortest.",
      analogy="Memory line: <b>'Big Cats Play Near My Big Apple'</b> = Bangladesh, China, Pakistan, Nepal, Myanmar, Bhutan, Afghanistan.")
+ table(["Country", "Border (km)", "Indian states / UTs on the border", "Capital", "Currency"],
  ["<b>Bangladesh</b>", "4,096.7 (longest)", "West Bengal, Assam, Meghalaya, Tripura, Mizoram", "Dhaka", "Taka"],
  ["<b>China</b>", "3,488", "Ladakh, Himachal, Uttarakhand, Sikkim, Arunachal", "Beijing", "Renminbi (Yuan)"],
  ["<b>Pakistan</b>", "3,323", "Gujarat, Rajasthan, Punjab, J&amp;K, Ladakh", "Islamabad", "Pakistani Rupee"],
  ["<b>Nepal</b>", "1,751", "Uttarakhand, UP, Bihar, West Bengal, Sikkim", "Kathmandu", "Nepalese Rupee"],
  ["<b>Myanmar</b>", "1,643", "Arunachal, Nagaland, Manipur, Mizoram", "Naypyidaw", "Kyat"],
  ["<b>Bhutan</b>", "699", "Sikkim, West Bengal, Assam, Arunachal", "Thimphu", "Ngultrum"],
  ["<b>Afghanistan</b>", "106 (shortest)", "Ladakh (through PoK / Gilgit-Baltistan)", "Kabul", "Afghani"],
  ["Sri Lanka (sea)", "—", "Across the Palk Strait from Tamil Nadu", "Sri Jayawardenepura Kotte (Colombo = commercial)", "Sri Lankan Rupee"],
  ["Maldives (sea)", "—", "South of Lakshadweep (Eight Degree Channel)", "Malé", "Rufiyaa"])
+ h("Boundary lines")
+ table(["Line", "Between", "Drawn by / year"],
  ["Radcliffe Line", "India – Pakistan / Bangladesh", "Sir Cyril Radcliffe, 1947"],
  ["McMahon Line", "India – China (Arunachal)", "Sir Henry McMahon, Simla Convention 1914"],
  ["Durand Line", "Pakistan – Afghanistan", "Sir Mortimer Durand, 1893"],
  ["Line of Actual Control (LAC)", "India – China", "De facto line; Western, Middle, Eastern sectors"])
+ h("Leaders who changed in 2026")
+ table(["Country", "Leader"],
  ["Bangladesh", "PM <b>Tarique Rahman</b> (BNP), sworn in 17 Feb 2026"],
  ["Nepal", "PM <b>Balendra (Balen) Shah</b>, sworn in 27 March 2026"],
  ["Myanmar", "President <b>Min Aung Hlaing</b>, elected 3 April 2026"])
+ trap("<b>Mizoram</b> is the only state touching both Bangladesh and Myanmar. West Bengal, Sikkim and Arunachal (and Ladakh) touch "
       "<b>three</b> countries each. The longest state–country border is <b>West Bengal–Bangladesh</b>.")
+ key("Order: Bangladesh > China > Pakistan > Nepal > Myanmar > Bhutan > Afghanistan. Capitals: Dhaka, Beijing, Islamabad, Kathmandu, "
      "Naypyidaw, Thimphu, Kabul. Land border 15,106.7 km. Palk Strait separates India and Sri Lanka.",
      "Most likely to be asked")
+ more(("an-land", "neighbour master tables"), ("an-states", "state-by-state borders"), ("an-lines", "boundary lines"), ("an-sea", "straits and channels"))
)),
]
