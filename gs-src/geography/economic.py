from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 5 — Economic Geography"
NAV = "Economic Geography"

SECTIONS = [

S("g-agri", "Agriculture: Seasons, Crops and Revolutions", (
plain("About half of India's workers depend on farming. Exams ask which crop grows in which <b>season</b>, what <b>conditions</b> it needs and which <b>state</b> leads. For ICAR papers, this section matters most.")
+ h("Cropping seasons")
+ table(["Season", "Sown", "Harvested", "Crops"],
  ["<b>Kharif</b> (monsoon)", "June–July", "Sept–Oct", "<b>Rice</b>, maize, jowar, bajra, ragi, <b>cotton</b>, <b>jute</b>, groundnut, soybean, tur (arhar), moong, urad"],
  ["<b>Rabi</b> (winter)", "Oct–Dec", "March–April", "<b>Wheat</b>, barley, <b>gram</b>, mustard, peas, linseed"],
  ["<b>Zaid</b> (summer)", "March", "June", "Watermelon, muskmelon, cucumber, vegetables, fodder"])
+ h("Major crops")
+ table(["Crop", "Needs", "Leading states (stable leaders)"],
  ["<b>Rice</b>", "Hot, wet: 25°C+, 100 cm+ rain; clayey alluvial soil", "Uttar Pradesh, Telangana, West Bengal (2024-25 final; Telangana was 1st in 2023-24), Punjab"],
  ["<b>Wheat</b>", "Cool growing season, bright sun at harvest; 50–75 cm rain", "<b>Uttar Pradesh</b>, Madhya Pradesh, Punjab"],
  ["Millets (jowar, bajra, ragi)", "Hardy; dry areas, poor soils", "Bajra — <b>Rajasthan</b>; jowar — Maharashtra; ragi — <b>Karnataka</b>"],
  ["Pulses", "Dry; fix nitrogen in the soil", "Madhya Pradesh, Maharashtra, Rajasthan (2023-24 and 2024-25)"],
  ["<b>Sugarcane</b>", "Hot, humid; 75–100 cm rain", "<b>Uttar Pradesh</b>, Maharashtra, Karnataka"],
  ["<b>Cotton</b>", "Black soil; 210 frost-free days", "<b>Gujarat</b> (2023-24) / <b>Maharashtra</b> (2024-25; also largest area), Telangana"],
  ["<b>Jute</b> ('golden fibre')", "Hot, humid; new alluvium of deltas", "<b>West Bengal</b>, Bihar, Assam"],
  ["<b>Tea</b>", "Warm, very wet, well-drained hill slopes; deep, acidic, humus-rich soil (laterite in the south)", "<b>Assam</b>, West Bengal (Darjeeling), Tamil Nadu (Nilgiris)"],
  ["<b>Coffee</b>", "Shade, hill slopes of the Western Ghats", "<b>Karnataka</b> (about 70%), Kerala, Tamil Nadu"],
  ["<b>Rubber</b>", "Hot, very wet, equatorial-like", "<b>Kerala</b>, Tripura"],
  ["Oilseeds", "Groundnut — sandy loam; mustard — cool rabi", "Groundnut — <b>Gujarat</b>; mustard — <b>Rajasthan</b>; soybean — Madhya Pradesh, Maharashtra"],
  ["Spices", "Varies by spice", "By volume: <b>Madhya Pradesh</b>, Gujarat, Andhra Pradesh, Rajasthan (seed spices). Kerala is the 'spice garden' by nickname (pepper, cardamom)"])
+ note("Top-producer rankings shift a little each year. Before the exam, check the latest 'Agricultural Statistics at a Glance' or PIB releases.")
+ h("Revolutions in farming")
+ table(["Revolution", "Product", "Linked with"],
  ["<b>Green</b>", "Food grains (mainly wheat, rice)", "<b>M.S. Swaminathan</b> (India); <b>Norman Borlaug</b> (HYV wheat); late 1960s, Punjab–Haryana–western UP"],
  ["<b>White</b> (Operation Flood, 1970)", "Milk", "<b>Verghese Kurien</b>; Amul, Anand (Gujarat); India is the largest milk producer"],
  ["<b>Yellow</b>", "Oilseeds", "Technology Mission on Oilseeds (1986); Sam Pitroda"],
  ["<b>Blue</b>", "Fish", "Hiralal Chaudhuri and Arun Krishnan"],
  ["Golden", "Horticulture, honey", "—"], ["Silver", "Eggs, poultry", "—"], ["Round", "Potato", "—"],
  ["Grey", "Fertilisers", "—"], ["Brown", "Leather, cocoa", "—"], ["Black", "Petroleum", "—"])
+ h("ICAR and agriculture facts")
+ ul("India has <b>15 agro-climatic zones</b> (Planning Commission, 1989) and <b>127 agro-climatic sub-zones</b> under the National Agricultural Research Project.",
     "<b>Minimum Support Price (MSP)</b> is announced for 22 crops on the advice of the <b>CACP</b> (Commission for Agricultural Costs and Prices).",
     "<b>PM-KISAN</b> (2019): ₹6,000 a year to farmer families in three instalments. <b>PMFBY</b> (2016): crop insurance.")
+ table(["ICAR institute", "Location"],
  ["IARI (Indian Agricultural Research Institute, 'Pusa Institute')", "New Delhi"], ["IVRI (Veterinary)", "Izatnagar, Bareilly"],
  ["NDRI (Dairy)", "Karnal"], ["IIWBR (Wheat and Barley)", "Karnal"], ["CSSRI (Soil Salinity)", "Karnal"], ["NBAGR (Animal Genetic Resources)", "Karnal"],
  ["NRRI (Rice; formerly CRRI)", "Cuttack"], ["IIRR (Rice)", "Hyderabad"], ["IIMR (Maize)", "Ludhiana"],
  ["IIPR (Pulses)", "Kanpur"], ["IISR (Sugarcane)", "Lucknow"], ["Sugarcane Breeding Institute", "Coimbatore"],
  ["CPRI (Potato)", "Shimla"], ["NIRCA (formerly CTRI, Tobacco; renamed 2025)", "Rajahmundry"], ["CICR (Cotton)", "Nagpur"],
  ["CAZRI (Arid Zone)", "Jodhpur"], ["IIHR (Horticulture)", "Bengaluru"], ["IISS (Soil Science)", "Bhopal"],
  ["CIAE (Agricultural Engineering)", "Bhopal"], ["IGFRI (Grassland and Fodder)", "Jhansi"],
  ["CMFRI (Marine Fisheries)", "Kochi"], ["CIFRI (Inland Fisheries)", "Barrackpore"], ["NBPGR (Plant Genetic Resources)", "New Delhi"])
+ trap("Rice is a <b>kharif</b> crop, wheat is <b>rabi</b>. Gram and mustard are rabi; tur (arhar), moong and urad are mostly kharif. Karnal has four ICAR institutes — dairy (NDRI), wheat/barley, soil salinity and animal genetic resources (NBAGR).")
)),

S("g-irrigation", "Irrigation and River Projects", (
plain("Rain is uneven across months and regions, so about half of India's farmland depends on irrigation. The main sources are <b>wells and tube-wells</b> (the largest share), <b>canals</b> and <b>tanks</b> (common in the south).")
+ table(["Project / dam", "River", "State", "Remember"],
  ["<b>Bhakra Nangal</b>", "Sutlej", "Himachal / Punjab", "Gobind Sagar reservoir; Nehru called dams 'temples of modern India'"],
  ["<b>Tehri</b>", "Bhagirathi", "Uttarakhand", "<b>Highest dam</b> in India"],
  ["<b>Hirakud</b>", "Mahanadi", "Odisha", "One of the <b>longest</b> earthen dams in the world"],
  ["<b>Sardar Sarovar</b>", "Narmada", "Gujarat", "Statue of Unity nearby"],
  ["Indira Sagar", "Narmada", "Madhya Pradesh", "Very large reservoir"],
  ["<b>Nagarjuna Sagar</b>", "Krishna", "Telangana / AP", "Large masonry dam"],
  ["Srisailam", "Krishna", "AP / Telangana", "Hydropower"], ["Tungabhadra", "Tungabhadra", "Karnataka", "Hospet"],
  ["Mettur, KRS", "Kaveri", "Tamil Nadu, Karnataka", "Kaveri water dispute"],
  ["Rihand (Govind Ballabh Pant Sagar)", "Rihand", "Uttar Pradesh", "Large reservoir"],
  ["<b>Damodar Valley Corporation</b>", "Damodar", "Jharkhand / West Bengal", "<b>First multipurpose project</b> (1948), modelled on the USA's TVA"],
  ["Farakka barrage", "Ganga", "West Bengal", "Keeps the Hooghly (Kolkata port) flowing"],
  ["Idukki", "Periyar", "Kerala", "Arch dam"])
+ ul("<b>Indira Gandhi Canal</b> (Rajasthan canal) — <b>longest canal</b> in India; starts at the <b>Harike barrage</b> (Sutlej–Beas) and waters the Thar.",
     "<b>Ken–Betwa link</b> — the first project under the national river-linking plan (Bundelkhand, MP–UP).")
)),

S("g-minerals", "Minerals and Energy", (
plain("Most of India's metallic minerals are in the old rocks of the <b>Peninsular Plateau</b>, especially the <b>Chotanagpur plateau</b> (Jharkhand, Odisha, Chhattisgarh) — the 'mineral heartland'. Coal is in <b>Gondwana</b> rocks along river valleys (Damodar, Mahanadi, Godavari, Son).")
+ table(["Mineral", "Main states", "Famous mines / places"],
  ["<b>Iron ore</b>", "Odisha, Chhattisgarh, Karnataka, Jharkhand", "<b>Bailadila</b> (Chhattisgarh), <b>Kudremukh</b> (Karnataka), Noamundi (Jharkhand), Keonjhar (Odisha)"],
  ["<b>Coal</b>", "Odisha (largest total resources, GSI 2025), Jharkhand (largest <i>proved</i> reserves), Chhattisgarh, West Bengal", "<b>Jharia</b>, Bokaro, <b>Raniganj</b> (oldest, 1774), Korba, Talcher, Singrauli"],
  ["Manganese", "Production: Maharashtra, Madhya Pradesh (2025-26); resources: Odisha", "Balaghat (MP)"],
  ["<b>Bauxite</b> (aluminium)", "<b>Odisha</b>, Gujarat, Jharkhand", "Panchpatmali (Koraput, NALCO)"],
  ["<b>Mica</b>", "Jharkhand, Andhra Pradesh, Rajasthan", "Koderma (Jharkhand)"],
  ["<b>Copper</b>", "Production: Madhya Pradesh; resources: Rajasthan; also Jharkhand", "<b>Khetri</b> (Rajasthan), <b>Malanjkhand</b> (MP), Singhbhum"],
  ["Lead and zinc", "Rajasthan", "<b>Zawar</b> (Udaipur)"],
  ["<b>Gold</b>", "Karnataka", "<b>Hutti</b> (working); Kolar Gold Fields (closed 2001)"],
  ["<b>Petroleum</b>", "Offshore Mumbai, Gujarat, Assam, Rajasthan", "<b>Digboi</b> (Assam; oldest refinery, 1901), <b>Mumbai High</b>, Ankleshwar, Barmer"],
  ["Natural gas", "Krishna–Godavari basin, Mumbai High, Assam", "KG-D6"],
  ["<b>Uranium</b>", "Jharkhand, Andhra Pradesh", "<b>Jaduguda</b>, Tummalapalle"],
  ["Thorium", "Andhra Pradesh (largest monazite), Kerala, Odisha, Tamil Nadu", "<b>Monazite</b> sands of the Kerala coast"])
+ h("Energy")
+ ul("Most electricity still comes from <b>coal-based thermal</b> plants; renewables (solar, wind) are growing fastest.",
     "Nuclear plants: <b>Tarapur</b> (Maharashtra; first, 1969), Rawatbhata (Rajasthan), Kalpakkam (TN), Narora (UP), Kakrapar (Gujarat), Kaiga (Karnataka), <b>Kudankulam</b> (TN; largest, with Russia).",
     "Solar parks: <b>Bhadla</b> (Rajasthan), Pavagada (Karnataka). Wind: Muppandal (TN). Gujarat, then Tamil Nadu, leads in wind capacity (Oct 2026); Rajasthan leads in solar.",
     "Hydro: Bhakra, Tehri, Koyna, Srisailam, Nathpa Jhakri (Sutlej, Himachal).")
+ trap("<b>Raniganj</b> is India's oldest coalfield; <b>Jharia</b> is the most important coking-coal field. <b>Digboi</b> is the oldest refinery (oil found in 1889).")
)),

S("g-industry-transport", "Industries and Transport", (
h("Industries")
+ table(["Industry", "Remember"],
  ["<b>Iron and steel</b>", "<b>TISCO, Jamshedpur</b> (1907, private) on the Subarnarekha. Public sector plants: <b>Bhilai</b> (USSR help), <b>Rourkela</b> (Germany), <b>Durgapur</b> (UK), <b>Bokaro</b> (USSR), Visakhapatnam (first shore-based plant). SAIL manages most"],
  ["<b>Cotton textiles</b>", "First mill: Fort Gloster near Kolkata (1818, failed); first successful: <b>Bombay, 1854</b> (C.N. Davar). <b>Mumbai</b> = 'Cottonopolis'; <b>Ahmedabad</b> = 'Manchester of India'; <b>Kanpur</b> = 'Manchester of the North'; <b>Coimbatore</b> = 'Manchester of South India'"],
  ["<b>Jute</b>", "First mill at <b>Rishra</b> (1855); concentrated along the <b>Hooghly</b>"],
  ["Sugar", "Uttar Pradesh and Maharashtra lead"],
  ["Cement", "Near limestone: MP, Rajasthan, Andhra Pradesh, Chhattisgarh"],
  ["Petrochemicals", "<b>Jamnagar</b> (Gujarat) — world's largest refining complex"],
  ["IT / software", "<b>Bengaluru</b> ('Silicon Valley of India'), Hyderabad, Pune, Chennai, NCR"])
+ h("Transport")
+ ul("<b>Railways</b>: first train <b>Bombay–Thane, 16 April 1853</b>. Longest platform: <b>Hubballi</b> (Karnataka). Longest route: Dibrugarh–Kanyakumari (Vivek Express). <b>Chenab bridge</b> (J&amp;K, opened 2025) — world's highest rail bridge.",
     "<b>Roads</b>: <b>NH-44</b> (Srinagar–Kanyakumari) is the longest national highway. <b>Golden Quadrilateral</b> joins Delhi–Mumbai–Chennai–Kolkata; the North–South and East–West corridors cross at <b>Jhansi</b>.",
     "Bridges and tunnels: <b>Atal Setu</b> (Mumbai Trans Harbour Link, 2024) — longest sea bridge; <b>Bhupen Hazarika Setu</b> (Dhola–Sadiya, Assam) over the Lohit; <b>Atal Tunnel</b> under Rohtang (2020).",
     "<b>National Waterways</b>: NW-1 Ganga (Prayagraj–Haldia, longest), NW-2 Brahmaputra (Sadiya–Dhubri), NW-3 West Coast Canal (Kerala). 111 waterways declared in 2016.")
+ h("Major ports")
+ table(["Port", "State", "Remember"],
  ["<b>Deendayal (Kandla)</b>", "Gujarat", "Tidal port built after Partition to replace Karachi. Top major port by cargo — but <b>Paradip</b> was ahead in 2023-24 and 2024-25, so read the year the question is set in"],
  ["Mumbai", "Maharashtra", "Natural harbour"], ["<b>JNPT (Nhava Sheva)</b>", "Maharashtra", "Largest <b>container</b> port"],
  ["Mormugao", "Goa", "Iron ore exports"], ["New Mangalore", "Karnataka", "Kudremukh iron ore"],
  ["Kochi", "Kerala", "Natural harbour; Vembanad backwaters"], ["V.O. Chidambaranar (Tuticorin)", "Tamil Nadu", "Southernmost major port"],
  ["Chennai", "Tamil Nadu", "One of the oldest; artificial harbour"], ["Kamarajar (Ennore)", "Tamil Nadu", "First <b>corporate</b> major port"],
  ["Visakhapatnam", "Andhra Pradesh", "Deepest, land-locked and well-protected"], ["<b>Paradip</b>", "Odisha", "Iron ore, coal; swaps the top cargo spot with Deendayal"],
  ["<b>Kolkata (Syama Prasad Mookerjee)</b> – Haldia", "West Bengal", "Only major <b>river</b> port (on the Hooghly)"])
+ p("<b>Vadhavan</b> (Maharashtra) was approved in 2024 as a new deep-sea major port; <b>Vizhinjam</b> (Kerala) is India's first deep-water transhipment port.")
)),
]
