"""Part 1 — RCF the company. Researched 2 Dec 2026 from rcfltd.com (RCF at a Glance, board page, CVO page, Citizens'
Charter, recruitment page), RCF's BRSR and Directors' Report FY2025-26 (NSE filing, Sept 2026), Q2 FY27 results (12 Nov 2026),
Indian Masterminds (CMD appointment), PSU Connect, Indian Chemical News.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 1 — RCF: Know the Company"
NAV = "About RCF"

SECTIONS = [

S("r-profile", "RCF at a Glance", (
plain("Every PSU exam asks a few questions about the company itself. Learn RCF's <b>history, status, ministry, head and plants</b> "
      "first — these are the easiest marks in the paper, and the interview panel will expect them too.",
      analogy="Think of RCF as one of five children of the old Fertilizer Corporation of India (FCI). In 1978 FCI was split into five companies; "
              "RCF got the Mumbai-area plants.")
+ table(["Fact", "Answer"],
  ["Full name", "<b>Rashtriya Chemicals &amp; Fertilizers Limited</b>"],
  ["Incorporated", "<b>6 March 1978</b>, when the <b>Fertilizer Corporation of India (FCI)</b> was reorganised into 5 companies: <b>FCIL, HFCL, PDIL, NFL and RCF</b>"],
  ["Administrative ministry", "<b>Department of Fertilizers</b>, Ministry of Chemicals and Fertilizers"],
  ["Status", "<b>Navratna</b> — granted <b>29 August 2023</b> (first fertilizer PSU to become a Navratna; earlier Miniratna)"],
  ["Government stake", "<b>75%</b> (Government of India); the rest is public"],
  ["Listed on", "NSE (symbol <b>RCF</b>) and BSE (524230)"],
  ["Registered office", "<b>'Priyadarshini'</b>, Eastern Express Highway, <b>Sion, Mumbai</b>; administrative office at Mahul Road, <b>Chembur</b>"],
  ["Plants", "<b>Trombay</b> (Chembur, Mumbai) and <b>Thal</b> (Raigad district, Maharashtra) — see [[r-plants]]"],
  ["<b>Chairman &amp; Managing Director</b>", "<b>Shivakumar Subramaniam</b> — since <b>13 Feb 2026</b> (joined RCF in 1998 as a finance officer). Before him: S.C. Mudgerikar (retired 31 Dec 2025)"],
  ["Functional directors", "Nazhat J. Shaikh — Director (Finance) &amp; CFO; Ritu Goswami — Director (Technical); Niranjan S. Sonak — Director (Marketing)"],
  ["Chief Vigilance Officer", "Dr Rahul Subhash Jagtap"],
  ["Employees", "About 2,670 permanent staff (31 March 2026)"],
  ["Paid-up capital", "₹551.69 crore (55.17 crore shares of ₹10)"],
  ["Certifications", "ISO 9001, 14001, 45001, 50001 and <b>27001</b> (information security) at both units — relevant for an IT officer"])
+ h("RCF's 'siblings' from the 1978 split")
+ table(["Company", "Today"],
  ["<b>NFL</b> (National Fertilizers Ltd)", "Navratna, HQ Noida; plants at Nangal, Bathinda, Panipat, Vijaipur"],
  ["<b>FCIL</b> (Fertilizer Corporation of India Ltd)", "Old plants (Sindri, Gorakhpur, Talcher, Ramagundam) closed; revived through JVs (HURL, RFCL, TFL)"],
  ["<b>HFCL</b> (Hindustan Fertilizer Corporation Ltd)", "Barauni, Durgapur, Namrup units closed; Barauni revived by HURL"],
  ["<b>PDIL</b> (Projects &amp; Development India Ltd)", "Engineering and consultancy for fertilizer plants, Noida"])
+ trap("RCF was formed in <b>1978</b>, but the Trombay plant is older (it was FCI's unit). RCF is a <b>Navratna</b> since <b>2023</b>. "
       "Its registered office is in <b>Sion</b>, Mumbai; the plants are at <b>Trombay</b> and <b>Thal</b>. The CMD changed in <b>Feb 2026</b>.")
+ key("RCF: 6 March 1978 (from FCI split into FCIL, HFCL, PDIL, NFL, RCF); Department of Fertilizers; Navratna 29 Aug 2023 (first fertilizer PSU); "
      "GoI 75%; CMD Shivakumar Subramaniam (Feb 2026); plants Trombay + Thal; HQ Priyadarshini, Sion, Mumbai.",
      "Most likely to be asked")
)),

S("r-plants", "Plants and Products", (
plain("RCF has two plants, both in Maharashtra. <b>Thal</b> is the big urea plant; <b>Trombay</b> makes complex fertilizers and most of the "
      "industrial chemicals. RCF sells fertilizers under its own brand names (now printed under the common 'Bharat' brand).")
+ h("The two plants")
+ table(["", "<b>Trombay</b> (Chembur, Mumbai)", "<b>Thal</b> (Raigad district, ~100 km south of Mumbai)"],
  ["Started", "As FCI's Trombay unit — among the first public-sector fertilizer factories", "<b>1985</b> — India's first <b>gas-based mega fertilizer complex</b>, using <b>Bombay High</b> gas"],
  ["Main products", "Urea (Trombay-V), <b>Suphala</b> NPK, ammonia, methanol, nitric acid, <b>ammonium nitrate</b>, methylamines", "<b>Urea</b> (biggest), ammonia, methylamines, DMF, DMAC, formic acid"],
  ["Urea made in 2025-26", "3.81 lakh tonnes", "<b>17.30 lakh tonnes</b>"],
  ["Other facts", "Sewage treatment plants supply treated water to HPCL's refinery; new ammonium nitrate melt plant (FY25); nano urea plant; liquid CO₂ plant", "Revamp (2013) raised urea capacity to about 20 lakh tonnes; new NPK plant (1,200 tonnes/day, by L&amp;T) due March 2027; ammonia revamp order to L&amp;T (₹797 crore, Sept 2026)"])
+ h("Brands")
+ table(["Brand", "Product"],
  ["<b>Ujjwala</b>", "Neem-coated <b>urea</b> (46% N)"],
  ["<b>Suphala</b>", "<b>NPK complex</b> fertilizers — 15:15:15 and 20:20:0"],
  ["<b>Urea Gold</b>", "<b>Sulphur-coated urea</b> — launched by the PM on <b>27 July 2023</b> at <b>Sikar</b> (Rajasthan)"],
  ["<b>Microla</b>", "Liquid <b>micronutrients</b> (1999)"],
  ["<b>Biola</b>", "<b>Biofertilizer</b> (phosphate-solubilising bacteria)"],
  ["<b>Sujala</b>", "Water-soluble fertilizer 19:19:19"],
  ["Nano urea / nano DAP", "RCF makes its own nano urea at Trombay; nano DAP registered March 2026"],
  ["Traded", "Imported DAP, MOP, NPK; SSP"])
+ h("Industrial chemicals (Industrial Products Division)")
+ p("Methanol, methylamines, <b>DMF</b> (dimethyl formamide), <b>DMAC</b> (dimethyl acetamide), formic acid, methyl formate, nitric acid, "
    "<b>ammonium nitrate melt</b> (for explosives), ammonium bicarbonate, sodium nitrite and nitrate, argon. "
    "Industrial products earned about ₹1,626 crore in 2025-26.")
+ h("Services to farmers")
+ ul("NABL-accredited <b>soil testing labs</b> and mobile soil labs; farmer training centres at Thal and Nagpur.",
     "Kisan Care toll-free helpline; Kisan Suvidha Kendras; PM Kisan Samriddhi Kendras; drone spraying with Drone Didis.")
+ trap("<b>Ujjwala</b> is RCF's urea and <b>Suphala</b> its NPK — do not swap them. <b>Thal</b> makes most of the urea; Trombay makes most of the chemicals. "
       "Thal used <b>Bombay High</b> gas.")
+ key("Thal (1985, Raigad) = biggest unit, gas-based urea (17.3 LT in FY26); Trombay = NPK + chemicals; brands Ujjwala (urea), Suphala (NPK), Urea Gold "
      "(sulphur-coated, Sikar, July 2023), Microla, Biola, Sujala.",
      "Most likely to be asked")
)),

S("r-rcf-news", "RCF Financials, Projects and Recent News", (
plain("Questions on recent company news are common in the interview and sometimes in the paper. Learn the turnover, profit and big projects.")
+ h("Financials (standalone)")
+ table(["Item", "2024-25", "2025-26"],
  ["Revenue from operations", "₹16,934 crore", "<b>₹18,480 crore</b>"],
  ["Profit after tax", "₹242 crore", "<b>₹430 crore</b> (+78%)"],
  ["Dividend per share", "—", "₹2.34 (interim ₹1 + final ₹1.34)"],
  ["Net worth", "—", "₹5,130 crore"])
+ ul("Turnover mix 2025-26: urea 43%, traded fertilizers 32%, complex fertilizers 15%, ammonium nitrate about 5%.",
     "<b>Q2 2026-27</b> (July–Sept, results 12 Nov 2026): revenue ₹5,063 crore; profit ₹131 crore (+24%).",
     "Market value about ₹5,700 crore (Dec 2026).",
     "2025-26: CSR spend ₹12 crore; R&amp;D ₹38 crore; <b>90%</b> of purchases through <b>GeM</b>.")
+ h("Projects and news")
+ table(["Project / news", "Detail"],
  ["<b>Talcher Fertilizers Ltd</b>", "JV of <b>RCF, GAIL, Coal India and FCIL</b> at Talcher (Odisha); India's first <b>coal-gasification</b> urea plant (about 12.7 lakh tonnes a year, ≈ ₹19,000 crore); target <b>Dec 2027</b>. RCF's stake 20.25% (FY26 filing)"],
  ["<b>GAIL–RCF urea plant</b>", "MoU <b>29 July 2026</b> for a 1.27 million-tonne gas-based urea plant in <b>Vidarbha</b> (near Nagpur) on GAIL's Mumbai–Nagpur–Jharsuguda pipeline — <b>first project under NIPU-2026</b>"],
  ["Urea plant in <b>Russia</b>", "MoU (5 Dec 2025) with <b>Uralchem</b>, along with NFL and Indian Potash Ltd, for a 1.8–2 million-tonne plant"],
  ["Thal expansion", "New NPK plant (₹1,494 crore, due March 2027); ammonia revamp (Topsoe technology, due 2029); planned phosphoric acid plant"],
  ["<b>₹1,500 crore FPO</b>", "Approved by the board (July 2026) and the 48th AGM (25 Sept 2026); new business lines added: renewable energy, waste management, logistics"],
  ["Green energy", "5.2 MW solar at Trombay; more at Thal"])
+ h("The MT 2026 recruitment")
+ table(["Fact", "Answer"],
  ["Advertisement", "Management Trainee 2026, <b>14 disciplines</b> including IT (Advt. No. 16022026 on rcfltd.com)"],
  ["Test", "100 questions, 90 minutes: <b>50 discipline × 2 marks + 50 aptitude × 1 mark</b>, with negative marking"],
  ["Final merit", "<b>80% test + 20% interview</b>"],
  ["Call letter", "Download open until <b>11 Dec 2026</b> — check the test date on it"],
  ["Stipend during training", "₹60,000 a month"])
+ trap("RCF's profit for 2025-26 was about <b>₹430 crore</b> on revenue of about <b>₹18,480 crore</b>. Talcher is a <b>coal</b>-based plant; Vidarbha will be <b>gas</b>-based.")
+ key("FY26: revenue ₹18,480 crore, PAT ₹430 crore, dividend ₹2.34; Talcher (coal gasification, Dec 2027) with GAIL, CIL, FCIL; GAIL–RCF Vidarbha urea plant (July 2026, NIPU-2026); "
      "Uralchem Russia urea MoU; ₹1,500 crore FPO approved; 90% buying on GeM.",
      "Most likely to be asked")
)),

S("r-peers", "Ministry, Other Fertilizer Companies and Cooperatives", (
plain("Questions also ask about RCF's ministry and its competitors: who the minister is, and which company has which plant or brand.")
+ h("The ministry")
+ table(["Post", "Holder"],
  ["Union Minister of Chemicals and Fertilizers", "<b>J.P. Nadda</b> (since June 2024; also Health Minister)"],
  ["Minister of State", "<b>Anupriya Patel</b>"],
  ["Secretary, Department of Fertilizers", "Rajat Kumar Mishra (check — another officer held charge in mid-2026)"],
  ["Three departments of the ministry", "<b>Fertilizers</b>, <b>Chemicals &amp; Petrochemicals</b>, <b>Pharmaceuticals</b>"])
+ h("Fertilizer PSUs under the Department of Fertilizers")
+ table(["Company", "HQ / plants", "Fact"],
  ["<b>RCF</b>", "Mumbai; Trombay, Thal", "Navratna (2023)"],
  ["<b>NFL</b>", "Noida; Nangal, Bathinda, Panipat (Punjab–Haryana), Vijaipur (MP)", "Navratna; brand 'Kisan'"],
  ["<b>FACT</b>", "Udyogamandal, Kochi (Kerala)", "Founded <b>1943</b>, production 1947 — first large-scale fertilizer factory; CMD S. Sakthimani (Feb 2026)"],
  ["<b>MFL</b>", "Manali, Chennai", "Madras Fertilizers"],
  ["<b>BVFCL</b>", "Namrup, Assam", "Namrup was India's first gas-based fertilizer plant (1969); Namrup-IV approved 2025"],
  ["<b>HURL</b> (JV)", "Gorakhpur, Barauni, Sindri", "NTPC, Coal India, IOCL + FCIL/HFCL"],
  ["<b>RFCL</b> (JV)", "Ramagundam, Telangana", "NFL, EIL, FCIL"],
  ["<b>TFL</b> (JV)", "Talcher, Odisha", "RCF, GAIL, Coal India, FCIL — coal gasification"])
+ h("Cooperatives and others")
+ table(["Body", "Fact"],
  ["<b>IFFCO</b> (Indian Farmers Fertiliser Cooperative)", "1967; world's largest fertilizer cooperative; nano urea; MD <b>K.J. Patel</b> (July 2025), chairman Dileep Sanghani"],
  ["<b>KRIBHCO</b> (Krishak Bharati Cooperative)", "1980; Hazira (Surat); MD S.S. Yadav (Sept 2025)"],
  ["Indian Potash Ltd (IPL)", "Main importer of potash"],
  ["<b>FAI</b> (Fertiliser Association of India)", "1955, New Delhi — industry body"],
  ["Private players", "Coromandel International, Chambal Fertilisers, Deepak Fertilisers, GSFC (Gujarat state), Paradeep Phosphates, Zuari"])
+ trap("The Fertilizer Minister is <b>J.P. Nadda</b>, not Mansukh Mandaviya (who held it until June 2024). IFFCO is a <b>cooperative</b>, not a PSU. "
       "FACT (Kerala) is the oldest large fertilizer company; Sindri (1951) was the first <b>public-sector</b> fertilizer plant.")
+ key("Minister J.P. Nadda, MoS Anupriya Patel; PSUs: RCF, NFL, FACT, MFL, BVFCL (+ JVs HURL, RFCL, TFL); IFFCO 1967 (MD K.J. Patel), KRIBHCO 1980; FAI 1955.",
      "Most likely to be asked")
)),
]
