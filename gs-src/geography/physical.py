from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 2 — Physical Features"
NAV = "Physical Features"

HIMALAYA_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 290" role="img" aria-label="Cross-section of the Himalayas from the plains in the south to the Trans-Himalaya in the north">
  <path class="d-box" d="M20 230 H150 L195 195 L240 220 L255 220 L300 160 L340 145 L380 165 L400 180 L440 110 L470 70 L495 95 L520 75 L560 120 L590 145 L620 125 L660 130 L700 118 L740 130 V230 Z"/>
  <path class="d-dash" d="M150 230V244M250 220V244M400 180V244M590 145V244"/>
  <text class="d-sub" x="85" y="222" text-anchor="middle">Ganga plains</text>
  <text class="d-label" x="195" y="165" text-anchor="middle">Shiwaliks</text>
  <text class="d-sub" x="195" y="180" text-anchor="middle">900–1,100 m</text>
  <text class="d-label" x="330" y="115" text-anchor="middle">Lesser (Himachal)</text>
  <text class="d-sub" x="330" y="130" text-anchor="middle">3,700–4,500 m</text>
  <text class="d-accent-text" x="480" y="30" text-anchor="middle">Greater (Himadri)</text>
  <text class="d-sub" x="480" y="46" text-anchor="middle">avg 6,000 m · highest peaks</text>
  <text class="d-label" x="665" y="85" text-anchor="middle">Trans-Himalaya</text>
  <text class="d-sub" x="665" y="101" text-anchor="middle">Karakoram · Ladakh · Zanskar</text>
  <text class="d-mono" x="150" y="260" text-anchor="middle">HFT</text>
  <text class="d-mono" x="250" y="260" text-anchor="middle">MBT</text>
  <text class="d-mono" x="400" y="260" text-anchor="middle">MCT</text>
  <text class="d-mono" x="590" y="260" text-anchor="middle">ITSZ</text>
  <text class="d-sub" x="20" y="282">← South</text>
  <text class="d-sub" x="740" y="282" text-anchor="end">North →</text>
