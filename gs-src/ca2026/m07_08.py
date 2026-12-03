"""Current affairs — July and August 2026.

Researched 3 Dec 2026: PRS Monthly Policy Reviews (July and August 2026), newsonair.gov.in, pmindia.gov.in, MoSPI/PIB
(Q1 GDP), RBI policy reports, the Ramon Magsaysay Award Foundation, NATO, UNCCD, Infosys press release; results and lists
from The Hindu, Indian Express, Outlook, Business Today, Al Jazeera and others; monthly and weekly compilations
(SSBCrack, Barristery, Taiyarho, Oliveboard) were used as leads and checked where possible. Items that could not be
settled were left out.
"""
from h import S, plain, key, trap, note, h, p, ul, table

# ---------------------------------------------------------------- JULY 2026

JUL_SECTIONS = [

S("c-jul-national", "July 2026 — National", (
plain("July 2026 had three big national stories. <b>MGNREGA ended</b> and the new rural jobs law, <b>VB-G RAM G</b>, began on 1 July. "
      "The <b>Cabinet</b> cleared a long list of schemes — Semicon 2.0, a new urea policy, PM-KISAN for five more years, Khelo India, "
      "floating solar and offshore oil exploration. And the <b>NEET-UG paper-leak</b> protests led to the Education Minister's resignation "
      "and a tougher anti-paper-leak law, passed in the Monsoon Session that began on 20 July.")
+ h("VB-G RAM G Act comes into force; MGNREGA repealed (1 July)")
+ p("The <b>Viksit Bharat – Guarantee for Rozgar and Ajeevika Mission (Gramin) Act, 2025</b> (VB-G RAM G) came into force across rural "
    "India on <b>1 July 2026</b>. On the same day the <b>Mahatma Gandhi National Rural Employment Guarantee Act, 2005 (MGNREGA)</b> was repealed. "
    "Every rural household whose adult members offer to do unskilled manual work now has a legal right to <b>125 days</b> of paid work in a "
    "financial year (MGNREGA gave 100). Wages are paid into bank or post-office accounts; cash payment is not allowed except in rare cases. "
    "Ministry: <b>Rural Development</b>.")
+ ul("Funding: Centre : State = <b>60 : 40</b> for most states; <b>90 : 10</b> for North-Eastern and Himalayan states.",
     "Transition rules (notified 1 July): eKYC-verified MGNREGA job cards stay valid and ongoing works continue under the new Act; states must settle MGNREGA dues up to 30 June 2026.",
     "Central allocation for 2026-27: about <b>₹95,692 crore</b>.",
     "Some Opposition-ruled states (Karnataka, Kerala, Punjab, Telangana, Jharkhand) passed resolutions against the new Act.",
     "Background: MGNREGA was passed in 2005 and began on 2 Feb 2006 in 200 districts.")
+ h("Cabinet decisions of 15 July")
+ table(["Decision", "Key facts"],
  ["<b>Semicon India Programme 2.0</b> (ISM 2.0)", "Outlay about <b>₹1.27 lakh crore</b> (₹1,27,500 crore). Six pillars: chip design, equipment and materials, fabs, assembly–testing–packaging (ATMP/OSAT), advanced R&amp;D, skilled workforce. Phase 1 (₹76,000 crore) approved 12 units; 3 began commercial production in 2026"],
  ["<b>Mobile Phone Manufacturing Scheme</b>", "<b>₹62,500 crore</b>, 2026-27 to 2030-31; incentives of 2.25–5% on sales, extra for Indian brands' design and R&amp;D and for local components. Replaces the PLI scheme for large-scale electronics (notified 21 Aug)"],
  ["<b>National Investment Policy for Urea-2026 (NIPU-2026)</b>", "Approved by the CCEA for new gas-based urea plants — see the environment and agriculture section"])
+ h("Cabinet decisions of 31 July (total about ₹4.4 lakh crore)")
+ table(["Decision", "Outlay and period", "What it does"],
  ["<b>PM-KISAN continued</b>", "<b>₹3,15,614 crore</b>, 2026-27 to 2030-31", "₹6,000 a year in three instalments to about 9.5 crore farmer families; over ₹4.47 lakh crore paid in 23 instalments so far"],
  ["<b>Revamped Khelo India</b> + aid to National Sports Federations", "<b>₹36,441 crore</b> (₹29,054 crore Khelo India + ₹7,387 crore federations), 2026-27 to 2030-31", "About eight times the earlier outlay; Khelo India Feeder Schools and Utkrishta Vidyalayas; a National Coach Accreditation Board"],
  ["<b>PM Surya Sarovar Yojana (PM-SSY)</b>", "<b>₹5,070 crore</b>; sanctions till 2030-31", "<b>5,000 MW of floating solar</b> on reservoirs with at least 2 hours of battery storage; ₹1 crore per MW after commissioning"],
  ["<b>Samudra Manthan</b> — National Offshore Exploration Scheme", "<b>₹84,084 crore</b>, up to 2030-31", "Seismic surveys and deep-water drilling in offshore basins (Krishna–Godavari, Cauvery, Mahanadi, Andaman); Ministry of Petroleum"],
  ["Revised waterfront land policy for ports", "—", "Port-based industries can renew waterfront leases for up to 30 years without a fresh tender"])
+ h("NEET paper leak: Education Minister resigns, tougher law passed")
+ p("Protests over the <b>NEET-UG 2026 paper leak</b> grew through July, including a 'Sansad Chalo' student march on 20 July. On "
    "<b>25 July</b>, <b>Dharmendra Pradhan resigned</b> as Union Education Minister; <b>Pralhad Joshi</b> took over the ministry. "
    "On 26 July the PM set up a <b>task force on exam reforms</b> headed by <b>Nandan Nilekani</b>.")
+ p("Parliament passed the <b>Public Examinations (Prevention of Unfair Means) Amendment Bill, 2026</b> — Lok Sabha on 29 July, Rajya Sabha on "
    "<b>30 July</b>. It amends the 2024 Act: jail for cheating rises from 3–5 years to <b>5–10 years</b>, the fine from ₹10 lakh to <b>₹50 lakh</b>; "
    "exam service providers can be fined up to ₹5 crore and barred for 8 years; investigations must end in two months and Special Fast Track "
    "Courts must finish trials within three months of the chargesheet.")
+ h("Monsoon Session of Parliament (20 July – 13 Aug)")
+ table(["Bill (July stage)", "What it does"],
  ["Prevention of Insults to National Honour (Amendment) Bill, 2026", "Extends the 1971 Act's penalties (up to 3 years' jail) to insults to the National Song <b>Vande Mataram</b>; passed in July"],
  ["Supreme Court (Number of Judges) Amendment Bill, 2026", "Raises the number of SC judges from <b>33 to 37</b> plus the CJI (34 → 38 in all); replaces an ordinance of 16 May 2026"],
  ["Registration of Births and Deaths (Amendment) Bill, 2026", "Passed by Lok Sabha on 31 July; for a delay of over two years, only a Judicial Magistrate First Class can order registration"],
  ["MSME Development (Amendment) Bill, 2026", "Introduced in Rajya Sabha; the Centre will notify MSME limits; central PSUs must pay MSME bills through <b>TReDS</b>"])
+ h("Other national news")
+ table(["Item", "Detail"],
  ["<b>Sarnath</b> (UP)", "Inscribed on the <b>UNESCO World Heritage List</b> in July 2026 — India's <b>45th</b> World Heritage Site, 4th in Uttar Pradesh. Buddha gave his first sermon here"],
  ["India's first <b>hydrogen train</b>", "'NaMo Green Rail' flagged off by the PM on <b>17 July</b> on the 89-km <b>Jind–Sonipat</b> (Haryana) route; 10 coaches, 1,200 kW fuel cell"],
  ["Supreme Court — <b>Vanashakti v Union of India</b> (29 July)", "Prior environmental clearance is mandatory; struck down (for the future) a 2021 office memorandum that allowed 'after-the-fact' clearances"],
  ["Shabdalok", "India's first immersive language museum, Belvedere House, Kolkata — opened by Amit Shah on 19 July"],
  ["Telecom Authorisation Rules, 2026", "Notified under the Telecommunications Act, 2023 (which replaced the Indian Telegraph Act, 1885)"],
  ["Sikkim tunnel collapse (20 July)", "More than 20 workers died in a collapse at the NHPC <b>Teesta Stage VI</b> hydro project tunnel, blamed on a suspected methane blast"],
  ["Assam floods", "Severe floods hit Assam in the second half of July"],
  ["Maharashtra offshore airport", "In-principle approval for India's first offshore airport, off the <b>Palghar</b> coast, to serve the Mumbai region"],
  ["Odisha Deep Sea Fishing Mission", "Approved by the Odisha Cabinet on 1 July for 2026–2036, about ₹2,295 crore"])
+ trap("VB-G RAM G gives <b>125</b> days (not 100) and its funding is <b>60:40</b>, not fully central like MGNREGA wages were. "
       "The Supreme Court now has <b>38</b> judges including the CJI. The new Education Minister is <b>Pralhad Joshi</b>; the exam-reform task force is led by <b>Nandan Nilekani</b>.")
+ key("VB-G RAM G in force and MGNREGA repealed 1 July 2026 (125 days, 60:40); ISM 2.0 ₹1.27 lakh crore (15 July); Mobile Phone scheme ₹62,500 crore; "
      "31 July Cabinet — PM-KISAN to 2030-31 (₹3.15 lakh crore), Khelo India ₹36,441 crore, PM Surya Sarovar 5,000 MW floating solar (₹5,070 crore), "
      "Samudra Manthan ₹84,084 crore; Dharmendra Pradhan resigned 25 July, Pralhad Joshi Education Minister; anti-paper-leak law 5–10 years' jail; "
      "Sarnath = 45th UNESCO site; first hydrogen train Jind–Sonipat; SC judges 33 → 37 (+CJI).",
      "Most likely to be asked")
)),

S("c-jul-economy", "July 2026 — Economy, Banking and Business", (
plain("July's economic news: inflation started to climb (retail inflation crossed 4% in June), GST collections rose fast, the "
      "<b>India–UK trade deal came into force</b>, and big policies for chips, mobiles and urea were cleared. Infosys named its next CEO.")
+ h("Inflation data released in July")
+ table(["Data", "Figure", "Note"],
  ["<b>CPI (retail) inflation, June 2026</b> (13 July)", "<b>4.38%</b> (May: 3.93%)", "First time above 4% on the new <b>2024 = 100</b> series; food inflation 5.32%"],
  ["<b>WPI (wholesale) inflation, June 2026</b> (14 July)", "<b>9.87%</b> (May: 9.68%)", "Fuel and power 27.41% — high oil prices due to the West Asia crisis"],
  ["Index of Core Industries, June 2026 (20 July)", "5.0%", "Base year moved to <b>2022-23</b>; <b>iron ore</b> added as the <b>9th</b> core industry"])
+ h("India–UK trade deal (CETA) in force — 15 July")
+ p("The <b>India–UK Comprehensive Economic and Trade Agreement (CETA)</b>, signed on 24 July 2025, came into force on <b>15 July 2026</b>, "
    "together with the <b>Double Contributions Convention</b> (Indian staff sent to the UK for a limited period need not pay UK social security). "
    "The UK removed duties on about 99% of Indian goods; India's duty on Scotch whisky fell from 150% to 75% (to 40% over ten years).")
+ h("GST and trade")
+ ul("<b>GST, July 2026</b> (data of 1 Aug): gross collection <b>₹2.11 lakh crore</b>, up 15.4% — the fastest growth in 14 months.",
     "India became the <b>123rd</b> WTO member to accept the <b>Agreement on Fisheries Subsidies</b> (20 July).",
     "Growth forecasts for 2026-27 cut in July: <b>IMF</b> (World Economic Outlook update) 6.4%; <b>ADB</b> 6.6% (from 6.9%).")
+ h("Banking, insurance and markets")
+ table(["Item", "Detail"],
  ["RBI Integrated Ombudsman Scheme, 2026", "In force from 1 July 2026, replacing the 2021 scheme — one ombudsman for complaints against banks, NBFCs and payment firms"],
  ["RBI draft FEMA (Foreign Investment) Rules, 2026 (21 July)", "To replace the NDI Rules, 2019; FDI = 10% or more of a company's equity, below that is portfolio investment"],
  ["<b>Aviva</b> buys out Dabur", "Aviva Plc bought the remaining 26% of Aviva Life Insurance India from Dabur Invest — the first foreign insurer to own 100% of an Indian insurer after 100% FDI in insurance was allowed"],
  ["IRDAI regulations (30 July)", "Seven sets of rules to put the <b>Sabka Bima Sabki Raksha (Amendment of Insurance Laws) Act, 2025</b> into effect"],
  ["EPFO", "Interest for 2025-26 at <b>8.25%</b>; auto-settlement limit of claims raised from ₹1 lakh to ₹5 lakh"],
  ["NIIF", "Cabinet approved ₹30,000 crore more for the National Investment and Infrastructure Fund (total government commitment ₹60,000 crore)"],
  ["SEBI", "Consultation paper (23 July) on Portfolio Managers rules; minimum investment for mutual-fund-only PMS may fall from ₹50 lakh to ₹25 lakh"])
+ h("Corporate news")
+ table(["Company", "News"],
  ["<b>Infosys</b> (23 July)", "<b>Ashiss Kumar Dash</b> named <b>CEO-designate</b>; takes over from <b>Salil Parekh</b> as MD and CEO on <b>1 April 2027</b> for five years. Dash joined Infosys in 1995. Chairman: Nandan Nilekani"],
  ["<b>GAIL + RCF</b> (29 July)", "MoU for a 1.27 million-tonne-a-year gas-based urea plant in <b>Vidarbha</b> (Maharashtra) — first project under NIPU-2026"],
  ["POWERGRID", "¥80 billion green loan from Japan's JBIC for the Khavda–Nagpur HVDC transmission line"],
  ["Brookfield", "Launched 'Lumara', a renewable-energy platform in India, about $600 million"])
+ h("Reports and rankings (July)")
+ table(["Report", "Publisher", "India / result"],
  ["<b>Investment Friendliness Index</b> (first edition, 17 July)", "<b>NITI Aayog</b> (prepared with Crisil)", "Top: <b>Gujarat</b>, then Maharashtra, Tamil Nadu; Goa top among small states/UTs"],
  ["<b>Henley Passport Index</b> (July)", "Henley &amp; Partners", "India <b>81st</b> (visa-free access to 55 places); Singapore 1st"],
  ["Happy City Index 2026", "Institute for Quality of Life (London)", "<b>Jaipur 6th</b> — the only Indian city in the top 10"],
  ["UDISE+ 2025-26", "Ministry of Education", "Teachers crossed 1.02 crore; secondary dropout rate 7.0%"])
+ trap("CPI now uses base year <b>2024</b>; the Index of Core Industries uses <b>2022-23</b> and has <b>nine</b> industries (iron ore added). "
       "Infosys's new CEO takes charge only on <b>1 April 2027</b> — Salil Parekh stays till then.")
+ key("CPI June 4.38% (base 2024), WPI June 9.87%; GST July ₹2.11 lakh crore; India–UK CETA in force 15 July 2026; India 123rd WTO member to accept fisheries subsidies deal; "
      "IMF FY27 forecast 6.4%, ADB 6.6%; Infosys CEO-designate Ashiss Kumar Dash (from 1 Apr 2027); Aviva first foreign insurer with 100% of an Indian insurer; "
      "NITI Investment Friendliness Index — Gujarat 1st; Henley index India 81st; GAIL–RCF Vidarbha urea MoU 29 July.",
      "Most likely to be asked")
)),

S("c-jul-intl", "July 2026 — International", (
plain("July was a busy month for Indian diplomacy: Japan's Prime Minister came to Delhi, PM Modi toured <b>Indonesia, Australia and New Zealand</b>, "
      "and President Murmu visited three European countries. Abroad, NATO met in <b>Ankara</b> and the UK got a new Prime Minister.")
+ h("16th India–Japan Annual Summit (New Delhi, 1–3 July)")
+ p("Japan's PM <b>Sanae Takaichi</b> made her first visit to India. With PM Modi she issued the Annual Summit Joint Statement, a "
    "<b>Joint Declaration on Economic Security</b> and a joint statement on <b>AI</b>. The two sides announced a 16-point roadmap (defence, critical "
    "minerals, energy, semiconductors, high-speed rail) and agreed to hold the 4th 2+2 ministerial meeting in Tokyo. Modi will visit Japan in 2027 "
    "for the 17th summit; 2027 marks <b>75 years</b> of India–Japan diplomatic ties.")
+ h("PM Modi's three-nation tour (6–11 July)")
+ table(["Country", "Dates / place", "Main outcomes"],
  ["<b>Indonesia</b>", "6–8 July, Jakarta and Yogyakarta", "Got <b>Bintang Republik Indonesia Adipurna</b>, Indonesia's highest civilian honour, from President <b>Prabowo Subianto</b> (7 July); deals for <b>BrahMos</b> and Astra missiles (Indonesia becomes BrahMos's 3rd export buyer after the Philippines and Vietnam); visited the 9th-century <b>Prambanan</b> temple (UNESCO site)"],
  ["<b>Australia</b>", "8–10 July, <b>Melbourne</b>", "<b>3rd India–Australia Annual Summit</b> with PM Anthony Albanese (9 July); 18 outcomes incl. a civil-nuclear arrangement for <b>uranium supply</b> and a joint declaration on defence and security"],
  ["<b>New Zealand</b>", "10–11 July, <b>Auckland</b>", "Ties raised to a <b>Strategic Partnership</b>; aim to double trade by 2030; first visit by an Indian PM in about 40 years. PM: Christopher Luxon"])
+ h("NATO Summit, Ankara (7–8 July)")
+ p("NATO leaders met in <b>Ankara, Türkiye</b>, and adopted the short <b>Ankara Summit Declaration</b> (8 July). It called the Article 5 "
    "collective-defence promise 'ironclad' and noted pledges of about €70 billion for Ukraine in 2026 (mostly from European allies and Canada). "
    "NATO has <b>32 members</b> (newest: Finland 2023, Sweden 2024); HQ Brussels; Secretary-General Mark Rutte.")
+ h("Other international news")
+ table(["Item", "Detail"],
  ["<b>United Kingdom</b>", "<b>Andy Burnham</b> became Prime Minister on <b>20 July</b>, replacing Keir Starmer, after winning the Labour leadership on 17 July"],
  ["India's UNSC bid", "EAM S. Jaishankar launched India's campaign for a non-permanent UN Security Council seat for <b>2028–29</b> (13 July, New York); India last served in 2021–22 (8th term)"],
  ["President Murmu's state visits", "<b>Moldova</b> and <b>North Macedonia</b> (first-ever Indian presidential visits) and <b>Romania</b>, 19–25 July"],
  ["India's BRICS chair year", "12th BRICS Labour and Employment Ministers' Meeting, Hyderabad (15–16 July); BRICS Health Ministers, Chandigarh (23 July). Theme of India's chairship: 'Building for Resilience, Innovation, Cooperation and Sustainability'"],
  ["Geneva AI Summit 2027", "Switzerland will host the next AI summit, 21–22 June 2027 (earlier: Bletchley 2023, Seoul 2024, Paris 2025, New Delhi Feb 2026)"],
  ["UN Global Dialogue on AI Governance", "First meeting, Geneva, 6–7 July; India attended"],
  ["France", "Law banning social media for children under 15 from January 2027 (Australia's ban is under 16)"],
  ["FIDE", "<b>Viswanathan Anand</b> became interim President of the world chess body on 24 July after Arkady Dvorkovich stepped aside following EU and Swiss sanctions"],
  ["Japan earthquake", "Magnitude about 7 quake in <b>Kumamoto</b> (Kyushu) on 28 July; dozens killed"],
  ["West Asia", "Tension between the US and Iran over the <b>Strait of Hormuz</b> kept oil prices high through July and August"])
+ trap("The 2026 India–Australia summit was the <b>3rd</b> annual summit, held in <b>Melbourne</b>. NATO 2026 met in <b>Ankara</b> (2025: The Hague). "
       "Indonesia's award to Modi is the <b>Bintang Republik Indonesia Adipurna</b>.")
+ key("16th India–Japan summit, New Delhi, 1–3 July (PM Takaichi); Modi in Indonesia (Bintang Adipurna, BrahMos deal), Australia (3rd summit, Melbourne, uranium), "
      "New Zealand (Strategic Partnership); NATO summit Ankara 7–8 July; UK PM Andy Burnham (20 July); India's UNSC bid 2028–29; Murmu in Moldova, North Macedonia, Romania; "
      "Anand interim FIDE President; next AI summit Geneva June 2027.",
      "Most likely to be asked")
)),

S("c-jul-scitech", "July 2026 — Science, Technology and Defence", (
plain("July's top science story: <b>Skyroot's Vikram-1</b> reached orbit on its first flight — India's first private orbital rocket. "
      "In defence, the last Project 17A frigate was commissioned and DRDO tested the new <b>Kusha</b> long-range air-defence missile.")
+ h("Vikram-1 reaches orbit (18 July)")
+ p("Hyderabad start-up <b>Skyroot Aerospace</b> launched <b>Vikram-1</b> on its first flight, <b>Mission 'Aagaman'</b>, from the first launch pad "
    "at <b>Sriharikota</b> on 18 July. It placed small Indian and German payloads in low Earth orbit. India became the third country, after the "
    "USA and China, where a private company has built a rocket that reached orbit. Skyroot's sub-orbital Vikram-S flew in November 2022. "
    "Space regulator/promoter for private firms: <b>IN-SPACe</b> (chairman Pawan Goenka).")
+ h("Defence")
+ table(["Item", "Detail"],
  ["<b>INS Mahendragiri</b> (F38) — commissioned 11 July", "Last of the four <b>Project 17A (Nilgiri-class)</b> stealth frigates built by <b>Mazagon Dock</b>, Mumbai; joined the Eastern Fleet at Visakhapatnam; BrahMos and Barak-8 missiles"],
  ["<b>Kusha</b> long-range SAM — first flight test (23 July)", "DRDO's long-range surface-to-air (air-defence) missile, tested from Dr APJ Abdul Kalam Island, Odisha"],
  ["<b>Pinaka</b> Long Range Guided Rocket (8 July)", "Flight-tested at ITR <b>Chandipur</b>, Odisha; LRGR range 60–120 km"],
  ["Exercise <b>Pitch Black 2026</b>", "Australia, 20 July – 7 Aug; IAF <b>Rafales</b> took part for the first time"],
  ["<b>RIMPAC 2026</b>", "World's largest naval exercise, near Hawaii (US-hosted), till 31 July; Indian Navy took part"],
  ["<b>Samudra Pradakshina</b>", "First tri-service all-women sailing voyage round the world on IASV <b>Triveni</b>; returned to Mumbai on 22 July"],
  ["DSV <b>Nipun</b>", "Second Diving Support Vessel delivered to the Navy (30 July), after INS Nistar"],
  ["Defence Acquisition Council", "Cleared proposals worth about ₹52,000 crore in July (chair: Defence Minister Rajnath Singh)"])
+ h("Space, science and health")
+ table(["Item", "Detail"],
  ["<b>Gaganyaan</b>", "IMAT-05 parachute drop test at Sheopur (MP) and crew-module qualification tests completed; the uncrewed G1 flight (with robot <b>Vyommitra</b>) is next"],
  ["CE20 cryogenic engine", "Flight-acceptance test for LVM3-M7 at IPRC <b>Mahendragiri</b> (Tamil Nadu), 6 July"],
  ["<b>Qdenga</b> — first dengue vaccine approved (21 July)", "CDSCO approved Takeda's two-dose vaccine for ages 4–60; covers all four dengue virus types"],
  ["<b>International Physics Olympiad</b> (56th, Bucaramanga, Colombia)", "All <b>5</b> Indian students won <b>gold</b>; India shared the top rank"],
  ["Geothermal energy", "India's first deep <b>geothermal wells</b> commissioned at <b>Puga Valley</b>, Ladakh (17 July), for a 1 MW pilot plant"],
  ["Ministry of Earth Sciences", "20th Foundation Day (set up 2006); new Secretary <b>Dr Srinivasa Kumar Tummala</b> (former INCOIS Director)"],
  ["SAMARTH", "Semiconductor skilling hub at IIT Gandhinagar (₹190 crore) to train 10,000 people in five years"])
+ trap("Project 17A has <b>seven</b> frigates (Nilgiri-class): 4 by Mazagon Dock (Mahendragiri the last of these) and 3 by GRSE (Vindhyagiri, the last of the series). Vikram-1 is <b>Skyroot's</b> rocket — Agnikul's rocket is Agnibaan. "
       "Kusha is an <b>air-defence</b> missile, not a ballistic missile.")
+ key("Vikram-1 (Skyroot) reached orbit 18 July, Mission Aagaman — India's first private orbital rocket; INS Mahendragiri = last MDL-built P-17A frigate; "
      "Kusha LR-SAM first test 23 July; Pinaka LRGR test Chandipur; Pitch Black — first Rafale participation; Qdenga first dengue vaccine; "
      "IPhO — 5 golds; Puga Valley geothermal wells; Samudra Pradakshina on IASV Triveni.",
      "Most likely to be asked")
)),

S("c-jul-env", "July 2026 — Environment and Agriculture", (
plain("For agriculture, July brought a new <b>urea investment policy (NIPU-2026)</b>, the first plant under it (GAIL–RCF, Vidarbha), and "
      "<b>PM-KISAN</b> for five more years. ICAR marked its <b>98th Foundation Day</b>.")
+ h("National Investment Policy for Urea-2026 (NIPU-2026) — 15 July")
+ p("The <b>Cabinet Committee on Economic Affairs</b> approved <b>NIPU-2026</b> on <b>15 July</b> to attract investment in <b>new gas-based urea plants</b> "
    "(greenfield and brownfield). It replaces the New Investment Policy 2012 (which ended in 2019). Department: <b>Fertilizers</b> (Ministry of "
    "Chemicals and Fertilizers). Main features:")
+ ul("Fixed and variable costs are treated separately in subsidy; return on equity kept in a band of <b>12% (floor) to 16% (ceiling)</b>.",
     "Protection against exchange-rate swings in the early years; fixed costs move to rupees after four years.",
     "Same incentives for public, private and cooperative plants; aim of about <b>8–9 new plants</b> (about 10 million tonnes more urea).",
     "Why: India still imports urea; the goal of ending urea imports by the end of 2025 was missed.")
+ h("GAIL–RCF urea plant in Vidarbha (29 July)")
+ p("<b>GAIL (India)</b> and <b>Rashtriya Chemicals and Fertilizers (RCF)</b> signed an MoU on <b>29 July</b> in New Delhi to set up a "
    "<b>1.27 million-tonne-a-year</b> gas-based urea plant in <b>Vidarbha</b> (Maharashtra), along GAIL's <b>Mumbai–Nagpur–Jharsuguda</b> gas "
    "pipeline, through a joint company (SPV). It is the <b>first project under NIPU-2026</b>. RCF is a Navratna PSU (since 2023), HQ Mumbai.")
+ h("Other agriculture news")
+ table(["Item", "Detail"],
  ["<b>ICAR 98th Foundation Day</b> (16 July)", "ICAR was set up on 16 July 1929 (as the Imperial Council of Agricultural Research); DG: Dr M.L. Jat"],
  ["<b>NABARD 45th Foundation Day</b> (12 July)", "NABARD set up on 12 July 1982"],
  ["PM-KISAN continued (31 July)", "2026-27 to 2030-31, ₹3,15,614 crore; ₹6,000 a year"],
  ["PMGKAY rice quality (2 July)", "Broken-grain limit cut from 25% to <b>10%</b> (raw rice) and 16% to 5% (parboiled) from kharif 2027-28"],
  ["Odisha Deep Sea Fishing Mission", "2026–2036; aims at 2 lakh tonnes more marine fish a year"],
  ["WTO fisheries deal", "India accepted the Agreement on Fisheries Subsidies (123rd member, 20 July)"],
  ["GI tags", "<b>Unjha cumin and fennel</b> (Gujarat); <b>Chandannagar Jalbhara</b> sweet (West Bengal) — India's GI total about 822"])
+ h("Environment")
+ table(["Item", "Detail"],
  ["Western Ghats ESA", "MoEFCC's 7th draft notification proposes about <b>56,825.7 sq km</b> in six states (Gujarat, Maharashtra, Goa, Karnataka, Kerala, Tamil Nadu) as an Ecologically Sensitive Area"],
  ["<b>Borjuli Wetland</b> (Assam)", "Notified as a <b>Biodiversity Heritage Site</b>"],
  ["Thane Creek Flamingo Sanctuary", "Will get India's first AI-based bird detection centre (Maharashtra)"],
  ["Puga Valley (Ladakh)", "India's first geothermal wells — clean energy from underground heat"],
  ["Zoological Survey of India", "First full catalogue of Indian butterflies and moths (Lepidoptera) — 13,703 species"],
  ["New species", "Deep-sea fish <b>Cyttopsis indica</b> (Indian dory) off Kerala; spiders <i>Simonia lawbah</i> (Meghalaya cave) and <i>Hamataliwa papikonda</i> (Andhra Pradesh)"],
  ["Supreme Court (29 July)", "<b>Vanashakti</b> case: no general 'after-the-fact' environmental clearances"],
  ["International Tiger Day (29 July)", "India has about 70% of the world's wild tigers; 58 tiger reserves"])
+ trap("NIPU-2026 is about <b>gas-based urea</b> plants; RCF's <b>Talcher</b> plant is <b>coal-gasification</b> based. The GAIL–RCF MoU was signed on <b>29 July 2026</b>. "
       "ICAR Foundation Day is <b>16 July</b>, NABARD's is <b>12 July</b>.")
+ key("NIPU-2026 approved by CCEA 15 July (new gas-based urea plants, RoE 12–16%, 8–9 plants); GAIL–RCF 1.27 MTPA urea plant in Vidarbha, MoU 29 July — first under NIPU-2026; "
      "PM-KISAN to 2030-31; ICAR 98th Foundation Day 16 July; NABARD 45th 12 July; Western Ghats ESA 56,825.7 sq km; Borjuli Wetland BHS; Unjha cumin and fennel GI; "
      "Lepidoptera catalogue 13,703 species.",
      "Most likely to be asked")
)),

S("c-jul-people", "July 2026 — Awards, Appointments, Deaths and Books", (
plain("The <b>72nd National Film Awards</b> were announced on 18 July: <i>Article 370</i> was Best Film, and <b>Mammootty</b> and <b>Kartik Aaryan</b> "
      "shared Best Actor. Big appointments: <b>Anurag Jain</b> as NITI Aayog CEO and <b>Pralhad Joshi</b> as Education Minister. "
      "Deaths included singer <b>S. Janaki</b>, Pandavani artist <b>Teejan Bai</b> and cricket legend <b>Garfield Sobers</b>.")
+ h("72nd National Film Awards (announced 18 July; for films of 2024)")
+ table(["Category", "Winner"],
  ["Best Feature Film", "<b><i>Article 370</i></b> (Hindi; director Aditya Suhas Jambhale)"],
  ["Best Actor (shared)", "<b>Mammootty</b> (<i>Bramayugam</i>, Malayalam) and <b>Kartik Aaryan</b> (<i>Chandu Champion</i>)"],
  ["Best Actress", "<b>Yami Gautam</b> (<i>Article 370</i>)"],
  ["Best Direction", "Rajkumar Periasamy (<i>Amaran</i>, Tamil)"],
  ["Best Popular Film", "<i>Kalki 2898 AD</i> (Telugu)"],
  ["Best Debut Director", "Randeep Hooda (<i>Swatantrya Veer Savarkar</i>)"],
  ["Non-feature", "Best Non-Feature Film <i>Bhangaar</i>; Best Documentary <i>Ram-Nami</i>"],
  ["Ceremony", "Presented by President Murmu on 22 Sept 2026 at Ekta Nagar (Gujarat); Dadasaheb Phalke Award to Anant Nag"])
+ h("Other awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Jnanpith</b> (60th, for 2025) — presented 13 July", "<b>R. Vairamuthu</b>", "Tamil poet and lyricist; 3rd Tamil winner (after Akilan, Jayakanthan)"],
  ["<b>Lokmanya Tilak National Award</b> 2026", "<b>Ajit Doval</b> (NSA)", "Announced 21 July by the Tilak Smarak Trust; presented by Amit Shah in Pune on 1 Aug"],
  ["Bintang Republik Indonesia Adipurna", "<b>PM Narendra Modi</b>", "Indonesia's highest civilian honour, 7 July, Jakarta"],
  ["ICC Hall of Fame", "<b>Sourav Ganguly</b>, <b>Anjum Chopra</b>, Kevin Pietersen", "Inducted 11 July; Anjum Chopra is the 3rd Indian woman (after Diana Edulji and Neetu David)"],
  ["WSIS Prize 2026", "DoT's <b>Samriddh Gram</b>", "Global winner, built on BharatNet"],
  ["USISPF Leadership Award 2026", "Sunil Bharti Mittal", "US–India Strategic Partnership Forum, Washington"])
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["<b>CEO, NITI Aayog</b>", "<b>Anurag Jain</b>", "1989-batch IAS (MP cadre); appointed 22 July for two years; took charge 17 Aug (Nidhi Chhibber had held charge since Feb 2026)"],
  ["Union Education Minister", "<b>Pralhad Joshi</b>", "From 25 July, after Dharmendra Pradhan resigned"],
  ["Vice Chief of the Air Staff", "Air Marshal <b>Ashutosh Dixit</b>", "1 July (became Air Chief on 31 Oct 2026)"],
  ["Foreign Secretary", "<b>Vikram Misri</b>", "Tenure extended to 14 July 2027"],
  ["CBDT Chairman", "<b>Ravi Agrawal</b>", "Re-appointed from 1 July for six months (to 31 Dec 2026)"],
  ["Secretary, Ministry of Earth Sciences", "Dr Srinivasa Kumar Tummala", "Ex-Director, INCOIS (Hyderabad)"],
  ["<b>Infosys</b> CEO-designate", "<b>Ashiss Kumar Dash</b>", "Named 23 July; MD and CEO from 1 April 2027 (succeeds Salil Parekh)"],
  ["FIDE (world chess) — interim President", "<b>Viswanathan Anand</b>", "24 July"],
  ["UK Prime Minister", "<b>Andy Burnham</b>", "20 July (replaced Keir Starmer)"])
+ h("Deaths")
+ table(["Person", "Known for", "Died"],
  ["<b>Teejan Bai</b>", "<b>Pandavani</b> folk singer (Chhattisgarh); Padma Vibhushan 2019", "5 July, Raipur"],
  ["<b>Girish Bharadwaj</b>", "'<b>Bridge Man of India</b>' — built 150+ low-cost suspension bridges; Padma Shri 2017", "7 July, Sullia (Karnataka)"],
  ["<b>S. Janaki</b>", "Playback singer, 'Nightingale of South India'; 4 National Awards; declined Padma Bhushan (2013)", "11 July, Mysuru"],
  ["<b>Poomani</b>", "Tamil novelist; Sahitya Akademi Award (2014) for <i>Agnyaadi</i>; his <i>Vekkai</i> became the film <i>Asuran</i>", "12 July"],
  ["<b>Sir Garfield Sobers</b>", "West Indies all-rounder; 365* v Pakistan (1958); first to hit six sixes in an over in first-class cricket", "17 July, aged 89"],
  ["Gen <b>V.N. Sharma</b>", "14th Chief of the Army Staff (1988–90)", "31 July, New Delhi"])
+ note("Books: no major book release of July 2026 could be confirmed for these notes.")
+ trap("Best Actor was <b>shared</b> (Mammootty and Kartik Aaryan). The 72nd awards are for films of <b>2024</b>. S. Janaki <b>declined</b> the Padma Bhushan.")
+ key("72nd National Film Awards 18 July — Best Film Article 370, Best Actor Mammootty + Kartik Aaryan, Best Actress Yami Gautam, Director Rajkumar Periasamy (Amaran), Popular Kalki 2898 AD; "
      "Jnanpith 60th to R. Vairamuthu presented 13 July; Tilak Award — Ajit Doval; ICC Hall of Fame — Ganguly, Anjum Chopra; NITI CEO Anurag Jain; Education Minister Pralhad Joshi; "
      "Infosys CEO-designate Ashiss Kumar Dash; FIDE interim President Anand; deaths — Teejan Bai, S. Janaki, Girish Bharadwaj, Garfield Sobers.",
      "Most likely to be asked")
)),

