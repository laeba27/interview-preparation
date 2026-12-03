"""Part 4 — Crops and Their States (ASRB–ICAR geography page).

Crop seasons and classification; cereals, millets, pulses, oilseeds, cash crops, plantation crops, spices and
horticulture crop by crop (climate, soil, top states, world rank); master tables; cropping systems, revolutions and
GI tags; MSP, CACP and research institutes.

Data years (state every ranking with its year):
- National production: DA&FW Final Estimates 2024-25 (20 Nov 2025); 2025-26 Third Advance Estimates (27 May 2026).
- State shares for most field crops: Agricultural Statistics at a Glance 2024 (DES), tables 2.x(b), year 2023-24.
- State figures 2024-25 for rice, wheat, pulses: RBI Handbook of Statistics on Indian States 2024-25 (DA&FW data).
- Cotton by state: COCPC meeting of 08.12.2025 (PIB, 19 Dec 2025). Millets 2024-25: PIB, 8 Aug 2025.
- Spices by state: Spices Board, 'Major spice state-wise area and production', 2024-25 final.
- Horticulture: 2024-25 final national totals; state totals from ASG 2024 table 2.48 (2024-25 first advance).
- World ranks: PIB backgrounder, March 2026 (FAO-based), plus USDA/Government claim on rice (Jan 2026).
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 4 — Crops and Their States"
NAV = "Crops &amp; States"

SECTIONS = [

# ---------------------------------------------------------------------------------------------------------------
S("acr-seasons", "Crop Seasons, Crop Groups and How Plants Differ", (
plain("India grows crops in <b>three seasons</b>. The season depends on rain and temperature. The <b>kharif</b> season "
      "starts with the south-west monsoon. The <b>rabi</b> season uses the cool, dry winter. The short <b>zaid</b> season "
      "fills the hot gap between them. Exams ask two things again and again: <b>which season a crop belongs to</b>, and "
      "<b>which group</b> it falls in (cereal, millet, pulse, oilseed, fibre ...).",
      analogy="Think of the farm year as three shifts: the monsoon shift (kharif), the winter shift (rabi) and a short "
              "summer overtime shift (zaid).")
+ h("The three crop seasons")
+ table(["Season", "Sown", "Harvested", "Needs", "Main crops"],
  ["<b>Kharif</b> (monsoon crop)", "June–July (with monsoon onset)", "September–October",
   "Heat, high humidity, plenty of rain", "<b>Rice</b>, maize, jowar, bajra, ragi, <b>tur (arhar)</b>, moong, urad, "
   "<b>groundnut</b>, <b>soybean</b>, sesame, <b>cotton</b>, <b>jute</b>, sugarcane (planted), turmeric"],
  ["<b>Rabi</b> (winter crop)", "October–December", "March–April (May in the hills)",
   "Cool growing period, bright sun and warmth at ripening; winter rain from western disturbances helps",
   "<b>Wheat</b>, barley, <b>gram (chana)</b>, <b>masoor (lentil)</b>, peas, <b>mustard/rapeseed</b>, linseed, "
   "safflower, rabi jowar (Maharashtra–Karnataka), potato (plains), cumin, coriander"],
  ["<b>Zaid</b> (summer crop)", "March", "June", "Hot, dry; needs irrigation",
   "Watermelon, muskmelon, cucumber, bitter gourd, vegetables, fodder, <b>summer moong</b>, summer rice in some states"])
+ ul("<b>Word meaning:</b> 'kharif' is Arabic for <i>autumn</i> (the harvest time of monsoon crops); 'rabi' is Arabic for "
     "<i>spring</i> (the harvest time of winter crops). The names describe the <b>harvest</b>, not the sowing.",
     "<b>Zaid kharif</b> and <b>zaid rabi</b>: some books split zaid into two. Zaid kharif (Aug–Sept sown, Dec–Jan "
     "harvested; e.g., toria, rice) and zaid rabi (Feb–March sown, April–May harvested; e.g., melons).",
     "Since <b>2022-23</b> the Agriculture Ministry reports a separate <b>'summer'</b> season in its production "
     "estimates (summer rice, maize, bajra, moong, groundnut). Before that, summer crops were counted inside rabi.",
     "Some crops grow in <b>more than one season</b>: rice (kharif + rabi in the south + summer 'boro'), maize "
     "(kharif + rabi in Bihar), jowar (kharif + rabi), urad and moong (kharif + summer), groundnut (kharif + rabi in "
     "the south).")
+ h("Rice has three seasons of its own (West Bengal, Assam, Odisha)")
+ table(["Name", "Season", "Note"],
  ["<b>Aus</b>", "Autumn rice: sown May–June, cut Sept–Oct", "Short-duration, pre-monsoon showers"],
  ["<b>Aman</b>", "Winter rice: sown June–July, cut Nov–Dec", "<b>The main rice crop</b> (largest share)"],
  ["<b>Boro</b>", "Summer rice: sown Nov–Feb, cut March–May", "Irrigated; high yield"])
+ trap("<b>Aman</b> is the main rice crop of eastern India, even though it is harvested in winter. "
       "<b>Boro</b> is the summer (irrigated) rice. In Assam, 'Ahu' = Aus and 'Sali' = Aman.")
+ h("Groups of crops (what exams mean by each word)")
+ table(["Group", "What it means", "Examples"],
  ["<b>Foodgrains</b>", "Cereals + pulses (the government's official definition)", "Rice, wheat, millets, maize, barley + all pulses"],
  ["<b>Cereals</b>", "Grains of the grass family (Poaceae); give starch", "Rice, wheat, maize, barley, oats + millets"],
  ["<b>Coarse cereals / 'Nutri-cereals'</b>", "Cereals other than rice and wheat. Renamed <b>Nutri-cereals</b> in 2018; "
   "the millets are now called <b>Shree Anna</b>", "Jowar, bajra, ragi, small millets, maize, barley"],
  ["<b>Pulses</b>", "Seeds of legumes (Fabaceae); rich in protein; roots fix nitrogen", "Gram, tur, moong, urad, masoor, peas, rajma"],
  ["<b>Oilseeds</b>", "Seeds pressed for edible or industrial oil. 'Nine oilseeds' = groundnut, rapeseed-mustard, soybean, "
   "sunflower, sesame, safflower, nigerseed, linseed, castor", "Groundnut, mustard, soybean, sunflower, sesame, castor"],
  ["<b>Fibre crops</b>", "Grown for fibre", "Cotton ('silver fibre'/'white gold'), jute ('golden fibre'), mesta, sunhemp"],
  ["<b>Sugar crops</b>", "Grown for sugar", "Sugarcane (sugar beet is minor in India)"],
  ["<b>Plantation crops</b>", "Perennial crops grown on large estates, often for export", "Tea, coffee, rubber, coconut, arecanut, cashew, cocoa, oil palm"],
  ["<b>Horticulture crops</b>", "Fruits, vegetables, flowers, spices, plantation crops, medicinal and aromatic plants", "Mango, banana, potato, onion, rose"],
  ["<b>Cash / commercial crops</b>", "Grown mainly for sale, not home use", "Cotton, jute, sugarcane, tobacco, oilseeds, plantation crops"])
+ trap("Maize and barley are <b>coarse cereals</b> but they are <b>not millets</b>. Groundnut and soybean are "
       "<b>legumes</b> (Fabaceae) but they are counted as <b>oilseeds</b>, not pulses.")
+ h("C3, C4 and CAM plants")
+ p("These are three ways plants fix carbon dioxide in photosynthesis. <b>C4 plants</b> have a special leaf structure "
    "(<b>Kranz anatomy</b>) and almost no wasteful 'photorespiration', so they work better in heat and bright light and use "
    "water more efficiently.")
+ table(["Type", "First product", "Suits", "Crops"],
  ["<b>C3</b>", "3-carbon acid (PGA)", "Cool, moderate climates", "Rice, wheat, barley, oats, all pulses, most oilseeds, potato, cotton, tobacco"],
  ["<b>C4</b>", "4-carbon acid (oxaloacetate)", "Hot, sunny, dry", "<b>Maize, sugarcane, jowar (sorghum), bajra</b>, many grasses, amaranth"],
  ["<b>CAM</b>", "Opens pores at night", "Deserts", "Pineapple, agave, cactus, aloe"])
+ trap("<b>Rice is C3</b> even though it grows in hot, wet places. The C4 crops to remember are <b>maize, sugarcane, "
       "sorghum and bajra</b>. Pineapple is CAM.")
+ h("Day length (photoperiod)")
+ ul("<b>Short-day crops</b> flower when days get shorter: rice, soybean, jowar, tobacco.",
     "<b>Long-day crops</b> flower when days get longer: wheat, barley, oats, mustard, peas.",
     "<b>Day-neutral</b>: maize (most hybrids), tomato, sunflower, cucumber.")
+ h("Scientific names and plant families (asked in the General Agriculture paper)")
+ table(["Crop", "Scientific name", "Family"],
  ["Rice", "<i>Oryza sativa</i>", "Poaceae (grass)"], ["Wheat (bread)", "<i>Triticum aestivum</i>", "Poaceae"],
  ["Maize", "<i>Zea mays</i>", "Poaceae"], ["Jowar", "<i>Sorghum bicolor</i>", "Poaceae"],
  ["Bajra", "<i>Pennisetum glaucum</i> (now <i>Cenchrus americanus</i>)", "Poaceae"], ["Ragi", "<i>Eleusine coracana</i>", "Poaceae"],
  ["Sugarcane", "<i>Saccharum officinarum</i>", "Poaceae"], ["Gram (chickpea)", "<i>Cicer arietinum</i>", "Fabaceae (legume)"],
  ["Tur / arhar (pigeon pea)", "<i>Cajanus cajan</i>", "Fabaceae"], ["Moong (green gram)", "<i>Vigna radiata</i>", "Fabaceae"],
  ["Urad (black gram)", "<i>Vigna mungo</i>", "Fabaceae"], ["Masoor (lentil)", "<i>Lens culinaris</i>", "Fabaceae"],
  ["Groundnut", "<i>Arachis hypogaea</i>", "Fabaceae"], ["Soybean", "<i>Glycine max</i>", "Fabaceae"],
  ["Mustard (Indian)", "<i>Brassica juncea</i>", "Brassicaceae"], ["Sunflower", "<i>Helianthus annuus</i>", "Asteraceae"],
  ["Sesame (til)", "<i>Sesamum indicum</i>", "Pedaliaceae"], ["Castor", "<i>Ricinus communis</i>", "Euphorbiaceae"],
  ["Cotton (American upland)", "<i>Gossypium hirsutum</i>", "Malvaceae"], ["Jute", "<i>Corchorus capsularis</i> (white), <i>C. olitorius</i> (tossa)", "Malvaceae"],
  ["Tea", "<i>Camellia sinensis</i>", "Theaceae"], ["Coffee", "<i>Coffea arabica</i>, <i>C. canephora</i> (robusta)", "Rubiaceae"],
  ["Rubber", "<i>Hevea brasiliensis</i>", "Euphorbiaceae"], ["Coconut", "<i>Cocos nucifera</i>", "Arecaceae (palm)"],
  ["Oil palm", "<i>Elaeis guineensis</i>", "Arecaceae"], ["Black pepper", "<i>Piper nigrum</i>", "Piperaceae"],
  ["Cardamom (small)", "<i>Elettaria cardamomum</i>", "Zingiberaceae"], ["Turmeric", "<i>Curcuma longa</i>", "Zingiberaceae"],
  ["Ginger", "<i>Zingiber officinale</i>", "Zingiberaceae"], ["Saffron", "<i>Crocus sativus</i>", "Iridaceae"],
  ["Potato / tomato / chilli / tobacco", "<i>Solanum tuberosum</i> / <i>S. lycopersicum</i> / <i>Capsicum annuum</i> / <i>Nicotiana tabacum</i>", "Solanaceae"],
  ["Mango", "<i>Mangifera indica</i>", "Anacardiaceae (same family as cashew)"], ["Banana", "<i>Musa</i> spp.", "Musaceae"],
  ["Onion", "<i>Allium cepa</i>", "Amaryllidaceae (old: Liliaceae)"])
+ h("Which part do we eat or use?")
+ table(["Part", "Crops"],
  ["Seed / grain", "Cereals, pulses, mustard, coffee (bean), nutmeg (seed), cardamom (seeds in a capsule)"],
  ["Pod grows <b>under the soil</b> (geocarpy)", "<b>Groundnut</b> — the flower is above ground; the pod is pushed into the soil"],
  ["Stem tuber", "<b>Potato</b> (it is a stem, not a root — it has 'eyes', which are buds)"],
  ["Rhizome (underground stem)", "<b>Ginger, turmeric</b>"], ["Root", "Carrot, radish, sweet potato, cassava (tapioca)"],
  ["Bulb (fleshy leaf bases)", "Onion, garlic"], ["Stigma", "<b>Saffron</b> (about 1.5 lakh flowers for 1 kg)"],
  ["Dried flower bud", "<b>Clove</b>"], ["Dried unripe fruit", "<b>Black pepper</b> (white pepper = ripe fruit with skin removed)"],
  ["Bark", "Cinnamon"], ["Aril (coat around seed)", "Mace (from nutmeg)"], ["Leaf", "Tea, tobacco"],
  ["Latex (milky sap)", "Rubber"], ["Fibre from seed hairs", "Cotton"], ["Fibre from stem (bast)", "Jute, mesta, sunhemp, flax"])
+ trap("Potato is a <b>stem</b> tuber; sweet potato is a <b>root</b>. Ginger and turmeric are <b>rhizomes</b> "
       "(stems), not roots. Saffron is the <b>stigma</b>; clove is a <b>flower bud</b>.")
+ h("Useful terms")
+ ul("<b>Net sown area</b>: land sown at least once in a year. <b>Gross cropped area</b>: land counted once for every crop "
     "grown on it. <b>Cropping intensity</b> = gross cropped area ÷ net sown area × 100 (India: a little above 150%).",
     "<b>Ratoon crop</b>: a new crop grown from the stubble left after harvest (sugarcane, banana, some rice).",
     "<b>Rainfed farming</b>: no irrigation; about half of India's net sown area. Millets, pulses and oilseeds are mostly rainfed.",
     "<b>Dryland farming</b>: farming where rain is below about 75 cm a year, with moisture-saving methods.")
+ key("Kharif = rice, cotton, jute, soybean, groundnut, tur, maize, bajra. Rabi = wheat, gram, masoor, mustard, barley, "
      "peas. Zaid = melons, cucumber, summer moong. Foodgrains = cereals + pulses. C4 = maize, sugarcane, sorghum, bajra.")
+ key("1. Kharif is sown June–July and harvested Sept–Oct; rabi is sown Oct–Dec and harvested March–April; zaid is March–June.<br>"
      "2. Wheat, gram, mustard, masoor, barley, peas = rabi; rice, cotton, jute, groundnut, soybean, tur = kharif.<br>"
      "3. Foodgrains = cereals + pulses; coarse cereals were renamed 'nutri-cereals' (2018) and millets are 'Shree Anna'.<br>"
      "4. Aman is the main (winter) rice of Bengal; boro is summer rice.<br>"
      "5. Maize, sugarcane, sorghum and bajra are C4 plants; rice and wheat are C3.<br>"
      "6. Groundnut shows geocarpy; potato is a stem tuber; saffron is a stigma; clove is a flower bud.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-cereals", "Rice, Wheat and Maize", (
plain("Rice and wheat are India's two main food crops. Together they make up about three-quarters of all foodgrains. "
      "Maize is now the third big cereal and the fastest-growing one, because it feeds poultry and makes ethanol. In "
      "<b>2024-25</b> (final estimates, 20 Nov 2025) India produced a record <b>357.73 million tonnes (MT)</b> of "
      "foodgrains: rice <b>150.18 MT</b>, wheat <b>117.94 MT</b>, maize <b>43.41 MT</b>. The <b>2025-26</b> third "
      "advance estimates (May 2026) are higher still: foodgrains <b>376.56 MT</b>, rice about <b>154 MT</b>, wheat "
      "about <b>120.7 MT</b>.")
+ h("Rice (paddy) — kharif, the No. 1 crop by area")
+ table(["Feature", "Detail"],
  ["Climate", "Hot and humid: <b>above 25°C</b>, <b>100 cm+ rain</b> (less where irrigated). Needs standing water in the field during growth"],
  ["Soil", "<b>Clayey alluvial</b> soil that holds water; also grown on deltas, red and laterite soils with irrigation"],
  ["Where", "Deltas and coasts (Ganga–Brahmaputra, Mahanadi, Godavari, Krishna, Kaveri), the Ganga plain, and irrigated Punjab–Haryana"],
  ["Top states, <b>2024-25 final</b>", "<b>1. Uttar Pradesh</b> (20.76 MT), <b>2. Telangana</b> (17.45), <b>3. West Bengal</b> (16.02), 4. Punjab (14.36), 5. Chhattisgarh (10.37), 6. Odisha (9.53)"],
  ["Top states, 2023-24", "1. Telangana (16.87 MT), 2. Uttar Pradesh (15.99), 3. West Bengal (15.69), 4. Punjab (14.36)"],
  ["Highest yield", "<b>Punjab</b> (about 4.5 tonnes per hectare in 2023-24) — almost fully irrigated"],
  ["Largest area", "Uttar Pradesh, then West Bengal and Telangana (2023-24)"],
  ["World", "India: <b>largest exporter</b> of rice (about 40% of world rice trade). Production rank: 2nd in FAO-based lists; "
   "the Government and USDA said in Jan 2026 that India <b>overtook China as the largest producer</b> in 2024-25"],
  ["Research", "<b>NRRI, Cuttack</b> (old CRRI, 1946); <b>IIRR, Hyderabad</b>; IRRI (international) is in the Philippines"])
+ ul("<b>Kuttanad</b> (Alappuzha, Kerala) grows rice <b>below sea level</b> (up to about 2 m) on reclaimed land around the "
     "Vembanad lake. FAO recognised it as a <b>GIAHS</b> (Globally Important Agricultural Heritage System) in 2013. It is "
     "called the 'rice bowl of Kerala'.",
     "<b>Pokkali</b> rice (Kerala) grows in <b>saline</b> coastal water, alternating with prawn farming. It has a GI tag.",
     "<b>Basmati</b> is a long, aromatic rice of the Indo-Gangetic plain; its GI covers 7 states (see [[acr-systems]]). "
     "<b>Pusa Basmati 1121</b> (IARI) is the famous export variety.",
     "<b>IR-8</b> ('miracle rice', from IRRI) and <b>Taichung Native-1</b> started the rice part of the Green Revolution (1966).",
     "<b>SRI</b> (System of Rice Intensification) and <b>DSR</b> (direct-seeded rice) save water; DSR avoids transplanting.",
     "In May 2025 ICAR released the <b>world's first genome-edited rice varieties</b>: <b>DRR Dhan 100 (Kamala)</b> and "
     "<b>Pusa DST Rice 1</b>.",
     "<b>Golden rice</b> is rice engineered to carry beta-carotene (vitamin A).")
+ trap("The old textbook answer for 'largest rice producer state' is <b>West Bengal</b>. Official data now say otherwise: "
       "<b>Telangana</b> was first in 2023-24 and <b>Uttar Pradesh</b> was first in 2024-25 (final). If an option list "
       "has West Bengal but neither UP nor Telangana, choose West Bengal; if it has UP, choose UP for the latest year. "
       "'Highest rice <b>yield</b>' is <b>Punjab</b> — a different question.")
+ h("Wheat — rabi, the crop of the north-west")
+ table(["Feature", "Detail"],
  ["Climate", "<b>Cool, moist growing season</b> (about 10–15°C at sowing) and <b>bright, warm sunshine at ripening</b> (about 21–26°C). "
   "Rain <b>50–75 cm</b>, spread evenly; winter showers from <b>western disturbances</b> help. Heat in March ('terminal heat') cuts yield"],
  ["Soil", "Well-drained <b>loamy and clay-loam alluvium</b>; also black soil of the Malwa plateau (MP)"],
  ["Two zones", "The <b>Ganga–Satluj plain</b> in the north-west and the <b>black soil</b> region of the Deccan / Malwa"],
  ["Top states, <b>2024-25 final</b>", "<b>1. Uttar Pradesh</b> (35.65 MT, 30%), <b>2. Madhya Pradesh</b> (24.51, 21%), <b>3. Punjab</b> (17.99, 15%), 4. Haryana (11.40), 5. Rajasthan (11.27), 6. Bihar (7.19)"],
  ["Highest yield", "<b>Punjab</b> (about 5 tonnes per hectare in 2023-24), then Haryana"],
  ["World", "<b>2nd</b> largest producer (China 1st)"],
  ["Research", "<b>IIWBR (Indian Institute of Wheat and Barley Research), Karnal</b>; CIMMYT (international) is in Mexico"])
+ ul("The Green Revolution started with wheat: <b>Norman Borlaug's</b> Mexican dwarf varieties (<b>Lerma Rojo 64-A, "
     "Sonora 64</b>) were brought in 1965–66; Indian selections were <b>Kalyan Sona</b> and <b>Sonalika</b>.",
     "Wheat types: <b>bread wheat</b> (<i>aestivum</i>, about 95% of India's wheat), <b>durum</b> or macaroni wheat "
     "(central and peninsular India), and a little <b>emmer</b> (khapli, Karnataka–Maharashtra).",
     "<b>Bhalia wheat</b> of Gujarat has a GI tag (2011). <b>Sharbati</b> (Sehore, MP) is a famous premium wheat.",
     "The rice–wheat system of Punjab–Haryana–UP is India's largest cropping system (see [[acr-systems]]).")
+ trap("Largest wheat producer = <b>Uttar Pradesh</b> (stable for years). Highest wheat <b>yield</b> = <b>Punjab</b>. "
       "Madhya Pradesh is 2nd in production and has overtaken Punjab; some old books still say 'Punjab 2nd'. "
       "Punjab is also the largest contributor of wheat to the <b>central pool</b> (procurement) in most years, but MP "
       "has topped procurement in some years.")
+ h("Maize (corn) — 'queen of cereals'")
+ table(["Feature", "Detail"],
  ["Climate", "<b>21–27°C</b>, 50–100 cm rain; frost-free. It is a <b>C4</b> plant"],
  ["Soil", "Well-drained <b>old alluvium</b> and red loams; waterlogging harms it"],
  ["Season", "Mainly <b>kharif</b>; <b>rabi maize</b> in Bihar and the south; spring/summer maize in Punjab–UP"],
  ["Top states, 2023-24", "<b>Bihar</b> (15.2%), <b>Karnataka</b> (15.0%), <b>Madhya Pradesh</b> (11.5%), Tamil Nadu, Telangana, Uttar Pradesh"],
  ["Top states, 2022-23", "Karnataka (15.5%), Madhya Pradesh (12.1%), Bihar (11.5%)"],
  ["Highest yield", "West Bengal, Tamil Nadu, Bihar (2023-24; rabi maize gives very high yields)"],
  ["Uses", "Only about a quarter is eaten by people; most goes to <b>poultry feed</b>, starch and now <b>ethanol</b> blending"],
  ["India 2024-25", "Record <b>43.41 MT</b> (final); India is among the world's top 5–7 producers (USA 1st, China 2nd)"],
  ["Research", "<b>IIMR (Indian Institute of Maize Research), Ludhiana</b>"])
+ trap("Maize leaders swing every year between <b>Karnataka, Madhya Pradesh and Bihar</b>. Most exam keys say "
       "<b>Karnataka</b> (older keys: Madhya Pradesh). Bihar was narrowly first in 2023-24 because of very high-yield "
       "<b>rabi maize</b>. Also do not confuse the two IIMRs: <b>Maize — Ludhiana</b>; <b>Millets — Hyderabad</b>.")
+ h("Barley (jau) — a minor rabi cereal")
+ p("Barley is hardier than wheat and tolerates salty and sandy soil. Main states: <b>Rajasthan</b> (largest), Uttar "
    "Pradesh, Madhya Pradesh, Haryana. It is used for malt (beer), animal feed and 'sattu'. India produced about "
    "1.9 MT in 2024-25. Research: IIWBR, Karnal.")
+ key("Rice: UP 1st (2024-25), Telangana 1st (2023-24), West Bengal = old answer; Punjab highest yield; India largest "
      "exporter. Wheat: UP > MP > Punjab; Punjab highest yield. Maize: Karnataka / MP / Bihar (swings).")
+ key("1. Largest wheat producer: Uttar Pradesh; highest wheat and rice yield: Punjab.<br>"
      "2. Rice needs 25°C+ and 100 cm+ rain on clayey soil; wheat needs a cool growing season and bright sun at ripening, 50–75 cm.<br>"
      "3. India is the world's largest rice exporter; 2nd largest wheat producer (after China).<br>"
      "4. Kuttanad (Kerala) farms below sea level — a FAO GIAHS site; Pokkali is saline-tolerant rice.<br>"
      "5. NRRI Cuttack and IIRR Hyderabad (rice); IIWBR Karnal (wheat, barley); IIMR Ludhiana (maize).<br>"
      "6. Maize is a C4 crop; most of it is used as poultry feed.<br>"
      "7. 2024-25 final: foodgrains 357.73 MT, rice 150.18 MT, wheat 117.94 MT (all records).",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-millets", "Millets (Shree Anna): Jowar, Bajra, Ragi and the Small Millets", (
plain("Millets are small-seeded cereals that grow on <b>poor, dry soils</b> with little water and few inputs. They are "
      "rich in fibre, iron, calcium and protein and are gluten-free, so the government calls them <b>nutri-cereals</b> "
      "(2018) and <b>Shree Anna</b> (Budget 2023-24). At India's proposal, the UN General Assembly declared <b>2023 the "
      "International Year of Millets</b>. India is the <b>world's largest producer of millets</b> (about 38% of world "
      "output, FAO 2023).")
+ h("The millets at a glance")
+ table(["Millet", "Other names", "Climate and soil", "Top states (data year)", "Remember"],
  ["<b>Jowar</b> (sorghum)", "Great millet, cholam", "Kharif and <b>rabi</b>; moist to semi-dry areas, 30–100 cm; black and loamy soils. Rain-fed",
   "2023-24: <b>Maharashtra</b> (37%), Karnataka (20%), Uttar Pradesh, Rajasthan", "3rd food crop by area in the past; <b>Maldandi</b> is the famous rabi jowar of Maharashtra–Karnataka (has its own MSP)"],
  ["<b>Bajra</b> (pearl millet)", "Bulrush millet, cumbu", "Kharif; hot and dry; <b>sandy</b> soils and shallow black soil; 40–50 cm rain; most drought-hardy cereal",
   "2023-24: <b>Rajasthan</b> (41%), Uttar Pradesh (20%), Gujarat (12%), Haryana (11%), Madhya Pradesh", "Largest millet by output — about <b>60%</b> of all millets (2024-25)"],
  ["<b>Ragi</b> (finger millet)", "Mandua, nachni, kezhvaragu", "Kharif; dry regions; red, black, sandy, loamy and shallow black soils; hills too",
   "<b>Karnataka</b> (about half or more), Tamil Nadu, Uttarakhand, Maharashtra", "<b>Richest in calcium</b>; Odisha Millet Mission (2017) began with ragi"],
  ["<b>Small millets</b>", "Kodo, kutki (little), sawa/jhangora (barnyard), kangni (foxtail), cheena (proso), browntop",
   "Hardy; tribal and hill areas", "Madhya Pradesh, Chhattisgarh, Uttarakhand, Odisha, Tamil Nadu", "Kodo–kutki in MP's tribal belt; jhangora in Uttarakhand"])
+ h("Production and state picture")
+ ul("<b>2024-25:</b> millets (Shree Anna) about <b>18.6 MT</b> (final estimates); bajra 11.2 MT, jowar 5.0 MT, ragi 2.0 MT, small millets 0.46 MT.",
     "<b>Largest millet-producing state (2024-25): Rajasthan</b>, then <b>Maharashtra</b> and <b>Karnataka</b> (PIB, Aug 2025).",
     "<b>Coarse/nutri cereals including maize</b> (2023-24): Rajasthan, Karnataka, Uttar Pradesh, Bihar, Madhya Pradesh.",
     "Exports of millets in 2024-25: about 89,000 tonnes (APEDA leads export promotion).")
+ h("Policy timeline")
+ table(["Year", "Event"],
  ["2018", "Government declared <b>National Year of Millets</b>; millets notified as <b>'nutri-cereals'</b> (April 2018)"],
  ["March 2021", "UN General Assembly adopted India's proposal: <b>2023 = International Year of Millets (IYM)</b>; FAO was the lead agency"],
  ["Feb 2023", "Budget 2023-24 used the name <b>'Shree Anna'</b>; <b>IIMR Hyderabad</b> to be the <b>Global Centre of Excellence</b> on millets"],
  ["Ongoing", "Millets under the <b>Nutri-Cereals sub-mission</b> of the National Food Security (and Nutrition) Mission; PLI scheme for millet-based products; state missions (Odisha 2017, Chhattisgarh 2021)"])
+ ul("<b>ICAR-IIMR (Indian Institute of Millets Research), Hyderabad</b> is the nodal millet institute.",
     "<b>ICRISAT</b> (international, Patancheru near Hyderabad) works on sorghum, pearl millet, finger millet, chickpea, pigeon pea and groundnut.",
     "Haryana was the first state to give price-gap support for bajra (Bhavantar Bharpayee Yojana, 2021).")
+ trap("Bajra = <b>Rajasthan</b>; jowar = <b>Maharashtra</b>; ragi = <b>Karnataka</b>. Overall millets = Rajasthan. "
       "Maize is a coarse cereal but <b>not</b> a millet. Ragi is richest in <b>calcium</b>; bajra is noted for <b>iron</b>.")
+ key("1. 2023 was the International Year of Millets (UN, on India's proposal); millets are called 'Shree Anna'.<br>"
      "2. India is the world's largest millet producer (about 38%).<br>"
      "3. Bajra — Rajasthan; jowar — Maharashtra; ragi — Karnataka.<br>"
      "4. Bajra is the largest millet (about 60% of millet output) and the most drought-tolerant cereal.<br>"
      "5. IIMR Hyderabad = Indian Institute of Millets Research and Global Centre of Excellence on Millets.<br>"
      "6. Ragi is the richest cereal source of calcium.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-pulses-oilseeds", "Pulses and Oilseeds", (
plain("<b>Pulses</b> are the protein of the Indian plate (dal). They are legumes, so bacteria in their root nodules "
      "(<i>Rhizobium</i>) fix nitrogen from the air and enrich the soil — farmers rotate them with cereals. <b>Oilseeds</b> "
      "give cooking oil. India is the <b>largest producer, consumer and importer of pulses</b>, and still imports more "
      "than half of its edible oil. Both groups are grown mostly on <b>rain-fed</b> land.")
+ h("Pulses — production and states")
+ ul("<b>2024-25 final:</b> pulses <b>25.68 MT</b>. Gram 11.11 MT (about 43% of all pulses), moong 4.24 MT, tur 3.62 MT, urad 2.24 MT, masoor 1.65 MT.",
     "<b>Top pulse states, 2024-25:</b> <b>1. Madhya Pradesh</b> (5.24 MT, 20%), <b>2. Maharashtra</b> (5.04, 20%), "
     "<b>3. Rajasthan</b> (3.93, 15%), 4. Uttar Pradesh (2.63), 5. Karnataka (1.89).",
     "Madhya Pradesh leads in pulses most years and is called the 'pulse bowl'. Rajasthan has the largest pulse <b>area</b> in some years (low yield).")
+ table(["Pulse", "Season", "Climate / soil", "Top states", "Remember"],
  ["<b>Gram</b> (chana, chickpea)", "Rabi", "Cool, dry; 40–45 cm rain; sandy loam to black soil",
   "2023-24: <b>Madhya Pradesh</b> (26%), Maharashtra (26%), Rajasthan (17%), Gujarat", "<b>Most important pulse</b> (largest share); 'king of pulses'"],
  ["<b>Tur / arhar</b> (pigeon pea, red gram)", "Kharif (long, 5–8 months)", "Dry, rain-fed; deep roots; grown mixed with jowar, cotton, groundnut",
   "2023-24: <b>Karnataka</b> (30%), Maharashtra (26%), Uttar Pradesh (12%)", "Usually the 2nd pulse by output (moong was 2nd in 2024-25); Kalaburagi (Gulbarga) tur dal has a GI tag"],
  ["<b>Moong</b> (green gram)", "Kharif + summer (zaid)", "Short duration (60–70 days); sandy loam", "<b>Rajasthan</b> (largest by far), Madhya Pradesh, Maharashtra, Karnataka",
   "Fits between wheat and rice as a summer catch crop"],
  ["<b>Urad</b> (black gram)", "Kharif (+ rabi in the south, summer)", "Warm, humid; heavier soils", "Madhya Pradesh, Uttar Pradesh, Maharashtra, Andhra Pradesh, Tamil Nadu",
   "Rice-fallow urad in coastal Andhra"],
  ["<b>Masoor</b> (lentil)", "Rabi", "Cool; tolerant of poorer soils", "2023-24: <b>Madhya Pradesh</b> (46%), Uttar Pradesh (32%), West Bengal, Bihar", "Common in the eastern rice fallows"],
  ["Peas, rajma, lathyrus (khesari)", "Rabi", "Cool", "Peas: Uttar Pradesh, MP; khesari: Bihar, Chhattisgarh", "Khesari is very hardy; its toxin causes lathyrism"])
+ trap("Tur's leader changed: the classic answer is <b>Maharashtra</b>, but <b>Karnataka</b> led in 2022-23 and 2023-24. "
       "Gram: Madhya Pradesh and Maharashtra are almost level — MP is the usual answer. Rajasthan is the clear leader for "
       "<b>moong</b>. Research: <b>IIPR (Indian Institute of Pulses Research), Kanpur</b>.")
+ ul("Missions: <b>Mission for Aatmanirbharta in Pulses</b> (announced in Budget 2025-26, six years, focus on tur, urad and "
     "masoor; Centre to buy these through NAFED/NCCF). Earlier, the National Food Security Mission (2007) had a pulses component.",
     "2016 was the UN <b>International Year of Pulses</b>; <b>10 February</b> is World Pulses Day.")
+ h("Oilseeds — production and states")
+ ul("<b>2024-25 final:</b> nine oilseeds <b>42.99 MT</b> (record). Soybean 15.27 MT, rapeseed–mustard 12.67 MT, groundnut 11.94 MT (record), castor 1.79 MT, sesame 0.89 MT, sunflower 0.24 MT.",
     "<b>Top oilseed states, 2023-24:</b> <b>1. Rajasthan</b> (24%), <b>2. Madhya Pradesh</b> (22%), <b>3. Gujarat</b> (18%), 4. Maharashtra (14%). "
     "Rajasthan led in 2022-23 too; Madhya Pradesh leads in years with a big soybean crop.")
+ table(["Oilseed", "Season", "Climate / soil", "Top states (2023-24 unless stated)", "Remember"],
  ["<b>Groundnut</b>", "Mostly kharif (rabi/summer in the south)", "Warm; 50–75 cm; <b>light sandy loam</b> (pods must push into loose soil)",
   "<b>Gujarat</b> (46%), Rajasthan (20%), Madhya Pradesh (10%), Tamil Nadu (9%)", "India 2nd in world (China 1st); 'Saurashtra' is the groundnut heartland. Research: <b>DGR Junagadh</b>"],
  ["<b>Rapeseed–mustard</b>", "Rabi", "Cool, dry; 25–40 cm; loamy soil; tolerates some salinity",
   "<b>Rajasthan</b> (43%), Madhya Pradesh (15%), Uttar Pradesh (14%), Haryana (10%)", "Haryana highest yield. Research: <b>DRMR Bharatpur</b>. <b>Toria</b> is a short-duration rapeseed. GM mustard <b>DMH-11</b> cleared for environmental release by GEAC (2022)"],
  ["<b>Soybean</b>", "Kharif", "Warm, 60–100 cm; well-drained black soil of the Malwa plateau",
   "<b>Madhya Pradesh</b> (42%), Maharashtra (40%), Rajasthan (9%)", "MP = '<b>Soya State</b>'. Maharashtra was 1st in 2022-23. Research: <b>IISR (Soybean), Indore</b>. Highest protein (about 40%) of any crop"],
  ["<b>Sunflower</b>", "Rabi/kharif/zaid (photo-insensitive)", "Wide range; black and loamy soils",
   "<b>Karnataka</b> (42%), Haryana, Odisha", "Output is tiny now; India imports most sunflower oil"],
  ["<b>Sesame (til)</b>", "Kharif in the north, rabi/summer in the south and east", "Light soils, drought-hardy",
   "West Bengal, Madhya Pradesh, Rajasthan, Uttar Pradesh, Gujarat (order changes)", "Oldest oilseed known in India ('queen of oilseeds')"],
  ["<b>Castor</b>", "Kharif (long)", "Dry, rain-fed; light soils", "<b>Gujarat</b> (about four-fifths of India)", "<b>Non-edible</b> industrial oil; India is the <b>largest producer and exporter</b> in the world"],
  ["<b>Linseed (alsi)</b>", "Rabi", "Cool", "Madhya Pradesh, Chhattisgarh, Jharkhand, UP", "Oil for paints; fibre = flax"],
  ["<b>Safflower (kusum)</b>", "Rabi", "Dry, black soil", "Maharashtra, Karnataka", "Very drought-tolerant"],
  ["<b>Niger (ramtil)</b>", "Kharif", "Tribal hill areas", "Odisha, Madhya Pradesh, Chhattisgarh", "Bird feed export"],
  ["<b>Oil palm</b>", "Perennial (fruit bunches all year)", "Hot, humid, irrigated", "<b>Andhra Pradesh</b> (about 80% of India's crude palm oil), Telangana, Karnataka, Kerala, Mizoram",
   "Highest oil yield per hectare of any oil crop. Research: <b>IIOPR Pedavegi (AP)</b>"],
  ["<b>Coconut</b>", "Perennial", "Coastal, humid; sandy loam; 'kalpavriksha'", "See [[acr-plantation]]", "Copra = dried kernel; copra has MSP"])
+ ul("<b>Yellow Revolution</b> (1986): the <b>Technology Mission on Oilseeds</b> made India nearly self-sufficient in "
     "edible oil by the early 1990s (Sam Pitroda is the name usually linked with it).",
     "<b>National Mission on Edible Oils – Oil Palm (NMEO-OP)</b>, 2021: ₹11,040 crore; focus on the <b>North-East</b> and Andaman.",
     "<b>National Mission on Edible Oils – Oilseeds (NMEO-Oilseeds)</b>, approved Oct 2024 for <b>2024-25 to 2030-31</b>: target "
     "<b>69.7 MT</b> oilseeds by 2030-31.",
     "India's largest imported edible oil is <b>palm oil</b> (from Indonesia and Malaysia); then soybean and sunflower oil.",
     "Research: <b>IIOR (Indian Institute of Oilseeds Research), Hyderabad</b>.")
+ trap("Largest <b>oilseed</b> state: the old answer is <b>Madhya Pradesh</b> (soybean); in 2022-23 and 2023-24 official "
       "data put <b>Rajasthan</b> first (mustard + groundnut). Groundnut = <b>Gujarat</b>; mustard = <b>Rajasthan</b>; "
       "soybean = <b>Madhya Pradesh</b>; castor = <b>Gujarat</b>; oil palm = <b>Andhra Pradesh</b>; sunflower = <b>Karnataka</b>.")
+ key("Pulses: MP > Maharashtra > Rajasthan (2024-25). Gram = MP; tur = Karnataka/Maharashtra; moong = Rajasthan; "
      "masoor = MP. Oilseeds: Rajasthan/MP; groundnut Gujarat; mustard Rajasthan; soybean MP; castor Gujarat.")
+ key("1. India is the largest producer, consumer and importer of pulses; gram is the largest pulse (about 43%).<br>"
      "2. Madhya Pradesh is the top pulse state (2024-25: MP, Maharashtra, Rajasthan).<br>"
      "3. Groundnut — Gujarat; rapeseed-mustard — Rajasthan; soybean — Madhya Pradesh ('Soya State'); castor — Gujarat.<br>"
      "4. Yellow Revolution = oilseeds (Technology Mission on Oilseeds, 1986).<br>"
      "5. Institutes: IIPR Kanpur (pulses), IIOR Hyderabad (oilseeds), DRMR Bharatpur (mustard), DGR Junagadh (groundnut), IISR Indore (soybean).<br>"
      "6. Pulses fix nitrogen through <i>Rhizobium</i> root nodules.<br>"
      "7. NMEO-Oil Palm (2021) and NMEO-Oilseeds (2024-25 to 2030-31) aim to cut edible-oil imports.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-cash", "Cash Crops: Sugarcane, Cotton, Jute and Tobacco", (
plain("Cash crops are grown mainly for sale and feed big industries: sugar mills, textile mills, jute mills and "
      "cigarette factories. Their leaders are quite stable, but <b>sugarcane vs sugar</b> and <b>cotton</b> are classic "
      "trap questions.")
+ h("Sugarcane — tropical grass, 'ratoon' crop")
+ table(["Feature", "Detail"],
  ["Climate", "Hot and humid: <b>21–27°C</b>, <b>75–100 cm</b> rain (NCERT); irrigated where rain is less. Frost harms it. Takes <b>10–18 months</b>"],
  ["Soil", "Deep, rich loam and clay-loam; alluvial (north) and black/regur (Deccan) soils"],
  ["Top states, 2023-24", "<b>1. Uttar Pradesh</b> (48%), <b>2. Maharashtra</b> (25%), <b>3. Karnataka</b> (9%), 4. Tamil Nadu, 5. Gujarat, 6. Bihar"],
  ["Highest yield", "<b>Tamil Nadu</b> (about 105 tonnes per hectare), then Maharashtra and Karnataka. The tropical south has higher yield and higher sugar recovery"],
  ["India 2024-25", "<b>454.61 MT</b> (final). India is <b>2nd</b> in the world (Brazil 1st)"],
  ["Research", "<b>IISR (Indian Institute of Sugarcane Research), Lucknow</b>; <b>Sugarcane Breeding Institute (SBI), Coimbatore</b> — breeds the 'Co' varieties (e.g., <b>Co 0238</b>, popular in UP)"])
+ ul("<b>Two belts:</b> the <b>sub-tropical</b> north (UP, Bihar, Punjab, Haryana) has more area but lower yield; the "
     "<b>tropical</b> south (Maharashtra, Karnataka, Tamil Nadu, Gujarat) has higher yield and longer crushing.",
     "Maharashtra planting seasons: <b>adsali</b> (planted July–Aug, 18 months), <b>pre-seasonal</b> (Oct–Nov, 14–15 months), <b>suru</b> (Jan–Feb, 12 months).",
     "<b>Ratoon</b>: the crop sprouts again from the stubble after cutting, giving a second (and third) harvest.",
     "The price farmers get is the <b>FRP (Fair and Remunerative Price)</b>, not MSP: ₹365 per quintal for sugar season 2026-27 (₹355 in 2025-26) "
     "(linked to 10.25% sugar recovery). Many states add a higher <b>SAP</b> (State Advised Price). See [[acr-policy]].",
     "Molasses and cane juice now make <b>ethanol</b> for petrol blending (E20 target).")
+ trap("Largest <b>sugarcane</b> producer = <b>Uttar Pradesh</b> (always). Largest <b>sugar</b> producer swings between "
       "<b>Maharashtra</b> and UP — Maharashtra led in 2021-22 to 2023-24, UP led in the 2024-25 season. If asked about "
       "sugar without a year, the usual key is <b>Maharashtra</b> (more mills, higher recovery). Highest cane yield = "
       "<b>Tamil Nadu</b>. India is the world's 2nd largest sugar producer (Brazil 1st) and the largest sugar <b>consumer</b>.")
+ h("Cotton — 'white gold', a black-soil crop")
+ table(["Feature", "Detail"],
  ["Climate", "High temperature (21–30°C), light to moderate rain (50–100 cm), <b>at least 210 frost-free days</b>, bright sunshine; frost at boll-opening is harmful"],
  ["Soil", "<b>Black (regur) soil</b> of the Deccan plateau — holds moisture; also alluvium in the north-west (irrigated)"],
  ["Season", "<b>Kharif</b>; 6–8 months. Sown April–May (irrigated north) or June–July (rain-fed Deccan)"],
  ["Top states, <b>2024-25</b> (COCPC, Dec 2025)", "<b>1. Maharashtra</b> (73.7 lakh bales), <b>2. Gujarat</b> (71.6), <b>3. Telangana</b> (57.9), 4. Karnataka (22.7), 5. Rajasthan (17.9)"],
  ["Top states, 2023-24", "<b>1. Gujarat</b> (90.6 lakh bales), 2. Maharashtra (80.5), 3. Telangana (50.8)"],
  ["Largest area", "<b>Maharashtra</b> (about one-third of India's cotton area) — but low, rain-fed yields"],
  ["India", "2024-25: <b>297 lakh bales</b> of 170 kg. India is <b>2nd largest producer</b> (China 1st in recent years) and has the <b>largest cotton area</b> in the world"],
  ["Research", "<b>CICR (Central Institute for Cotton Research), Nagpur</b>; regional stations Coimbatore and Sirsa"])
+ ul("<b>Bt cotton</b> (2002) is the <b>only GM crop approved for commercial cultivation</b> in India; it now covers over 90% of cotton area. "
     "Its main pest problem today is <b>pink bollworm</b>.",
     "Cotton is measured in <b>bales of 170 kg</b> (lint). Jute bales are <b>180 kg</b>.",
     "Staple length: long staple (above 27 mm; e.g., Suvin, ELS), medium, short. 'Kasturi Cotton Bharat' is India's cotton brand.",
     "Mumbai was called 'Cottonopolis'; Ahmedabad the 'Manchester of India'.")
+ trap("Cotton production's leader swings between <b>Gujarat</b> and <b>Maharashtra</b> (Gujarat in 2022-23 and 2023-24; "
       "Maharashtra in 2024-25). Most keys say <b>Gujarat</b> for production and <b>Maharashtra</b> for area. Telangana "
       "is 3rd but often leads <b>MSP procurement</b> by CCI. 'Silver fibre' = cotton; 'golden fibre' = jute.")
+ h("Jute — 'golden fibre' of the delta")
+ table(["Feature", "Detail"],
  ["Climate", "Hot and humid: <b>24–35°C</b>, <b>150–250 cm</b> rain, relative humidity 70–90%"],
  ["Soil", "Well-drained <b>new alluvium</b> of flood plains, renewed every year by floods (Ganga–Brahmaputra delta)"],
  ["Process", "Stems are cut and soaked in water for 2–3 weeks (<b>retting</b>) so the fibre separates"],
  ["Top states, 2023-24 (jute + mesta)", "<b>West Bengal</b> (81%), Bihar (10%), Assam (7%), then Odisha, Meghalaya"],
  ["India 2024-25", "88 lakh bales (180 kg) of jute and mesta. India is the <b>largest producer</b>; <b>Bangladesh</b> is the largest <b>exporter</b>"],
  ["Uses", "Gunny bags, sacking, carpets, geo-textiles; eco-friendly substitute for plastic"],
  ["Research and bodies", "<b>CRIJAF (Central Research Institute for Jute and Allied Fibres), Barrackpore</b> (WB); National Jute Board, Kolkata"])
+ ul("Mesta (<i>Hibiscus</i>) is a coarser jute-like fibre grown in drier areas (Andhra, Odisha).",
     "The <b>Jute Packaging Materials Act, 1987</b> makes jute bags compulsory for packing a share of foodgrains and sugar.",
     "Two types: white jute (<i>capsularis</i>, tolerates waterlogging) and tossa jute (<i>olitorius</i>, finer).")
+ h("Tobacco")
+ table(["Feature", "Detail"],
  ["Climate / soil", "Warm, 50–100 cm rain; light, well-drained sandy loam (FCV) or black soil"],
  ["Top states, 2023-24", "<b>Gujarat</b> (49%), <b>Andhra Pradesh</b> (23%), Uttar Pradesh (15%), Karnataka (6%)"],
  ["Types", "<b>FCV (Flue-Cured Virginia)</b> for cigarettes — Andhra Pradesh (Prakasam, Guntur) and Karnataka (Mysuru); bidi, hookah, chewing tobacco — Gujarat (Kheda–Anand 'Charotar')"],
  ["India", "2nd largest producer in the world (China 1st)"],
  ["Bodies", "<b>Tobacco Board, Guntur</b>; research: <b>ICAR-NIRCA, Rajahmundry</b> (formerly CTRI, renamed 2025 with a wider commercial-crop mandate)"])
+ key("Sugarcane = UP (cane) but sugar often Maharashtra; TN highest cane yield. Cotton = Gujarat / Maharashtra (swing), "
      "black soil, 210 frost-free days. Jute = West Bengal, new alluvium, retting. Tobacco = Gujarat, then Andhra Pradesh.")
+ key("1. Uttar Pradesh is the largest sugarcane producer; Tamil Nadu has the highest yield; Brazil is 1st in the world, India 2nd.<br>"
      "2. Sugarcane price = FRP (₹365/quintal for 2026-27), fixed on CACP's advice; it is not one of the 22 MSP crops.<br>"
      "3. Cotton needs black soil and 210 frost-free days; Gujarat (production) and Maharashtra (area) lead; CICR Nagpur.<br>"
      "4. Bt cotton (2002) is India's only commercially approved GM crop.<br>"
      "5. Jute: West Bengal about 80%; 'golden fibre'; India largest producer, Bangladesh largest exporter; CRIJAF Barrackpore.<br>"
      "6. Tobacco: Gujarat 1st, Andhra Pradesh 2nd; Tobacco Board at Guntur.<br>"
      "7. Cotton bale = 170 kg; jute bale = 180 kg.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-plantation", "Plantation Crops and Spices", (
plain("Plantation crops are <b>perennial</b> (they live for many years) and are grown on estates, mostly on hill "
      "slopes with heavy rain: tea in Assam and Darjeeling, coffee and spices in the Western Ghats, rubber and coconut in "
      "Kerala. India is the world's <b>largest producer, consumer and exporter of spices</b> — Kerala is called the "
      "'Spice Garden of India', but by tonnage <b>Madhya Pradesh</b> produces the most spices.")
+ h("Tea")
+ table(["Feature", "Detail"],
  ["Climate", "Warm and very moist, <b>frost-free</b> all year: about <b>20–30°C</b>, <b>150–300 cm</b> rain, frequent showers; shade trees"],
  ["Soil and land", "Deep, <b>well-drained, acidic</b> soil rich in humus (pH about 4.5–5.5) on <b>slopes</b> — water must not stand at the roots. Red and laterite soils in the south"],
  ["Labour", "Labour-intensive: leaves ('two leaves and a bud') are plucked by hand many times a year"],
  ["Top states", "<b>Assam</b> (about half of India's tea), <b>West Bengal</b> (about a quarter; Darjeeling, Dooars, Terai), Tamil Nadu (Nilgiris), Kerala (Munnar), Karnataka. South India gives about 17%"],
  ["India", "<b>2nd largest producer</b> (China 1st); largest consumer; a top-4 exporter. About 1.3–1.4 billion kg a year"],
  ["Bodies", "<b>Tea Board, Kolkata</b>; <b>Tocklai Tea Research Institute, Jorhat</b> (Assam, 1911 — the oldest tea research station); UPASI Tea Research Foundation, Valparai (TN)"])
+ ul("The native Assam tea plant was identified by <b>Robert Bruce</b> (1823); the first commercial estates were set up by the "
     "Assam Company (1839).",
     "<b>Darjeeling tea</b> got <b>India's first GI tag</b> (2004-05). Other GI teas: Assam Orthodox, Nilgiri Orthodox, Kangra (HP).",
     "<b>CTC</b> (crush-tear-curl) tea is most of India's output; <b>orthodox</b> tea is the leaf type that fetches premium prices.")
+ h("Coffee")
+ table(["Feature", "Detail"],
  ["Climate", "Hot and humid, <b>15–28°C</b>, <b>150–250 cm</b> rain; grown in the <b>shade</b> of taller trees; frost and strong sun harm it"],
  ["Soil and land", "Well-drained, humus-rich loam on hill slopes (600–1,600 m) of the <b>Western Ghats</b>"],
  ["Types", "<b>Arabica</b> (mild, high altitude, better flavour) and <b>Robusta</b> (hardier, lower altitude, more caffeine; most of India's output)"],
  ["Top states", "<b>Karnataka</b> (about 70%: Kodagu/Coorg, Chikkamagaluru, Hassan), <b>Kerala</b> (about 20%: Wayanad), Tamil Nadu; small non-traditional areas in Andhra (Araku) and Odisha"],
  ["India", "About 3.6 lakh tonnes a year; around 70% is exported. India is around the 7th–8th largest producer (Brazil 1st)"],
  ["Bodies", "<b>Coffee Board, Bengaluru</b>; <b>Central Coffee Research Institute, Balehonnur</b> (Chikkamagaluru)"])
+ ul("Coffee came to India through <b>Baba Budan</b>, who brought seven seeds from Yemen (17th century) and planted them in "
     "the <b>Baba Budan Giri hills</b> of Chikkamagaluru.",
     "<b>Monsooned Malabar</b> coffee (beans exposed to monsoon winds) and regional coffees (Coorg Arabica, Wayanad Robusta, "
     "Chikmagalur Arabica, Araku Valley Arabica, Bababudangiri Arabica) have GI tags.")
+ h("Rubber")
+ table(["Feature", "Detail"],
  ["Climate", "Equatorial: <b>above 25°C</b> all year, <b>above 200 cm</b> rain, high humidity"],
  ["Soil", "Deep, well-drained laterite and red loams"],
  ["Top states", "<b>Kerala</b> (about 70%; Kottayam is the centre), <b>Tripura</b> (2nd), then Karnataka, Tamil Nadu, Assam and other NE states"],
  ["Product", "Latex is tapped from the bark and made into sheets"],
  ["Bodies", "<b>Rubber Board</b> and <b>Rubber Research Institute of India</b>, both at <b>Kottayam</b>"])
+ p("Rubber (<i>Hevea</i>) is native to Brazil's Amazon. India is one of the world's leading producers and the 2nd largest "
    "consumer of natural rubber. New planting is being pushed in the North-East.")
+ h("Coconut, arecanut, cashew, cocoa")
+ table(["Crop", "Top states", "Remember"],
  ["<b>Coconut</b>", "By tonnage (ASG 2024, 2023-24): <b>Karnataka</b> (29%), <b>Tamil Nadu</b> (29%), <b>Kerala</b> (26%), Andhra Pradesh. "
   "<b>Kerala</b> has the largest <b>area</b> (35%)", "India is the world's <b>largest producer</b> (about 21 billion nuts). 'Kerala' means 'land of coconut'. "
   "<b>Coconut Development Board, Kochi</b>; <b>CPCRI, Kasaragod</b>"],
  ["<b>Arecanut</b> (supari)", "<b>Karnataka</b> (largest), Kerala, Assam", "India is the largest producer and consumer. Research: CPCRI Kasaragod"],
  ["<b>Cashew</b>", "<b>Maharashtra</b> (largest; Konkan), Andhra Pradesh, Odisha, Karnataka, Kerala, Goa", "Brought by the Portuguese. India is the largest <b>processor</b>; Côte d'Ivoire grows the most raw nuts. Research: <b>DCR Puttur</b> (Karnataka)"],
  ["<b>Cocoa</b>", "Andhra Pradesh, Kerala, Karnataka, Tamil Nadu", "Grown as an inter-crop under coconut and arecanut"])
+ trap("Coconut has two answers. By <b>area</b> Kerala is first. By <b>production</b>, the Agriculture Ministry's tables "
       "(ASG 2024) put <b>Karnataka</b> and <b>Tamil Nadu</b> slightly ahead of Kerala; older Coconut Development Board "
       "books say Kerala. If the question gives Kerala with no year, it is usually the expected answer.")
+ h("Spices — state by state (Spices Board, 2024-25 final)")
+ p("India produced about <b>13 million tonnes</b> of spices in 2024-25. Top spice states by volume: <b>Madhya Pradesh</b> "
    "(garlic, coriander, ginger, chilli), then Gujarat (seed spices), Andhra Pradesh (chilli) and Rajasthan (seed spices).")
+ table(["Spice", "Climate / need", "Top states, 2024-25 (share)", "Remember"],
  ["<b>Black pepper</b> ('king of spices', 'black gold')", "Hot, humid, 200 cm+ rain; a vine on support trees", "<b>Karnataka</b> (63%), Kerala (28%), Assam, Meghalaya",
   "<b>Trap:</b> Karnataka, not Kerala, produces the most. 'Malabar pepper' has a GI tag"],
  ["<b>Small cardamom</b> ('queen of spices')", "Shade, 150–400 cm rain, 600–1,500 m", "<b>Kerala</b> (88%, mostly Idukki), Tamil Nadu, Karnataka",
   "Cardamom Hills of Kerala; GI: Alleppey green, Coorg green. Indian Cardamom Research Institute, Myladumpara"],
  ["<b>Large cardamom</b>", "Cool, shaded Himalayan slopes", "<b>Sikkim</b> (57%), Arunachal Pradesh, West Bengal (Darjeeling), Nagaland", "Sikkim large cardamom has a GI tag"],
  ["<b>Chilli</b>", "Warm, 60–125 cm; black and red soils", "<b>Andhra Pradesh</b> (43%), Telangana (22%), Madhya Pradesh, Karnataka",
   "Guntur (AP) — Asia's largest chilli market; GI: Guntur Sannam, Byadgi (Karnataka), Bhut Jolokia / Naga Mircha (one of the hottest)"],
  ["<b>Turmeric</b>", "Warm, humid; loamy soil; a rhizome", "<b>Maharashtra</b> (28%), Tamil Nadu (15%), Telangana, Madhya Pradesh",
   "India grows about three-quarters of the world's turmeric. <b>National Turmeric Board</b> (2025), HQ <b>Nizamabad</b>. GI: Erode, Kandhamal, Lakadong (Meghalaya)"],
  ["<b>Ginger</b>", "Warm, humid; rhizome", "<b>Madhya Pradesh</b> (24%), Karnataka, Odisha, Maharashtra, Assam", "Kerala is famous for dry ginger ('Cochin ginger') but is not the top producer"],
  ["<b>Garlic</b>", "Cool season bulb", "<b>Madhya Pradesh</b> (62%), Rajasthan, Uttar Pradesh", "Mandsaur–Neemuch (MP) belt"],
  ["<b>Coriander</b>", "Rabi seed spice", "<b>Madhya Pradesh</b> (58%), Gujarat, Rajasthan", "Kota–Ramganj Mandi (Rajasthan) is a big market"],
  ["<b>Cumin (jeera)</b>", "Cool, dry rabi; sandy soil", "2024-25: <b>Rajasthan</b>, Gujarat (in 2023-24 Gujarat was 1st)", "Unjha (Gujarat) — Asia's largest cumin market. Leader swings"],
  ["<b>Fennel (saunf)</b>, <b>fenugreek (methi)</b>", "Rabi seed spices", "Fennel: <b>Gujarat</b>; fenugreek: Rajasthan / Madhya Pradesh", "Research: <b>NRC on Seed Spices, Ajmer</b>"],
  ["<b>Saffron</b> (kesar)", "Cool, dry; <b>karewa</b> soils at about 1,600 m", "<b>Jammu and Kashmir</b> (Pampore, Pulwama) — almost all of India's", "Kashmir saffron GI (2020); 'saffron town' Pampore; Iran is the world's largest producer"],
  ["<b>Nutmeg, clove, cinnamon</b>", "Humid tropics", "Nutmeg: Kerala; clove: Tamil Nadu (Kanyakumari, Nilgiris); cinnamon: Kerala", "Nutmeg gives two spices: nutmeg (seed) and mace (aril)"])
+ ul("Bodies: <b>Spices Board, Kochi</b>; research: <b>ICAR-IISR (Indian Institute of Spices Research), Kozhikode</b>; "
     "<b>DASD</b> (Directorate of Arecanut and Spices Development), Kozhikode.",
     "Spices Board lists 52 spices under its purview; India exported spices worth about USD 4.5 billion in 2024-25.")
+ trap("Do not mix up the two <b>IISRs</b>: Indian Institute of <b>Spices</b> Research = <b>Kozhikode</b>; Indian Institute of "
       "<b>Sugarcane</b> Research = <b>Lucknow</b>; and the Indian Institute of <b>Soybean</b> Research = <b>Indore</b>.")
+ key("1. Tea: Assam 1st, West Bengal 2nd; needs frost-free slopes, acidic well-drained soil, 150–300 cm; Tea Board Kolkata; Tocklai (Jorhat).<br>"
      "2. Darjeeling tea was India's first GI tag (2004-05).<br>"
      "3. Coffee: Karnataka about 70% (Kodagu, Chikkamagaluru); shade-grown; Baba Budan hills; Coffee Board Bengaluru.<br>"
      "4. Rubber: Kerala 1st, Tripura 2nd; Rubber Board Kottayam.<br>"
      "5. Pepper: Karnataka 1st, Kerala 2nd; small cardamom: Kerala; large cardamom: Sikkim.<br>"
      "6. Chilli: Andhra Pradesh (Guntur); turmeric: Maharashtra (Turmeric Board at Nizamabad); garlic, coriander, ginger: Madhya Pradesh.<br>"
      "7. Saffron: J&amp;K (Pampore, karewa soil); India is the largest producer, consumer and exporter of spices; Spices Board Kochi.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-horti", "Fruits and Vegetables (Horticulture)", (
plain("Horticulture now produces more tonnes than all foodgrains together. In <b>2024-25</b> (final estimates) India "
      "produced about <b>370.7 MT</b> of horticulture crops: fruits about <b>117.6 MT</b> and vegetables about <b>217.8 MT</b>. "
      "The <b>2025-26</b> third advance estimates (Nov 2026) give a record <b>386.9 MT</b>. India is the <b>2nd largest "
      "producer of fruits and of vegetables</b> in the world (China 1st). It is <b>1st</b> in mango, banana and (dry) onion.")
+ h("Which state leads horticulture? (ASG 2024, table 2.48: 2024-25 first advance estimates)")
+ table(["Category", "Top states in order"],
  ["<b>All horticulture</b>", "<b>Uttar Pradesh</b> (50.6 MT), Madhya Pradesh, West Bengal, Maharashtra, Andhra Pradesh"],
  ["<b>Fruits</b>", "<b>Andhra Pradesh</b> (18.3 MT), Maharashtra, Uttar Pradesh, Madhya Pradesh, Gujarat, Tamil Nadu"],
  ["<b>Vegetables</b>", "<b>Uttar Pradesh</b> (36.0 MT), West Bengal, Madhya Pradesh, Bihar, Maharashtra"],
  ["<b>Spices</b>", "<b>Madhya Pradesh</b>, Gujarat, Andhra Pradesh, Rajasthan"],
  ["<b>Plantation crops</b>", "<b>Karnataka</b>, Tamil Nadu, Kerala"],
  ["<b>Flowers</b>", "<b>Tamil Nadu</b>, Madhya Pradesh, Karnataka (loose flowers); West Bengal (cut flowers)"],
  ["<b>Aromatic and medicinal plants</b>", "<b>Rajasthan</b> (isabgol, etc.), Madhya Pradesh"])
+ trap("Older books say <b>West Bengal</b> is the largest vegetable producer; recent Ministry data put <b>Uttar Pradesh</b> "
       "first (UP leads in potato, the biggest vegetable by weight). For fruits the answer is <b>Andhra Pradesh</b> "
       "(older books: Maharashtra).")
+ h("Fruits")
+ table(["Fruit", "Climate / soil", "Top states (recent NHB data, 2022-23 / 2023-24)", "India's world rank / notes"],
  ["<b>Mango</b> ('king of fruits', national fruit)", "Tropical–subtropical; dry weather at flowering; deep loam",
   "<b>Uttar Pradesh</b> (about a quarter), Andhra Pradesh, Karnataka, Bihar, Gujarat. <b>Andhra Pradesh</b> has the largest <b>area</b>",
   "<b>1st</b> in the world (about 40%+). GI: Alphonso (Ratnagiri), Malihabadi Dussehri (UP), Banganapalle (AP), Gir Kesar (Gujarat), Jardalu (Bihar). Research: <b>CISH Lucknow</b>"],
  ["<b>Banana</b>", "Hot, humid, frost-free; rich, well-drained loam; heavy water need",
   "<b>Andhra Pradesh</b> (largest in recent years), Gujarat, Maharashtra, Tamil Nadu, Uttar Pradesh. Tamil Nadu has a large area",
   "<b>1st</b> in the world. Largest fruit by tonnage in India. GI: Jalgaon banana (Maharashtra). Research: <b>NRC Banana, Tiruchirappalli</b>"],
  ["<b>Apple</b>", "Temperate; needs winter <b>chilling</b> (cold hours) and dry summer; 1,500–2,700 m",
   "<b>Jammu and Kashmir</b> (about three-quarters), Himachal Pradesh, Uttarakhand, Arunachal", "Shimla, Kullu, Kinnaur (HP); Sopore (J&amp;K) has a big apple mandi. Research: <b>CITH Srinagar</b>"],
  ["<b>Grapes</b>", "Hot, dry summer; mild winter; well-drained soil", "<b>Maharashtra</b> (about 70%: Nashik, Sangli, Pune), Karnataka (Bijapur/Vijayapura)",
   "Nashik = 'Grape Capital of India'; GI: Nashik grapes. Research: <b>NRC Grapes, Pune</b>"],
  ["<b>Pomegranate</b>", "Semi-arid; tolerates drought and saline soil", "<b>Maharashtra</b> (Solapur, Nashik, Sangli), Karnataka, Gujarat, Andhra Pradesh",
   "GI: Solapur pomegranate. Research: <b>NRC Pomegranate, Solapur</b>"],
  ["<b>Citrus</b> (orange, mandarin, lime, lemon, kinnow)", "Subtropical; well-drained soil",
   "Mandarin/orange: <b>Maharashtra</b> (Nagpur, Vidarbha), Madhya Pradesh, Rajasthan (Jhalawar), Assam, Meghalaya. Kinnow: <b>Punjab</b> (Abohar). Lime/lemon: Andhra Pradesh, Gujarat",
   "GI: Nagpur orange, Coorg orange, Khasi mandarin, Arunachal orange, Kachai lemon (Manipur). Research: <b>CCRI (Central Citrus Research Institute), Nagpur</b>"],
  ["<b>Litchi</b>", "Subtropical, humid", "<b>Bihar</b> (Muzaffarpur, about 40%), West Bengal, Assam, Jharkhand", "GI: Shahi litchi (Bihar). Research: <b>NRC Litchi, Muzaffarpur</b>"],
  ["Guava", "Hardy; tolerates poor soils", "Uttar Pradesh (Prayagraj), Madhya Pradesh, Bihar, Andhra Pradesh", "Allahabad Safeda variety"],
  ["Papaya", "Tropical", "Andhra Pradesh, Gujarat, Karnataka", "India is the largest papaya producer"],
  ["Pineapple", "Humid tropics; acidic soil; CAM plant", "West Bengal, Assam, Tripura, Karnataka, other NE states", "GI: Tripura Queen pineapple"],
  ["Sapota (chiku)", "Tropical coast", "Karnataka, Gujarat, Maharashtra", "GI: Dahanu Gholvad chikoo (Maharashtra)"])
+ trap("Mango and banana leaders vary by source. Safe answers: mango = <b>Uttar Pradesh</b> (production; Andhra Pradesh "
       "is a close 2nd and leads in area); banana = <b>Andhra Pradesh</b> (older books: Tamil Nadu or Maharashtra); "
       "apple = <b>J&amp;K</b>; grapes and pomegranate = <b>Maharashtra</b>; litchi = <b>Bihar</b>.")
+ h("Vegetables")
+ table(["Vegetable", "Season / climate", "Top states (data year)", "Notes"],
  ["<b>Potato</b>", "Rabi in the plains (Oct–Feb), kharif/summer in the hills; cool nights (about 15–20°C) for tubers",
   "2023-24: <b>Uttar Pradesh</b> (34%), West Bengal (23%), Bihar (14%), Gujarat, Madhya Pradesh, Punjab",
   "India 2nd in world (China 1st). 2024-25: 58.6 MT; 2025-26 3rd AE: 65.6 MT. Research: <b>CPRI Shimla</b>. 'Round Revolution' = potato"],
  ["<b>Onion</b>", "Rabi (main), kharif and late-kharif crops", "2023-24: <b>Maharashtra</b> (35%), Madhya Pradesh (17%), Gujarat, Karnataka, Rajasthan. 2024-25 first estimate: Maharashtra about 43%",
   "India <b>1st</b> in dry onion (about a quarter of world output). <b>Lasalgaon</b> (Nashik) = Asia's largest onion market. Research: <b>DOGR, Rajgurunagar (Pune)</b>; NHRDF, Nashik"],
  ["<b>Tomato</b>", "Warm season; frost-sensitive", "2023-24: <b>Madhya Pradesh</b> (16%), Andhra Pradesh (11%), Karnataka (9%), Gujarat, Odisha",
   "India 2nd in world. Madanapalle (AP) and Kolar (Karnataka) are big markets. 2024-25: 20.6 MT"],
  ["Brinjal, cabbage, cauliflower, okra", "Varied", "West Bengal, Odisha, Bihar, Gujarat, MP", "Bt brinjal: moratorium in India since 2010 (Bangladesh grows it)"],
  ["Cassava (tapioca), sweet potato", "Tropical root crops", "Cassava: <b>Tamil Nadu</b>, Kerala", "Research: <b>CTCRI, Thiruvananthapuram</b>"],
  ["Mushroom", "Indoor, controlled", "Bihar, Odisha, Maharashtra (recent leaders)", "Research: <b>Directorate of Mushroom Research, Solan</b> ('Mushroom City of India')"])
+ ul("<b>TOP</b> (Tomato, Onion, Potato) are the three vegetables whose prices swing most; <b>Operation Greens</b> (2018) "
     "supports their supply chains (later widened to 22 perishables).",
     "Bodies: <b>National Horticulture Board (NHB), Gurugram</b>; research: <b>IIHR Bengaluru</b> (horticulture), "
     "<b>IIVR Varanasi</b> (vegetables), Directorate of Floricultural Research, Pune.",
     "<b>MIDH</b> (Mission for Integrated Development of Horticulture, 2014-15) is the umbrella horticulture scheme.",
     "The 'Golden Revolution' (about 1991–2003) refers to the growth of horticulture (and honey in some books).")
+ key("1. India is 2nd in fruits and in vegetables (China 1st), 1st in mango, banana, papaya and dry onion.<br>"
      "2. Horticulture output (about 371 MT in 2024-25) is larger than foodgrains (358 MT).<br>"
      "3. Mango — UP (production), AP (area); banana — Andhra Pradesh; apple — J&amp;K; grapes and pomegranate — Maharashtra; litchi — Bihar.<br>"
      "4. Potato — Uttar Pradesh (CPRI Shimla); onion — Maharashtra (Lasalgaon); tomato — Madhya Pradesh.<br>"
      "5. Largest fruit state: Andhra Pradesh; largest vegetable and overall horticulture state: Uttar Pradesh (2024-25 data).<br>"
      "6. Institutes: CISH Lucknow (mango), CITH Srinagar (apple), NRC Grapes Pune, NRC Banana Trichy, CCRI Nagpur (citrus), NRC Litchi Muzaffarpur.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-master", "Master Tables: Crop Requirements, Largest Producers, States and World Ranks", (
plain("This section puts everything in one place for last-minute revision. Climate and soil links connect to the "
      "Soils and Climate parts of this page. <b>Data years:</b> 2024-25 final estimates where a state split was "
      "available (rice, wheat, pulses, cotton, millets, spices); otherwise 2023-24 (Agricultural Statistics at a "
      "Glance 2024).")
+ h("Master table 1: crop → season, climate, soil, top states")
+ table(["Crop", "Season", "Temperature / rain", "Soil", "Top states (year)"],
  ["Rice", "Kharif (+ rabi, summer)", "25°C+; 100 cm+", "Clayey alluvium, deltas", "UP, Telangana, WB, Punjab (2024-25)"],
  ["Wheat", "Rabi", "10–15°C sowing, 21–26°C ripening; 50–75 cm", "Loamy alluvium; black soil (MP)", "UP, MP, Punjab, Haryana (2024-25)"],
  ["Maize", "Kharif (+ rabi)", "21–27°C; 50–100 cm", "Old alluvium, red loam", "Bihar, Karnataka, MP (2023-24)"],
  ["Jowar", "Kharif + rabi", "Hot; 30–100 cm", "Black, loamy", "Maharashtra, Karnataka, UP (2023-24)"],
  ["Bajra", "Kharif", "Hot, dry; 40–50 cm", "Sandy, shallow black", "Rajasthan, UP, Gujarat, Haryana (2023-24)"],
  ["Ragi", "Kharif", "Dry", "Red, sandy, shallow black", "Karnataka, Tamil Nadu, Uttarakhand"],
  ["Gram", "Rabi", "Cool, dry; 40–45 cm", "Sandy loam, black", "MP, Maharashtra, Rajasthan (2023-24)"],
  ["Tur", "Kharif", "Warm, rain-fed", "Black, red loam", "Karnataka, Maharashtra, UP (2023-24)"],
  ["Groundnut", "Kharif", "Warm; 50–75 cm", "Sandy loam", "Gujarat, Rajasthan, MP, TN (2023-24)"],
  ["Mustard", "Rabi", "Cool; 25–40 cm", "Loam", "Rajasthan, MP, UP, Haryana (2023-24)"],
  ["Soybean", "Kharif", "Warm; 60–100 cm", "Black (Malwa)", "MP, Maharashtra, Rajasthan (2023-24)"],
  ["Sugarcane", "Planted Feb–March / Oct; 10–18 months", "21–27°C; 75–100 cm", "Deep loam, alluvium, black", "UP, Maharashtra, Karnataka (2023-24)"],
  ["Cotton", "Kharif", "21–30°C; 50–100 cm; 210 frost-free days", "Black (regur)", "Maharashtra, Gujarat, Telangana (2024-25)"],
  ["Jute", "Kharif", "24–35°C; 150–250 cm", "New alluvium of deltas", "WB, Bihar, Assam (2023-24)"],
  ["Tea", "Perennial", "20–30°C; 150–300 cm; frost-free", "Acidic, well-drained slopes", "Assam, WB, TN, Kerala"],
  ["Coffee", "Perennial", "15–28°C; 150–250 cm; shade", "Humus-rich hill loam", "Karnataka, Kerala, TN"],
  ["Rubber", "Perennial", "25°C+; 200 cm+", "Laterite, red loam", "Kerala, Tripura"],
  ["Tobacco", "Rabi (AP), kharif (Gujarat)", "Warm; 50–100 cm", "Sandy loam, black", "Gujarat, AP, UP (2023-24)"],
  ["Potato", "Rabi (plains)", "Cool nights 15–20°C", "Light loam", "UP, WB, Bihar (2023-24)"],
  ["Saffron", "Planted Aug–Sept, flowers Oct–Nov", "Cool, dry", "Karewa", "J&amp;K"])
+ h("Master table 2: 'Which state is the largest producer of ...?'")
+ table(["Crop / item", "Largest producer", "Runner-up(s)", "Watch out"],
  ["Foodgrains (total)", "<b>Uttar Pradesh</b>", "Madhya Pradesh, Punjab", "Punjab: highest foodgrain yield"],
  ["Rice", "<b>Uttar Pradesh</b> (2024-25)", "Telangana, West Bengal", "Old answer West Bengal; Telangana 1st in 2023-24"],
  ["Wheat", "<b>Uttar Pradesh</b>", "Madhya Pradesh, Punjab", "Stable"],
  ["Maize", "<b>Karnataka</b> (usual key)", "MP, Bihar", "Swings; Bihar 1st in 2023-24"],
  ["Bajra / jowar / ragi", "<b>Rajasthan / Maharashtra / Karnataka</b>", "—", "Millets overall: Rajasthan"],
  ["Pulses (total)", "<b>Madhya Pradesh</b>", "Maharashtra, Rajasthan", "—"],
  ["Gram / tur / moong / masoor", "<b>MP / Karnataka / Rajasthan / MP</b>", "—", "Tur: old answer Maharashtra"],
  ["Oilseeds (total)", "<b>Rajasthan</b> (2022-23, 2023-24)", "Madhya Pradesh, Gujarat", "Old answer MP"],
  ["Groundnut / mustard / soybean", "<b>Gujarat / Rajasthan / MP</b>", "—", "Soybean: Maharashtra close"],
  ["Castor / oil palm / sunflower", "<b>Gujarat / Andhra Pradesh / Karnataka</b>", "—", "—"],
  ["Sugarcane / sugar", "<b>Uttar Pradesh</b> / usually <b>Maharashtra</b>", "Maharashtra / UP", "Sugar leader swings"],
  ["Cotton", "<b>Gujarat</b> (usual key; Maharashtra in 2024-25)", "Maharashtra, Telangana", "Largest area: Maharashtra"],
  ["Jute", "<b>West Bengal</b>", "Bihar, Assam", "Stable (about 80%)"],
  ["Tobacco", "<b>Gujarat</b>", "Andhra Pradesh", "—"],
  ["Tea / coffee / rubber", "<b>Assam / Karnataka / Kerala</b>", "WB / Kerala / Tripura", "Stable"],
  ["Coconut", "<b>Kerala</b> (area; usual key)", "Karnataka, Tamil Nadu", "Ministry tonnage puts Karnataka/TN ahead"],
  ["Spices (total)", "<b>Madhya Pradesh</b>", "Gujarat, AP, Rajasthan", "'Spice garden' nickname = Kerala"],
  ["Pepper / small cardamom / large cardamom", "<b>Karnataka / Kerala / Sikkim</b>", "—", "Pepper: not Kerala"],
  ["Chilli / turmeric / ginger / garlic", "<b>AP / Maharashtra / MP / MP</b>", "—", "—"],
  ["Saffron", "<b>Jammu and Kashmir</b>", "—", "—"],
  ["Fruits (total) / vegetables (total)", "<b>Andhra Pradesh / Uttar Pradesh</b>", "Maharashtra / West Bengal", "Older books: Maharashtra / West Bengal"],
  ["Mango / banana / apple / grapes", "<b>UP / AP / J&amp;K / Maharashtra</b>", "—", "Mango area: AP"],
  ["Potato / onion / tomato", "<b>UP / Maharashtra / MP</b>", "—", "—"],
  ["Cashew / arecanut / litchi", "<b>Maharashtra / Karnataka / Bihar</b>", "—", "—"],
  ["Milk (not a crop, often asked)", "<b>Uttar Pradesh</b>", "Rajasthan, MP", "India 1st in world"])
+ h("Master table 3: state → signature crops")
+ table(["State / UT", "Signature crops and famous farm products"],
  ["Andhra Pradesh", "Chilli (Guntur), oil palm, banana, mango (Banganapalle), papaya, FCV tobacco, rice (Godavari–Krishna delta), lime, cocoa, fish/shrimp"],
  ["Arunachal Pradesh", "Kiwi, orange (GI), large cardamom, rice under jhum"],
  ["Assam", "<b>Tea</b> (half of India), rice (Joha GI), jute, rapeseed, litchi (Tezpur GI), Bhut Jolokia, pineapple"],
  ["Bihar", "Litchi (Shahi, Muzaffarpur), <b>makhana</b> (Mithila; most of India's makhana), rabi maize, mango (Jardalu), Magahi paan, Katarni rice, jute, potato"],
  ["Chhattisgarh", "Rice ('rice bowl of India'), kodo–kutki, lac, minor forest produce"],
  ["Goa", "Cashew (feni), coconut, rice (khazan lands)"],
  ["Gujarat", "<b>Groundnut, castor, cotton, tobacco</b>, cumin, fennel, isabgol, Gir Kesar mango, Bhalia wheat, banana, dates (Kutch), milk (Amul)"],
  ["Haryana", "Wheat, rice (Basmati), mustard (highest yield), bajra, sunflower, cotton"],
  ["Himachal Pradesh", "Apple (Shimla, Kullu, Kinnaur), Kangra tea, off-season vegetables, potato seed, ginger"],
  ["Jharkhand", "Rice, tur, lac, vegetables"],
  ["Karnataka", "<b>Coffee</b>, <b>ragi</b>, <b>pepper</b>, arecanut, maize, tur, sunflower, coconut, silk (mulberry), Byadgi chilli, Coorg orange, Mysore jasmine, grapes"],
  ["Kerala", "<b>Rubber</b>, <b>coconut</b>, small cardamom, pepper, nutmeg, cashew processing, tea (Munnar), Kuttanad and Pokkali rice, Navara and Palakkadan Matta rice, banana (Nendran)"],
  ["Madhya Pradesh", "<b>Soybean</b> ('Soya State'), <b>pulses</b> (gram, masoor), wheat (2nd; Sharbati), garlic, coriander, ginger, tomato, spices, kodo–kutki"],
  ["Maharashtra", "<b>Onion</b>, <b>grapes</b>, pomegranate, <b>jowar</b>, cotton (largest area), sugar, soybean, tur, turmeric, Nagpur orange, Alphonso mango, cashew, banana (Jalgaon), strawberry (Mahabaleshwar)"],
  ["Manipur", "Black rice (Chak-hao, GI), Kachai lemon, pineapple"],
  ["Meghalaya", "Lakadong turmeric (GI), Khasi mandarin, ginger, pineapple, rice"],
  ["Mizoram", "Bird's eye chilli (Mizo chilli GI), ginger, oil palm, bamboo"],
  ["Nagaland", "Naga mircha / Bhut Jolokia (GI), large cardamom, rice under jhum"],
  ["Odisha", "Rice, Kandhamal turmeric (GI), ragi (Millet Mission), niger, cashew, jute; Koraput (GIAHS)"],
  ["Punjab", "<b>Wheat</b> and <b>rice</b> (highest yields; largest central-pool contributor), Basmati, kinnow (Abohar), cotton (Malwa), potato seed"],
  ["Rajasthan", "<b>Bajra</b>, <b>mustard</b>, <b>moong</b>, guar (cluster bean, largest), cumin, coriander, fenugreek, isabgol, barley, groundnut, millets overall, oilseeds overall"],
  ["Sikkim", "Large cardamom (largest), ginger, mandarin; first fully organic state (2016)"],
  ["Tamil Nadu", "Banana, coconut, turmeric (Erode), tapioca, sugarcane (highest yield), flowers, tea (Nilgiris), cloves, tamarind"],
  ["Telangana", "Rice (1st in 2023-24), cotton (3rd), chilli, turmeric (Nizamabad), oil palm, maize"],
  ["Tripura", "Rubber (2nd largest), Queen pineapple (GI), jackfruit"],
  ["Uttar Pradesh", "<b>Wheat</b>, <b>sugarcane</b>, <b>potato</b>, rice (1st in 2024-25), mango (Malihabadi Dussehri), guava, Kalanamak rice, vegetables, milk; largest foodgrain producer"],
  ["Uttarakhand", "Basmati (Dehradun), ragi (mandua), jhangora, apple, potato"],
  ["West Bengal", "<b>Jute</b>, rice (Aman; Gobindobhog, Tulaipanji GI), <b>potato</b> (2nd), Darjeeling tea, vegetables, pineapple, cut flowers, inland fish"],
  ["Jammu and Kashmir", "<b>Apple</b>, <b>saffron</b> (Pampore), walnut, almond, cherry, Basmati (Kathua–Jammu–Samba)"],
  ["Ladakh", "Apricot, seabuckthorn, barley (grim)"],
  ["Andaman and Nicobar / Lakshadweep", "Coconut, arecanut, spices / coconut only (all-coconut islands)"],
  ["Puducherry / Delhi", "Rice, coconut / vegetables; Basmati GI area includes Delhi"])
+ h("Master table 4: India's world ranks (crops and related)")
+ table(["Rank", "Items (source year in brackets)"],
  ["<b>1st</b>", "<b>Milk</b> (about a quarter of world milk), <b>pulses</b>, <b>millets</b>, <b>jute</b>, <b>spices</b> (and largest consumer, exporter), "
   "<b>mango</b>, <b>banana</b>, <b>papaya</b>, <b>castor</b>, <b>coconut</b>, <b>dry onion</b> (PIB, March 2026), lemon/lime; "
   "<b>largest rice exporter</b>; largest area under cotton and pulses; largest cattle/buffalo population"],
  ["<b>2nd</b>", "<b>Wheat</b> (China 1st), <b>rice</b> in FAO-based lists (see trap), <b>sugarcane</b> and <b>sugar</b> (Brazil 1st), "
   "<b>cotton</b>, <b>fruits</b>, <b>vegetables</b>, <b>potato</b>, <b>tomato</b>, <b>groundnut</b>, <b>tea</b>, <b>tobacco</b>, silk, fish (total), "
   "eggs (about 2nd–3rd)"],
  ["<b>Not first, despite fame</b>", "Coffee (Brazil), saffron (Iran), raw cashew (Côte d'Ivoire), rubber (Thailand), tea (China), maize (USA), soybean (Brazil)"])
+ trap("Rice: FAO-based Government material (PIB, March 2026) still says India is <b>2nd</b>, but the Agriculture "
       "Minister announced in <b>January 2026</b> (using USDA data for 2024-25) that India has <b>overtaken China as the "
       "largest rice producer</b>. If 'largest producer of rice' appears in a 2027 paper, India (1st) is the current "
       "answer; for older-style questions, '2nd after China'. Either way, India is the <b>largest exporter</b>.")
+ key("1. Largest producers: wheat, sugarcane, potato, foodgrains, milk — UP; pulses, soybean, garlic, spices — MP; bajra, mustard, millets — Rajasthan.<br>"
      "2. Groundnut, castor, tobacco, cotton (usual key) — Gujarat; onion, grapes, jowar — Maharashtra.<br>"
      "3. Coffee, ragi, pepper, arecanut — Karnataka; rubber — Kerala; tea — Assam; jute — West Bengal; apple, saffron — J&amp;K.<br>"
      "4. India 1st: milk, pulses, millets, jute, spices, mango, banana, castor; 2nd: wheat, sugarcane, cotton, fruits, vegetables, tea, groundnut.<br>"
      "5. Punjab has the highest yields of wheat and rice; Tamil Nadu the highest sugarcane yield.<br>"
      "6. Rice: India is the largest exporter, and since 2024-25 claimed as the largest producer.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-systems", "Cropping Systems, Shifting Cultivation, Revolutions and GI Tags", (
plain("A <b>cropping system</b> is the pattern of crops a farmer grows on a field over the year and how they are "
      "arranged. Exams ask the difference between mixed, inter and relay cropping, the local names of shifting "
      "cultivation, the 'colour revolutions', and GI tags of famous farm products.")
+ h("Types of cropping")
+ table(["Term", "Meaning", "Example"],
  ["<b>Monocropping</b>", "Same single crop on a field year after year", "Rice after rice in parts of the east; sugarcane"],
  ["<b>Multiple cropping</b>", "Two or more crops on the same field in a year", "Rice–wheat; rice–wheat–moong"],
  ["<b>Sequential cropping</b>", "Second crop sown <b>after</b> the first is harvested", "Rice → wheat"],
  ["<b>Relay cropping</b>", "Second crop sown <b>before</b> the first is harvested (standing crop)", "Rice → utera (paira) lentil or lathyrus in eastern India; cotton → wheat"],
  ["<b>Mixed cropping</b>", "Two or more crops sown together, seeds mixed, <b>no definite rows</b>; an insurance against crop failure", "Wheat + gram; wheat + mustard; bajra + moong"],
  ["<b>Intercropping</b>", "Two or more crops in the same field in a <b>definite row pattern</b> (e.g., 2:1)", "Sugarcane + potato; groundnut + tur; maize + soybean"],
  ["<b>Crop rotation</b>", "Changing crops on a field across seasons, usually cereal → legume, to keep soil fertile and break pest cycles", "Wheat → moong → rice"],
  ["<b>Ratooning</b>", "Harvesting a second crop from stubble", "Sugarcane, banana"],
  ["<b>Alley cropping</b>", "Crops grown between rows of trees/shrubs (agroforestry)", "Pulses between Leucaena rows"])
+ ul("<b>Rice–wheat system</b>: the largest cropping system of South Asia (about 10 million ha in India: Punjab, Haryana, "
     "UP, Bihar). Problems: falling groundwater, <b>stubble (parali) burning</b> and Delhi smog, soil fatigue. Remedies: "
     "Happy Seeder / Super Seeder, PUSA bio-decomposer, crop diversification, DSR.",
     "Other major systems: rice–rice (south and east coasts), cotton–wheat (north-west), soybean–wheat (MP), "
     "maize–wheat, sugarcane–ratoon–wheat (UP), pearl millet–mustard (Rajasthan), rice–pulses (rice fallows).")
+ trap("<b>Mixed</b> cropping = seeds mixed, <b>no rows</b>. <b>Inter</b>cropping = definite <b>rows</b>. "
       "<b>Relay</b> = next crop sown into the <b>standing</b> crop. Sequential = next crop after harvest.")
+ h("Shifting cultivation (slash and burn) — local names")
+ p("A patch of forest is cut and burnt; crops are grown for 2–3 years until the soil tires, then the farmers move to a "
    "new patch. It causes deforestation and soil erosion, especially on hill slopes. NCERT's list:")
+ table(["Local name", "Where"],
  ["<b>Jhum / jhuming</b>", "North-East: Assam, Meghalaya, Mizoram, Nagaland, Arunachal, Manipur, Tripura"],
  ["<b>Podu</b> or <b>Penda</b>", "Andhra Pradesh (and Odisha's Eastern Ghats)"],
  ["<b>Pama Dabi</b>, <b>Koman</b> or <b>Bringa</b>", "Odisha"],
  ["<b>Bewar</b> or <b>Dahiya</b>", "Madhya Pradesh"],
  ["<b>Deepa / Dipa</b>", "Bastar (Chhattisgarh) and Andaman and Nicobar"],
  ["<b>Kumari</b>", "Western Ghats"],
  ["<b>Valre</b> or <b>Waltre</b>", "South-east Rajasthan"],
  ["<b>Khil</b>", "Himalayan belt"],
  ["<b>Kuruwa</b>", "Jharkhand"],
  ["<b>Milpa</b> / <b>Conuco</b> / <b>Roca</b>", "Mexico and Central America / Venezuela / Brazil"],
  ["<b>Ladang</b> / <b>Ray</b> / <b>Masole</b>", "Indonesia and Malaysia / Vietnam / Central Africa"])
+ h("Agricultural revolutions")
+ table(["Revolution", "Product", "Person / programme usually linked"],
  ["<b>Green</b>", "Foodgrains (wheat, rice) via HYV seeds, fertiliser, irrigation", "<b>M.S. Swaminathan</b> (India); <b>Norman Borlaug</b> (world, Nobel Peace Prize 1970); C. Subramaniam (minister); term coined by William Gaud (1968)"],
  ["<b>Evergreen</b>", "Sustainable productivity without ecological harm", "Term used by <b>M.S. Swaminathan</b>"],
  ["<b>White</b> (Operation Flood, 1970)", "Milk", "<b>Verghese Kurien</b>; NDDB, Anand (Gujarat)"],
  ["<b>Yellow</b>", "Oilseeds", "Technology Mission on Oilseeds (1986); <b>Sam Pitroda</b>"],
  ["<b>Blue</b>", "Fish (aquaculture)", "<b>Hiralal Chaudhuri</b> and <b>Arun Krishnan</b>; Blue Revolution scheme 2015-16; PMMSY 2020"],
  ["<b>Golden</b>", "Horticulture (also honey in some books)", "<b>Nirpakh Tutej</b>; 1991–2003"],
  ["<b>Sweet</b>", "Honey (beekeeping)", "National Beekeeping and Honey Mission (2020)"],
  ["<b>Silver</b>", "Eggs / poultry", "Indira Gandhi (as given in exam books)"],
  ["<b>Silver fibre</b>", "Cotton", "—"],
  ["<b>Golden fibre</b>", "Jute", "—"],
  ["<b>Pink</b>", "Onion; also meat, poultry processing, prawns, pharmaceuticals", "Durgesh Patel"],
  ["<b>Red</b>", "Tomato; meat", "Vishal Tewari"],
  ["<b>Round</b>", "Potato", "—"],
  ["<b>Grey</b>", "Fertilisers", "—"],
  ["<b>Brown</b>", "Leather; cocoa; non-conventional energy", "—"],
  ["<b>Black</b>", "Petroleum (ethanol blending)", "—"],
  ["<b>Rainbow</b>", "All-round growth of agriculture (National Agriculture Policy, 2000)", "—"],
  ["<b>Protein</b>", "Higher production of protein foods (pulses, fish, eggs), 2014", "—"])
+ trap("Golden revolution = <b>horticulture</b>; golden <b>fibre</b> = <b>jute</b>. Silver revolution = <b>eggs</b>; silver "
       "<b>fibre</b> = <b>cotton</b>. Round = potato; grey = fertiliser; pink = onion (and meat/prawns); red = tomato (and meat). "
       "Person names other than Swaminathan, Borlaug, Kurien and Chaudhuri come from coaching books, not official sources.")
+ h("Geographical Indication (GI) tags of farm products")
+ p("A <b>GI tag</b> says that a product's quality comes from its place of origin. It is granted under the <b>Geographical "
    "Indications of Goods (Registration and Protection) Act, 1999</b> (in force from 2003) by the GI Registry, "
    "<b>Chennai</b>, and lasts <b>10 years</b> (renewable). <b>Darjeeling tea</b> was the <b>first</b> GI (2004-05).")
+ table(["State", "GI farm products (examples)"],
  ["West Bengal", "<b>Darjeeling tea</b> (first GI), Gobindobhog rice, Tulaipanji rice, Lakshmanbhog and Himsagar/Khirsapati mango, Joynagar moa"],
  ["Basmati (multi-state)", "<b>Basmati rice</b> (2016): Punjab, Haryana, Himachal Pradesh, Delhi, Uttarakhand, western UP and J&amp;K (Kathua, Jammu, Samba)"],
  ["Maharashtra", "<b>Nagpur orange</b>, <b>Alphonso (Ratnagiri/Hapus)</b> mango, Nashik grapes, Mahabaleshwar strawberry, Solapur pomegranate, Jalgaon banana, Dahanu Gholvad chikoo, Marathwada Kesar mango"],
  ["Uttar Pradesh", "Malihabadi Dussehri mango, Kalanamak rice, Allahabad Surkha guava"],
  ["Bihar", "Shahi litchi, Jardalu mango, Katarni rice, Magahi paan, Mithila makhana (2022)"],
  ["Gujarat", "Gir Kesar mango, Bhalia wheat, Kachchhi kharek (dates)"],
  ["Karnataka", "Coorg orange, Coorg green cardamom, Byadgi chilli, Mysore betel leaf, Coorg Arabica and Chikmagalur Arabica coffee, Mysore jasmine, Nanjanagud banana"],
  ["Kerala", "Malabar pepper, Alleppey green cardamom, Navara rice, Palakkadan Matta rice, Pokkali rice, Wayanad Robusta coffee, Nilambur teak, Central Travancore jaggery"],
  ["Tamil Nadu", "Erode turmeric, Nilgiri (Orthodox) tea, Madurai malli (jasmine), Virupakshi and Sirumalai hill bananas"],
  ["Andhra Pradesh", "Banganapalle mango, Guntur Sannam chilli, Araku Valley Arabica coffee"],
  ["Telangana", "Tandur redgram (tur)"],
  ["Odisha", "Kandhamal haldi (turmeric), Koraput Kalajeera rice"],
  ["Assam", "Assam (Orthodox) tea, Joha rice, Tezpur litchi, Karbi Anglong ginger, Boka chaul (mud rice)"],
  ["North-East (others)", "Naga mircha (Nagaland), Chak-hao black rice and Kachai lemon (Manipur), Khasi mandarin and Lakadong turmeric (Meghalaya), Mizo chilli, Tripura Queen pineapple, Arunachal orange, Sikkim large cardamom"],
  ["Himachal / J&amp;K", "Kangra tea, Himachali kala zeera (black cumin); <b>Kashmir saffron</b> (2020)"])
+ ul("FAO's <b>GIAHS</b> (Globally Important Agricultural Heritage Systems) in India: <b>Saffron heritage of Kashmir</b> (2011), "
     "<b>Koraput</b> traditional agriculture, Odisha (2012), <b>Kuttanad below-sea-level farming</b>, Kerala (2013).")
+ key("1. Mixed cropping has no rows; intercropping has definite rows; relay = sowing into a standing crop.<br>"
      "2. Shifting cultivation: jhum (NE), podu/penda (AP), bewar/dahiya (MP), deepa (Bastar), kumari (Western Ghats), milpa (Mexico), ladang (Indonesia).<br>"
      "3. Green — Swaminathan/Borlaug; White — Kurien; Blue — fish; Yellow — oilseeds; Golden — horticulture; Silver — eggs; Round — potato; Grey — fertiliser; Pink — onion/meat; Red — tomato/meat.<br>"
      "4. Golden fibre = jute; silver fibre = cotton.<br>"
      "5. Darjeeling tea = India's first GI (2004-05); GI Act 1999; GI Registry Chennai; valid 10 years.<br>"
      "6. Basmati GI covers 7 states/UTs; Kashmir saffron GI 2020; Mithila makhana GI 2022.<br>"
      "7. GIAHS in India: Kashmir saffron, Koraput, Kuttanad.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("acr-policy", "MSP, CACP, Crop Research Institutes and Commodity Boards", (
plain("The <b>Minimum Support Price (MSP)</b> is the price at which the government promises to buy a crop if market "
      "prices fall too low. It is announced <b>before sowing</b> so farmers can plan. The <b>Commission for Agricultural "
      "Costs and Prices (CACP)</b> recommends it; the <b>Cabinet Committee on Economic Affairs (CCEA)</b> approves it.")
+ h("MSP — the facts that get asked")
+ table(["Point", "Detail"],
  ["Crops covered", "<b>22 mandated crops</b>: <b>14 kharif</b> + <b>6 rabi</b> + <b>2 commercial</b>. Plus <b>FRP</b> for sugarcane. "
   "MSPs of <b>toria</b> and <b>de-husked coconut</b> are derived from mustard and copra"],
  ["14 kharif", "Paddy, jowar, bajra, maize, ragi, tur (arhar), moong, urad, groundnut, soybean (yellow), sunflower seed, sesamum, nigerseed, cotton"],
  ["6 rabi", "Wheat, barley, gram, masoor (lentil), rapeseed–mustard, safflower"],
  ["2 commercial", "<b>Jute</b> and <b>copra</b> (milling and ball copra)"],
  ["Sugarcane", "<b>FRP (Fair and Remunerative Price)</b>, since 2009-10, fixed under the <b>Sugarcane (Control) Order, 1966</b>; "
   "₹365 per quintal for 2026-27 (approved 5 May 2026). States may fix a higher SAP"],
  ["Who recommends", "<b>CACP</b> — set up in <b>1965</b> as the Agricultural Prices Commission; renamed CACP in <b>1985</b>; an attached office of the Agriculture Ministry"],
  ["First MSP", "<b>Wheat, 1966-67</b> (Green Revolution period)"],
  ["Formula since 2018-19", "MSP at least <b>1.5 times</b> the all-India weighted average cost of production (<b>A2+FL</b>: paid-out costs + value of family labour)"],
  ["Cost concepts", "A2 = paid-out costs; A2+FL = A2 + family labour; C2 = A2+FL + rent and interest on owned land and capital (comprehensive cost; the Swaminathan Commission asked for C2 + 50%)"],
  ["Latest MSPs", "Paddy (common) <b>₹2,441</b>/quintal for kharif marketing season 2026-27; wheat <b>₹2,610</b>/quintal for rabi marketing season 2027-28 (approved 30 Sept 2026)"],
  ["Who buys", "<b>FCI</b> (Food Corporation of India, 1965) and state agencies for rice and wheat; <b>NAFED</b> and NCCF for pulses and oilseeds; <b>CCI</b> (Cotton Corporation of India) for cotton; <b>JCI</b> for jute"],
  ["Legal status", "MSP is an <b>administrative</b> decision, not a legal right"])
+ trap("The count is <b>22</b> mandated crops (some books say 23 by adding sugarcane, or 25 by adding toria and de-husked "
       "coconut). Sugarcane has <b>FRP</b>, not MSP. CACP <b>recommends</b>; the CCEA <b>decides</b>. The 'C2 + 50%' formula is the "
       "Swaminathan Commission's recommendation; the government uses <b>A2+FL</b> × 1.5.")
+ h("Other schemes linked to crops")
+ ul("<b>PM-KISAN</b> (2019): ₹6,000 a year in three instalments to farmer families.",
     "<b>PMFBY</b> (2016): crop insurance; farmer premium 2% for kharif, 1.5% for rabi, 5% for commercial/horticulture crops.",
     "<b>PM-AASHA</b> (2018): umbrella for price support (PSS), price deficiency payment (PDPS) and private procurement.",
     "<b>National Food Security (and Nutrition) Mission</b> (2007): rice, wheat, pulses, coarse cereals, nutri-cereals.",
     "<b>Soil Health Card</b> (2015) and <b>e-NAM</b> (2016, online mandi) — see the Soils part.",
     "<b>PM Dhan-Dhaanya Krishi Yojana</b> (announced Budget 2025-26): 100 low-productivity districts.")
+ h("ICAR crop research institutes and their locations")
+ p("<b>ICAR</b> (Indian Council of Agricultural Research) was set up on <b>16 July 1929</b> (as the Imperial Council of "
    "Agricultural Research); headquarters: Krishi Bhavan, <b>New Delhi</b>. Its recruitment body is <b>ASRB</b> (Agricultural "
    "Scientists Recruitment Board, 1973).")
+ table(["Crop / area", "Institute", "Location"],
  ["All crops (premier)", "<b>IARI</b> — Indian Agricultural Research Institute ('Pusa Institute'); started at Pusa (Bihar) in 1905, moved after the 1934 earthquake", "<b>New Delhi</b>"],
  ["Rice", "<b>NRRI</b> — National Rice Research Institute (formerly CRRI, 1946)", "<b>Cuttack</b> (Odisha)"],
  ["Rice", "<b>IIRR</b> — Indian Institute of Rice Research", "<b>Hyderabad</b>"],
  ["Wheat and barley", "<b>IIWBR</b> — Indian Institute of Wheat and Barley Research", "<b>Karnal</b> (Haryana)"],
  ["Maize", "<b>IIMR</b> — Indian Institute of Maize Research", "<b>Ludhiana</b> (Punjab)"],
  ["Millets", "<b>IIMR</b> — Indian Institute of Millets Research", "<b>Hyderabad</b>"],
  ["Pulses", "<b>IIPR</b> — Indian Institute of Pulses Research", "<b>Kanpur</b> (UP)"],
  ["Oilseeds", "<b>IIOR</b> — Indian Institute of Oilseeds Research", "<b>Hyderabad</b>"],
  ["Soybean", "<b>IISR</b> — Indian Institute of Soybean Research", "<b>Indore</b> (MP)"],
  ["Groundnut", "<b>DGR</b> — Directorate of Groundnut Research", "<b>Junagadh</b> (Gujarat)"],
  ["Rapeseed–mustard", "<b>DRMR</b> — Directorate of Rapeseed-Mustard Research", "<b>Bharatpur</b> (Rajasthan)"],
  ["Oil palm", "<b>IIOPR</b> — Indian Institute of Oil Palm Research", "<b>Pedavegi</b> (Andhra Pradesh)"],
  ["Sugarcane", "<b>IISR</b> — Indian Institute of Sugarcane Research", "<b>Lucknow</b>"],
  ["Sugarcane breeding", "<b>SBI</b> — Sugarcane Breeding Institute", "<b>Coimbatore</b>"],
  ["Cotton", "<b>CICR</b> — Central Institute for Cotton Research", "<b>Nagpur</b>"],
  ["Jute and allied fibres", "<b>CRIJAF</b>", "<b>Barrackpore</b> (Kolkata)"],
  ["Tobacco and commercial crops", "<b>NIRCA</b> (formerly CTRI)", "<b>Rajahmundry</b> (AP)"],
  ["Coconut, arecanut, cocoa", "<b>CPCRI</b> — Central Plantation Crops Research Institute", "<b>Kasaragod</b> (Kerala)"],
  ["Spices", "<b>IISR</b> — Indian Institute of Spices Research", "<b>Kozhikode</b> (Kerala)"],
  ["Cashew", "<b>DCR</b> — Directorate of Cashew Research", "<b>Puttur</b> (Karnataka)"],
  ["Seed spices", "NRC on Seed Spices", "<b>Ajmer</b>"],
  ["Potato", "<b>CPRI</b> — Central Potato Research Institute", "<b>Shimla</b>"],
  ["Tuber crops (cassava)", "<b>CTCRI</b>", "<b>Thiruvananthapuram</b>"],
  ["Vegetables", "<b>IIVR</b> — Indian Institute of Vegetable Research", "<b>Varanasi</b>"],
  ["Horticulture", "<b>IIHR</b> — Indian Institute of Horticultural Research", "<b>Bengaluru</b>"],
  ["Subtropical fruits (mango)", "<b>CISH</b>", "<b>Lucknow</b>"],
  ["Temperate fruits (apple)", "<b>CITH</b>", "<b>Srinagar</b>"],
  ["Citrus", "<b>CCRI</b> — Central Citrus Research Institute", "<b>Nagpur</b>"],
  ["Banana / grapes / pomegranate / litchi", "National Research Centres", "<b>Tiruchirappalli / Pune / Solapur / Muzaffarpur</b>"],
  ["Onion and garlic", "<b>DOGR</b>", "<b>Rajgurunagar</b> (Pune)"],
  ["Mushroom / floriculture / orchids", "Directorates and NRC", "<b>Solan / Pune / Pakyong (Sikkim)</b>"],
  ["Arid zone", "<b>CAZRI</b> — Central Arid Zone Research Institute", "<b>Jodhpur</b>"],
  ["Plant genetic resources (gene bank)", "<b>NBPGR</b>", "<b>New Delhi</b>"],
  ["Abiotic stress", "<b>NIASM</b>", "<b>Baramati</b> (Maharashtra)"],
  ["Semi-arid tropics (international, not ICAR)", "<b>ICRISAT</b>", "<b>Patancheru</b> (Hyderabad)"])
+ trap("Three 'IISR's: <b>Sugarcane — Lucknow</b>, <b>Spices — Kozhikode</b>, <b>Soybean — Indore</b>. Two 'IIMR's: "
       "<b>Maize — Ludhiana</b>, <b>Millets — Hyderabad</b>. Two rice institutes: <b>NRRI Cuttack</b> and <b>IIRR Hyderabad</b>. "
       "Hyderabad has rice, millets and oilseeds institutes (plus ICRISAT nearby); Karnal has wheat, dairy (NDRI), soil "
       "salinity (CSSRI) and animal genetic resources (NBAGR).")
+ h("Commodity boards (under the Commerce or Agriculture Ministry)")
+ table(["Board", "Headquarters"],
  ["<b>Tea Board</b>", "Kolkata"], ["<b>Coffee Board</b>", "Bengaluru"], ["<b>Rubber Board</b>", "Kottayam"],
  ["<b>Spices Board</b>", "Kochi"], ["<b>Tobacco Board</b>", "Guntur"], ["<b>Coconut Development Board</b>", "Kochi"],
  ["<b>National Jute Board</b>", "Kolkata"], ["<b>National Horticulture Board</b>", "Gurugram"],
  ["<b>National Turmeric Board</b> (2025)", "Nizamabad (Telangana)"],
  ["Directorate of Cashew and Cocoa Development", "Kochi"], ["APEDA (farm exports)", "New Delhi"])
+ key("1. MSP covers 22 mandated crops (14 kharif, 6 rabi, 2 commercial: jute and copra); sugarcane gets FRP.<br>"
      "2. CACP (1965, renamed 1985) recommends MSP; the CCEA approves it; MSP ≥ 1.5 × A2+FL since 2018-19.<br>"
      "3. Latest: paddy ₹2,441 (KMS 2026-27), wheat ₹2,610 (RMS 2027-28), sugarcane FRP ₹365 (2026-27).<br>"
      "4. ICAR founded 16 July 1929, HQ New Delhi; IARI = Pusa Institute, New Delhi.<br>"
      "5. NRRI Cuttack, IIRR Hyderabad, IIWBR Karnal, IIMR Ludhiana (maize), IIMR Hyderabad (millets), IIPR Kanpur, IISR Lucknow (sugarcane), CICR Nagpur, CPCRI Kasaragod, CPRI Shimla.<br>"
      "6. Tea Board Kolkata, Coffee Board Bengaluru, Rubber Board Kottayam, Spices Board Kochi, Tobacco Board Guntur.",
      "Most likely to be asked")
)),
]
