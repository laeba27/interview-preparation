from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — Drainage: Rivers, Lakes and Waterfalls"
NAV = "Drainage"

SECTIONS = [

S("g-himalayan-rivers", "Himalayan Rivers: Indus, Ganga, Brahmaputra", (
plain("Indian rivers fall into two groups. <b>Himalayan rivers</b> are fed by both <b>snow and rain</b>, so they flow all year (perennial). They are young and still cutting deep gorges (a few, like the Indus, Sutlej and Brahmaputra, are even older than the mountains), and in the plains they meander and change course. <b>Peninsular rivers</b> are fed only by rain, so many run low in summer; they flow in fixed, shallow valleys.")
+ table(["", "Himalayan rivers", "Peninsular rivers"],
  ["Water from", "Snow + rain → <b>perennial</b>", "Rain only → mostly <b>seasonal</b>"],
  ["Valleys", "Deep gorges; meanders, shifting courses", "Broad, shallow, fixed courses"],
  ["Age", "Young, still eroding", "Old, mature"],
  ["Mouth", "Big deltas (Sundarbans)", "Deltas on the east coast, estuaries on the west"])
+ h("Indus system")
+ ul("<b>Indus</b>: rises in Tibet near Lake Mansarovar; enters India in <b>Ladakh</b>; flows into Pakistan and the Arabian Sea.",
     "Tributaries (west → east): <b>Jhelum</b> (rises at Verinag; flows through <b>Wular</b> lake and Srinagar), <b>Chenab</b> (largest tributary; formed by the Chandra and Bhaga at Tandi), <b>Ravi</b>, <b>Beas</b> (rises at Beas Kund near Rohtang; joins the Sutlej at <b>Harike</b>), <b>Sutlej</b> (rises at Rakas Tal in Tibet; enters India at <b>Shipki La</b>; Bhakra Nangal dam).",
     "<b>Indus Waters Treaty (1960)</b>, signed by Nehru and Ayub Khan with World Bank help: <b>eastern rivers</b> (Ravi, Beas, Sutlej) to India; <b>western rivers</b> (Indus, Jhelum, Chenab) mainly to Pakistan. India put the treaty <b>in abeyance in April 2025</b> after the Pahalgam attack.")
+ h("Ganga system")
+ ul("<b>Bhagirathi</b> (from Gangotri glacier, Gaumukh) + <b>Alaknanda</b> (from Satopanth glacier) meet at <b>Devprayag</b> → the Ganga.",
     "<b>Panch Prayag</b> (confluences on the Alaknanda, upstream → down): <b>V</b>ishnuprayag (Dhauliganga), <b>N</b>andprayag (Nandakini), <b>K</b>arnaprayag (Pindar), <b>R</b>udraprayag (Mandakini), <b>D</b>evprayag (Bhagirathi).",
     "Length about <b>2,525 km</b> — <b>longest river in India</b>. Declared the <b>National River</b> in 2008.",
     "<b>Left-bank tributaries</b>: Ramganga, Gomti, Ghaghara, Gandak, <b>Kosi</b> ('Sorrow of Bihar'), Mahananda — all from the Himalayas except the <b>Gomti</b>, which rises in the plains (Pilibhit, UP).",
     "<b>Right-bank tributaries</b>: <b>Yamuna</b> (from Yamunotri; meets the Ganga at <b>Prayagraj</b>; itself gets the Chambal, Sind, Betwa and Ken) and <b>Son</b> (from Amarkantak).",
     "Below <b>Farakka</b> the Ganga splits: the <b>Hooghly</b> flows to Kolkata; the main stream enters Bangladesh as the <b>Padma</b>, joins the Brahmaputra (<b>Jamuna</b>) and the <b>Meghna</b>, and forms the <b>Sundarbans</b> — the world's largest delta.",
     "<b>Damodar</b> ('Sorrow of Bengal'): Chotanagpur river joining the Hooghly; tamed by the Damodar Valley Corporation (1948).",
     "<b>Chambal</b>: rises near Mhow (MP); famous for <b>ravines (badlands)</b>; Gandhi Sagar, Rana Pratap Sagar, Jawahar Sagar dams.")
+ h("Brahmaputra system")
+ ul("Rises at the <b>Chemayungdung glacier</b> near Mansarovar; called <b>Tsangpo</b> in Tibet.",
     "Turns south round <b>Namcha Barwa</b> and enters Arunachal as the <b>Siang (Dihang)</b>; joined by the <b>Dibang</b> and <b>Lohit</b> → Brahmaputra in Assam.",
     "Tributaries: <b>Subansiri</b> (largest), Manas, Jia Bhoreli, Dhansiri, Teesta (joins in Bangladesh).",
     "Very heavy silt load → braided channels and floods; <b>Majuli</b> island.",
     "Enters Bangladesh as the <b>Jamuna</b>.")
+ trap("Indus, Sutlej and Brahmaputra all rise in <b>Tibet</b> (near Mansarovar) — they are older than the Himalayas (<b>antecedent</b> rivers). The Yamuna joins the Ganga at <b>Prayagraj</b>, but the Chambal joins the <b>Yamuna</b>, not the Ganga.")
)),

S("g-peninsular-rivers", "Peninsular Rivers", (
plain("Most peninsular rivers rise in the <b>Western Ghats</b> and flow <b>east</b> into the Bay of Bengal, making deltas. Only a few flow <b>west</b> into the Arabian Sea — the Narmada and Tapi flow through <b>rift valleys</b> (long cracks in the earth) and end in estuaries.")
+ h("East-flowing")
+ table(["River", "Rises at", "Main tributaries", "Remember"],
  ["<b>Mahanadi</b>", "Sihawa, Chhattisgarh", "Seonath, Hasdeo, Mand, Ib, Tel", "<b>Hirakud dam</b> (Odisha), one of the longest dams"],
  ["<b>Godavari</b>", "<b>Trimbakeshwar</b>, Nashik", "Pravara, Manjira, Penganga, Wardha, Wainganga (→ Pranhita), Indravati, Sabari", "<b>Longest peninsular river</b> (about 1,465 km); '<b>Dakshin Ganga</b>'"],
  ["<b>Krishna</b>", "<b>Mahabaleshwar</b>, Maharashtra", "Koyna, Ghataprabha, Malaprabha, <b>Bhima</b>, <b>Tungabhadra</b>, Musi", "Srisailam and <b>Nagarjuna Sagar</b> dams; Hyderabad is on the Musi"],
  ["<b>Kaveri (Cauvery)</b>", "<b>Talakaveri</b>, Brahmagiri hills, Kodagu", "Harangi, Hemavati, <b>Kabini</b>, Bhavani, Amaravati", "Gets rain from <b>both</b> monsoons, so flows almost all year; Shivanasamudra falls; KRS and Mettur dams"],
  ["Subarnarekha", "Near Ranchi", "—", "Hundru falls"],
  ["Vaigai, Pennar", "TN / Karnataka", "—", "Smaller rivers"])
+ h("West-flowing")
+ table(["River", "Rises at", "Remember"],
  ["<b>Narmada</b>", "<b>Amarkantak</b> (MP)", "Largest west-flowing river; rift valley between the <b>Vindhyas and Satpuras</b>; <b>Dhuandhar falls</b> and Marble Rocks at Bhedaghat (Jabalpur); <b>Sardar Sarovar</b> dam; ends in the Gulf of Khambhat"],
  ["<b>Tapi (Tapti)</b>", "<b>Multai</b>, Betul (MP)", "Rift valley south of the Satpuras; Ukai dam; Surat; Gulf of Khambhat"],
  ["Sabarmati", "Aravallis, Rajasthan", "Ahmedabad; Gulf of Khambhat"],
  ["<b>Mahi</b>", "Vindhyas, MP", "Crosses the <b>Tropic of Cancer twice</b>; Gulf of Khambhat"],
  ["Luni", "Aravallis (near Ajmer)", "Desert river; ends in the Rann of Kachchh"],
  ["Mandovi, Zuari", "Western Ghats", "Goa"], ["<b>Sharavati</b>", "Western Ghats, Karnataka", "<b>Jog falls</b>"],
  ["<b>Periyar</b>", "Western Ghats, Kerala", "Longest river of Kerala; Idukki and Mullaperiyar dams"])
+ key("Rivers into the <b>Gulf of Khambhat</b>: Narmada, Tapi, Mahi, Sabarmati. Rift-valley rivers: Narmada and Tapi. Amarkantak gives three rivers: <b>Narmada</b> (west), <b>Son</b> (north to the Ganga) and the <b>Johila</b>.")
+ trap("The Son and the Narmada both rise near Amarkantak but flow in opposite directions. Both the Godavari and the Kaveri are called 'Dakshin Ganga' in different books — Godavari is the common exam answer.")
)),

S("g-lakes", "Lakes and Waterfalls", (
h("Lakes")
+ table(["Lake", "State / UT", "Remember"],
  ["<b>Wular</b>", "J&amp;K", "<b>Largest freshwater lake</b>; on the Jhelum"], ["Dal", "J&amp;K", "Srinagar; shikaras, floating gardens"],
  ["<b>Chilika</b>", "Odisha", "<b>Largest brackish-water (coastal) lagoon</b>; Irrawaddy dolphins; first Indian Ramsar site with Keoladeo"],
  ["<b>Sambhar</b>", "Rajasthan", "<b>Largest inland salt lake</b>"], ["<b>Vembanad</b>", "Kerala", "<b>Longest lake</b>; backwaters; Nehru Trophy boat race"],
  ["<b>Loktak</b>", "Manipur", "Floating islands (<b>phumdis</b>); <b>Keibul Lamjao</b> — the only floating national park (Sangai deer)"],
  ["Pulicat", "Andhra Pradesh / Tamil Nadu", "Second-largest brackish lagoon; Sriharikota lies between it and the sea"],
  ["Kolleru", "Andhra Pradesh", "Freshwater lake between the Godavari and Krishna deltas"],
  ["<b>Lonar</b>", "Maharashtra", "Formed by a <b>meteor impact</b> in basalt"], ["Pangong Tso", "Ladakh – Tibet", "High-altitude salt-water lake on the LAC"],
  ["Tso Moriri", "Ladakh", "High-altitude lake; Ramsar site"], ["Hussain Sagar", "Telangana", "Man-made lake in Hyderabad"])
+ h("Waterfalls")
+ table(["Waterfall", "River", "State"],
  ["<b>Jog (Gersoppa)</b>", "Sharavati", "Karnataka"], ["Kunchikal", "Varahi", "Karnataka"],
  ["<b>Nohkalikai</b>", "—", "Meghalaya (tallest plunge waterfall in India)"], ["<b>Dudhsagar</b>", "Mandovi", "Goa–Karnataka border"],
  ["<b>Chitrakote</b> ('Niagara of India')", "Indravati", "Chhattisgarh"], ["Dhuandhar", "Narmada", "Madhya Pradesh"],
  ["Shivanasamudra", "Kaveri", "Karnataka (one of Asia's first hydroelectric plants, 1902)"], ["Hogenakkal", "Kaveri", "Tamil Nadu"],
  ["Athirappilly", "Chalakudy", "Kerala"], ["Hundru", "Subarnarekha", "Jharkhand"])
+ trap("'Highest waterfall in India' — SSC books usually say <b>Jog</b>, but by total drop Kunchikal is taller, and Nohkalikai is the tallest single plunge. Look at the options: if only one of these appears, pick it.")
)),
]