S("c-jul-sports", "July 2026 — Sports", (
plain("July had three giant events: <b>Wimbledon</b> (Sinner and Noskova), the <b>FIFA World Cup final</b> (Spain beat Argentina, 19 July) and the "
      "start of the <b>Commonwealth Games in Glasgow</b> (23 July). P.V. Sindhu won the Japan Open.")
+ h("FIFA World Cup 2026 — final 19 July")
+ p("<b>Spain</b> beat <b>Argentina 1–0 after extra time</b> at <b>MetLife Stadium</b> (East Rutherford, New Jersey, USA) on <b>19 July</b>; "
    "substitute <b>Ferran Torres</b> scored in the 106th minute. It was Spain's <b>2nd</b> title (first: 2010). The 23rd World Cup was the first with "
    "<b>48 teams</b> and three hosts (<b>USA, Canada, Mexico</b>). England beat France for third place.")
+ table(["Award", "Winner"],
  ["Golden Ball (best player)", "<b>Rodri</b> (Spain); Silver Ball Lionel Messi, Bronze Ball Kylian Mbappé"],
  ["Golden Boot (top scorer)", "<b>Kylian Mbappé</b> (France), 10 goals — first player to win it twice"],
  ["Golden Glove (goalkeeper)", "<b>Unai Simón</b> (Spain) — 7 clean sheets"],
  ["Best Young Player", "<b>Pau Cubarsí</b> (Spain)"],
  ["Fair Play", "Netherlands"],
  ["Next World Cup", "2030 — Spain, Portugal and Morocco (centenary matches in Uruguay, Argentina, Paraguay)"])
+ h("Wimbledon 2026 (29 June – 12 July)")
+ table(["Event", "Winner", "Runner-up / note"],
  ["Men's singles", "<b>Jannik Sinner</b> (Italy)", "Beat Alexander Zverev 6–7, 7–6, 6–3, 6–4 — 2nd Wimbledon in a row, 5th Grand Slam"],
  ["Women's singles", "<b>Linda Nosková</b> (Czechia)", "Beat Karolína Muchová 6–2, 5–7, 6–3 — first Grand Slam"],
  ["Men's doubles", "Henry Patten / Harri Heliövaara", "Kept their title"])
+ h("Commonwealth Games, Glasgow — the July part")
+ p("The <b>23rd Commonwealth Games</b> opened on <b>23 July</b> at the OVO Hydro, Glasgow (Scotland), with <b>74</b> teams, <b>10 sports</b> and 215 events — "
    "a smaller Games after Victoria (Australia) withdrew as host. <b>Shooting and wrestling were dropped</b>. India's flag-bearer: <b>Mirabai Chanu</b>. "
    "India's first gold: <b>Mirabai Chanu</b>, weightlifting 48 kg (26 July). Neeraj Chopra won <b>silver</b> in javelin (31 July; gold: Rumesh Pathirage, Sri Lanka, 89.75 m) "
    "and <b>Yashvir Singh</b> bronze. Final results are in the August section.")
+ h("Other results")
+ table(["Event", "Result"],
  ["<b>ICC Women's T20 World Cup</b> final (Lord's, 5 July)", "<b>Australia</b> beat England by 7 wickets — record <b>7th</b> title"],
  ["<b>Japan Open</b> badminton (Super 750, 19 July)", "<b>P.V. Sindhu</b> beat Akane Yamaguchi 21–17, 21–17 — her first Super 750 title"],
  ["Youngest India international", "<b>Vaibhav Sooryavanshi</b> debuted in a T20I v England (4 July) aged 15 years 99 days — broke Sachin Tendulkar's record"],
  ["22nd Commonwealth Table Tennis Championships (New Delhi)", "India won both men's and women's team titles; mascot 'Mayur'"],
  ["Tour de France 2026", "<b>Tadej Pogačar</b> (Slovenia) — 5th title, equal to the record"],
  ["World Rowing Cup", "Lakshay and Ujjwal Kumar Singh — India's first-ever gold at a World Rowing Cup"],
  ["FIDE", "Viswanathan Anand became interim FIDE President (24 July)"])
+ trap("The FIFA final venue was <b>MetLife Stadium, New Jersey</b>, not Los Angeles. <b>Rodri</b> won the Golden Ball, <b>Mbappé</b> the Golden Boot. "
       "Wimbledon women's champion is <b>Linda Nosková</b> (Czech), not Iga Świątek (2025 champion).")
+ key("FIFA WC 2026: Spain 1–0 Argentina (aet), 19 July, MetLife Stadium — Ferran Torres; Golden Ball Rodri, Golden Boot Mbappé (10, first twice), Golden Glove Unai Simón, "
      "Young Player Cubarsí; Wimbledon — Sinner and Nosková; Women's T20 WC — Australia (7th); CWG Glasgow opened 23 July (10 sports, shooting and wrestling dropped), "
      "first India gold Mirabai Chanu; Neeraj silver; Sindhu — Japan Open; Sooryavanshi youngest India debutant.",
      "Most likely to be asked")
)),

