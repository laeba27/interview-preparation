"""Part 1 — Current events (slide column 1): last 6–8 months before the Feb 2027 exam.

Researched 1 Dec 2026 (PIB, newsonair, official prize and summit sites; see the research notes in the session).
Items that sources could not settle were left out rather than guessed. Refresh in January 2027:
the World Chess Championship result, G20 Miami (14–15 Dec), the RBI December policy, Republic Day Padma awards 2027,
and the Budget 2027-28 (1 Feb 2027) if the exam is after it.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 1 — Current Events (April – November 2026)"
NAV = "Current Events"

SECTIONS = [

S("ca-awards", "Awards, Books and Authors", (
plain("Award questions ask <b>who won</b> and <b>for what</b>. For Indian awards, also learn the <b>number</b> of the award "
      "(e.g., 60th Jnanpith) and the winner's <b>language or field</b>.")
+ h("Nobel Prizes 2026 (announced October 2026)")
+ table(["Prize", "Winner(s)", "For"],
  ["Physics", "Francis Halzen", "IceCube Neutrino Observatory — high-energy neutrinos from space"],
  ["Chemistry", "Henri B. Kagan, Kenso Soai", "Asymmetric synthesis and chirality"],
  ["Medicine", "Karl Deisseroth, Peter Hegemann, Georg Nagel", "Light-gated ion channels — <b>optogenetics</b>"],
  ["Literature", "<b>Anne Carson</b> (Canada)", "Poet and essayist"],
  ["Peace", "<b>Navi Pillay</b> (South Africa)", "Former UN human rights chief; international law"],
  ["Economics", "Robert E. Hall, Michael Woodford", "Foundations of macroeconomic stabilisation"])
+ h("Indian awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Jnanpith</b> (60th, for 2025)", "<b>R. Vairamuthu</b>", "Tamil poet and lyricist; announced 14 March 2026; 3rd Tamil winner (59th: Vinod Kumar Shukla, Hindi)"],
  ["<b>Dadasaheb Phalke</b> (for 2024)", "<b>Anant Nag</b>", "Kannada actor; announced 16 Sept 2026; 2nd Kannada actor after Dr Rajkumar (previous: Mohanlal, for 2023)"],
  ["<b>72nd National Film Awards</b>", "Best Film: <i>Article 370</i>", "Best Actor shared: Mammootty (<i>Bramayugam</i>) and Kartik Aaryan (<i>Chandu Champion</i>); Best Actress: Yami Gautam; presented 22 Sept 2026 at Ekta Nagar (Gujarat)"],
  ["<b>Sahitya Akademi</b> 2025", "24 languages", "Announced 16 March 2026; English: Navtej Sarna; Hindi: Mamta Kalia"],
  ["<b>Padma awards 2026</b>", "131 awards", "5 Padma Vibhushan, 13 Padma Bhushan, 113 Padma Shri; announced 25 Jan 2026 (next list: 25 Jan 2027)"],
  ["<b>National Sports Awards</b> (2025 cycle)", "<b>No Khel Ratna</b> given", "17 Arjuna awards incl. Tejaswin Shankar, Divya Deshmukh, Vidit Gujrathi; presented 13 Nov 2026"],
  ["Bharat Ratna", "None in 2026", "Last given in 2024 (5 people, including <b>M.S. Swaminathan</b> and Chaudhary Charan Singh)"])
+ h("Padma Shri 2026 for agriculture (ICAR-type questions)")
+ table(["Awardee", "Known for"],
  ["Dr Ashok Kumar Singh", "Former Director, IARI; Basmati rice varieties"],
  ["Dr P.L. Gautam", "Former chair, PPV&amp;FRA and National Biodiversity Authority"],
  ["Dr K. Ramaswamy", "Former Vice-Chancellor, TNAU"],
  ["Dr G.L. Trivedi", "Former Vice-Chancellor, RPCAU (Pusa, Bihar)"],
  ["Dr N. Punniamoorthy", "Veterinary scientist, TANVASU"],
  ["Shrirang Devaba Lad", "Maharashtra farmer — 'Dada Lad' cotton technique"],
  ["Jogesh Deuri", "Assam — Muga silk"],
  ["Raghupat Singh (posthumous)", "UP farmer — vegetable varieties"],
  ["Ram Reddy Mamidi (posthumous)", "Telangana — dairy cooperatives"])
+ h("International awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Booker Prize</b> 2026", "<b>M. John Harrison</b> (UK)", "<i>The End of Everything</i>; at 81 the oldest winner, first science-fiction winner"],
  ["<b>International Booker</b> 2026", "<i>Taiwan Travelogue</i> — Yáng Shuāng-zǐ (tr. Lin King)", "First winner translated from Mandarin; 19 May 2026"],
  ["<b>World Food Prize</b> 2026", "<b>Huub Lelieveld</b> (Netherlands)", "Food-safety standards; $500,000 (the 'Nobel of agriculture', started by Norman Borlaug)"],
  ["Ramon Magsaysay 2026", "Tommy Koh (Singapore), Runa Khan (Bangladesh), Bo Kyi (Myanmar)", "No Indian winner this year"],
  ["Oscars (98th, March 2026)", "Best Picture: <i>One Battle After Another</i>", "Director: Paul Thomas Anderson; Actor: Michael B. Jordan; Actress: Jessie Buckley"],
  ["Templeton Prize 2026", "Simon Conway Morris", "Cambridge palaeontologist"],
  ["Miss World (73rd)", "Joheirry Mola (Dominican Republic)", "Held in Nha Trang, Vietnam, Sept 2026"])
+ h("Books and authors")
+ table(["Book", "Author", "Note"],
  ["<i>Apnapan: Narendra Modi Sang Mere Anubhav</i>", "<b>Shivraj Singh Chouhan</b> (Agriculture Minister)", "Released 26 May 2026"],
  ["<i>Five Prescriptions from the Ashtavakra Mahagita</i>", "Daaji (Kamlesh Patel, Heartfulness)", "Mid-2026"],
  ["<i>The End of Everything</i>", "M. John Harrison", "Booker Prize 2026"],
  ["<i>Taiwan Travelogue</i>", "Yáng Shuāng-zǐ", "International Booker 2026"])
+ note("Books are the thinnest area in these notes. In January, read one monthly 'Books and Authors' list (Sept–Dec 2026) and add the agriculture or economy titles here.")
+ trap("There was <b>no Khel Ratna</b> for the 2025 cycle. Borlaug won the Nobel <b>Peace</b> Prize (1970); the <b>World Food Prize</b> is the agriculture prize.")
+ key("Jnanpith 60th — R. Vairamuthu (Tamil); Phalke — Anant Nag; Booker — M. John Harrison; International Booker — <i>Taiwan Travelogue</i>; "
      "Nobel Peace — Navi Pillay; Nobel Literature — Anne Carson; World Food Prize — Huub Lelieveld; Padma 2026 = 131 awards.",
      "Most likely to be asked")
)),

S("ca-sports", "Sports", (
plain("Learn the <b>winner, runner-up and venue</b> of each big event, and India's <b>medal tally and rank</b> at multi-sport games.")
+ h("Multi-sport games")
+ table(["Event", "Where / when", "India"],
  ["<b>Commonwealth Games 2026</b>", "Glasgow (Scotland), ended 2 Aug 2026", "<b>4th</b>, 39 medals (13 gold, 17 silver, 9 bronze); shooting and wrestling were dropped from the Games. First gold: <b>Mirabai Chanu</b> (weightlifting, 48 kg). Australia topped the table"],
  ["<b>Asian Games 2026</b>", "Aichi–Nagoya (Japan), 19 Sept – 4 Oct 2026", "<b>4th</b>, 85 medals (21 gold, 27 silver, 37 bronze) — 2nd-best ever (Hangzhou 2022: 106). China topped the table"],
  ["Asian Games highlights", "—", "Men's hockey gold (beat Malaysia 5–1); <b>women's hockey gold</b> (first since 1982); men's and women's cricket gold; Neeru Dhanda — first Indian woman to win shotgun (trap) gold"],
  ["Future hosting", "—", "<b>CWG 2030: Ahmedabad</b> (awarded Nov 2025). India's 2036 Olympics bid (Ahmedabad) is with the IOC; decision expected 2029"])
+ h("Cricket")
+ table(["Event", "Result"],
  ["<b>Men's T20 World Cup 2026</b> (India and Sri Lanka)", "<b>India</b> beat New Zealand by 96 runs, Ahmedabad, 8 March 2026 — India's 3rd T20 title, first team to win at home. Player of the Tournament: Sanju Samson"],
  ["<b>IPL 2026</b>", "<b>Royal Challengers Bengaluru</b> beat Gujarat Titans (31 May 2026, Ahmedabad) — RCB retained the title"],
  ["Women's T20 World Cup 2026 (England)", "<b>Australia</b> beat England at Lord's — record 7th title"])
+ h("Football, tennis and others")
+ table(["Event", "Result"],
  ["<b>FIFA World Cup 2026</b> (USA, Canada, Mexico; 48 teams for the first time)", "<b>Spain</b> beat Argentina 1–0 (extra time), MetLife Stadium, New Jersey, 19 July 2026. Golden Ball: Rodri; Golden Boot: Kylian Mbappé (first to win it twice)"],
  ["French Open 2026", "Men: Alexander Zverev; Women: Mirra Andreeva"],
  ["Wimbledon 2026", "Men: <b>Jannik Sinner</b>; Women: Linda Nosková"],
  ["US Open 2026 (men)", "Alexander Zverev"],
  ["Hockey World Cup 2026 (Belgium–Netherlands)", "Men: <b>Germany</b> (India 8th); Women: <b>Argentina</b> (India 5th, its best in 52 years)"],
  ["Chess Olympiad 2026 (Samarkand, Uzbekistan)", "India: Open <b>silver</b>, Women <b>bronze</b>; kept the Nona Gaprindashvili Trophy (best combined)"],
  ["World Chess Championship 2026 (Geneva)", "<b>D. Gukesh</b> (India, defending champion) vs <b>Javokhir Sindarov</b> (Uzbekistan), from 24 Nov 2026 — <b>check the result</b>"],
  ["Formula 1 2026", "<b>Kimi Antonelli</b> (Mercedes) — youngest-ever champion at 20"],
  ["Tour de France 2026", "Tadej Pogačar — 5th title, equal to the record"])
+ trap("India's CWG 2026 tally was its <b>lowest in 24 years</b> because shooting and wrestling were dropped. The 2026 Asian Games were in "
       "<b>Aichi–Nagoya</b> (Japan), not China. The FIFA World Cup 2026 had <b>48 teams</b> and three host countries.")
+ key("T20 WC 2026 — India (beat NZ, Ahmedabad); IPL 2026 — RCB; FIFA WC 2026 — Spain (beat Argentina); CWG 2026 Glasgow — India 4th, 39 medals; "
      "Asian Games 2026 Aichi–Nagoya — India 4th, 85 medals (21 gold); CWG 2030 — Ahmedabad.",
      "Most likely to be asked")
)),

S("ca-appointments", "New Appointments", (
plain("Learn <b>who</b> holds the post, <b>which number</b> holder they are (e.g., 27th Navy chief) and <b>whom they replaced</b>.")
+ h("India — constitutional and top posts")
+ table(["Post", "Holder", "Since / note"],
  ["President", "Droupadi Murmu (15th)", "July 2022"],
  ["Vice-President", "C.P. Radhakrishnan", "12 Sept 2025"],
  ["Chief Justice of India (53rd)", "<b>Justice Surya Kant</b>", "24 Nov 2025; retires 9 Feb 2027 — check who is next if the exam is after that"],
  ["Chief Election Commissioner (26th)", "Gyanesh Kumar", "Feb 2025"],
  ["CAG", "K. Sanjay Murthy", "Nov 2024"],
  ["Cabinet Secretary", "T.V. Somanathan", "Term extended by 1 year beyond 30 Aug 2026"],
  ["Foreign Secretary", "Vikram Misri", "Extended to 14 July 2027"])
+ h("Defence chiefs (all changed in 2026)")
+ table(["Post", "Holder", "Since / replaced"],
  ["<b>Chief of Defence Staff</b> (3rd)", "<b>Gen N.S. Raja Subramani</b> (retd)", "End of May 2026; replaced Gen Anil Chauhan"],
  ["<b>Army Chief</b> (31st)", "<b>Gen Dhiraj Seth</b>", "30 June 2026; replaced Gen Upendra Dwivedi"],
  ["<b>Navy Chief</b> (27th)", "<b>Adm Krishna Swaminathan</b>", "31 May 2026; replaced Adm Dinesh K. Tripathi"],
  ["<b>Air Force Chief</b> (29th)", "<b>ACM Ashutosh Dixit</b>", "31 Oct 2026; replaced ACM A.P. Singh"])
+ h("Economy and agriculture")
+ table(["Post", "Holder", "Note"],
  ["Union Agriculture Minister", "<b>Shivraj Singh Chouhan</b>", "Since June 2024"],
  ["<b>ICAR Director General</b> and Secretary, DARE", "<b>Dr Mangi Lal Jat</b>", "Since April 2025 (3-year term)"],
  ["RBI Governor", "Sanjay Malhotra", "New Deputy Governor <b>Rohit Jain</b> (May 2026)"],
  ["<b>NITI Aayog Vice-Chairperson</b>", "<b>Ashok Kumar Lahiri</b>", "From 24 April 2026 (replaced Suman Bery); NITI Aayog reconstituted the same day"],
  ["<b>NITI Aayog CEO</b>", "<b>Anurag Jain</b>", "Took charge 17 Aug 2026 (Nidhi Chhibber held charge Feb–Aug 2026)"],
  ["NABARD Chairman", "Shaji K.V.", "Since Dec 2022"],
  ["SEBI Chairperson", "Tuhin Kanta Pandey", "March 2025"])
+ h("New Chief Ministers after the 2026 Assembly elections (results 4 May 2026)")
+ table(["State", "Chief Minister", "Note"],
  ["<b>West Bengal</b>", "<b>Suvendu Adhikari</b> (BJP)", "First BJP CM of West Bengal; sworn in 9 May 2026"],
  ["<b>Tamil Nadu</b>", "<b>C. Joseph Vijay</b> (TVK)", "Actor; first non-Dravidian-party government in about 60 years; 10 May 2026"],
  ["<b>Kerala</b>", "<b>V.D. Satheesan</b> (Congress, UDF)", "Ended 10 years of LDF rule; 18 May 2026"],
  ["<b>Assam</b>", "Himanta Biswa Sarma (BJP)", "Second term"],
  ["Puducherry", "N. Rangaswamy (AINRC)", "Fifth term; 13 May 2026"])
+ h("International")
+ table(["Post / country", "Holder"],
  ["UN Secretary-General", "<b>Not yet chosen</b> — António Guterres's term ends 31 Dec 2026; check who is selected"],
  ["President, UN General Assembly (81st session)", "<b>Khalilur Rahman</b> (Bangladesh)"],
  ["IMF / World Bank / WTO / WHO / FAO", "Kristalina Georgieva / Ajay Banga / Ngozi Okonjo-Iweala / Tedros Adhanom Ghebreyesus / Qu Dongyu (no change)"],
  ["Hungary — Prime Minister", "Péter Magyar (April 2026; ended Viktor Orbán's 16 years)"],
  ["Brazil — President", "Lula da Silva (re-elected Oct 2026, 4th term)"],
  ["Japan — Prime Minister", "Sanae Takaichi"],
  ["Neighbours", "Bangladesh PM Tarique Rahman, Nepal PM Balen Shah, Myanmar President Min Aung Hlaing — see [[g-neighbours]]"])
+ trap("All four defence posts changed in 2026: CDS <b>Raja Subramani</b>, Army <b>Dhiraj Seth</b>, Navy <b>Krishna Swaminathan</b>, Air Force <b>Ashutosh Dixit</b>. "
       "NITI Aayog's Vice-Chairperson is now <b>Ashok Kumar Lahiri</b>, not Suman Bery.")
+ key("CJI Surya Kant (53rd); CDS Raja Subramani; Army Dhiraj Seth; Navy Krishna Swaminathan; IAF Ashutosh Dixit; ICAR DG M.L. Jat; "
      "NITI VC Ashok Lahiri, CEO Anurag Jain; WB CM Suvendu Adhikari, TN CM Vijay, Kerala CM V.D. Satheesan.",
      "Most likely to be asked")
)),

S("ca-summits", "Summits and Conferences", (
plain("For each summit learn: <b>edition number, host city, theme</b>, and one outcome. India-hosted summits are asked most.")
+ table(["Summit", "Edition / venue / date", "Theme or outcome"],
  ["<b>BRICS</b> (India chair, 4th time)", "<b>18th</b>, Bharat Mandapam, <b>New Delhi</b>, 12–13 Sept 2026",
   "Theme '<b>Building for Resilience, Innovation, Cooperation and Sustainability</b>' (spells BRICS); vision 'Humanity First'; <b>New Delhi Declaration</b>"],
  ["<b>AI Impact Summit</b>", "New Delhi, Feb 2026", "First global AI summit in the Global South; <b>New Delhi Declaration on AI Impact</b>"],
  ["<b>G7</b>", "52nd, <b>Évian-les-Bains, France</b>, 15–17 June 2026", "India attended as a partner; PM proposed <b>IMPACT</b> (connectivity and trade partnership)"],
  ["<b>SCO</b>", "26th, <b>Bishkek, Kyrgyzstan</b>, 31 Aug – 1 Sept 2026 (SCO's 25th year)", "<b>Bishkek Declaration</b>; next chair Pakistan"],
  ["<b>ASEAN–India / East Asia Summit</b>", "23rd ASEAN–India and 21st EAS, <b>Manila</b>, Nov 2026 (Philippines chair)", "ASEAN 2026 theme 'Navigating Our Future, Together'"],
  ["<b>Quad Leaders</b>", "<b>Manila</b>, 17 Nov 2026", "Maritime surveillance, AI, undersea cables"],
  ["<b>G20</b>", "21st, <b>Miami (USA)</b>, 14–15 Dec 2026", "US presidency — <b>check the outcome</b>"],
  ["<b>APEC</b>", "Shenzhen, China, Nov 2026", "Next host Vietnam (India is not an APEC member)"],
  ["<b>NATO</b>", "Ankara, Türkiye, 7–8 July 2026", "Ankara Summit Declaration; 32 members"],
  ["<b>CHOGM</b>", "28th, St John's, <b>Antigua and Barbuda</b>, Nov 2026", "Commonwealth heads of government"],
  ["Raisina Dialogue", "11th, New Delhi, March 2026", "Chief guest: Finland's President Alexander Stubb"],
  ["WEF Davos", "56th, Jan 2026", "Theme 'A Spirit of Dialogue'"])
+ h("Environment and agriculture conferences (most relevant for ICAR)")
+ table(["Conference", "Where / when", "Outcome"],
  ["<b>COP31</b> (UN climate, UNFCCC)", "<b>Antalya, Türkiye</b>, 9–22 Nov 2026 (longest COP ever)",
   "Main cover text ('Antalya Pact') <b>rejected</b>; a Climate Finance Work Programme adopted; agriculture talks collapsed. <b>COP32: Ethiopia, 2027</b>. (COP30 was Belém, Brazil, 2025)"],
  ["<b>CBD COP17</b> (biodiversity)", "<b>Yerevan, Armenia</b>, Oct 2026", "'Yerevan Pathway' — first review of the Kunming–Montreal biodiversity framework"],
  ["<b>UNCCD COP17</b> (desertification)", "<b>Ulaanbaatar, Mongolia</b>, Aug 2026", "Rangelands initiative, Global Pastoralist Declaration (fits the 2026 International Year of Rangelands and Pastoralists)"])
+ trap("BRICS 2026 was in <b>New Delhi</b>, not Kazan (2024) or Rio (2025). COP31 was in <b>Türkiye</b> (Antalya), with Australia leading the negotiations; "
       "COP32 goes to <b>Ethiopia</b>. The SCO summit was in <b>Bishkek</b>.")
+ key("BRICS 18th — New Delhi, Sept 2026; G7 — Évian (France); SCO — Bishkek; Quad and ASEAN — Manila; G20 — Miami (Dec 2026); "
      "COP31 — Antalya (Türkiye); CBD COP17 — Yerevan; UNCCD COP17 — Ulaanbaatar; COP32 — Ethiopia.",
      "Most likely to be asked")
)),

S("ca-days", "Important Days and 2026 Themes", (
plain("Day questions ask the <b>date</b>, and sometimes the <b>theme</b> or the person the day honours. Agriculture and environment days "
      "matter most for ICAR.")
+ table(["Day", "Date", "2026 theme / note"],
  ["World Pulses Day", "10 Feb", "'Pulses of the world: From Modesty to Excellence'"],
  ["National Science Day", "28 Feb", "C.V. Raman Effect (1928); theme 'Women in Science: Catalysing Viksit Bharat'"],
  ["World Wildlife Day", "3 March", "'Medicinal and Aromatic Plants: Conserving Health, Heritage and Livelihoods'"],
  ["World Water Day", "22 March", "'Water and Gender'"],
  ["Earth Day", "22 April", "'Our Power, Our Planet'"],
  ["International Day of Plant Health", "12 May", "'Plant Biosecurity for Food Security'"],
  ["World Bee Day", "20 May", "Birthday of Anton Janša (Slovenia); 'Bee together for people and the planet'"],
  ["International Day for Biological Diversity", "22 May", "'Acting locally for global impact'"],
  ["World Milk Day", "1 June", "'Celebrating Women Farmers'"],
  ["<b>World Environment Day</b>", "5 June", "Host <b>Azerbaijan</b>; focus on climate change"],
  ["National Statistics Day", "29 June", "Birthday of <b>P.C. Mahalanobis</b>"],
  ["<b>NABARD Foundation Day</b>", "12 July", "Founded 1982"],
  ["<b>ICAR Foundation Day</b>", "16 July", "Founded 1929 (as the Imperial Council of Agricultural Research)"],
  ["World Ozone Day", "16 Sept", "Montreal Protocol (1987); 'Global Action for a Cooler Planet'"],
  ["<b>World Food Day</b>", "16 Oct", "FAO's founding day (1945)"],
  ["World Fisheries Day", "21 Nov", "—"],
  ["<b>National Milk Day</b>", "26 Nov", "Birthday of Verghese Kurien"],
  ["Constitution Day (Samvidhan Divas)", "26 Nov", "Constitution adopted 1949"],
  ["<b>National Agricultural Education Day</b>", "3 Dec", "Birthday of Dr Rajendra Prasad (first Union Agriculture Minister)"],
  ["<b>World Soil Day</b>", "5 Dec", "First official in 2014; birthday of Thailand's King Bhumibol"],
  ["<b>Kisan Diwas</b> (National Farmers' Day)", "23 Dec", "Birthday of Chaudhary Charan Singh (5th PM)"])
+ h("UN International Years")
+ table(["Year", "Theme"],
  ["<b>2026</b>", "<b>International Year of the Woman Farmer</b>; <b>International Year of Rangelands and Pastoralists</b>"],
  ["2027", "International Year of Sustainable and Resilient Tourism"],
  ["Earlier (often asked)", "2023 Millets (India's proposal); 2024 Camelids; 2025 Cooperatives; 2015 Soils; 2016 Pulses"])
+ trap("National Milk Day (<b>26 Nov</b>, Kurien) is different from World Milk Day (<b>1 June</b>, FAO). Kisan Diwas honours <b>Charan Singh</b>; "
       "Agricultural Education Day honours <b>Rajendra Prasad</b>.")
+ key("World Food Day 16 Oct; World Soil Day 5 Dec; Kisan Diwas 23 Dec; ICAR Day 16 July; NABARD Day 12 July; National Milk Day 26 Nov; "
      "World Environment Day 2026 host Azerbaijan; 2026 = International Year of the Woman Farmer and of Rangelands and Pastoralists.",
      "Most likely to be asked")
)),
]
