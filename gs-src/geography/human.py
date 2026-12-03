from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 6 — Population and People"
NAV = "Population"

FACTS_PART = "Part 7 — Important Facts and Revision"
FACTS_NAV = "Facts &amp; Revision"

SECTIONS = [

S("g-population", "Population and the Census", (
plain("The census counts every person in India every ten years. The last one was <b>2011</b>; the 2021 census was put off because of COVID. The next one is the <b>Census 2027</b>, which will also record caste.")
+ h("Census 2011: the numbers to know")
+ table(["Measure", "India", "Highest", "Lowest"],
  ["Population", "121.09 crore", "Uttar Pradesh", "Sikkim"],
  ["Decadal growth (2001–11)", "17.7%", "Meghalaya", "Nagaland (negative)"],
  ["Density (per km²)", "382", "<b>Bihar</b> (1,106)", "<b>Arunachal Pradesh</b> (17)"],
  ["Sex ratio (women per 1,000 men)", "943", "<b>Kerala</b> (1,084)", "<b>Haryana</b> (879)"],
  ["Child sex ratio (0–6 years)", "919", "Arunachal Pradesh / Mizoram", "Haryana"],
  ["Literacy", "74.04% (men 82.1%, women 65.5%)", "<b>Kerala</b> (94%)", "<b>Bihar</b> (61.8%)"])
+ ul("Among UTs: highest density <b>Delhi</b>; highest sex ratio <b>Puducherry</b>; highest literacy <b>Lakshadweep</b>.",
     "First census: 1872 (not at one time). First regular, synchronous census: <b>1881</b>. Census 2011 was the 15th; the census is under the Ministry of Home Affairs (Registrar General and Census Commissioner).",
     "<b>Census 2027</b>: reference date <b>1 March 2027</b> (1 October 2026 for snow-bound Ladakh, J&amp;K, Himachal and Uttarakhand). It will be the first <b>digital</b> census, done through a mobile app.",
     "India became the world's <b>most populous</b> country in 2023 (UN estimate).")
+ h("Tribes and languages")
+ ul("Largest tribe: <b>Bhil</b>; then Gond, Santhal. Scheduled Tribes are about <b>8.6%</b> of the population (2011). Madhya Pradesh has the largest ST population; Mizoram and Lakshadweep have the highest ST share.",
     "Major tribes by state: Bhil (MP, Rajasthan, Gujarat), Gond (MP, Chhattisgarh), Santhal (Jharkhand, WB, Odisha), Munda and Oraon (Jharkhand), Khasi and Garo (Meghalaya), Toda (Nilgiris), Jarawa, Onge, Sentinelese (Andamans), Bodo (Assam), Gaddi (Himachal).",
     "Languages: <b>22 scheduled languages</b> (Eighth Schedule). Hindi is spoken by the most people. <b>Classical languages</b>: 11 (Tamil was first, in 2004; Marathi, Pali, Prakrit, Assamese and Bengali added in 2024).")
+ trap("Highest <b>density</b> = Bihar, but highest <b>population</b> = UP. Lowest sex ratio among states = Haryana; among UTs = Daman &amp; Diu (2011). Kerala tops both literacy and sex ratio.")
)),
]