S("c-jul-days", "July 2026 — Important Days", (
plain("Learn the <b>date</b> and, where known, the <b>2026 theme</b> or the person each day honours. Agriculture-related days (ICAR, NABARD) "
      "matter most for ICAR exams.")
+ table(["Date", "Day", "Note / 2026 theme"],
  ["1 July", "<b>National Doctors' Day</b>", "Birth and death anniversary of <b>Dr B.C. Roy</b>; 2026 theme 'Behind the Mask: Who Heals the Healers?'"],
  ["1 July", "<b>GST Day</b> (9th)", "GST began 1 July 2017; 2026 theme 'Sugam Kar Vyavastha, Sashakt Bharat'"],
  ["1 July", "Chartered Accountants' Day", "ICAI founded 1949"],
  ["3 July", "International Plastic Bag Free Day", "—"],
  ["6 July", "World Zoonoses Day", "Louis Pasteur's first rabies vaccination (1885)"],
  ["6 July", "<b>Syama Prasad Mookerjee — 125th birth anniversary</b>", "Born 6 July 1901; founder of the Bharatiya Jana Sangh (1951)"],
  ["11 July", "<b>World Population Day</b>", "Started by UNDP in 1989"],
  ["12 July", "<b>NABARD Foundation Day</b> (45th)", "NABARD set up 12 July 1982"],
  ["15 July", "World Youth Skills Day", "UN day since 2014"],
  ["16 July", "<b>ICAR Foundation Day</b> (98th)", "ICAR founded 16 July 1929"],
  ["18 July", "Nelson Mandela International Day", "Mandela's birthday"],
  ["20 July", "International Chess Day", "FIDE founded 20 July 1924 in Paris"],
  ["20 July", "International Moon Day", "Apollo 11 Moon landing, 1969"],
  ["22 July", "National Flag Adoption Day", "Tricolour adopted by the Constituent Assembly, 1947"],
  ["24 July", "Income Tax Day", "Income tax first levied in India, 1860"],
  ["26 July", "<b>Kargil Vijay Diwas</b> (27th anniversary)", "Victory in the 1999 Kargil war (Operation Vijay)"],
  ["26 July", "International Day for the Conservation of the Mangrove Ecosystem", "UNESCO day"],
  ["28 July", "<b>World Hepatitis Day</b>", "Birthday of Dr Baruch Blumberg, who discovered the hepatitis B virus"],
  ["28 July", "World Nature Conservation Day", "—"],
  ["29 July", "<b>International Tiger Day</b>", "Agreed at the St Petersburg Tiger Summit, 2010"],
  ["30 July", "International Day of Friendship", "UN day"])
+ note("UN-day themes for 2026 that could not be confirmed from official pages are left out.")
+ trap("<b>Doctors' Day</b> (1 July) honours Dr <b>B.C. Roy</b>; <b>Kargil Vijay Diwas</b> is 26 July (1999). ICAR Day (16 July) is different from NABARD Day (12 July).")
+ key("Doctors' Day 1 July (B.C. Roy); GST Day 1 July (9th); World Population Day 11 July; NABARD Day 12 July (45th); ICAR Day 16 July (98th, founded 1929); "
      "Mandela Day 18 July; Chess Day 20 July; Flag Adoption Day 22 July; Income Tax Day 24 July; Kargil Vijay Diwas 26 July; Hepatitis Day 28 July; Tiger Day 29 July.",
      "Most likely to be asked")
)),
]

