"""Current affairs — January and February 2026.

Researched 3 Dec 2026 from PIB, newsonair / DD News, PRS India (Budget and 16th Finance Commission), MoSPI releases as reported
by ThePrint / Business Standard, RBI MPC coverage, ISRO, NASA/ESA, WMO/Copernicus, FAO/UNESCO/WHO day pages, Wikipedia event
pages, and the Drishti IAS / Adda247 monthly compilations (used as leads). Details that could not be confirmed were left out;
where sources disagree the text says 'about' or gives both figures.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

# ---------------------------------------------------------------------------------------------------------------------------
# JANUARY 2026
# ---------------------------------------------------------------------------------------------------------------------------

JAN_SECTIONS = [

S("c-jan-national", "January 2026 — National", (
plain("January's big national stories: India took the <b>BRICS chair</b> (1 Jan), the first <b>Vande Bharat Sleeper</b> train began (17 Jan), "
      "the <b>77th Republic Day</b> had two EU leaders as chief guests and the theme of <b>150 years of Vande Mataram</b>, and the "
      "<b>Padma awards 2026</b> (131) were announced. Maharashtra Deputy CM <b>Ajit Pawar</b> died in a plane crash on 28 Jan.")
+ h("India becomes BRICS chair (1 January)")
+ p("India took over the BRICS chair from Brazil on <b>1 January 2026</b> — its <b>4th</b> time (earlier 2012, 2016, 2021). On <b>13 January</b> "
    "External Affairs Minister <b>S. Jaishankar</b> launched the logo, theme and website in New Delhi. The theme is "
    "'<b>Building for Resilience, Innovation, Cooperation and Sustainability</b>' — the first letters spell BRICS. The logo is a <b>lotus</b> with "
    "'Namaste' at its centre and petals in the members' colours; it was chosen through a MyGov contest. The summit was held in New Delhi on 12–13 Sept 2026.")
+ ul("BRICS began as BRIC (2006 ministers' meeting, first summit 2009 in Yekaterinburg); South Africa joined in 2010 (BRICS).",
     "Members since 2024–25 include Egypt, Ethiopia, Iran, UAE and Indonesia. Its bank, the New Development Bank, is in Shanghai.")
+ h("First Vande Bharat Sleeper (17 January)")
+ p("PM <b>Narendra Modi</b> flagged off India's first <b>Vande Bharat Sleeper</b> train, <b>Howrah–Kamakhya (Guwahati)</b>, from <b>Malda Town</b> "
    "(West Bengal) on 17 Jan. It has <b>16 coaches</b> and about <b>823 berths</b>. Regular runs began on 22–23 Jan. The PM also flagged off four "
    "<b>Amrit Bharat Express</b> trains. Until now Vande Bharat trains had only chair cars, for day journeys.")
+ h("77th Republic Day (26 January)")
+ p("The chief guests were <b>António Costa</b> (President of the European Council) and <b>Ursula von der Leyen</b> (President of the European "
    "Commission) — the EU's two top leaders. The theme was <b>150 years of 'Vande Mataram'</b> (written by Bankim Chandra Chatterjee in 1875). "
    "There were 30 tableaux (17 states/UTs, 13 ministries); the tri-services tableau was 'Operation Sindoor: Victory through Jointness'. "
    "The Army showed a 'battle array' for the first time, and a flypast of 29 aircraft closed the parade.")
+ table(["Republic Day award (announced 28 Jan)", "Winner"],
  ["Best Services marching contingent", "<b>Indian Navy</b>"],
  ["Best CAPF / auxiliary contingent", "Delhi Police"],
  ["Best state tableau", "<b>Maharashtra</b> (Ganeshotsav) 1st; Jammu &amp; Kashmir 2nd; Kerala 3rd"],
  ["Best ministry tableau", "Ministry of Culture ('Vande Mataram')"],
  ["Popular Choice (MyGov poll)", "Tableau: Gujarat; contingents: Assam Regiment and CRPF"])
+ p("<b>Beating Retreat</b> at Vijay Chowk on <b>29 Jan</b> closed the celebrations with only Indian tunes.")
+ h("Padma awards 2026 (announced 25 January)")
+ p("<b>131</b> awards: <b>5 Padma Vibhushan, 13 Padma Bhushan, 113 Padma Shri</b>; 16 posthumous. Three of the five Padma Vibhushan "
    "winners are from Kerala. The Padma Bhushan and Padma Shri names are in this month's Awards section.")
+ table(["Padma Vibhushan 2026", "Field"],
  ["<b>Dharmendra</b> (posthumous)", "Art — Hindi film actor"],
  ["<b>V.S. Achuthanandan</b> (posthumous)", "Public affairs — former Kerala CM"],
  ["Justice <b>K.T. Thomas</b>", "Public affairs — former Supreme Court judge (Kerala)"],
  ["<b>N. Rajam</b>", "Art — Hindustani violinist"],
  ["<b>P. Narayanan</b>", "Literature and education (Kerala)"])
+ h("Gallantry awards (25 January)")
+ p("70 armed forces personnel were honoured (6 posthumously). <b>Group Captain Shubhanshu Shukla</b> got the <b>Ashoka Chakra</b> (highest "
    "peacetime gallantry award) for the Axiom-4 mission to the International Space Station (2025). <b>3 Kirti Chakra</b> (incl. Gp Capt Prasanth "
    "Balakrishnan Nair, another Gaganyaan astronaut-designate) and <b>13 Shaurya Chakra</b> were given.")
+ h("Other national news")
+ table(["Date", "News"],
  ["21 Jan", "Cabinet approved <b>₹5,000 crore equity</b> for <b>SIDBI</b> (Small Industries Development Bank of India; set up 1990, HQ Lucknow) in three tranches, to lend more to MSMEs"],
  ["21 Jan", "Cabinet extended <b>Atal Pension Yojana</b> to <b>2030-31</b> (pension ₹1,000–5,000 a month from age 60; run by PFRDA; started 2015; 8.6 crore+ subscribers)"],
  ["19 Jan", "<b>Nitin Nabin</b> elected <b>BJP National President</b>"],
  ["23 Jan", "<b>Parakram Diwas</b> — Netaji's 129th birth anniversary; main event at <b>Sri Vijaya Puram</b> (Andaman &amp; Nicobar)"],
  ["25 Jan", "16th <b>National Voters' Day</b>, theme '<b>My India, My Vote</b>'; President Murmu chief guest"],
  ["28 Jan", "Maharashtra Deputy CM <b>Ajit Pawar</b> (66) killed with four others when a Learjet 45 crashed at <b>Baramati</b>. <b>Sunetra Pawar</b> then became Maharashtra's first woman Deputy CM"],
  ["8–11 Jan", "<b>Somnath Swabhiman Parv</b> (Gujarat) — 1,000 years since Mahmud of Ghazni's attack on Somnath (1026)"])
+ h("Supreme Court in January")
+ table(["Date", "Case", "Ruling"],
  ["5 Jan", "2020 Delhi riots (Gulfisha Fatima case)", "Bail <b>denied</b> to Umar Khalid and Sharjeel Imam; five co-accused got bail"],
  ["13 Jan", "Section 17A, Prevention of Corruption Act", "<b>Split verdict</b> on prior sanction before probing officials — sent to a larger bench"],
  ["16 Jan", "Student suicides (Amit Kumar case)", "Nation-wide mental-health directions for colleges, under <b>Article 142</b>"],
  ["30 Jan", "Jaya Thakur case", "<b>Menstrual health is part of the right to life (Article 21)</b>; free sanitary pads and toilets in schools"],
  ["30 Jan", "UGC Regulations 2026 (caste discrimination)", "Put on hold and referred to a 3-judge bench"])
+ trap("Republic Day 2026 had <b>two</b> chief guests (Costa and von der Leyen, both EU). The Padma Vibhushan list has <b>Dharmendra</b>; "
       "Mammootty got the <b>Padma Bhushan</b>. Shubhanshu Shukla got the <b>Ashoka Chakra</b> (peacetime), not the Param Vir Chakra (wartime).")
+ key("BRICS chair 1 Jan 2026 (4th time), theme 'Building for Resilience, Innovation, Cooperation and Sustainability', lotus logo; "
      "first Vande Bharat Sleeper Howrah–Kamakhya, flagged off from Malda 17 Jan; Republic Day 77th, chief guests Costa and von der Leyen, theme 150 years of Vande Mataram; "
      "best tableau Maharashtra, best contingent Navy; Padma 2026 = 131 (5/13/113); Ashoka Chakra — Shubhanshu Shukla; "
      "Voters' Day theme 'My India, My Vote'; SIDBI ₹5,000 crore equity; APY to 2030-31; Ajit Pawar died 28 Jan (Baramati); BJP president Nitin Nabin.",
      "Most likely to be asked")
)),

S("c-jan-economy", "January 2026 — Economy, Banking and Business", (
plain("January brought the <b>first advance estimate</b> of GDP for 2025-26 (7.4%), the <b>Economic Survey</b> (29 Jan), the conclusion of the "
      "<b>India–EU free trade agreement</b> (27 Jan), record <b>forex reserves</b>, and very low inflation. There was no RBI policy meeting in January.")
+ h("Economic Survey 2025-26 (29 January)")
+ p("Finance Minister <b>Nirmala Sitharaman</b> tabled the Survey on <b>29 January</b>. It is prepared by the Economic Division of the Finance "
    "Ministry under the <b>Chief Economic Adviser, V. Anantha Nageswaran</b>.")
+ table(["Item", "Survey figure"],
  ["GDP growth 2026-27 (projection)", "<b>6.8–7.2%</b>"],
  ["GDP growth 2025-26", "7.4% (first advance estimate)"],
  ["India's potential growth", "Raised to about <b>7%</b> (from about 6.5%)"],
  ["Inflation, April–Dec 2025", "Average CPI <b>1.7%</b> — the lowest in the series; a 'Goldilocks' phase (good growth, low inflation)"],
  ["Banks", "Gross NPA <b>2.2%</b>, net NPA 0.5% (Sept 2025)"],
  ["Exports", "Record <b>$825.3 billion</b> in 2024-25"],
  ["Tone", "'Steady growth amid global uncertainty, requiring caution, but not pessimism'"])
+ ul("The first Economic Survey was presented in 1950-51; since 1964 it comes a day or two before the Budget.")
+ h("GDP: first advance estimate (7 January)")
+ p("The National Statistics Office put real GDP growth for 2025-26 at <b>7.4%</b> (2024-25: 6.5%) and nominal growth at <b>8.0%</b> — below the "
    "Budget's 10.1% assumption. This was the last estimate on the old <b>2011-12</b> base; the 27 Feb estimate used the new 2022-23 base.")
+ h("India–EU free trade agreement concluded (27 January)")
+ p("At the <b>16th India–EU Summit</b> in New Delhi, India and the European Union announced the <b>conclusion of talks</b> on a free trade "
    "agreement (FTA). PM Modi called it the '<b>mother of all deals</b>' — India's largest FTA. Talks began in <b>2007</b>, stopped in 2013 and "
    "restarted in 2022. Tariffs will be cut on about 96.6% of EU exports to India by value; <b>dairy and cereals are kept out</b>. "
    "It still has to be signed and ratified. The summit also signed a <b>Security and Defence Partnership</b> and adopted a joint agenda 'Towards 2030'.")
+ h("Data released in January")
+ table(["Indicator", "Figure", "Released"],
  ["GST collection, Dec 2025", "<b>₹1.75 lakh crore</b> gross (+6.1%)", "1 Jan"],
  ["CPI inflation, Dec 2025", "<b>1.33%</b> — below RBI's 2% lower limit for the 4th month; last reading on base 2012", "12 Jan"],
  ["WPI inflation, Dec 2025", "<b>0.83%</b> (positive after two months of deflation)", "14 Jan"],
  ["IIP (factory output), Dec 2025", "<b>7.8%</b> — a 26-month high (manufacturing 8.1%)", "28 Jan"],
  ["Forex reserves", "Record <b>$709.4 billion</b> (week to 23 Jan); about $724 billion a week later", "Weekly (RBI)"])
+ h("RBI policy position")
+ p("The MPC had cut the <b>repo rate</b> by 0.25 points to <b>5.25%</b> in <b>December 2025</b> (total cut in 2025: 1.25 points). "
    "There was no meeting in January; the next was 4–6 February 2026 (see February).")
+ h("Reports and India's rank")
+ table(["Report", "Publisher", "India / headline"],
  ["<b>IMF World Economic Outlook Update</b> (19 Jan)", "IMF", "India 2025-26 growth raised to <b>7.3%</b>; 6.4% for 2026-27; world 3.3% in 2026"],
  ["Global Economic Prospects (Jan)", "World Bank", "India 2025-26 growth 7.2%"],
  ["<b>Henley Passport Index</b> 2026 (14 Jan)", "Henley &amp; Partners", "India <b>80th</b> (up from 85th), 55 visa-free destinations; Singapore 1st"],
  ["<b>Global Risks Report</b> 2026 (21st edition)", "World Economic Forum", "Top risk for 2026: <b>geoeconomic confrontation</b>; top 10-year risk: extreme weather"])
+ h("Business and banking")
+ ul("<b>Arijit Basu</b> became part-time chairman of IndusInd Bank (end of January).",
     "Eternal (Zomato's parent): <b>Albinder Dhindsa</b> to succeed founder Deepinder Goyal as CEO from 1 Feb.",
     "India took the chair of the <b>Kimberley Process</b> (rough-diamond certification scheme) for 2026.")
+ trap("The Economic Survey projected <b>6.8–7.2%</b> for 2026-27; 7.4% is the 2025-26 advance estimate. The India–EU FTA was "
       "<b>concluded</b>, not yet signed or in force. CPI 1.33% was the last on the <b>2012</b> base.")
+ key("Economic Survey 29 Jan, CEA V. Anantha Nageswaran, FY27 growth 6.8–7.2%, potential growth ~7%; first advance estimate FY26 7.4%; "
      "India–EU FTA concluded 27 Jan at 16th summit ('mother of all deals'; talks since 2007; dairy excluded); CPI Dec 2025 1.33%; WPI 0.83%; IIP 7.8%; "
      "forex record $709 bn; repo 5.25% (Dec 2025 cut); IMF India 7.3%; Henley passport rank 80th; WEF top risk geoeconomic confrontation.",
      "Most likely to be asked")
)),

S("c-jan-intl", "January 2026 — International", (
plain("The month opened with the <b>US capture of Venezuela's President Maduro</b> (3 Jan) and a US decision to leave <b>66 international "
      "organisations</b>. India hosted Germany's Chancellor, the UAE President and the EU's leaders. Davos (19–23 Jan) saw Trump launch a "
      "'<b>Board of Peace</b>'.")
+ h("US operation in Venezuela (3 January)")
+ p("US forces struck Caracas and captured President <b>Nicolás Maduro</b> and his wife, flying them to New York to face drug-trafficking "
    "('narco-terrorism') charges. Vice-President <b>Delcy Rodríguez</b> took over. Venezuela has the world's largest proven oil reserves.")
+ h("US leaves 66 international bodies (7 January)")
+ p("A Trump memorandum took the US out of <b>66 organisations</b> (31 UN, 35 others), including the <b>UNFCCC</b>, <b>IPCC</b>, UNFPA, IRENA, IUCN "
    "and the India-led <b>International Solar Alliance</b> (HQ Gurugram; started by India and France in 2015). The US also completed its exit "
    "from the <b>WHO</b> in January, one year after giving notice.")
+ h("World Economic Forum, Davos (19–23 January)")
+ p("The <b>56th</b> annual meeting at Davos-Klosters (Switzerland) had the theme '<b>A Spirit of Dialogue</b>'. India sent its largest-ever "
    "delegation: Union ministers <b>Ashwini Vaishnaw, Shivraj Singh Chouhan, Pralhad Joshi, K. Ram Mohan Naidu</b>, several Chief Ministers and "
    "100+ CEOs. On <b>22 Jan</b> at Davos, US President <b>Trump</b> signed the charter of his '<b>Board of Peace</b>' (born from the Gaza peace "
    "plan; he is its chair). About 20 countries joined, including Pakistan, Saudi Arabia and the UAE; <b>India did not sign</b> but kept the "
    "invitation under study.")
+ ul("WEF: founded 1971 by Klaus Schwab; HQ Cologny, Geneva.")
+ h("Leaders in India")
+ table(["Date", "Visit", "Outcome"],
  ["12–13 Jan", "German Chancellor <b>Friedrich Merz</b> (first India visit) — Ahmedabad and Bengaluru",
   "About 27 MoUs and announcements: defence, critical minerals, AI, health; visited Sabarmati Ashram and the kite festival. 75 years of ties, 25 of strategic partnership"],
  ["19 Jan", "UAE President <b>Sheikh Mohamed bin Zayed</b>",
   "Letter of intent on a <b>Strategic Defence Partnership</b>; UAE role in <b>Dholera</b> SIR (Gujarat); LNG deal (ADNOC Gas–HPCL); aim to double trade to <b>$200 billion by 2032</b>"],
  ["25–27 Jan", "EU leaders <b>António Costa</b> and <b>Ursula von der Leyen</b>",
   "Republic Day chief guests; <b>16th India–EU Summit</b> (27 Jan): FTA concluded, Security and Defence Partnership"])
+ h("Global bodies and elections")
+ table(["Item", "Detail"],
  ["UN Security Council", "New non-permanent members for 2026–27 from 1 Jan: <b>Bahrain, Colombia, DR Congo, Latvia, Liberia</b>"],
  ["Uganda election (15 Jan)", "<b>Yoweri Museveni</b> re-elected for a 7th term"],
  ["Pravasi Bharatiya Divas", "No convention in 2026 — it is held every two years; the 18th was in Bhubaneswar (Jan 2025), the 19th is due in 2027"])
+ trap("The US left the <b>International Solar Alliance</b>, which India co-founded — ISA's HQ is in <b>Gurugram</b>. "
       "Davos 2026 was the <b>56th</b> meeting. India was invited to the Board of Peace but <b>did not join</b> in January.")
+ key("3 Jan US captured Maduro (Venezuela); 7 Jan US exits 66 bodies incl. UNFCCC, IPCC, ISA; WEF 56th Davos 19–23 Jan, 'A Spirit of Dialogue'; "
      "Board of Peace charter 22 Jan, Trump chair, India stayed out; Merz visit 12–13 Jan (Ahmedabad); UAE President 19 Jan, $200 bn trade target by 2032; "
      "16th India–EU Summit 27 Jan; new UNSC members Bahrain, Colombia, DR Congo, Latvia, Liberia.",
      "Most likely to be asked")
)),

S("c-jan-scitech", "January 2026 — Science, Technology and Defence", (
plain("ISRO began 2026 with a failure: <b>PSLV-C62</b> was lost on 12 Jan. DRDO ran a long <b>scramjet</b> ground test and an <b>MPATGM</b> test "
      "against a moving target. The <b>78th Army Day</b> parade was held in <b>Jaipur</b>, and NASA made the first-ever <b>medical evacuation</b> from the ISS.")
+ h("PSLV-C62 / EOS-N1 failure (12 January)")
+ p("The <b>PSLV-C62</b> mission (PSLV-DL version, 64th PSLV flight) lifted off from Sriharikota on 12 Jan but failed because of a problem "
    "near the end of the <b>third stage (PS3)</b> — ISRO chief <b>V. Narayanan</b> spoke of a disturbance in roll rates. The main payload was "
    "<b>EOS-N1 'Anvesha'</b>, a DRDO <b>hyperspectral</b> Earth-observation satellite; about 15 co-passenger satellites (Indian start-ups and "
    "foreign customers, via NSIL) were also lost. A small Spanish re-entry capsule (KID) still sent back some data. It was the <b>second PSLV "
    "failure in a row</b>: PSLV-C61 (EOS-09) failed on 18 May 2025, also in the third stage. Failure committees were set up; ISRO said the cause "
    "was not the same as C61.")
+ ul("PSLV first flew in 1993 (failed); its first success was 1994. Its third stage is a solid-fuel stage.",
     "NSIL (NewSpace India Ltd) is ISRO's commercial arm (2019).")
+ h("Defence tests and events")
+ table(["Date", "Event", "Detail"],
  ["9 Jan", "<b>Scramjet</b> combustor test (DRDO)", "Actively cooled full-scale combustor ran for <b>12+ minutes</b> at DRDL, Hyderabad — for hypersonic cruise missiles"],
  ["11–12 Jan", "<b>MPATGM</b> test", "DRDO's 3rd-generation fire-and-forget <b>Man-Portable Anti-Tank Guided Missile</b> hit a <b>moving</b> target at KK Ranges, Ahilyanagar (Maharashtra)"],
  ["15 Jan", "<b>78th Army Day</b>", "Parade held in <b>Jaipur</b> — the first outside a cantonment; debut of the new <b>Bhairav</b> light commando battalions. Army Day marks Gen K.M. Cariappa taking over as first Indian C-in-C (15 Jan 1949)"],
  ["5 Jan", "ICG <b>Samudra Pratap</b>", "Coast Guard pollution-control vessel commissioned by Defence Minister Rajnath Singh"],
  ["From 17 Jan", "<b>DOSTI-17</b>", "Coast guard exercise of India, Sri Lanka and Maldives, in Malé"],
  ["Jan", "Military Quantum Mission Policy Framework", "Released by CDS Gen Anil Chauhan"],
  ["27 Jan", "Adani Defence–<b>Embraer</b> MoU", "Final assembly line in India for regional transport aircraft"])
+ h("Space and science worldwide")
+ table(["Date", "Event"],
  ["15 Jan", "First-ever <b>medical evacuation from the ISS</b>: SpaceX Crew-11 returned about a month early because of a crew member's (non-emergency) health issue"],
  ["Mid-Jan", "NASA rolled the <b>Artemis II</b> rocket to Pad 39B (the crewed Moon flyby finally launched on 1 April 2026)"],
  ["14 Jan", "<b>Copernicus</b>: 2025 was the <b>3rd-warmest year</b> on record (+1.47 °C over pre-industrial); 2024 is still the warmest. WMO: about +1.44 °C"])
+ h("Technology in India")
+ ul("<b>Tamil Nadu</b> and <b>Sarvam AI</b> announced a 'sovereign AI park' in Chennai (about ₹10,000 crore).",
     "CSIR-NPL (New Delhi) marked its 80th Foundation Day (5 Jan) with a National Environmental Standard Laboratory to certify pollution-monitoring devices.",
     "Vande Bharat Sleeper — first sleeper version of India's semi-high-speed train (see National).")
+ trap("PSLV-C62 failed in the <b>third</b> stage, like C61. Army Day is <b>15 Jan</b> (Cariappa); the 2026 parade was in <b>Jaipur</b> "
       "(2025 Pune, 2024 Lucknow, 2023 Bengaluru). Some compilations list the Pralay salvo, Pinaka LRGR and K-4 tests as January — they were in <b>late December 2025</b>.")
+ key("PSLV-C62 failed 12 Jan, PS3 stage, payload EOS-N1 'Anvesha' (DRDO hyperspectral), 2nd failure in a row after C61 (May 2025); "
      "scramjet 12+ min test DRDL Hyderabad; MPATGM moving-target test Ahilyanagar; 78th Army Day Jaipur, Bhairav battalion; DOSTI-17 in Malé; "
      "first ISS medical evacuation (Crew-11); 2025 = 3rd-warmest year (Copernicus).",
      "Most likely to be asked")
)),

S("c-jan-env", "January 2026 — Environment and Agriculture", (
plain("January was a quieter month for environment news: India reached <b>98 Ramsar sites</b> (announced 31 Jan), <b>184 new crop varieties</b> "
      "were released, and 2026 began as the UN <b>International Year of the Woman Farmer</b>.")
+ h("Two new Ramsar sites — total 98 (31 January)")
+ p("Environment Minister <b>Bhupender Yadav</b> announced two new Ramsar sites just before World Wetlands Day: <b>Patna Bird Sanctuary</b> "
    "(Etah district, <b>Uttar Pradesh</b>) and <b>Chhari-Dhand</b> (Kutch, <b>Gujarat</b> — Gujarat's only Conservation Reserve). India's total "
    "rose to <b>98</b>, up from 26 in 2014. (Sites 95 and 96 — Siliserh Lake, Rajasthan, and Kopra Jalashay, Chhattisgarh's first — were added in December 2025.)")
+ ul("Ramsar Convention: signed 1971 at Ramsar, Iran; India joined in 1982; first Indian sites Chilika (Odisha) and Keoladeo (Rajasthan).",
     "Tamil Nadu has the most Ramsar sites in India; Sundarbans is the largest.")
+ h("Agriculture")
+ table(["Date", "News"],
  ["4 Jan", "Agriculture Minister <b>Shivraj Singh Chouhan</b> released <b>184 crop varieties</b> of 25 crops (122 cereal, 24 cotton, 13 oilseed varieties and others), developed by ICAR, agricultural universities and private firms"],
  ["5 Jan", "India's first commercial <b>warm-water trout farm</b> (recirculating aquaculture) opened near Hyderabad by Fisheries Minister Rajiv Ranjan (Lalan) Singh"],
  ["7 Jan", "Nitin Gadkari: India first to make <b>bio-bitumen</b> (road binder) commercially from <b>paddy straw</b> — CSIR-CRRI and CSIR-IIP technology; a use for stubble that is now burnt"],
  ["Jan", "2026 is the UN <b>International Year of the Woman Farmer</b> (FAO leads; launched in Rome, Dec 2025) and the <b>International Year of Rangelands and Pastoralists</b>"])
+ h("New species")
+ table(["Species", "Where"],
  ["<i>Lepidocampa sikkimensis</i> (wingless soil arthropod)", "Near Ravangla, Sikkim (Zoological Survey of India)"],
  ["<i>Calamaria mizoramensis</i> (reed snake)", "Mizoram"],
  ["<i>Leptobrachium somani</i> and <i>L. mechuka</i> (frogs)", "Arunachal Pradesh"],
  ["<i>Gegeneophis valmiki</i> (caecilian — legless amphibian)", "Western Ghats, Maharashtra"])
+ h("Climate")
+ p("Copernicus (EU) said <b>2025</b> was the <b>3rd-warmest year</b> on record, and 2023–25 was the first three-year period averaging more than "
    "1.5 °C above pre-industrial levels. The last 11 years are the 11 warmest.")
+ trap("The copra MSP for the 2026 season was approved in <b>December 2025</b>, not January. Patna Bird Sanctuary is in <b>Uttar Pradesh</b> (Etah), "
       "not Bihar.")
+ key("Ramsar sites 98 — Patna Bird Sanctuary (Etah, UP) and Chhari-Dhand (Kutch, Gujarat); 184 crop varieties released 4 Jan; "
      "bio-bitumen from paddy straw; 2026 = International Year of the Woman Farmer and of Rangelands and Pastoralists; 2025 third-warmest year.",
      "Most likely to be asked")
)),

S("c-jan-people", "January 2026 — Awards, Appointments, Deaths and Books", (
plain("January's awards: the <b>Padma awards</b> (25 Jan), gallantry awards, the <b>Golden Globes</b> (11 Jan). Deaths included "
      "<b>Ajit Pawar</b>, <b>Mark Tully</b>, <b>Madhav Gadgil</b> and <b>Suresh Kalmadi</b>.")
+ h("Padma awards 2026 — 131 in all")
+ table(["Category", "Names"],
  ["<b>Padma Vibhushan</b> (5)", "Dharmendra (posth.), V.S. Achuthanandan (posth.), Justice K.T. Thomas, N. Rajam, P. Narayanan"],
  ["<b>Padma Bhushan</b> (13)", "<b>Mammootty</b>, <b>Alka Yagnik</b>, Piyush Pandey (posth., ad-man), Shibu Soren (posth.), V.K. Malhotra (posth.), "
   "<b>Uday Kotak</b>, <b>Vijay Amritraj</b> (tennis), Bhagat Singh Koshyari, K.R. Palaniswamy, Nori Dattatreyudu, S.K.M. Maeilanandhan, "
   "Shatavadhani R. Ganesh, Vellappally Natesan"],
  ["Padma Shri (113) — some names", "<b>Rohit Sharma</b>, <b>Harmanpreet Kaur</b>, Savita Punia (hockey), R. Madhavan; agriculture: Dr Ashok Kumar Singh (IARI, Basmati), "
   "Dr P.L. Gautam, Dr K. Ramaswamy (TNAU), Shrirang Devaba Lad ('Dada Lad' cotton technique), Jogesh Deuri (Muga silk)"])
+ h("Other awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Ashoka Chakra</b>", "Gp Capt <b>Shubhanshu Shukla</b>", "Axiom-4 ISS mission; 3 Kirti Chakra and 13 Shaurya Chakra also given"],
  ["<b>83rd Golden Globes</b> (11 Jan)", "Drama film: <i>Hamnet</i>; Comedy/Musical: <i>One Battle After Another</i>", "Director: Paul Thomas Anderson; Animated: <i>KPop Demon Hunters</i>; Cecil B. DeMille Award: Helen Mirren"],
  ["Indira Gandhi Prize for Peace, Disarmament and Development (2025)", "<b>Graça Machel</b> (Mozambique)", "Announced in January"],
  ["Crafoord Prize 2026 (geosciences)", "<b>Veerabhadran Ramanathan</b>", "Indian-origin climate scientist"],
  ["Republic Day parade", "Navy (contingent); Maharashtra (tableau)", "See National"])
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["BJP National President", "<b>Nitin Nabin</b>", "Elected 19 Jan"],
  ["Chairman, Atomic Energy Regulatory Board (AERB)", "<b>A.K. Balasubrahmanian</b>", "From 1 Jan"],
  ["Maharashtra Deputy CM", "<b>Sunetra Pawar</b>", "First woman to hold the post, after Ajit Pawar's death"],
  ["Uganda President", "Yoweri Museveni", "7th term"],
  ["Venezuela (acting)", "Delcy Rodríguez", "After Maduro's capture"])
+ h("Deaths")
+ table(["Date", "Person", "Known for"],
  ["6 Jan", "<b>Suresh Kalmadi</b> (81)", "Former Union minister; IOA president 1996–2012; 2010 Commonwealth Games organiser"],
  ["7 Jan", "<b>Madhav Gadgil</b> (83)", "Ecologist; led the <b>Western Ghats Ecology Expert Panel</b> (2010–11); Tyler Prize 2015"],
  ["10 Jan", "Davinder Singh Garcha (73)", "Hockey — 1980 Moscow Olympics gold"],
  ["11 Jan", "Prashant Tamang (43)", "Winner of Indian Idol 3"],
  ["25 Jan", "<b>Sir Mark Tully</b> (90)", "BBC's 'voice of India'; Padma Bhushan"],
  ["25 Jan", "Inderjit Singh Bindra (84)", "BCCI president 1993–96"],
  ["28 Jan", "<b>Ajit Pawar</b> (66)", "Deputy CM of Maharashtra — plane crash at Baramati"],
  ["28 Jan", "Fr Thomas Kunnunkal (99)", "Former CBSE chairman"],
  ["Jan", "Louis Brus", "Nobel Chemistry 2023 (quantum dots)"],
  ["6 Jan", "Béla Tarr", "Hungarian film director"],
  ["30 Jan", "Catherine O'Hara", "Canadian-American actor"])
+ h("Books")
+ ul("Education Minister <b>Dharmendra Pradhan</b> released <b>55 works in classical languages</b> (6 Jan), including a Thirukkural series in sign language.",
     "<i>Agni Sarassulo Vikasinchina Kamalam</i> — Telugu biography of President Droupadi Murmu by <b>Yarlagadda Lakshmi Prasad</b>.")
+ trap("Mammootty and Alka Yagnik got the <b>Padma Bhushan</b>; Dharmendra the <b>Padma Vibhushan</b>; Rohit Sharma and Harmanpreet Kaur the <b>Padma Shri</b>. "
       "Madhav Gadgil chaired the Western Ghats panel; the later panel was chaired by <b>K. Kasturirangan</b>.")
+ key("Padma Vibhushan 2026: Dharmendra, Achuthanandan, K.T. Thomas, N. Rajam, P. Narayanan; Padma Bhushan: Mammootty, Alka Yagnik, Uday Kotak, Vijay Amritraj, Shibu Soren; "
      "Ashoka Chakra Shubhanshu Shukla; Golden Globes — Hamnet, One Battle After Another; Indira Gandhi Peace Prize — Graça Machel; Crafoord — V. Ramanathan; "
      "deaths: Kalmadi, Madhav Gadgil, Mark Tully, Ajit Pawar; BJP president Nitin Nabin.",
      "Most likely to be asked")
)),

S("c-jan-sports", "January 2026 — Sports", (
plain("New Zealand won their <b>first ODI series in India</b>, India won the T20Is 4–1, <b>Carlos Alcaraz</b> completed the career Grand Slam at the "
      "Australian Open, and the <b>Kalinga Lancers</b> won the Hockey India League.")
+ h("Cricket")
+ table(["Event", "Result"],
  ["India vs New Zealand ODIs (11–18 Jan)", "<b>NZ won 2–1</b> — their first ODI series win in India. Player of the series <b>Daryl Mitchell</b> (352 runs). Virat Kohli passed Sangakkara to 2nd in all-time international runs"],
  ["India vs New Zealand T20Is (21–31 Jan)", "<b>India won 4–1</b>; player of the series Suryakumar Yadav"],
  ["Vijay Hazare Trophy 2025-26", "<b>Vidarbha</b> — maiden title (beat Saurashtra)"],
  ["WPL 2026 (4th season, from 9 Jan)", "Navi Mumbai and Vadodara; Nat Sciver-Brunt hit the first WPL century. Final in February"],
  ["U-19 Men's World Cup (from 15 Jan)", "Zimbabwe and Namibia; India won it on 6 Feb (see February)"])
+ h("Tennis — Australian Open (18 Jan – 1 Feb)")
+ table(["Event", "Champion"],
  ["Men's singles", "<b>Carlos Alcaraz</b> (Spain) beat Novak Djokovic — youngest man to complete the <b>career Grand Slam</b> (all four majors)"],
  ["Women's singles", "<b>Elena Rybakina</b> (Kazakhstan) beat Aryna Sabalenka"],
  ["Men's / women's doubles", "Christian Harrison–Neal Skupski / Elise Mertens–Zhang Shuai"],
  ["Mixed doubles", "Olivia Gadecki–John Peers (retained title)"])
+ h("Badminton, chess, hockey and others")
+ table(["Event", "Result"],
  ["India Open Super 750 (New Delhi, 13–18 Jan)", "Men: Lin Chun-yi (Chinese Taipei); Women: <b>An Se-young</b> (Korea); no Indian title"],
  ["Tata Steel Chess (Wijk aan Zee, Netherlands)", "Masters: <b>Nodirbek Abdusattorov</b> (Uzbekistan)"],
  ["<b>Hockey India League</b> (men), final 26 Jan, Bhubaneswar", "<b>Kalinga Lancers</b> beat Ranchi Royals 3–2"],
  ["Women's Hockey India League (Ranchi)", "<b>SG Pipers</b> — first title"],
  ["Khelo India Winter Games (6th), phase 1", "Leh, 20–26 Jan (phase 2 at Gulmarg in Feb); <b>Services</b> top overall"],
  ["Khelo India Beach Games", "Diu (Ghoghla beach)"],
  ["India's 92nd Grandmaster", "Aaryan Varshney (Delhi)"],
  ["ISL 2025-26", "Start confirmed for 14 Feb after long delay (14 teams, single-leg)"])
+ h("Retirements")
+ ul("<b>Saina Nehwal</b> (badminton; London 2012 bronze) announced her retirement.",
     "Usman Khawaja (Australia) retired from Test cricket after the Sydney Ashes Test.")
+ trap("NZ's 2–1 ODI win was their <b>first ODI series win in India</b>; India won the <b>T20Is</b> 4–1. Alcaraz beat <b>Djokovic</b> in the final.")
+ key("NZ won ODI series in India 2–1 (Mitchell); India won T20Is 4–1; AO 2026: Alcaraz (career Slam) and Rybakina; HIL: Kalinga Lancers; "
      "Tata Steel Chess: Abdusattorov; India Open: An Se-young; Vijay Hazare: Vidarbha; Saina Nehwal retired; Khelo India Winter Games Leh/Gulmarg.",
      "Most likely to be asked")
)),

S("c-jan-days", "January 2026 — Important Days", (
plain("January days are mostly Indian national days. Learn the date and whom or what the day honours; the 2026 theme is given where officially announced.")
+ table(["Date", "Day", "2026 note / theme"],
  ["1 Jan", "DRDO Foundation Day", "68th (DRDO set up 1958)"],
  ["1 Jan", "Global Family Day / World Day of Peace", "—"],
  ["4 Jan", "World Braille Day", "Louis Braille's birthday (1809)"],
  ["6 Jan", "National Siddha Day (9th)", "Theme 'Siddha for Global Health'"],
  ["9 Jan", "Pravasi Bharatiya Divas", "Gandhi's return from South Africa (1915); no convention in 2026"],
  ["10 Jan", "World Hindi Day", "First World Hindi Conference, Nagpur, 1975"],
  ["11–17 Jan", "National Road Safety Week (37th)", "'Sadak Suraksha Jeevan Raksha'"],
  ["12 Jan", "National Youth Day", "Swami Vivekananda's birthday (1863)"],
  ["14 Jan", "Armed Forces Veterans' Day (10th)", "Field Marshal K.M. Cariappa retired on 14 Jan 1953"],
  ["15 Jan", "<b>Army Day (78th)</b>", "Parade in <b>Jaipur</b>"],
  ["16 Jan", "National Startup Day", "10 years of Startup India (2016)"],
  ["19 Jan", "NDRF Raising Day (21st)", "NDRF raised 2006"],
  ["23 Jan", "Parakram Diwas", "Netaji Subhas Chandra Bose's 129th birth anniversary"],
  ["24 Jan", "National Girl Child Day; International Day of Education", "—"],
  ["25 Jan", "<b>National Voters' Day (16th)</b>", "Theme '<b>My India, My Vote</b>'; ECI founded 25 Jan 1950"],
  ["25 Jan", "National Tourism Day", "—"],
  ["26 Jan", "<b>Republic Day (77th)</b>; International Customs Day", "Theme: 150 years of Vande Mataram"],
  ["27 Jan", "International Holocaust Remembrance Day", "Liberation of Auschwitz (1945)"],
  ["28 Jan", "Data Privacy Day", "—"],
  ["30 Jan", "<b>Martyrs' Day</b> (Shaheed Diwas)", "Gandhi's death anniversary (1948)"],
  ["30 Jan", "World NTD Day (neglected tropical diseases)", "Theme '<b>Unite. Act. Eliminate.</b>' (WHO)"])
+ trap("Martyrs' Day on 30 Jan honours <b>Gandhi</b>; 23 March honours Bhagat Singh, Rajguru and Sukhdev. National Voters' Day (25 Jan) marks the "
       "<b>Election Commission's</b> founding, observed since 2011.")
+ key("DRDO Day 1 Jan; Youth Day 12 Jan (Vivekananda); Army Day 15 Jan (78th, Jaipur); Startup Day 16 Jan; Parakram Diwas 23 Jan; Girl Child Day 24 Jan; "
      "Voters' Day 25 Jan ('My India, My Vote'); Republic Day 77th; Martyrs' Day 30 Jan; NTD Day 30 Jan ('Unite. Act. Eliminate.').",
      "Most likely to be asked")
)),
]

# ---------------------------------------------------------------------------------------------------------------------------
# FEBRUARY 2026
# ---------------------------------------------------------------------------------------------------------------------------

FEB_SECTIONS = [

S("c-feb-national", "February 2026 — National", (
plain("February began with the <b>Union Budget 2026-27</b> and the <b>16th Finance Commission report</b> (both 1 Feb). Manipur got an elected "
      "government again (4 Feb), new <b>IT Rules</b> on AI content came into force (20 Feb), and India hosted the <b>AI Impact Summit</b> "
      "(see International).")
+ h("16th Finance Commission report tabled (1 February)")
+ p("The report of the <b>16th Finance Commission</b> (chair <b>Arvind Panagariya</b>), covering <b>2026-27 to 2030-31</b>, was tabled with the Budget. "
    "It kept the states' share of central taxes ('vertical devolution') at <b>41%</b> — states had asked for 50%. It added a new criterion, "
    "a state's <b>contribution to GDP</b>, and dropped 'tax and fiscal effort'.")
+ table(["Criterion (how the 41% is shared among states)", "16th FC weight", "15th FC weight"],
  ["Income distance", "42.5%", "45%"], ["Population (2011)", "17.5%", "15%"], ["Demographic performance", "10%", "12.5%"],
  ["Area", "10%", "15%"], ["Forest and ecology", "10%", "10%"], ["<b>Contribution to GDP</b> (new)", "<b>10%</b>", "—"],
  ["Tax and fiscal effort", "dropped", "2.5%"])
+ ul("Biggest shares: <b>Uttar Pradesh 17.62%</b>, Bihar 9.95%, Madhya Pradesh 7.35%, West Bengal 7.22%, Maharashtra 6.44%.",
     "Grants: total about ₹9.47 lakh crore, mostly for <b>local bodies</b> (rural and urban) and disaster management. <b>Revenue-deficit grants</b> "
     "and state-specific grants were <b>stopped</b>.",
     "Fiscal path: Centre's fiscal deficit down to <b>3.5% of GDP by 2030-31</b>; states capped at <b>3% of GSDP</b>; off-budget borrowing to end.",
     "Static: Finance Commission — <b>Article 280</b>, every five years; 1st FC chair K.C. Neogy (1951); 15th FC chair N.K. Singh.")
+ h("Manipur gets a Chief Minister (4 February)")
+ p("<b>Yumnam Khemchand Singh</b> (BJP) was sworn in as Chief Minister of Manipur, ending <b>President's Rule</b> (Article 356) imposed in February 2025 "
    "after ethnic violence.")
+ h("IT Rules amended for AI and deepfakes (in force 20 February)")
+ p("The <b>IT (Intermediary Guidelines) Amendment Rules, 2026</b> say that <b>AI-generated content must be labelled</b>, and that platforms must remove "
    "unlawful content within <b>3 hours</b> of an official order (earlier 36 hours) — and deepfake or non-consensual intimate images within <b>2 hours</b>.")
+ h("Other national news")
+ table(["Date", "News"],
  ["5 Feb", "Explosion at an illegal <b>rat-hole coal mine</b> in East Jaintia Hills, <b>Meghalaya</b> — at least 18 dead (NGT banned rat-hole mining in 2014)"],
  ["Early Feb", "<b>Frontier Nagaland Territorial Authority</b> — agreement between the Centre, Nagaland and the ENPO for six eastern districts"],
  ["Early Feb", "<b>Coking coal</b> declared a <b>critical mineral</b> under the MMDR Act, 1957"],
  ["Early Feb", "DPIIT revised start-up rules — new <b>deep-tech</b> category"],
  ["Feb", "MHA protocol: when <b>Vande Mataram</b> and Jana Gana Mana are both played, the National Song is played first"],
  ["Mid-Feb", "PM opened <b>Seva Teerth</b>, the new complex for the PMO, National Security Council Secretariat and Cabinet Secretariat — the PMO left South Block"],
  ["Mid-Feb", "Cabinet approved the <b>Urban Challenge Fund</b> (about ₹1 lakh crore; cities must raise at least half the project cost from the market)"],
  ["Mid-Feb", "<b>PM RAHAT</b> — cashless treatment for road-accident victims up to <b>₹1.5 lakh</b> for the first 7 days (Road Transport Ministry)"],
  ["Mid-Feb", "NGT cleared the <b>Great Nicobar</b> project with conditions"],
  ["Feb", "<b>Vibrant Villages Programme-II</b> — 1,954 border villages, ₹6,839 crore till 2028-29"],
  ["~22 Feb", "PM opened the full <b>Namo Bharat</b> (Delhi–Meerut RRTS, about 82 km) and the <b>Meerut Metro</b>"],
  ["~25 Feb", "MHA released <b>PRAHAAR</b> — India's first <b>National Counter-Terrorism Policy and Strategy</b>"],
  ["~25 Feb", "Cabinet approved the <b>Kerala (Alteration of Name) Bill, 2026</b> — Kerala to become '<b>Keralam</b>' (Article 3 procedure)"],
  ["~25 Feb", "Nation-wide free <b>HPV vaccination</b> (against cervical cancer) for 14-year-old girls; Td vaccine replaced TT"],
  ["27 Feb", "Delhi court <b>discharged Arvind Kejriwal</b>, Manish Sisodia and others in the liquor-policy case"],
  ["28 Feb", "<b>9 cheetahs from Botswana</b> reached Kuno National Park (see Environment)"])
+ h("Supreme Court in February")
+ ul("<b>Telecom spectrum</b> belongs to the Union of India and cannot be treated as a company's asset in insolvency (IBC) proceedings.")
+ trap("The 16th FC kept devolution at <b>41%</b> (same as the 15th FC). The new criterion is <b>contribution to GDP</b> (10%). "
       "Finance Commission is under <b>Article 280</b>; Article 3 is for changing a state's <b>name or boundaries</b>.")
+ key("16th FC (Panagariya), 2026-31, tabled 1 Feb: 41% devolution, new 'contribution to GDP' 10%, income distance 42.5%, UP largest share 17.62%, revenue-deficit grants ended; "
      "Manipur CM Yumnam Khemchand Singh 4 Feb (President's Rule ended); IT Rules 2026 in force 20 Feb (AI labels, 3-hour takedown); "
      "Seva Teerth = new PMO; PRAHAAR counter-terror policy; Keralam bill; PM RAHAT ₹1.5 lakh; VVP-II 1,954 villages; coking coal critical mineral.",
      "Most likely to be asked")
)),

S("c-feb-economy", "February 2026 — Economy, Banking and Business (Budget 2026-27)", (
plain("The <b>Union Budget 2026-27</b> came on <b>Sunday, 1 February</b>. The RBI <b>held</b> the repo rate at 5.25% (6 Feb). India launched a new "
      "<b>CPI series (base 2024)</b> on 12 Feb and a new <b>GDP series (base 2022-23)</b> on 27 Feb. India and the US announced a trade deal cutting "
      "US tariffs on Indian goods to 18%.")
+ h("Union Budget 2026-27 — the basics")
+ p("Finance Minister <b>Nirmala Sitharaman</b> presented her <b>9th Budget in a row</b> (a record) — the first prepared at the new <b>Kartavya Bhawan</b>. "
    "It is built on three '<b>kartavya</b>' (duties): (1) accelerate and sustain growth; (2) fulfil people's aspirations and build capacity; "
    "(3) <b>Sabka Saath, Sabka Vikas</b> — access for every family, region and sector.")
+ table(["Item", "Budget 2026-27"],
  ["Total expenditure", "<b>₹53.47 lakh crore</b> (13.6% of GDP), +7.7% over 2025-26 revised"],
  ["Fiscal deficit", "<b>4.3% of GDP</b> (2025-26 revised: 4.4%)"],
  ["Revenue deficit / effective revenue deficit", "1.5% / 0.3% of GDP"],
  ["Capital expenditure", "<b>₹12.2 lakh crore</b> (3.1% of GDP); effective capex about ₹17.15 lakh crore"],
  ["Gross tax revenue", "₹44.04 lakh crore (11.2% of GDP): direct ₹26.97 lakh crore, indirect ₹17.07 lakh crore"],
  ["Net tax to Centre / non-tax revenue", "₹28.67 lakh crore / ₹6.66 lakh crore"],
  ["Tax devolution to states", "₹15.26 lakh crore (plus ₹1.4 lakh crore Finance Commission grants)"],
  ["Market borrowing", "Gross ₹17.2 lakh crore; net ₹11.7 lakh crore"],
  ["Central debt", "<b>55.6%</b> of GDP; target <b>50 ± 1% by 2030-31</b> (debt is now the anchor)"],
  ["Nominal GDP growth assumed", "10%"])
+ h("Biggest allocations")
+ table(["Ministry", "2026-27"],
  ["<b>Defence</b>", "<b>₹7.85 lakh crore</b> — highest of any ministry, up about 15%; ₹1.39 lakh crore for domestic buying"],
  ["Rural Development", "about ₹1.97 lakh crore"],
  ["Agriculture and Farmers Welfare", "<b>₹1,40,529 crore</b>; PM-KISAN ₹63,500 crore; DARE/ICAR ₹9,967 crore (slightly less than 2025-26)"],
  ["Education / Health", "about ₹1.39 lakh crore / about ₹1.07 lakh crore"])
+ h("New schemes and missions (learn the names)")
+ table(["Announcement", "What it is"],
  ["<b>Biopharma SHAKTI</b>", "₹10,000 crore over 5 years for biologics; 3 new NIPERs, 7 upgraded; 1,000+ clinical-trial sites"],
  ["<b>India Semiconductor Mission 2.0</b>", "Next phase — equipment, materials, chip design (Cabinet later approved ₹1.27 lakh crore, July 2026)"],
  ["Electronics Component Manufacturing Scheme", "Outlay raised from ₹22,919 crore to <b>₹40,000 crore</b>"],
  ["<b>Rare Earth Corridors</b>", "Odisha, Kerala, Andhra Pradesh, Tamil Nadu"],
  ["Container Manufacturing Scheme", "₹10,000 crore over 5 years"],
  ["<b>SME Growth Fund</b>", "₹10,000 crore; 'Corporate Mitras' to help small firms"],
  ["<b>CCUS</b> (carbon capture)", "₹20,000 crore over 5 years"],
  ["<b>7 high-speed rail corridors</b>", "Mumbai–Pune, Pune–Hyderabad, Hyderabad–Bengaluru, Hyderabad–Chennai, Chennai–Bengaluru, Delhi–Varanasi, Varanasi–Siliguri"],
  ["Freight and waterways", "New <b>Dankuni–Surat</b> dedicated freight corridor; <b>20 new National Waterways</b> in 5 years, starting with NW-5 (Odisha)"],
  ["City Economic Regions", "₹5,000 crore each over 5 years"],
  ["Textiles", "National Fibre Scheme, Samarth 2.0, Mega Textile Parks; <b>Mahatma Gandhi Gram Swaraj</b> initiative for khadi"],
  ["Health and education", "3 new <b>All India Institutes of Ayurveda</b>; 5 regional medical hubs; NIMHANS-2 in north India; a <b>girls' hostel in every district</b>; AVGC content labs in 15,000 schools"],
  ["Farmers and villages", "<b>Bharat-VISTAAR</b> (AI advice for farmers), Coconut Promotion Scheme, 500 reservoirs for fisheries, <b>SHE-Marts</b> (shops run by women's SHGs)"],
  ["Sports and tourism", "<b>Khelo India Mission</b> (10-year plan); 15 archaeological sites incl. Lothal, Dholavira, Rakhigarhi; 10,000 tourist guides trained"])
+ h("Tax changes")
+ ul("<b>No change in income-tax slabs</b>; the new <b>Income-tax Act, 2025</b> comes into force on <b>1 April 2026</b> (replacing the 1961 Act).",
     "<b>STT</b> (securities transaction tax) raised on futures (0.02% → 0.05%) and options (0.1% → 0.15%).",
     "<b>MAT</b> cut from 15% to 14%; share buybacks taxed as capital gains.",
     "<b>TCS</b> cut to 2% on overseas tour packages and on money sent abroad for education or medical treatment.",
     "Tax holiday till <b>2047</b> for foreign cloud companies using data centres in India; IFSC (GIFT City) tax holiday raised from 10 to 20 years.",
     "Customs: duty on goods imported for personal use cut from 20% to 10%; <b>17 cancer and other drugs</b> made duty-free.",
     "Individual NRIs may hold up to 10% (from 5%) in a listed Indian company through portfolio investment.")
+ h("RBI Monetary Policy (4–6 February)")
+ p("The MPC under Governor <b>Sanjay Malhotra</b> kept the <b>repo rate at 5.25%</b> (unanimous) with a <b>neutral</b> stance. SDF 5.00%; MSF and Bank "
    "Rate 5.50%. It projected 2025-26 GDP growth at 7.4% and inflation at 2.1%, and held back full 2026-27 forecasts until the new CPI and GDP series. "
    "Other steps: <b>collateral-free loans to micro and small enterprises</b> raised from ₹10 lakh to <b>₹20 lakh</b>; a plan to compensate customers up to "
    "<b>₹25,000</b> for small digital frauds.")
+ h("New CPI series — base year 2024 (12 February)")
+ p("MoSPI replaced the 2012 base with <b>2024 = 100</b>. The basket has <b>358 items</b> (308 goods, 50 services), prices from 1,465 rural and 1,395 urban "
    "markets plus 12 online platforms, and 12 divisions. Weights come from the <b>Household Consumption Expenditure Survey 2023-24</b>. "
    "<b>Food and beverages' weight fell to about 36.75%</b> (from 45.86%). The first reading: <b>January 2026 inflation 2.75%</b>.")
+ h("New GDP series — base year 2022-23 (27 February)")
+ p("MoSPI moved the GDP base from <b>2011-12 to 2022-23</b> and released the second advance estimate: real GDP growth for 2025-26 at <b>7.6%</b> "
    "(nominal 8.6%). <b>Q3 (Oct–Dec 2025) grew 7.8%</b>; Q2 was revised to 8.4%. 2024-25 growth on the new base: 7.1%.")
+ h("Trade")
+ table(["Date", "Deal", "Detail"],
  ["2–9 Feb", "<b>India–US trade deal</b>", "US tariff on Indian goods cut to <b>18%</b> (from about 50%); joint statement on an interim framework; sensitive farm items protected"],
  ["Feb", "India–GCC FTA", "Terms of Reference signed; talks to begin"],
  ["Feb", "India–Israel FTA", "First round of talks in New Delhi"],
  ["Feb", "India–France tax treaty", "Protocol amending the 1992 double-taxation convention"])
+ h("Reports and other business news")
+ table(["Item", "Detail"],
  ["<b>Corruption Perceptions Index 2025</b> (Transparency International)", "India <b>91st of 182</b>, score 39 (96th last time); Denmark 1st"],
  ["Network Readiness Index 2025", "India 45th of 127"],
  ["Henley Passport Index (Feb update)", "India 75th"],
  ["<b>National Monetisation Pipeline 2.0</b>", "Launched by the Finance Minister (NITI Aayog); potential about ₹16.7 lakh crore"],
  ["<b>Yantra India Ltd</b>", "Given <b>Miniratna Category-I</b> status (defence PSU, Nagpur)"],
  ["EASE 9.0", "Reform agenda for public sector banks launched"],
  ["RCF", "<b>Shivakumar Subramaniam</b> became CMD of Rashtriya Chemicals and Fertilizers on 13 Feb"])
+ trap("The repo was <b>held</b> at 5.25% in February (the last cut was December 2025). New base years: <b>CPI 2024</b>, <b>GDP 2022-23</b> (WPI is also moving to 2022-23). "
       "Fiscal deficit target is <b>4.3%</b>; 4.4% is 2025-26. ISM 2.0's ₹1.27 lakh crore came later (July); ₹40,000 crore is the electronics components scheme.")
+ key("Budget 1 Feb 2026 (Sunday), Sitharaman's 9th, three kartavya; spending ₹53.47 lakh crore; fiscal deficit 4.3%; capex ₹12.2 lakh crore; debt 55.6% → 50% by 2031; "
      "defence ₹7.85 lakh crore; Biopharma SHAKTI ₹10,000 crore; CCUS ₹20,000 crore; 7 HSR corridors; Dankuni–Surat DFC; no slab change, Income-tax Act 2025 from 1 Apr; STT up; "
      "RBI held repo 5.25% (6 Feb), MSE collateral-free limit ₹20 lakh; CPI base 2024 (358 items, food 36.75%, Jan 2.75%); GDP base 2022-23 (FY26 7.6%, Q3 7.8%); "
      "US tariff on India cut to 18%; CPI (corruption) rank 91.",
      "Most likely to be asked")
)),

S("c-feb-intl", "February 2026 — International", (
plain("India hosted the <b>AI Impact Summit</b> in New Delhi — the first in the series in the Global South. <b>Bangladesh</b> voted (12 Feb) and "
      "<b>Tarique Rahman</b> became PM. The month ended with <b>US–Israeli strikes on Iran</b> (28 Feb) that killed Supreme Leader <b>Ali Khamenei</b>. "
      "India hosted the <b>International Fleet Review</b> and <b>MILAN</b> at Visakhapatnam.")
+ h("India AI Impact Summit (16–20 February, Bharat Mandapam, New Delhi)")
+ p("Organised by MeitY under the IndiaAI Mission, it was the <b>4th</b> summit in the series after <b>Bletchley Park (UK, 2023)</b>, <b>Seoul (2024)</b> "
    "and <b>Paris (2025)</b>, and the first in the Global South (some events ran to 21 Feb). Its three 'sutras' were <b>People, Planet, Progress</b>. "
    "Over 20 heads of state or government came; French President <b>Emmanuel Macron</b> and UN Secretary-General <b>António Guterres</b> spoke at the opening. "
    "Outcome: the non-binding <b>New Delhi Declaration on AI Impact</b>, signed by about 88 countries and bodies (some reports say 89), including the US and China. "
    "PM Modi set out a <b>M.A.N.A.V.</b> vision for human-centred AI. The next summits: <b>Geneva (Switzerland) 2027</b>, then the UAE.")
+ ul("Launched at the summit: <b>Sarvam</b> 30B and 105B models, <b>BharatGen Param2</b> (IIT Bombay-led), health-AI tools SAHI and BODH; "
     "India joined the US-led <b>Pax Silica</b> group on AI and chip supply chains.")
+ h("Bangladesh election (12 February)")
+ p("The <b>BNP</b> (Bangladesh Nationalist Party) won a two-thirds majority (about 210 of 300 seats); <b>Jamaat-e-Islami</b> came second (68). "
    "A referendum held the same day approved the '<b>July Charter</b>' of reforms (a two-house parliament, a 10-year limit on a PM's tenure). "
    "<b>Tarique Rahman</b> (son of Khaleda Zia) was sworn in as Prime Minister on <b>17 February</b>; Lok Sabha Speaker <b>Om Birla</b> represented India. "
    "This was the first election since the 2024 uprising that ended Sheikh Hasina's rule.")
+ h("PM's visits and visitors")
+ table(["Date", "Visit", "Outcome"],
  ["7–8 Feb", "PM Modi to <b>Malaysia</b>", "Comprehensive Strategic Partnership reaffirmed; Malaysia joined the <b>International Big Cat Alliance</b>"],
  ["17–19 Feb", "French President <b>Macron</b> in India (Mumbai, AI Summit, Bengaluru)", "Indo-French centres for AI in health and for digital science; Tata–Airbus <b>H125</b> helicopter line opened at Vemagal (Karnataka); HAMMER munitions joint venture"],
  ["~21 Feb", "Brazil President <b>Lula</b>", "Agreements on <b>critical minerals and rare earths</b>; target $30 billion trade by 2030"],
  ["25–26 Feb", "PM Modi to <b>Israel</b> (2nd visit, after 2017)", "Ties raised to a '<b>Special Strategic Partnership</b>'; Modi received the new <b>Medal of the Knesset</b>"])
+ h("International Fleet Review and MILAN (Visakhapatnam)")
+ p("President <b>Droupadi Murmu</b> reviewed the <b>International Fleet Review 2026</b> on <b>18 Feb</b> from INS Sumedha — India's 3rd IFR (after 2001 and 2016); "
    "about 85 ships, 19 of them foreign. Theme: '<b>United Through Oceans</b>'. Defence Minister Rajnath Singh opened the multinational exercise "
    "<b>MILAN 2026</b> on 19 Feb, with delegations from about 74 countries; it closed aboard INS Vikrant. At the 9th <b>IONS</b> (Indian Ocean Naval Symposium) "
    "Conclave of Chiefs (20 Feb), <b>India took the IONS chair</b>.")
+ h("War and security")
+ table(["Date", "Event"],
  ["5 Feb", "<b>New START</b> — the last US–Russia nuclear arms treaty — expired"],
  ["13–15 Feb", "62nd <b>Munich Security Conference</b>; report titled 'Under Destruction'; EAM Jaishankar attended"],
  ["~19 Feb", "First meeting of Trump's <b>Board of Peace</b> (Gaza) in Washington; India attended as an <b>observer</b>"],
  ["28 Feb", "<b>US and Israel struck Iran</b>; Supreme Leader <b>Ayatollah Ali Khamenei</b> (in power since 1989) was killed; Iran struck back and the IRGC announced closure of the <b>Strait of Hormuz</b> — about half of India's crude imports pass through it"])
+ h("Elections abroad")
+ table(["Country", "Result"],
  ["<b>Japan</b> (8 Feb)", "PM <b>Sanae Takaichi</b>'s LDP won 316 of 465 seats (two-thirds); she was re-elected PM on 18 Feb"],
  ["Thailand (8 Feb)", "<b>Bhumjaithai</b> (PM Anutin Charnvirakul) became the largest party; voters approved drafting a new constitution"],
  ["Portugal (President)", "<b>António José Seguro</b> (Socialist) won the run-off against André Ventura"],
  ["Costa Rica (1 Feb)", "Laura Fernández elected President"],
  ["Barbados (11 Feb)", "Mia Mottley's party won all 30 seats (3rd term)"])
+ note("<b>Raisina Dialogue 2026</b> (11th edition, New Delhi) was held in <b>March</b>, not February — chief guest Finland's President Alexander Stubb. See March.")
+ trap("The AI summit series: Bletchley (2023) → Seoul (2024) → Paris (2025) → <b>New Delhi (2026)</b> → Geneva (2027). Bangladesh's new PM is <b>Tarique Rahman</b> "
       "(BNP), sworn in <b>17 Feb</b> — not Muhammad Yunus, who led the interim government.")
+ key("AI Impact Summit 16–20 Feb, Bharat Mandapam, first in Global South, sutras People-Planet-Progress, New Delhi Declaration (~88 signatories incl. US, China), next Geneva 2027; "
      "Bangladesh poll 12 Feb, BNP two-thirds, Tarique Rahman PM 17 Feb, July Charter referendum passed; IFR 18 Feb Visakhapatnam (3rd IFR), MILAN 2026, India IONS chair; "
      "Modi to Malaysia (7–8 Feb) and Israel (25–26 Feb, Medal of the Knesset); Macron visit; Japan — Takaichi landslide; New START expired 5 Feb; Khamenei killed 28 Feb.",
      "Most likely to be asked")
)),

S("c-feb-scitech", "February 2026 — Science, Technology and Defence", (
plain("A busy month for defence: <b>Agni-3</b> and <b>SFDR</b> tests, a ₹3.6 lakh crore <b>DAC</b> approval (12 Feb), the <b>Fleet Review</b> and MILAN, "
      "the commissioning of <b>INS Anjadip</b>, and many joint exercises. NASA's <b>Artemis II</b> slipped out of February. AI news came from the AI Impact Summit.")
+ h("Missile and weapon tests")
+ table(["Date", "Test", "Detail"],
  ["3 Feb", "<b>SFDR</b> (Solid Fuel Ducted Ramjet)", "DRDO demonstrated the technology at ITR <b>Chandipur</b> (Odisha) — for long-range air-to-air missiles (Astra series)"],
  ["6 Feb", "<b>Agni-3</b>", "Training launch by the <b>Strategic Forces Command</b> from Chandipur; intermediate-range (about 3,000 km)"],
  ["27 Feb", "<b>VSHORADS</b>", "Three back-to-back flight trials of the Very Short Range Air Defence System at Chandipur"])
+ h("Ships, aircraft and procurement")
+ table(["Date", "Event"],
  ["12 Feb", "<b>Defence Acquisition Council</b> approved proposals worth about <b>₹3.6 lakh crore</b>, including more <b>Rafale</b> (MRFA) jets, 6 <b>P-8I</b> aircraft and S-400 missiles"],
  ["12 Feb", "₹2,312 crore contract with <b>HAL</b> for 8 <b>Dornier 228</b> aircraft for the Coast Guard"],
  ["10 Feb", "Draft <b>Defence Acquisition Procedure 2026</b> released (to replace DAP 2020)"],
  ["11 Feb", "Indian Navy took command of <b>CTF 154</b> (Combined Maritime Forces, Bahrain) for the first time"],
  ["14 Feb", "First <b>Emergency Landing Facility</b> on a highway in the North-East, near <b>Dibrugarh</b> (Assam)"],
  ["16 Feb", "First <b>Cadet Training Ship</b> 'Krishna' launched at L&amp;T Kattupalli"],
  ["17 Feb", "Tata–Airbus <b>H125</b> helicopter final assembly line opened at Vemagal (Karnataka) by Modi and Macron; India–France defence pact renewed for 10 years"],
  ["18 Feb", "<b>International Fleet Review</b>, Visakhapatnam (President Murmu)"],
  ["27 Feb", "<b>INS Anjadip</b> commissioned at Chennai — an anti-submarine warfare shallow-water craft built by GRSE (Eastern Naval Command)"],
  ["27 Feb", "IAF <b>Vayushakti-26</b> firepower exercise at Pokhran"],
  ["1 Feb", "Budget: Defence Ministry <b>₹7.85 lakh crore</b> (+15%)"])
+ h("Exercises with foreign forces")
+ table(["Exercise", "Countries", "Venue / dates"],
  ["<b>Khanjar-XIII</b>", "India–<b>Kyrgyzstan</b> (special forces)", "Missamari, Assam, 4–17 Feb"],
  ["<b>Dharma Guardian</b> (7th)", "India–<b>Japan</b> (Army–GSDF)", "Chaubattia, Uttarakhand, from 24 Feb"],
  ["<b>Vajra Prahar</b> (16th)", "India–<b>USA</b> (special forces)", "Bakloh, Himachal Pradesh, from about 24 Feb"],
  ["IAF–Royal Thai Air Force", "India–<b>Thailand</b>", "Indian Ocean Region, 9–12 Feb (Su-30MKI vs Gripen)"],
  ["<b>MILAN 2026</b>", "About 74 countries", "Visakhapatnam and the Bay of Bengal, from 19 Feb"])
+ h("Space")
+ table(["Date", "Event"],
  ["2–3 Feb", "NASA's <b>Artemis II</b> fuelling rehearsal stopped by a hydrogen leak; launch moved from February (it flew on 1 April 2026 — crew Wiseman, Glover, Koch, Hansen)"],
  ["13 Feb", "SpaceX <b>Crew-12</b> launched to the ISS (incl. ESA's Sophie Adenot of France)"],
  ["19 Feb", "<b>Gaganyaan</b>: drogue-parachute load test on DRDO's rail-track rocket sled, TBRL Chandigarh (no Gaganyaan flight in Jan–Feb)"],
  ["2 Feb", "MoS Jitendra Singh: PSLV-C62's problem was different from C61's; PSLV return to flight targeted for mid-2026"])
+ h("AI, IT and health")
+ ul("<b>AI Impact Summit</b> (16–20 Feb): Sarvam 30B/105B and BharatGen Param2 models; open-source voice-AI stack '<b>VoicERA</b>' (MeitY); "
     "health AI tools <b>SAHI</b> and <b>BODH</b> launched by Health Minister J.P. Nadda; India joined <b>Pax Silica</b>.",
     "IndiaAI compute: over <b>38,000 GPUs</b> available; about 20,000 more planned.",
     "<b>IT Amendment Rules 2026</b> in force 20 Feb — AI content labelling, 3-hour takedown.",
     "Health: free <b>HPV vaccine</b> (cervical cancer) drive for 14-year-old girls; <b>Td vaccine</b> (tetanus + adult diphtheria) replaces TT.")
+ trap("Agni-3 is an <b>intermediate</b>-range missile (about 3,000 km); Agni-5 is the ICBM-class one. Dharma Guardian is with <b>Japan</b>; Vajra Prahar with the <b>US</b>; "
       "Khanjar with <b>Kyrgyzstan</b>. Artemis II did <b>not</b> fly in February.")
+ key("SFDR 3 Feb, Agni-3 6 Feb (SFC), VSHORADS 27 Feb — all Chandipur; DAC ₹3.6 lakh crore 12 Feb (Rafale, P-8I); INS Anjadip 27 Feb (ASW-SWC, GRSE); "
      "Navy commands CTF 154; Khanjar-XIII (Kyrgyzstan, Missamari), Dharma Guardian (Japan, Chaubattia), Vajra Prahar (US, Bakloh); H125 line Vemagal; "
      "Artemis II slipped (flew 1 Apr); Crew-12 13 Feb; AI Summit models Sarvam, Param2.",
      "Most likely to be asked")
)),

S("c-feb-env", "February 2026 — Environment and Agriculture", (
plain("The big stories: <b>9 cheetahs from Botswana</b> reached Kuno (28 Feb), <b>World Wetlands Day</b> with India at 98 Ramsar sites, the launch of "
      "<b>Bharat-VISTAAR</b> AI advisory for farmers (17 Feb, Jaipur), and the <b>raw jute MSP</b> for 2026-27.")
+ h("Cheetahs from Botswana (28 February)")
+ p("<b>Nine cheetahs</b> (6 females, 3 males) from <b>Botswana</b> reached <b>Kuno National Park</b> (Madhya Pradesh). They were flown from Gaborone by an "
    "IAF <b>C-17 Globemaster</b>, then by helicopter to Kuno, and kept in quarantine before release. India's cheetah count rose to <b>48</b> "
    "(including about 28 born in India). This is the <b>third batch</b> under <b>Project Cheetah</b>.")
+ table(["Batch", "From", "When"],
  ["1st", "Namibia — 8", "17 Sept 2022"], ["2nd", "South Africa — 12", "Feb 2023"], ["<b>3rd</b>", "<b>Botswana — 9</b>", "<b>28 Feb 2026</b>"])
+ ul("Second cheetah home: <b>Gandhi Sagar Wildlife Sanctuary</b> (MP); next planned: Nauradehi (MP).",
     "The cheetah was declared extinct in India in <b>1952</b>.")
+ h("World Wetlands Day (2 February)")
+ p("Theme: '<b>Wetlands and traditional knowledge: Celebrating cultural heritage</b>'. At the national event in New Delhi, MoS Environment "
    "<b>Kirti Vardhan Singh</b> honoured states with new Ramsar sites. India now has <b>98</b> Ramsar sites — the latest are Patna Bird Sanctuary (UP) and "
    "Chhari-Dhand (Gujarat). The day marks the signing of the Ramsar Convention (2 Feb 1971).")
+ h("Agriculture")
+ table(["Date", "News"],
  ["17 Feb", "<b>Bharat-VISTAAR</b> launched in <b>Jaipur</b> by Agriculture Minister Shivraj Singh Chouhan with Rajasthan CM Bhajanlal Sharma — a multilingual "
   "<b>AI advisory</b> for farmers using AgriStack, ICAR advice, IMD weather and mandi prices; helpline <b>155261</b>; Hindi and English first, 11 languages planned"],
  ["24 Feb", "Cabinet fixed <b>raw jute MSP for 2026-27 at ₹5,925 per quintal</b> (TD-3 grade), up ₹275 — a 61.8% return over cost; Jute Corporation of India is the nodal agency"],
  ["1 Feb", "Budget: agriculture ministry ₹1,40,529 crore; PM-KISAN ₹63,500 crore; high-value crops (coconut, cashew, cocoa, sandalwood); 500 reservoirs for fisheries"],
  ["18 Feb", "<b>FCI–WFP</b> MoU to supply Indian grain for the UN World Food Programme's humanitarian work"],
  ["10 Feb", "<b>World Pulses Day</b>, theme '<b>Pulses of the world: From Modesty to Excellence</b>'"])
+ note("Not in February: the <b>second advance estimates</b> of 2025-26 crop output came on 10 March, and the <b>PM-KISAN 22nd instalment</b> was released on 13 March (Guwahati).")
+ h("Other environment news")
+ table(["Item", "Detail"],
  ["International Big Cat Alliance", "<b>Malaysia</b> joined during PM Modi's visit (IBCA launched by India in 2023; HQ in India)"],
  ["India–Nepal MoU", "Forests, wildlife, biodiversity and climate change (25 Feb)"],
  ["Great Nicobar project", "NGT cleared it with conditions"],
  ["<i>Hoya nagaensis</i>", "New plant species found in community forests of <b>Nagaland</b>"],
  ["Palamu Tiger Reserve (Jharkhand)", "'Vanjeevi Didi' — women in forest protection"],
  ["Coking coal", "Declared a critical mineral"])
+ trap("Botswana's 9 cheetahs were the <b>3rd</b> batch (Namibia 2022, South Africa 2023). Raw jute MSP is for <b>TD-3</b> grade. World Wetlands Day is <b>2 Feb</b>; "
       "World Water Day is 22 March.")
+ key("9 cheetahs from Botswana reached Kuno 28 Feb (6F, 3M), IAF C-17, total 48; World Wetlands Day theme 'Wetlands and traditional knowledge', 98 Ramsar sites; "
      "Bharat-VISTAAR 17 Feb Jaipur, helpline 155261; jute MSP 2026-27 ₹5,925/qtl (+₹275); World Pulses Day 'From Modesty to Excellence'; Malaysia joined IBCA.",
      "Most likely to be asked")
)),

S("c-feb-people", "February 2026 — Awards, Appointments, Deaths and Books", (
plain("February's awards were the <b>Grammys</b> (1 Feb) and <b>BAFTAs</b> (22 Feb) — a Manipuri film, <i>Boong</i>, won a BAFTA. New leaders: "
      "<b>Tarique Rahman</b> (Bangladesh) and <b>Y. Khemchand Singh</b> (Manipur). Iran's <b>Khamenei</b> was killed on 28 Feb.")
+ h("Awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>68th Grammys</b> (1 Feb, Los Angeles)", "Album of the Year: <b>Bad Bunny</b>, <i>Debí Tirar Más Fotos</i>", "First Spanish-language album to win; Record: 'Luther' (Kendrick Lamar &amp; SZA); Song: 'Wildflower' (Billie Eilish); the <b>Dalai Lama</b> won his first Grammy (audiobook)"],
  ["<b>79th BAFTA</b> (22 Feb, London)", "Best Film: <i>One Battle After Another</i>", "Director Paul Thomas Anderson; Actress Jessie Buckley; Actor Robert Aramayo; <b><i>Boong</i></b> (Manipuri, dir. Lakshmipriya Devi) — first Indian winner of Best Children's &amp; Family Film"],
  ["Global Teacher Prize 2026", "<b>Rouble Nagi</b> (India)", "Art educator"],
  ["BBC Indian Sportswoman of the Year (2025)", "<b>Smriti Mandhana</b>", "Emerging: Divya Deshmukh; Lifetime: Anjali Bhagwat"],
  ["BIOFACH 2026 (Nuremberg)", "India — 'Country of the Year'", "World's biggest organic-food fair"])
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["Prime Minister of <b>Bangladesh</b>", "<b>Tarique Rahman</b> (BNP)", "Sworn in 17 Feb"],
  ["Chief Minister of <b>Manipur</b>", "<b>Yumnam Khemchand Singh</b>", "4 Feb; President's Rule ended"],
  ["Prime Minister of Japan", "<b>Sanae Takaichi</b>", "Re-elected by parliament 18 Feb after LDP landslide"],
  ["President of Portugal", "António José Seguro", "Won run-off"],
  ["NITI Aayog CEO (additional charge)", "<b>Nidhi Chhibber</b>", "After B.V.R. Subrahmanyam's term ended (Anurag Jain took over in Aug 2026)"],
  ["CMD, <b>RCF</b>", "<b>Shivakumar Subramaniam</b>", "13 Feb 2026 (replaced S.C. Mudgerikar)"],
  ["CMD, <b>GAIL</b>", "Deepak Gupta", "From 1 March 2026"],
  ["Microsoft Gaming (Xbox) CEO", "Asha Sharma", "Indian-origin"],
  ["UN Global Road Safety Champion", "<b>Sachin Tendulkar</b>", "—"])
+ h("Deaths")
+ table(["Date", "Person", "Known for"],
  ["3 Feb", "<b>André Béteille</b> (91)", "Sociologist; Padma Bhushan"],
  ["9 Feb", "Dr Seshagiri Mallampati (85)", "Anaesthesiologist — the 'Mallampati score'"],
  ["12 Feb", "Sarla Maheshwari (71)", "Doordarshan news anchor"],
  ["15 Feb", "Robert Duvall (95)", "Hollywood actor (<i>The Godfather</i>)"],
  ["17 Feb", "Jesse Jackson (84)", "US civil-rights leader"],
  ["20 Feb", "<b>Sankar</b> (Mani Shankar Mukherjee, 92)", "Bengali author of <i>Chowringhee</i>"],
  ["23 Feb", "<b>Mukul Roy</b> (71)", "Former Railway Minister; TMC co-founder"],
  ["25 Feb", "R. Nallakannu (101)", "CPI veteran, Tamil Nadu"],
  ["28 Feb", "<b>Ayatollah Ali Khamenei</b> (86)", "Supreme Leader of Iran since 1989 — killed in US–Israeli strikes"],
  ["3 Feb", "Saif al-Islam Gaddafi", "Son of Libya's Muammar Gaddafi"])
+ h("Books")
+ ul("Vice-President <b>C.P. Radhakrishnan</b> released the coffee-table book <i>Atal Bihari Vajpayee: The Eternal Statesman</i>.",
     "Updated <b>Tamil and Gujarati</b> editions of the Constitution released on International Mother Language Day (21 Feb).")
+ trap("<i>Boong</i> won a <b>BAFTA</b> (children's and family film), not an Oscar. Bad Bunny's Album of the Year was the first <b>Spanish-language</b> winner.")
+ key("Grammys: Bad Bunny (Album), Dalai Lama's first Grammy; BAFTA: One Battle After Another, Indian film Boong (Manipuri) wins; Global Teacher Prize — Rouble Nagi; "
      "Tarique Rahman PM 17 Feb; Manipur CM Y. Khemchand Singh; RCF CMD Shivakumar Subramaniam 13 Feb; NITI CEO charge Nidhi Chhibber; "
      "deaths: André Béteille, Sankar, Mukul Roy, Khamenei.",
      "Most likely to be asked")
)),

S("c-feb-sports", "February 2026 — Sports", (
plain("India won the <b>U-19 World Cup</b> (6th title), <b>RCB</b> won the WPL, and the <b>Men's T20 World Cup</b> began in India and Sri Lanka (7 Feb). "
      "<b>Norway</b> topped the <b>Winter Olympics</b> at Milano Cortina, and <b>Jammu &amp; Kashmir</b> won its first Ranji Trophy.")
+ h("ICC Men's T20 World Cup 2026 (India and Sri Lanka, 7 Feb – 8 Mar)")
+ p("20 teams, 8 venues. <b>Italy</b> played its first World Cup; <b>Scotland</b> replaced Bangladesh, who withdrew. India, the defending champion, "
    "won all four group games. In the Super 8, India <b>lost to South Africa</b> by 76 runs and beat Zimbabwe on 26 Feb. "
    "<b>Result (March):</b> India beat New Zealand by 96 runs in the final at Ahmedabad on 8 March — the first team to defend the title and the first to win at home.")
+ table(["Date", "India's group match (Group A)", "Result"],
  ["7 Feb", "vs USA, Mumbai", "Won by 29 runs (Suryakumar Yadav 84*)"],
  ["12 Feb", "vs Namibia, Delhi", "Won by 93 runs"],
  ["15 Feb", "vs <b>Pakistan</b>, Colombo", "Won by 61 runs (Ishan Kishan 77)"],
  ["18 Feb", "vs Netherlands, Ahmedabad", "Won by 17 runs"])
+ ul("Upsets: <b>Zimbabwe beat Australia</b> (13 Feb, Colombo); Italy beat Nepal by 10 wickets — its first World Cup win.",
     "<b>Rashid Khan</b> (Afghanistan) became the first bowler to take <b>700 T20 wickets</b>.")
+ h("Other cricket")
+ table(["Event", "Result"],
  ["<b>U-19 Men's World Cup</b> final (6 Feb, Harare)", "<b>India</b> (411/9) beat England by 100 runs — India's <b>6th</b> title; <b>Vaibhav Sooryavanshi</b> 175 off 80, Player of the Match and of the Tournament"],
  ["<b>WPL 2026</b> final (5 Feb, Vadodara)", "<b>Royal Challengers Bengaluru</b> beat Delhi Capitals by 6 wickets — RCB's 2nd title; Smriti Mandhana 87 (Player of the Match); Player of the Series Sophie Devine"],
  ["<b>Ranji Trophy</b> 2025-26", "<b>Jammu &amp; Kashmir</b> — maiden title, beat Karnataka in the final"],
  ["Harmanpreet Kaur", "Became the most-capped women's international cricketer"])
+ h("Winter Olympics 2026 — Milano Cortina, Italy (6–22 Feb)")
+ table(["Item", "Detail"],
  ["Medal table", "1 <b>Norway</b> (18 gold, 41 total — records); 2 USA; 3 Netherlands; 4 Italy (host's best ever)"],
  ["Ceremonies", "Opening at San Siro (Milan); closing at Verona Arena"],
  ["Firsts", "Lucas Pinheiro Braathen won <b>Brazil's</b> (and South America's) first Winter medal — gold in giant slalom"],
  ["Records", "Johannes Høsflot Klæbo (Norway) reached a record 11 Winter Olympic golds"],
  ["India", "2 athletes — <b>Arif Mohammad Khan</b> (alpine skiing) and Stanzin Lundup (cross-country); no medal"],
  ["Next", "2030 Winter Games: French Alps"])
+ h("Other sports")
+ table(["Event", "Result"],
  ["Asian Shooting Championship (New Delhi)", "India topped the table"],
  ["Asian Indoor Athletics (Tianjin)", "<b>Tejaswin Shankar</b> — heptathlon gold with a national indoor record"],
  ["<b>Santosh Trophy</b> (football)", "<b>Services</b> beat Kerala 1–0 (8th title)"],
  ["SAFF U-19 Women's Championship", "India beat Bangladesh 4–0"],
  ["FIDE Freestyle (Chess960) World Championship (inaugural)", "<b>Magnus Carlsen</b> beat Fabiano Caruana"],
  ["Thailand Masters (badminton, Super 300)", "Devika Sihag — first Super 300 title"],
  ["Indian Super League 2025-26", "Began on 14 Feb after a long delay"],
  ["Khelo India Winter Games phase 2", "<b>Gulmarg</b> (J&amp;K), 23–26 Feb"])
+ trap("India won the U-19 World Cup for the <b>6th</b> time (beating <b>England</b>). In the T20 WC Super 8, India <b>lost</b> to South Africa — yet still won the title "
       "in March. Norway, not the host Italy, topped the Winter Olympics.")
+ key("T20 WC from 7 Feb (India + Sri Lanka, 20 teams, Italy debut); India beat Pakistan 15 Feb Colombo; final 8 Mar India beat NZ; "
      "U-19 WC — India 6th title, beat England, Vaibhav Sooryavanshi 175; WPL — RCB (2nd title); Ranji — J&amp;K maiden title; "
      "Winter Olympics Milano Cortina — Norway top, Brazil's first medal, India 2 athletes; Santosh Trophy — Services; Freestyle chess — Carlsen.",
      "Most likely to be asked")
)),

S("c-feb-days", "February 2026 — Important Days", (
plain("February days mix Indian days (Coast Guard Day, National Science Day) and UN days. Themes are given where officially announced.")
+ table(["Date", "Day", "2026 note / theme"],
  ["1 Feb", "<b>Indian Coast Guard Day</b>", "50th Raising Day (raised 1 Feb 1977)"],
  ["2 Feb", "<b>World Wetlands Day</b>", "'<b>Wetlands and traditional knowledge: Celebrating cultural heritage</b>'"],
  ["4 Feb", "<b>World Cancer Day</b>", "'<b>United by Unique</b>' (2025–27 campaign)"],
  ["4 Feb", "International Day of Human Fraternity", "—"],
  ["10 Feb", "<b>World Pulses Day</b>", "'<b>Pulses of the world: From Modesty to Excellence</b>'; declared by UN in 2019"],
  ["10 Feb", "National Deworming Day; Safer Internet Day (2nd Tuesday)", "—"],
  ["11 Feb", "International Day of Women and Girls in Science; World Unani Day", "Unani Day — birthday of Hakim Ajmal Khan"],
  ["12 Feb", "National Productivity Day", "National Productivity Council founded 1958"],
  ["13 Feb", "World Radio Day; <b>National Women's Day</b>", "Women's Day = birthday of <b>Sarojini Naidu</b> (1879)"],
  ["15 Feb", "International Childhood Cancer Day", "—"],
  ["20 Feb", "World Day of Social Justice; <b>Arunachal Pradesh and Mizoram Statehood Day</b>", "Both became states on 20 Feb 1987"],
  ["21 Feb", "<b>International Mother Language Day</b>", "'<b>Youth voices on multilingual education</b>' (UNESCO); started from Bangladesh's 1952 language movement"],
  ["24 Feb", "Central Excise Day", "Central Excise and Salt Act, 24 Feb 1944"],
  ["27 Feb", "World NGO Day", "—"],
  ["<b>28 Feb</b>", "<b>National Science Day</b>", "'<b>Women in Science: Catalysing Viksit Bharat</b>'; marks C.V. Raman's discovery of the <b>Raman Effect</b> (28 Feb 1928)"],
  ["28 Feb", "Rare Disease Day (last day of February)", "—"])
+ trap("National Science Day (28 Feb) marks the <b>discovery</b> of the Raman Effect (1928), not Raman's birthday (7 Nov). National Women's Day (13 Feb, Sarojini Naidu) is "
       "different from International Women's Day (8 March).")
+ key("Coast Guard Day 1 Feb (since 1977); World Wetlands Day 2 Feb ('Wetlands and traditional knowledge'); World Cancer Day 4 Feb ('United by Unique'); "
      "World Pulses Day 10 Feb ('From Modesty to Excellence'); National Women's Day 13 Feb (Sarojini Naidu); Arunachal and Mizoram Day 20 Feb; "
      "Mother Language Day 21 Feb ('Youth voices on multilingual education'); National Science Day 28 Feb ('Women in Science: Catalysing Viksit Bharat').",
      "Most likely to be asked")
)),
]

PARTS = [("January 2026", "January", JAN_SECTIONS), ("February 2026", "February", FEB_SECTIONS)]
SECTIONS = JAN_SECTIONS + FEB_SECTIONS  # for the quick test in the brief; the page uses PARTS
