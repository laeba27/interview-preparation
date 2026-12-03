"""Year in Review — topic-wise revision of 2026 current affairs (notes/current-affairs-2026.html).

A compilation only: every fact here is taken from the month modules m01_02 … m11_12 (researched Dec 2026). No new facts were
added. Where two modules disagree, the value from the module covering the month of the event is used, or the disputed detail
is left out.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Year in Review — Topic-wise Revision"
NAV = "Topic-wise Revision"

# ---------------------------------------------------------------------------------------------------------------------------
# 1. 2026 AT A GLANCE
# ---------------------------------------------------------------------------------------------------------------------------

REV_TIMELINE = S("c-rev-timeline", "2026 at a Glance — The Biggest Stories of Each Month", (
plain("One table for the whole year: the 5–8 stories from each month that examiners ask most. Read it first to fix the order of events "
      "in your head; the topic-wise tables below give the details.",
      analogy="Think of this as the year's front pages pinned on one wall — one glance shows what came before what.")
+ table(["Month", "Story", "One-line detail"],
  ["<b>Jan</b>", "India takes the <b>BRICS chair</b> (1 Jan)", "4th time (2012, 2016, 2021); theme 'Building for Resilience, Innovation, Cooperation and Sustainability'; lotus logo"],
  ["Jan", "US captures Venezuela's President <b>Maduro</b> (3 Jan)", "Delcy Rodríguez took over; on 7 Jan the US also left 66 bodies incl. UNFCCC, IPCC and the International Solar Alliance"],
  ["Jan", "<b>PSLV-C62</b> fails (12 Jan)", "EOS-N1 'Anvesha' lost; third-stage (PS3) problem — second PSLV failure in a row after C61 (May 2025)"],
  ["Jan", "First <b>Vande Bharat Sleeper</b> (17 Jan)", "Howrah–Kamakhya, flagged off from Malda Town by PM Modi"],
  ["Jan", "<b>Padma awards</b> (25 Jan) and <b>77th Republic Day</b>", "131 awards (5/13/113); Ashoka Chakra to Gp Capt Shubhanshu Shukla; chief guests António Costa and Ursula von der Leyen; theme 150 years of Vande Mataram"],
  ["Jan", "<b>India–EU FTA concluded</b> (27 Jan)", "16th India–EU Summit, New Delhi — 'mother of all deals'; talks began 2007; dairy and cereals kept out"],
  ["Jan", "Deputy CM <b>Ajit Pawar</b> killed (28 Jan)", "Learjet 45 crash at Baramati; Sunetra Pawar became Maharashtra's first woman Deputy CM"],
  ["<b>Feb</b>", "<b>Union Budget 2026-27</b> and <b>16th Finance Commission</b> report (1 Feb)", "Sitharaman's 9th Budget; fiscal deficit 4.3%; capex ₹12.2 lakh crore; FC (Panagariya) kept devolution at 41%"],
  ["Feb", "India–US trade deal (2–9 Feb)", "US tariff on Indian goods cut to 18% (from about 50%)"],
  ["Feb", "New base years", "CPI base 2024 (12 Feb; Jan inflation 2.75%); GDP base 2022-23 (27 Feb; FY26 growth 7.6%)"],
  ["Feb", "<b>AI Impact Summit</b>, Bharat Mandapam (16–20 Feb)", "4th in the series, first in the Global South; New Delhi Declaration (~88 signatories); next Geneva 2027"],
  ["Feb", "Bangladesh election (12 Feb)", "BNP two-thirds; <b>Tarique Rahman</b> PM on 17 Feb"],
  ["Feb", "U-19 World Cup (6 Feb) and Fleet Review (18 Feb)", "India's 6th U-19 title; President Murmu reviewed the 3rd IFR at Visakhapatnam"],
  ["Feb", "<b>US–Israel strikes on Iran</b> (28 Feb)", "Supreme Leader Ali Khamenei killed; same day 9 cheetahs from Botswana reached Kuno"],
  ["<b>Mar</b>", "<b>Strait of Hormuz</b> shut (early Mar)", "Mojtaba Khamenei named Iran's 3rd Supreme Leader; urea output fell about 25% in India"],
  ["Mar", "<b>India win the Men's T20 World Cup</b> (8 Mar)", "Beat New Zealand by 96 runs, Ahmedabad; 3rd title; first to defend and first to win at home"],
  ["Mar", "Assembly polls announced (15 Mar)", "Assam, Kerala, TN, West Bengal, Puducherry — 824 seats; counting 4 May"],
  ["Mar", "Inflation target kept; new climate targets", "CPI target 4% (2–6%) for 2026–31; NDC 2031–35 — 47% emissions-intensity cut by 2035"],
  ["Mar", "Literary and film awards", "60th Jnanpith — R. Vairamuthu (Tamil); Oscars — <i>One Battle After Another</i>"],
  ["Mar", "Modi passes Pawan Chamling (22 Mar)", "Longest-serving elected head of government (CM + PM, 8,931 days)"],
  ["Mar", "Nepal: <b>Balen Shah</b> PM (27 Mar)", "RSP won 182 of 275; youngest PM; beat K.P. Sharma Oli in Jhapa-5"],
  ["<b>Apr</b>", "New financial year (1 Apr)", "Income-tax Act, 2025 in force ('tax year'); Census 2027 house-listing began (first digital census)"],
  ["Apr", "<b>Artemis II</b> (1 Apr) and <b>PFBR</b> criticality (6 Apr)", "First crewed lunar flyby since 1972; 500 MWe fast breeder at Kalpakkam — stage 2 of the nuclear programme"],
  ["Apr", "Hungary election (12 Apr)", "Péter Magyar's Tisza won 141 of 199; Orbán out after 16 years"],
  ["Apr", "Hormuz reopened (17 Apr)", "Two-week US–Iran ceasefire mediated by Pakistan"],
  ["Apr", "131st Amendment Bill fails (17 Apr)", "Delimitation and bigger Lok Sabha — no two-thirds majority"],
  ["Apr", "<b>NITI Aayog reconstituted</b> (24 Apr)", "Vice-Chairperson Ashok Kumar Lahiri (replaced Suman Bery)"],
  ["Apr", "India–NZ FTA signed (27 Apr); Ganga Expressway (29 Apr)", "FTA concluded in a record nine months; expressway 594 km, Meerut–Prayagraj"],
  ["<b>May</b>", "Assembly results (4 May)", "BJP's Suvendu Adhikari WB's first BJP CM; TVK's Vijay TN CM; UDF's V.D. Satheesan Kerala CM; Himanta 2nd term"],
  ["May", "<b>Agni MIRV</b> test (8 May)", "Several warheads to different targets; from Dr APJ Abdul Kalam Island"],
  ["May", "NEET-UG cancelled (12 May)", "Paper leak; re-exam 21 June; led to the Education Minister's resignation in July"],
  ["May", "PM's Europe tour (15–20 May)", "3rd India–Nordic Summit, Oslo; FAO Agricola Medal; Order of the Polar Star (Sweden)"],
  ["May", "WHO declares Ebola a PHEIC (17 May)", "Bundibugyo strain, DR Congo and Uganda"],
  ["May", "RBI record surplus (22 May)", "₹2,86,588 crore to the government; CRB kept at 6.5%"],
  ["May", "New CDS and Navy chief (31 May); IPL (31 May)", "Gen N.S. Raja Subramani (3rd CDS); Adm Krishna Swaminathan (27th CNS); RCB retained the IPL"],
  ["<b>Jun</b>", "GDP 2025-26 at 7.7% (5 June)", "Provisional estimate, base 2022-23; RBI held repo at 5.25% the same day"],
  ["Jun", "<b>100th Ramsar site</b> (5 June)", "Jai Prakash Narayan Bird Sanctuary (Surha Tal), Ballia, UP"],
  ["Jun", "Modi passes Nehru (10 June)", "Longest continuously serving elected PM — 4,399 days"],
  ["Jun", "<b>52nd G7</b>, Évian, France (15–17 June)", "India an outreach partner; Critical Minerals Resilience and Production Alliance"],
  ["Jun", "US–Iran 'Islamabad Memorandum' (15–17 June)", "Ends the war; Hormuz to reopen; India lifted fuel curbs from 1 July"],
  ["Jun", "Three warships commissioned (21 June)", "INS Dunagiri, INS Sanshodhak, INS Agray at Kolkata"],
  ["Jun", "Sports", "Praggnanandhaa won Norway Chess; FIFA World Cup (48 teams) began 11 June; Gen Dhiraj Seth Army chief (30 June)"],
  ["<b>Jul</b>", "<b>VB-G RAM G</b> in force; MGNREGA repealed (1 July)", "125 days of work; Centre : State 60 : 40"],
  ["Jul", "Cabinet, 15 July", "Semicon India Programme 2.0 (₹1.27 lakh crore); NIPU-2026 urea policy; ₹62,500 crore mobile scheme"],
  ["Jul", "India–UK CETA in force (15 July)", "Zero UK duty on about 99% of Indian goods"],
  ["Jul", "<b>Vikram-1</b> reaches orbit (18 July)", "Skyroot's Mission 'Aagaman' — India's first private orbital rocket"],
  ["Jul", "<b>Spain</b> win FIFA World Cup (19 July)", "1–0 v Argentina (aet), MetLife Stadium; Ferran Torres"],
  ["Jul", "Education Minister resigns (25 July)", "Dharmendra Pradhan out, Pralhad Joshi in; anti-paper-leak law (5–10 years' jail)"],
  ["Jul", "Cabinet, 31 July", "PM-KISAN to 2030-31 (₹3,15,614 crore); Khelo India ₹36,441 crore; Samudra Manthan ₹84,084 crore"],
  ["<b>Aug</b>", "Commonwealth Games, Glasgow (ended 2 Aug)", "India 4th — 39 medals (13 gold); flag passed to Ahmedabad (2030)"],
  ["Aug", "Glaw Lake — 101st Ramsar site (3 Aug)", "First in Arunachal Pradesh (Kamlang Tiger Reserve)"],
  ["Aug", "<b>80th Independence Day</b>", "Modi's 13th Red Fort speech — 'Sapt Dhara' (seven streams)"],
  ["Aug", "Kerala becomes <b>Keralam</b> (25 Aug)", "Bill passed 11–12 Aug under Article 3"],
  ["Aug", "Hockey World Cup (Belgium–Netherlands)", "Men: Germany; women: Argentina; India 8th (men), 5th (women)"],
  ["Aug", "Q1 GDP 7.8% (31 Aug); SCO Bishkek (31 Aug–1 Sept)", "Bishkek Declaration; English made an official SCO language"],
  ["<b>Sep</b>", "GSLV-F17 / <b>EOS-05</b> (4 Sept)", "India's first geosynchronous Earth-imaging satellite (GISAT-1A)"],
  ["Sep", "Record forex $785.7 billion (week to 4 Sept)", "Highest ever"],
  ["Sep", "<b>18th BRICS Summit</b>, New Delhi (12–13 Sept)", "New Delhi Declaration adopted unanimously; next chair China"],
  ["Sep", "US Open", "Zverev and Rybakina"],
  ["Sep", "Asian Games open (19 Sept); Phalke to Anant Nag", "72nd National Film Awards presented 22 Sept — Best Film <i>Article 370</i>"],
  ["Sep", "Cabinet, 30 Sept", "PM-DHARA ₹1,86,405 crore (green-power transmission, 50 GWh batteries); rabi MSP — wheat ₹2,610"],
  ["Sep", "Global Innovation Index (29 Sept)", "India 38th of 139 (WIPO)"],
  ["<b>Oct</b>", "Asian Games close (4 Oct)", "India 4th — 85 medals (21 gold); hockey and cricket double golds"],
  ["Oct", "<b>RBI raises repo to 5.50%</b> (7 Oct)", "First hike since Feb 2023; stance 'calibrated tightening'"],
  ["Oct", "Nobel Prizes (5–12 Oct)", "Peace — Navi Pillay; Literature — Anne Carson; Physics — Francis Halzen"],
  ["Oct", "IDBI Bank sale approved (14 Oct)", "60.72% to Fairfax Financial for ₹52,878 crore"],
  ["Oct", "<b>Jio Platforms IPO</b> (listed 28 Oct)", "₹30,213 crore — India's largest IPO"],
  ["Oct", "Brazil runoff (25 Oct)", "Lula beat Flávio Bolsonaro — 4th term"],
  ["Oct", "GSLV-F18 / NVS-03 (30 Oct); IAF chief (31 Oct)", "NavIC satellite; ACM Ashutosh Dixit 29th Chief of the Air Staff"],
  ["<b>Nov</b>", "Cyclones <b>Murasu</b> (2–3 Nov) and <b>Akvan</b> (20 Nov)", "Murasu (India's name) hit Andhra Pradesh; Akvan (Iran's name) hit Odisha"],
  ["Nov", "US midterms (3 Nov)", "Democrats won both Houses"],
  ["Nov", "<b>COP31</b>, Antalya (9–22 Nov)", "Türkiye presidency, Australia ran negotiations; 'Antalya Pact' rejected; COP32 Addis Ababa"],
  ["Nov", "<b>Booker Prize</b> (9 Nov)", "M. John Harrison, <i>The End of Everything</i> — oldest winner"],
  ["Nov", "CPI October 6.09% (12 Nov)", "First breach of the RBI's 6% upper limit in about two years"],
  ["Nov", "Manila summits (17 Nov)", "23rd ASEAN–India, 21st East Asia Summit, Quad Leaders' Summit"],
  ["Nov", "132nd Amendment Bill (Cabinet, 27 Nov); Q2 GDP 7.9% (30 Nov)", "Lok Sabha ceiling 850; World Chess Championship began 24 Nov (Gukesh v Sindarov)"],
  ["<b>Dec</b> (to 3 Dec)", "DRDO Chairperson (1 Dec)", "Jagannath Nayak"],
  ["Dec", "Scheduled", "RBI MPC decision 4 Dec; Nobel ceremonies 10 Dec; G20 Miami 14–15 Dec; next UN Secretary-General by 31 Dec"])
+ trap("Do not mix the order: Hormuz <b>shut</b> in early March, <b>reopened</b> 17 April (ceasefire), and the war <b>ended</b> with the Islamabad Memorandum in mid-June. "
       "The repo rate was <b>held</b> at 5.25% in Feb, Apr, June and Aug and <b>raised</b> to 5.50% only on 7 Oct.")
+ key("BRICS chair 1 Jan, summit New Delhi 12–13 Sept; India–EU FTA concluded 27 Jan; Budget 1 Feb (fiscal deficit 4.3%); AI Impact Summit 16–20 Feb; "
      "Khamenei killed 28 Feb; T20 WC won 8 Mar; PFBR criticality 6 Apr; Hormuz reopened 17 Apr; results 4 May (Suvendu, Vijay, Satheesan); "
      "100th Ramsar 5 June; G7 Évian 15–17 June; VB-G RAM G 1 July; Vikram-1 18 July; Spain World Cup 19 July; CWG India 4th (39); "
      "Keralam 25 Aug; EOS-05 4 Sept; Asian Games India 4th (85); repo 5.50% on 7 Oct; Jio IPO; COP31 Antalya; Booker M. John Harrison; Q2 GDP 7.9%.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 2. APPOINTMENTS
# ---------------------------------------------------------------------------------------------------------------------------

REV_APPOINT = S("c-rev-appoint", "Appointments of 2026 — All in One Place", (
plain("Every appointment in the month notes, grouped by type. Learn the <b>post</b>, the <b>person</b>, the <b>number</b> of the holder (3rd CDS, "
      "27th Navy chief …) and <b>whom they replaced</b> — those four things make up almost every question.")
+ h("Constitutional posts and judiciary")
+ table(["Post", "Person", "When / note"],
  ["Judges, <b>Supreme Court</b> (5)", "Sheel Nagu, Shree Chandrashekhar, Sanjeev Sachdeva, Arun Palli, <b>V. Mohana</b>", "1 June (Article 124(2)); V. Mohana came <b>directly from the Bar</b>"],
  ["Supreme Court strength", "33 → 37 judges + CJI = <b>38</b>", "Cabinet approved the Bill 5 May; Bill passed in the Monsoon Session (replaced an ordinance of 16 May)"],
  ["Chief Justice, <b>Patna High Court</b>", "<b>Meenakshi Madan Rai</b>", "2 June"],
  ["Chairperson, <b>National Commission for Backward Classes</b>", "<b>Sadhvi Niranjan Jyoti</b>", "March; constitutional body under Article 338B (102nd Amendment, 2018)"],
  ["Chief Election Commissioner (in news)", "Gyanesh Kumar", "Announced the March poll schedule; Opposition planned removal notices in Sept (Article 324(5))"],
  ["Chairperson, National Statistical Commission", "<b>Dr Saibal Chattopadhyay</b>", "17 June"],
  ["Chairperson, IBBI", "<b>Rahul Madan</b>", "25 Nov; replaced Ravi Mital (Jayanti Prasad held charge from 13 Sept)"])
+ h("Defence chiefs and senior commanders")
+ table(["Post", "Person", "When / replaced"],
  ["<b>Chief of Defence Staff</b> (3rd)", "<b>Gen N.S. Raja Subramani</b> (retd)", "Named 9 May, took over <b>31 May</b>; replaced Gen Anil Chauhan (1st CDS: Gen Bipin Rawat)"],
  ["<b>Chief of the Naval Staff</b> (27th)", "<b>Adm Krishna Swaminathan</b>", "<b>31 May</b>; replaced Adm Dinesh K. Tripathi"],
  ["<b>Chief of the Army Staff</b> (31st)", "<b>Gen Dhiraj Seth</b>", "<b>30 June</b>; replaced Gen Upendra Dwivedi (Vice Chief from 1 April)"],
  ["<b>Chief of the Air Staff</b> (29th)", "<b>ACM Ashutosh Dixit</b>", "<b>31 Oct</b>; replaced ACM A.P. Singh (Vice Chief from 1 July). All four top service posts changed in 2026"],
  ["Vice Chief of the Naval Staff (48th)", "Vice Adm Ajay Kochhar", "29 May"],
  ["Army commanders (1 April)", "Western — Lt Gen Pushpendra Pal Singh; Southern — Lt Gen Sandeep Jain; Eastern — Lt Gen V.M.B. Krishnan", "—"],
  ["Western Naval Command", "Vice Adm Sanjay Vatsayan", "May"],
  ["C-in-C, Andaman and Nicobar Command (20th)", "Vice Adm Vineet McCarty", "1 June; India's only tri-service command"],
  ["<b>Chairperson, DRDO</b>", "<b>Jagannath Nayak</b>", "1 Dec; was DG (Missiles and Strategic Systems); post vacant since Samir V. Kamat's term ended (May)"],
  ["Army DG Information Technology", "Lt Gen Sushil Chander Mahant", "7 Nov"],
  ["Firsts for women", "Sanjukta Parashar — first woman IG of CRPF's CoBRA; AVM Shakti Sharma — first non-medical woman two-star officer in the IAF", "Sept"],
  ["DG, ITBP (additional charge)", "Sanjay Singhal (DG, SSB)", "31 Oct"])
+ h("Government, regulators and diplomats")
+ table(["Post", "Person", "When / note"],
  ["RBI Deputy Governor", "<b>Rohit Jain</b>", "4 May, 3 years (other DGs: Swaminathan J, Poonam Gupta, S.C. Murmu). Governor: Sanjay Malhotra"],
  ["RBI Deputy Governor (re-appointed)", "Swaminathan J", "2 years from 26 June"],
  ["RBI Executive Director", "Suman Ray", "1 Sept"],
  ["<b>Vice-Chairperson, NITI Aayog</b>", "<b>Ashok Kumar Lahiri</b>", "24 April; replaced Suman K. Bery"],
  ["Full-time members, NITI Aayog", "Rajiv Gauba, K.V. Raju, Gobardhan Das, M. Srinivas, Abhay Karandikar (24 Apr); R. Balasubramaniam, Joram Aniya (2 May)", "—"],
  ["<b>CEO, NITI Aayog</b>", "<b>Anurag Jain</b>", "Appointed 22 July, took charge <b>17 Aug</b>; Nidhi Chhibber held charge from Feb (after B.V.R. Subrahmanyam)"],
  ["Union Education Minister", "<b>Pralhad Joshi</b>", "25 July, after Dharmendra Pradhan resigned"],
  ["Chairman, <b>Prasar Bharati</b>", "<b>Prasoon Joshi</b>", "2 May"],
  ["Chairperson, <b>CBFC</b>", "<b>Shashi Shekhar Vempati</b>", "6 May; replaced Prasoon Joshi; board of 18 for 3 years"],
  ["CEO, <b>UIDAI</b>", "Saurabh Vijay", "18 May"],
  ["Chairman, AERB", "A.K. Balasubrahmanian", "1 Jan"],
  ["Whole-time member, SEBI", "K.V. Ramana Murty", "March"],
  ["Drugs Controller General of India", "Dr Rajeev Singh Raghuvanshi", "Re-appointed (March)"],
  ["Festival Director, 57th IFFI", "Ashutosh Gowariker", "1 May"],
  ["Foreign Secretary", "Vikram Misri", "Tenure extended to 14 July 2027"],
  ["CBDT Chairman", "Ravi Agrawal", "Re-appointed to 31 Dec 2026"],
  ["Secretaries", "Earth Sciences — Dr Srinivasa Kumar Tummala; I&amp;B — Chanchal Kumar; MSME — Bharat Khera", "—"],
  ["FSIB part-time Chairperson", "Subhas Chandra Lal Das", "Oct"],
  ["NCSK Chairperson", "Bhagwat Prasad Makwana", "To 31 March 2028"],
  ["Ambassador to <b>China</b> / HC to the <b>UK</b>", "<b>Vikram K. Doraiswami</b> / Periasamy Kumaran", "March"],
  ["High Commissioner to Bangladesh", "Dinesh Trivedi", "April"],
  ["Executive Director for India, World Bank", "Neelkanth Mishra", "June"],
  ["BMC Municipal Commissioner (Mumbai)", "<b>Ashwini Bhide</b>", "31 March — first woman"],
  ["BJP National President", "Nitin Nabin", "19 Jan"],
  ["First full-time CEO, Ram Janmabhoomi Teerth Kshetra Trust", "Air Marshal (retd) Jeetendra Mishra", "Sept"])
+ h("PSUs and banks")
+ table(["Company", "Head", "When / note"],
  ["<b>RCF</b> (CMD)", "<b>Shivakumar Subramaniam</b>", "13 Feb; replaced S.C. Mudgerikar"],
  ["GAIL (CMD)", "Deepak Gupta", "1 March"],
  ["BPCL (CMD) / POWERGRID (CMD)", "Sanjay Khanna / Burra Vamsi Rama Mohan", "April"],
  ["SAIL (CMD)", "A.K. Panda", "11 May"],
  ["ONGC (Chairman, next)", "Sunil Kumar", "From about 7 Dec, after Arun Kumar Singh"],
  ["New India Assurance (CMD)", "Lavanya R. Mundayur", "To 31 May 2029"],
  ["HDFC Bank (interim Chairman)", "Keki Mistry", "After Atanu Chakraborty resigned (March)"],
  ["IndusInd Bank (part-time Chairman)", "Arijit Basu", "End-January"],
  ["Yes Bank (MD &amp; CEO)", "Vinay Muralidhar Tonse", "6 April; replaced Prashant Kumar"],
  ["Kotak Mahindra Bank (MD &amp; CEO)", "Anup Kumar Saha", "From 1 Jan 2027, after Ashok Vaswani"],
  ["South Indian Bank (MD &amp; CEO)", "Mahesh Muralidhar Pai", "1 Oct"])
+ h("States — Chief Ministers and Governors")
+ table(["State", "Person", "When / note"],
  ["Manipur — CM", "<b>Yumnam Khemchand Singh</b> (BJP)", "4 Feb; ended President's Rule"],
  ["Maharashtra — Deputy CM", "<b>Sunetra Pawar</b>", "Jan; first woman Deputy CM"],
  ["<b>West Bengal</b> — CM", "<b>Suvendu Adhikari</b> (BJP)", "9 May; first BJP CM; oath by Governor R.N. Ravi"],
  ["<b>Tamil Nadu</b> — CM", "<b>C. Joseph Vijay</b> (TVK)", "10 May; first non-Dravidian-party government in about 60 years"],
  ["Assam — CM", "Himanta Biswa Sarma", "12 May; second term"],
  ["Puducherry — CM", "N. Rangaswamy (AINRC)", "13 May; fifth term"],
  ["<b>Kerala</b> — CM", "<b>V.D. Satheesan</b> (Congress, UDF)", "18 May"],
  ["<b>Karnataka</b> — CM", "<b>D.K. Shivakumar</b>", "3 June; replaced Siddaramaiah (no election)"],
  ["Governor, Bihar (43rd)", "Syed Ata Hasnain (retd Lt Gen)", "March"],
  ["Governor, Himachal Pradesh / Maharashtra", "Kavinder Gupta / Jishnu Dev Varma", "Both sworn in 10 March"],
  ["Governors' reshuffle (Oct)", "Tamil Nadu — R.V. Arlekar (from Kerala); Kerala — Om Prakash Mathur (from Sikkim); Karnataka — Sudha Yadav; Odisha — Braj Mohan Ram; Sikkim — Dushyant Kumar Gautam; Uttarakhand — Dhal Singh Bisen", "Notified about 12 Oct"],
  ["Lt Governor, Andaman and Nicobar", "Dinesh Sharma", "15 Sept"],
  ["Lt Governor, Ladakh (in news)", "Vinai Kumar Saxena", "Declared Ladakh India's first organic UT (Oct)"])
+ h("International — heads of state and government")
+ table(["Country", "Leader", "When / note"],
  ["Venezuela (acting)", "Delcy Rodríguez", "After Maduro's capture, 3 Jan"],
  ["Uganda", "Yoweri Museveni", "7th term (15 Jan)"],
  ["<b>Bangladesh</b> — PM", "<b>Tarique Rahman</b> (BNP)", "17 Feb"],
  ["Bangladesh — President (23rd)", "Mirza Fakhrul Islam Alamgir", "Aug; after Mohammed Shahabuddin resigned"],
  ["Japan — PM", "Sanae Takaichi", "Re-elected 18 Feb after LDP landslide"],
  ["Portugal — President", "António José Seguro", "Feb"],
  ["Costa Rica — President / Barbados — PM", "Laura Fernández / Mia Mottley (3rd term)", "Feb"],
  ["Thailand — PM", "Anutin Charnvirakul", "Re-elected (March)"],
  ["<b>Iran</b> — Supreme Leader (3rd)", "<b>Mojtaba Khamenei</b>", "Early March (interim: Alireza Arafi)"],
  ["<b>Nepal</b> — PM", "<b>Balendra (Balen) Shah</b> (RSP)", "27 March; replaced interim PM Sushila Karki"],
  ["Chile — President", "José Antonio Kast", "11 March"],
  ["<b>Myanmar</b> — President", "<b>Min Aung Hlaing</b>", "3 April (429 of 584 votes); first woman VP Nan Ni Ni Aye"],
  ["<b>Hungary</b> — PM", "<b>Péter Magyar</b> (Tisza)", "After 12 April win; Orbán out"],
  ["Iraq — PM", "Ali Falih Kadhim al-Zaidi", "16 May"],
  ["Slovenia — PM / Malta — PM", "Janez Janša / Robert Abela (4th term)", "May"],
  ["Bahamas — PM", "Philip Davis (2nd term)", "12 May"],
  ["Denmark — PM", "Mette Frederiksen (3rd term)", "3 June"],
  ["Peru — President", "Keiko Fujimori", "Runoff 7 June"],
  ["Colombia — President", "Abelardo de la Espriella", "Runoff 21 June; replaces Gustavo Petro"],
  ["<b>United Kingdom</b> — PM", "<b>Andy Burnham</b>", "20 July; replaced Keir Starmer"],
  ["Norway — King", "Haakon VIII", "28 Aug; after Harald V died"],
  ["<b>Brazil</b> — President", "<b>Lula da Silva</b>", "Won 25 Oct; 4th term from 5 Jan 2027"],
  ["Morocco — PM", "<b>Fatima Ezzahra El Mansouri</b>", "Oct; first woman PM"],
  ["Vietnam — Deputy PM and Defence Minister", "Gen Phan Van Giang", "April"])
+ h("International — UN and global bodies")
+ table(["Body / post", "Person", "Note"],
  ["<b>President, 81st UN General Assembly</b>", "<b>Khalilur Rahman</b> (Bangladesh)", "Elected 2 June (99–91 v Cyprus); took office 8 Sept; after Annalena Baerbock"],
  ["<b>Vice-President, FATF</b>", "<b>Vivek Aggarwal</b>", "July 2026 – June 2027; first Indian"],
  ["<b>FIDE</b> (interim President)", "<b>Viswanathan Anand</b>", "24 July; after Arkady Dvorkovich stepped aside"],
  ["President-designate, European Central Bank", "Pablo Hernández de Cos (Spain)", "Backed 26 Nov; to succeed Christine Lagarde"],
  ["UN Secretary-General race", "Rebeca Grynspan (Costa Rica) leads straw polls", "Not chosen by 3 Dec; Guterres's term ends 31 Dec 2026"],
  ["Chair, BWF Athletes' Commission", "<b>P.V. Sindhu</b>", "April"],
  ["UN Global Road Safety Champion", "Sachin Tendulkar", "Feb"],
  ["Chair, UNESCO-IOC IOCINDIO", "Dr T.M. Balakrishnan Nair (INCOIS)", "Oct, Bali"],
  ["President, Cannes jury (79th)", "Park Chan-wook", "First Korean"],
  ["UNICEF India Celebrity Advocate", "Smriti Mandhana", "Oct"],
  ["Chairs held by India in 2026", "BRICS (2026); Kimberley Process (2026); IONS (2026–28); IORA (2025–27); APO; Common Criteria Development Board (2026–28)", "—"])
+ h("Corporate")
+ table(["Company", "Person", "Note"],
  ["<b>Apple</b> — CEO", "<b>John Ternus</b>", "1 Sept; Tim Cook became executive chairman"],
  ["<b>Infosys</b> — CEO-designate", "<b>Ashiss Kumar Dash</b>", "Named 23 July; MD and CEO from 1 April 2027 (after Salil Parekh)"],
  ["Eternal (Zomato's parent) — CEO", "Albinder Dhindsa", "From 1 Feb; after Deepinder Goyal"],
  ["Microsoft Gaming (Xbox) — CEO", "Asha Sharma", "Indian-origin"],
  ["NASSCOM — Chair", "Srikanth Velamakanni", "April"],
  ["Tata International — Chairman", "T.V. Narendran", "Nov"],
  ["Tata Sons — Chairman", "N. Chandrasekaran", "Board voted (Sept) to reappoint him for a 3rd term; Tata Trusts (Noel Tata) disputed it"],
  ["BCCI men's selection committee — Chair", "Ajit Agarkar", "Re-appointed (April)"])
+ trap("Order of the 2026 service changes: <b>CDS and Navy</b> (31 May) → <b>Army</b> (30 June) → <b>Air Force</b> (31 Oct). NITI Aayog: <b>Vice-Chairperson</b> Lahiri, "
       "<b>CEO</b> Anurag Jain. Prasoon Joshi <b>moved</b> from CBFC to Prasar Bharati; Vempati replaced him at CBFC. The UNGA President is from <b>Bangladesh</b>, not India.")
+ key("CDS Gen N.S. Raja Subramani (3rd, 31 May); Navy Adm Krishna Swaminathan (27th); Army Gen Dhiraj Seth (31st, 30 June); IAF ACM Ashutosh Dixit (29th, 31 Oct); "
      "DRDO Jagannath Nayak (1 Dec); NITI VC Ashok Kumar Lahiri, CEO Anurag Jain; RBI DG Rohit Jain; Education Minister Pralhad Joshi; Prasar Bharati Prasoon Joshi; "
      "CBFC Shashi Shekhar Vempati; IBBI Rahul Madan; RCF CMD Shivakumar Subramaniam; CMs — Suvendu Adhikari (WB), Vijay (TN), Satheesan (Kerala), Shivakumar (Karnataka), "
      "Khemchand Singh (Manipur); UNGA President Khalilur Rahman; FATF VP Vivek Aggarwal; Bangladesh PM Tarique Rahman; Nepal PM Balen Shah; UK PM Andy Burnham; Apple CEO John Ternus.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 3. AWARDS
# ---------------------------------------------------------------------------------------------------------------------------

REV_AWARDS = S("c-rev-awards", "Awards of 2026 — Grouped by Type", (
plain("All the awards in the month notes, sorted into Indian state awards, literature, film, science, sports and international prizes. "
      "For each, learn the <b>winner</b>, the <b>edition</b> and <b>for what</b>. No Bharat Ratna is recorded in these notes for 2026.")
+ h("Indian state awards — Padma and gallantry")
+ table(["Award", "Winners", "Note"],
  ["<b>Padma awards 2026</b> (announced 25 Jan)", "<b>131</b>: 5 Padma Vibhushan, 13 Padma Bhushan, 113 Padma Shri; 16 posthumous", "Investiture ceremonies 25 May and 23 June, Rashtrapati Bhavan"],
  ["<b>Padma Vibhushan</b> (5)", "<b>Dharmendra</b> (posth.), <b>V.S. Achuthanandan</b> (posth.), Justice <b>K.T. Thomas</b>, <b>N. Rajam</b> (violin), <b>P. Narayanan</b>", "Three of the five from Kerala"],
  ["<b>Padma Bhushan</b> (13)", "<b>Mammootty</b>, <b>Alka Yagnik</b>, Piyush Pandey (posth.), Shibu Soren (posth.), V.K. Malhotra (posth.), <b>Uday Kotak</b>, <b>Vijay Amritraj</b>, Bhagat Singh Koshyari, K.R. Palaniswamy, Nori Dattatreyudu, S.K.M. Maeilanandhan, Shatavadhani R. Ganesh, Vellappally Natesan", "—"],
  ["Padma Shri (some of 113)", "<b>Rohit Sharma</b>, <b>Harmanpreet Kaur</b>, Savita Punia, R. Madhavan; agriculture: Dr Ashok Kumar Singh (IARI, Basmati), Dr P.L. Gautam, Dr K. Ramaswamy (TNAU), Shrirang Devaba Lad, Jogesh Deuri (Muga silk)", "—"],
  ["<b>Ashoka Chakra</b> (25 Jan)", "<b>Gp Capt Shubhanshu Shukla</b>", "Axiom-4 ISS mission; also 3 Kirti Chakra (incl. Gp Capt Prasanth Balakrishnan Nair) and 13 Shaurya Chakra; 70 personnel in all"],
  ["Defence Investiture (8 June)", "7 Kirti Chakra, 15 Vir Chakra, 29 Shaurya Chakra", "Phase I"],
  ["Independence Day gallantry (14 Aug)", "78 awards — 9 Kirti Chakra (7 posth.), 19 Shaurya Chakra", "—"],
  ["Republic Day parade awards (28 Jan)", "Best contingent: <b>Indian Navy</b>; best tableau: <b>Maharashtra</b> (Ganeshotsav); best ministry tableau: Culture", "Popular choice: Gujarat tableau"])
+ h("Other Indian national awards")
+ table(["Award", "Winner(s)", "Note"],
  ["<b>National Sports Awards</b> (2025 cycle)", "<b>No Khel Ratna</b>; 17 Arjuna (incl. Tejaswin Shankar, Divya Deshmukh, Vidit Gujrathi, Treesa Jolly, Gayatri Gopichand); lifetime Arjuna: I. Arumainayagam", "Announced 18 Aug, presented 13 Nov"],
  ["Sangeet Natak Akademi (2024 and 2025)", "7 Fellows (Akademi Ratna, incl. Rita Ganguly, Sudharani Raghupathy) + 108 Akademi Puraskars", "Announced 10 June; presented by the President 13 Aug"],
  ["National Florence Nightingale Awards", "15 nurses", "12 May (International Nurses Day)"],
  ["National Teachers' Awards", "About 48 teachers (incl. Rajesh Bordoloi, Assam)", "Presented 5 Sept"],
  ["National Panchayat Awards 2025", "42 panchayats", "Presented 3 June"],
  ["National Awards for e-Governance 2026", "17 projects; Panchayat Advancement Index — Gold; e-Jagriti — Silver", "DARPG"],
  ["<b>National Gopal Ratna Awards</b>", "Dairy farmers and bodies (Rashtriya Gokul Mission)", "Presented 26 Nov (National Milk Day), Patna"],
  ["Tenzing Norgay National Adventure Awards 2024", "Four winners", "Announced 2 Sept"],
  ["Rajbhasha Utkrishtta Sammaan", "DARPG", "Hindi Diwas, 14 Sept"],
  ["President's Police Colour", "Odisha Police", "April"],
  ["Ustad Bismillah Khan Yuva Puraskar", "Young artists (2024 and 2025)", "Oct"],
  ["Lokmanya Tilak National Award", "<b>Ajit Doval</b>", "Presented 1 Aug, Pune"])
+ h("Literature")
+ table(["Award", "Winner", "Note"],
  ["<b>60th Jnanpith</b> (for 2025)", "<b>R. Vairamuthu</b> (Tamil poet, lyricist)", "Announced 14 March, presented 13 July; 3rd Tamil winner (after Akilan, Jayakanthan); 59th — Vinod Kumar Shukla"],
  ["<b>Sahitya Akademi Awards 2025</b> (24 languages)", "English — <b>Navtej Sarna</b> (<i>Crimson Spring</i>); Hindi — <b>Mamta Kalia</b> (<i>Jeete Jee Allahabad</i>); Bengali — Prasun Bandyopadhyay; Malayalam — N. Prabhakaran; Tamil — Sa. Tamilselvan; Urdu — Pritpal Singh Betab; Marathi — Raju Baviskar; Sanskrit — Sadhu Bhadreshdas", "Announced 16 March, given 31 March"],
  ["<b>Booker Prize 2026</b>", "<b>M. John Harrison</b>, <i>The End of Everything</i>", "9 Nov; oldest winner (81), first science-fiction writer; judges chaired by Mary Beard"],
  ["<b>International Booker 2026</b>", "<i>Taiwan Travelogue</i> — Yáng Shuāng-zǐ, tr. Lin King", "19 May; first from Mandarin"],
  ["<b>Pulitzer Prizes</b>", "Fiction — <i>Angel Down</i> (Daniel Kraus); History — <i>We the People</i> (Jill Lepore); Drama — <i>Liberation</i>; Public Service — The Washington Post", "4 May"],
  ["<b>Nobel Literature</b>", "<b>Anne Carson</b> (Canada)", "8 Oct; poet and classicist"],
  ["Kamaladevi Chattopadhyay NIF Book Prize", "<b>Sam Dalrymple</b>, <i>Shattered Lands</i>", "Announced 26 Nov; ₹15 lakh"],
  ["Sarala Puraskar (47th)", "Dr Ashutosh Parida", "Odia — <i>Bishwas De Pruthwi</i>"],
  ["Kalinga Ratna", "Former CJI Dipak Misra", "Sarala Sahitya Sansad"],
  ["Mahatma Phule Samata Puraskar", "Javed Akhtar", "Nov"])
+ h("Film, music and arts")
+ table(["Award", "Winner(s)", "Note"],
  ["<b>72nd National Film Awards</b> (films of 2024)", "Best Film <i>Article 370</i>; Actor (shared) <b>Mammootty</b> and <b>Kartik Aaryan</b>; Actress <b>Yami Gautam</b>; Director Rajkumar Periasamy (<i>Amaran</i>); Popular <i>Kalki 2898 AD</i>", "Announced 18 July; presented 22 Sept, Ekta Nagar"],
  ["<b>Dadasaheb Phalke Award</b> (for 2024)", "<b>Anant Nag</b>", "Announced 16 Sept; 56th; 2nd Kannada artist after Dr Rajkumar"],
  ["<b>98th Oscars</b> (15 March)", "Picture and Director — <i>One Battle After Another</i> (P.T. Anderson); Actor — Michael B. Jordan (<i>Sinners</i>); Actress — Jessie Buckley (<i>Hamnet</i>)", "International Feature: <i>Sentimental Value</i>; Animated: <i>KPop Demon Hunters</i>"],
  ["<b>83rd Golden Globes</b> (11 Jan)", "Drama — <i>Hamnet</i>; Comedy/Musical — <i>One Battle After Another</i>", "Cecil B. DeMille Award: Helen Mirren"],
  ["<b>79th BAFTA</b> (22 Feb)", "Best Film — <i>One Battle After Another</i>; <b><i>Boong</i></b> (Manipuri, Lakshmipriya Devi) — Children's &amp; Family Film", "First Indian winner in that category"],
  ["<b>68th Grammys</b> (1 Feb)", "Album — Bad Bunny, <i>Debí Tirar Más Fotos</i>", "First Spanish-language album; Dalai Lama's first Grammy"],
  ["<b>57th IFFI</b>, Goa", "Golden Peacock — <i>Aquí</i> (Portugal–France); Best Actor — <b>Rishab Shetty</b>", "Country of Honour: Spain"],
  ["TIFF Platform Prize", "<i>Angh</i> — Theja Rio (Naga filmmaker)", "Toronto"],
  ["META Lifetime Achievement", "Amol Palekar", "Theatre"],
  ["Venice Biennale (61st)", "India Pavilion — Visitors' Lion", "25 Nov"])
+ h("Science, environment and agriculture")
+ table(["Award", "Winner(s)", "For"],
  ["<b>Nobel Physics</b>", "Francis Halzen", "IceCube Neutrino Observatory"],
  ["<b>Nobel Chemistry</b>", "Henri B. Kagan, Kenso Soai", "Asymmetric synthesis and chirality"],
  ["<b>Nobel Medicine</b>", "Karl Deisseroth, Peter Hegemann, Georg Nagel", "Optogenetics"],
  ["<b>Nobel Economics</b>", "Robert E. Hall, Michael Woodford", "Macroeconomic stabilisation policy"],
  ["<b>Abel Prize</b>", "Gerd Faltings (Germany)", "Arithmetic geometry (Mordell conjecture)"],
  ["<b>Turing Award</b> (2025)", "Charles H. Bennett, Gilles Brassard", "Quantum information, BB84"],
  ["Crafoord Prize (geosciences)", "<b>Veerabhadran Ramanathan</b>", "Indian-origin climate scientist"],
  ["Templeton Prize", "Simon Conway Morris (UK)", "Evolutionary palaeobiology"],
  ["Dirac Medal (ICTP)", "<b>Deepak Dhar</b> (shared)", "Statistical physics"],
  ["COSPAR Vikram Sarabhai Medal", "<b>Annapurni Subramaniam</b>", "First Indian woman"],
  ["Oskar Klein Medal", "<b>Ashoke Sen</b>", "First Indian"],
  ["Ramanujan Prize", "Mahesh Kakde (IISc)", "Number theory; 5th Indian"],
  ["Infosys Prize 2026", "Karthik Sastry, Swarun Kumar, Gautam Bhatia, Isha Jain, Riddhipratim Basu, Manoj Kumar Joshi", "Six categories"],
  ["<b>World Food Prize</b>", "Huub Lelieveld (Netherlands)", "Food-safety science"],
  ["Stockholm Water Prize", "Kaveh Madani", "UN University water institute"],
  ["Goldman Environmental Prize", "Six women", "First all-female line-up"],
  ["Borlaug CAST Communication Award", "Dr Karim Maredia", "Michigan State University"])
+ h("Sports awards")
+ table(["Award", "Winner(s)"],
  ["<b>Ballon d'Or</b> (26 Oct)", "<b>Harry Kane</b>; women: <b>Alexia Putellas</b> (3rd); Kopa: Lamine Yamal; Yashin: Unai Simón"],
  ["Laureus World Sports Awards", "Carlos Alcaraz and Aryna Sabalenka; Team: Paris Saint-Germain"],
  ["ICC Hall of Fame (11 July)", "<b>Sourav Ganguly</b>, <b>Anjum Chopra</b> (3rd Indian woman), Kevin Pietersen"],
  ["BCCI Naman Awards", "Polly Umrigar — Shubman Gill; best woman — Smriti Mandhana; C.K. Nayudu Lifetime — Rahul Dravid and Roger Binny"],
  ["BBC Indian Sportswoman of the Year (2025)", "Smriti Mandhana (Emerging: Divya Deshmukh; Lifetime: Anjali Bhagwat)"],
  ["Wisden Leading Cricketers", "Mitchell Starc and Deepti Sharma"],
  ["ICC Players of the Month (March)", "Sanju Samson and Amelia Kerr"],
  ["International Tennis Hall of Fame", "Roger Federer"],
  ["Indian Football Awards", "Lallianzuala Chhangte and Manisha Kalyan"])
+ h("International prizes and honours")
+ table(["Award", "Winner", "Note"],
  ["<b>Nobel Peace Prize</b>", "<b>Navi Pillay</b> (South Africa)", "9 Oct; former UN human rights chief"],
  ["<b>Ramon Magsaysay Award</b>", "Tommy Koh (Singapore), Runa Khan (Bangladesh), Bo Kyi (Myanmar)", "31 Aug; no Indian winner"],
  ["Sakharov Prize", "International Criminal Court and its officials", "22 Oct"],
  ["<b>Indira Gandhi Prize</b> for Peace, Disarmament and Development (2025)", "<b>Graça Machel</b> (Mozambique)", "Announced Jan; given 19 Nov"],
  ["Global Teacher Prize", "<b>Rouble Nagi</b> (India)", "Feb"],
  ["TIME Women of the Year", "Safeena Husain (Educate Girls)", "March"],
  ["UN Military Gender Advocate of the Year", "Major Abhilasha Barak", "UNIFIL, Lebanon"],
  ["GSMA Lifetime Achievement; USISPF Leadership Award; Legion of Honour", "Sunil Bharti Mittal", "March; July; 12 Oct"],
  ["Hillary Rodham Clinton Award", "Reema Nanavaty (SEWA)", "Oct"],
  ["WSIS Prize", "DoT's Samriddh Gram", "Built on BharatNet"],
  ["Miss World (73rd) / Miss Universe (75th)", "Joheirry Mola (Dominican Rep.) / Jennifer Barreto (Puerto Rico)", "Nha Trang, Vietnam / San Juan"],
  ["US Army War College Hall of Fame", "Gen Upendra Dwivedi", "April"],
  ["BIOFACH (Nuremberg)", "India — Country of the Year", "Organic-food fair"])
+ h("Honours given to PM Modi in 2026")
+ table(["Honour", "Country / body", "When"],
  ["Medal of the Knesset", "Israel", "25–26 Feb"],
  ["Royal Order of the Polar Star, Commander Grand Cross", "Sweden", "17 May — first Asian leader"],
  ["Grand Cross of the Royal Norwegian Order of Merit", "Norway", "18 May"],
  ["<b>FAO Agricola Medal</b>", "FAO (Rome)", "20 May"],
  ["Order of the White Double Cross, First Class", "Slovakia", "15 June"],
  ["'Guardian of the Blue Horizon' (first time given)", "Seychelles", "28 June"],
  ["Bintang Republik Indonesia Adipurna", "Indonesia", "7 July"],
  ["Oliy Darajali Do'stlik order", "Uzbekistan", "30 Aug"])
+ trap("The <b>Booker</b> (English, Nov) went to M. John Harrison; the <b>International Booker</b> (translated, May) to <i>Taiwan Travelogue</i>. Mammootty got the "
       "<b>Padma Bhushan</b> and shared the <b>Best Actor</b> National Award. Jnanpith was <b>announced</b> in March and <b>presented</b> in July; Phalke went to "
       "<b>Anant Nag</b> for 2024. No Khel Ratna for 2025 and no Indian Magsaysay winner in 2026.")
+ key("Padma 131 (5/13/113) — PV Dharmendra, Achuthanandan, K.T. Thomas, N. Rajam, P. Narayanan; Ashoka Chakra Shubhanshu Shukla; Jnanpith 60th Vairamuthu; "
      "Sahitya Akademi English Navtej Sarna, Hindi Mamta Kalia; 72nd NFA — <i>Article 370</i>, Mammootty + Kartik Aaryan, Yami Gautam; Phalke Anant Nag (56th); "
      "Oscars — <i>One Battle After Another</i>; BAFTA — <i>Boong</i>; Booker M. John Harrison; International Booker <i>Taiwan Travelogue</i>; Nobel Peace Navi Pillay, Literature Anne Carson; "
      "Magsaysay — Tommy Koh, Runa Khan, Bo Kyi; Ballon d'Or Harry Kane; no Khel Ratna; World Food Prize Huub Lelieveld; Abel Gerd Faltings; PM — FAO Agricola Medal.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 4. SPORTS
# ---------------------------------------------------------------------------------------------------------------------------

REV_SPORTS = S("c-rev-sports", "Sports Results of 2026 — Sport by Sport", (
plain("Every result in the month notes, sport by sport, with India's medal tallies at the multi-sport Games and the list of future hosts.")
+ h("Cricket")
+ table(["Event", "Result", "Key fact"],
  ["India v New Zealand ODIs (Jan, home)", "<b>NZ won 2–1</b>", "NZ's first ODI series win in India; Daryl Mitchell"],
  ["India v NZ T20Is (Jan)", "India won 4–1", "Suryakumar Yadav player of the series"],
  ["Vijay Hazare Trophy 2025-26", "<b>Vidarbha</b>", "Maiden title"],
  ["<b>U-19 Men's World Cup</b> (Zimbabwe–Namibia)", "<b>India</b> beat England by 100 runs (6 Feb, Harare)", "6th title; <b>Vaibhav Sooryavanshi</b> 175 off 80"],
  ["<b>WPL 2026</b>", "<b>RCB</b> beat Delhi Capitals (5 Feb, Vadodara)", "RCB's 2nd title; Mandhana 87"],
  ["<b>Ranji Trophy</b> 2025-26", "<b>Jammu &amp; Kashmir</b> beat Karnataka", "Maiden title"],
  ["<b>Men's T20 World Cup</b> (India + Sri Lanka, 20 teams)", "<b>India</b> 255/5 beat NZ by <b>96 runs</b> (8 March, Ahmedabad)", "3rd title (2007, 2024, 2026); PoM final Bumrah 4/15; Player of Tournament Sanju Samson"],
  ["<b>IPL 2026</b> (19th)", "<b>RCB</b> beat Gujarat Titans by 5 wickets (31 May, Ahmedabad)", "2nd title in a row; Orange Cap Sooryavanshi (776), Purple Cap Rabada (29)"],
  ["ICC Women's T20 World Cup (England and Wales)", "<b>Australia</b> beat England (5 July, Lord's)", "Record 7th title"],
  ["<b>Women's T20 Asia Cup</b> (Dubai)", "<b>India</b> beat Sri Lanka by 72 runs", "Record 8th title"],
  ["India in New Zealand (Oct–Dec)", "T20Is 3–2, ODIs 3–1 to India; Tests 0–0 (both drawn)", "Test captain Shubman Gill"],
  ["Records", "Rashid Khan — first to 700 T20 wickets; Bumrah — 500 international wickets; Bhuvneshwar — first pacer to 200 IPL wickets; Sooryavanshi — youngest India international (15 years 99 days); Harmanpreet Kaur — most-capped woman", "—"],
  ["Retirements", "Usman Khawaja (Tests), Mohammed Shami (Tests, 229 wickets, 6 Nov), Punam Raut, Rassie van der Dussen", "—"])
+ h("Football")
+ table(["Event", "Result", "Key fact"],
  ["<b>FIFA World Cup 2026</b> (USA, Mexico, Canada; 48 teams)", "<b>Spain</b> 1–0 Argentina aet (19 July, MetLife Stadium)", "Ferran Torres; Golden Ball Rodri; Golden Boot Mbappé (10, first to win it twice); Golden Glove Unai Simón; Young Player Pau Cubarsí"],
  ["Santosh Trophy", "<b>Services</b> beat Kerala 1–0", "8th title"],
  ["SAFF Women's Championship (7 June)", "<b>India</b> beat Bangladesh", "6th title"],
  ["SAFF U-19 Women's", "India beat Bangladesh 4–0", "—"],
  ["Indian Super League 2025-26", "Began 14 Feb", "14 teams, single-leg"],
  ["Other", "Iran withdrew from the World Cup (war); <b>Messi</b> retired from international football (31 Aug)", "—"])
+ h("Multi-sport Games — India's tallies")
+ table(["Games", "Venue / dates", "Top", "India"],
  ["Winter Olympics", "Milano Cortina, Italy, 6–22 Feb", "<b>Norway</b> (18 gold, 41)", "2 athletes (Arif Mohammad Khan, Stanzin Lundup), no medal"],
  ["<b>Commonwealth Games</b> (23rd)", "<b>Glasgow</b>, 23 July – 2 Aug (10 sports; shooting, wrestling dropped)", "<b>Australia</b> (70 gold, 171)", "<b>4th — 13 G, 17 S, 9 B = 39</b>; boxing 7 golds; first judo golds (Asmita Dey, Harsh Singh); first gold Mirabai Chanu; Neeraj silver"],
  ["<b>Asian Games</b> (20th)", "<b>Aichi–Nagoya</b>, Japan, 19 Sept – 4 Oct", "<b>China</b>", "<b>4th — 21 G, 27 S, 37 B = 85</b>; hockey and cricket double golds; Neeru Dhanda trap; Pranavi Urs first golf gold; Kumkum Mohod recurve"],
  ["Asian Para Games (5th)", "Aichi–Nagoya, 18–24 Oct", "China (435)", "<b>4th — 114</b> (30 G, 35 S, 49 B)"],
  ["Youth Olympic Games", "Dakar, Senegal", "—", "10 medals (2-3-5); Ambekar Meetei — first YOG boxing gold"],
  ["Khelo India Games", "Winter — Leh and Gulmarg (Services top); Tribal (1st) — Chhattisgarh (Karnataka top); Beach — Diu", "—", "—"],
  ["First World Yogasana Championship", "Ahmedabad, 4–8 June", "—", "Hosted by India"])
+ h("Tennis")
+ table(["Event", "Men", "Women"],
  ["Australian Open", "<b>Carlos Alcaraz</b> (beat Djokovic; career Grand Slam)", "<b>Elena Rybakina</b> (beat Sabalenka)"],
  ["French Open", "<b>Alexander Zverev</b> (beat Cobolli; first major)", "<b>Mirra Andreeva</b> (beat Chwalińska; first major)"],
  ["Wimbledon", "<b>Jannik Sinner</b> (beat Zverev)", "<b>Linda Nosková</b> (beat Muchová)"],
  ["US Open", "<b>Alexander Zverev</b> (beat Ben Shelton)", "<b>Elena Rybakina</b> (beat Sabalenka)"],
  ["Davis Cup Finals (Bologna)", "<b>Italy</b> beat Spain 2–1 — 4th in a row", "—"])
+ h("Chess")
+ table(["Event", "Result"],
  ["Tata Steel Masters", "Nodirbek Abdusattorov (Uzbekistan)"],
  ["FIDE Freestyle (Chess960) World Championship (first)", "Magnus Carlsen"],
  ["<b>Norway Chess</b> (Oslo)", "<b>R. Praggnanandhaa</b>; women: Bibisara Assaubayeva; Gukesh last"],
  ["<b>Grand Chess Tour</b> Finals", "<b>R. Praggnanandhaa</b> — first Indian winner"],
  ["<b>46th Chess Olympiad</b> (Samarkand)", "Open: <b>Uzbekistan</b> (India <b>silver</b>); Women: <b>China</b> (India <b>bronze</b>); India kept the Gaprindashvili Trophy"],
  ["<b>World Championship</b> (Geneva, from 24 Nov)", "Gukesh (holder) v Javokhir Sindarov — Sindarov led 4½–2½ after 7 games (2 Dec)"],
  ["Indian Grandmasters", "92nd Aaryan Varshney; 94th Mayank Chakraborty (first from Assam); 95th Aronyak Ghosh; 99th V.S. Rathanvel"])
+ h("Hockey")
+ table(["Event", "Result"],
  ["Hockey India League (men) / Women's HIL", "<b>Kalinga Lancers</b> / SG Pipers"],
  ["FIH Women's Nations Cup (21 June)", "<b>India</b> beat NZ — promoted to the Pro League"],
  ["Men's U18 Asia Cup", "<b>India</b> beat Japan"],
  ["<b>FIH World Cup</b> (Belgium–Netherlands, 15–30 Aug)", "Men <b>Germany</b> 1–0 Spain (4th title; India 8th); Women <b>Argentina</b> (India 5th, best since 1974)"],
  ["Asian Games", "Men beat Malaysia 5–1; women beat China 1–0 (first since 1982) — both qualify for LA 2028"],
  ["<b>Asian Champions Trophy</b>", "Men: India beat Japan 4–1 (Mohali, 5 Nov) — 6th title; Women: India beat China 3–1 (Bhopal, 28 Nov) — 4th title"])
+ h("Badminton")
+ table(["Event", "Result"],
  ["India Open (Super 750)", "Lin Chun-yi and An Se-young; no Indian title"],
  ["All England", "<b>Lakshya Sen</b> runner-up (lost to Lin Chun-yi)"],
  ["Thomas Cup / Uber Cup (Horsens, Denmark)", "<b>China</b> (India bronze) / <b>South Korea</b>"],
  ["Japan Open (Super 750)", "<b>P.V. Sindhu</b> — her first Super 750 title"],
  ["BWF World Championships (New Delhi)", "India: women's doubles bronze — Treesa Jolly and Gayatri Gopichand"],
  ["Other titles", "Devika Sihag (Thailand Masters); Ashmita Chaliha (Korea Masters); Satwik–Chirag (China Masters)"],
  ["Retirements", "Saina Nehwal, Carolina Marín, Viktor Axelsen"])
+ h("Athletics")
+ table(["Event", "Result"],
  ["Commonwealth Games javelin", "Neeraj Chopra silver, Yashvir Singh bronze (gold Rumesh Pathirage, Sri Lanka)"],
  ["Commonwealth Games other", "Gulveer Singh silver (10,000 m) and bronze (5,000 m); Tejaswin Shankar decathlon bronze (first)"],
  ["Asian Indoor Athletics (Tianjin)", "Tejaswin Shankar — heptathlon gold"],
  ["Long jump", "Lokesh Sathyanathan 8.01 m (indoor); Murali Sreeshankar 8.15 m"],
  ["Asian U20 Championships", "India 19 medals, 10 gold"],
  ["World Athletics U20 (Eugene)", "India 3 medals"],
  ["World Para Athletics Grand Prix (New Delhi)", "India topped the table"])
+ h("Motorsport and others")
+ table(["Sport", "Result"],
  ["<b>Formula 1</b>", "<b>Kimi Antonelli</b> (Mercedes) — 2026 champion, clinched 1 Nov in Mexico City, youngest ever"],
  ["Cycling", "Tour de France — Tadej Pogačar (5th, equals record)"],
  ["Cue sports", "<b>Pankaj Advani</b> — 29th world title (billiards); Anupama Ramachandran — women's world snooker title"],
  ["Shooting", "Udhayveer Sidhu — ISSF World Cup gold, Cairo; India topped the Asian Shooting Championship"],
  ["Archery", "<b>Dhiraj Bommadevara</b> — World Cup Final (first Indian man); Sheetal Devi — para-series gold"],
  ["Wrestling", "U23 Asian — India won men's freestyle and women's team titles; Kajal Dhochak — U20 world champion again"],
  ["Volleyball", "AVC Men's Cup — India's first medal (bronze)"],
  ["Rowing", "Lakshay and Ujjwal Kumar Singh — India's first World Rowing Cup gold"])
+ h("Future hosts")
+ table(["Event", "Host"],
  ["Women's Champions Trophy (first, 14–28 Feb 2027)", "<b>India</b>"],
  ["Thomas and Uber Cup Finals 2028", "<b>New Delhi</b>"],
  ["World Athletics Indoor Championships 2028", "<b>Bhubaneswar</b>"],
  ["LA 2028 Olympics", "Los Angeles — slogan 'Stars Align'; IOC female-category SRY screening from LA 2028"],
  ["World Athletics Championships 2029", "Nairobi (first in Africa)"],
  ["<b>Commonwealth Games 2030</b> (centenary)", "<b>Ahmedabad</b>"],
  ["Asian Games 2030", "<b>Doha, Qatar</b>"],
  ["Winter Olympics 2030", "French Alps"],
  ["FIFA World Cup 2030", "Spain, Portugal, Morocco (centenary games in Uruguay, Argentina, Paraguay)"],
  ["UCI Road World Championships 2032", "Pune"],
  ["2036 Olympics", "India's bid — Ahmedabad (roadmap to the IOC, 26 Nov)"],
  ["SAFF Women's Championship 2026", "Goa"])
+ trap("India's 2026 tallies: CWG <b>4th, 39</b>; Asian Games <b>4th, 85 (21 gold)</b>; Asian Para Games <b>4th, 114</b>. Zverev won <b>two</b> majors (French and US Open); "
       "Rybakina also two (Australian and US Open). Praggnanandhaa won <b>Norway Chess and the Grand Chess Tour</b>; Gukesh came last at Norway.")
+ key("T20 WC — India beat NZ by 96, Ahmedabad, 8 Mar (3rd title, Samson PoT, Bumrah PoM); U-19 WC — India 6th; IPL and WPL — RCB; Ranji — J&amp;K; "
      "FIFA WC — Spain 1–0 Argentina, Rodri, Mbappé; CWG Glasgow — India 4th, 39; Asian Games — India 4th, 85 (21 G); Asian Para — 114; "
      "Grand Slams — Alcaraz, Zverev ×2, Sinner; Rybakina ×2, Andreeva, Nosková; Chess Olympiad — Uzbekistan, India silver; Norway Chess and GCT — Praggnanandhaa; "
      "Hockey WC — Germany, Argentina; ACT — India men (6th) and women (4th); F1 — Antonelli; CWG 2030 Ahmedabad, Asian Games 2030 Doha.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 5. SUMMITS AND CONFERENCES
# ---------------------------------------------------------------------------------------------------------------------------

REV_SUMMITS = S("c-rev-summits", "Summits and Conferences of 2026", (
plain("Every summit in the month notes, in date order. For each, learn the <b>edition</b>, the <b>venue</b>, the <b>theme</b> and the "
      "<b>one-line outcome</b>. India hosted three big ones — the <b>AI Impact Summit</b> (Feb), the <b>BRICS Summit</b> (Sept) and the "
      "<b>IORA ministers' meeting</b> (Nov).")
+ table(["Summit / conference", "Edition", "Venue", "Dates", "Theme", "Outcome / India's role"],
  ["World Economic Forum", "56th", "Davos-Klosters, Switzerland", "19–23 Jan", "'A Spirit of Dialogue'", "India's largest delegation; Trump's 'Board of Peace' charter signed 22 Jan — India did not join"],
  ["India–EU Summit", "16th", "New Delhi", "27 Jan", "—", "FTA talks concluded; Security and Defence Partnership; agenda 'Towards 2030'"],
  ["Munich Security Conference", "62nd", "Munich", "13–15 Feb", "Report 'Under Destruction'", "EAM Jaishankar attended"],
  ["<b>India AI Impact Summit</b>", "4th in the series", "<b>Bharat Mandapam, New Delhi</b>", "16–20 Feb", "Sutras: <b>People, Planet, Progress</b>", "New Delhi Declaration on AI Impact (~88 signatories incl. US, China); Modi's M.A.N.A.V. vision; next Geneva (21–22 June 2027)"],
  ["International Fleet Review", "3rd IFR (after 2001, 2016)", "Visakhapatnam", "18 Feb", "'United Through Oceans'", "Reviewed by President Murmu; ~85 ships"],
  ["MILAN 2026 / IONS Conclave of Chiefs", "MILAN; 9th IONS conclave", "Visakhapatnam", "From 19 Feb; 20 Feb", "—", "~74 countries; India took the IONS chair (2026–28)"],
  ["Board of Peace (Gaza) first meeting", "1st", "Washington", "~19 Feb", "—", "India attended as observer"],
  ["<b>Raisina Dialogue</b>", "<b>11th</b>", "New Delhi", "5–7 March", "'Saṁskāra — Assertion, Accommodation, Advancement'", "Chief guest Finland's President Alexander Stubb"],
  ["International Malaria Conference", "—", "New Delhi", "7–9 March", "—", "—"],
  ["<b>WTO Ministerial (MC14)</b>", "14th", "<b>Yaoundé, Cameroon</b>", "26–29 March", "—", "India opposed adding the Investment Facilitation for Development pact"],
  ["Global Conference on Women in Agri-Food Systems", "—", "New Delhi", "March", "International Year of the Woman Farmer", "Hosted by India"],
  ["Indian Ocean Conference", "9th", "Mauritius", "April", "—", "India opposed attacks on shipping in West Asia"],
  ["SCO Defence Ministers", "—", "Bishkek", "April", "—", "Rajnath Singh attended"],
  ["India–South Korea summit", "State visit of Lee Jae Myung", "New Delhi", "20 April", "—", "Joint Strategic Vision 2026–2030; $50 bn trade by 2030"],
  ["Kimberley Process mid-year meeting", "—", "Mumbai", "11–14 May", "—", "India chairs the KP in 2026"],
  ["<b>India–Nordic Summit</b>", "<b>3rd</b>", "<b>Oslo</b>", "19 May", "—", "Green Technology and Innovation Strategic Partnership (format began 2018, Stockholm)"],
  ["Asian Productivity Organization Governing Body", "68th", "Bharat Mandapam", "20–22 May", "—", "India is APO chair"],
  ["World Health Assembly", "79th", "Geneva", "May", "—", "India led by J.P. Nadda"],
  ["NITI Aayog Governing Council", "11th", "New Delhi", "11 June", "'Inclusive Human Development for Viksit Bharat @2047'", "Chaired by the PM"],
  ["International Labour Conference", "114th", "Geneva", "9–10 June (India)", "—", "India attended"],
  ["<b>G7 Summit</b>", "<b>52nd</b>", "<b>Évian-les-Bains, France</b>", "15–17 June", "—", "India an outreach partner; Critical Minerals Resilience and Production Alliance; $1 bn+ for Ebola"],
  ["BRICS Agriculture Ministers", "16th", "<b>Indore</b>", "June", "—", "'BRICS Indore Declaration'"],
  ["BRICS Urbanisation Forum / first BRICS MSME Forum", "13th / 1st", "New Delhi / <b>Agra</b>", "11–12 June / 19 June", "—", "—"],
  ["BRICS Energy Ministers", "11th", "Gurugram", "25–26 June", "'Energy for All'", "—"],
  ["India–Japan Annual Summit", "<b>16th</b>", "New Delhi", "1–3 July", "—", "PM Takaichi's first India visit; Joint Declaration on Economic Security"],
  ["UN Global Dialogue on AI Governance", "1st", "Geneva", "6–7 July", "—", "India attended"],
  ["<b>NATO Summit</b>", "—", "<b>Ankara, Türkiye</b>", "7–8 July", "—", "Ankara Summit Declaration; Article 5 'ironclad'"],
  ["India–Australia Annual Summit", "3rd", "Melbourne", "9 July", "—", "18 outcomes incl. uranium supply"],
  ["BRICS Labour / Health / Youth", "12th Labour", "Hyderabad / Chandigarh / Gandhinagar", "15–16 July / 23 July / 19–20 Aug", "—", "—"],
  ["<b>UNCCD COP17</b> (desertification)", "17th", "<b>Ulaanbaatar, Mongolia</b>", "17–28 Aug", "'<b>Restoring Land. Restoring Hope.</b>'", "Rangelands Flagship Initiative; COP18 Egypt 2028"],
  ["<b>SCO Summit</b>", "<b>26th</b>", "<b>Bishkek, Kyrgyzstan</b>", "31 Aug – 1 Sept", "—", "Bishkek Declaration; English made an official SCO language; Pakistan chairs 2026-27"],
  ["International Space Summit", "1st", "Paris", "9–10 Sept", "—", "—"],
  ["<b>BRICS Summit</b>", "<b>18th</b>", "<b>Bharat Mandapam, New Delhi</b>", "12–13 Sept", "'<b>Building for Resilience, Innovation, Cooperation and Sustainability</b>'", "India's 4th chair; New Delhi Declaration (~140 points, unanimous); next chair China (2027)"],
  ["SEMICON India", "5th", "Yashobhoomi, New Delhi", "17 Sept", "'Silicon to Systems'", "Opened by PM Modi"],
  ["NGT conference", "—", "Vigyan Bhawan", "19–20 Sept", "'The Future of Environment and Climate Dynamics'", "Opened by PM Modi"],
  ["UN General Assembly", "81st session", "New York", "From Sept", "—", "President Khalilur Rahman; Declaration on Sea Level Rise"],
  ["G20 Trade Ministers", "—", "Milwaukee, USA", "30 Sept – 1 Oct", "—", "Piyush Goyal attended"],
  ["<b>CBD COP17</b> (biodiversity)", "17th", "<b>Yerevan, Armenia</b>", "Oct", "—", "'Yerevan Pathway'; first big review of the Kunming–Montreal framework"],
  ["SCO Council of Heads of Government", "—", "Dushanbe", "19–20 Oct", "—", "Rajnath Singh represented India"],
  ["BIMSTEC Home Ministers", "1st", "New Delhi", "Oct", "—", "Delhi Declaration"],
  ["Agrivoltaics World Conference", "7th", "Bharat Mandapam", "Oct", "—", "First in India and the Global South"],
  ["<b>CHOGM</b>", "<b>28th</b>", "St John's, Antigua and Barbuda", "3–4 Nov", "'Accelerating Partnerships and Investment for a Prosperous Commonwealth'", "India represented by Jaishankar"],
  ["<b>COP31</b> (climate)", "31st", "<b>Antalya, Türkiye</b>", "9–22 Nov", "—", "'Antalya Pact' rejected; India spoke for the LMDCs; India–Sweden LeadIT 3.0; COP32 Addis Ababa, Nov 2027"],
  ["<b>ASEAN–India Summit</b> and <b>East Asia Summit</b>", "<b>23rd</b> and <b>21st</b>", "<b>Manila</b>", "17 Nov", "ASEAN–India Year of Maritime Cooperation", "Free e-visas for ASEAN citizens; four Indian EAS proposals (Lothal festival, Nalanda conclave)"],
  ["<b>Quad Leaders' Summit</b>", "—", "Manila", "17 Nov", "—", "Indo-Pacific Maritime Surveillance Collaboration"],
  ["APEC Leaders", "—", "Shenzhen, China", "Ended 19 Nov", "—", "'Shenzhen Outlook'; next Vietnam 2027 (India not a member)"],
  ["India–Japan 2+2", "4th", "Tokyo", "18–19 Nov (scheduled)", "—", "—"],
  ["<b>IORA Council of Ministers</b>", "25th", "<b>New Delhi</b>", "27 Nov", "Vision <b>MAHASAGAR</b>", "India chairs IORA 2025–27"],
  ["ITU Plenipotentiary", "—", "Doha", "Nov", "—", "India elected to ITU Council; to host PP-30 (2030)"],
  ["<b>G20 Leaders' Summit</b>", "21st", "<b>Miami, USA</b>", "14–15 Dec (scheduled)", "—", "US presidency"])
+ note("Postponed in 2026: the first <b>International Big Cat Alliance Summit</b> (planned 1 June, New Delhi) and the <b>4th India–Africa Forum Summit</b>.")
+ trap("Three 'COP17s' in 2026: <b>UNCCD</b> (desertification) — <b>Ulaanbaatar</b>; <b>CBD</b> (biodiversity) — <b>Yerevan</b>; and the climate meeting was <b>COP31</b> in <b>Antalya</b>. "
       "BRICS: 16th Kazan (2024), 17th Rio (2025), <b>18th New Delhi</b>. G7 2026: Évian (France); G20 2026: Miami (USA); SCO 2026: Bishkek; NATO 2026: Ankara.")
+ key("AI Impact Summit 16–20 Feb, Bharat Mandapam (People, Planet, Progress; next Geneva 2027); Raisina 11th, chief guest Stubb; WTO MC14 Yaoundé; 3rd India–Nordic, Oslo; "
      "G7 52nd Évian; 16th India–Japan summit (Takaichi); NATO Ankara; UNCCD COP17 Ulaanbaatar ('Restoring Land. Restoring Hope.'); 26th SCO Bishkek (English official, Pakistan next); "
      "18th BRICS New Delhi 12–13 Sept, next China; CBD COP17 Yerevan; CHOGM 28th Antigua; COP31 Antalya, COP32 Addis Ababa; 23rd ASEAN–India, 21st EAS and Quad in Manila; "
      "APEC Shenzhen; 25th IORA ministers New Delhi (MAHASAGAR); G20 Miami.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 6. ECONOMY AND BANKING
# ---------------------------------------------------------------------------------------------------------------------------

REV_ECONOMY = S("c-rev-economy", "Economy and Banking in 2026 — Policy, Data, Budget, Schemes, Ranks", (
plain("The year in one line: growth stayed strong (7–8%), but the <b>West Asia war</b> pushed oil, food and fertiliser prices up, so inflation rose from "
      "about 1% to above 6% and the RBI moved from <b>pause</b> (Feb–Aug) to a <b>hike</b> (Oct). New base years came for CPI (2024) and GDP, IIP and WPI (2022-23).")
+ h("RBI Monetary Policy Committee decisions")
+ table(["Meeting", "Repo", "Stance", "GDP forecast", "CPI forecast", "Other"],
  ["Dec 2025 (background)", "Cut 0.25 to <b>5.25%</b>", "—", "—", "—", "Total cut in 2025: 1.25 points"],
  ["4–6 Feb", "<b>5.25%</b> (held, unanimous)", "Neutral", "2025-26: 7.4%", "2025-26: 2.1%", "Collateral-free MSE loans ₹10 lakh → <b>₹20 lakh</b>; small digital-fraud compensation up to ₹25,000"],
  ["6–8 Apr (60th MPC)", "<b>5.25%</b> (held)", "Neutral", "2026-27: <b>6.9%</b>", "<b>4.6%</b>", "First-ever core inflation forecast (4.4%)"],
  ["3–5 June", "<b>5.25%</b> (held)", "Neutral", "<b>6.6%</b>", "<b>5.1%</b> (core 4.7%)", "Revised KCC directions followed on 19 June"],
  ["3–5 Aug", "<b>5.25%</b> (held — 4th pause)", "Neutral", "<b>6.7%</b>", "<b>5.0%</b>", "Polymer notes expected next financial year"],
  ["5–7 Oct", "<b>Raised to 5.50%</b> (6–0)", "<b>Calibrated tightening</b>", "<b>7.1%</b>", "<b>5.2%</b>", "First hike since Feb 2023; SDF 5.25%, MSF/Bank Rate 5.75%; CRR stays 3% (99% daily from 16 Oct)"],
  ["2–4 Dec", "Decision due 4 Dec", "—", "—", "—", "CPI had crossed 6% in October"])
+ ul("Policy corridor until October: SDF 5.00%, MSF and Bank Rate 5.50%. Governor: <b>Sanjay Malhotra</b>.",
     "<b>Inflation target</b> kept at <b>4% (2–6%)</b> for 1 April 2026 – 31 March 2031 — Section 45ZA, RBI Act.",
     "<b>RBI surplus</b> to the government: record <b>₹2,86,588 crore</b> (623rd board, 22 May); Contingent Risk Buffer 6.5%. 622nd board (Patna) approved strategy 'Utkarsh 2029'.",
     "Liquidity: OMO <b>purchase</b> of ₹1 lakh crore (March); OMO <b>sale</b> of ₹1 lakh crore (September).",
     "D-SIBs (23 Nov): SBI (bucket 4), HDFC Bank (bucket 2), ICICI Bank (bucket 1). RBI Integrated Ombudsman Scheme, 2026 in force 1 July.")
+ h("GDP releases (base 2022-23 from 27 Feb)")
+ table(["Release", "Date", "Figure"],
  ["First advance estimate 2025-26 (old base 2011-12)", "7 Jan", "7.4% (nominal 8.0%)"],
  ["Second advance estimate 2025-26 (new base)", "27 Feb", "<b>7.6%</b>; Q3 (Oct–Dec 2025) <b>7.8%</b>; 2024-25 revised to 7.1%"],
  ["Provisional estimate 2025-26", "5 June", "<b>7.7%</b>; nominal GDP ₹346.36 lakh crore; Q4 (Jan–Mar 2026) 7.8% (later revised to 8.6%)"],
  ["Q1 2026-27 (Apr–Jun)", "31 Aug", "<b>7.8%</b>; GVA 8.2%; agriculture 3.6%"],
  ["Q2 2026-27 (Jul–Sep)", "30 Nov", "<b>7.9%</b>"])
+ h("Inflation, month by month")
+ table(["Month", "CPI (retail)", "WPI (wholesale)"],
  ["Dec 2025", "1.33% (last on base 2012)", "0.83%"],
  ["Jan 2026", "2.75% (first on base 2024)", "—"],
  ["Feb", "3.21%", "2.13%"],
  ["Mar", "3.40%", "Three-month high"],
  ["Apr", "3.48%", "—"],
  ["May", "3.93%", "9.68%"],
  ["Jun", "<b>4.38%</b> (first above 4% on new series)", "9.87% (new base 2022-23 from 15 June)"],
  ["Jul", "4.45%", "9.78%"],
  ["Aug", "4.8%", "—"],
  ["Sep", "5.5% (5.54%)", "11.4% (11.39%) — 49-month high"],
  ["Oct", "<b>6.09%</b> — above the 6% limit; food 8.94%", "<b>12.29%</b> — fuel and power 32.84%"])
+ h("Other data of the year")
+ table(["Indicator", "Figure"],
  ["Gross GST", "Dec 2025 ₹1.75 lakh crore; Feb ~₹1.83 lakh crore; Mar ~₹2 lakh crore; July ₹2.11 lakh crore (+15.4%); Aug ₹1,99,853 crore; <b>Oct ₹2.31 lakh crore (+22.9%)</b>"],
  ["IIP (base 2022-23 from 1 June)", "Dec 2025 7.8%; Apr 4.9%; May 5.1%; Aug <b>8%</b>"],
  ["Core industries", "Feb 2.3%; June 5.0% (iron ore added as 9th industry, base 2022-23); Sept 7.9%"],
  ["Forex reserves — records", "$709.4 bn (Jan) → $728.49 bn (27 Feb) → <b>$785.7 bn</b> (week to 4 Sept); $719.55 bn (6 Nov)"],
  ["Exports 2025-26", "Record about <b>$860 billion</b> (goods + services); defence exports record <b>₹38,424 crore</b>; seafood ₹73,890 crore"],
  ["Defence production 2025-26", "Record ₹1.78 lakh crore"],
  ["Public sector banks 2025-26", "Record profit ₹1.98 lakh crore; gross NPA 1.93%"],
  ["EPF interest 2025-26", "8.25%"],
  ["UPI (Oct 2026)", "Record 25.47 billion transactions, ₹31.53 lakh crore"],
  ["Balance of payments (Jan–Mar 2026)", "Current-account surplus $7.1 billion"])
+ h("Union Budget 2026-27 (1 Feb) — highlights")
+ table(["Item", "Figure / fact"],
  ["Presented by", "Nirmala Sitharaman — her <b>9th</b> in a row; first prepared at Kartavya Bhawan; three 'kartavya'"],
  ["Total spending / fiscal deficit", "<b>₹53.47 lakh crore</b> / <b>4.3% of GDP</b> (2025-26 RE 4.4%)"],
  ["Capital expenditure", "<b>₹12.2 lakh crore</b> (3.1% of GDP)"],
  ["Debt anchor", "Central debt 55.6% of GDP → 50 ± 1% by 2030-31"],
  ["Biggest ministry", "Defence ₹7.85 lakh crore (+15%); Agriculture ₹1,40,529 crore; PM-KISAN ₹63,500 crore"],
  ["Tax", "No slab change; Income-tax Act, 2025 from 1 April; STT up on F&amp;O; MAT 15% → 14%; 17 cancer and other drugs duty-free"],
  ["New missions", "Biopharma SHAKTI (₹10,000 crore); ISM 2.0; ECMS raised to ₹40,000 crore; CCUS ₹20,000 crore; SME Growth Fund ₹10,000 crore; Rare Earth Corridors; 7 high-speed rail corridors; Dankuni–Surat freight corridor; 20 new National Waterways; Bharat-VISTAAR; Khelo India Mission"],
  ["16th Finance Commission (Arvind Panagariya)", "Devolution kept at <b>41%</b>; new criterion 'contribution to GDP' (10%); UP largest share 17.62%"])
+ h("Schemes launched, extended or approved")
+ table(["Scheme", "Date", "Outlay", "Ministry / note"],
  ["SIDBI equity", "21 Jan", "₹5,000 crore", "Finance — for MSME lending"],
  ["Atal Pension Yojana extended", "21 Jan", "—", "To 2030-31 (PFRDA)"],
  ["Urban Challenge Fund", "Feb", "~₹1 lakh crore", "Housing and Urban Affairs"],
  ["PM RAHAT", "Feb", "₹1.5 lakh per victim", "Road Transport — cashless accident treatment, 7 days"],
  ["Vibrant Villages Programme-II", "Feb", "₹6,839 crore", "Home — 1,954 border villages"],
  ["RELIEF (exporters)", "March", "₹497 crore", "Commerce (DGFT)"],
  ["<b>BHAVYA</b> industrial parks", "18 March", "₹33,660 crore", "100 plug-and-play parks"],
  ["Revamped <b>UDAN</b>", "25 March", "₹28,840 crore", "Civil Aviation"],
  ["Jal Jeevan Mission extended", "March", "—", "To December 2028"],
  ["Bharat Maritime Insurance Pool", "April / 12 May", "₹12,980 crore guarantee", "Shipping — incl. war risk"],
  ["<b>ECLGS 5.0</b>", "5 May", "₹2.55 lakh crore credit", "Finance (NCGTC) — 100% guarantee MSMEs"],
  ["Mission for Cotton Productivity", "5 May", "₹5,659.22 crore", "Agriculture — '5F' vision"],
  ["PMGSY-IV", "10 May", "—", "Rural Development"],
  ["Coal/lignite gasification", "13 May", "₹37,500 crore", "Coal — 100 MT by 2030"],
  ["ATF price support / NCR old-vehicle scheme", "3 June", "₹10,000 crore / ₹9,585 crore", "Petroleum / NCR Planning Board"],
  ["NIIF top-up", "June", "₹30,000 crore", "Total commitment ₹60,000 crore"],
  ["<b>VB-G RAM G</b> (replaces MGNREGA)", "In force 1 July", "₹95,692 crore (2026-27)", "Rural Development — 125 days, 60:40"],
  ["<b>Semicon India Programme 2.0</b>", "15 July", "<b>₹1.27 lakh crore</b>", "MeitY — six pillars"],
  ["Mobile Phone Manufacturing Scheme", "15 July", "₹62,500 crore", "MeitY — replaces PLI for mobiles"],
  ["<b>PM-KISAN</b> continued", "31 July", "<b>₹3,15,614 crore</b>", "Agriculture — to 2030-31"],
  ["Revamped Khelo India", "31 July", "₹36,441 crore", "Sports"],
  ["PM Surya Sarovar Yojana", "31 July", "₹5,070 crore", "5,000 MW floating solar"],
  ["<b>Samudra Manthan</b> (offshore exploration)", "31 July", "₹84,084 crore", "Petroleum"],
  ["FAST-DS (black-money window)", "16 Aug – 31 Dec", "—", "Finance — 60% payment, immunity"],
  ["BHAVYA-Rasayan chemical parks", "Aug", "₹3,030 crore", "Three parks"],
  ["GOBARdhan — National Circular Bioenergy Scheme", "Aug", "~₹23,731 crore", "2026-27 to 2035-36"],
  ["<b>PM-DHARA</b>", "30 Sept", "<b>₹1,86,405 crore</b>", "Power — GEC-III, 50 GWh batteries, 135 GW"],
  ["Rail multitracking (8 projects)", "Sept", "₹20,804 crore", "Railways"],
  ["EPFO wage ceiling raised", "Sept", "₹15,000 → ₹25,000", "Labour"],
  ["DILRMP 3.0", "Sept", "₹565.50 crore", "Rural Development"],
  ["<b>PM Samajik Sahayata Yojana</b> (NSAP renamed)", "14 Oct", "₹53,428 crore", "Rural Development"],
  ["<b>PM Viksit Gram Swaraj Yojana</b>", "28 Oct", "₹7,395.55 crore", "Panchayati Raj"],
  ["Container Manufacturing Promotion Scheme", "28 Oct", "₹10,000 crore", "To 2039-40"],
  ["Khelo India Sports Goods Manufacturing Scheme", "28 Oct", "₹1,856.67 crore", "Sports"],
  ["Critical mineral processing capex", "4 Nov", "₹2,814 crore", "Mines — lithium, nickel"],
  ["CGFMU (Mudra guarantees) and Stand-Up India", "11 Nov", "Corpus ₹5,000 crore", "Extended to 31 March 2031"],
  ["Construction and Infrastructure Equipment scheme", "25 Nov", "₹11,000 crore", "Heavy Industries"])
+ h("PSUs, deals and trade")
+ table(["Item", "Detail"],
  ["New Navratnas (19 June)", "<b>CPCL</b> (28th) and <b>GRSE</b> (29th)"],
  ["Miniratna", "Yantra India Ltd — Category-I (Feb)"],
  ["Mergers", "PFC–REC (boards, 30 June); Neelachal Ispat into Tata Steel"],
  ["<b>IDBI Bank sale</b>", "60.72% to <b>Fairfax Financial</b> at ₹81 a share — ₹52,878 crore (CCEA, 14 Oct)"],
  ["<b>Biggest IPO</b>", "<b>Jio Platforms</b> ₹30,213 crore (listed 28 Oct)"],
  ["Other deals", "Emirates NBD up to 74% in RBL Bank; MUFG in Shriram Finance (~₹39,618 crore); Aviva 100% of its Indian insurer; LIC up to 9.99% in ICICI Bank; NSE listed 24 Sept"],
  ["Trade agreements", "India–EU FTA concluded (27 Jan); India–US deal — 18% tariff (Feb); India–NZ FTA signed (27 Apr); India–Oman CEPA in force (1 June); India–UK CETA in force (15 July)"],
  ["Trade tensions", "USTR Section 301 finding (25 Nov) — up to 25% tariff proposed; India rejected it"],
  ["OPEC", "UAE left OPEC and OPEC+ from 1 May"])
+ h("India's rank in indices")
+ table(["Index", "Publisher", "India"],
  ["Henley Passport Index", "Henley &amp; Partners", "80th (Jan), 75th (Feb), 81st (July)"],
  ["Corruption Perceptions Index 2025", "Transparency International", "<b>91st of 182</b>"],
  ["Network Readiness Index 2025", "—", "45th of 127"],
  ["World Happiness Report 2026", "—", "<b>116th of 147</b> (Finland 1st)"],
  ["Global Terrorism Index 2026", "Institute for Economics and Peace", "13th"],
  ["SIPRI arms transfers 2021–25", "SIPRI", "2nd-largest importer"],
  ["Hurun Global Rich List", "Hurun", "308 billionaires — 3rd"],
  ["Renewable capacity", "IRENA", "3rd (4th in wind)"],
  ["Ship recycling 2025", "UNCTAD", "1st (35.4%)"],
  ["<b>Global Innovation Index 2026</b>", "<b>WIPO</b>", "<b>38th of 139</b>"],
  ["Global Gender Gap Index 2026", "World Economic Forum", "131st"],
  ["<b>Global Hunger Index 2026</b>", "Concern Worldwide and Welthungerhilfe", "<b>100th of 122</b> (score 24.1)"],
  ["Climate Change Performance Index 2027", "Germanwatch, NewClimate, CAN", "28th"],
  ["State of the World's Forests 2026", "FAO", "9th in forest area, 3rd in annual gain"],
  ["Happy City Index 2026", "Institute for Quality of Life", "Jaipur 6th"],
  ["Fiscal Health Index 2026 (states)", "NITI Aayog", "Odisha 1st"],
  ["Investment Friendliness Index (states)", "NITI Aayog", "Gujarat 1st"],
  ["Sovereign rating", "JCR (Japan)", "Upgraded to A−"])
+ trap("Base years: <b>CPI 2024</b>; <b>GDP, IIP, WPI and core industries 2022-23</b>. The repo was <b>held</b> four times and <b>raised</b> once (7 Oct, 5.50%). "
       "The RBI targets <b>CPI</b>, so October's 6.09% CPI is the breach, not the 12.29% WPI. GII is by <b>WIPO</b>; the Fiscal Health Index by <b>NITI Aayog</b>.")
+ key("Repo 5.25% held Feb/Apr/Jun/Aug, raised to 5.50% on 7 Oct (calibrated tightening); inflation target 4% ± 2 to 2031; RBI surplus ₹2,86,588 crore; "
      "GDP FY26 7.7% (PE), Q1 FY27 7.8%, Q2 7.9%; CPI Oct 6.09%, WPI Oct 12.29%; forex record $785.7 bn; Budget — fiscal deficit 4.3%, capex ₹12.2 lakh crore; "
      "16th FC 41%; VB-G RAM G; ISM 2.0 ₹1.27 lakh crore; PM-DHARA ₹1,86,405 crore; PM-KISAN ₹3,15,614 crore; Navratnas CPCL and GRSE; Jio IPO ₹30,213 crore; "
      "IDBI → Fairfax; India–UK CETA 15 July; GII 38th, GHI 100th, Happiness 116th, CPI-corruption 91st.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 7. SCIENCE, SPACE AND DEFENCE
# ---------------------------------------------------------------------------------------------------------------------------

REV_SCIDEF = S("c-rev-scidef", "Science, Space and Defence in 2026", (
plain("Four tables: <b>space and science</b>, <b>missile and weapon tests</b>, <b>ships, aircraft and deals</b>, and <b>military exercises</b>. "
      "Big firsts of the year: PFBR criticality (stage 2 of the nuclear programme), Vikram-1 (first private orbital rocket), EOS-05 (first "
      "geosynchronous imaging satellite) and the Agni MIRV test.")
+ h("Space, nuclear and science")
+ table(["Date", "Mission / event", "Detail"],
  ["12 Jan", "<b>PSLV-C62</b> — failed", "EOS-N1 'Anvesha' (DRDO hyperspectral) lost; third stage (PS3); 2nd failure in a row after C61"],
  ["15 Jan", "First ISS medical evacuation", "SpaceX Crew-11 returned early"],
  ["13 Feb", "SpaceX Crew-12", "Incl. ESA's Sophie Adenot (France) — first French woman spacewalker on 18 Aug"],
  ["19 Feb", "Gaganyaan drogue-parachute test", "Rail-track rocket sled, TBRL Chandigarh"],
  ["14 March", "CE20 cryogenic engine ground test", "LVM3 upper stage (also tested 6 July at Mahendragiri and at 220 kN in Sept)"],
  ["1 April", "<b>Artemis II</b> (NASA)", "Crewed lunar flyby — Wiseman, Glover, Koch, Hansen; first since Apollo 17 (1972)"],
  ["6 April", "<b>PFBR first criticality</b>", "500 MWe, Kalpakkam; BHAVINI/IGCAR; sodium-cooled, MOX fuel — stage 2"],
  ["9 April", "Tata chip fab SEZ notified", "Dholera, Gujarat (~₹91,000 crore); ASML–Tata pact 16 May"],
  ["3 May", "GalaxEye <b>Mission Drishti</b>", "World's first OptoSAR satellite; India's largest private satellite"],
  ["26 June", "Copper–chlorine hydrogen plant", "World's first, heated by the Fast Breeder Test Reactor, Kalpakkam (BARC)"],
  ["17 July", "First hydrogen train 'NaMo Green Rail'", "Jind–Sonipat, Haryana"],
  ["17 July", "Geothermal wells", "Puga Valley, Ladakh — India's first deep wells"],
  ["<b>18 July</b>", "<b>Vikram-1</b> (Skyroot) — Mission 'Aagaman'", "India's first private orbital rocket; India 3rd country after USA and China"],
  ["21 July", "Qdenga", "First dengue vaccine approved (CDSCO)"],
  ["30 Aug", "NASA Nancy Grace Roman Space Telescope", "Falcon Heavy; works from L2"],
  ["<b>4 Sept</b>", "<b>GSLV-F17 / EOS-05</b> (GISAT-1A)", "First Earth-imaging satellite for geosynchronous orbit; ~2,367 kg — heaviest GSLV payload"],
  ["<b>30 Oct</b>", "<b>GSLV-F18 / NVS-03</b>", "3rd second-generation NavIC satellite"],
  ["Oct", "Health and quantum", "CERVAVAC (HPV vaccine) WHO-prequalified; first free-space QKD link"],
  ["12 Nov", "PSLV third-stage static test", "PSLV grounded after C61 and C62; Gaganyaan G1 unlikely before early 2027"],
  ["Year", "AI models", "Sarvam 30B/105B, BharatGen Param2 (Feb); Varya (June); BharatGen Patram 1.5 (Nov)"])
+ h("Missile and weapon tests")
+ table(["Date", "System", "Detail"],
  ["9 Jan / 9 May", "<b>Scramjet combustor</b>", "DRDL Hyderabad; long ground runs — 1,200+ seconds in May"],
  ["11–12 Jan", "MPATGM", "Hit a moving target, Ahilyanagar"],
  ["3 Feb", "SFDR", "Solid Fuel Ducted Ramjet, Chandipur"],
  ["6 Feb", "<b>Agni-3</b>", "Strategic Forces Command, ~3,000 km"],
  ["27 Feb", "VSHORADS", "Three trials, Chandipur"],
  ["7 May", "<b>TARA</b>", "First indigenous glide-weapon kit"],
  ["<b>8 May</b>", "<b>Agni with MIRV</b>", "Dr APJ Abdul Kalam Island"],
  ["19 May / 22 May", "ULPGM-V3 / Agni-1", "Drone-launched missile (air-to-air too) / short-range ballistic"],
  ["2 June / 15 June", "RudraM-II / <b>LRLACM</b>", "Air-to-surface / long-range land-attack cruise missile (ADE Bengaluru)"],
  ["25 June", "<b>Netra AEW&amp;C</b>", "Final Operational Clearance"],
  ["8 July", "Pinaka LRGR", "60–120 km, Chandipur"],
  ["23 July", "<b>Kusha</b>", "Long-range surface-to-air missile — first test"],
  ["2 Sept", "Khagantak-243", "Long-range glide bomb from a Sukhoi"],
  ["Oct", "Kaveri dry engine", "48.5 kN, trials in Russia — for Ghatak"],
  ["<b>5 Nov</b>", "<b>Pralay</b>", "Quasi-ballistic missile, user trials"],
  ["Nov", "Bhargavastra, JWALA MK-1", "Counter-drone systems"])
+ h("Ships, submarines, aircraft and deals")
+ table(["Date", "Item", "Detail"],
  ["5 Jan", "ICG Samudra Pratap", "Pollution-control vessel"],
  ["12 Feb", "DAC approvals", "~₹3.6 lakh crore — Rafale (MRFA), 6 P-8I, S-400 missiles"],
  ["27 Feb", "INS Anjadip", "ASW shallow-water craft (GRSE)"],
  ["3 April", "<b>INS Taragiri</b>", "4th Project 17A frigate (MDL)"],
  ["April", "<b>INS Aridaman</b>", "India's <b>3rd SSBN</b> (after Arihant, Arighat)"],
  ["30 April / 11 July", "Mahendragiri", "P-17A frigate (MDL) — delivered / commissioned"],
  ["9 May", "ICGS Achal", "Fast patrol vessel (Goa Shipyard)"],
  ["<b>21 June</b>", "<b>INS Dunagiri, INS Sanshodhak, INS Agray</b>", "P-17A frigate, survey vessel, ASW craft — commissioned by the PM at Kolkata"],
  ["July / 31 Aug", "Nipun", "2nd Nistar-class diving support vessel — delivered / commissioned"],
  ["17 Aug", "MQ-9B Sea Guardian lease", "₹1,943 crore, 2 drones, 30 months"],
  ["21 Aug", "Mangrol", "3rd of 8 ASW craft (Cochin Shipyard)"],
  ["Sept", "Javelin missiles", "$93 million, ~100 missiles"],
  ["Oct", "INS Samarthak; NGOPV Shreyas; Varunastra", "Commissioned at Karwar; launched at GRSE; ₹1,543 crore torpedo deal"],
  ["<b>2 Nov</b>", "<b>8 Next Generation Corvettes</b>", "₹53,866.50 crore — GRSE 5, Goa Shipyard 3"],
  ["27 Nov", "<b>Vindhyagiri</b> delivered", "7th and last Project 17A frigate (GRSE); P-17A: MDL 4, GRSE 3"])
+ h("Military exercises")
+ table(["Exercise", "Partner(s)", "Venue", "Edition / date"],
  ["DOSTI-17", "Sri Lanka, Maldives (coast guards)", "Malé", "From 17 Jan"],
  ["Khanjar-XIII", "Kyrgyzstan", "Missamari, Assam", "4–17 Feb"],
  ["Dharma Guardian", "Japan", "Chaubattia, Uttarakhand", "7th; 24 Feb – 8 March"],
  ["Vajra Prahar", "USA", "Bakloh, HP", "16th; Feb"],
  ["MILAN 2026", "~74 countries", "Visakhapatnam", "From 19 Feb"],
  ["Vayushakti-26", "IAF", "Pokhran", "Firepower demonstration"],
  ["LAMITIYE-2026", "Seychelles", "Victoria", "11th; 9–20 March; first tri-service"],
  ["Sea Dragon / Kakadu", "US-led / Australia", "Guam / Darwin", "March"],
  ["CYCLONE-IV", "Egypt", "Anshas, Egypt", "9–17 April"],
  ["DUSTLIK", "Uzbekistan", "Namangan", "7th; 12–25 April"],
  ["IOS SAGAR", "16 nations' crew on INS Sunayna", "Indian Ocean", "From 2 April"],
  ["CINBAX-II", "Cambodia", "Kampong Speu", "4–17 May"],
  ["PRAGATI 2026", "12 IOR armies", "Umroi, Meghalaya", "20–30 May"],
  ["Khaan Quest", "Multinational (UN peacekeeping)", "Ulaanbaatar", "20 June – 3 July"],
  ["Pitch Black", "Australia-hosted", "Australia", "20 July – 7 Aug; IAF Rafales' first time"],
  ["RIMPAC", "US-hosted", "Hawaii", "Till 31 July"],
  ["Sahyog Hop Tac", "Vietnam (coast guards)", "Off Chennai", "2nd; Aug"],
  ["<b>Yudh Abhyas</b>", "USA", "Bikaner and Auli", "<b>22nd</b>; 9–28 Sept"],
  ["Veer Guardian", "Japan (air forces)", "Jodhpur", "2nd; Sept"],
  ["SLINEX-26", "Sri Lanka", "Visakhapatnam", "13th"],
  ["Samudra Laksamana", "Malaysia", "Lumut", "4th"],
  ["Nomadic Elephant", "Mongolia", "Pithoragarh", "18th"],
  ["KAZIND", "Kazakhstan", "Oskemen", "9th"],
  ["Varuna", "France", "Toulon", "24th"],
  ["<b>Tarang Shakti</b>", "Multinational (IAF host)", "Jodhpur", "2nd; 26 Sept – 12 Oct"],
  ["INDRA", "Russia", "Vladivostok", "13–18 Oct"],
  ["KONKAN", "UK", "Plymouth", "Oct"],
  ["IBSAMAR", "Brazil, South Africa", "Simon's Town", "9th"],
  ["AIME", "ASEAN", "Subic Bay", "2nd"],
  ["Garuda Shakti", "Indonesia (special forces)", "Banyuwangi", "11th"],
  ["Naseem Al Bahr", "Oman", "Muscat", "15th; Nov"],
  ["IMNEX-26", "Myanmar", "Visakhapatnam", "8th; 10–14 Nov"],
  ["JAIMEX / Harimau Shakti-VI / Surya Kiran", "Japan / Malaysia / Nepal", "—", "Nov"],
  ["Sea Vigil-26", "India only (coastal security)", "Whole coast", "From ~11 Nov"])
+ h("Defence policy and people")
+ ul("78th Army Day parade in <b>Jaipur</b> (first outside a cantonment); Bhairav light commando battalions; Indian Navy commanded CTF 154 for the first time (Feb).",
     "PRAHAAR — first National Counter-Terrorism Policy and Strategy (Feb); Land Warfare Doctrine 2026 (Oct); RAKSHA defence-diplomacy framework (Sept); draft DAP 2026.",
     "6th Positive Indigenisation List — 405 items (Aug); DRDO conventional missile technology (Astra, Pralay) opened to industry (25 Aug).",
     "First 17 women NDA cadets commissioned (13 June); Agniveers — 75% may serve two more years (4 Nov).")
+ trap("PSLV failed in the <b>third stage</b> both times. INS Aridaman is the <b>3rd</b> SSBN. Pralay is <b>quasi-ballistic</b>; LRLACM is a <b>cruise</b> missile; Kusha is "
       "<b>air defence</b>. EOS-05 flew on <b>GSLV-F17</b>, NVS-03 on <b>GSLV-F18</b>. Yudh Abhyas = USA, Dharma Guardian and Veer Guardian = Japan, DUSTLIK = Uzbekistan, "
       "CYCLONE = Egypt, Nomadic Elephant = Mongolia, INDRA = Russia, KONKAN = UK.")
+ key("PSLV-C62 failed 12 Jan; Artemis II 1 Apr; PFBR criticality 6 Apr (Kalpakkam, stage 2); Vikram-1 orbit 18 July (Skyroot); EOS-05 on GSLV-F17 4 Sept; NVS-03 on GSLV-F18 30 Oct; "
      "Agni MIRV 8 May; TARA glide kit; LRLACM 15 June; Kusha 23 July; Pralay 5 Nov; Netra FOC; INS Aridaman 3rd SSBN; three warships 21 June Kolkata; "
      "Vindhyagiri last P-17A; 8 NGC corvettes ₹53,866.5 crore; Yudh Abhyas 22nd (USA); Tarang Shakti 2nd (Jodhpur); LAMITIYE (Seychelles); PRAGATI (Umroi).",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 8. ENVIRONMENT AND AGRICULTURE
# ---------------------------------------------------------------------------------------------------------------------------

REV_ENV = S("c-rev-env", "Environment and Agriculture in 2026", (
plain("For ICAR and agriculture exams this is the key section: <b>Ramsar sites</b> (98 → 103), <b>cyclones</b>, the weak <b>El Niño monsoon</b> (87% of LPA), "
      "and the year's <b>MSP, FRP and NBS</b> numbers and crop estimates.")
+ h("Conferences and climate")
+ table(["Event", "Detail"],
  ["New <b>NDC 2031–35</b> (Cabinet, March; submitted 27 April)", "Emissions intensity −47% by 2035 (from 2005); ~60% non-fossil power capacity; 3.5–4 billion t CO₂e forest sink"],
  ["UNCCD COP17, Ulaanbaatar (17–28 Aug)", "'Restoring Land. Restoring Hope.'; Rangelands Flagship Initiative; COP18 Egypt 2028"],
  ["CBD COP17, Yerevan (Oct)", "'Yerevan Pathway'; IUCN: 96% of shallow-water reefs at very high risk by 2075"],
  ["COP31, Antalya (9–22 Nov)", "Longest COP; Antalya Pact rejected; agriculture talks failed; COP32 Addis Ababa"],
  ["World Environment Day (5 June)", "Host <b>Azerbaijan</b>"],
  ["India withdrew its COP33 bid", "April (South Korea remains)"],
  ["Reports", "2025 3rd-warmest year (Copernicus); Living Planet Report −73%; Emissions Gap 'The Point of Return'; CCPI India 28th"])
+ h("Ramsar sites — 98 to 103")
+ table(["No.", "Site", "State", "When"],
  ["97–98", "Patna Bird Sanctuary (Etah); Chhari-Dhand (Kutch)", "UP; Gujarat", "31 Jan"],
  ["99", "Shekha Jheel Bird Sanctuary (Aligarh)", "UP", "April"],
  ["<b>100</b>", "<b>Jai Prakash Narayan Bird Sanctuary (Surha Tal)</b>, Ballia", "UP", "5 June"],
  ["101", "<b>Glaw Lake</b> (Lohit, Kamlang Tiger Reserve)", "Arunachal Pradesh (first)", "3 Aug"],
  ["102–103", "Sukhna Wetland; Sauj Jheel", "Chandigarh; UP", "Oct"])
+ h("Other sites, wildlife and species")
+ table(["Item", "Detail"],
  ["Project Cheetah", "9 from <b>Botswana</b> (28 Feb, 3rd batch); India-born KGP12 gave birth in the wild (Apr); count 48 (Feb) → ~60 (Oct) → <b>62</b> (Nov, 43 India-born)"],
  ["Tigers", "Buxa (WB) reintroduction — tigress T138 from Valmiki (Oct); India has ~70% of wild tigers, 58 tiger reserves"],
  ["Great Indian Bustard", "Chick in Kutch by 'jumpstart' (Apr); captive stock 94 (June); first release at Desert NP (Oct)"],
  ["Lions / vultures", "Gir landscape ~891 lions; vultures released at Melghat and Pench"],
  ["Heritage and geo-sites", "Sarnath — 45th UNESCO site; Kalinjar — National Geo-heritage Site; Lonar Lake — IUGS geoheritage; Kolli Hills — TN's first Dark Sky Park; Borjuli Wetland — Biodiversity Heritage Site"],
  ["Western Ghats ESA", "7th draft — ~56,825.7 sq km in six states"],
  ["New species", "<i>Osbeckia zubeengargiana</i> (Manas); <i>Hoya nagaensis</i> (Nagaland); <i>Cyttopsis indica</i> (Kerala); <i>Calamaria mizoramensis</i>; <i>Gegeneophis valmiki</i>"],
  ["Global", "Emperor penguin Endangered (IUCN); Malaysia joined IBCA; Ganges dolphin programme a UN World Restoration Flagship"])
+ h("Cyclones and monsoon")
+ table(["Name (named by)", "Landfall", "Date / strength"],
  ["Arnab (Bangladesh)", "Near Yanam / Andhra coast", "28–29 Oct; very severe — first named storm of 2026"],
  ["<b>Murasu</b> (India)", "Ongole–Chirala, Andhra Pradesh", "2–3 Nov; severe"],
  ["<b>Akvan</b> (Iran)", "Near Gopalpur, Odisha", "20 Nov; severe at peak"],
  ["Monsoon 2026", "IMD forecast 90% of LPA (29 May); 43% deficit by 23 June", "Ended at <b>87% of LPA</b> — 13% deficit, worst in over a decade (El Niño)"])
+ h("MSP, FRP and fertiliser subsidy")
+ table(["Decision", "Figures"],
  ["Raw jute MSP 2026-27 (24 Feb)", "₹5,925/qtl (+₹275), TD-3 grade"],
  ["<b>Sugarcane FRP 2026-27</b> (5 May)", "<b>₹365/qtl</b> (+₹10) at 10.25% recovery"],
  ["<b>Kharif MSP 2026-27</b> (13 May)", "Paddy <b>₹2,441</b> (+72); sesamum ₹10,346 (highest); sunflower +₹622 (biggest rise); moong 61% margin (highest); tur ₹8,450; cotton ₹8,267"],
  ["<b>Rabi MSP 2027-28</b> (30 Sept)", "Wheat <b>₹2,610</b> (+25, margin 106%); safflower +₹675 (biggest); mustard ₹6,613; masoor ₹7,390; gram ₹5,958; barley ₹2,286"],
  ["NBS Kharif 2026 (8 Apr)", "~₹41,534 crore; N 47.32, P 52.76, K 2.38, S 3.16 ₹/kg"],
  ["NBS Rabi 2026-27 (11 Nov)", "<b>₹62,370 crore</b>; N 94.21, P 66.11, K 2.38, S 10.42 ₹/kg; DAP stays ₹1,350/bag"],
  ["Urea", "NIPU-2026 (15 July); GAIL–RCF 1.27 MTPA Vidarbha plant (29 July); six brownfield plants, 7.62 MTPA (25 Nov)"])
+ h("Crop estimates")
+ table(["Estimate", "Figure"],
  ["Foodgrains 2025-26 — 3rd AE (27 May)", "376.56 MT; rice 154.02, wheat 120.66"],
  ["Foodgrains 2025-26 — <b>final</b>", "<b>378.54 MT</b> (record); rice 155.15, wheat 122.06, pulses 27.24, oilseeds 43.26"],
  ["Horticulture 2025-26", "2nd AE 3,777.76 lakh t (June); 3rd AE <b>386.92 MT</b> (17 Nov) — more than foodgrains"],
  ["Other", "Wheat procurement target ~30.3 MT; milk 247.87 MT (2024-25); 184 crop varieties released (4 Jan)"])
+ h("Agriculture schemes and news")
+ table(["Item", "Detail"],
  ["PM-KISAN", "22nd — 13 Mar, Guwahati; 23rd — 20 June, Tarakeswar (₹18,880 crore); 24th — 30 Oct, Banaskantha (₹18,680 crore); continued to 2030-31"],
  ["Bharat-VISTAAR (17 Feb, Jaipur)", "AI advisory for farmers; helpline 155261"],
  ["Khet Bachao Abhiyan", "1–30 June (Raisen MP to Rewari Haryana); rabi phase 22 Oct – 30 Nov"],
  ["Mission for Cotton Productivity", "₹5,659.22 crore, '5F' vision"],
  ["GI tags", "Unjha cumin and fennel (Gujarat); Chandannagar Jalbhara (WB); GI total ~822"],
  ["Others", "Farmer IDs 11 crore; Oilseeds Kisaan Mitra (ICAR-IIOR); Mission Samriddh Gaon; SEHAT (ICMR–ICAR); soil-carbon payments; Shalimar Sugandh rice; IVF Badri calf; ICAR 98th Foundation Day (DG M.L. Jat); FCO nano dose 75:25"])
+ trap("Ramsar 100th = <b>Surha Tal (UP)</b>; 101st = <b>Glaw Lake</b>, Arunachal's first. Sugarcane has an <b>FRP</b>, not MSP. Biggest kharif MSP rise sunflower, biggest rabi rise safflower. "
       "Murasu (India's name) hit <b>Andhra</b>; Akvan (Iran's) hit <b>Odisha</b>.")
+ key("Ramsar 98 → 103 (100th Surha Tal, 101st Glaw Lake); 9 cheetahs from Botswana, 62 cheetahs; NDC — 47% by 2035; COP31 Antalya; UNCCD COP17 Ulaanbaatar; CBD COP17 Yerevan; "
      "cyclones Arnab, Murasu (AP), Akvan (Odisha); monsoon 87% LPA; FRP ₹365; paddy ₹2,441; wheat ₹2,610; NBS rabi ₹62,370 crore; foodgrains 378.54 MT; horticulture 386.92 MT; "
      "PM-KISAN 24th 30 Oct; Bharat-VISTAAR 155261; NIPU-2026; Sarnath 45th WHS.",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 9. DEATHS AND BOOKS
# ---------------------------------------------------------------------------------------------------------------------------

REV_DEATHS = S("c-rev-deaths", "Obituaries and Books of 2026", (
plain("Deaths and books from the month notes. For each person, learn the <b>one thing they are known for</b> — that is what the question asks.")
+ h("Obituaries")
+ table(["Date", "Person", "Known for"],
  ["6 Jan", "<b>Suresh Kalmadi</b>", "IOA president 1996–2012; 2010 Commonwealth Games organiser"],
  ["7 Jan", "<b>Madhav Gadgil</b>", "Ecologist; Western Ghats Ecology Expert Panel; Tyler Prize 2015"],
  ["10 Jan / 11 Jan", "Davinder Singh Garcha / Prashant Tamang", "1980 Olympic hockey gold / Indian Idol 3 winner"],
  ["25 Jan", "<b>Sir Mark Tully</b>; Inderjit Singh Bindra", "BBC's 'voice of India'; BCCI president 1993–96"],
  ["28 Jan", "<b>Ajit Pawar</b>", "Maharashtra Deputy CM — plane crash, Baramati"],
  ["Jan", "Louis Brus; Béla Tarr; Catherine O'Hara", "Nobel Chemistry 2023; Hungarian director; actor"],
  ["3 Feb", "<b>André Béteille</b>", "Sociologist"],
  ["15 Feb / 17 Feb", "Robert Duvall / Jesse Jackson", "Actor / US civil-rights leader"],
  ["20 Feb", "<b>Sankar</b> (Mani Shankar Mukherjee)", "Bengali author of <i>Chowringhee</i>"],
  ["23 Feb", "<b>Mukul Roy</b>", "Former Railway Minister; TMC co-founder"],
  ["28 Feb", "<b>Ayatollah Ali Khamenei</b>", "Iran's Supreme Leader since 1989 — killed in US–Israeli strikes"],
  ["March", "H.K. Dua; Hermann Kulke; Kushal Das", "Editor; historian of Odisha; former AIFF general secretary"],
  ["8 Apr", "Mohsina Kidwai", "Former Union Minister"],
  ["<b>12 Apr</b>", "<b>Asha Bhosle</b>", "Playback singer; Phalke Award 2000"],
  ["26 Apr", "<b>Raghu Rai</b>", "Photojournalist; Bhopal tragedy pictures"],
  ["April", "Col Sonam Wangchuk (retd); Nadendla Bhaskara Rao; Jim Whittaker", "Maha Vir Chakra, Kargil; former AP CM; first American on Everest"],
  ["15 May", "<b>Edmund Phelps</b>", "Nobel Economics 2006"],
  ["19 May", "<b>B.C. Khanduri</b>", "Former Uttarakhand CM"],
  ["31 May", "Suman Kalyanpur", "Playback singer"],
  ["May", "Festus Mogae; Alex Zanardi; Ravi Pandit; Jennifer Paes", "Botswana President; racer and Paralympian; KPIT co-founder; Leander Paes's mother"],
  ["4 June", "<b>Subhash C. Kashyap</b>; Pahlaj Nihalani", "Constitutional expert; former CBFC chief"],
  ["10 June", "<b>Bharathiraja</b>", "Tamil film director"],
  ["12 June", "<b>Jaspal Rana</b>", "Shooter; Manu Bhaker's coach"],
  ["June", "François Englert; Alan Greenspan; David Hockney; Marjane Satrapi; Salim Kumar", "Nobel Physics 2013; US Fed chair; painter; <i>Persepolis</i>; Malayalam actor"],
  ["5 July", "<b>Teejan Bai</b>", "Pandavani singer"],
  ["7 July", "Girish Bharadwaj", "'Bridge Man of India'"],
  ["11 July", "<b>S. Janaki</b>", "'Nightingale of South India'"],
  ["17 July", "<b>Sir Garfield Sobers</b>", "West Indies all-rounder"],
  ["31 July", "Gen V.N. Sharma", "14th Army chief"],
  ["Aug", "D.Y. Patil (4th); Zhu Rongji (12th); Sajjan Kumar (20th); Sowcar Janaki (21st); King Harald V (28th)", "Former Governor; Chinese Premier; ex-MP; actress; King of Norway"],
  ["Sept", "S.R. Janakiraman; Tung Chee-hwa; Sandro Mazzola", "Carnatic musicologist; Hong Kong's first leader; Italian footballer"],
  ["Oct", "Singeetham Srinivasa Rao; <b>Cheruvayal Raman</b>; Jogen Chowdhury; Vummidi Ethiraj; Yasuo Fukuda; Eva Marie Saint", "Director; 'living paddy gene bank'; painter; helped craft the Sengol; ex-Japan PM; actress"],
  ["9 Nov", "<b>Arpita Singh</b>", "Modernist painter"],
  ["10 Nov", "<b>Bunker Roy</b>", "Barefoot College, Tilonia"],
  ["Nov", "Alan Jones; Strobe Talbott; Ved Rahi", "1980 F1 champion; Jaswant Singh–Talbott talks; Dogri writer"])
+ h("Books and authors")
+ table(["Book", "Author / note"],
  ["<i>Agni Sarassulo Vikasinchina Kamalam</i>", "Yarlagadda Lakshmi Prasad — Telugu biography of President Murmu"],
  ["<i>Atal Bihari Vajpayee: The Eternal Statesman</i>", "Coffee-table book released by the Vice-President"],
  ["<i>Crimson Spring</i> / <i>Jeete Jee Allahabad</i>", "Navtej Sarna / Mamta Kalia (Sahitya Akademi 2025)"],
  ["<i>Mahatma: A Great Communicator</i>", "Dr Dhiraj Kakadia"],
  ["<i>Tides of Time</i>", "<b>Sudha Murty</b> — murals in Parliament"],
  ["<i>The Curious and the Classified</i>", "<b>Gen M.M. Naravane</b>"],
  ["<i>A Road Well Travelled</i>", "R.K. Raghavan"],
  ["<i>Apnapan: Narendra Modi Sang Mere Anubhav</i>", "<b>Shivraj Singh Chouhan</b>"],
  ["<i>Taiwan Travelogue</i>", "Yáng Shuāng-zǐ (tr. Lin King) — International Booker"],
  ["<i>Angel Down</i> / <i>We the People</i>", "Daniel Kraus / Jill Lepore — Pulitzer"],
  ["<i>When Audit Matters</i>", "Edited by former CAG Vinod Rai"],
  ["<i>Memorable Trials, Unforgettable Cases</i>", "Justice H.N. Nagamohan Das"],
  ["<i>Bhupen Hazarika: Hundred Years of a Wandering Song</i>", "Released by the Vice-President"],
  ["<i>The End of Everything</i>", "<b>M. John Harrison</b> — Booker 2026"],
  ["<i>Shattered Lands</i>", "<b>Sam Dalrymple</b> — NIF Book Prize"],
  ["<i>Sanjay Jagdale: Rag-Rag Mein Cricket</i>", "Released by Sunil Gavaskar"])
+ trap("Asha Bhosle's Phalke was in <b>2000</b> (Lata's 1989). Madhav Gadgil led the Western Ghats panel; Kasturirangan led the later one. "
       "<i>Tides of Time</i> is by <b>Sudha Murty</b>; <i>Apnapan</i> by <b>Shivraj Singh Chouhan</b>.")
+ key("Deaths: Ajit Pawar (28 Jan), Madhav Gadgil, Mark Tully, Kalmadi, Khamenei, Sankar, Asha Bhosle (12 Apr), Raghu Rai, B.C. Khanduri, Edmund Phelps, Bharathiraja, Jaspal Rana, "
      "Teejan Bai, S. Janaki, Garfield Sobers, King Harald V, Zhu Rongji, Cheruvayal Raman, Bunker Roy, Arpita Singh; Books: Tides of Time (Sudha Murty), "
      "The Curious and the Classified (Naravane), Apnapan (Chouhan), The End of Everything (Harrison), Shattered Lands (Dalrymple).",
      "Most likely to be asked")
))

# ---------------------------------------------------------------------------------------------------------------------------
# 10. IMPORTANT DAYS
# ---------------------------------------------------------------------------------------------------------------------------

REV_DAYS = S("c-rev-days", "Important Days of 2026 with Themes — January to December", (
plain("All the important days in one table. A theme is given only where the month notes confirmed it.")
+ table(["Date", "Day", "2026 theme / note"],
  ["1 Jan", "DRDO Foundation Day (68th)", "—"], ["6 Jan", "National Siddha Day", "'Siddha for Global Health'"],
  ["10 Jan", "World Hindi Day", "First conference Nagpur, 1975"], ["12 Jan", "National Youth Day", "Vivekananda"],
  ["15 Jan", "<b>Army Day</b> (78th)", "Parade in Jaipur"], ["16 Jan", "National Startup Day", "10 years of Startup India"],
  ["23 Jan", "Parakram Diwas", "Netaji (129th)"], ["24 Jan", "National Girl Child Day", "—"],
  ["25 Jan", "<b>National Voters' Day</b> (16th)", "'<b>My India, My Vote</b>'"],
  ["26 Jan", "Republic Day (77th)", "150 years of Vande Mataram"], ["30 Jan", "Martyrs' Day; World NTD Day", "NTD — 'Unite. Act. Eliminate.'"],
  ["1 Feb", "Coast Guard Day", "50th Raising Day"],
  ["2 Feb", "<b>World Wetlands Day</b>", "'Wetlands and traditional knowledge: Celebrating cultural heritage'"],
  ["4 Feb", "World Cancer Day", "'United by Unique'"], ["10 Feb", "World Pulses Day", "'Pulses of the world: From Modesty to Excellence'"],
  ["13 Feb", "National Women's Day; World Radio Day", "Sarojini Naidu"],
  ["21 Feb", "International Mother Language Day", "'Youth voices on multilingual education'"],
  ["28 Feb", "<b>National Science Day</b>", "'<b>Women in Science: Catalysing Viksit Bharat</b>'"],
  ["3 Mar", "<b>World Wildlife Day</b>", "'Medicinal and Aromatic Plants: Conserving Health, Heritage and Livelihoods'"],
  ["3 Mar", "World Hearing Day", "'From Communities to Classrooms: Hearing Care for All Children'"],
  ["7 Mar", "Jan Aushadhi Diwas", "—"],
  ["8 Mar", "<b>International Women's Day</b>", "'Rights. Justice. Action. For ALL Women and Girls.'"],
  ["12 Mar", "World Kidney Day", "'Kidney Health for All'"], ["14 Mar", "International Day of Mathematics", "'Mathematics and Hope'"],
  ["15 Mar", "World Consumer Rights Day", "'Safe Products, Confident Consumers'"],
  ["21 Mar", "<b>International Day of Forests</b>", "'Forests and Economies'"], ["22 Mar", "<b>World Water Day</b>", "'<b>Water and Gender</b>'"],
  ["23 Mar", "Shaheed Diwas; World Meteorological Day", "—"], ["24 Mar", "World TB Day", "—"],
  ["2 Apr", "World Autism Awareness Day", "'Autism and Humanity – Every Life Has Value'"],
  ["5 Apr", "National Maritime Day (63rd)", "SS Loyalty, 1919"], ["7 Apr", "World Health Day", "—"],
  ["10 Apr", "World Homoeopathy Day", "'Homoeopathy for Sustainable Health'"], ["14 Apr", "Ambedkar Jayanti (135th)", "—"],
  ["17 Apr", "World Haemophilia Day", "'Diagnosis: First Step to Care'"], ["21 Apr", "Civil Services Day", "—"],
  ["22 Apr", "<b>Earth Day</b>", "'<b>Our Power, Our Planet</b>'"], ["24 Apr", "National Panchayati Raj Day", "Panchayat Advancement Index 2.0"],
  ["25 Apr", "World Malaria Day", "'Driven to End Malaria: Now We Can. Now We Must.'"],
  ["26 Apr", "World IP Day", "'IP and Sports: Ready, Set, Innovate'"],
  ["11 May", "<b>National Technology Day</b>", "Pokhran-II, 1998"],
  ["12 May", "International Nurses Day", "'Our Nurses. Our Future. Empowered Nurses Save Lives'"],
  ["12 May", "International Day of Plant Health", "'Plant Biosecurity for Food Security'"],
  ["20 May", "World Metrology Day; World Bee Day", "'Metrology: Building Trust in Policy Making'; 'Bee together for people and the planet'"],
  ["22 May", "<b>Biological Diversity Day</b>", "'<b>Acting Locally for Global Impact</b>'"],
  ["31 May", "World No Tobacco Day", "'Unmasking the Appeal – Countering Nicotine and Tobacco Addiction'"],
  ["1 June", "World Milk Day", "'Celebrating Women Farmers'"], ["3 June", "World Bicycle Day", "'Cycling for a Greener Future'"],
  ["5 June", "<b>World Environment Day</b>", "Host Azerbaijan; 'Inspired by Nature. For Climate. For Our Future'"],
  ["15 June", "Global Wind Day", "'Wind Energy: From Ambition to Acceleration'"],
  ["17 June", "Desertification and Drought Day", "'Rangelands: Recognize. Respect. Restore.'"],
  ["21 June", "<b>International Day of Yoga</b> (12th)", "'<b>Yoga for Healthy Ageing</b>'; main event Kolkata"],
  ["25 June", "Samvidhan Hatya Diwas", "Emergency, 1975"],
  ["27 June", "MSME Day", "'Human-Centered Entrepreneurship in an AI-Driven Future'"],
  ["29 June", "National Statistics Day (20th)", "'Unlocking the Potential of Administrative Data'"],
  ["1 July", "Doctors' Day; GST Day (9th)", "'Behind the Mask: Who Heals the Healers?'; 'Sugam Kar Vyavastha, Sashakt Bharat'"],
  ["11 July", "World Population Day", "—"], ["12 July", "NABARD Day (45th)", "—"], ["16 July", "<b>ICAR Foundation Day</b> (98th)", "Founded 1929"],
  ["26 July", "Kargil Vijay Diwas", "—"], ["29 July", "International Tiger Day", "—"],
  ["7 Aug", "National Handloom Day (12th)", "—"], ["9–17 Aug", "Har Ghar Tiranga (5th)", "150 years of Vande Mataram"],
  ["15 Aug", "Independence Day (80th)", "'Sapt Dhara'"],
  ["23 Aug", "<b>National Space Day</b> (3rd)", "'Towards Viksit Bharat: Innovating, Collaborating and Aspiring to Global Space Leadership'"],
  ["29 Aug", "National Sports Day", "Dhyan Chand (121st)"],
  ["2 Sept", "World Coconut Day", "'Coconuts in Times of Uncertainty: Securing Food, Energy, and Livelihoods'"],
  ["5 Sept", "Teachers' Day", "—"], ["7 Sept", "Clean Air for Blue Skies", "'Clean Air for Climate Action'"],
  ["8 Sept", "International Literacy Day", "'Literacy for people, the planet and prosperity'"], ["14 Sept", "Hindi Diwas", "—"],
  ["15 Sept", "Engineers' Day; Day of Democracy", "Democracy — 'Bring human rights into focus'"],
  ["16 Sept", "<b>World Ozone Day</b>", "'Global action for a cooler planet'"],
  ["21 Sept", "International Day of Peace", "'Invest in Peace – For Everyone, Everywhere, Every Day'"],
  ["23 Sept", "Ayurveda Day", "Fixed date from 2025"],
  ["27 Sept", "World Tourism Day", "'Digital Agenda and Artificial Intelligence to Redesign Tourism'"],
  ["28 Sept / 29 Sept", "World Rabies Day / World Heart Day", "'Stronger Together' / 'Don't Miss a Beat'"],
  ["1 Oct", "International Day of Older Persons", "'The Age of Longevity: Rethinking Systems for Longer Lives'"],
  ["2–8 Oct", "National Wildlife Week", "'Connecting Habitats, Thriving Wildlife'"],
  ["4 Oct", "World Animal Day", "'See the World Through Their Eyes'"],
  ["7 Oct", "World Cotton Day", "'Cotton for Good: Building Prosperity Through Trade, Transformation and Partnership'"],
  ["8 Oct", "IAF Day (94th)", "—"], ["9 Oct", "World Egg Day", "'Protein that Powers and Protects'"],
  ["11 Oct", "International Day of the Girl Child", "'End Child Marriage and Invest in Girls' Rights!'"],
  ["15 Oct", "Rural Women's Day / Mahila Kisan Diwas", "—"], ["16 Oct", "<b>World Food Day</b>", "FAO founded 1945"],
  ["26 Oct – 1 Nov", "Vigilance Awareness Week", "'<b>Probity for Prosperity</b>'"], ["31 Oct", "Rashtriya Ekta Diwas", "Patel (151st)"],
  ["11 Nov", "National Education Day", "Maulana Azad"], ["14 Nov", "Children's Day; World Diabetes Day", "—"],
  ["15 Nov", "Janjatiya Gaurav Divas", "Birsa Munda"], ["26 Nov", "Constitution Day (77th); National Milk Day", "Gopal Ratna Awards"],
  ["27 Nov", "<b>Day for the Elimination of Child Marriage</b> (new)", "Declared by UNGA, 4 Sept 2026"],
  ["2 Dec", "National Pollution Control Day", "Bhopal, 1984"], ["3 Dec", "National Agricultural Education Day", "Rajendra Prasad"],
  ["4 Dec", "Navy Day", "Operation Trident, 1971"], ["5 Dec", "World Soil Day", "—"],
  ["16 Dec", "Vijay Diwas", "1971 war"], ["23 Dec", "Kisan Diwas", "Charan Singh"], ["25 Dec", "Good Governance Day", "Vajpayee"])
+ note("2026 is the UN <b>International Year of the Woman Farmer</b> and of <b>Rangelands and Pastoralists</b>. Themes for November and December days were not confirmed.")
+ trap("National <b>Science</b> Day 28 Feb (Raman Effect) vs National <b>Technology</b> Day 11 May (Pokhran-II) vs National <b>Space</b> Day 23 Aug (Chandrayaan-3). "
       "<b>World</b> Milk Day 1 June vs <b>National</b> Milk Day 26 Nov. ICAR Day 16 July vs NABARD Day 12 July.")
+ key("Voters' Day 'My India, My Vote'; Wetlands Day 'Wetlands and traditional knowledge'; Science Day 'Women in Science: Catalysing Viksit Bharat'; "
      "Water Day 'Water and Gender'; Forests 'Forests and Economies'; Earth Day 'Our Power, Our Planet'; Biodiversity 'Acting Locally for Global Impact'; "
      "WED host Azerbaijan; Yoga Day 'Yoga for Healthy Ageing'; Desertification 'Rangelands: Recognize. Respect. Restore.'; Statistics Day 'Administrative Data'; "
      "Ozone Day 'Global action for a cooler planet'; Vigilance Week 'Probity for Prosperity'; new UN day 27 Nov (child marriage).",
      "Most likely to be asked")
))

SECTIONS = [REV_TIMELINE, REV_APPOINT, REV_AWARDS, REV_SPORTS, REV_SUMMITS, REV_ECONOMY, REV_SCIDEF, REV_ENV, REV_DEATHS, REV_DAYS]