# ---------------------------------------------------------------- AUGUST 2026

AUG_SECTIONS = [

S("c-aug-national", "August 2026 — National", (
plain("August's national stories: the <b>80th Independence Day</b> speech with its '<b>Sapt Dhara</b>' (seven streams) plan, the end of the Monsoon Session "
      "(13 Aug) with many Bills passed — including the one that renamed <b>Kerala as Keralam</b> — and new mining and tribunal laws.")
+ h("80th Independence Day (15 August)")
+ p("PM Modi gave his <b>13th</b> straight Independence Day speech from the <b>Red Fort</b>. <b>Vande Mataram</b> was sung at the Red Fort for the first "
    "time, marking its 150th year. He set out <b>'Sapt Dhara'</b> — seven streams of strength for Viksit Bharat 2047:")
+ ul("The seven streams: <b>manufacturing; agriculture and food processing; technology and innovation; Gati Shakti (infrastructure); defence; green and blue economy; soft power</b>.",
     "AI skills training for <b>1 crore young people</b> in one year; a nationwide sports talent hunt for children aged 5–15; a free online coaching network for competitive exams; a volunteer civil-defence network.",
     "Energy: <b>100 GW of nuclear power by 2047</b> (helped by the SHANTI Act); more semiconductor plants to start production within 1–2 years.",
     "<b>Lakhpati Didi</b> target raised to 6 crore women (the 3 crore target was met); appeal to all parties to implement one-third reservation for women in legislatures.",
     "<b>Samudra Manthan</b> offshore exploration push (about ₹85,000 crore).",
     "The President addressed the nation on 14 Aug (eve of Independence Day). 14 Aug is <b>Vibhajan Vibhishika Smriti Divas</b>.")
+ h("Kerala becomes 'Keralam'")
+ p("The <b>Kerala (Alteration of Name) Bill, 2026</b> was passed by Lok Sabha on <b>11 Aug</b> and Rajya Sabha on <b>12 Aug</b>. The President gave assent "
    "around 17 Aug and the new name '<b>Keralam</b>' took effect on <b>25 Aug 2026</b>. It changes the First Schedule of the Constitution. A state's name "
    "is changed under <b>Article 3</b> by a simple majority law of Parliament, after the President refers the Bill to the state legislature for its views.")
+ h("Monsoon Session ends (13 Aug) — Bills passed")
+ table(["Act / Bill", "What it does"],
  ["<b>Mines and Minerals (Development and Regulation) Amendment Act, 2026</b>", "New Section 9D: states cannot tax mineral rights or mineral-bearing land except as the Centre allows (answer to the 2024 nine-judge SC verdict in <i>MADA v SAIL</i>); in force <b>23 Aug</b>"],
  ["<b>Tribunals Reforms Bill, 2026</b>", "Sets up a <b>National Tribunals Commission</b> for selecting and reviewing tribunal members; repeals the 2021 Act"],
  ["<b>MSME Development (Amendment) Bill, 2026</b>", "Centre to notify MSME limits; payment disputes mediated within 90 days; central PSUs to pay MSMEs through <b>TReDS</b>"],
  ["<b>Bankers' Books Evidence Bill, 2026</b>", "Replaces the 1891 Act; electronic bank records accepted as evidence"],
  ["Taxation and Other Laws (Amendment) Bill, 2026", "Tax exemptions on government securities for some foreign bodies; diamond trading in notified zones"],
  ["National Co-operative Development Corporation (Amendment) Bill, 2026", "Widens NCDC's role in co-operative development"],
  ["Pending", "Indian Statistical Institute Bill, 2026 (introduced 3 Aug); FCRA Amendment Bill sent to a Joint Parliamentary Committee"])
+ p("The session ran from 20 July to 13 Aug. Frequent disruptions meant Lok Sabha worked for only about 15% of its scheduled time.")
+ h("Other national news")
+ table(["Item", "Detail"],
  ["Alluri Sitarama Raju International Airport", "New airport at <b>Bhogapuram</b> (Vizianagaram, Andhra Pradesh) opened by the PM on 1 Aug"],
  ["<b>Har Ghar Tiranga</b> 2026", "5th edition, 9–17 Aug, theme '150 years of Vande Mataram'; Ministry of Culture"],
  ["DRDO missile technology to industry (25 Aug)", "Defence Minister approved transfer of conventional missile technologies (e.g., Astra, Pralay) to Indian companies; strategic missiles like Agni excluded"],
  ["Ladakh", "India's first guided high-altitude wildlife safari approved (6 Aug)"],
  ["Chamoli tunnel accident (13 Aug)", "Flooding at the Vishnugad–Pipalkoti hydro project tunnel (THDC, on the Alaknanda), Uttarakhand; several workers died"],
  ["Gallantry awards (14 Aug)", "78 awards incl. 9 Kirti Chakras (7 posthumous) and 19 Shaurya Chakras"],
  ["UPI turns 10 (25 Aug)", "Pilot launched by NPCI on 11 April 2016, live for the public from 25 Aug 2016; about half of the world's real-time payments; live in about 11 countries"],
  ["PM Jan Dhan Yojana turns 12 (28 Aug)", "About 59 crore accounts, deposits about ₹3.17 lakh crore; 55.7% held by women"],
  ["VB-G RAM G audit rules (draft)", "Social audit of all works in each gram panchayat at least once every six months"])
+ trap("Renaming a state needs only a <b>simple majority</b> law under <b>Article 3</b> — not a constitutional amendment under Article 368. "
       "'Sapt Dhara' has <b>seven</b> streams. The new MMDR section is <b>9D</b>.")
+ key("80th Independence Day — Modi's 13th speech, 'Sapt Dhara' seven streams, AI skilling for 1 crore youth, 100 GW nuclear by 2047, Lakhpati Didi target 6 crore, Vande Mataram at Red Fort first time; "
      "Kerala → Keralam (LS 11 Aug, RS 12 Aug, in effect 25 Aug; Article 3); Monsoon Session 20 July–13 Aug; MMDR Amendment Act (Section 9D) in force 23 Aug; "
      "National Tribunals Commission; Bankers' Books Evidence Act replaces 1891 law; Har Ghar Tiranga 9–17 Aug; UPI 10 years (25 Aug); PMJDY 12 years.",
      "Most likely to be asked")
)),

S("c-aug-economy", "August 2026 — Economy, Banking and Business", (
plain("The RBI kept the <b>repo rate at 5.25%</b> on 5 Aug for the fourth meeting in a row. On 31 Aug, data showed GDP grew <b>7.8%</b> in April–June. "
      "Inflation kept rising slowly, exports hit a July record and forex reserves crossed $700 billion again.")
+ h("RBI Monetary Policy (3–5 Aug)")
+ table(["Item", "Decision"],
  ["Repo rate", "<b>5.25%</b> — unchanged; <b>4th</b> pause in a row; vote unanimous (6–0)"],
  ["SDF / MSF and Bank Rate", "<b>5.00%</b> / <b>5.50%</b>"],
  ["Stance", "<b>Neutral</b>"],
  ["GDP forecast 2026-27", "Raised to <b>6.7%</b> (from 6.6%)"],
  ["CPI inflation forecast 2026-27", "Cut to <b>5.0%</b> (from 5.1%)"],
  ["Other", "Forex reserves about $693 billion (over 10 months of imports); <b>polymer notes</b> expected from the next financial year. Governor: <b>Sanjay Malhotra</b>"],
  ["Next meeting", "5–7 Oct 2026 — the RBI then <b>raised</b> repo to 5.50%"])
+ h("GDP for Q1 2026-27 (released 31 Aug)")
+ p("The National Statistics Office (MoSPI) said real GDP grew <b>7.8%</b> in <b>April–June 2026</b> (Q1 of 2026-27), up from 6.9% a year earlier and above "
    "the RBI's 7% estimate. Real GVA grew <b>8.2%</b>; nominal GDP grew 10.3%. Manufacturing grew 9.2% and financial, real estate and professional "
    "services 12.1%; <b>agriculture grew only 3.6%</b> (4.4% a year earlier); mining shrank 2.4%. Q4 2025-26 growth was revised up to 8.6%. "
    "Base year: <b>2022-23</b>.")
+ h("Other data released in August")
+ table(["Data", "Figure"],
  ["<b>CPI inflation, July</b> (12 Aug)", "<b>4.45%</b> (June 4.38%) — a 19-month high; food 5.52%"],
  ["<b>WPI inflation, July</b> (14 Aug)", "9.78% (June 9.87%); fuel and power 20.05%"],
  ["Merchandise exports, July (13 Aug)", "<b>$44.24 billion</b>, up 19.6% — a record for July; trade deficit $31.98 billion"],
  ["Forex reserves (week to 7 Aug)", "<b>$707 billion</b>, up $14.1 billion in a week; all-time high $728.49 billion (27 Feb 2026)"],
  ["IIP, Q1 2026-27", "Industrial output up 6.2%"],
  ["GST, August (data of 1 Sept)", "Gross <b>₹1,99,853 crore</b> (about ₹2 lakh crore), up 14.8%"])
+ h("Policy and business")
+ table(["Item", "Detail"],
  ["<b>FAST-DS</b> (16 Aug – 31 Dec 2026)", "One-time scheme for small taxpayers to declare undisclosed foreign assets; pay 60% in total and get immunity under the Black Money Act, 2015"],
  ["Mobile Phone Manufacturing Scheme notified (21 Aug)", "₹62,500 crore, 2026-27 to 2030-31; replaces the PLI scheme for mobiles"],
  ["<b>BHAVYA-Rasayan</b>", "₹3,030 crore scheme for three greenfield <b>chemical parks</b> (2026-27 to 2030-31), up to ₹1,000 crore each"],
  ["GOBARdhan — National Circular Bioenergy Scheme", "Cabinet-approved, 2026-27 to 2035-36, about ₹23,731 crore; support for compressed biogas (CBG) plants"],
  ["Incentive for household piped gas (PNG)", "City gas firms get cheap APM gas for each new home connection"],
  ["Airports for private operation", "PPPAC cleared 11 AAI airports in five bundles on 50-year leases (24 Aug)"],
  ["<b>Apple</b>", "<b>John Ternus</b> took over as CEO on <b>1 Sept 2026</b> (announced April); Tim Cook became executive chairman"],
  ["Reliance + Rolls-Royce (14 Aug)", "Plan to co-develop an engine for India's <b>AMCA</b> fifth-generation fighter"])
+ h("Reports (August)")
+ table(["Report", "Detail"],
  ["FAO Food Price Index, July (7 Aug)", "131.1 points — highest since January 2023"],
  ["NITI Aayog", "'Reimagining Skilling for Viksit Bharat@2047'"],
  ["US 'Great Transshipment' report (13 Aug)", "Put India in the top tier with Canada, EU, Japan; no new tariff on India"])
+ trap("The RBI <b>did not cut or raise</b> rates in August — repo stayed 5.25%; the hike to 5.50% came in <b>October</b>. "
       "Q1 GDP (7.8%) is for <b>April–June</b>, released on the <b>last working day of August</b>.")
+ key("RBI 5 Aug: repo 5.25% unchanged (4th pause), SDF 5.00%, MSF 5.50%, neutral; GDP forecast 6.7%, CPI 5.0%; Q1 2026-27 GDP 7.8% (GVA 8.2%, agriculture 3.6%), released 31 Aug; "
      "CPI July 4.45%, WPI July 9.78%; July exports $44.24 bn (record for July); forex $707 bn; FAST-DS black-money window to 31 Dec; BHAVYA-Rasayan chemical parks ₹3,030 crore; "
      "Apple CEO John Ternus from 1 Sept.",
      "Most likely to be asked")
)),

S("c-aug-intl", "August 2026 — International", (
plain("August ended with PM Modi in Central Asia: a state visit to <b>Uzbekistan</b> (29–30 Aug) and the <b>SCO summit in Bishkek</b> (31 Aug – 1 Sept). "
      "The UN desertification conference (<b>UNCCD COP17</b>) met in Mongolia, and Bangladesh got a new President.")
+ h("26th SCO Summit — Bishkek, Kyrgyzstan (31 Aug – 1 Sept)")
+ p("Leaders of the <b>Shanghai Cooperation Organisation</b> met in <b>Bishkek</b> in the SCO's <b>25th year</b> (founded 15 June 2001, Shanghai). "
    "They adopted the <b>Bishkek Declaration</b>. India pushed for <b>English as an official SCO language</b> (agreed) and a civilisational dialogue forum; "
    "the declaration said 'double standards' on terrorism were unacceptable. PM Modi spoke of three pillars — <b>Security, Connectivity, Opportunity</b> — "
    "and said connectivity must respect sovereignty (a reference to CPEC). <b>Pakistan</b> takes the chair for 2027.")
+ ul("SCO: 10 members (India and Pakistan joined 2017, Iran 2023, Belarus 2024); HQ (Secretariat) <b>Beijing</b>; anti-terror body RATS in <b>Tashkent</b>.",
     "Official languages before 2026: Russian and Chinese.")
+ h("PM Modi in Uzbekistan (29–30 Aug, Tashkent)")
+ p("India and Uzbekistan raised their ties to a <b>Comprehensive Strategic Partnership</b>, set a trade target of <b>$5 billion by 2030</b>, "
    "and signed about 11 agreements (critical minerals, a long-term <b>uranium</b> supply framework, UPI, health, education). President "
    "<b>Shavkat Mirziyoyev</b> gave Modi the <b>Oliy Darajali Do'stlik</b> order, Uzbekistan's highest honour for foreign leaders.")
+ h("UNCCD COP17 — Ulaanbaatar, Mongolia (17–28 Aug)")
+ p("The 17th Conference of Parties of the <b>UN Convention to Combat Desertification</b> met under the theme '<b>Restoring Land. Restoring Hope.</b>' "
    "It launched a <b>Rangelands Flagship Initiative</b> (about $1.2 billion) and a Drought Resilience Investment Facility; a <b>Global Pastoralist "
    "Declaration</b> was presented (2026 is the International Year of Rangelands and Pastoralists). No binding drought protocol was agreed. "
    "<b>COP18: Egypt (Sharm El-Sheikh), 2028</b>. UNCCD: adopted 1994, HQ <b>Bonn</b>; India hosted COP14 (Greater Noida, 2019).")
+ h("Other international news")
+ table(["Item", "Detail"],
  ["<b>Bangladesh</b>", "<b>Mirza Fakhrul Islam Alamgir</b> (BNP) elected the 23rd President after Mohammed Shahabuddin resigned on 24 July"],
  ["<b>Norway</b>", "King <b>Harald V</b> died on 28 Aug, aged 89 (reigned since 1991); his son became King <b>Haakon VIII</b>"],
  ["BRICS (India chair)", "BRICS Youth Summit, Gandhinagar (19–20 Aug); the 18th BRICS summit followed in New Delhi in September"],
  ["India–Morocco", "7th Joint Commission (24–25 Aug); aim to double trade in five years"],
  ["Nepal floods", "India sent about 47.5 tonnes of relief material"],
  ["China", "Former Premier <b>Zhu Rongji</b> (1998–2003) died on 12 Aug"],
  ["US–Iran", "Stand-off over the Strait of Hormuz; crude oil near $94 a barrel in late August"])
+ trap("The 2026 SCO summit was in <b>Bishkek</b> (2025: Tianjin, China). UNCCD COP17 was in <b>Ulaanbaatar</b>; the climate COP31 was in Antalya and the biodiversity COP17 in Yerevan. "
       "UNCCD's HQ is <b>Bonn</b>.")
+ key("26th SCO summit, Bishkek, 31 Aug–1 Sept — Bishkek Declaration, English made an official SCO language, Pakistan next chair; Modi in Tashkent 29–30 Aug — Comprehensive Strategic Partnership, "
      "$5 bn trade by 2030, uranium, Oliy Darajali Do'stlik order; UNCCD COP17 Ulaanbaatar 17–28 Aug ('Restoring Land. Restoring Hope.'), COP18 Egypt 2028; "
      "Bangladesh President Mirza Fakhrul Islam Alamgir; Norway's new King Haakon VIII.",
      "Most likely to be asked")
)),

S("c-aug-scitech", "August 2026 — Science, Technology and Defence", (
plain("August's defence news centred on self-reliance: DRDO missile technology opened to private industry, a sixth indigenisation list, and new "
      "warships. In space, NASA launched the <b>Nancy Grace Roman Space Telescope</b>, and India celebrated its third National Space Day.")
+ h("Defence")
+ table(["Item", "Detail"],
  ["DRDO missile technology transfer (25 Aug)", "Conventional missile technologies (e.g., <b>Astra</b> air-to-air, <b>Pralay</b>) to be given to Indian firms chosen by bidding as Development-cum-Production Partners; strategic missiles (Agni) excluded"],
  ["<b>6th Positive Indigenisation List</b> (18 Aug)", "<b>405</b> items (389 DPSU + 16 Coast Guard), business potential about ₹3,070 crore — these can only be bought from Indian makers"],
  ["<b>MQ-9B Sea Guardian</b> lease (17 Aug)", "₹1,943 crore contract with General Atomics to lease two drones for the Navy for 30 months"],
  ["<b>Mangrol</b> (21 Aug)", "3rd of 8 anti-submarine shallow-water craft built by <b>Cochin Shipyard</b>; over 80% Indian content"],
  ["AMCA engine", "Reliance and Rolls-Royce to explore co-developing the engine for the <b>Advanced Medium Combat Aircraft</b> (14 Aug)"],
  ["Rotating Detonation Engine", "Start-up D-Propulse tested India's first indigenous 5 kN air-breathing RDE at a DRDO facility, Hyderabad"],
  ["Exercise <b>Sahyog Hop Tac</b>", "India–Vietnam Coast Guard exercise, 2nd edition, off Chennai (ended 27 Aug)"],
  ["India–US EOD exercise", "8th edition (explosive-ordnance disposal), Kochi, 10–14 Aug"],
  ["Exercise Pitch Black", "Ended 7 Aug in Australia (IAF Rafales' first time)"],
  ["Army Chief in Nepal", "Gen <b>Dhiraj Seth</b> made Honorary General of the Nepal Army (17 Aug) — a tradition since 1950"])
+ h("Space and science")
+ table(["Item", "Detail"],
  ["<b>National Space Day</b> (23 Aug, 3rd edition)", "Marks <b>Chandrayaan-3</b>'s landing near the Moon's south pole (23 Aug 2023, 'Shiv Shakti point'); 2026 theme 'Towards Viksit Bharat: Innovating, Collaborating and Aspiring to Global Space Leadership'"],
  ["ISRO and rockets", "IN-SPACe chairman Pawan Goenka said rocket-making will move increasingly to private industry (21 Aug)"],
  ["<b>Nancy Grace Roman Space Telescope</b> (NASA)", "Launched <b>30 Aug</b> on a SpaceX <b>Falcon Heavy</b> from Kennedy Space Center; will study dark energy, dark matter and exoplanets from the Sun–Earth <b>L2</b> point"],
  ["Spacewalk", "ESA astronaut <b>Sophie Adenot</b> became the first French woman to walk in space (18 Aug, from the ISS)"],
  ["Total solar eclipse (12 Aug)", "Seen from Greenland, Iceland, northern Spain; not visible from India — first total eclipse on mainland Europe since 1999"],
  ["Awards to scientists", "<b>Dirac Medal</b> (ICTP) 2026 — <b>Deepak Dhar</b> (shared); <b>COSPAR Vikram Sarabhai Medal</b> — <b>Annapurni Subramaniam</b> (Director, IIA Bengaluru), first Indian woman"],
  ["Telecom", "Telecommunications (User Identification) Rules, 2026 — biometric verification for new SIM connections"],
  ["Health", "Fixed-dose combinations of chlorpheniramine + phenylephrine banned for children under four (22 Aug)"])
+ trap("National Space Day is <b>23 August</b> (Chandrayaan-3 landing, 2023); National Science Day is 28 Feb. The Roman telescope works from <b>L2</b>, like James Webb.")
+ key("DRDO missile tech (Astra, Pralay) to private industry 25 Aug; 6th Positive Indigenisation List 405 items; MQ-9B Sea Guardian lease ₹1,943 crore; Mangrol ASW-SWC (Cochin Shipyard); "
      "Reliance–Rolls-Royce AMCA engine; National Space Day 23 Aug (3rd); Roman Space Telescope launched 30 Aug on Falcon Heavy (L2); Sophie Adenot first French woman spacewalker; "
      "Dirac Medal Deepak Dhar; COSPAR Sarabhai Medal Annapurni Subramaniam.",
      "Most likely to be asked")
)),

S("c-aug-env", "August 2026 — Environment and Agriculture", (
plain("August's environment news: a new Ramsar site in <b>Arunachal Pradesh</b>, the UN desertification conference in Mongolia, and a new bioenergy "
      "scheme. For farming, Q1 data showed slow agriculture growth (3.6%).")
+ h("Glaw Lake — India's 101st Ramsar site (3 Aug)")
+ p("<b>Glaw Lake</b> in <b>Lohit district, Arunachal Pradesh</b>, inside the <b>Kamlang Tiger Reserve</b>, became India's <b>101st Ramsar site</b> "
    "and the <b>first in Arunachal Pradesh</b> (announced by Environment Minister Bhupender Yadav). The Ramsar Convention was signed in 1971 at "
    "Ramsar, Iran; India joined in 1982 (first sites: Chilika and Keoladeo). India had 26 sites in 2014; by October 2026 the number was 103.")
+ h("UNCCD COP17 (Ulaanbaatar, 17–28 Aug)")
+ p("Theme '<b>Restoring Land. Restoring Hope.</b>' Outcomes: a <b>Rangelands Flagship Initiative</b>, a drought investment facility, a Global Pastoralist "
    "Declaration; drought will stay a separate agenda item. India released its first <b>guide to grasslands and open natural ecosystems</b> (with ATREE and "
    "IUCN), arguing that such lands are not 'wastelands'. COP18: <b>Egypt, 2028</b>.")
+ h("Agriculture and rural schemes")
+ table(["Item", "Detail"],
  ["Q1 agriculture growth", "<b>3.6%</b> in April–June 2026 (4.4% a year earlier)"],
  ["<b>Mission Samriddh Gaon</b> (25 Aug)", "Launched by Shivraj Singh Chouhan — village convergence mission for poverty-free villages; pilots in Budni and Khategaon blocks (MP)"],
  ["GOBARdhan — National Circular Bioenergy Scheme", "2026-27 to 2035-36, about ₹23,731 crore; turns farm and cattle waste into compressed biogas"],
  ["NCDC (Amendment) Bill passed", "Widens the National Co-operative Development Corporation's role"],
  ["Parliament committee on fertilisers", "Recommended action against 'forced bundling' (making farmers buy other products with subsidised fertiliser)"],
  ["VB-G RAM G", "Draft rules on audits and social audits (comments till 6 Sept)"])
+ h("Other environment news")
+ table(["Item", "Detail"],
  ["Ladakh wildlife safari", "India's first guided high-altitude safari (snow leopard country — Hemis, Changthang)"],
  ["Gujarat night safari", "Desert zoo and night safari at Juna Deesa (Banaskantha), approved by the Central Zoo Authority"],
  ["Parliament committee on Himalayan forest fires", "Suggested a geostationary satellite for round-the-clock fire watch and listing forest fires as a disaster"],
  ["Nepal floods", "India sent relief (about 47.5 tonnes)"])
+ trap("Glaw Lake is India's <b>101st</b> Ramsar site and Arunachal's <b>first</b>. Desertification COP17 = <b>Ulaanbaatar</b>; biodiversity COP17 = <b>Yerevan</b>.")
+ key("Glaw Lake (Lohit, Kamlang TR) 101st Ramsar site, first in Arunachal, 3 Aug; Ramsar 1971, India joined 1982; UNCCD COP17 Ulaanbaatar 17–28 Aug, Rangelands Flagship Initiative, COP18 Egypt 2028; "
      "grasslands guide (ATREE); Q1 farm growth 3.6%; Mission Samriddh Gaon; GOBARdhan bioenergy scheme to 2035-36.",
      "Most likely to be asked")
)),

S("c-aug-people", "August 2026 — Awards, Appointments, Deaths and Books", (
plain("The <b>Ramon Magsaysay Award</b> winners were named on 31 Aug (no Indian this year). <b>Anurag Jain</b> took charge as NITI Aayog CEO. "
      "The 2025 National Sports Awards had <b>no Khel Ratna</b>. Deaths included actress <b>Sowcar Janaki</b>.")
+ h("Ramon Magsaysay Award 2026 (announced 31 Aug)")
+ table(["Awardee", "Country", "Known for"],
  ["<b>Tommy Koh</b>", "Singapore", "Diplomat and law professor; chaired the UN Law of the Sea conference"],
  ["<b>Runa Khan</b>", "Bangladesh", "Social entrepreneur; founder of Friendship (NGO for river and coastal communities)"],
  ["<b>Bo Kyi</b>", "Myanmar", "Human rights activist for political prisoners"])
+ p("Announced on 31 Aug, the birth anniversary of Philippine President Ramon Magsaysay; ceremony in Manila on 15 Nov. No Indian winner in 2026. "
    "Called 'Asia's Nobel Prize'; started 1957.")
+ h("Other awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>National Sports Awards</b> (2025 cycle) — announced 18 Aug", "<b>No Khel Ratna</b>", "Arjuna awards incl. Divya Deshmukh, Vidit Gujrathi, Tejaswin Shankar, Treesa Jolly, Gayatri Gopichand; Lifetime: I. Arumainayagam; selection panel chaired by Justice (retd) Arun Kumar Mishra; presented 13 Nov"],
  ["<b>Sangeet Natak Akademi</b> Fellowships and Awards (2024, 2025)", "115 artists", "Presented by the President, 13 Aug; 7 Fellows (Akademi Ratna) incl. Rita Ganguly, Sudharani Raghupathy"],
  ["<b>Gallantry awards</b> (14 Aug)", "78 awards", "9 Kirti Chakras (7 posthumous), 19 Shaurya Chakras"],
  ["<b>National Teachers' Awards</b> 2026", "About 48 teachers", "Announced 21 Aug; presented on 5 Sept (Teachers' Day)"],
  ["<b>Lokmanya Tilak National Award</b>", "<b>Ajit Doval</b>", "Presented 1 Aug, Pune, by Amit Shah"],
  ["Oliy Darajali Do'stlik order (Uzbekistan)", "<b>PM Modi</b>", "30 Aug, Tashkent"],
  ["<b>Dirac Medal</b> (ICTP) 2026", "<b>Deepak Dhar</b> (shared)", "Statistical physics; announced 8 Aug"],
  ["<b>COSPAR Vikram Sarabhai Medal</b>", "<b>Annapurni Subramaniam</b>", "Director, Indian Institute of Astrophysics; first Indian woman to get it"],
  ["<b>Sarala Puraskar</b> (47th)", "Dr Ashutosh Parida", "Odia literature award for <i>Bishwas De Pruthwi</i>"],
  ["Miss Universe India 2026", "Kaziah Liz Mejo (Keralam)", "Crowned 23 Aug, Jaipur"])
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["<b>CEO, NITI Aayog</b>", "<b>Anurag Jain</b>", "Took charge <b>17 Aug</b>; NITI Vice-Chairperson: Ashok Kumar Lahiri"],
  ["President of Bangladesh (23rd)", "<b>Mirza Fakhrul Islam Alamgir</b>", "After Mohammed Shahabuddin resigned (24 July)"],
  ["King of Norway", "<b>Haakon VIII</b>", "28 Aug, after King Harald V died"],
  ["Apple CEO", "<b>John Ternus</b>", "From 1 Sept 2026 (succeeds Tim Cook, who becomes executive chairman)"])
+ h("Deaths")
+ table(["Person", "Known for", "Died"],
  ["<b>D.Y. Patil</b>", "Educationist and politician; former Governor of Tripura, Bihar and West Bengal", "4 Aug"],
  ["<b>Zhu Rongji</b>", "Premier of China, 1998–2003; led economic reforms", "12 Aug, Beijing"],
  ["<b>Sajjan Kumar</b>", "Former Congress MP; was serving a life sentence in a 1984 anti-Sikh riots case", "20 Aug, Delhi"],
  ["<b>Sowcar Janaki</b>", "Actress (debut <i>Shavukaru</i>, 1950) in Telugu, Tamil, Kannada films; Padma Shri 2022", "21 Aug, Chennai, aged 94"],
  ["<b>King Harald V</b>", "King of Norway since 1991", "28 Aug, aged 89"])
+ note("Books: no major book release of August 2026 could be confirmed for these notes.")
+ trap("There was <b>no Indian</b> Magsaysay winner in 2026 and <b>no Khel Ratna</b> for 2025. Anurag Jain is NITI's <b>CEO</b>; the Vice-Chairperson is Ashok Kumar Lahiri.")
+ key("Magsaysay 2026 (31 Aug): Tommy Koh (Singapore), Runa Khan (Bangladesh), Bo Kyi (Myanmar) — no Indian; National Sports Awards 2025 — no Khel Ratna, announced 18 Aug; "
      "Sangeet Natak Akademi awards 13 Aug; 78 gallantry awards incl. 9 Kirti Chakras; Dirac Medal Deepak Dhar; COSPAR Sarabhai Medal Annapurni Subramaniam; "
      "NITI CEO Anurag Jain took charge 17 Aug; Bangladesh President Mirza Fakhrul; Norway King Haakon VIII; deaths — Sowcar Janaki, Zhu Rongji, D.Y. Patil.",
      "Most likely to be asked")
)),

