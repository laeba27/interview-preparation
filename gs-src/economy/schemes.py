from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 10 — Government Economic Schemes"
NAV = "Schemes"

SECTIONS = [

S("e-schemes-money", "Financial Inclusion and Social Security", (
plain("<b>Financial inclusion</b> means giving every household a bank account, credit, insurance and a pension at low cost. The 'JAM trinity' — <b>J</b>an Dhan accounts, <b>A</b>adhaar and <b>M</b>obile phones — lets subsidies go straight into bank accounts (<b>Direct Benefit Transfer</b>, DBT, since 2013).")
+ table(["Scheme", "Launched", "Key features"],
  ["<b>PM Jan Dhan Yojana</b>", "<b>28 Aug 2014</b>", "Zero-balance account, RuPay debit card, ₹2 lakh accident cover, overdraft up to ₹10,000; over 55 crore accounts"],
  ["<b>PM Jeevan Jyoti Bima Yojana</b>", "May 2015", "<b>Life</b> cover ₹2 lakh; age 18–50; ₹436 a year"],
  ["<b>PM Suraksha Bima Yojana</b>", "May 2015", "<b>Accident</b> cover ₹2 lakh; age 18–70; ₹20 a year"],
  ["<b>Atal Pension Yojana</b>", "May 2015", "Pension ₹1,000–5,000 a month from 60; join at 18–40; run by PFRDA"],
  ["<b>PM Mudra Yojana</b>", "8 April 2015", "Loans to small businesses without collateral: <b>Shishu</b> (up to ₹50,000), <b>Kishore</b> (to ₹5 lakh), <b>Tarun</b> (to ₹10 lakh), <b>Tarun Plus</b> (to ₹20 lakh)"],
  ["<b>Stand-Up India</b>", "April 2016", "Loans of ₹10 lakh – ₹1 crore to <b>SC/ST and women</b> entrepreneurs for new (greenfield) units"],
  ["Sukanya Samriddhi Yojana", "Jan 2015", "Savings account for a girl child under 10 (part of Beti Bachao Beti Padhao)"],
  ["PM Shram Yogi Maan-dhan", "2019", "₹3,000 a month pension at 60 for unorganised workers; join at 18–40"],
  ["Unified Pension Scheme", "1 April 2025", "For central employees under NPS: assured pension of 50% of average basic pay (last 12 months) after 25 years' service"],
  ["PM SVANidhi", "June 2020", "Small working-capital loans to street vendors; extended to 2030"],
  ["PM Vishwakarma", "17 Sept 2023", "Artisans in 18 trades: training, toolkit and loans up to ₹3 lakh at 5%"])
+ h("Health, food, housing and welfare")
+ table(["Scheme", "Launched", "Key features"],
  ["<b>Ayushman Bharat – PM-JAY</b>", "23 Sept 2018 (Ranchi)", "Health cover of <b>₹5 lakh per family a year</b> for hospital care; all citizens aged <b>70+</b> covered since Oct 2024"],
  ["<b>PM Garib Kalyan Anna Yojana</b>", "2020; merged into NFSA on 1 Jan 2023", "<b>Free</b> food grain (5 kg per person a month) to about 80 crore people under the National Food Security Act, 2013; extended for 5 years from Jan 2024"],
  ["<b>PM Awas Yojana</b>", "Urban 2015; Gramin 2016", "Pucca houses for the poor; PMAY-Urban 2.0 (2024) for 1 crore more urban homes. Gramin replaced Indira Awaas Yojana (1985)"],
  ["<b>PM Ujjwala Yojana</b>", "1 May 2016 (Ballia, UP)", "Free LPG connections to women of poor households"],
  ["<b>Jal Jeevan Mission</b>", "15 Aug 2019", "Tap water to every rural home ('Har Ghar Jal'); extended to 2028"],
  ["<b>Swachh Bharat Mission</b>", "2 Oct 2014", "Toilets and cleanliness; rural areas declared open-defecation free in 2019"],
  ["PM Surya Ghar Muft Bijli Yojana", "Feb 2024", "Rooftop solar for 1 crore homes; up to 300 units free a month"],
  ["PM Matru Vandana Yojana", "2017", "₹5,000 to pregnant women for the first child; also for a second child if a girl"],
  ["POSHAN Abhiyaan", "8 March 2018 (Jhunjhunu)", "Nutrition mission for children, pregnant women and mothers"],
  ["PM POSHAN", "2021 (mid-day meal since 1995)", "Hot cooked meals in government schools"],
  ["Beti Bachao Beti Padhao", "22 Jan 2015 (Panipat)", "Child sex ratio and girls' education"])
+ trap("PMJJBY is <b>life</b> insurance (₹436); PMSBY is <b>accident</b> insurance (₹20). Mudra loans are given by banks and NBFCs — MUDRA itself only refinances them. PM-JAY covers <b>hospitalisation</b>, ₹5 lakh per <b>family</b>, not per person.")
)),

S("e-schemes-growth", "Agriculture, Industry and Infrastructure", (
h("Agriculture and rural development")
+ table(["Scheme", "Launched", "Key features"],
  ["<b>PM-KISAN</b>", "Feb 2019 (from Dec 2018)", "<b>₹6,000 a year</b> to farmer families in <b>3 instalments</b> of ₹2,000, by DBT; 100% central funding"],
  ["<b>PM Fasal Bima Yojana</b>", "2016", "Crop insurance; farmer pays only <b>2%</b> (kharif), <b>1.5%</b> (rabi), 5% (commercial and horticultural crops)"],
  ["<b>Kisan Credit Card</b>", "1998 (NABARD; R.V. Gupta Committee)", "Short-term crop loans; Budget 2025 announced a higher limit of ₹5 lakh, but the interest-subvention scheme still applies up to <b>₹3 lakh</b>"],
  ["Soil Health Card", "2015 (Suratgarh, Rajasthan)", "Soil test results with fertiliser advice"],
  ["<b>e-NAM</b>", "14 April 2016", "Online national market linking mandis; run by the Small Farmers' Agribusiness Consortium (SFAC)"],
  ["PM Krishi Sinchayee Yojana", "2015", "'Har Khet Ko Pani', 'Per Drop More Crop' (micro-irrigation)"],
  ["PM-KUSUM", "2019", "Solar pumps and solar plants for farmers"],
  ["<b>PM Dhan-Dhaanya Krishi Yojana</b>", "2025", "Lifts <b>100 low-productivity districts</b> by joining up 36 farm schemes; six years"],
  ["Agriculture Infrastructure Fund", "2020", "₹1 lakh crore for storage and post-harvest facilities"],
  ["10,000 FPOs", "2020", "Farmer Producer Organisations"],
  ["DAY-NRLM ('Aajeevika')", "2011", "Women's self-help groups; <b>Lakhpati Didi</b> — SHG women earning ₹1 lakh+ a year"],
  ["PM Gram Sadak Yojana", "25 Dec 2000", "All-weather roads to villages"],
  ["SVAMITVA", "24 April 2020", "Drone-mapped property cards for village homes"])
+ h("Agricultural economics (important for ICAR / ASRB)")
+ ul("<b>MSP (Minimum Support Price)</b>: announced by the Centre on the advice of the <b>Commission for Agricultural Costs and Prices (CACP, 1965)</b> for <b>22</b> crops, plus the <b>FRP</b> for sugarcane. Since 2018-19, MSP is at least <b>1.5 times</b> the A2+FL cost (Swaminathan Commission's idea, though it suggested C2).",
     "Cost concepts: <b>A2</b> = paid-out costs; <b>A2+FL</b> = A2 + imputed value of family labour; <b>C2</b> = comprehensive cost including rent on own land and interest on own capital.",
     "<b>Food Corporation of India (FCI, 1965)</b> buys grain at MSP, stores <b>buffer stocks</b> and supplies the Public Distribution System. NAFED buys pulses and oilseeds.",
     "<b>APMC</b> mandis are regulated by state laws (agriculture is a <b>State</b> subject). The three farm laws of 2020 were repealed in 2021.",
     "Revolutions: <b>Green</b> (food grain; M.S. Swaminathan, Norman Borlaug), <b>White</b> (milk; Verghese Kurien, Operation Flood 1970), <b>Blue</b> (fish), <b>Yellow</b> (oilseeds), <b>Golden</b> (horticulture, honey), <b>Pink</b> (meat, onion), <b>Silver</b> (eggs).")
+ h("Industry, jobs and infrastructure")
+ table(["Scheme", "Launched", "Key features"],
  ["<b>Make in India</b>", "25 Sept 2014", "Manufacturing and investment; lion logo"],
  ["<b>Digital India</b>", "1 July 2015", "Digital infrastructure and services"],
  ["<b>Skill India</b> / PMKVY", "15 July 2015", "Short-term skill training (World Youth Skills Day)"],
  ["<b>Startup India</b>", "16 Jan 2016", "Tax breaks and easier rules for startups"],
  ["<b>Production Linked Incentive (PLI)</b>", "2020", "Cash incentives on extra output in 14 sectors (mobiles, electronics, drugs, solar modules, autos)"],
  ["Atmanirbhar Bharat", "May 2020", "₹20 lakh crore COVID-19 package; self-reliance"],
  ["<b>PM Gati Shakti</b>", "13 Oct 2021", "National master plan joining up infrastructure planning across ministries"],
  ["National Monetisation Pipeline", "2021", "Leasing existing public assets to raise money"],
  ["Smart Cities Mission / AMRUT", "June 2015", "Urban infrastructure"],
  ["Bharatmala / Sagarmala", "2017 / 2015", "Highways / ports and coastal development"],
  ["UDAN", "2016", "Regional air links ('Ude Desh ka Aam Nagrik')"],
  ["One District One Product", "2018 (UP), national later", "Promotes one product from each district"])
+ trap("PM-KISAN is <b>₹6,000 in 3 instalments</b>, fully paid by the Centre. MSP is announced by the <b>Centre</b> on CACP's advice; CACP only <b>recommends</b>. FRP (not MSP) applies to <b>sugarcane</b>.")
)),
]
