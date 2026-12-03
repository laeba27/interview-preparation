"""Part 6 — Minerals and energy resources (ASRB–ICAR geography page).

Classification, host rocks and belts; ferrous, non-ferrous, non-metallic, fertilizer, atomic and critical minerals;
coal, oil and gas; the power mix; master tables, institutions and world ranks.

Data used (all dated in the text):
- Production: Indian Bureau of Mines (IBM), Monthly Statistics of Mineral Production, March 2026 issue
  (2025-26 provisional, with 2024-25 for comparison). Coal, lignite, crude and gas figures in it come from the
  Coal Controller and the Ministry of Petroleum.
- Reserves/resources: IBM National Mineral Inventory (NMI) as on 1.4.2025 (published July 2026).
- Coal and lignite resources: GSI inventory as on 1.4.2025 (Ministry of Coal, Coal Directory 2026).
- Power: CEA (Sept 2026) and MNRE state-wise capacity as on 31.10.2026.
- World ranks: USGS Minerals Yearbook 2023 (India chapter) unless stated.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 6 — Minerals"
NAV = "Minerals"

SECTIONS = [

# ---------------------------------------------------------------------------------------------------------------
S("am-basics", "Minerals: Types, Host Rocks and Mineral Belts", (
plain("A <b>mineral</b> is a natural substance with a fixed chemical make-up (for example haematite, Fe<sub>2</sub>O<sub>3</sub>). "
      "An <b>ore</b> is a rock that holds enough of a mineral to be mined at a profit. India's minerals are not spread evenly: "
      "almost all metallic minerals sit in the <b>old crystalline rocks of the Peninsular Plateau</b>, coal sits in the "
      "<b>Gondwana</b> rocks of a few river valleys, and petroleum sits in young <b>Tertiary</b> sedimentary rocks of Assam, "
      "Gujarat and the Mumbai offshore.",
      analogy="Think of the Peninsula as an old safe full of metals, the Gondwana valleys as coal cellars, and the "
              "Tertiary basins on the edges as oil tanks.")
+ h("How minerals are classified")
+ table(["Group", "Sub-group", "What it means", "Examples"],
  ["<b>Metallic</b>", "Ferrous", "Contain iron, or are used mainly to make iron and steel", "Iron ore, manganese, chromite, nickel, cobalt"],
  ["", "Non-ferrous", "Metals other than iron", "Bauxite (aluminium), copper, lead, zinc, tin, tungsten"],
  ["", "Precious", "Rare, costly metals and gems", "Gold, silver, platinum, diamond"],
  ["<b>Non-metallic</b>", "Industrial / fertilizer", "No metal is extracted; used as they are", "Mica, limestone, dolomite, gypsum, rock phosphate, potash, asbestos, salt"],
  ["<b>Fuel (energy)</b>", "Organic (fossil)", "Formed from buried plants and animals", "Coal, lignite, petroleum, natural gas"],
  ["<b>Atomic</b>", "Nuclear fuels", "Give energy by nuclear fission", "Uranium, thorium (from monazite)"])
+ note("Ferrous = has iron (Latin <i>ferrum</i>). So manganese and chromite are counted as <b>ferrous</b> even though they are "
       "not iron, because almost all of them go into steel-making. This is a favourite one-mark question.")
+ h("Which rocks hold which minerals")
+ table(["Rock system (age)", "What the rocks are", "Minerals found", "Where"],
  ["<b>Archaean / Dharwar</b> (oldest, over 2,500 million years)", "Gneiss, schist; Dharwars are the first metamorphosed sedimentary rocks",
   "<b>Iron ore, manganese, gold, copper, chromite, mica</b>. The Dharwars are called the <b>economically most important rocks of India</b>",
   "Karnataka (Dharwar is a town there), Chota Nagpur, Odisha, Aravallis"],
  ["<b>Cuddapah</b> (Proterozoic)", "Shale, slate, quartzite, limestone in a basin in Andhra Pradesh",
   "<b>Uranium (Tummalapalle)</b>, barytes (Mangampet), asbestos, limestone, diamonds (Wajrakarur nearby)", "YSR Kadapa district, AP"],
  ["<b>Vindhyan</b> (Proterozoic)", "Sandstone, limestone, shale", "<b>Diamonds (Panna)</b>, limestone for cement, red sandstone (Red Fort, Sanchi)", "MP, Rajasthan, UP"],
  ["<b>Gondwana</b> (about 300–150 million years)", "Freshwater sediments laid down in river troughs",
   "<b>About 99.6% of India's coal</b>", "Damodar, Son, Mahanadi, Godavari and Wardha valleys"],
  ["<b>Deccan Traps</b> (about 65 million years)", "Basalt lava flows", "Few minerals; building stone; weathers to black soil", "Maharashtra, MP, Gujarat"],
  ["<b>Tertiary</b> (young, 65–2 million years)", "Marine and coastal sediments",
   "<b>Petroleum, natural gas, lignite</b>, Tertiary coal of the North-East", "Assam, Gujarat, Mumbai offshore, Rajasthan, Tamil Nadu"],
  ["Recent (Quaternary)", "Beach sands", "Monazite (thorium), ilmenite, rutile, zircon, garnet", "Kerala, Tamil Nadu, Odisha, AP coasts"])
+ h("Mineral belts of India")
+ table(["Belt", "States / areas", "Main minerals"],
  ["<b>North-Eastern Plateau belt</b> — Chota Nagpur and Odisha plateau (the <b>mineral heartland</b>)",
   "Jharkhand, Odisha, Chhattisgarh, West Bengal (Damodar valley)",
   "Coal (Jharia, Raniganj, Bokaro, Talcher), iron ore (Noamundi, Gua, Keonjhar), manganese, bauxite, mica, copper, uranium, chromite"],
  ["<b>Central belt</b>", "Chhattisgarh, MP, eastern Maharashtra",
   "Iron ore (Bailadila, Dalli-Rajhara), manganese (Balaghat, Nagpur–Bhandara), bauxite (Amarkantak), copper (Malanjkhand), diamonds (Panna), coal (Korba, Singrauli), limestone"],
  ["<b>Southern (South-Western Plateau) belt</b>", "Karnataka, Goa, Tamil Nadu uplands, Kerala, AP",
   "Iron ore (Ballari–Hospet, Kudremukh, Goa), manganese, gold (Hutti, Kolar), limestone, lignite (Neyveli), monazite (Kerala coast). Poor in coal"],
  ["<b>North-Western belt</b>", "Aravallis of Rajasthan and Gujarat",
   "Non-ferrous metals: <b>copper, lead, zinc, silver</b>; rock phosphate, gypsum, marble, sandstone, salt; petroleum in Gujarat and Barmer"],
  ["Himalayan belt", "J&amp;K, HP, Uttarakhand, Sikkim, Arunachal", "Small copper, lead, zinc, cobalt, tungsten, graphite, rock salt; hard to mine"],
  ["Offshore and Assam", "Mumbai High, Assam valley, KG and Cauvery basins", "Petroleum and natural gas"])
+ key("The <b>Chota Nagpur plateau</b> (with the Damodar valley) is called the <b>'mineral heartland of India'</b> and the "
      "<b>'Ruhr of India'</b> (after Germany's coal-and-steel Ruhr region), because coal, iron ore, manganese, limestone and mica "
      "lie close together. That is why Jamshedpur, Bokaro, Durgapur, Rourkela and Bhilai steel plants grew around it.")
+ h("Words the exam uses carelessly")
+ table(["Term", "Meaning"],
  ["<b>Reserves</b>", "The part that can be mined <i>profitably today</i> (proved + probable), as per the UN Framework Classification (UNFC) that India uses"],
  ["<b>Remaining resources</b>", "Known deposits not yet profitable or not fully explored"],
  ["<b>Total resources</b>", "Reserves + remaining resources. Most 'largest reserves' questions actually mean this figure"],
  ["G4 → G3 → G2 → G1", "Stages of exploration, from reconnaissance (G4) to detailed (G1). Reasi lithium is only at <b>G3</b> (see [[am-atomic]])"],
  ["<b>Major vs minor minerals</b>", "Under the MMDR Act, 1957, the Centre makes rules for major minerals; states control minor minerals (sand, building stone, ordinary clay, marble). In <b>2015</b> 31 minerals (including mica, gypsum, dolomite, barytes) were made 'minor'. In <b>February 2025</b> <b>barytes, feldspar, mica and quartz</b> were moved back to 'major'"],
  ["Critical minerals", "Minerals vital for clean energy, defence and electronics. India notified a list of <b>30</b> in 2023 and launched the <b>National Critical Mineral Mission</b> in January 2025"])
+ h("Which states lead in value")
+ p("By value of mineral production (excluding fuel, atomic and minor minerals), <b>2025-26 (provisional, IBM)</b>: "
    "<b>Odisha 38.5%</b>, Rajasthan 23.2%, Chhattisgarh 13.3%, Karnataka 9.7%, Maharashtra 6.1%. These five give about 91%. "
    "Madhya Pradesh has the most reporting mines (347), even though it is not first by value.")
+ trap("A question on the 'leading mineral state' is about <b>value</b> (Odisha). Rajasthan has the widest <b>variety</b> of minerals "
       "and is called a 'museum of minerals'. Jharkhand has long been called the richest because of Chota Nagpur, but today Odisha "
       "leads in value, iron ore, bauxite, chromite and coal output.")
+ note("Data years used on this page: production from IBM's March 2026 statistics (<b>2025-26 provisional</b>, with 2024-25 alongside); "
       "resources from IBM's National Mineral Inventory <b>as on 1.4.2025</b>; coal resources from GSI <b>as on 1.4.2025</b>; power "
       "capacity from CEA/MNRE (<b>October 2026</b>). Older books show older orders; when two years disagree, the trap boxes say so.")
+ key("1. Metallic minerals → old Peninsular rocks (Dharwar); coal → Gondwana; oil → Tertiary.<br>"
      "2. Manganese and chromite are <b>ferrous</b> minerals.<br>"
      "3. Chota Nagpur = 'mineral heartland' / 'Ruhr of India'.<br>"
      "4. Dharwar rocks are the economically most important (iron, gold, manganese).<br>"
      "5. Aravalli (north-western) belt = non-ferrous: copper, lead, zinc, silver.<br>"
      "6. Odisha leads India in value of mineral production (2025-26: 38.5%).<br>"
      "7. Feb 2025: mica, barytes, feldspar, quartz moved back to 'major minerals'.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-ferrous", "Ferrous Minerals: Iron Ore, Manganese, Chromite", (
plain("Ferrous minerals feed the steel industry. India is the <b>world's 2nd-largest crude steel maker</b> and the "
      "<b>largest maker of sponge iron (DRI)</b>, so iron ore, manganese and chromite are the most-asked minerals.")
+ h("Iron ore — the four ores")
+ table(["Ore", "Formula", "Iron content", "Remember"],
  ["<b>Magnetite</b>", "Fe<sub>3</sub>O<sub>4</sub>", "Highest, up to about <b>70%</b>", "Finest ore; black and magnetic. Most of it is in <b>Karnataka</b> (Kudremukh)"],
  ["<b>Haematite</b>", "Fe<sub>2</sub>O<sub>3</sub>", "NCERT gives <b>50–60%</b> (pure haematite can reach ~70%)", "Most important industrial ore by quantity; reddish. Most of India's output"],
  ["Limonite", "Hydrated iron oxide", "About 40–60%", "Yellow-brown; poorer ore"],
  ["Siderite", "FeCO<sub>3</sub> (carbonate)", "Lowest, under about 48%", "Has many impurities; little used"])
+ h("Production and reserves (state order with year)")
+ table(["Measure", "Order of states", "Source / year"],
  ["<b>Production</b> (312.5 million tonnes)", "<b>Odisha 50.3%</b> &gt; Chhattisgarh 17.3% &gt; Karnataka 15.3% &gt; Maharashtra 7.2% &gt; Jharkhand 6.7%", "IBM, 2025-26 (provisional)"],
  ["Production (289.4 Mt)", "Odisha 55% &gt; Karnataka 15.9% &gt; Chhattisgarh 15.3% &gt; Jharkhand 6.7%", "IBM, 2024-25"],
  ["<b>Haematite resources</b> (32.3 billion t)", "<b>Odisha ~48%</b> &gt; Chhattisgarh ~16% &gt; Jharkhand ~15% &gt; Karnataka ~10% &gt; Goa ~4%", "NMI, 1.4.2025"],
  ["<b>Magnetite resources</b> (11.9 billion t)", "<b>Karnataka ~66%</b> &gt; Andhra Pradesh ~12% &gt; Rajasthan ~10% &gt; Tamil Nadu ~4%", "NMI, 1.4.2025"])
+ trap("Second place in iron ore keeps changing: <b>Karnataka</b> was 2nd in 2024-25, <b>Chhattisgarh</b> in 2025-26. "
       "<b>Maharashtra</b> jumped past Jharkhand in 2025-26 because of the new Surjagarh mines (Gadchiroli). "
       "Odisha is first every year, in both production and haematite resources. For magnetite, the answer is <b>Karnataka</b>.")
+ h("The four iron-ore belts (NCERT) and famous mines")
+ table(["Belt", "Mines / places", "Notes"],
  ["<b>Odisha–Jharkhand belt</b>", "Odisha: <b>Badampahar</b>, Gorumahisani (Mayurbhanj); Keonjhar (Kendujhar): Joda, Barbil, Barsua, Bolani, Gandhamardan; Jharkhand (West Singhbhum): <b>Noamundi, Gua, Kiriburu–Meghahatuburu</b> (Saranda forest)",
   "Highest-grade haematite; feeds Jamshedpur, Rourkela, Bokaro; exports via <b>Paradip</b>"],
  ["<b>Durg–Bastar–Chandrapur belt</b>", "<b>Bailadila</b> (Dantewada, Chhattisgarh; NMDC), <b>Dalli-Rajhara</b> (Balod; feeds Bhilai), Rowghat; Chandrapur and Gadchiroli (Surjagarh) in Maharashtra",
   "Bailadila range looks like an <b>ox's hump</b> (hence the name). Super high-grade haematite; exported via <b>Visakhapatnam</b> to Japan and South Korea"],
  ["<b>Ballari–Chitradurga–Chikkamagaluru–Tumakuru belt</b> (Karnataka)", "<b>Ballari (Bellary)–Hospet–Sandur</b>: Donimalai, Kumaraswamy (NMDC); <b>Kudremukh</b> (Chikkamagaluru)",
   "Kudremukh ('horse face') in the Western Ghats was a 100% export unit; ore went as <b>slurry through a pipeline</b> to the port near Mangaluru. Mining stopped in <b>2005-06</b> on Supreme Court orders to protect Kudremukh National Park"],
  ["<b>Maharashtra–Goa belt</b>", "Goa (Bicholim, Sanguem, Quepem); Ratnagiri and Sindhudurg (Redi)",
   "Lower-grade ore, mined efficiently and exported through <b>Mormugao</b>. Goa mining was halted in 2012 and 2018; leases were auctioned again from 2023"])
+ table(["Steel plant", "Its iron-ore source"],
  ["Bhilai (Chhattisgarh)", "Dalli-Rajhara"], ["Rourkela (Odisha)", "Barsua, Kalta (Sundargarh)"],
  ["Bokaro (Jharkhand)", "Kiriburu–Meghahatuburu"], ["Visakhapatnam (AP)", "Bailadila (via NMDC)"],
  ["Jamshedpur — TISCO (Jharkhand)", "Noamundi, Joda"])
+ key("<b>NMDC</b> (Hyderabad) is India's largest iron-ore miner (Bailadila, Donimalai). India ranks <b>4th in the world</b> in iron-ore production (USGS, 2023).")
+ h("Manganese")
+ p("Main ores: <b>pyrolusite</b> (MnO<sub>2</sub>), psilomelane, braunite. About <b>10 kg of manganese</b> goes into each tonne of steel "
    "(NCERT). Also used in ferro-manganese alloy, dry-cell batteries, bleaching powder, insecticides and paints. Mostly in Dharwar rocks.")
+ table(["Measure", "Order", "Year"],
  ["<b>Production</b> (3.86 Mt)", "<b>Maharashtra 31.6%</b> &gt; Madhya Pradesh 28.1% &gt; Odisha 15.6% &gt; Karnataka 12.8% &gt; AP 11.9%", "2025-26 (IBM, provisional)"],
  ["Production", "Maharashtra 30.3% &gt; MP 26.1% &gt; Karnataka 16.1% &gt; Odisha 16.0%", "2024-25"],
  ["Production", "MP (1.04 Mt) just ahead of Maharashtra (1.03 Mt)", "2023-24"],
  ["<b>Resources</b> (599 Mt)", "<b>Odisha ~34%</b> &gt; Karnataka ~22% &gt; MP ~11% &gt; Maharashtra ~11% &gt; AP ~8%", "NMI, 1.4.2025"])
+ p("Mines: <b>Balaghat</b> and Chhindwara (MP); <b>Nagpur–Bhandara</b> (Maharashtra; MOIL); Keonjhar, Sundargarh (Bonai), Koraput (Odisha); "
    "<b>Sandur</b> (Ballari) and Shivamogga (Karnataka); Srikakulam and Vizianagaram (AP); Panchmahal (Gujarat). <b>MOIL Ltd</b> (Nagpur) is the "
    "largest producer; its Balaghat mine is one of Asia's biggest underground manganese mines.")
+ trap("NCERT and old guides say <b>Odisha</b> is the largest producer of manganese. That was true earlier; IBM data show "
       "<b>Maharashtra</b> first in 2024-25 and 2025-26, MP first in 2023-24. Odisha still has the <b>largest resources</b>. "
       "Read the question: 'produces' or 'reserves'?")
+ h("Chromite")
+ p("Ore of chromium. Used for <b>stainless steel</b> and ferro-chrome, refractory bricks, chrome plating and <b>chrome tanning of leather</b>.")
+ ul("<b>Production 2025-26: 3.37 Mt — 100% from Odisha</b> (IBM). Odisha also holds about <b>97%</b> of resources (NMI 1.4.2025).",
     "<b>Sukinda valley</b> (Jajpur, Odisha): India's main chromite belt and one of the world's largest open-cast chromite deposits. "
     "Its mine water carries toxic hexavalent chromium — it is often listed among the world's most polluted places.",
     "Other: Boula–Nuasahi (Keonjhar, Odisha); Nuggihalli (Hassan, Karnataka); small deposits in Manipur and Nagaland.")
+ h("Other steel-alloy metals")
+ table(["Metal", "Where", "Note"],
  ["Nickel", "Odisha ~88% of resources (laterite over Sukinda chromite)", "No primary nickel mine; India imports"],
  ["Cobalt", "Odisha ~68% of resources", "Imported; needed for batteries"],
  ["Tungsten", "Degana (Nagaur, Rajasthan) — historic mine; Rajasthan ~72% of contained WO<sub>3</sub>", "Very hard metal for tools, bulbs"],
  ["Vanadium", "MP, Chhattisgarh, Telangana; recovered from bauxite and titaniferous magnetite", "Steel alloy; flow batteries"])
+ key("1. Magnetite = best ore (~70% Fe); haematite = most used. Magnetite resources: Karnataka (~66%).<br>"
      "2. Iron ore production: Odisha first (50.3%, 2025-26); haematite resources: Odisha (~48%).<br>"
      "3. Bailadila (Chhattisgarh, ox's hump, NMDC, exports via Visakhapatnam); Kudremukh (Karnataka, slurry pipeline to Mangaluru, closed 2005-06).<br>"
      "4. Noamundi, Gua, Kiriburu = Jharkhand (Singhbhum); Badampahar, Barbil, Joda = Odisha.<br>"
      "5. Manganese: production Maharashtra (2025-26), resources Odisha; Balaghat (MP), MOIL Nagpur.<br>"
      "6. Chromite: Sukinda valley, Odisha — the only producing state.<br>"
      "7. India: 2nd in crude steel, 1st in sponge iron, 4th in iron ore.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-nonferrous", "Non-Ferrous and Precious Metals: Bauxite, Copper, Lead–Zinc, Gold, Silver, Diamond", (
plain("Non-ferrous metals are scarce in India except bauxite. India imports much of its copper concentrate and almost all "
      "its gold. Most non-ferrous metals come from the <b>Aravallis</b> (Rajasthan) and the <b>Central</b> belt.")
+ h("Bauxite (ore of aluminium)")
+ p("Bauxite is a clay-like rock formed when aluminium-rich rocks are <b>weathered and leached</b> in a hot, wet climate (it is a laterite "
    "product). So it lies as caps on <b>plateau tops and hill ranges</b>. Roughly <b>4–6 tonnes of bauxite → 2 tonnes of alumina → 1 tonne of "
    "aluminium</b>. Aluminium is light, strong, rust-free and conducts electricity — used in aircraft, vehicles, wires and packaging.")
+ table(["Measure", "Order", "Year"],
  ["<b>Production</b> (25.96 Mt)", "<b>Odisha 71.1%</b> &gt; Gujarat 8.8% &gt; Jharkhand 8.2% &gt; Maharashtra 6.2% &gt; Chhattisgarh 4.1% &gt; MP 1.6%", "2025-26 (IBM, provisional)"],
  ["<b>Resources</b> (6.67 billion t)", "<b>Odisha ~38%</b> &gt; Chhattisgarh ~23% &gt; Andhra Pradesh ~12% &gt; Gujarat ~7% &gt; MP ~5% &gt; Jharkhand ~5%", "NMI, 1.4.2025"])
+ table(["State", "Deposits / mines"],
  ["Odisha", "<b>Panchpatmali</b> (Koraput) — NALCO's mine, one of the largest; alumina refinery at <b>Damanjodi</b>, smelter at <b>Angul</b>. Also Gandhamardan hills, Kalahandi, Rayagada; <b>Niyamgiri</b> (mining refused in 2013 after Dongria Kondh gram sabhas said no)"],
  ["Chhattisgarh / MP", "<b>Amarkantak plateau</b>, Maikal hills, Mainpat (Surguja), Bilaspur–Katni belt; BALCO smelter at Korba"],
  ["Jharkhand", "<b>Lohardaga</b> and Gumla (Netarhat 'pats')"],
  ["Gujarat", "Bhavnagar, Jamnagar, Kutch, Devbhumi Dwarka"],
  ["Maharashtra", "Kolhapur, Ratnagiri, Raigad"],
  ["Tamil Nadu / Karnataka", "Shevaroy and Kolli hills (Salem–Namakkal), Nilgiris; Belagavi, Chikkamagaluru"])
+ trap("<b>Andhra Pradesh</b> has big bauxite resources in the Eastern Ghats (Visakhapatnam agency area) but almost <b>no production</b> — "
       "tribal opposition has kept mines shut. Chhattisgarh is 2nd in resources but only 5th in production. Gujarat, not Jharkhand, "
       "is 2nd in production (2025-26).")
+ p("World: India is <b>6th in bauxite</b> and <b>2nd in primary aluminium</b> (USGS, 2023). Aluminium companies: NALCO (public), "
    "Hindalco (Renukoot, UP), Vedanta (Jharsuguda, Odisha; also BALCO).")
+ h("Copper")
+ p("Copper is an excellent conductor — used in electric wires, motors, electronics and alloys (brass = copper + zinc; bronze = copper + tin).")
+ table(["Measure", "Order", "Year"],
  ["<b>Copper ore production</b> (3.66 Mt)", "<b>Madhya Pradesh 66%</b> &gt; Rajasthan 27% &gt; Jharkhand 6%", "2025-26 (IBM, provisional)"],
  ["Copper ore production", "MP 77% &gt; Rajasthan 20% &gt; Jharkhand 3%", "2024-25"],
  ["<b>Resources</b> (1.9 billion t ore)", "<b>Rajasthan ~49%</b> &gt; Jharkhand ~23% &gt; MP ~17%", "NMI, 1.4.2025"])
+ table(["Mine / belt", "State", "Note"],
  ["<b>Malanjkhand</b>", "Balaghat, MP", "India's largest copper mine (open-cast, moving underground); Hindustan Copper"],
  ["<b>Khetri–Singhana</b>, Kolihan", "Jhunjhunu, Rajasthan (Aravallis)", "Khetri Copper Complex; also Kho-Dariba (Alwar)"],
  ["<b>Singhbhum copper belt</b>: Ghatsila, Mosabani, Rakha, Surda", "East Singhbhum, Jharkhand", "Indian Copper Complex at Ghatsila"],
  ["Agnigundala", "Palnadu/Guntur, AP", "Small"])
+ trap("Rajasthan has the <b>most copper resources</b>, but Madhya Pradesh (Malanjkhand) <b>produces the most</b> copper ore. "
       "Old books list Rajasthan first in production — no longer true.")
+ h("Lead and zinc (and silver)")
+ p("Ores: <b>galena</b> (lead sulphide) and <b>sphalerite / zinc blende</b> (zinc sulphide). Zinc's main use is <b>galvanising</b> steel "
    "against rust; lead goes into batteries and cables. Silver comes out as a <b>by-product</b> when these ores are smelted.")
+ ul("<b>Rajasthan is the sole producer</b> of lead and zinc ore and concentrate (2024-25 and 2025-26, IBM). It holds about <b>89%</b> of "
     "lead–zinc ore resources (NMI 1.4.2025).",
     "<b>Rampura Agucha</b> (Bhilwara) — India's largest zinc mine and one of the world's largest. <b>Sindesar Khurd</b> (Rajsamand) — "
     "a top silver-producing mine. <b>Rajpura–Dariba</b> (Rajsamand), <b>Kayad</b> (Ajmer).",
     "<b>Zawar</b> (Udaipur) — ancient mines; Zawar shows some of the world's earliest evidence of zinc smelting.",
     "Smelters: <b>Chanderiya</b> (Chittorgarh), Debari (Udaipur). All run by <b>Hindustan Zinc Ltd</b> (Udaipur; Vedanta group).",
     "<b>Silver</b>: about <b>633 tonnes</b> in 2025-26, essentially <b>all from Rajasthan</b>; Rajasthan has ~98% of silver-metal resources.",
     "World: India is <b>4th in zinc</b> and <b>5th in lead</b> mine output (USGS, 2023).")
+ h("Gold")
+ table(["Place", "State", "Status"],
  ["<b>Kolar Gold Fields (KGF)</b>", "Kolar, Karnataka", "One of the world's deepest mines (about 3 km). <b>Closed in 2001</b> (Bharat Gold Mines Ltd)"],
  ["<b>Hutti</b>", "Raichur, Karnataka", "<b>Working; gives almost all of India's mined gold</b> (Hutti Gold Mines Ltd, Karnataka government)"],
  ["<b>Jonnagiri</b>", "Kurnool, Andhra Pradesh", "India's <b>first private-sector gold mine</b> (Geomysore Services); commercial production began in <b>2026</b>"],
  ["Lawa / Kunderkocha", "Jharkhand", "Small output"],
  ["Jamui (Karmatiya)", "Bihar", "Largest <b>gold ore resources</b> (low grade); not mined yet"],
  ["Nilambur, Chaliyar river", "Kerala", "Placer (river-sand) gold"])
+ ul("Output is tiny: about <b>1.85 tonnes</b> of gold in 2025-26 (IBM), while India uses hundreds of tonnes a year — so India imports nearly all its gold.",
     "Resources (NMI 1.4.2025): by <b>ore</b>, Bihar ~40% &gt; Rajasthan ~24% &gt; Karnataka ~21%; by <b>metal content</b>, Karnataka ~42% &gt; Rajasthan ~37%.")
+ trap("'Largest gold reserves' = <b>Bihar</b> (by ore quantity, mostly low grade). 'Largest gold producer' = <b>Karnataka</b> (Hutti). "
       "In 2020 a claim of '3,000 tonnes of gold' in <b>Sonbhadra (UP)</b> spread widely; GSI said the real estimate was only about 160 kg of gold.")
+ h("Diamonds")
+ ul("<b>Panna (Madhya Pradesh)</b>: the <b>Majhgawan</b> mine of NMDC is India's only working mechanised diamond mine. All of India's 2025-26 output "
     "(about 8,460 carats) came from MP. MP has about <b>90%</b> of diamond resources (NMI 1.4.2025).",
     "Bunder (Chhatarpur, MP): a large deposit found by Rio Tinto, which left; the block was later auctioned to an Indian company.",
     "Wajrakarur (Anantapur, AP) and the historic <b>Golconda</b> mines (Kollur on the Krishna) — source of the Koh-i-Noor.")
+ h("Other non-ferrous metals")
+ table(["Metal", "Where"],
  ["Tin", "<b>Chhattisgarh</b> (Dantewada–Bastar) is the only producer of tin concentrate; Haryana (Tosham) has most tin-ore resources"],
  ["Titanium (ilmenite, rutile)", "Beach sands — Kerala ~37% of resources, then Tamil Nadu, Telangana, AP, Odisha"],
  ["Zircon", "Beach sands — Kerala ~48%, Odisha ~31%"],
  ["Platinum group", "Small resources in Odisha (Boula–Nuasahi)"])
+ key("1. Bauxite: Odisha first in production (71.1%, 2025-26) and resources; Panchpatmali (Koraput) – NALCO.<br>"
      "2. Copper: production MP (Malanjkhand); resources Rajasthan (Khetri); Singhbhum belt in Jharkhand.<br>"
      "3. Lead, zinc, silver: Rajasthan only — Zawar, Rampura Agucha, Sindesar Khurd; Hindustan Zinc, Udaipur.<br>"
      "4. Gold: Hutti (working), Kolar (closed 2001), Jonnagiri AP (first private mine, 2026); Bihar = largest ore resources.<br>"
      "5. Diamond: Panna, MP (Majhgawan, NMDC).<br>"
      "6. India: 2nd in aluminium, 6th in bauxite, 4th in zinc (USGS 2023).", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-nonmetallic", "Non-Metallic Minerals: Mica, Limestone, Dolomite, Gypsum, Asbestos and Others", (
plain("Non-metallic minerals are used as they are — no metal is smelted out. They go into cement, glass, electricals, "
      "refractories (heat-proof bricks), fertilizers and soil reclamation. Several of them matter for agriculture; "
      "the fertilizer minerals have their own section, [[am-agri]].")
+ h("Mica")
+ p("Mica occurs in <b>pegmatite</b> veins. It splits into very thin, clear sheets, does not conduct electricity and resists heat — so it is used "
    "as an <b>insulator</b> in electrical and electronic goods, and in paints and cosmetics. Types: <b>muscovite</b> (white / 'ruby' mica, the "
    "most valuable), biotite (black), phlogopite.")
+ table(["Belt", "Places", "Note"],
  ["<b>Jharkhand–Bihar belt</b>", "<b>Koderma</b> ('mica capital of India'), Giridih, Hazaribagh (Jharkhand); Gaya, Nawada (Bihar)", "Historic centre; now mostly scrap ('dhibra') collection, linked to child labour"],
  ["<b>Andhra Pradesh</b>", "<b>Nellore</b>", "<b>Leading producer today</b>; AP has the largest share of resources"],
  ["Rajasthan", "Bhilwara, Ajmer, Udaipur", "Second producer"])
+ trap("Old answer: 'Jharkhand leads in mica'. Present IBM year-books show <b>Andhra Pradesh (Nellore)</b> giving most of the crude mica "
       "(64% in the 2015 year-book; Rajasthan next). Koderma is still the famous <b>mica-belt</b> name. India was long the world's largest "
       "producer of sheet mica. Mica became a <b>major mineral again in February 2025</b>.")
+ h("Limestone and marble")
+ p("Limestone (calcium carbonate, a sedimentary rock of Vindhyan, Cuddapah and other systems) is the base of <b>cement</b> (its biggest use) and a "
    "flux in iron and steel, and is used in chemicals, paper, sugar refining and — as agricultural lime — to correct <b>acid soils</b>.")
+ table(["Measure", "Order", "Year"],
  ["<b>Production</b> (484 Mt)", "<b>Rajasthan 23.4%</b> &gt; MP 14.3% &gt; AP 13.4% &gt; Chhattisgarh 10.5% &gt; Karnataka 8.5% &gt; Gujarat, Telangana 5.6% each", "2025-26 (IBM, provisional)"],
  ["<b>Resources</b> (267.5 billion t)", "<b>Karnataka ~24%</b> &gt; AP ~13% &gt; Rajasthan ~12% &gt; Meghalaya ~10% &gt; Gujarat ~9%", "NMI, 1.4.2025"])
+ ul("Cement towns: <b>Satna (MP)</b> is called the 'cement city of India'; also Katni, Chittorgarh, Kalaburagi, Chandrapur, Nalgonda, Kadapa, Bilaspur. India is the <b>2nd-largest cement producer</b> (USGS 2023).",
     "<b>Marble</b> is metamorphosed limestone. <b>Makrana</b> (Nagaur, Rajasthan) supplied the Taj Mahal's marble; Rajasthan gives most of India's marble.")
+ trap("Limestone: <b>Rajasthan produces most</b>, but <b>Karnataka has the most resources</b>.")
+ h("Dolomite")
+ p("Dolomite (calcium–magnesium carbonate) is a flux and refractory in steel plants and is used in glass. Ground dolomite ('dolomitic lime') "
    "corrects acid soils and adds magnesium. Main sources: <b>Birmitrapur</b> (Sundargarh, Odisha — for Rourkela), Bilaspur–Durg area of "
    "Chhattisgarh (Hirri, for Bhilai), Andhra Pradesh, Telangana, MP (Katni), Gujarat, West Bengal. Dolomite is a <b>minor mineral</b> since 2015, "
    "so IBM no longer publishes state production for it.")
+ h("Gypsum")
+ p("Gypsum (hydrated calcium sulphate, CaSO<sub>4</sub>·2H<sub>2</sub>O) forms when salty water evaporates in dry basins. Uses: about "
    "3–5% is mixed into <b>cement</b> to slow its setting; <b>plaster of Paris</b>; and in agriculture for <b>sodic (alkali) soil reclamation</b> "
    "and as a calcium–sulphur fertilizer (see [[am-agri]]).")
+ ul("<b>Rajasthan</b> gives nearly all of India's mined gypsum (about 99% in IBM's 2012-13 year-book) and holds most resources (about 82% in the 2015 "
     "year-book; Jammu &amp; Kashmir about 14%). Districts: <b>Bikaner</b> (Jamsar), Nagaur, Barmer, Jaisalmer, Hanumangarh, Sri Ganganagar.",
     "By-product gypsum: <b>phosphogypsum</b> (from phosphoric-acid plants), <b>FGD gypsum</b> (from thermal power plant chimneys) and marine gypsum from salt pans.",
     "Gypsum is a minor mineral since 2015.")
+ h("Asbestos")
+ ul("Fibrous, fire-proof mineral once used in cement sheets, brake linings and insulation. Breathing its fibres causes <b>asbestosis</b> and lung cancer.",
     "Types: chrysotile (Pulivendula, YSR Kadapa, AP — Cuddapah rocks) and amphibole/tremolite (Ajmer, Bhilwara, Udaipur in Rajasthan).",
     "Resources: Rajasthan ~59%, Karnataka ~36% (NMI 1.4.2025). <b>No new mining leases since 1986</b>; IBM shows <b>nil</b> production in 2025-26.")
+ h("Other industrial minerals")
+ table(["Mineral", "Use", "Where (leader first)"],
  ["<b>Barytes</b>", "Drilling mud for oil wells, paints", "<b>Mangampet</b> (YSR Kadapa, AP) — the world's largest single barytes deposit. India is <b>1st in the world</b> in barite (USGS 2023)"],
  ["Magnesite", "Refractory bricks", "<b>Tamil Nadu (Salem 'chalk hills')</b> 74% of 2025-26 output; Uttarakhand (Almora, Pithoragarh)"],
  ["Graphite", "Pencils, electrodes, EV batteries", "Resources: <b>Arunachal ~35%</b>, J&amp;K ~19%, Jharkhand ~14%; production: Tamil Nadu, Odisha"],
  ["Kyanite / sillimanite", "Refractories", "Kyanite: Lapsa Buru (Jharkhand), Bhandara (Maharashtra — only producer now); sillimanite: Sonapahar (Meghalaya), beach sands"],
  ["Fluorite (fluorspar)", "Steel flux, chemicals", "Amba Dongar (Chhota Udepur, Gujarat); Gujarat 97% of 2025-26 output"],
  ["Wollastonite", "Ceramics, paints", "Rajasthan — the only producer"],
  ["Fuller's earth, bentonite", "Absorbent clay, drilling mud, sulphur-bentonite fertilizer", "Bikaner, Barmer (Rajasthan); Kutch (Gujarat). India is 2nd in the world in bentonite"],
  ["Salt (sea and lake)", "Food, chemicals", "<b>Gujarat</b> (Rann of Kutch, by Agariya salt workers) gives most of India's salt; Sambhar lake (Rajasthan) is the largest inland salt lake"],
  ["Rock salt", "Food, cattle licks", "<b>Mandi</b> (Drang, Guma), Himachal Pradesh — India's only rock-salt mines; Rajasthan has ~95% of resources"],
  ["Vermiculite, perlite", "Potting and nursery media, insulation", "Vermiculite: AP (nearly all 2025-26 output), Tamil Nadu (most resources); perlite: Gujarat"])
+ key("1. Mica: Koderma (Jharkhand) = 'mica capital'; Nellore (AP) = leading producer now; insulator in electricals.<br>"
      "2. Limestone: production Rajasthan, resources Karnataka; Satna = 'cement city'.<br>"
      "3. Gypsum: Rajasthan (Bikaner) — cement setting retarder and sodic-soil amendment.<br>"
      "4. Dolomite: Birmitrapur (Odisha) — steel flux; dolomitic lime for acid soils.<br>"
      "5. Barytes: Mangampet (AP); India 1st in world barite.<br>"
      "6. Asbestos: no new leases since 1986; chrysotile in Cuddapah.<br>"
      "7. Rock salt: Mandi (HP); sea salt: Gujarat.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-agri", "Fertilizer Minerals and the Farm Link (ICAR Focus)", (
plain("Plants need nitrogen (N), phosphorus (P), potassium (K), sulphur (S), calcium, magnesium and micro-nutrients like zinc and boron. "
      "Except nitrogen (made from air using natural gas), all of these come from <b>minerals</b>. India is short of most of them — "
      "it imports <b>all its potash</b> and most of its rock phosphate — so this is a natural ICAR question area.",
      analogy="Natural gas is the kitchen fuel for urea; rock phosphate and potash are the raw groceries; gypsum, lime and pyrites are the "
              "medicines that fix sick (sodic or acid) soils.")
+ h("Mineral → nutrient → use on the farm")
+ table(["Mineral / raw material", "Supplies", "Fertilizer or farm use", "Indian source"],
  ["<b>Natural gas</b> (also naphtha)", "Hydrogen to make ammonia → N", "<b>Urea</b>, ammonium salts", "Mumbai offshore, KG basin, imported LNG; Hazira–Vijaipur–Jagdishpur pipeline was built to feed fertilizer plants"],
  ["<b>Rock phosphate</b> (phosphorite, apatite)", "P", "Single super phosphate (SSP), DAP, phosphoric acid; low-grade rock for direct application and PROM", "<b>Jhamarkotra</b> (Udaipur, Rajasthan); Jhabua and Sagar (MP); Lalitpur (UP); Maldeota–Mussoorie (Uttarakhand); Purulia apatite (WB)"],
  ["<b>Potash</b> (sylvite, polyhalite)", "K", "Muriate of potash (MOP), sulphate of potash", "<b>No production — 100% imported</b>; resources in Rajasthan's Nagaur–Ganganagar basin"],
  ["<b>Sulphur</b> (refinery by-product) and <b>pyrites</b>", "S; sulphuric acid", "Sulphuric acid → SSP and phosphoric acid; elemental and bentonite-sulphur for oilseeds", "Sulphur recovered at refineries (Odisha–Paradip, Kerala–Kochi, Haryana–Panipat); pyrites at <b>Amjhore</b> (Rohtas, Bihar)"],
  ["<b>Gypsum</b> (and phosphogypsum)", "Ca and S", "<b>Reclaims sodic (alkali) soils</b>; Ca + S for groundnut and oilseeds", "Rajasthan (Bikaner, Nagaur, Barmer)"],
  ["<b>Limestone / dolomite</b>", "Ca (and Mg from dolomite)", "<b>Liming of acid soils</b>", "Widely available (see [[am-nonmetallic]])"],
  ["Zinc (from zinc ores)", "Zn", "<b>Zinc sulphate</b> — cures zinc deficiency, e.g. <b>khaira disease</b> of rice", "Rajasthan (Hindustan Zinc)"],
  ["Copper sulphate + lime", "Cu", "<b>Bordeaux mixture</b> — a classic fungicide", "Copper from MP, Rajasthan, Jharkhand"],
  ["Borax", "B", "Boron fertilizer (borax, solubor)", "Puga valley (Ladakh) resources; mostly imported"],
  ["Vermiculite, perlite", "Water-holding medium", "Nursery and hydroponic growing media", "AP, Tamil Nadu; Gujarat"])
+ h("Rock phosphate in detail")
+ table(["Measure", "Order", "Year"],
  ["<b>Production</b> (1.48 Mt phosphorite)", "<b>Rajasthan 70.7%</b> &gt; Madhya Pradesh 29.3% (only two producing states)", "2025-26 (IBM, provisional)"],
  ["Production", "Rajasthan 79.8% &gt; MP 20.2%", "2024-25"],
  ["<b>Resources</b> (542 Mt)", "Rajasthan ~27% &gt; Chhattisgarh ~21% &gt; Jharkhand ~20% &gt; UP ~16% &gt; MP ~11% &gt; Uttarakhand ~4%", "NMI, 1.4.2025"])
+ ul("<b>Jhamarkotra</b> (Udaipur) of Rajasthan State Mines &amp; Minerals Ltd (RSMML) is India's largest rock-phosphate mine.",
     "Imports: about <b>85–90%</b> of rock phosphate needs (Ministry of Chemicals &amp; Fertilizers estimates, 2024-25).",
     "Direct application of finely ground rock phosphate works only in <b>acid soils</b> (roughly pH below 5.5), where acid dissolves it. "
     "<b>PROM</b> (phosphate-rich organic manure) composts low-grade rock phosphate with organic waste.")
+ h("Potash")
+ ul("India has <b>no commercial potash mine</b> and imports all its MOP.",
     "Resources: about 27,300 Mt, of which <b>Rajasthan ~81%</b> (Nagaur–Ganganagar evaporite basin: Nagaur, Bikaner, Hanumangarh, Sri Ganganagar), MP ~12% (NMI 1.4.2025).",
     "In 2025 India auctioned its <b>first potash blocks</b> (Rajasthan; one in Hanumangarh went to Oil India). These are exploration/mining "
     "rights, not working mines yet.")
+ h("Soil-reclamation minerals")
+ table(["Problem soil", "Why it is a problem", "Mineral remedy"],
  ["<b>Sodic / alkali soil</b> (usar, reh, kallar) — Indo-Gangetic plain of UP, Haryana, Punjab", "Too much exchangeable sodium; pH above 8.5; soil disperses and seals",
   "<b>Gypsum</b> (calcium replaces sodium, which is then leached), also phosphogypsum and <b>pyrites</b> (makes acid in soil). CSSRI, <b>Karnal</b> (ICAR) works on this"],
  ["<b>Acid soil</b> — North-East, Kerala, Odisha, Jharkhand hills", "Low pH; aluminium and iron toxicity; P locked up",
   "<b>Lime</b> (ground limestone) or <b>dolomite</b>; basic slag from steel plants; rock phosphate for P"],
  ["Saline soil", "Too much soluble salt (not sodium on clay)", "Leaching with good water and drainage — gypsum is <b>not</b> the main cure"])
+ trap("<b>Gypsum is for sodic (alkali) soil, lime is for acid soil.</b> Mixing these up is the classic error. "
       "Also: potash is <b>not mined</b> in India — any option naming a 'leading potash-producing state' is wrong.")
+ key("1. Potash: 100% imported; resources in Rajasthan (Nagaur–Ganganagar, ~81%); first blocks auctioned 2025.<br>"
      "2. Rock phosphate: Jhamarkotra (Udaipur, RSMML); Rajasthan and MP are the only producers; ~85–90% imported.<br>"
      "3. Gypsum → sodic soils; lime/dolomite → acid soils; pyrites (Amjhore, Bihar) also for alkali soils.<br>"
      "4. Sulphur comes mainly as a refinery by-product; makes sulphuric acid for SSP.<br>"
      "5. Natural gas is the feedstock for urea.<br>"
      "6. Zinc sulphate cures khaira disease of rice; Bordeaux mixture = copper sulphate + lime.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-coal", "Coal and Lignite", (
plain("Coal is plant matter buried for millions of years under heat and pressure. The longer and deeper it is buried, the more carbon it holds "
      "and the more heat it gives. Coal still runs most of India's electricity, steel and cement.")
+ h("Types of coal (by carbon content)")
+ table(["Type", "Carbon", "Remember"],
  ["<b>Anthracite</b>", "Highest, about 80–95%", "Best quality, hard, burns with little smoke. Very little in India (small amounts in J&amp;K)"],
  ["<b>Bituminous</b>", "About 60–80%", "Most of India's coal (Gondwana). <b>Coking coal</b> — the kind that makes coke for blast furnaces — is bituminous"],
  ["<b>Lignite</b> (brown coal)", "About 40–55%", "Low grade, high moisture. <b>Neyveli (Tamil Nadu)</b>; also Rajasthan, Gujarat"],
  ["<b>Peat</b>", "Lowest, under about 40–50%", "First stage of coal formation; little heat, much smoke"])
+ h("Gondwana coal vs Tertiary coal")
+ table(["", "Gondwana coal", "Tertiary coal"],
  ["Age", "About 250 million years (Permian)", "About 15–60 million years"],
  ["Share of resources", "<b>About 99.6%</b> (399.0 of 400.7 billion t, 1.4.2025)", "About 0.4% (1.7 billion t)"],
  ["Where", "Damodar, Son, Mahanadi, Godavari, Wardha valleys", "Assam (Makum), Arunachal (Namchik–Namphuk), Meghalaya (Garo, Khasi, Jaintia hills), Nagaland"],
  ["Quality", "Bituminous; high ash", "Low ash but <b>high sulphur</b>; sub-bituminous"])
+ h("Production by state")
+ table(["Year", "Total", "Order of states"],
  ["<b>2025-26</b> (provisional)", "1,040.8 Mt", "<b>Odisha 25.3%</b> &gt; Chhattisgarh 21.2% &gt; Jharkhand 19.4% &gt; MP 16.7% &gt; Maharashtra 6.4% &gt; Telangana 5.8%"],
  ["2024-25", "<b>1,047.7 Mt — first year above 1 billion tonnes</b>", "Odisha 26.7% &gt; Jharkhand 20.4% &gt; Chhattisgarh 20.3% &gt; MP 16.6% &gt; Telangana 7.1% &gt; Maharashtra 7.0%"])
+ h("Resources by state (GSI, as on 1.4.2025)")
+ table(["State", "Total resources", "Proved part"],
  ["<b>Odisha</b>", "<b>100,976 Mt (25.2%) — largest total</b>", "55,010 Mt"],
  ["<b>Jharkhand</b>", "93,254 Mt (23.3%)", "<b>60,290 Mt — largest proved</b>"],
  ["Chhattisgarh", "85,263 Mt (21.3%)", "45,463 Mt"],
  ["West Bengal", "34,386 Mt (8.6%)", "18,752 Mt"],
  ["Madhya Pradesh", "33,564 Mt (8.4%)", "16,414 Mt"],
  ["Telangana", "23,289 Mt (5.8%)", "11,257 Mt"],
  ["All India", "<b>400,715 Mt (about 401 billion t)</b>", "220,412 Mt"])
+ trap("'Largest coal reserves' — older books say <b>Jharkhand</b>. By GSI's total resources Odisha has been first in recent inventories "
       "(100,976 Mt on 1.4.2025), while Jharkhand still has the largest <b>proved</b> reserves. Odisha is also the largest <b>producer</b>. "
       "Second place in production flips between Jharkhand (2024-25) and Chhattisgarh (2025-26).")
+ ul("<b>Coking coal</b> is only about <b>9%</b> of resources (≈37 billion t); <b>prime coking coal</b> (5.4 billion t) is almost all in <b>Jharia</b>. "
     "So India imports most of the coking coal its steel plants need (mainly from Australia).",
     "Largest coalfields by resources (1.4.2025): <b>Talcher</b> (Odisha, 56.8 billion t) &gt; Mand–Raigarh (Chhattisgarh) &gt; Ib Valley (Odisha).",
     "World: India is the <b>2nd-largest producer</b> (after China) and also a major importer of coal.")
+ h("Coalfields — the map list")
+ table(["River valley / region", "Coalfields", "State", "Remember"],
  ["<b>Damodar valley</b>", "<b>Raniganj</b>", "West Bengal (part in Jharkhand)", "<b>Oldest — mining from 1774</b>; coal-bed methane"],
  ["", "<b>Jharia</b>", "Dhanbad, Jharkhand", "<b>Prime coking coal</b>; underground fires burning since 1916; BCCL"],
  ["", "Bokaro (East, West), Giridih, Ramgarh, North and South Karanpura", "Jharkhand", "Karanpura is a large non-coking field"],
  ["Rajmahal hills", "Rajmahal", "Jharkhand", "Large field in Santhal Pargana"],
  ["<b>Son valley</b>", "<b>Singrauli</b>", "MP–UP border", "'Energy capital of India' — NTPC Vindhyachal, India's largest thermal power station"],
  ["", "Sohagpur, Umaria, Johilla", "MP", ""],
  ["<b>Mahanadi valley</b>", "<b>Talcher</b>, <b>Ib Valley</b>", "Odisha", "Talcher = largest coalfield by resources; MCL"],
  ["Hasdeo / Mand", "<b>Korba</b> (Gevra, Kusmunda), Hasdeo-Arand, Mand-Raigarh, Chirimiri", "Chhattisgarh", "<b>Gevra</b> — Asia's largest open-cast coal mine (SECL)"],
  ["Satpura / Pench", "Pench–Kanhan, Pathakhera", "MP", ""],
  ["<b>Wardha valley</b>", "Wardha, Kamptee", "Maharashtra (Chandrapur, Nagpur)", "WCL"],
  ["<b>Godavari valley</b>", "<b>Singareni</b> (Kothagudem)", "Telangana", "SCCL — only major coal company in the south"],
  ["North-East (Tertiary)", "Makum (Margherita), Namchik–Namphuk, Garo–Khasi–Jaintia hills", "Assam, Arunachal, Meghalaya", "NGT banned unscientific <b>rat-hole mining</b> in Meghalaya (2014)"])
+ h("Lignite")
+ ul("Production 2025-26: <b>41.5 Mt</b> — <b>Tamil Nadu 51%</b> &gt; Gujarat 31% &gt; Rajasthan 18% (IBM).",
     "Resources (1.4.2025): <b>47.4 billion t</b> — <b>Tamil Nadu ~79%</b> (37.5 billion t) &gt; Rajasthan ~14% &gt; Gujarat ~6%; small in Puducherry, J&amp;K, Kerala.",
     "<b>Neyveli</b> (Cuddalore, TN): NLC India Ltd (1956) — mines lignite and burns it in pit-head power stations. Mannargudi (TN) is the largest lignite field by resources.",
     "Rajasthan: Palana, Barsingsar (Bikaner), Giral, Kapurdi (Barmer). Gujarat: Panandhro (Kutch), Bhavnagar.")
+ h("Coal administration")
+ ul("<b>Coal India Ltd</b> (1975, Kolkata; a Maharatna) produces about three-quarters of India's coal through subsidiaries: BCCL (Dhanbad), "
     "CCL (Ranchi), ECL (Sanctoria–Asansol), <b>MCL</b> (Sambalpur), <b>SECL</b> (Bilaspur), NCL (Singrauli), WCL (Nagpur), NEC (Margherita) and "
     "CMPDI (Ranchi, planning).",
     "Singareni Collieries (Telangana) is a joint company of Telangana and the Centre. Captive and commercial mines (private, auctioned since 2020) "
     "produced over 200 Mt in 2025-26.",
     "Coal bed methane (CBM): first commercial production at Raniganj.")
+ key("1. Coal types by carbon: anthracite &gt; bituminous &gt; lignite &gt; peat. Most Indian coal = Gondwana bituminous.<br>"
      "2. Raniganj = oldest coalfield (1774); Jharia = prime coking coal; Singrauli = energy capital; Talcher = largest by resources.<br>"
      "3. Production 2025-26: Odisha &gt; Chhattisgarh &gt; Jharkhand &gt; MP; India crossed 1 billion t in 2024-25.<br>"
      "4. Resources (1.4.2025): Odisha largest total (~401 bt all-India); Jharkhand largest proved.<br>"
      "5. Lignite: Neyveli, Tamil Nadu (~79% of resources).<br>"
      "6. Tertiary coal: North-East, high sulphur. Gevra (Korba) = Asia's largest open-cast coal mine.<br>"
      "7. Coal India: 1975, Kolkata.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-oil", "Petroleum, Natural Gas and Refineries", (
plain("Petroleum (crude oil) and natural gas form from tiny marine organisms buried in <b>Tertiary sedimentary rocks</b>. Oil and gas rise "
      "through porous rock until a dome-shaped fold (<b>anticline</b>) or a fault traps them under a cap of hard rock. India produces only "
      "a little over a tenth of the crude it uses.")
+ h("Production by area")
+ table(["Item", "2025-26 (provisional)", "Order of areas"],
  ["<b>Crude oil</b>", "27.9 Mt (falling slowly; 29.7 Mt in 2021-22)", "<b>Offshore (Mumbai High etc.) 53%</b> &gt; Gujarat 18.5% &gt; Assam 15.8% &gt; Rajasthan 10.6% &gt; AP, Tamil Nadu ~1% each"],
  ["<b>Natural gas</b>", "34.3 billion cubic metres", "<b>Offshore 72%</b> &gt; Assam 9.5% &gt; Rajasthan 4.3% &gt; Tripura 3.5% &gt; Gujarat 2.9% &gt; Tamil Nadu 2.7%"])
+ ul("<b>Import dependence on crude: 88.3% (2024-25) and 88.7% (2025-26 provisional)</b>, PPAC data. India is the world's 3rd-largest oil consumer.",
     "Among states, <b>Gujarat</b> is the largest onshore crude producer, then Assam and Rajasthan. Among gas states, <b>Assam</b> leads onshore.")
+ trap("If the options include 'offshore', the top crude and gas producer is <b>offshore (Mumbai High)</b>, not any state. Among states only, "
       "the answer is <b>Gujarat</b> for crude (2024-25 and 2025-26). Old books that name Assam first are out of date.")
+ h("Oil and gas fields")
+ table(["Field", "State / basin", "Remember"],
  ["<b>Digboi</b>", "Tinsukia, Assam", "Oil struck in <b>1889</b>; India's oldest oilfield in production"],
  ["Naharkatiya (1953), Moran, Hugrijan, Rudrasagar, Lakwa, Galeki", "Upper Assam", "Oil India Ltd (Duliajan) and ONGC"],
  ["<b>Ankleshwar</b>", "Bharuch, Gujarat (Cambay basin)", "ONGC's first big commercial oil find (1960) after Independence"],
  ["Kalol, Mehsana, Nawagam, Kosamba, Lunej (Cambay)", "Gujarat", "Onshore fields of the Cambay basin"],
  ["<b>Mumbai High (Bombay High)</b>", "Arabian Sea, ~160 km off Mumbai", "Found in <b>1974</b> by the rig <b>Sagar Samrat</b>; production from <b>1976</b>; India's largest oilfield. Bassein field nearby is gas-rich"],
  ["<b>Krishna–Godavari (KG) basin</b>", "Off Andhra Pradesh (deep water)", "Reliance's <b>KG-D6</b> gas find (2002), production from 2009; ONGC deep-water blocks"],
  ["Cauvery basin", "Tamil Nadu (Narimanam, Kovilkalappal)", "Small oil and gas"],
  ["<b>Barmer</b> — Mangala, Bhagyam, Aishwariya", "Rajasthan", "Found by Cairn in <b>2004</b>; production from 2009; largest onshore find in decades"],
  ["Tripura gas fields", "Around Agartala", "Gas for power (Palatana)"])
+ h("Refineries")
+ p("India had <b>23 refineries with about 258 million tonnes per year (MMTPA)</b> of capacity on 1 April 2025 (PPAC): 18 public-sector, "
    "3 private, 2 joint ventures. The government put capacity at about <b>272 MMTPA in August 2026</b>, with plans for 300 MMTPA. "
    "India is among the world's top 3–4 refiners and exports petroleum products.")
+ table(["Refinery", "State", "Remember"],
  ["<b>Digboi</b> (IOCL)", "Assam", "<b>1901 — India's oldest</b>; one of the oldest working refineries in the world"],
  ["Guwahati / Noonmati (IOCL)", "Assam", "1962 — first public-sector refinery"],
  ["Barauni (IOCL)", "Bihar", "1964, built with Soviet help"],
  ["Koyali / Gujarat refinery (IOCL)", "Vadodara, Gujarat", "1965"],
  ["Mathura (IOCL)", "UP", "1982; Taj Mahal pollution concern (Taj Trapezium)"],
  ["Panipat, Haldia, Bongaigaon, <b>Paradip</b> (IOCL)", "Haryana, WB, Assam, Odisha", "Paradip (2016) — one of IOCL's newest and largest"],
  ["<b>Numaligarh</b> (NRL)", "Assam", "Set up under the <b>Assam Accord</b> (1985); began 1999"],
  ["<b>Jamnagar</b> (Reliance)", "Gujarat", "<b>World's largest single-site refining complex</b> (two refineries, about 68–70 MMTPA)"],
  ["Vadinar (Nayara Energy)", "Gujarat", "About 20 MMTPA; second-largest private"],
  ["Mumbai (BPCL, HPCL); Kochi (BPCL); Visakhapatnam (HPCL); Bina (BPCL)", "Maharashtra, Kerala, AP, MP", ""],
  ["Mangaluru (MRPL); Chennai–Manali and Nagapattinam (CPCL)", "Karnataka, Tamil Nadu", ""],
  ["Bathinda (HPCL–Mittal, Guru Gobind Singh refinery)", "Punjab", "Joint venture"],
  ["<b>Pachpadra</b> (HPCL Rajasthan Refinery)", "Balotra district, Rajasthan", "9 MMTPA; commercial operation from <b>June 2026</b> — India's first greenfield refinery in about a decade; meant to use Barmer crude along with imports"],
  ["Tatipaka (ONGC)", "AP", "Smallest (mini) refinery"])
+ h("Pipelines, storage and gas terminals")
+ ul("<b>Hazira–Vijaipur–Jagdishpur (HVJ)</b>: India's first cross-state gas pipeline; built mainly to carry gas to fertilizer and power plants of Gujarat, MP and UP.",
     "<b>Naharkatiya–Guwahati–Barauni</b>: India's first crude-oil pipeline (1960s). Others: Salaya–Mathura (crude), Mundra–Panipat, Pradhan Mantri Urja Ganga (Jagdishpur–Haldia–Bokaro–Dhamra gas).",
     "<b>Strategic petroleum reserves</b> (underground caverns, ISPRL): <b>Visakhapatnam</b> (AP), <b>Mangaluru</b> and <b>Padur</b> (Karnataka).",
     "LNG import terminals: <b>Dahej</b> (largest, Petronet), Hazira, Mundra (Gujarat); Dabhol (Maharashtra); Kochi (Kerala); Ennore (TN); Dhamra (Odisha).",
     "Uses of gas: fertilizer (urea), power, city gas (CNG/PNG). Government aims to raise gas from about 6% to 15% of the energy mix.")
+ key("1. Digboi: oil 1889, refinery 1901 — oldest. Ankleshwar 1960. Mumbai High 1974 (Sagar Samrat). Barmer (Mangala) 2004.<br>"
      "2. Crude 2025-26: offshore 53%, then Gujarat (top state), Assam, Rajasthan. Gas: offshore 72%, then Assam.<br>"
      "3. Import dependence ~88–89% (PPAC, 2024-25/2025-26).<br>"
      "4. Jamnagar (Reliance) = world's largest single-site refinery; Numaligarh = Assam Accord.<br>"
      "5. Pachpadra (Balotra, Rajasthan) refinery started 2026.<br>"
      "6. SPRs: Visakhapatnam, Mangaluru, Padur. HVJ = first gas pipeline (for fertilizer plants).", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-atomic", "Atomic and Critical Minerals: Uranium, Thorium, Lithium, Rare Earths", (
plain("Atomic minerals give fuel for nuclear reactors. India has little uranium but huge <b>thorium</b> in beach sands, so Homi Bhabha planned "
      "a <b>three-stage nuclear programme</b> that ends with thorium. Critical minerals such as lithium and rare earths are needed for "
      "batteries, electric vehicles, wind turbines and electronics.")
+ h("Uranium")
+ table(["Mine / deposit", "State", "Remember"],
  ["<b>Jaduguda</b>", "East Singhbhum, Jharkhand", "<b>India's first uranium mine (1967)</b>; UCIL headquarters; mill here"],
  ["Bhatin, Narwapahar, Turamdih, Bagjata, Mohuldih; <b>Banduhurang</b> (open-pit)", "Singhbhum shear zone, Jharkhand", "UCIL mines; second mill at Turamdih"],
  ["<b>Tummalapalle</b>", "YSR Kadapa, Andhra Pradesh (Cuddapah basin)", "<b>Largest uranium reserve in India</b>; underground mine and plant of UCIL"],
  ["Lambapur–Peddagattu", "Nalgonda, Telangana", "Deposit"],
  ["Domiasiat (KPM), Wahkyn", "West Khasi Hills, Meghalaya", "Large sandstone-type deposit; local opposition"],
  ["Rohil", "Sikar, Rajasthan", "Deposit"],
  ["Gogi", "Yadgir, Karnataka", "Deposit"])
+ p("Domestic uranium is not enough; India also imports uranium (for example from Kazakhstan, Canada, Uzbekistan, Russia) for reactors under IAEA safeguards.")
+ h("Thorium and beach-sand minerals")
+ ul("Thorium comes from <b>monazite</b>, a heavy mineral in coastal sands along with <b>ilmenite, rutile</b> (titanium), <b>zircon</b>, <b>garnet</b> and <b>sillimanite</b>.",
     "Atomic Minerals Directorate (AMD) estimate: about <b>13.15 million tonnes of monazite</b> in 136 beach-sand deposits across 8 coastal states (as of January 2026). "
     "India has among the <b>largest thorium resources</b> in the world.",
     "Monazite share by state: <b>Andhra Pradesh is largest</b> (about 3.7–3.8 Mt in Parliament answers), then Tamil Nadu and Odisha (about 2.5–3.2 Mt each), then Kerala.",
     "Famous sand belts: <b>Chavara–Neendakara</b> (Kollam, Kerala), <b>Manavalakurichi</b> (Kanyakumari, TN), <b>Chhatrapur</b> (Ganjam, Odisha — IREL's OSCOM plant), Bhimunipatnam–Srikakulam (AP).",
     "<b>IREL (India) Ltd</b> (Mumbai) alone may handle monazite; beach-sand mining is reserved for government bodies.")
+ trap("Many guides say 'Kerala has the most monazite'. Kerala's sands are the <b>most famous and richest per tonne of sand</b>, but by total "
       "quantity <b>Andhra Pradesh</b> leads in DAE's Parliament answers. If the question asks for 'monazite sands' without numbers, Kerala is the "
       "expected answer.")
+ h("Three-stage nuclear programme")
+ table(["Stage", "Reactor", "Fuel", "Status"],
  ["1", "Pressurised Heavy Water Reactors (PHWR)", "Natural uranium", "Running; the 700 MW indigenous PHWRs (Kakrapar 3–4, Rawatbhata 7) are the newest"],
  ["2", "Fast Breeder Reactors (FBR)", "Plutonium from stage 1 (mixed oxide fuel)", "<b>PFBR, Kalpakkam</b> (500 MW, BHAVINI) reached <b>first criticality on 6 April 2026</b>"],
  ["3", "Thorium reactors (e.g. Advanced Heavy Water Reactor)", "Thorium → uranium-233", "Future"])
+ h("Lithium")
+ ul("<b>Reasi (Salal–Haimna), Jammu &amp; Kashmir</b>: the Ministry of Mines announced in <b>February 2023</b> an <b>inferred (G3) resource of 5.9 million "
     "tonnes of lithium ore</b> found by GSI. It is ore at an early exploration stage, not proven reserves.",
     "Status: auction attempts failed — the first round got too few bidders and the <b>second attempt was annulled after no bids</b> (2024). GSI is doing "
     "more detailed (G2) exploration; no successful auction had been reported by late 2026.",
     "<b>Katghora</b> (Korba, Chhattisgarh) lithium and rare-earth block was the <b>first lithium block successfully auctioned</b> (2024).",
     "Marlagalla (Mandya, Karnataka): a small lithium find by AMD (2021).",
     "Abroad: <b>KABIL</b> (Khanij Bidesh India Ltd, 2019 — a joint company of NALCO, Hindustan Copper and MECL) took lithium blocks in <b>Argentina</b> (Catamarca) in 2024.",
     "The <b>MMDR Amendment Act, 2023</b> removed six minerals — <b>lithium, beryllium, niobium, titanium, tantalum, zirconium</b> — from the reserved "
     "'atomic minerals' list so private firms can explore them, and let the Centre auction critical minerals.")
+ trap("The Reasi find is often reported as '5.9 million tonnes of lithium'. It is 5.9 Mt of <b>lithium-bearing ore</b> (inferred, G3) — the metal "
       "content is far smaller. And it has <b>not</b> started production.")
+ h("Rare earth elements (REE)")
+ ul("17 elements: the 15 <b>lanthanides</b> plus scandium and yttrium. Used in permanent magnets (EV motors, wind turbines), electronics, defence.",
     "Two sources: <b>monazite</b> of beach sands (above), and hard-rock deposits. NMI (1.4.2025) hard-rock REE resources: <b>Maharashtra ~43%</b>, Gujarat ~37%, Rajasthan ~11%.",
     "India has about the <b>3rd-largest rare-earth reserves</b> in the world (USGS). IREL is the main producer (OSCOM, Odisha; rare-earth plant at Aluva, Kerala).",
     "India notified <b>30 critical minerals</b> in 2023 and launched the <b>National Critical Mineral Mission</b> in January 2025.")
+ key("1. Jaduguda (Jharkhand) = first uranium mine, 1967, UCIL; Tummalapalle (AP) = largest uranium reserve.<br>"
      "2. Thorium from monazite of beach sands — Kerala (Chavara), TN (Manavalakurichi), Odisha (Chhatrapur), AP; AMD: ~13.15 Mt monazite.<br>"
      "3. Three stages: PHWR → fast breeder (PFBR Kalpakkam, criticality 6 April 2026) → thorium.<br>"
      "4. Lithium: Reasi, J&amp;K — 5.9 Mt inferred ore (Feb 2023), auction failed; Katghora (Chhattisgarh) first lithium block auctioned.<br>"
      "5. KABIL — overseas critical minerals (Argentina).<br>"
      "6. AMD = Hyderabad; IREL = Mumbai.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-power", "Power: Thermal, Hydro, Nuclear, Solar and Wind", (
plain("India's power comes from <b>conventional</b> sources (coal, gas, oil, large hydro, nuclear) and <b>non-conventional / renewable</b> "
      "ones (solar, wind, small hydro, biomass). Renewables now make up more than half of <i>capacity</i>, but coal still makes most of the "
      "<i>electricity actually generated</i>, because coal plants run day and night.")
+ h("Installed capacity (latest)")
+ table(["Source", "Capacity", "Note"],
  ["<b>Total</b>", "<b>About 560 GW</b> (October 2026)", "Non-fossil share about <b>55%</b>"],
  ["Coal (with lignite)", "About 225 GW coal, ~40% (CEA, 30 Sept 2026)", "Still gives roughly 70% of electricity generated"],
  ["<b>Solar</b>", "<b>174.5 GW</b> (MNRE, 31 Oct 2026)", "Largest renewable; record 44.6 GW added in 2025-26"],
  ["Wind", "59.5 GW", ""],
  ["Large hydro", "52.3 GW", "Plus small hydro 5.2 GW"],
  ["Bio-power", "11.9 GW", "Mostly bagasse cogeneration in sugar mills"],
  ["Nuclear", "<b>8.78 GW</b>", "About 24–25 reactors (sources count differently)"])
+ ul("India reached <b>50% non-fossil capacity in June 2025</b> — five years ahead of its 2030 climate (NDC) target. The next goal is <b>500 GW</b> of non-fossil capacity by 2030.",
     "World position (MNRE, 2025): about <b>4th in total renewable capacity</b>, <b>3rd in solar</b> and <b>4th in wind</b>.")
+ trap("'Share of coal' — in <b>capacity</b> it is about 40%; in <b>generation</b> it is about 70%. 'Non-fossil 50%' refers to capacity, not generation.")
+ h("Leading states (MNRE, as on 31 Oct 2026)")
+ table(["Source", "1st", "2nd", "3rd", "4th", "5th"],
  ["<b>Solar</b>", "<b>Rajasthan</b> 45.6 GW", "Gujarat 36.8", "Maharashtra 20.6", "Tamil Nadu 14.7", "Karnataka 12.7"],
  ["<b>Wind</b>", "<b>Gujarat</b> 17.3 GW", "Tamil Nadu 12.3", "Karnataka 9.0", "Maharashtra 6.5", "Rajasthan 5.8"],
  ["<b>Large hydro</b>", "<b>Himachal Pradesh</b> 11.6 GW", "Uttarakhand 5.0", "Karnataka 3.7", "J&amp;K 3.4", "Andhra Pradesh 3.3"])
+ trap("For years <b>Tamil Nadu</b> led wind power (Muppandal). <b>Gujarat</b> is now first in installed wind capacity; Tamil Nadu is second. "
       "Rajasthan leads solar; for solar + wind together, Rajasthan is also first (43.5 GW, March 2026). <b>Arunachal Pradesh</b> has the largest "
       "<i>hydro potential</i>, but Himachal has the most installed hydro.")
+ h("Famous plants and parks")
+ table(["Type", "Plant / park", "State", "Remember"],
  ["Thermal (coal)", "<b>Vindhyachal</b> (NTPC, Singrauli)", "MP", "India's largest thermal power station"],
  ["", "Mundra (Adani)", "Gujarat", "Largest private thermal plant"],
  ["Solar", "<b>Bhadla Solar Park</b> (2,245 MW)", "Phalodi (earlier Jodhpur district), Rajasthan", "The standard answer for India's largest solar park; among the world's largest"],
  ["", "Pavagada (Shakti Sthala, 2,050 MW)", "Tumakuru, Karnataka", ""],
  ["", "Kurnool Ultra Mega Solar Park (1,000 MW)", "AP", ""],
  ["", "Rewa (750 MW)", "MP", "Supplies Delhi Metro"],
  ["", "<b>Khavda Renewable Energy Park</b> (30 GW planned)", "Kutch, Gujarat", "Solar + wind; being built in phases (several GW already running); set to be the world's largest renewable energy park"],
  ["", "Cochin airport; Modhera", "Kerala; Gujarat", "First fully solar-powered airport (2015); first 24×7 solar village (2022)"],
  ["Wind", "<b>Muppandal</b>", "Kanyakumari, TN", "One of India's largest onshore wind-farm clusters"],
  ["", "Jaisalmer Wind Park", "Rajasthan", ""],
  ["Hydro", "Tehri complex (2,400 MW with pumped storage)", "Bhagirathi, Uttarakhand", "Tallest dam in India"],
  ["", "Koyna (1,960 MW)", "Maharashtra", ""],
  ["", "Nathpa Jhakri (1,500 MW)", "Sutlej, HP", "Large underground station"],
  ["", "Bhakra–Nangal; Srisailam (Krishna)", "HP–Punjab; AP–Telangana", ""],
  ["", "Subansiri Lower (2,000 MW)", "Assam–Arunachal border", "Being commissioned in stages from 2025"],
  ["Geothermal", "Puga valley; Manikaran; Tattapani", "Ladakh; HP; Chhattisgarh", "Puga = India's first geothermal project (ONGC)"],
  ["Tidal (potential)", "Gulf of Khambhat, Gulf of Kutch, Sundarbans", "Gujarat; West Bengal", "No large plant yet"])
+ h("Nuclear power plants")
+ table(["Plant", "State", "Remember"],
  ["<b>Tarapur</b> (TAPS)", "Maharashtra", "<b>First nuclear power plant, 1969</b>; boiling-water reactors from the USA; also two 540 MW PHWRs"],
  ["<b>Rawatbhata</b> (RAPP)", "Rajasthan (near Kota)", "1973, with Canada; most units of any site; RAPP-7 (700 MW) commercial 2025, RAPP-8 fuel loading 2026"],
  ["<b>Kalpakkam</b> (MAPS)", "Tamil Nadu", "1984 — first fully indigenous; also <b>PFBR</b> (criticality 6 April 2026) and IGCAR research centre"],
  ["Narora (NAPS)", "Uttar Pradesh", "1991; on the Ganga"],
  ["<b>Kakrapar</b> (KAPP)", "Gujarat", "1993; <b>KAPP-3</b> = first indigenous 700 MW PHWR"],
  ["Kaiga (KGS)", "Karnataka", "2000; Kaiga-1 set a world record of 962 days' continuous running (2018)"],
  ["<b>Kudankulam</b> (KKNPP)", "Tamil Nadu", "With <b>Russia</b>; 2 × 1,000 MW (VVER) — largest; units 3–6 being built"],
  ["Planned", "Gorakhpur (Haryana), Mahi Banswara (Rajasthan), Chutka (MP), Kovvada (AP), Jaitapur (Maharashtra, with France)", "India targets 100 GW nuclear by 2047"])
+ key("Tamil Nadu has the <b>largest nuclear capacity</b> (Kudankulam + Kalpakkam); Rajasthan has the <b>most reactor units</b> (Rawatbhata). "
      "NPCIL (Mumbai) runs all commercial plants except the PFBR (BHAVINI).")
+ key("1. Capacity ~560 GW (Oct 2026); non-fossil 55%; 50% reached June 2025.<br>"
      "2. Solar: Rajasthan first; Bhadla (2,245 MW) largest park; Khavda (Kutch) 30 GW being built.<br>"
      "3. Wind: Gujarat first now, Tamil Nadu second; Muppandal (Kanyakumari).<br>"
      "4. Hydro: Himachal first in capacity; Tehri tallest dam.<br>"
      "5. Nuclear: Tarapur first (1969); Kudankulam largest (Russia); Kakrapar-3 first 700 MW PHWR.<br>"
      "6. Vindhyachal (Singrauli) = largest thermal plant; coal ≈ 40% of capacity, ≈ 70% of generation.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("am-master", "Master Tables: Mineral → States → Mines, State Leaders, Institutions, World Ranks", (
plain("This section gathers everything from [[am-ferrous]] to [[am-power]] into quick-revision tables. Read the year column — the order "
      "of states changes from year to year.")
+ h("Master table: mineral → ore → leading states → famous mines")
+ table(["Mineral", "Ore / form", "Production leaders (year)", "Resource leader (NMI 1.4.2025)", "Famous mines / places"],
  ["<b>Iron ore</b>", "Haematite, magnetite", "Odisha &gt; Chhattisgarh &gt; Karnataka &gt; Maharashtra &gt; Jharkhand (2025-26)", "Haematite: Odisha; magnetite: Karnataka", "Bailadila, Dalli-Rajhara, Noamundi, Gua, Kiriburu, Barbil, Joda, Ballari–Hospet, Kudremukh (closed), Goa"],
  ["<b>Manganese</b>", "Pyrolusite", "Maharashtra &gt; MP &gt; Odisha &gt; Karnataka &gt; AP (2025-26)", "Odisha", "Balaghat (MP), Nagpur–Bhandara, Sandur, Keonjhar"],
  ["<b>Chromite</b>", "Chromite", "Odisha only (2025-26)", "Odisha (~97%)", "Sukinda valley (Jajpur)"],
  ["<b>Bauxite</b>", "Hydrated aluminium oxide", "Odisha &gt; Gujarat &gt; Jharkhand &gt; Maharashtra (2025-26)", "Odisha &gt; Chhattisgarh &gt; AP", "Panchpatmali (Koraput), Amarkantak, Lohardaga, Kolhapur"],
  ["<b>Copper</b>", "Chalcopyrite", "MP &gt; Rajasthan &gt; Jharkhand (2025-26)", "Rajasthan", "Malanjkhand, Khetri, Ghatsila–Mosabani"],
  ["<b>Lead–zinc</b>", "Galena, sphalerite", "Rajasthan only", "Rajasthan (~89%)", "Rampura Agucha, Zawar, Sindesar Khurd, Rajpura–Dariba"],
  ["<b>Silver</b>", "By-product of lead–zinc", "Rajasthan only", "Rajasthan (~98% of metal)", "Sindesar Khurd; Chanderiya smelter"],
  ["<b>Gold</b>", "Native gold in quartz reefs", "Karnataka (Hutti) — almost all", "Ore: Bihar; metal: Karnataka", "Hutti, Kolar (closed 2001), Jonnagiri (AP, 2026)"],
  ["<b>Diamond</b>", "Kimberlite", "MP only", "MP (~90%)", "Majhgawan, Panna"],
  ["<b>Mica</b>", "Muscovite", "Andhra Pradesh &gt; Rajasthan", "AP", "Nellore; Koderma–Giridih; Bhilwara"],
  ["<b>Limestone</b>", "Calcium carbonate", "Rajasthan &gt; MP &gt; AP &gt; Chhattisgarh (2025-26)", "Karnataka", "Satna, Katni, Chittorgarh, Kalaburagi"],
  ["<b>Gypsum</b>", "Calcium sulphate", "Rajasthan (nearly all)", "Rajasthan", "Bikaner (Jamsar), Nagaur, Barmer"],
  ["<b>Rock phosphate</b>", "Phosphorite, apatite", "Rajasthan &gt; MP (2025-26)", "Rajasthan &gt; Chhattisgarh &gt; Jharkhand", "Jhamarkotra (Udaipur), Jhabua, Maldeota"],
  ["<b>Potash</b>", "Sylvite, polyhalite", "None (imported)", "Rajasthan (~81%)", "Nagaur–Ganganagar basin"],
  ["Pyrites", "Iron sulphide", "—", "Bihar (~94%)", "Amjhore (Rohtas)"],
  ["Magnesite", "Magnesium carbonate", "Tamil Nadu &gt; Uttarakhand", "Tamil Nadu", "Salem chalk hills"],
  ["Barytes", "Barium sulphate", "Andhra Pradesh", "AP", "Mangampet (YSR Kadapa)"],
  ["<b>Coal</b>", "Bituminous (Gondwana)", "Odisha &gt; Chhattisgarh &gt; Jharkhand &gt; MP (2025-26)", "Odisha total; Jharkhand proved (GSI)", "Jharia, Raniganj, Bokaro, Talcher, Korba, Singrauli, Singareni"],
  ["<b>Lignite</b>", "Brown coal", "Tamil Nadu &gt; Gujarat &gt; Rajasthan", "Tamil Nadu (~79%)", "Neyveli, Barsingsar, Panandhro"],
  ["<b>Crude oil</b>", "Petroleum", "Offshore &gt; Gujarat &gt; Assam &gt; Rajasthan (2025-26)", "—", "Mumbai High, Ankleshwar, Digboi, Mangala (Barmer)"],
  ["<b>Natural gas</b>", "Methane", "Offshore &gt; Assam &gt; Rajasthan &gt; Tripura (2025-26)", "—", "Bassein, KG-D6, Tripura"],
  ["<b>Uranium</b>", "Pitchblende / uraninite", "Jharkhand, AP", "—", "Jaduguda, Tummalapalle"],
  ["<b>Thorium</b>", "Monazite", "—", "AP largest; Kerala most famous", "Chavara, Manavalakurichi, Chhatrapur"],
  ["Lithium", "Lithium ore", "None", "—", "Reasi (J&amp;K) inferred; Katghora (Chhattisgarh) auctioned"])
+ h("State → what it leads in")
+ table(["State", "Leads / is famous for"],
  ["<b>Odisha</b>", "Value of mineral output (1st); production of <b>iron ore, bauxite, chromite (100%), coal</b>; resources of haematite, manganese, bauxite, chromite, nickel, coal (total)"],
  ["<b>Rajasthan</b>", "Only producer of <b>lead, zinc, silver, wollastonite</b>; 1st in limestone, rock phosphate, gypsum, marble; resources of copper, potash, lead–zinc, tungsten, rock salt; 2nd by value; Barmer oil"],
  ["<b>Chhattisgarh</b>", "2nd in coal and iron ore (2025-26); only tin-concentrate producer; Bailadila; 2nd in bauxite resources"],
  ["<b>Jharkhand</b>", "Largest <b>proved</b> coal reserves; prime coking coal (Jharia); uranium (Jaduguda); Singhbhum copper; Koderma mica"],
  ["<b>Karnataka</b>", "Gold (Hutti); magnetite resources (~66%); limestone resources (1st); iron ore (Ballari)"],
  ["<b>Madhya Pradesh</b>", "Copper ore (Malanjkhand); diamond (Panna, only producer); 2nd in manganese and limestone; most reporting mines"],
  ["<b>Maharashtra</b>", "1st in manganese (2025-26); only kyanite/sillimanite producer; largest hard-rock REE resources; Mumbai High offshore"],
  ["<b>Andhra Pradesh</b>", "Mica (Nellore); barytes (Mangampet); uranium (Tummalapalle); largest monazite; vermiculite; new gold mine (Jonnagiri)"],
  ["<b>Tamil Nadu</b>", "Lignite (Neyveli); magnesite (Salem); graphite output; largest nuclear capacity; garnet resources"],
  ["<b>Gujarat</b>", "Top onshore crude state; 2nd in lignite and bauxite; fluorite; salt; 1st in wind power; Jamnagar refinery"],
  ["<b>Kerala</b>", "Titanium and zircon resources (beach sands); monazite sands of Chavara"],
  ["<b>Assam</b>", "Oldest oil (Digboi); top onshore gas state; Tertiary coal"],
  ["<b>Bihar</b>", "Largest gold-ore resources (Jamui); pyrites (Amjhore)"],
  ["Himachal Pradesh", "Rock salt (Mandi); largest installed hydro"],
  ["J&amp;K / Ladakh", "Lithium (Reasi, inferred); sapphire (Paddar); borax and sulphur (Puga valley, Ladakh)"])
+ h("Mine / field → mineral → state (quick table)")
+ table(["Mine / field", "Mineral", "State"],
  ["Bailadila", "Iron ore", "Chhattisgarh"], ["Dalli-Rajhara", "Iron ore", "Chhattisgarh"],
  ["Noamundi, Gua, Kiriburu", "Iron ore", "Jharkhand"], ["Badampahar, Barbil, Joda", "Iron ore", "Odisha"],
  ["Kudremukh", "Iron ore (magnetite)", "Karnataka"], ["Ballari–Hospet, Donimalai", "Iron ore", "Karnataka"],
  ["Surjagarh", "Iron ore", "Maharashtra"], ["Balaghat", "Manganese (also Malanjkhand copper)", "MP"],
  ["Sandur", "Manganese, iron ore", "Karnataka"], ["Sukinda", "Chromite", "Odisha"],
  ["Panchpatmali", "Bauxite", "Odisha"], ["Lohardaga", "Bauxite", "Jharkhand"], ["Amarkantak", "Bauxite", "MP–Chhattisgarh"],
  ["Malanjkhand", "Copper", "MP"], ["Khetri", "Copper", "Rajasthan"], ["Ghatsila, Mosabani", "Copper", "Jharkhand"],
  ["Zawar", "Lead–zinc", "Rajasthan"], ["Rampura Agucha", "Zinc–lead", "Rajasthan"], ["Sindesar Khurd", "Zinc, silver", "Rajasthan"],
  ["Hutti", "Gold", "Karnataka"], ["Kolar (KGF)", "Gold (closed 2001)", "Karnataka"], ["Jonnagiri", "Gold", "Andhra Pradesh"],
  ["Majhgawan (Panna)", "Diamond", "MP"], ["Koderma", "Mica", "Jharkhand"], ["Nellore", "Mica", "Andhra Pradesh"],
  ["Jhamarkotra", "Rock phosphate", "Rajasthan"], ["Amjhore", "Pyrites", "Bihar"], ["Jamsar (Bikaner)", "Gypsum", "Rajasthan"],
  ["Makrana", "Marble", "Rajasthan"], ["Mangampet", "Barytes", "Andhra Pradesh"], ["Salem", "Magnesite", "Tamil Nadu"],
  ["Mandi (Drang)", "Rock salt", "Himachal Pradesh"], ["Birmitrapur", "Dolomite, limestone", "Odisha"],
  ["Jaduguda", "Uranium", "Jharkhand"], ["Tummalapalle", "Uranium", "Andhra Pradesh"], ["Chavara", "Monazite (thorium)", "Kerala"],
  ["Reasi (Salal–Haimna)", "Lithium (inferred)", "J&amp;K"], ["Katghora", "Lithium, REE", "Chhattisgarh"],
  ["Jharia", "Coking coal", "Jharkhand"], ["Raniganj", "Coal (oldest)", "West Bengal"], ["Talcher", "Coal", "Odisha"],
  ["Korba (Gevra)", "Coal", "Chhattisgarh"], ["Singrauli", "Coal", "MP–UP"], ["Singareni", "Coal", "Telangana"],
  ["Makum", "Tertiary coal", "Assam"], ["Neyveli", "Lignite", "Tamil Nadu"],
  ["Digboi", "Oil (1889) + refinery (1901)", "Assam"], ["Ankleshwar", "Oil", "Gujarat"], ["Mumbai High", "Oil and gas", "Offshore (Maharashtra)"],
  ["KG-D6", "Natural gas", "Offshore Andhra Pradesh"], ["Mangala (Barmer)", "Oil", "Rajasthan"])
+ h("Institutions")
+ table(["Body", "Founded", "Headquarters", "Work"],
  ["<b>Geological Survey of India (GSI)</b>", "<b>1851</b>", "<b>Kolkata</b>", "Mapping and exploring minerals (Ministry of Mines); one of the oldest such surveys in the world"],
  ["<b>Indian Bureau of Mines (IBM)</b>", "1948", "<b>Nagpur</b>", "Regulates mines, publishes Indian Minerals Yearbook and the National Mineral Inventory"],
  ["Mineral Exploration &amp; Consultancy Ltd (MECL)", "1972", "Nagpur", "Detailed exploration"],
  ["<b>NMDC Ltd</b>", "1958", "Hyderabad", "Largest iron-ore miner (Bailadila, Donimalai); Panna diamonds"],
  ["MOIL Ltd", "1962", "Nagpur", "Largest manganese-ore producer"],
  ["KIOCL Ltd", "1976", "Bengaluru", "Ran Kudremukh; now pellets"],
  ["<b>Coal India Ltd</b>", "1975", "<b>Kolkata</b>", "About three-quarters of India's coal"],
  ["NLC India Ltd", "1956", "Neyveli, Tamil Nadu", "Lignite mining and power"],
  ["<b>Hindustan Copper Ltd</b>", "1967", "Kolkata", "Khetri, Malanjkhand, Ghatsila"],
  ["<b>NALCO</b>", "1981", "<b>Bhubaneswar</b>", "Bauxite (Panchpatmali), alumina (Damanjodi), smelter (Angul)"],
  ["<b>Hindustan Zinc Ltd</b>", "1966", "<b>Udaipur</b>", "Lead, zinc, silver (Vedanta group)"],
  ["Hutti Gold Mines Ltd", "—", "Hutti, Karnataka", "India's main gold producer (Karnataka government)"],
  ["RSMML", "—", "Udaipur", "Rock phosphate (Jhamarkotra), gypsum, lignite"],
  ["<b>ONGC</b>", "1956", "Dehradun (registered office New Delhi)", "Largest oil and gas producer; Mumbai High"],
  ["<b>Oil India Ltd</b>", "1959", "<b>Duliajan, Assam</b>", "Oil and gas in Assam, Arunachal, Rajasthan"],
  ["<b>UCIL</b> (Uranium Corporation of India)", "1967", "<b>Jaduguda, Jharkhand</b>", "Uranium mining and milling"],
  ["<b>Atomic Minerals Directorate (AMD)</b>", "1949", "<b>Hyderabad</b>", "Exploration of uranium, thorium, rare metals"],
  ["IREL (India) Ltd", "1950", "Mumbai", "Beach-sand minerals, monazite, rare earths"],
  ["NPCIL", "1987", "Mumbai", "Runs nuclear power plants"],
  ["KABIL", "2019", "—", "Buys critical-mineral assets abroad (NALCO + HCL + MECL)"],
  ["IIT (ISM) Dhanbad; CSIR–CIMFR", "1926; —", "Dhanbad", "Mining education; mining and fuel research"])
+ h("India's world rank")
+ table(["Item", "India's rank", "Source / year"],
  ["Coal production", "<b>2nd</b> (after China)", "2024-25"],
  ["Crude steel", "<b>2nd</b>", "USGS 2023"],
  ["Sponge iron (DRI)", "<b>1st</b> (36% of world)", "USGS 2023"],
  ["Aluminium (smelter)", "<b>2nd</b>", "USGS 2023"],
  ["Cement", "<b>2nd</b>", "USGS 2023"],
  ["Iron ore (iron content)", "<b>4th</b>", "USGS 2023"],
  ["Zinc (mine)", "<b>4th</b>", "USGS 2023"],
  ["Lead", "5th", "USGS 2023"],
  ["Bauxite", "6th", "USGS 2023"],
  ["Barite (barytes)", "<b>1st</b>", "USGS 2023"],
  ["Rare-earth reserves", "3rd", "USGS (2023 yearbook)"],
  ["Sheet mica", "Historically 1st", "No recent official rank"],
  ["Oil consumption", "3rd", "2025-26"],
  ["Renewable capacity / solar / wind", "4th / 3rd / 4th", "MNRE, 2025"])
+ trap("Ranks are not the same as reserves. India is 2nd in coal <b>production</b> but is also a big coal <b>importer</b>; 6th in bauxite output "
       "but 2nd in aluminium (it imports some alumina and refines a lot). Older books give bauxite as 5th — use the latest year you can.")
+ note("Errors to avoid from older notes: 'Jharkhand has the largest coal reserves' (only <i>proved</i> reserves now; Odisha leads in total resources); "
       "'Odisha is the largest manganese producer' (Maharashtra in 2024-25 and 2025-26); 'Tamil Nadu leads wind' (Gujarat now); "
       "'Jharkhand leads mica' (Andhra Pradesh leads production).")
+ key("1. GSI 1851 Kolkata; IBM 1948 Nagpur; NMDC Hyderabad; NALCO Bhubaneswar; HZL Udaipur; UCIL Jaduguda; AMD Hyderabad; OIL Duliajan.<br>"
      "2. Odisha: iron ore, bauxite, chromite, coal. Rajasthan: lead, zinc, silver, limestone, gypsum, rock phosphate.<br>"
      "3. MP: copper ore, diamond. Karnataka: gold, magnetite. AP: mica, barytes, uranium (Tummalapalle). TN: lignite, magnesite.<br>"
      "4. Production vs resources differ: copper (MP vs Rajasthan), limestone (Rajasthan vs Karnataka), manganese (Maharashtra vs Odisha), gold (Karnataka vs Bihar).<br>"
      "5. World: 2nd coal, 2nd steel, 2nd aluminium, 1st sponge iron, 1st barite, 4th iron ore, 6th bauxite.", "Most likely to be asked")
)),
]