S("c-aug-sports", "August 2026 — Sports", (
plain("The <b>Glasgow Commonwealth Games</b> ended on 2 Aug with India <b>4th (39 medals)</b>. The <b>Hockey World Cup</b> in Belgium and the Netherlands "
      "went to <b>Germany</b> (men) and <b>Argentina</b> (women). R. Praggnanandhaa won the <b>Grand Chess Tour</b>.")
+ h("Commonwealth Games 2026, Glasgow (23 July – 2 Aug) — final")
+ table(["Rank", "Team", "Gold", "Silver", "Bronze", "Total"],
  ["1", "<b>Australia</b>", "70", "45", "56", "171"],
  ["2", "England", "29", "45", "36", "110"],
  ["3", "Canada", "19", "20", "23", "62"],
  ["4", "<b>India</b>", "<b>13</b>", "<b>17</b>", "<b>9</b>", "<b>39</b>"],
  ["5", "Scotland (host)", "13", "9", "17", "39"])
+ p("India finished ahead of Scotland on silver medals. 39 was India's lowest tally in 24 years (shooting and wrestling were dropped). "
    "<b>Boxing</b> gave 10 medals including <b>7 golds</b>. Women won 8 of India's 13 golds. Closing flag-bearer: <b>Jaismine Lamboria</b>. At the closing "
    "ceremony (2 Aug) the Commonwealth flag passed to <b>Ahmedabad</b>, host of the <b>2030 centenary Games</b>.")
+ table(["Sport", "India's gold medallists"],
  ["Weightlifting", "<b>Mirabai Chanu</b> (women's 48 kg) — India's first gold; her 3rd CWG gold in a row"],
  ["Boxing (7)", "Sakshi Chaudhary (51 kg), Preeti Pawar (54 kg), <b>Jaismine Lamboria</b> (57 kg), Priya Ghanghas (60 kg), Arundhati Choudhary (70 kg), Sachin Siwach (men's 60 kg), Ankush Panghal (men's 80 kg)"],
  ["Judo (2)", "<b>Asmita Dey</b> (women's 48 kg) and <b>Harsh Singh</b> (men's 60 kg) — India's first CWG judo golds"],
  ["Para-athletics (3)", "<b>Sharmila Dhankar</b> (women's shot put F57), Soman Rana (men's shot put F57), Dilip Mahadu Gavit (men's 100 m T47)"])
+ ul("Other medals: <b>Neeraj Chopra</b> silver and Yashvir Singh bronze (javelin; gold Rumesh Pathirage, Sri Lanka); <b>Gulveer Singh</b> silver (10,000 m) and bronze (5,000 m) — India's only double medallist; "
     "<b>Tejaswin Shankar</b> bronze in decathlon — India's first CWG decathlon medal; Lovepreet Singh silver (weightlifting +110 kg).")
+ h("FIH Hockey World Cup 2026 (Belgium and Netherlands, 15–30 Aug)")
+ table(["Event", "Result", "India"],
  ["Men (final 30 Aug, <b>Wavre</b>, Belgium)", "<b>Germany</b> beat Spain 1–0 — 4th title, equal to Pakistan's record; back-to-back champions", "<b>8th</b>; beat Pakistan 5–3 in the group (captain Harmanpreet Singh; coach Craig Fulton)"],
  ["Women (final 29 Aug, <b>Amstelveen</b>, Netherlands)", "<b>Argentina</b> beat the Netherlands on penalties (1–1) — 3rd title, first since 2010", "<b>5th</b> (beat Germany 3–1) — best since 1974"])
+ h("Other results")
+ table(["Event", "Result"],
  ["<b>Grand Chess Tour</b> Finals, Saint Louis (27 Aug)", "<b>R. Praggnanandhaa</b> beat Fabiano Caruana — first Indian to win the Grand Chess Tour ($200,000)"],
  ["<b>BWF World Championships</b>, New Delhi (17–23 Aug)", "First in India since 2009; India's only medal — women's doubles <b>bronze</b> (Treesa Jolly / Gayatri Gopichand)"],
  ["<b>Korea Masters</b> (Super 300, 9 Aug)", "<b>Ashmita Chaliha</b> — first Indian to win it; her first World Tour title"],
  ["Diamond League, Lausanne (21 Aug)", "Neeraj Chopra 2nd (88.05 m); Rumesh Pathirage won"],
  ["World Athletics U20 Championships (Eugene, USA)", "India 3 medals — silvers for Ashish Yadav (javelin) and Basant Kumar Meghwal (high jump), bronze Shahnavaz Khan (long jump)"],
  ["U20 World Wrestling", "<b>Kajal Dhochak</b> — second straight title (women's 76 kg)"],
  ["FISU World University Squash", "Suraj Kumar Chand — first Indian men's individual gold"],
  ["Asian Games 2026 squad", "492 athletes approved (22 Aug) for Aichi–Nagoya, Japan (19 Sept – 4 Oct)"],
  ["National Sports Day (29 Aug)", "Dhyan Chand's 121st birth anniversary; 'Ek Ghanta Khel Ke Maidan Mein' campaign"],
  ["Formula 1 — Dutch GP (Zandvoort)", "Lando Norris won"])
+ trap("India's CWG 2026 rank was <b>4th</b> with <b>39</b> medals (2022 Birmingham: 61 medals, also 4th). Men's hockey World Cup winner: <b>Germany</b> (not Belgium or the Netherlands). "
       "The 2030 Commonwealth Games are in <b>Ahmedabad</b>.")
+ key("CWG Glasgow ended 2 Aug: Australia 1st (70 gold, 171), India 4th — 39 medals (13-17-9), 7 boxing golds, first judo golds (Asmita Dey, Harsh Singh), Neeraj silver; flag to Ahmedabad 2030; "
      "Hockey WC — men Germany 1–0 Spain (Wavre, 4th title; India 8th), women Argentina (India 5th); Praggnanandhaa — Grand Chess Tour; BWF Worlds New Delhi — Treesa–Gayatri bronze; "
      "Ashmita Chaliha — Korea Masters; Kajal Dhochak U20 world champion.",
      "Most likely to be asked")
)),