</svg>
<figcaption>The Himalayas as three parallel ranges, rising from south to north (not to scale). Dashed lines are the big faults between them: <b>HFT</b> Himalayan Frontal Thrust, <b>MBT</b> Main Boundary Thrust, <b>MCT</b> Main Central Thrust, <b>ITSZ</b> Indus–Tsangpo Suture Zone. Flat valleys between the Shiwaliks and the Lesser Himalaya are <b>duns</b> (Dehradun).</figcaption>
</figure>
"""

SECTIONS = [

S("g-himalaya", "The Himalayas", (
plain("India has six physical divisions: the <b>Himalayas</b>, the <b>Northern Plains</b>, the <b>Peninsular Plateau</b>, the <b>Indian Desert</b>, the <b>Coastal Plains</b> and the <b>Islands</b>.",
      "The Himalayas are <b>young fold mountains</b>, pushed up when the Indian plate crashed into the Eurasian plate. They are still rising, which is why the region has earthquakes.",
      analogy="Push a tablecloth from one side and it folds into ridges. The Indian plate is the hand; the Himalayas are the folds.")
+ HIMALAYA_SVG
+ table(["Range", "Height", "Remember"],
  ["<b>Greater Himalaya (Himadri)</b>", "Average 6,000 m", "Highest, continuous, snow-covered; core of granite. Peaks: Everest 8,849 m (Nepal), <b>Kangchenjunga 8,586 m</b> (Sikkim), Nanga Parbat, Nanda Devi, Kamet"],
  ["<b>Lesser Himalaya (Himachal)</b>", "3,700–4,500 m", "Ranges: <b>Pir Panjal</b> (longest), Dhauladhar, Mahabharat. Valleys: Kashmir, Kangra, Kullu. Hill stations: Shimla, Mussoorie, Nainital, Darjeeling"],
  ["<b>Shiwaliks (Outer Himalaya)</b>", "900–1,100 m", "Youngest, made of river sediments; flat <b>duns</b> such as Dehradun, Kotli Dun, Patli Dun"],
  ["<b>Trans-Himalaya</b>", "—", "North of the Greater Himalaya: <b>Karakoram</b>, Ladakh, Zanskar, Kailash ranges. <b>K2 (Godwin-Austen), 8,611 m</b> is in the Karakoram"])
+ h("West to east: four regional divisions (by river valleys)")
+ table(["Division", "Between rivers"],
  ["Punjab (Kashmir/Himachal) Himalaya", "Indus – Sutlej"], ["Kumaon Himalaya", "Sutlej – Kali"],
  ["Nepal Himalaya", "Kali – Teesta"], ["Assam Himalaya", "Teesta – Dihang (Brahmaputra)"])
+ p("<b>Purvanchal</b> (eastern hills): Patkai Bum, Naga Hills (Saramati peak), Manipur Hills, Mizo (Lushai) Hills — they bend south along the Myanmar border.")
+ h("Mountain passes")
+ table(["Pass", "State / UT", "Connects"],
  ["Karakoram", "Ladakh", "Ladakh – China (Xinjiang)"], ["<b>Khardung La</b>", "Ladakh", "Leh – Nubra valley; one of the highest motorable passes"],
  ["<b>Zoji La</b>", "Ladakh", "Srinagar – Leh"], ["Banihal (Jawahar tunnel)", "J&amp;K", "Jammu – Srinagar"],
  ["<b>Rohtang</b> (Atal Tunnel, 2020)", "Himachal", "Kullu – Lahaul-Spiti"], ["Baralacha La", "Himachal", "Manali – Leh"],
  ["<b>Shipki La</b>", "Himachal", "Himachal – Tibet; the Sutlej enters India here"],
  ["<b>Lipulekh</b>", "Uttarakhand", "Route to Kailash–Mansarovar"], ["Mana", "Uttarakhand", "Uttarakhand – Tibet"],
  ["<b>Nathu La</b>", "Sikkim", "Sikkim – Tibet; border trade"], ["Jelep La", "Sikkim", "Sikkim – Chumbi valley (Tibet)"],
  ["Bomdi La", "Arunachal", "Arunachal – Tibet"], ["Pangsau", "Arunachal", "India – Myanmar (Stilwell Road)"])
+ h("Glaciers")
+ ul("<b>Siachen</b> (Nubra valley, Karakoram) — longest glacier in India; the world's highest battlefield.",
     "<b>Gangotri</b> (Uttarakhand) — source of the Bhagirathi at <b>Gaumukh</b>. <b>Satopanth</b> — source of the Alaknanda.",
     "<b>Zemu</b> (Sikkim) — largest in the eastern Himalaya, at the foot of Kangchenjunga.")
+ trap("Highest peak <b>in India</b>: the official answer is <b>K2</b> (in Indian-claimed PoK/Gilgit-Baltistan). Highest peak <b>within India's administered territory</b>: <b>Kangchenjunga</b>. Read the question's wording. Everest is in Nepal.")
)),

S("g-plains", "The Northern Plains", (
plain("The plains were built by the <b>Indus, Ganga and Brahmaputra</b> and their tributaries, which dropped silt (alluvium) for millions of years. They are flat, fertile and densely populated — India's food bowl.")
+ h("Four belts from the hills to the plains")
+ table(["Belt", "What it is"],
  ["<b>Bhabar</b>", "Narrow belt of pebbles at the foot of the Shiwaliks; streams <b>disappear</b> underground"],
  ["<b>Terai</b>", "Wet, marshy belt where the streams <b>reappear</b>; thick forest and wildlife (many parks)"],
  ["<b>Bhangar</b>", "<b>Older</b> alluvium on higher ground, above flood level; has lime nodules (<b>kankar</b>)"],
  ["<b>Khadar</b>", "<b>Newer</b> alluvium on flood plains, renewed every year; most fertile"])
+ h("Parts of the plains")
+ ul("<b>Punjab plains</b> (west) — made of <b>doabs</b> ('land between two rivers'): Bist-Jalandhar (Beas–Sutlej), Bari (Beas–Ravi), Rechna (Ravi–Chenab), Chaj (Chenab–Jhelum), Sindh Sagar (Jhelum–Indus).",
     "<b>Ganga plains</b> (Haryana to West Bengal) — the largest part.",
     "<b>Brahmaputra plains</b> (Assam) — <b>Majuli</b>, the largest river island in India (first island district, 2016).")
+ key("Bhabar → streams vanish. Terai → streams reappear. <b>B</b>hangar = <b>B</b>efore (old). <b>K</b>hadar = new and <b>K</b>ept renewed by floods.")
)),

S("g-plateau", "The Peninsular Plateau", (
plain("The plateau is the <b>oldest</b> part of India — a piece of the ancient <b>Gondwana</b> land, made of hard old rocks. It is shaped like a triangle with the Western and Eastern Ghats as its sides and generally slopes <b>east</b>, so most of its rivers flow into the Bay of Bengal.")
+ h("Two main parts")
+ ul("<b>Central Highlands</b> (north of the Narmada): Malwa plateau, Bundelkhand, Baghelkhand, <b>Chotanagpur plateau</b> (minerals). The rivers here (Chambal, Betwa, Ken, Son) flow north-east.",
     "<b>Deccan Plateau</b> (south of the Narmada): the north-west part is the <b>Deccan Traps</b> — layers of basalt from ancient volcanic lava, which weathered into <b>black soil</b>.",
     "The <b>Meghalaya (Shillong) plateau</b> — Garo, Khasi and Jaintia hills — is part of the same block, cut off by the <b>Malda gap</b>.")
+ h("Hill ranges")
+ table(["Range", "Remember"],
  ["<b>Aravallis</b>", "<b>Oldest</b> fold mountains in India; Rajasthan to Delhi. Highest point <b>Guru Shikhar</b> (1,722 m) on Mount Abu"],
  ["<b>Vindhyas</b>", "North of the Narmada; separate north and south India"],
  ["<b>Satpuras</b>", "Between the Narmada and the Tapi; highest point <b>Dhupgarh</b> (Pachmarhi, MP)"],
  ["<b>Western Ghats (Sahyadri)</b>", "Continuous, steep on the sea side; cross only by passes — <b>Thal ghat</b>, <b>Bhor ghat</b>, <b>Palghat (Palakkad) gap</b>. Highest peak of south India: <b>Anamudi</b> (2,695 m, Kerala). <b>Doddabetta</b> (2,637 m) in the Nilgiris. A biodiversity hotspot and UNESCO site"],
  ["<b>Eastern Ghats</b>", "Broken into pieces by the east-flowing rivers; lower. Mahendragiri (Odisha), Javadi and Shevaroy hills (TN)"],
  ["<b>Nilgiris</b>", "Where the Western and Eastern Ghats meet"])
+ trap("<b>Oldest</b> mountains = Aravallis. <b>Youngest</b> = Shiwaliks. The highest peak of the <b>Western Ghats</b> is Anamudi, not Doddabetta (Doddabetta is the highest in the Nilgiris).")
)),

S("g-desert-coast", "The Desert, Coastal Plains and Islands", (
h("The Indian (Thar) Desert")
+ ul("West of the Aravallis, mostly in <b>Rajasthan</b>; rainfall below 15–25 cm a year.",
     "Crescent-shaped sand dunes called <b>barchans</b>; salt lakes such as <b>Sambhar</b>.",
     "The <b>Luni</b> is the only big river; it ends in the Rann of Kachchh.",
     "<b>Cold desert</b>: Ladakh — high, dry, in the rain shadow of the Himalayas.")
+ h("Coastal plains")
+ table(["", "Western coastal plain", "Eastern coastal plain"],
  ["Width", "<b>Narrow</b>", "<b>Wide</b>"],
  ["Parts (north → south)", "Kachchh &amp; Kathiawar, <b>Konkan</b> (Mumbai–Goa), <b>Kanara</b> (Karnataka), <b>Malabar</b> (Kerala)", "<b>Northern Circars</b> (Mahanadi–Krishna), <b>Coromandel</b> (Krishna–Kanyakumari)"],
  ["Rivers end in", "<b>Estuaries</b> (no deltas)", "Big <b>deltas</b> (Mahanadi, Godavari, Krishna, Kaveri)"],
  ["Special features", "Backwaters (<b>kayals</b>) of Kerala, e.g. Vembanad; natural harbours", "Lagoons: <b>Chilika</b>, Pulicat"],
  ["Type", "Submerged coast", "Emergent coast"])
+ h("Islands")
+ table(["", "Andaman &amp; Nicobar", "Lakshadweep"],
  ["Where", "Bay of Bengal", "Arabian Sea"], ["Made of", "Peaks of a submerged mountain range (continuation of the Arakan Yoma)", "<b>Coral</b> (atolls)"],
  ["Number", "About 570+ islands", "36 islands"], ["Capital", "<b>Sri Vijaya Puram</b> (renamed from Port Blair in 2024)", "<b>Kavaratti</b>"],
  ["Remember", "<b>Barren Island</b> — India's only active volcano; Narcondam (dormant); Saddle Peak (highest point); Indira Point", "Smallest UT; Andrott is the largest island; Minicoy the southernmost"])
+ trap("The western coast has estuaries, the eastern coast has deltas — because west-flowing rivers (Narmada, Tapi) are short and fast and flow through rift valleys. Port Blair's new name is <b>Sri Vijaya Puram</b>.")
)),
]