FACTS_SECTIONS = [

S("g-superlatives", "Largest, Longest, Highest", (
table(["Feature", "Answer"],
  ["Longest river", "<b>Ganga</b>"], ["Longest peninsular river", "<b>Godavari</b>"], ["Largest west-flowing river", "<b>Narmada</b>"],
  ["Highest peak (official / administered)", "<b>K2</b> / <b>Kangchenjunga</b>"], ["Highest peak of south India", "<b>Anamudi</b>"],
  ["Oldest mountains", "<b>Aravallis</b>"], ["Longest glacier", "<b>Siachen</b>"],
  ["Largest freshwater lake", "<b>Wular</b>"], ["Largest saline lake", "<b>Sambhar</b>"], ["Largest brackish lagoon", "<b>Chilika</b>"],
  ["Longest lake", "<b>Vembanad</b>"], ["Largest river island", "<b>Majuli</b>"], ["Largest delta", "<b>Sundarbans</b> (Ganga–Brahmaputra)"],
  ["Largest mangrove forest", "<b>Sundarbans</b>"], ["Largest national park", "<b>Hemis</b>"], ["Oldest national park", "<b>Jim Corbett</b>"],
  ["Highest rainfall", "<b>Mawsynram</b> (Meghalaya)"], ["Only active volcano", "<b>Barren Island</b>"],
  ["Highest dam", "<b>Tehri</b>"], ["Longest canal", "<b>Indira Gandhi Canal</b>"], ["First multipurpose project", "<b>Damodar Valley</b>"],
  ["Largest state / UT", "<b>Rajasthan</b> / <b>Ladakh</b>"], ["Smallest state / UT", "<b>Goa</b> / <b>Lakshadweep</b>"],
  ["Longest coastline (state)", "<b>Gujarat</b>"], ["Longest international border", "<b>Bangladesh</b>"],
  ["Longest national highway", "<b>NH-44</b>"], ["Longest sea bridge", "<b>Atal Setu</b>, Mumbai"],
  ["Largest container port", "<b>JNPT</b>"], ["Oldest oil refinery", "<b>Digboi</b>"]))
),

S("g-nicknames", "Geographical Nicknames", (
table(["Nickname", "Place / feature"],
  ["Sorrow of Bihar", "Kosi river"], ["Sorrow of Bengal", "Damodar river"], ["Dakshin Ganga", "Godavari"],
  ["Scotland of the East", "Shillong"], ["Abode of clouds", "Meghalaya"], ["Land of five rivers", "Punjab"],
  ["Spice garden of India", "Kerala"], ["God's own country", "Kerala"], ["Queen of the Hills", "Mussoorie (also used for Darjeeling and Shimla)"],
  ["Blue Mountains", "Nilgiris"], ["Pink City", "Jaipur"], ["Blue City", "Jodhpur"], ["Golden City", "Jaisalmer"],
  ["City of Lakes", "Udaipur"], ["Garden City / Silicon Valley of India", "Bengaluru"], ["Manchester of India", "Ahmedabad"],
  ["Steel City", "Jamshedpur"], ["Diamond City", "Surat"], ["City of Joy", "Kolkata"], ["City of Pearls", "Hyderabad"],
  ["Niagara of India", "Chitrakote falls"], ["Gateway of India", "Mumbai"], ["Seven Sisters", "Arunachal, Assam, Manipur, Meghalaya, Mizoram, Nagaland, Tripura (Sikkim is the 'brother')"])
+ trap("Kosi = Bihar's sorrow; Damodar = Bengal's sorrow. Don't swap them.")
)),

S("g-plan", "How to Study This (20-Day Plan)", (
table(["Days", "Do this"],
  ["1–2", "Part 1. Mark the Tropic of Cancer states and neighbours on a blank map."],
  ["3–6", "Physical features. Draw the Himalayan cross-section and the passes on a map from memory."],
  ["7–9", "Rivers, lakes and waterfalls. Trace each river from source to mouth in an atlas."],
  ["10–12", "Climate, soils, forests and parks. Learn the parks by state."],
  ["13–17", "Economic geography — agriculture first (ICAR), then minerals, industry, transport."],
  ["18", "Population and census numbers."],
  ["19–20", "Largest/longest table, nicknames and every Exam trap box. Then solve real past papers."])
+ h("Books that match this page")
+ ul("<b>NCERT</b> Class 9 <i>Contemporary India I</i>, Class 10 <i>Contemporary India II</i>, Class 11 <i>India: Physical Environment</i>, Class 12 <i>India: People and Economy</i>.",
     "An atlas (Oxford School Atlas or Orient BlackSwan).",
     "<b>SSC</b>: Lucent's General Knowledge geography chapters with this page are enough.")
)),
]