S("c-aug-days", "August 2026 — Important Days", (
plain("August is the month of freedom anniversaries (Quit India, Independence Day) and several UN days. National Space Day (23 Aug) and National "
      "Sports Day (29 Aug) are asked often.")
+ table(["Date", "Day", "Note / 2026 theme"],
  ["6 Aug", "Hiroshima Day", "Atom bomb on Hiroshima, 1945"],
  ["7 Aug", "<b>National Handloom Day</b> (12th)", "Remembers the Swadeshi Movement launched 7 Aug 1905; Ministry of Textiles"],
  ["9 Aug", "<b>Quit India Day</b> (August Kranti)", "Quit India Movement launched 8–9 Aug 1942 ('Do or Die', Gowalia Tank, Bombay)"],
  ["9 Aug", "International Day of the World's Indigenous Peoples", "UN day"],
  ["9 Aug", "Nagasaki Day", "Atom bomb on Nagasaki, 1945"],
  ["9–17 Aug", "<b>Har Ghar Tiranga</b> (5th edition)", "Theme: 150 years of Vande Mataram"],
  ["10 Aug", "World Biofuel Day", "Rudolf Diesel ran an engine on peanut oil, 1893"],
  ["12 Aug", "<b>International Youth Day</b>", "UN day since 2000"],
  ["12 Aug", "World Elephant Day", "—"],
  ["14 Aug", "<b>Vibhajan Vibhishika Smriti Divas</b>", "Partition Horrors Remembrance Day (since 2021)"],
  ["15 Aug", "<b>Independence Day</b> (80th)", "PM's 13th Red Fort speech; 'Sapt Dhara'"],
  ["19 Aug", "World Humanitarian Day", "2003 bombing of the UN office in Baghdad"],
  ["19 Aug", "World Photography Day", "—"],
  ["20 Aug", "Sadbhavana Diwas", "Birth anniversary of Rajiv Gandhi"],
  ["23 Aug", "<b>National Space Day</b> (3rd)", "Chandrayaan-3 landing, 2023; theme 'Towards Viksit Bharat: Innovating, Collaborating and Aspiring to Global Space Leadership'"],
  ["25 Aug", "UPI's 10th anniversary", "Pilot 11 April 2016; public launch 25 Aug 2016 (NPCI)"],
  ["28 Aug", "PM Jan Dhan Yojana — 12 years", "Launched 28 Aug 2014"],
  ["29 Aug", "<b>National Sports Day</b>", "Birth anniversary of <b>Major Dhyan Chand</b> (born 1905 — 121st in 2026)"],
  ["29 Aug", "International Day against Nuclear Tests", "Closure of the Semipalatinsk test site (Kazakhstan), 1991"])
+ note("UN-day themes for 2026 that could not be confirmed from official pages are left out.")
+ trap("National Space Day is <b>23 Aug</b>; National Sports Day is <b>29 Aug</b> (Dhyan Chand). Quit India Day is <b>9 Aug</b> (movement launched on the night of 8 Aug 1942).")
+ key("Handloom Day 7 Aug (1905 Swadeshi); Quit India Day 9 Aug; Indigenous Peoples' Day 9 Aug; Biofuel Day 10 Aug; Youth Day 12 Aug; Partition Horrors Remembrance Day 14 Aug; "
      "80th Independence Day 15 Aug; Humanitarian Day 19 Aug; Sadbhavana Diwas 20 Aug; National Space Day 23 Aug (3rd); National Sports Day 29 Aug (Dhyan Chand, 121st); Har Ghar Tiranga 9–17 Aug.",
      "Most likely to be asked")
)),
]

PARTS = [("July 2026", "July", JUL_SECTIONS), ("August 2026", "August", AUG_SECTIONS)]
SECTIONS = JUL_SECTIONS + AUG_SECTIONS  # flat list, for quick tests; the page uses PARTS
