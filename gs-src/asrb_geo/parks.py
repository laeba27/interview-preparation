from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 5 — National Parks and Wildlife"
NAV = "National Parks"

# Counts verified by web search in Nov 2026. Sources: PIB / Rajya Sabha replies (Feb–Mar 2026) for protected areas;
# NTCA and news (Mar 2025) for 58 tiger reserves; NewsOnAIR (15–16 Oct 2026) for 103 Ramsar sites; UNESCO 48th
# session (Busan, Jul 2026) for 45 World Heritage sites; Project Cheetah 4-year review (Sep 2026); SAIEE elephant
# report (Oct 2025); SPAI snow leopard report (Jan 2024); Status of Tigers 2022 (NTCA/WII).

SECTIONS = [

# ---------------------------------------------------------------------------------------------------------------
S("ap-pa", "Protected Areas — Types, Law and Counts", (
plain("A <b>protected area</b> (PA) is land or water set aside by law so that wild plants and animals are safe there. "
      "In India the main law is the <b>Wildlife (Protection) Act, 1972</b>. It creates four kinds of protected area: "
      "<b>national park</b>, <b>wildlife sanctuary</b>, <b>conservation reserve</b> and <b>community reserve</b>. "
      "Tiger reserves, elephant reserves, biosphere reserves and Ramsar sites are <i>extra labels</i> put on top of these areas.",
      analogy="Think of a national park as a locked museum room — you may look but not touch. A sanctuary is a museum "
              "where some old residents are still allowed to live and graze their cattle.")
+ h("The four protected-area types (Wildlife Protection Act 1972)")
+ table(["Point", "National Park", "Wildlife Sanctuary", "Conservation Reserve", "Community Reserve"],
  ["Section of the Act", "Section <b>35</b>", "Section <b>18</b> (and 26A)", "Section <b>36A</b>", "Section <b>36C</b>"],
  ["Added to the Act", "1972 (original)", "1972 (original)", "<b>2002 amendment</b> (in force 2003)", "<b>2002 amendment</b> (in force 2003)"],
  ["Who declares it", "State Government (Centre in some cases)", "State Government", "State Government, after talking to local people", "State Government, when a community or a person offers its land"],
  ["Whose land", "Government land", "Government land", "Government land, usually next to a park or sanctuary (a buffer or corridor)", "Private or community land"],
  ["Human rights inside", "<b>None.</b> No grazing, no private land, no hunting — fully 'rights-free'", "Some rights allowed (grazing, collecting forest produce) if the Chief Wildlife Warden permits", "Local people's rights continue", "People keep living and farming; they manage it"],
  ["Change of boundary", "Only by a resolution of the <b>State Legislature</b> (after advice of the National Board for Wildlife)", "By the State Government (after advice of the National Board for Wildlife)", "State Government", "State Government"],
  ["Strictness", "<b>Most strict</b>", "Less strict", "Least strict (buffer)", "Least strict (people-run)"],
  ["IUCN category", "Category <b>II</b>", "Category IV", "—", "—"],
  ["Example", "Jim Corbett, Kaziranga", "Nalabana Bird Sanctuary (Chilika); Gir has both a NP and a sanctuary", "Tiruppadaimarathur (Tamil Nadu)", "<b>Keshopur–Miani</b> (Punjab) — the first community reserve"])
+ trap("A <b>sanctuary can be upgraded to a national park</b> (Kuno 2018, Similipal 2025), but a national park is never "
       "'downgraded' to a sanctuary in practice. Grazing is the classic difference: <b>allowed (regulated) in a sanctuary, banned in a national park</b>.")
+ h("Other labels that sit on top")
+ table(["Label", "Under which law / body", "Main idea"],
  ["<b>Tiger reserve</b>", "Wildlife Protection Act, Section <b>38V</b> (added 2006); advised by the NTCA", "A <b>core</b> (critical tiger habitat, kept free of people) plus a <b>buffer</b> (people may live). See [[ap-tiger]]"],
  ["<b>Elephant reserve</b>", "Not a legal category — an administrative label under Project Elephant", "Large landscapes for elephant movement. See [[ap-projects]]"],
  ["<b>Biosphere reserve</b>", "Central Government scheme; UNESCO's Man and Biosphere (MAB) programme for international listing", "Core + buffer + transition zone; people and nature together. See [[ap-bio]]"],
  ["<b>Ramsar site</b>", "Ramsar Convention (1971)", "A wetland of international importance. See [[ap-ramsar]]"],
  ["<b>Eco-sensitive zone (ESZ)</b>", "Environment (Protection) Act 1986", "A belt <b>up to 10 km</b> around a park or sanctuary where harmful industry is limited (Supreme Court guidelines: at least 1 km)"],
  ["<b>Reserved / Protected forest</b>", "Indian Forest Act 1927", "Forest land owned by government; not the same as a wildlife protected area"])
+ h("How many protected areas does India have? (as of Nov 2026)")
+ table(["Type", "Number", "Note"],
  ["National parks", "<b>106</b> (official database); news reports call <b>Similipal</b> (Apr 2025) the <b>107th</b>", "Was 103 in 2014. If both 106 and 107 are options, read the question date"],
  ["Wildlife sanctuaries", "About <b>573–574</b>", "Minister's reply in Parliament, Mar 2026: 574"],
  ["Conservation reserves", "About 115+ (2023 figure; rising fast)", "Rajasthan, Punjab and Karnataka have many"],
  ["Community reserves", "About 220+ (2023 figure; rising fast)", "Meghalaya and Nagaland have the most"],
  ["<b>All protected areas</b>", "<b>1,014</b> (Nov 2023 PIB) → <b>1,134</b> (2025, reply to Parliament, Feb 2026)", "Cover only about <b>5.3–5.4%</b> of India's land area"])
+ note("These numbers come from the Wildlife Institute of India (WII) ENVIS database and replies in Parliament. Different "
       "books show slightly different numbers because new areas are notified every few months. For an exam: <b>about 106 national "
       "parks, about 573 sanctuaries, about 5% of India's area protected.</b>")
+ h("Records — first, largest, smallest")
+ table(["Record", "Answer", "Detail"],
  ["<b>First national park</b>", "<b>Jim Corbett</b> (Uttarakhand)", "Set up in <b>1936</b> as <b>Hailey National Park</b> (after Sir Malcolm Hailey, Governor of United Provinces). Renamed <b>Ramganga NP</b> (1954–55), then <b>Jim Corbett NP</b> (1956–57) after the hunter-turned-conservationist Jim Corbett (book: <i>Man-Eaters of Kumaon</i>). Also the first park of <b>Project Tiger</b> (1973)"],
  ["<b>Largest national park</b>", "<b>Hemis</b> (Ladakh)", "About 4,400 sq km. Snow leopard. The only national park north of the Great Himalaya"],
  ["2nd and 3rd largest (common lists)", "<b>Desert NP</b> (Rajasthan), then Gangotri (Uttarakhand) / <b>Namdapha</b> (Arunachal)", "Lists differ for 3rd place; Hemis and Desert NP are safe answers"],
  ["<b>Smallest national park</b>", "<b>South Button Island NP</b> (Andaman &amp; Nicobar)", "Only about 0.03 sq km (5 hectares)"],
  ["<b>State with most national parks</b>", "<b>Madhya Pradesh</b> (11)", "Then <b>Andaman &amp; Nicobar Islands</b> (9). Some lists give MP 12"],
  ["State/UT with no national park", "<b>Punjab</b>, Delhi, Chandigarh, Puducherry, Lakshadweep, Dadra–Nagar Haveli &amp; Daman–Diu", "Punjab has sanctuaries and wetlands (Harike) but no national park"],
  ["<b>First marine national park</b>", "<b>Marine NP, Gulf of Kutch</b> (Jamnagar, Gujarat)", "Sanctuary 1980, national park 1982. Coral reefs"],
  ["Only floating national park (world)", "<b>Keibul Lamjao</b> (Manipur)", "On floating vegetation mats (<i>phumdis</i>) of Loktak Lake"],
  ["Largest national park in a city", "<b>Sanjay Gandhi NP</b> (Borivali, Mumbai)", "Kanheri caves inside"],
  ["Largest biosphere reserve", "<b>Kachchh</b> (Gujarat)", "See [[ap-bio]]"],
  ["Largest tiger reserve", "<b>Nagarjunsagar–Srisailam</b> (Andhra Pradesh)", "See [[ap-tiger]]"],
  ["Largest Ramsar site", "<b>Sundarban Wetland</b> (West Bengal)", "See [[ap-ramsar]]"])
+ trap("<b>Oldest ≠ largest.</b> Corbett is the <b>oldest</b>; Hemis is the <b>largest</b>. And the largest <b>tiger reserve</b> "
       "(Nagarjunsagar–Srisailam) and the largest <b>biosphere reserve</b> (Kachchh) are different questions with different answers.")
+ h("Who runs wildlife protection")
+ ul("<b>National Board for Wildlife (NBWL)</b> — chaired by the <b>Prime Minister</b>. Replaced the Indian Board for Wildlife (1952) in 2003. Its <b>Standing Committee</b> (chaired by the Environment Minister) clears projects inside protected areas.",
     "<b>State Board for Wildlife</b> — chaired by the <b>Chief Minister</b>.",
     "<b>Chief Wildlife Warden</b> — the top wildlife officer of a state; issues permits.",
     "<b>NTCA</b> (National Tiger Conservation Authority, 2006) — chaired by the Union Environment Minister.",
     "<b>Wildlife Crime Control Bureau (WCCB)</b> — New Delhi, 2007; fights poaching and illegal trade.",
     "Wildlife is in the <b>Concurrent List</b> (moved from the State List by the <b>42nd Amendment, 1976</b>, along with forests). Article <b>48A</b> (Directive Principle) asks the State to protect wildlife; Article <b>51A(g)</b> makes it a citizen's fundamental duty.")
+ key("Wildlife (Protection) Act <b>1972</b> → national park (Sec 35) and sanctuary (Sec 18). 2002 amendment → conservation and community reserves. "
      "2006 amendment → NTCA and tiger reserves. 2022 amendment → only 4 schedules (see [[ap-law]]).")
+ key("<b>First NP:</b> Corbett (1936, Hailey → Ramganga → Corbett). <b>Largest NP:</b> Hemis (Ladakh). <b>Smallest:</b> South Button Island. "
      "<b>Most NPs:</b> Madhya Pradesh. <b>NP vs sanctuary:</b> no human rights/grazing in a NP; boundary change of NP needs the State Legislature. "
      "<b>Counts (Nov 2026):</b> about 106 NPs (Similipal called 107th), about 573 sanctuaries, about 5% of area.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-states", "State-wise National Parks", (
plain("This is the table most questions come from: <i>'X National Park is in which state?'</i> and <i>'X park is famous for which animal?'</i> "
      "Read it region by region with a map. Bold names are the ones asked most often. Smaller, rarely asked parks are listed in "
      "the last column so that you can recognise them.")
+ note("Each state's list may differ by one or two parks from book to book, because new parks are notified and some lists are old. "
       "Here, 'NP' = national park, 'TR' = tiger reserve, 'WLS' = wildlife sanctuary.")
+ h("North and the Himalaya")
+ table(["State / UT", "Important national parks — famous for", "Other national parks"],
  ["<b>Ladakh</b>", "<b>Hemis</b> — <b>largest NP</b>; <b>snow leopard</b>, bharal (blue sheep), Tibetan wolf, Ladakh urial; on the Indus side near Leh; Hemis monastery nearby", "—"],
  ["<b>Jammu &amp; Kashmir</b>", "<b>Dachigam</b> (near Srinagar) — <b>hangul</b> (Kashmir stag), the only place it survives; <b>Kishtwar High Altitude NP</b> — snow leopard, musk deer; Chenab valley", "Kazinag NP (markhor), Salim Ali NP (Srinagar, tiny)"],
  ["<b>Himachal Pradesh</b>", "<b>Great Himalayan NP</b> (Kullu) — <b>UNESCO</b> 2014; <b>western tragopan</b> (state bird); <b>Pin Valley NP</b> (Spiti) — cold desert, <b>snow leopard</b>, Siberian ibex", "Inderkilla, Khirganga (Kullu), Simbalbara / Sher Jang (Sirmaur)"],
  ["<b>Uttarakhand</b>", "<b>Jim Corbett</b> (Nainital–Pauri) — <b>first NP</b>, tigers, <b>Ramganga</b> river; <b>Rajaji</b> (Haridwar–Dehradun) — <b>elephants</b>, on the Ganga; <b>Nanda Devi</b> and <b>Valley of Flowers</b> (Chamoli) — <b>UNESCO</b>; <b>Gangotri</b> — snow leopard, Bhagirathi source", "Govind NP (Uttarkashi; snow leopard)"],
  ["<b>Haryana</b>", "<b>Sultanpur NP</b> (Gurugram) — <b>migratory birds</b>, also a Ramsar site; <b>Kalesar NP</b> (Yamunanagar) — sal forest, on the Yamuna", "—"],
  ["Punjab, Delhi, Chandigarh", "<b>No national park.</b> (Delhi: Asola Bhatti WLS; Punjab: Harike wetland; Chandigarh: Sukhna Lake, Ramsar 2026)", "—"],
  ["<b>Uttar Pradesh</b>", "<b>Dudhwa</b> (Lakhimpur Kheri, on the Nepal border) — <b>barasingha</b> (swamp deer), one-horned <b>rhino</b> brought back in 1984, Bengal florican, tigers", "Only one NP in UP"])
+ h("North-East")
+ table(["State", "Important national parks — famous for", "Other national parks"],
  ["<b>Assam</b>", "<b>Kaziranga</b> — <b>one-horned rhino</b>, UNESCO, south bank of Brahmaputra; <b>Manas</b> — UNESCO, on the Bhutan border, <b>pygmy hog</b>, <b>golden langur</b>, Bengal florican; <b>Orang</b> — 'mini Kaziranga', rhinos, north bank of Brahmaputra; <b>Nameri</b> — Jia Bhoreli river, white-winged wood duck; <b>Dibru-Saikhowa</b> — feral horses, river islands", "<b>Dehing Patkai</b> (2021; lowland rainforest, 'Amazon of the East'), <b>Raimona</b> (2021; golden langur). Sikhna Jwhwlao reported as an 8th NP (2025)"],
  ["<b>Arunachal Pradesh</b>", "<b>Namdapha</b> (Changlang) — only park with <b>four big cats</b> (tiger, leopard, clouded leopard, snow leopard); <b>hoolock gibbon</b> (India's only ape); Noa-Dihing river; also a TR", "Mouling NP (Upper Siang)"],
  ["<b>Manipur</b>", "<b>Keibul Lamjao</b> — only <b>floating NP</b> in the world, on <b>Loktak Lake</b>; <b>sangai</b> (brow-antlered 'dancing deer')", "Sirohi NP (Ukhrul) — <b>Shirui lily</b>"],
  ["<b>Meghalaya</b>", "<b>Nokrek</b> (Garo Hills) — <b>wild citrus</b> (<i>Citrus indica</i>, 'mother' of oranges), red panda; also a UNESCO biosphere reserve; <b>Balphakram</b> — 'land of perpetual winds', wild water buffalo", "—"],
  ["Mizoram", "<b>Phawngpui</b> (Blue Mountain) NP — Mizoram's highest peak; <b>Murlen</b> NP (Champhai)", "Dampa is a tiger reserve (a sanctuary, not an NP)"],
  ["Nagaland", "<b>Ntangki</b> (Intanki) NP (Peren) — hoolock gibbon, hornbills", "—"],
  ["Tripura", "<b>Clouded Leopard NP</b> (Sepahijala); <b>Bison (Rajbari) NP</b> (Trishna) — gaur", "—"],
  ["<b>Sikkim</b>", "<b>Khangchendzonga NP</b> — India's <b>first and only 'mixed' UNESCO site</b> (2016); <b>red panda</b> (state animal), snow leopard", "—"])
+ h("East")
+ table(["State", "Important national parks — famous for", "Other national parks"],
  ["<b>West Bengal</b>", "<b>Sundarbans</b> — <b>Royal Bengal tiger in mangroves</b>, UNESCO, estuarine crocodile, river terrapin; <b>Jaldapara</b> (Torsa river) and <b>Gorumara</b> — <b>one-horned rhino</b>; <b>Singalila</b> (Darjeeling) and <b>Neora Valley</b> (Kalimpong) — <b>red panda</b>", "Buxa NP (Alipurduar; also a TR)"],
  ["<b>Odisha</b>", "<b>Bhitarkanika</b> (Kendrapara) — <b>saltwater crocodiles</b>, mangroves, white crocodile; next to <b>Gahirmatha</b> (olive ridley turtles); <b>Similipal</b> (Mayurbhanj) — <b>melanistic (black) tigers</b>, notified NP in <b>April 2025</b>", "Only two NPs"],
  ["<b>Bihar</b>", "<b>Valmiki NP</b> (West Champaran) — Bihar's only TR; on the <b>Gandak</b>; joins Nepal's Chitwan", "—"],
  ["<b>Jharkhand</b>", "<b>Betla NP</b> (Latehar) — inside <b>Palamau TR</b>, one of the first nine tiger reserves (1973); elephants", "—"])
+ h("Central India")
+ table(["State", "Important national parks — famous for", "Other national parks"],
  ["<b>Madhya Pradesh</b> (most NPs: 11)", "<b>Kanha</b> — <b>barasingha</b> (hard-ground swamp deer, state animal), Kipling's <i>Jungle Book</i> landscape, mascot 'Bhoorsingh'; <b>Bandhavgarh</b> — high tiger density, origin of the <b>white tiger</b> (Mohan, 1951); <b>Pench</b> — 'Mowgli land'; <b>Panna</b> — <b>Ken</b> river, tigers brought back after 2009; <b>Kuno</b> — <b>cheetahs</b> (2022); <b>Satpura</b> — Pachmarhi, Denwa river", "Madhav (Shivpuri; 58th TR), Sanjay (Sidhi), Van Vihar (Bhopal; zoo-cum-NP), <b>Fossil NP</b> Ghughua (Dindori; plant fossils), <b>Dinosaur Fossil NP</b> (Bagh, Dhar)"],
  ["<b>Chhattisgarh</b>", "<b>Indravati</b> (Bijapur) — <b>wild water buffalo</b> (state animal); <b>Kanger Valley</b> (Bastar) — Kotumsar caves, Tirathgarh falls, <b>hill myna</b> (state bird)", "Guru Ghasidas NP (Koriya; part of the 56th TR)"])
+ h("West")
+ table(["State", "Important national parks — famous for", "Other national parks"],
  ["<b>Rajasthan</b>", "<b>Ranthambore</b> (Sawai Madhopur) — tigers among fort ruins; between <b>Chambal</b> (north) and <b>Banas</b> (south); <b>Sariska</b> (Alwar, Aravallis) — first reserve to get tigers <b>relocated</b> (2008) after they were wiped out; <b>Keoladeo Ghana</b> (Bharatpur) — <b>birds</b>, UNESCO, Ramsar, once the Siberian crane; <b>Desert NP</b> (Jaisalmer–Barmer) — <b>Great Indian Bustard</b>, Akal wood fossils", "Mukundra Hills NP (Kota)"],
  ["<b>Gujarat</b>", "<b>Gir</b> (Junagadh) — <b>Asiatic lion</b>, its only wild home; <b>Velavadar Blackbuck NP</b> (Bhavnagar) — <b>blackbuck</b>, lesser florican; <b>Marine NP Gulf of Kutch</b> (Jamnagar) — <b>first marine NP</b>, coral reefs", "Vansda NP (Navsari; Ambika river)"],
  ["<b>Maharashtra</b>", "<b>Tadoba-Andhari</b> (Chandrapur) — tigers, oldest NP of the state (1955); <b>Sanjay Gandhi NP</b> (Mumbai) — inside a city, Kanheri caves; <b>Gugamal</b> — core of <b>Melghat TR</b> (first nine)", "Navegaon (Gondia), Chandoli (Sahyadri TR), Pench (Nagpur side)"],
  ["Goa", "<b>Mollem / Bhagwan Mahavir NP</b> — <b>Dudhsagar</b> falls, gaur (state animal)", "—"])
+ h("South")
+ table(["State", "Important national parks — famous for", "Other national parks"],
  ["<b>Karnataka</b>", "<b>Bandipur</b> (Chamarajanagar) — tigers and <b>elephants</b>, one of the first nine TRs; <b>Nagarhole</b> (Rajiv Gandhi NP, Kodagu–Mysuru) — <b>Kabini</b> river, elephants; <b>Kudremukh</b> — 'horse face' hill, source of <b>Tunga, Bhadra and Netravati</b>; iron-ore mining stopped in 2006; <b>Bannerghatta</b> (Bengaluru) — India's first <b>butterfly park</b>", "Anshi NP (Kali TR; black panther)"],
  ["<b>Kerala</b>", "<b>Periyar</b> (Idukki/Thekkady) — <b>elephants</b>, boat rides on the <b>Periyar lake</b> made by the Mullaperiyar dam; <b>Silent Valley</b> (Palakkad) — <b>lion-tailed macaque</b>, <b>Kunthipuzha</b> river, saved from a hydel dam (NP 1984); <b>Eravikulam</b> (Munnar) — <b>Nilgiri tahr</b>, <b>Anamudi</b> (highest peak of South India), <b>neelakurinji</b> flowers once in 12 years", "Mathikettan Shola, Anamudi Shola, Pambadum Shola (small shola parks)"],
  ["<b>Tamil Nadu</b>", "<b>Mudumalai</b> (Nilgiris) — elephants, Theppakadu elephant camp (<i>The Elephant Whisperers</i>), Moyar river; <b>Gulf of Mannar Marine NP</b> — <b>dugong</b> (sea cow), coral islands; <b>Guindy</b> (Chennai) — blackbuck, inside the city; <b>Mukurthi</b> — Nilgiri tahr", "Indira Gandhi NP (Anamalai, Coimbatore)"],
  ["<b>Andhra Pradesh</b>", "<b>Papikonda NP</b> — Godavari gorge; <b>Sri Venkateswara NP</b> (Tirupati, Seshachalam hills) — <b>red sanders</b> trees", "Rajiv Gandhi NP (Rameswaram, Kadapa)"],
  ["Telangana", "Three small parks, all in/around Hyderabad: <b>Kasu Brahmananda Reddy</b>, <b>Mahavir Harina Vanasthali</b> (deer), <b>Mrugavani</b>", "Kawal and Amrabad are tiger reserves, not NPs"])
+ h("Islands")
+ table(["UT", "Important national parks — famous for", "Other national parks"],
  ["<b>Andaman &amp; Nicobar</b> (9 NPs, second most)", "<b>Mahatma Gandhi Marine NP</b> (Wandoor, South Andaman) — corals, Jolly Buoy island; <b>Rani Jhansi Marine NP</b> (Ritchie's Archipelago); <b>Saddle Peak NP</b> — highest point of the Andamans; <b>Campbell Bay</b> and <b>Galathea</b> NPs (Great Nicobar) — leatherback turtles, Nicobar megapode; <b>South Button Island</b> — <b>smallest NP</b>", "Mount Harriet NP (renamed <b>Mount Manipur NP</b>, 2021), North Button, Middle Button Island NPs"],
  ["Lakshadweep, Puducherry, DNH&amp;DD", "No national park (Lakshadweep has Pitti bird sanctuary)", "—"])
+ trap("Two Pench parks: <b>Pench (MP)</b> and <b>Pench (Maharashtra)</b> — the river Pench forms the border. Two 'Rajiv Gandhi NPs': "
       "<b>Nagarhole</b> (Karnataka) and a small one in Kadapa (AP). Two 'Indira Gandhi' names: <b>Anamalai</b> (TN) and Indira Priyadarshini Pench (MP). "
       "Read the state in the options carefully.")
+ trap("Telangana's famous tiger areas (<b>Kawal</b>, <b>Amrabad</b>) are tiger reserves built on sanctuaries — they are <b>not</b> national parks. "
       "The same is true of <b>Dampa</b> (Mizoram) and <b>Pakke</b> (Arunachal).")
+ key("<b>Assam</b>: Kaziranga, Manas, Orang, Nameri, Dibru-Saikhowa. <b>Uttarakhand</b>: Corbett, Rajaji, Nanda Devi, Valley of Flowers, Gangotri. "
      "<b>MP</b>: Kanha, Bandhavgarh, Pench, Panna, Kuno, Satpura. <b>Rajasthan</b>: Ranthambore, Sariska, Keoladeo, Desert. "
      "<b>Kerala</b>: Periyar, Silent Valley, Eravikulam. <b>Karnataka</b>: Bandipur, Nagarhole, Kudremukh, Bannerghatta. "
      "<b>WB</b>: Sundarbans, Jaldapara, Gorumara, Singalila, Neora Valley.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-famous", "Famous Parks in Detail", (
plain("These parks come up again and again — sometimes as the answer, sometimes as a wrong option. For each one, remember "
      "<b>state + one animal + one special feature</b>. That is usually enough.")
+ h("The 'big names'")
+ table(["Park (state)", "Year", "Famous for", "Extra facts that get asked"],
  ["<b>Jim Corbett</b> (Uttarakhand)", "1936", "Tigers; <b>first NP</b> of India and of Asia's mainland", "Hailey NP → Ramganga NP → Corbett NP. <b>Project Tiger launched here on 1 April 1973.</b> Ramganga river and reservoir. Dhikala zone. <b>Highest tiger count of any reserve: 260</b> (2022)"],
  ["<b>Kaziranga</b> (Assam)", "NP 1974; UNESCO 1985; TR 2006–07", "<b>Great one-horned rhinoceros</b> — about two-thirds of the world's population (2,613 in the 2022 census)", "Golaghat–Nagaon districts, south bank of the <b>Brahmaputra</b>, Karbi Anglong hills to the south. Began as a reserve forest in 1905 (Lady Curzon). 'Big Five': rhino, tiger, elephant, wild water buffalo, swamp deer. Floods every year; animals cross the highway to the hills"],
  ["<b>Gir</b> (Gujarat)", "Sanctuary 1965; NP 1975", "<b>Asiatic lion</b> — the only wild population in the world", "Junagadh district (Sasan Gir). <b>Maldhari</b> herders. Lion census <b>2025: 891 lions</b> (674 in 2020) — many now live <b>outside</b> Gir (Amreli, Bhavnagar coast, Barda WLS). Rivers: Hiran, Shetrunji"],
  ["<b>Sundarbans</b> (West Bengal)", "TR 1973; NP 1984; UNESCO 1987", "<b>Royal Bengal tiger</b> living in <b>mangroves</b>; tigers swim between islands", "World's largest mangrove forest (shared with Bangladesh); named after the <b>sundari</b> tree. Also a biosphere reserve (1989) and India's <b>largest Ramsar site</b> (2019). Estuarine crocodile, river terrapin (Batagur), fishing cat"],
  ["<b>Keibul Lamjao</b> (Manipur)", "NP 1977", "<b>Sangai</b> (brow-antlered deer, 'dancing deer'), state animal of Manipur", "<b>Only floating national park in the world</b> — on <b>phumdis</b> (floating mats of plants and soil) in <b>Loktak Lake</b>. Loktak is a Ramsar site on the <b>Montreux Record</b> (list of threatened wetlands)"],
  ["<b>Kuno</b> (MP)", "WLS 1981; NP 2018", "<b>Cheetah reintroduction</b> — India's first intercontinental big-cat move", "Sheopur district, on the <b>Kuno river</b> (Chambal tributary). 8 cheetahs from <b>Namibia</b> on <b>17 Sept 2022</b>; 12 from <b>South Africa</b> (Feb 2023); 9 from <b>Botswana</b> (28 Feb 2026). Was first chosen for Gir lions (Supreme Court, 2013). See [[ap-projects]]"],
  ["<b>Hemis</b> (Ladakh)", "1981", "<b>Snow leopard</b> ('snow leopard capital of the world')", "<b>Largest NP</b> of India (about 4,400 sq km). Bharal, Tibetan wolf, Eurasian brown bear, argali. Ladakh has about <b>477</b> of India's 718 snow leopards"],
  ["<b>Great Himalayan NP</b> (HP)", "NP 1984 (final notification 1999); UNESCO 2014", "<b>Western tragopan</b> (state bird of HP), musk deer, Himalayan tahr", "Kullu district. Headwaters of the <b>Tirthan, Sainj and Jiwa Nal</b> (Beas tributaries). UNESCO name: 'Great Himalayan National Park Conservation Area'"],
  ["<b>Silent Valley</b> (Kerala)", "NP 1984", "<b>Lion-tailed macaque</b>", "Palakkad district, Nilgiri hills. <b>Kunthipuzha</b> river. Saved by the <b>'Save Silent Valley' movement</b> against a hydro-electric dam (dropped 1983). Part of the Nilgiri Biosphere Reserve. One of the last undisturbed tropical evergreen forests"],
  ["<b>Periyar</b> (Kerala)", "TR 1978; NP 1982", "<b>Elephants</b>, tigers; boat safari", "Thekkady, Idukki. The lake was made by the <b>Mullaperiyar dam</b> (1895) on the Periyar river. Both a tiger reserve and an elephant reserve"],
  ["<b>Bandipur</b> (Karnataka)", "TR 1973", "Tigers, <b>elephants</b>, gaur", "One of the <b>first nine tiger reserves</b>. Joins Nagarhole (Karnataka), Mudumalai (TN) and Wayanad (Kerala) — together they form the largest tiger and elephant landscape of South India (Nilgiri BR). Moyar and Kabini rivers"],
  ["<b>Nagarhole</b> (Karnataka)", "NP 1988; TR 1999", "Elephants, tigers, dhole", "Also called <b>Rajiv Gandhi NP</b>. The <b>Kabini</b> reservoir separates it from Bandipur. Tiger count 141 (2022, 3rd highest reserve)"],
  ["<b>Ranthambore</b> (Rajasthan)", "TR 1973; NP 1980", "Tigers seen in daylight among fort ruins", "Sawai Madhopur. <b>Chambal</b> to the north and <b>Banas</b> to the south. Ranthambore fort (UNESCO, as a Hill Fort of Rajasthan). Famous tigress 'Machli'. Source of tigers for Sariska"],
  ["<b>Kanha</b> (MP)", "NP 1955; TR 1973", "<b>Barasingha</b> (hard-ground swamp deer) saved from near-extinction here", "Mandla–Balaghat. Inspiration for Kipling's <b>The Jungle Book</b>. First TR with an official mascot, <b>'Bhoorsingh the Barasingha'</b>. Sal and bamboo forests, Banjar and Halon rivers (Narmada basin)"],
  ["<b>Bandhavgarh</b> (MP)", "NP 1968; TR 1993", "Very high tiger density", "Umaria district. Ancient Bandhavgarh fort. The famous <b>white tiger 'Mohan'</b> was caught in this Rewa region in 1951"],
  ["<b>Dachigam</b> (J&amp;K)", "Protected 1910; NP 1981", "<b>Hangul</b> (Kashmir stag) — the only surviving population", "Near Srinagar in the Zabarwan range. Hangul is the <b>state animal of J&amp;K</b>; fewer than 300 left. First protected to keep Srinagar's drinking water clean (Dagwan river)"],
  ["<b>Namdapha</b> (Arunachal)", "NP and TR 1983", "<b>Four big cats</b>: tiger, leopard, clouded leopard, snow leopard", "Changlang district, <b>Noa-Dihing</b> river. <b>Hoolock gibbon</b> (India's only ape), red panda, Namdapha flying squirrel. One of the largest NPs (about 1,985 sq km)"],
  ["<b>Manas</b> (Assam)", "TR 1973; UNESCO 1985", "<b>Pygmy hog</b>, <b>golden langur</b>, hispid hare, Bengal florican, wild water buffalo", "On the <b>Manas river</b> at the <b>Bhutan border</b> (joins Royal Manas NP of Bhutan). Tiger reserve, elephant reserve and biosphere reserve together. Was on UNESCO's 'in danger' list 1992–2011"],
  ["<b>Valley of Flowers</b> (Uttarakhand)", "NP 1982; UNESCO 2005", "<b>Alpine flowers</b> (blooms July–Sept)", "Chamoli district, Bhyundar valley, <b>Pushpawati</b> river; near Hemkund Sahib. Made famous by mountaineer <b>Frank Smythe</b> (1931). Added to the Nanda Devi UNESCO site"],
  ["<b>Nanda Devi</b> (Uttarakhand)", "NP 1982; UNESCO 1988", "Snow leopard, Himalayan musk deer, bharal", "Around India's 2nd highest peak (Nanda Devi, 7,816 m). Rishi Ganga gorge. Closed to tourists since 1983. Chipko movement began nearby (Reni village)"],
  ["<b>Similipal</b> (Odisha)", "TR 1973; NP Apr 2025", "<b>Melanistic (black) tigers</b>", "Mayurbhanj. One of the <b>first nine TRs</b>. UNESCO biosphere reserve (2009). Barehipani and Joranda waterfalls. Notified as a national park (845.7 sq km) after 45 years of waiting"],
  ["<b>Bhitarkanika</b> (Odisha)", "NP 1998; Ramsar 2002", "<b>Saltwater (estuarine) crocodiles</b> — largest population in India", "Kendrapara, delta of the <b>Brahmani–Baitarani</b> (and Dhamra). Second-largest mangrove forest of India. Rare white crocodile. Next to <b>Gahirmatha</b> — world's largest nesting beach of <b>olive ridley turtles</b>"],
  ["<b>Desert NP</b> (Rajasthan)", "1980", "<b>Great Indian Bustard (GIB)</b>, chinkara, desert fox", "Jaisalmer–Barmer, Thar desert. One of the largest NPs. <b>Akal Wood Fossil Park</b> (fossils of trees about 180 million years old). GIB breeding centres at Sam and Ramdevra"],
  ["<b>Marine NP, Gulf of Kutch</b> (Gujarat)", "1980 (sanctuary), 1982 (NP)", "<b>Coral reefs</b>, dugong, dolphins", "<b>India's first marine NP</b>. Jamnagar; 42 islands, Pirotan island"],
  ["<b>Mahatma Gandhi Marine NP</b> (A&amp;N)", "1983", "Coral reefs, sea turtles, giant clams", "At <b>Wandoor</b>, South Andaman. Jolly Buoy and Red Skin islands"],
  ["<b>Dudhwa</b> (UP)", "NP 1977; TR 1987", "<b>Barasingha</b> (swamp deer), rhino (brought back 1984), Bengal florican", "Lakhimpur Kheri, <b>terai</b> grasslands on the Nepal border; Sharda/Suheli rivers. Linked to conservationist <b>Billy Arjan Singh</b>"],
  ["<b>Sariska</b> (Rajasthan)", "TR 1978; NP 1982", "Tigers <b>relocated</b> here", "Alwar, Aravalli hills. All tigers were lost to poaching by 2004–05; tigers flown in from Ranthambore in <b>2008</b> — India's first tiger relocation. Kankwari fort"],
  ["<b>Keoladeo Ghana</b> (Rajasthan)", "NP 1982; Ramsar 1981; UNESCO 1985", "<b>Birds</b> — over 350 species", "Bharatpur. <b>Man-made</b> wetland (Maharaja Suraj Mal, 18th century; later a duck-shooting reserve). Wintering home of the <b>Siberian crane</b> (last seen 2002). On the Montreux Record. Linked to ornithologist <b>Salim Ali</b>"],
  ["<b>Eravikulam</b> (Kerala)", "NP 1978", "<b>Nilgiri tahr</b> (mountain goat; TN state animal)", "Munnar. Contains <b>Anamudi</b> (2,695 m) — highest peak of South India. Neelakurinji bloom every 12 years"],
  ["<b>Mudumalai</b> (TN)", "NP 1990; TR 2007", "Elephants", "Nilgiris; Theppakadu elephant camp, home of the Oscar-winning documentary <i>The Elephant Whisperers</i> (2023)"])
+ trap("<b>Kanha vs Dudhwa barasingha:</b> Kanha has the <b>hard-ground</b> barasingha (MP's state animal); Dudhwa and Kaziranga have the "
       "<b>wetland</b> swamp deer. Both are 'barasingha' — if the question says MP, answer Kanha; if UP, Dudhwa.")
+ trap("<b>Cheetah is in Kuno (MP), not Gir.</b> Kuno was first prepared for lions, but lions were never moved; cheetahs came instead (2022). "
       "Gir has lions; Kuno has cheetahs.")
+ key("Corbett — first NP, Project Tiger launched (1973). Kaziranga — rhino. Gir — Asiatic lion (891 in 2025). Sundarbans — mangrove tiger. "
      "Keibul Lamjao — floating, sangai, Loktak. Kuno — cheetahs (Namibia 2022, South Africa 2023, Botswana 2026). Hemis — snow leopard, largest. "
      "Dachigam — hangul. Silent Valley — lion-tailed macaque. Bhitarkanika — saltwater crocodile. Desert NP — Great Indian Bustard.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-quick", "Quick Tables — Animal → Park, River → Park, State Animals", (
plain("Many questions are just 'match the animal with the park' or 'which park lies on the bank of river X'. These tables let you "
      "revise all of them in ten minutes. Go both ways: animal → park and park → animal.")
+ h("Animal → where it is protected")
+ table(["Animal / plant", "Park(s) / place", "State"],
  ["<b>One-horned rhinoceros</b>", "<b>Kaziranga</b>; also Orang, Pobitora WLS (highest rhino density), Manas; Jaldapara, Gorumara; Dudhwa", "Assam; West Bengal; UP"],
  ["<b>Asiatic lion</b>", "<b>Gir</b> (and Barda WLS, Girnar WLS)", "Gujarat"],
  ["<b>Cheetah</b>", "<b>Kuno</b> NP; <b>Gandhi Sagar</b> WLS (second site, 2025)", "Madhya Pradesh"],
  ["<b>Snow leopard</b>", "<b>Hemis</b>; Pin Valley; Gangotri; Govind; Kishtwar; Nanda Devi; Khangchendzonga", "Ladakh; HP; Uttarakhand; J&amp;K; Sikkim"],
  ["<b>Hangul</b> (Kashmir stag)", "<b>Dachigam</b>", "Jammu &amp; Kashmir"],
  ["<b>Sangai</b> (brow-antlered deer)", "<b>Keibul Lamjao</b>", "Manipur"],
  ["<b>Barasingha</b> (swamp deer)", "<b>Kanha</b> (hard-ground); Dudhwa, Kaziranga (wetland)", "MP; UP; Assam"],
  ["<b>Great Indian Bustard</b>", "<b>Desert NP</b>; also Ghatigaon (MP), Nannaj (Maharashtra) sanctuaries", "Rajasthan (main)"],
  ["<b>Lion-tailed macaque</b>", "<b>Silent Valley</b>; also Kalakad-Mundanthurai, Anamalai", "Kerala; TN"],
  ["<b>Nilgiri tahr</b>", "<b>Eravikulam</b>; Mukurthi", "Kerala; TN"],
  ["<b>Wild ass</b> (Indian wild ass, <i>khur</i>)", "<b>Wild Ass Sanctuary, Little Rann of Kutch</b>", "Gujarat"],
  ["<b>Blackbuck</b>", "<b>Velavadar</b>; Guindy; Tal Chhapar WLS (Rajasthan)", "Gujarat; TN; Rajasthan"],
  ["<b>Saltwater crocodile</b>", "<b>Bhitarkanika</b>; Sundarbans; Andamans", "Odisha; WB"],
  ["<b>Gharial</b>", "<b>National Chambal Sanctuary</b> (largest population); Katarniaghat (UP); Satkosia (Odisha)", "MP–Rajasthan–UP"],
  ["<b>Olive ridley turtle</b>", "<b>Gahirmatha</b> (Bhitarkanika coast); Rushikulya; Devi river mouth", "Odisha"],
  ["<b>Gangetic river dolphin</b>", "<b>Vikramshila Gangetic Dolphin Sanctuary</b> (Bhagalpur) — the only one for dolphins", "Bihar"],
  ["<b>Pygmy hog</b>, <b>golden langur</b>", "<b>Manas</b> (golden langur also in Raimona, Chakrashila WLS)", "Assam"],
  ["<b>Hoolock gibbon</b> (only ape of India)", "<b>Namdapha</b>; Hollongapar Gibbon WLS (Assam); Ntangki", "Arunachal; Assam; Nagaland"],
  ["<b>Red panda</b>", "<b>Khangchendzonga</b>; Singalila; Neora Valley; Namdapha", "Sikkim; WB; Arunachal"],
  ["<b>Wild water buffalo</b>", "<b>Indravati</b>, Udanti-Sitanadi; Kaziranga; Manas", "Chhattisgarh; Assam"],
  ["<b>Dugong</b> (sea cow)", "<b>Gulf of Mannar</b>; Palk Bay; Gulf of Kutch; Andamans", "TN; Gujarat; A&amp;N"],
  ["<b>Black / melanistic tiger</b>", "<b>Similipal</b>", "Odisha"],
  ["<b>White tiger</b> (origin)", "<b>Rewa / Bandhavgarh</b> region; 'White Tiger Safari' at Mukundpur", "MP"],
  ["<b>Four big cats</b> together", "<b>Namdapha</b>", "Arunachal"],
  ["Western tragopan", "<b>Great Himalayan NP</b>", "HP"],
  ["Wild citrus (<i>Citrus indica</i>)", "<b>Nokrek</b>", "Meghalaya"],
  ["Shirui lily", "Sirohi NP (Shirui hills)", "Manipur"],
  ["Coral reefs", "Gulf of Kutch; Gulf of Mannar; Mahatma Gandhi Marine NP; Lakshadweep", "Gujarat; TN; A&amp;N"],
  ["Flamingos", "Flamingo City (Great Rann of Kutch); Nalsarovar; Thane Creek; Pulicat", "Gujarat; Maharashtra; AP–TN"])
+ trap("<b>Wild ass</b> is in the <b>Little Rann</b> of Kutch, not in Gir and not in the Thar Desert NP. <b>Gharial</b> (fish-eating, thin snout) "
       "is in the Chambal; the <b>saltwater crocodile</b> is in Bhitarkanika; the <b>mugger</b> (marsh crocodile) is widespread.")
+ h("River → park (which park lies on which river)")
+ table(["River", "Park / reserve on or near it", "State"],
  ["<b>Ramganga</b>", "<b>Jim Corbett</b>", "Uttarakhand"],
  ["<b>Brahmaputra</b>", "<b>Kaziranga</b> (south bank), <b>Orang</b> (north bank), Dibru-Saikhowa", "Assam"],
  ["<b>Manas</b>", "<b>Manas</b>", "Assam (Bhutan border)"],
  ["Jia Bhoreli (Kameng)", "<b>Nameri</b>", "Assam"],
  ["Noa-Dihing", "<b>Namdapha</b>", "Arunachal"],
  ["<b>Chambal</b> and <b>Banas</b>", "<b>Ranthambore</b>; Chambal also: National Chambal Sanctuary (gharial)", "Rajasthan; MP; UP"],
  ["<b>Ken</b>", "<b>Panna</b>", "MP"],
  ["<b>Kuno</b>", "<b>Kuno</b>", "MP"],
  ["Banjar and Halon", "<b>Kanha</b>", "MP"],
  ["<b>Pench</b>", "<b>Pench</b>", "MP / Maharashtra"],
  ["Denwa", "<b>Satpura</b>", "MP"],
  ["<b>Indravati</b>", "<b>Indravati</b>", "Chhattisgarh"],
  ["<b>Periyar</b>", "<b>Periyar</b>", "Kerala"],
  ["<b>Kunthipuzha</b>", "<b>Silent Valley</b>", "Kerala"],
  ["<b>Kabini</b>", "<b>Nagarhole</b>, Bandipur", "Karnataka"],
  ["Moyar", "<b>Mudumalai</b>, Bandipur", "TN / Karnataka"],
  ["Tunga, Bhadra, Netravati (rise here)", "<b>Kudremukh</b>", "Karnataka"],
  ["<b>Godavari</b>", "<b>Papikonda</b>; Coringa WLS (delta mangroves)", "AP"],
  ["<b>Brahmani–Baitarani</b>", "<b>Bhitarkanika</b>", "Odisha"],
  ["<b>Mahanadi</b>", "Satkosia gorge (TR)", "Odisha"],
  ["<b>Gandak</b>", "<b>Valmiki</b>", "Bihar"],
  ["<b>Ganga</b>", "<b>Rajaji</b>; Vikramshila (dolphins, Bihar); Sundarbans delta", "Uttarakhand; Bihar; WB"],
  ["Sharda / Suheli", "<b>Dudhwa</b>", "UP"],
  ["<b>Torsa</b>", "<b>Jaldapara</b>", "WB"],
  ["Murti, Jaldhaka", "<b>Gorumara</b>", "WB"],
  ["<b>Bhagirathi</b>", "<b>Gangotri</b>", "Uttarakhand"],
  ["Pushpawati", "<b>Valley of Flowers</b>", "Uttarakhand"],
  ["Tons / Supin", "<b>Govind</b>", "Uttarakhand"],
  ["Tirthan, Sainj (Beas tributaries)", "<b>Great Himalayan</b>", "HP"],
  ["<b>Indus</b>", "<b>Hemis</b> (west bank)", "Ladakh"],
  ["Dagwan", "<b>Dachigam</b>", "J&amp;K"],
  ["Yamuna", "<b>Kalesar</b>", "Haryana"],
  ["(lake) <b>Loktak</b>", "<b>Keibul Lamjao</b>", "Manipur"])
+ h("State animals (often asked)")
+ table(["State / UT", "State animal", "State / UT", "State animal"],
  ["Assam", "One-horned rhino", "Gujarat", "Asiatic lion"],
  ["Madhya Pradesh", "<b>Barasingha</b>", "Uttar Pradesh", "Barasingha (swamp deer)"],
  ["Jammu &amp; Kashmir", "<b>Hangul</b>", "Ladakh, Himachal Pradesh", "<b>Snow leopard</b>"],
  ["Manipur", "<b>Sangai</b>", "Sikkim", "<b>Red panda</b>"],
  ["Tamil Nadu", "<b>Nilgiri tahr</b>", "Kerala, Karnataka, Jharkhand", "Indian elephant"],
  ["West Bengal", "<b>Fishing cat</b>", "Chhattisgarh", "Wild water buffalo"],
  ["Uttarakhand", "Alpine musk deer", "Maharashtra", "Indian giant squirrel"],
  ["Rajasthan", "Camel (domestic) and chinkara (wild)", "Punjab, Haryana, Andhra Pradesh", "Blackbuck"],
  ["Arunachal, Nagaland", "Mithun (gayal)", "Meghalaya", "Clouded leopard"],
  ["Bihar, Goa", "Gaur (Indian bison)", "Odisha", "Sambar"],
  ["Mizoram", "Serow", "Tripura", "Phayre's langur"],
  ["Telangana", "Spotted deer (chital)", "—", "—"])
+ key("Ramganga → Corbett. Ken → Panna. Chambal + Banas → Ranthambore. Kunthipuzha → Silent Valley. Kabini → Nagarhole. Gandak → Valmiki. "
      "Torsa → Jaldapara. Brahmaputra → Kaziranga. Loktak → Keibul Lamjao. Indus → Hemis.")
+ key("Wild ass → Little Rann of Kutch. Gharial → Chambal. Dolphin sanctuary → Vikramshila (Bihar). Olive ridley → Gahirmatha. "
      "Four big cats → Namdapha. Black tigers → Similipal. Pygmy hog + golden langur → Manas. State animals: J&amp;K hangul, MP barasingha, "
      "Manipur sangai, Sikkim red panda, TN Nilgiri tahr, WB fishing cat.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-tiger", "Tiger Reserves and Project Tiger", (
plain("A <b>tiger reserve</b> is a tiger-rich area with a strictly protected <b>core</b> (also called 'critical tiger habitat') and a "
      "<b>buffer</b> around it where people can live and work. The idea: if you save the tiger, which is at the top of the food chain, "
      "you save the whole forest under it. India holds about <b>75% of the world's wild tigers</b>.")
+ h("Project Tiger — the timeline")
+ table(["Year", "Event"],
  ["1972", "Wildlife (Protection) Act passed; first all-India tiger count showed only about 1,800 tigers"],
  ["<b>1 April 1973</b>", "<b>Project Tiger</b> launched at <b>Jim Corbett</b> with <b>9 tiger reserves</b>. First director: <b>Kailash Sankhala</b>. The tiger replaced the lion as the <b>national animal</b> the same year"],
  ["1994", "<b>Global Tiger Forum</b> set up (HQ New Delhi)"],
  ["2005", "Sariska found to have lost all its tigers → Tiger Task Force"],
  ["<b>2006</b>", "Wildlife Act amended: <b>National Tiger Conservation Authority (NTCA)</b> created (statutory body, chaired by the Union Environment Minister); tiger reserves get legal status (Sec 38V)"],
  ["2010", "<b>St Petersburg Tiger Summit</b>: 13 tiger-range countries pledge to double tigers by 2022 (<b>TX2</b>); <b>29 July</b> made <b>International Tiger Day</b>"],
  ["2018", "India doubled its tiger numbers four years before the 2022 target"],
  ["<b>2023</b>", "<b>50 years</b> of Project Tiger, celebrated at Mysuru; <b>International Big Cat Alliance (IBCA)</b> launched (HQ India) for 7 big cats: tiger, lion, leopard, snow leopard, cheetah, jaguar, puma. Project Tiger and Project Elephant merged into one division of the Ministry"])
+ h("The first nine tiger reserves (1973)")
+ p("<b>Corbett</b> (Uttarakhand, then UP), <b>Manas</b> (Assam), <b>Palamau</b> (Jharkhand, then Bihar), <b>Similipal</b> (Odisha), "
    "<b>Sundarbans</b> (WB), <b>Ranthambore</b> (Rajasthan), <b>Kanha</b> (MP), <b>Melghat</b> (Maharashtra), <b>Bandipur</b> (Karnataka).")
+ key("Memory line for the first nine: <b>'Corbett's Man Plays Sitar; Sundar Ranthambore Kanha Melts Bandipur'</b> — Corbett, Manas, Palamau, "
      "Similipal, Sundarbans, Ranthambore, Kanha, Melghat, Bandipur.")
+ h("How many now? (as of Nov 2026)")
+ ul("<b>58 tiger reserves</b>. The latest is <b>Madhav</b> (Shivpuri, MP) — <b>58th</b>, March 2025. No 59th reserve had been notified by Nov 2026.",
     "Recent additions: <b>Ramgarh Vishdhari</b> (Rajasthan, 2022), <b>Ranipur</b> (UP, 2022), <b>Veerangana Durgavati</b> (MP, 2023), "
     "<b>Dholpur–Karauli</b> (Rajasthan, 2023), <b>Guru Ghasidas–Tamor Pingla</b> (Chhattisgarh, <b>56th</b>, Nov 2024), "
     "<b>Ratapani</b> (near Bhopal, MP, <b>57th</b>, Dec 2024), <b>Madhav</b> (MP, <b>58th</b>, Mar 2025).",
     "<b>Largest</b> tiger reserve: <b>Nagarjunsagar–Srisailam</b> (Andhra Pradesh; Nallamala hills, Krishna river). Manas and Guru Ghasidas–Tamor Pingla (about 2,829 sq km, 3rd largest) are among the next. <b>Smallest</b>: <b>Bor</b> (Maharashtra).",
     "State with the most tiger reserves: <b>Madhya Pradesh — 9</b>.")
+ h("Tiger reserves state by state (58)")
+ table(["State", "No.", "Tiger reserves"],
  ["<b>Madhya Pradesh</b>", "<b>9</b>", "Kanha, Pench, Bandhavgarh, Panna, Satpura, Sanjay-Dubri, Veerangana Durgavati (Nauradehi), Ratapani, Madhav"],
  ["Maharashtra", "6", "Melghat, Tadoba-Andhari, Pench, Sahyadri, Nawegaon-Nagzira, Bor"],
  ["Rajasthan", "5", "Ranthambore, Sariska, Mukundra Hills, Ramgarh Vishdhari, Dholpur–Karauli"],
  ["Karnataka", "5", "Bandipur, Nagarhole, Bhadra, Dandeli-Anshi (Kali), Biligiri Ranganatha Temple (BRT)"],
  ["Tamil Nadu", "5", "Kalakad-Mundanthurai, Anamalai, Mudumalai, Sathyamangalam, Srivilliputhur-Megamalai"],
  ["Assam", "4", "Manas, Nameri, Kaziranga, Orang"],
  ["Chhattisgarh", "4", "Indravati, Udanti-Sitanadi, Achanakmar, Guru Ghasidas–Tamor Pingla"],
  ["Uttar Pradesh", "4", "Dudhwa, Pilibhit, Amangarh (buffer of Corbett), Ranipur"],
  ["Arunachal Pradesh", "3", "Namdapha, Pakke (Pakhui), Kamlang"],
  ["Kerala", "2", "Periyar, Parambikulam"],
  ["Odisha", "2", "Similipal, Satkosia"],
  ["Uttarakhand", "2", "Corbett, Rajaji"],
  ["Telangana", "2", "Kawal, Amrabad"],
  ["West Bengal", "2", "Sundarbans, Buxa"],
  ["Andhra Pradesh", "1", "Nagarjunsagar–Srisailam"],
  ["Bihar", "1", "Valmiki"],
  ["Jharkhand", "1", "Palamau"],
  ["Mizoram", "1", "Dampa"])
+ h("Tiger census (All India Tiger Estimation)")
+ plain("Done every <b>4 years</b> by the <b>NTCA</b> with the <b>Wildlife Institute of India</b>, using camera traps, pugmark/scat surveys and "
        "a mobile app called <b>M-STrIPES</b>. Cycles so far: 2006, 2010, 2014, 2018, 2022, and now 2026.")
+ table(["Year", "Tigers (estimate)", "Note"],
  ["2006", "1,411", "First scientific (camera-trap) cycle"],
  ["2010", "1,706", ""],
  ["2014", "2,226", ""],
  ["2018", "2,967", "Guinness record for the largest camera-trap survey"],
  ["<b>2022</b>", "<b>3,167 minimum</b> (released 9 April 2023 at Mysuru); fuller estimate <b>3,682</b> (range 3,167–3,925)", "About <b>75%</b> of the world's wild tigers; growth about 6% a year"])
+ table(["Rank (2022)", "State", "Tigers"],
  ["1", "<b>Madhya Pradesh</b> ('Tiger State')", "<b>785</b>"],
  ["2", "<b>Karnataka</b>", "563"],
  ["3", "<b>Uttarakhand</b>", "560"],
  ["4", "Maharashtra", "444"])
+ ul("Reserve with the most tigers (2022): <b>Corbett (260)</b>, then <b>Bandipur (150)</b> and <b>Nagarhole (141)</b>.",
     "Landscape with the most tigers: <b>Western Ghats</b> and <b>Central India–Eastern Ghats</b> (Central India is the largest).",
     "<b>Next census (6th cycle, 2026):</b> field work ran from January 2026 (sign surveys, then 40–60 days of camera-trapping). "
     "<b>Results had not been released by Nov 2026</b>; the final report is expected in 2027. Until then, '2022' numbers are the official ones.")
+ trap("<b>3,167 vs 3,682:</b> 3,167 is the <b>minimum</b> (camera-trapped tigers) announced by the PM in April 2023; 3,682 is the <b>average "
       "estimate</b> released in July 2023. Both refer to the <b>2022</b> census. If an option says '3,682 (2022)', it is also correct.")
+ trap("The tiger was made the national animal in <b>1973</b>; before that it was the <b>lion</b>. <b>International Tiger Day = 29 July</b> "
       "(not to be confused with World Wildlife Day, 3 March).")
+ key("Project Tiger <b>1 April 1973</b>, Corbett, 9 reserves. NTCA <b>2006</b>. Tiger reserves now <b>58</b> (58th = Madhav, MP, Mar 2025; 57th = Ratapani; "
      "56th = Guru Ghasidas–Tamor Pingla). Largest = <b>Nagarjunsagar–Srisailam</b>. MP has most reserves (9) and most tigers (785). "
      "2022 census: <b>3,167 minimum / 3,682 average</b>, ~75% of world; Corbett has most tigers (260). 2026 census results pending.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-projects", "Species Projects — Elephant, Cheetah, Snow Leopard, Crocodile and More", (
plain("After Project Tiger worked, the government started similar programmes for other animals. Questions ask the <b>year</b>, "
      "<b>where</b> it started, and the <b>latest count</b>.")
+ h("All projects at a glance")
+ table(["Project", "Year", "Key facts"],
  ["<b>Project Tiger</b>", "<b>1973</b>", "Corbett; 9 reserves → 58 now. See [[ap-tiger]]"],
  ["<b>Crocodile Conservation Project</b>", "<b>1975</b>", "Started in <b>Odisha</b> with UNDP/FAO help; captive breeding and release of <b>gharial</b> (Satkosia), <b>saltwater crocodile</b> (Bhitarkanika, Dangmal) and mugger. Hyderabad's Nehru Zoological Park and the Madras Crocodile Bank helped"],
  ["Project Hangul", "1970", "J&amp;K government with IUCN and WWF, for the Kashmir stag in Dachigam"],
  ["<b>Project Elephant</b>", "<b>1992</b>", "Centrally sponsored. Protects elephants, their habitat and <b>corridors</b>; reduces human–elephant conflict"],
  ["Indian Rhino Vision 2020", "2005", "Assam: aimed at 3,000 rhinos in 7 protected areas by moving rhinos to Manas, etc. National Rhino Conservation Strategy, 2019"],
  ["<b>Project Snow Leopard</b>", "<b>2009</b>", "Covers the high Himalaya of 5 states/UTs. Supported by <b>SECURE Himalaya</b> (UNDP–GEF, 2017)"],
  ["<b>Great Indian Bustard</b> programme", "2013 (Rajasthan's Project GIB); central programme 2016", "Breeding centres at <b>Sam and Ramdevra</b> (Jaisalmer); Supreme Court orders on burying power lines"],
  ["<b>Project Dolphin</b>", "Announced <b>15 Aug 2020</b>", "For river and ocean dolphins. First river dolphin count released March 2025"],
  ["<b>Project Lion</b>", "Announced 15 Aug 2020", "Long-term plan for Asiatic lions in the Greater Gir landscape"],
  ["<b>Project Cheetah</b>", "<b>17 Sept 2022</b>", "First intercontinental transfer of a large wild carnivore. Kuno NP"],
  ["Vulture Action Plan", "2006 and 2020–25", "Ban on the veterinary painkiller <b>diclofenac</b> (2006), which killed vultures; first breeding centre at <b>Pinjore</b> (Haryana, 2001)"])
+ h("Project Elephant (1992)")
+ ul("<b>33 elephant reserves</b> in 14 states (as of Nov 2026). First: <b>Singhbhum</b> (Jharkhand, 2001). Latest (33rd): <b>Terai Elephant Reserve</b> (UP, 2022).",
     "About <b>150 elephant corridors</b> have been mapped (a <b>corridor</b> is a strip of land that lets elephants move between two forests).",
     "<b>Elephant census 2025</b> — the first <b>DNA-based</b> count (Synchronous All India Elephant Estimation 2021–25, released Oct 2025 by WII): "
     "<b>22,446</b> wild elephants (range 18,255–26,645). The 2017 count was 27,312, but scientists say the new method is not directly comparable.",
     "State with most elephants: <b>Karnataka (6,013)</b>, then Assam (4,159), Tamil Nadu (3,136), Kerala (2,785), Uttarakhand (1,792).",
     "The elephant was declared India's <b>National Heritage Animal</b> in <b>2010</b>. <b>World Elephant Day = 12 August</b>. "
     "Awareness campaign: <b>Gaj Yatra</b> (2017). MIKE programme (CITES) monitors illegal killing.")
+ h("Project Cheetah (2022)")
+ plain("The cheetah was declared <b>extinct in India in 1952</b> — the only large mammal India lost after Independence. The last three were "
        "reportedly shot in 1947 in Koriya (now Chhattisgarh). Project Cheetah brings African cheetahs back.")
+ table(["Date", "What happened"],
  ["<b>17 Sept 2022</b>", "<b>8 cheetahs from Namibia</b> released in <b>Kuno NP</b> (MP)"],
  ["Feb 2023", "<b>12 cheetahs from South Africa</b> brought to Kuno"],
  ["March 2023", "First cubs born on Indian soil (to the Namibian female 'Siyaya/Jwala')"],
  ["April 2025", "<b>Gandhi Sagar Wildlife Sanctuary</b> (Mandsaur–Neemuch, MP) becomes the <b>second cheetah site</b>"],
  ["<b>28 Feb 2026</b>", "<b>9 cheetahs from Botswana</b> (6 female, 3 male) brought to Kuno"],
  ["Sept 2026 (4-year review)", "<b>52 cheetahs</b> in India — <b>32 born in India</b>; 49 in Kuno, 3 in Gandhi Sagar. Later state reports gave 56–57 after new births"])
+ trap("Cheetahs came from <b>Namibia (2022), South Africa (2023) and Botswana (2026)</b> — not from Kenya or Iran. The Asiatic cheetah now "
       "survives only in <b>Iran</b>; India uses the <b>African</b> cheetah.")
+ h("Big-cat and other counts")
+ table(["Animal", "Latest count", "Top state / place"],
  ["Tiger", "3,682 (2022)", "MP 785 — see [[ap-tiger]]"],
  ["<b>Leopard</b>", "<b>13,874</b> (2022; released Feb 2024)", "<b>Madhya Pradesh</b> (3,907), then Maharashtra, Karnataka, Tamil Nadu"],
  ["<b>Snow leopard</b>", "<b>718</b> — first-ever national count, <b>SPAI</b> (2019–23; released Jan 2024)", "<b>Ladakh 477</b>, Uttarakhand 124, HP 51, Arunachal 36, Sikkim 21, J&amp;K 9. India has about 10–15% of the world's snow leopards"],
  ["<b>Asiatic lion</b>", "<b>891</b> (May 2025, 16th census)", "All in Gujarat (11 districts); 674 in 2020. Counted every 5 years"],
  ["<b>Elephant</b>", "<b>22,446</b> (2025, DNA-based)", "Karnataka 6,013"],
  ["<b>One-horned rhino</b>", "Kaziranga <b>2,613</b> (2022)", "Assam"],
  ["<b>River dolphin</b>", "<b>6,327</b> — first count (released 3 Mar 2025)", "<b>UP 2,397</b>, Bihar 2,220, WB 815, Assam 635. Indus dolphin (Punjab, Beas) only 3"],
  ["<b>Cheetah</b>", "52 (Sept 2026 review)", "Kuno, Gandhi Sagar"],
  ["<b>Great Indian Bustard</b>", "Fewer than about 150 in the wild", "Mostly Rajasthan (Thar)"],
  ["Hangul", "Under 300", "Dachigam"])
+ h("Great Indian Bustard (GIB) — why it is asked")
+ ul("A large, heavy ground bird of dry grasslands; <b>state bird of Rajasthan</b>. IUCN status: <b>Critically Endangered</b>.",
     "Main threat: <b>collisions with overhead power lines</b> (it cannot see wires ahead well and is too heavy to turn quickly), plus loss of grassland.",
     "Strongholds: <b>Desert NP</b> (Rajasthan); small numbers in Gujarat (Kutch), Maharashtra, Karnataka, Andhra Pradesh.",
     "It was nearly chosen as India's national bird (Salim Ali supported it) — the peacock was chosen in 1963.",
     "Mascot 'Gibi' of the UN migratory species meeting (CMS COP13, Gandhinagar, 2020) was a GIB.")
+ h("Crocodiles of India — three kinds")
+ table(["Crocodile", "Habitat", "Where protected", "IUCN"],
  ["<b>Gharial</b>", "Fast, clear rivers; eats fish (thin snout)", "<b>National Chambal Sanctuary</b> (MP–Rajasthan–UP), Katarniaghat, Son, Satkosia", "<b>Critically Endangered</b>"],
  ["<b>Saltwater / estuarine</b>", "Mangroves and river mouths; largest living reptile", "<b>Bhitarkanika</b>, Sundarbans, Andamans", "Least Concern (globally)"],
  ["<b>Mugger</b> (marsh)", "Lakes, rivers, reservoirs everywhere", "Widespread; Gir, Ranthambore, Vadodara's Vishwamitri", "Vulnerable"])
+ key("Project Elephant <b>1992</b>; <b>33</b> elephant reserves; first = Singhbhum (Jharkhand); elephant census 2025 = <b>22,446</b> (first DNA-based), "
      "Karnataka highest. Snow leopard: Project 2009; SPAI count <b>718</b>, Ladakh 477. Crocodile Project <b>1975</b>, Odisha. "
      "Leopards <b>13,874</b> (MP highest). Lions <b>891</b> (2025). River dolphins <b>6,327</b> (UP highest).")
+ key("Project Cheetah: <b>17 Sept 2022</b>, <b>Kuno</b>, 8 from <b>Namibia</b>; 12 from South Africa (2023); 9 from <b>Botswana</b> (Feb 2026); "
      "second site <b>Gandhi Sagar WLS</b> (2025); cheetah extinct in India in <b>1952</b>. Elephant = National Heritage Animal (2010). "
      "Project Elephant <b>1992</b>, 33 reserves. GIB — Critically Endangered, power lines, Desert NP.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-bio", "Biosphere Reserves", (
plain("A <b>biosphere reserve</b> is a very large area where the aim is to protect nature <b>and</b> let local people live sustainably. "
      "It is not a category in the Wildlife Act; the Central Government declares it under a scheme (started 1986). The best ones are "
      "added to UNESCO's <b>World Network of Biosphere Reserves</b> under the <b>Man and Biosphere (MAB) Programme</b> (started 1971).",
      analogy="Picture a fried egg: the yolk is the core (no disturbance), the white around it is the buffer (research, tourism), and the "
              "plate around the egg is the transition zone (villages, farms).")
+ h("Three zones")
+ table(["Zone", "What is allowed"],
  ["<b>Core</b>", "Strictly protected; usually a national park or sanctuary. Only monitoring and limited research"],
  ["<b>Buffer</b>", "Surrounds the core. Research, education, eco-tourism"],
  ["<b>Transition</b>", "Outermost. Villages, farming, settlements — sustainable use with local people"])
+ h("All 18 biosphere reserves of India")
+ table(["#", "Biosphere reserve", "State(s)", "Year", "UNESCO (MAB) list?"],
  ["1", "<b>Nilgiri</b> — <b>the first</b>", "Tamil Nadu, Kerala, Karnataka", "<b>1986</b>", "Yes (<b>2000</b> — India's first in MAB)"],
  ["2", "<b>Nanda Devi</b>", "Uttarakhand", "1988", "Yes (2004)"],
  ["3", "<b>Nokrek</b>", "Meghalaya", "1988", "Yes (2009)"],
  ["4", "<b>Great Nicobar</b>", "Andaman &amp; Nicobar", "1989", "Yes (2013)"],
  ["5", "<b>Gulf of Mannar</b>", "Tamil Nadu", "1989", "Yes (2001)"],
  ["6", "Manas", "Assam", "1989", "No"],
  ["7", "<b>Sundarban</b>", "West Bengal", "1989", "Yes (2001)"],
  ["8", "<b>Similipal</b>", "Odisha", "1994", "Yes (2009)"],
  ["9", "Dibru-Saikhowa", "Assam", "1997", "No"],
  ["10", "Dehang-Dibang", "Arunachal Pradesh", "1998", "No"],
  ["11", "<b>Pachmarhi</b>", "Madhya Pradesh", "1999", "Yes (2009)"],
  ["12", "<b>Khangchendzonga</b>", "Sikkim", "2000", "Yes (2018)"],
  ["13", "<b>Agasthyamalai</b>", "Kerala, Tamil Nadu", "2001", "Yes (2016)"],
  ["14", "<b>Achanakmar–Amarkantak</b>", "Madhya Pradesh, Chhattisgarh", "2005", "Yes (2012)"],
  ["15", "<b>Kachchh</b> — <b>the largest</b>", "Gujarat", "2008", "No"],
  ["16", "<b>Cold Desert</b>", "Himachal Pradesh (Spiti, Pin Valley, Chandratal)", "2009", "Yes (<b>Sept 2025</b> — the 13th)"],
  ["17", "Seshachalam Hills", "Andhra Pradesh", "2010", "No"],
  ["18", "<b>Panna</b>", "Madhya Pradesh", "2011", "Yes (2020)"])
+ ul("<b>18</b> biosphere reserves; <b>13</b> are in UNESCO's network (as of Nov 2026). The 5 <b>not</b> in UNESCO's list: <b>Manas, Dibru-Saikhowa, "
     "Dehang-Dibang, Kachchh, Seshachalam</b>.",
     "<b>First</b> biosphere reserve: <b>Nilgiri</b> (1986). <b>Latest</b> to be notified: <b>Panna</b> (2011). <b>Latest UNESCO addition</b>: <b>Cold Desert</b> (Sept 2025, 13th).",
     "<b>Largest</b>: <b>Kachchh</b> (about 12,454 sq km), then <b>Gulf of Mannar</b> (about 10,500 sq km). <b>Smallest</b>: <b>Dibru-Saikhowa</b> (about 765 sq km).",
     "States with most biosphere reserves: <b>Madhya Pradesh</b> (Pachmarhi, Panna, and Achanakmar–Amarkantak shared) and <b>Tamil Nadu</b> (Nilgiri, Gulf of Mannar, Agasthyamalai — two shared).",
     "Nilgiri BR is spread over <b>three states</b> and contains Mudumalai, Bandipur, Nagarhole, Wayanad, Silent Valley, Mukurthi.",
     "<b>International Day for Biosphere Reserves: 3 November</b> (UNESCO, from 2022).")
+ trap("<b>Largest biosphere reserve = Kachchh</b> (Gujarat), but Kachchh is <b>not</b> in UNESCO's list. The largest <b>UNESCO-listed</b> one in "
       "India is the <b>Gulf of Mannar</b>. Older books (before 2025) say '12 in UNESCO' — the correct number now is <b>13</b>.")
+ trap("Do not mix: <b>Nilgiri</b> = first biosphere reserve (1986). <b>Corbett</b> = first national park (1936). <b>Chilika and Keoladeo</b> = first Ramsar sites (1981).")
+ key("18 biosphere reserves; 13 in UNESCO MAB; first = <b>Nilgiri (1986)</b>; largest = <b>Kachchh</b>; latest UNESCO entry = <b>Cold Desert, HP (Sept 2025)</b>; "
      "latest notified = <b>Panna (2011)</b>; not in UNESCO = Manas, Dibru-Saikhowa, Dehang-Dibang, Kachchh, Seshachalam. MAB programme started 1971.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-ramsar", "Ramsar Wetlands and UNESCO Natural Heritage Sites", (
plain("A <b>wetland</b> is land covered by shallow water for at least part of the year — lakes, marshes, mangroves, lagoons, reservoirs. "
      "The <b>Ramsar Convention</b> is an international treaty to protect wetlands. A wetland on its list is called a <b>Ramsar site</b> "
      "('wetland of international importance').")
+ h("The Ramsar Convention")
+ ul("Signed on <b>2 February 1971</b> at <b>Ramsar, Iran</b>; in force 1975. <b>2 February = World Wetlands Day</b>.",
     "India joined on <b>1 February 1982</b>. India's first Ramsar sites: <b>Chilika Lake</b> (Odisha) and <b>Keoladeo NP</b> (Rajasthan), both designated in <b>1981</b>.",
     "<b>Montreux Record</b> — a list of Ramsar sites in danger. Indian sites on it: <b>Keoladeo</b> (1990) and <b>Loktak</b> (1993). "
     "<b>Chilika</b> was put on it in 1993 and <b>removed in 2002</b> after restoration — the first Asian site to be removed.",
     "<b>Wetland City accreditation</b> (Ramsar): <b>Indore</b> (MP) and <b>Udaipur</b> (Rajasthan) became India's first accredited Wetland Cities (Jan 2025).",
     "In India, wetlands are governed by the <b>Wetlands (Conservation and Management) Rules, 2017</b>; the <b>Amrit Dharohar</b> scheme (2023) promotes Ramsar sites.")
+ h("How many Ramsar sites? (as of Nov 2026)")
+ table(["When", "Total", "Milestone"],
  ["1981–2013", "26", "Slow growth for 30 years"],
  ["Aug 2022", "75", "75 sites for 75 years of Independence"],
  ["Early 2026 (World Wetlands Day)", "98", "Patna Bird Sanctuary (Etah, UP) and Chhari-Dhand (Kutch, Gujarat) added"],
  ["<b>5 June 2026</b>", "<b>100</b>", "<b>Jai Prakash Narayan Bird Sanctuary (Surha Tal)</b>, Ballia, UP = <b>100th</b> (after Shekha Jheel, Aligarh = 99th)"],
  ["<b>Aug 2026</b>", "101", "<b>Glaw Lake</b> (Lohit district, inside Kamlang TR) — <b>Arunachal Pradesh's first</b>"],
  ["<b>15 Oct 2026</b>", "<b>103</b>", "<b>Sukhna Lake</b> (<b>Chandigarh's first</b>) and <b>Sauj Jheel</b> (Mainpuri, UP)"])
+ ul("<b>Total: 103 Ramsar sites</b> (as of Nov 2026), in 28 states/UTs. India has one of the largest Ramsar networks in Asia.",
     "<b>State with most</b>: <b>Tamil Nadu (20)</b>, then <b>Uttar Pradesh (about 14)</b> after many 2026 additions.",
     "<b>Largest</b> Ramsar site: <b>Sundarban Wetland</b> (WB, about 4,230 sq km, 2019). Second: <b>Vembanad–Kol</b> (Kerala).",
     "<b>Smallest</b> (commonly cited): <b>Vembannur Wetland Complex</b> (Tamil Nadu). Older books say Renuka (HP).")
+ trap("The count changes every few months. Use <b>103 (Oct 2026)</b>, but if your exam options show an older number (75, 80, 85, 89, 91, 94, 96), "
       "pick the one that matches the date in the question. The <b>first</b> sites (Chilika and Keoladeo) never change.")
+ h("Ramsar sites that are asked most")
+ table(["Ramsar site", "State", "Why it is famous"],
  ["<b>Chilika Lake</b>", "Odisha", "<b>First</b> (with Keoladeo); <b>largest brackish-water lagoon</b> in India; Irrawaddy dolphins; Nalabana bird sanctuary"],
  ["<b>Keoladeo NP</b>", "Rajasthan", "<b>First</b>; birds; Montreux Record; UNESCO"],
  ["<b>Wular Lake</b>", "J&amp;K", "<b>Largest freshwater lake</b> of India; formed by the Jhelum"],
  ["<b>Loktak Lake</b>", "Manipur", "Phumdis; Keibul Lamjao floating park; Montreux Record"],
  ["<b>Sambhar Lake</b>", "Rajasthan", "<b>Largest inland saline lake</b>; salt; flamingos"],
  ["<b>Vembanad–Kol</b>", "Kerala", "<b>Longest lake</b> of India; 2nd largest Ramsar site; Kumarakom"],
  ["Ashtamudi, Sasthamkotta", "Kerala", "Ashtamudi — estuary; Sasthamkotta — largest freshwater lake in Kerala"],
  ["<b>Sundarban Wetland</b>", "West Bengal", "<b>Largest</b> Ramsar site in India"],
  ["<b>East Kolkata Wetlands</b>", "West Bengal", "Uses city <b>sewage</b> to raise fish and vegetables"],
  ["<b>Harike</b>", "Punjab", "At the meeting of <b>Beas and Sutlej</b>"],
  ["Kanjli, Ropar", "Punjab", "Kanjli on the Bein river; Ropar on the Sutlej"],
  ["<b>Bhoj Wetland</b>", "MP", "Upper and Lower lakes of <b>Bhopal</b>"],
  ["<b>Deepor Beel</b>", "Assam", "Near Guwahati; Assam's only Ramsar site for long"],
  ["<b>Kolleru Lake</b>", "Andhra Pradesh", "Between the Godavari and Krishna deltas"],
  ["<b>Point Calimere</b>", "Tamil Nadu", "Flamingos; tip of Coromandel coast"],
  ["<b>Pong Dam</b>, <b>Renuka</b>, <b>Chandertal</b>", "Himachal Pradesh", "Pong on the Beas (reservoir); Chandertal — high-altitude lake"],
  ["<b>Tso Moriri</b>, Tsokar", "Ladakh", "High-altitude lakes; black-necked crane"],
  ["Nalsarovar, Thol, Khijadia, Wadhvana", "Gujarat", "Bird sanctuaries; Nalsarovar is Gujarat's largest wetland sanctuary"],
  ["<b>Lonar Lake</b>", "Maharashtra", "<b>Meteorite-impact crater lake</b> in basalt rock"],
  ["Nandur Madhameshwar; Thane Creek", "Maharashtra", "Nandur — Maharashtra's first; Thane Creek — flamingos"],
  ["Upper Ganga (Brijghat–Narora); Sur Sarovar", "Uttar Pradesh", "River stretch with dolphins, gharial; Sur Sarovar = Keetham lake, Agra"],
  ["Kabartal (Kanwar Jheel)", "Bihar", "Bihar's first Ramsar site"],
  ["Rudrasagar", "Tripura", "Tripura's only Ramsar site"],
  ["Sultanpur, Bhindawas", "Haryana", "Bird sanctuaries"],
  ["Pala wetland; Khecheopalri; Udhwa; Kopra", "Mizoram; Sikkim; Jharkhand; Chhattisgarh", "First Ramsar site of each of these states"])
+ h("UNESCO World Heritage — natural sites of India")
+ plain("UNESCO's <b>World Heritage Convention</b> (1972) lists places of 'outstanding universal value'. India has <b>45</b> World Heritage "
        "sites (as of Nov 2026, after <b>Sarnath</b> was added in July 2026): <b>37 cultural, 7 natural and 1 mixed</b>. India ranks <b>6th</b> in the world.")
+ table(["Natural site", "State", "Year", "Famous for"],
  ["<b>Kaziranga NP</b>", "Assam", "<b>1985</b>", "One-horned rhino"],
  ["<b>Keoladeo NP</b>", "Rajasthan", "<b>1985</b>", "Birds, wetland"],
  ["<b>Manas Wildlife Sanctuary</b>", "Assam", "<b>1985</b>", "Pygmy hog, golden langur; 'in danger' 1992–2011"],
  ["<b>Sundarbans NP</b>", "West Bengal", "1987", "Mangrove tiger"],
  ["<b>Nanda Devi and Valley of Flowers NPs</b>", "Uttarakhand", "1988 (Nanda Devi); 2005 (Valley of Flowers added)", "High Himalaya; alpine flowers"],
  ["<b>Western Ghats</b>", "Kerala, Karnataka, Tamil Nadu, Maharashtra", "2012", "Biodiversity hotspot; 39 component sites in 4 states"],
  ["<b>Great Himalayan NP Conservation Area</b>", "Himachal Pradesh", "2014", "Western tragopan, Himalayan forests"],
  ["<b>Khangchendzonga NP</b> (<b>mixed</b>)", "Sikkim", "<b>2016</b>", "India's <b>first and only mixed</b> (natural + cultural) site; sacred to Sikkimese Buddhists; red panda, snow leopard"])
+ note("India's newest World Heritage sites are cultural, not natural: Moidams of Assam (2024), Maratha Military Landscapes (2025), "
       "Ancient Buddhist Site of <b>Sarnath</b> (2026, 45th). No new <b>natural</b> site has been added since Khangchendzonga (2016). "
       "India has four <b>biodiversity hotspots</b>: Himalaya, Indo-Burma, Western Ghats–Sri Lanka, Sundaland (Nicobar Islands).")
+ trap("The <b>first three</b> natural sites (Kaziranga, Keoladeo, Manas) were all listed in <b>1985</b>. Manas is listed as a <b>wildlife sanctuary</b> in "
       "UNESCO's name although it is also a national park and tiger reserve. Khangchendzonga is <b>mixed</b>, not purely natural.")
+ key("Ramsar Convention <b>1971, Ramsar (Iran)</b>; India joined <b>1982</b>; first sites <b>Chilika + Keoladeo (1981)</b>; count <b>103 (Oct 2026)</b>; "
      "100th = <b>Surha Tal/JP Narayan BS (UP, June 2026)</b>; most = <b>Tamil Nadu (20)</b>; largest = <b>Sundarban</b>; Montreux Record = Keoladeo, Loktak. "
      "UNESCO natural sites = <b>7 + 1 mixed</b> (Kaziranga, Keoladeo, Manas, Sundarbans, Nanda Devi–VoF, Western Ghats, GHNP + Khangchendzonga). "
      "India total World Heritage sites = <b>45</b>.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("ap-law", "IUCN, National Symbols, Laws, Conventions, Institutes and Days", (
plain("This section collects the 'one-liner' facts: who decides an animal is endangered, India's national animal and bird, the key wildlife "
      "laws and treaties, the main wildlife institutes and their cities, and important days.")
+ h("IUCN and the Red List")
+ ul("<b>IUCN</b> = International Union for Conservation of Nature. Founded <b>1948</b>; headquarters <b>Gland, Switzerland</b>. India is a State Member.",
     "The <b>IUCN Red List</b> (since 1964) gives each species a threat category. The categories, from worst to best:")
+ table(["Category", "Meaning"],
  ["Extinct (EX)", "No individual left anywhere"],
  ["Extinct in the Wild (EW)", "Survives only in zoos or captivity"],
  ["<b>Critically Endangered (CR)</b>", "Extremely high risk of extinction in the wild"],
  ["<b>Endangered (EN)</b>", "Very high risk"],
  ["<b>Vulnerable (VU)</b>", "High risk"],
  ["Near Threatened (NT)", "Close to qualifying as threatened"],
  ["Least Concern (LC)", "Widespread and abundant"],
  ["Data Deficient (DD); Not Evaluated (NE)", "Not enough information / not yet assessed"])
+ p("CR + EN + VU together are called '<b>threatened</b>'.")
+ table(["Indian animal", "IUCN status", "Indian animal", "IUCN status"],
  ["<b>Great Indian Bustard</b>", "<b>Critically Endangered</b>", "<b>Gharial</b>", "<b>Critically Endangered</b>"],
  ["White-rumped, Indian and slender-billed vultures", "Critically Endangered", "Jerdon's courser; Forest owlet", "CR; EN"],
  ["<b>Bengal tiger</b>", "Endangered", "<b>Asiatic lion</b>", "Endangered (subspecies assessment)"],
  ["<b>Asian elephant</b>", "Endangered", "<b>Gangetic river dolphin</b>", "Endangered"],
  ["<b>Red panda</b>", "Endangered", "<b>Lion-tailed macaque</b>", "Endangered"],
  ["<b>Nilgiri tahr</b>", "Endangered", "Pygmy hog", "Endangered (was CR)"],
  ["Sangai; Indian pangolin; Dhole", "Endangered", "Western hoolock gibbon", "Endangered"],
  ["<b>One-horned rhino</b>", "<b>Vulnerable</b>", "<b>Snow leopard</b>", "<b>Vulnerable</b> (moved down from EN in 2017)"],
  ["Leopard; Clouded leopard; Gaur", "Vulnerable", "Olive ridley turtle; Mugger", "Vulnerable"],
  ["Blackbuck", "Least Concern (was NT)", "Indian wild ass", "Near Threatened"])
+ note("Besides the Red List, IUCN has <b>protected-area categories</b> Ia–VI. A national park is IUCN <b>Category II</b>. India's own "
       "<b>Red Data Book</b> is published by the BSI (plants) and ZSI (animals).")
+ h("National symbols (wildlife)")
+ table(["Symbol", "What", "Since / note"],
  ["<b>National animal</b>", "<b>Royal Bengal tiger</b> (<i>Panthera tigris</i>)", "<b>1973</b>; replaced the <b>lion</b>"],
  ["<b>National bird</b>", "<b>Indian peafowl (peacock)</b>", "<b>1963</b>; Schedule I species"],
  ["<b>National aquatic animal</b>", "<b>Gangetic river dolphin</b> ('susu', blind, uses echolocation)", "<b>2009</b> (5 Oct, now National Dolphin Day)"],
  ["<b>National heritage animal</b>", "<b>Indian elephant</b>", "<b>2010</b>"],
  ["National tree", "Banyan (<i>Ficus benghalensis</i>)", ""],
  ["National flower", "Lotus", ""],
  ["National fruit", "Mango", ""])
+ trap("National <b>aquatic</b> animal = Gangetic <b>dolphin</b> (not the dugong, not the crocodile). National <b>heritage</b> animal = <b>elephant</b> "
       "(not the tiger). The lion was the national animal <b>before 1973</b>.")
+ h("Indian wildlife and forest laws")
+ table(["Law", "Year", "Key point"],
  ["Indian Forest Act", "1927", "Reserved, protected and village forests"],
  ["<b>Wildlife (Protection) Act</b>", "<b>1972</b>", "Parks, sanctuaries, ban on hunting, schedules. Amended 2002, 2006 (NTCA), <b>2022</b>"],
  ["Forest (Conservation) Act", "1980", "Centre's approval needed to divert forest land; amended 2023 and renamed <b>Van (Sanrakshan Evam Samvardhan) Adhiniyam</b>"],
  ["Environment (Protection) Act", "1986", "After the Bhopal gas tragedy; eco-sensitive zones, coastal rules"],
  ["<b>Biological Diversity Act</b>", "2002", "India's law for the CBD; <b>National Biodiversity Authority, Chennai</b>; amended 2023"],
  ["<b>Forest Rights Act</b>", "2006", "Rights of tribals and forest dwellers over forest land and produce"])
+ h("Wildlife Act schedules — after the 2022 amendment")
+ p("The <b>Wildlife (Protection) Amendment Act, 2022</b> (in force <b>1 April 2023</b>) cut the schedules from <b>six to four</b> and brought "
    "CITES into Indian law.")
+ table(["Schedule (now)", "Covers", "Example"],
  ["<b>Schedule I</b>", "Animals with the <b>highest protection</b>", "Tiger, lion, elephant, rhino, snow leopard, GIB, gharial, peacock"],
  ["<b>Schedule II</b>", "Animals with lesser protection", "Many deer, monkeys and birds"],
  ["<b>Schedule III</b>", "<b>Protected plants</b>", "Specified plants (e.g., some orchids, pitcher plant, red vanda)"],
  ["<b>Schedule IV</b>", "Specimens listed in the <b>CITES Appendices</b>", "Traded species covered by CITES"])
+ trap("The old <b>vermin schedule (Schedule V)</b> was removed in 2022. The Central Government can still declare an animal 'vermin' for a "
       "place and time by notification (Section 62). If a question asks 'how many schedules now?' — answer <b>4</b>; before 2022 it was <b>6</b>.")
+ h("International conventions")
+ table(["Convention", "Signed", "India joined", "About"],
  ["<b>Ramsar</b>", "1971, Ramsar (Iran)", "1982", "Wetlands. See [[ap-ramsar]]"],
  ["<b>World Heritage Convention</b> (UNESCO)", "1972, Paris", "1977", "Natural and cultural heritage sites"],
  ["<b>CITES</b>", "<b>1973, Washington DC</b>; in force 1975", "<b>1976</b>", "Controls <b>international trade</b> in wild animals and plants. Appendix I (trade banned), II (trade controlled), III (listed by one country). Secretariat: Geneva. <b>World Wildlife Day (3 March)</b> marks its signing"],
  ["<b>CMS / Bonn Convention</b>", "<b>1979, Bonn</b>", "1983", "<b>Migratory species</b>. India hosted <b>COP13</b> at <b>Gandhinagar</b> (Feb 2020); mascot 'Gibi' the GIB"],
  ["<b>CBD</b> (Convention on Biological Diversity)", "<b>1992, Rio</b> Earth Summit", "1994", "Conserve biodiversity, use it sustainably, share benefits fairly. Protocols: <b>Cartagena</b> (biosafety, 2000), <b>Nagoya</b> (access and benefit sharing, 2010). India hosted COP11 (Hyderabad, 2012). <b>Kunming–Montreal Framework</b> (2022): protect <b>30% of land and sea by 2030 ('30×30')</b>"],
  ["IWC (whaling)", "1946", "1981", "International Whaling Commission"],
  ["UNCCD (desertification)", "1994", "1996", "India hosted COP14 (Greater Noida, 2019)"])
+ h("Important institutes")
+ table(["Institute", "City", "Note"],
  ["<b>Wildlife Institute of India (WII)</b>", "<b>Dehradun</b>", "1982; autonomous under the Environment Ministry; runs tiger, elephant, snow leopard counts"],
  ["<b>Zoological Survey of India (ZSI)</b>", "<b>Kolkata</b>", "<b>1916</b>; survey of animals"],
  ["<b>Botanical Survey of India (BSI)</b>", "<b>Kolkata</b>", "<b>1890</b>; survey of plants"],
  ["<b>Bombay Natural History Society (BNHS)</b>", "<b>Mumbai</b>", "<b>1883</b>; oldest wildlife NGO; linked to <b>Salim Ali</b> ('Birdman of India')"],
  ["<b>SACON</b> (Salim Ali Centre for Ornithology and Natural History)", "<b>Coimbatore</b> (Anaikatti)", "1990; birds"],
  ["Forest Research Institute (FRI)", "Dehradun", "1906"],
  ["Indian Council of Forestry Research and Education (ICFRE)", "Dehradun", "Forestry research body"],
  ["Indian Institute of Forest Management (IIFM)", "Bhopal", "1982"],
  ["<b>NTCA</b>; <b>Wildlife Crime Control Bureau</b>; Central Zoo Authority", "New Delhi", "2006; 2007; 1992"],
  ["National Biodiversity Authority (NBA)", "Chennai", "2003, under the Biological Diversity Act"],
  ["LaCONES (Laboratory for Conservation of Endangered Species)", "Hyderabad (CCMB)", "DNA work, 'frozen zoo'"],
  ["Madras Crocodile Bank", "Near Chennai", "Crocodile breeding and research (Romulus Whitaker)"],
  ["WWF-India", "New Delhi", "1969; NGO (global WWF: Gland, Switzerland; panda logo)"],
  ["Global Tiger Forum", "New Delhi", "1994"])
+ trap("<b>ZSI and BSI are both in Kolkata</b>; <b>WII and FRI are both in Dehradun</b>; <b>BNHS is in Mumbai</b>; <b>SACON is in Coimbatore</b>. "
       "Examiners swap these cities in the options.")
+ h("Wildlife days and weeks")
+ table(["Day", "Date", "Day", "Date"],
  ["World Wetlands Day", "<b>2 February</b>", "World Wildlife Day", "<b>3 March</b>"],
  ["International Day of Forests", "21 March", "World Sparrow Day", "20 March"],
  ["Earth Day", "22 April", "International Day for Biological Diversity", "<b>22 May</b>"],
  ["World Environment Day", "<b>5 June</b>", "World Oceans Day", "8 June"],
  ["<b>International Tiger Day</b>", "<b>29 July</b>", "World Lion Day", "10 August"],
  ["<b>World Elephant Day</b>", "<b>12 August</b>", "World Rhino Day", "22 September"],
  ["International Vulture Awareness Day", "1st Saturday of September", "<b>Wildlife Week (India)</b>", "<b>2–8 October</b>"],
  ["National Dolphin Day (India)", "5 October", "International Snow Leopard Day", "23 October"],
  ["International Day for Biosphere Reserves", "3 November", "National Bird Day (Salim Ali's birthday)", "12 November"],
  ["International Cheetah Day", "4 December", "World Migratory Bird Day", "2nd Saturday of May and of October"])
+ key("IUCN — 1948, Gland (Switzerland). CR examples: <b>GIB, gharial</b>, three vultures. Rhino and snow leopard = <b>Vulnerable</b>; tiger, elephant, "
      "red panda, Gangetic dolphin = <b>Endangered</b>. National animal tiger (1973), bird peacock (1963), aquatic animal dolphin (2009), heritage animal elephant (2010). "
      "Wildlife Act now has <b>4 schedules</b> (2022 amendment). CITES 1973 Washington; CMS 1979 Bonn (COP13 Gandhinagar 2020); CBD 1992 Rio. "
      "WII Dehradun, ZSI/BSI Kolkata, BNHS Mumbai, SACON Coimbatore. Wildlife Week 2–8 Oct; Tiger Day 29 July; World Wildlife Day 3 March.",
      "Most likely to be asked")
)),
]
