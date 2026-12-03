"""Part 1 (continued) — Budget 2026-27, schemes, PM-KISAN / PMFBY / e-NAM, latest MSPs, and the refresh checklist.

Researched 1 Dec 2026 from PIB releases and backgrounders (Kharif MSP 13 May 2026, PM-KISAN continuation 31 Jul 2026,
e-NAM 13 Apr 2026, PMFBY 29 Aug 2026, VB-G RAM G), PRS budget analysis, newsonair / DD News (Rabi MSP 30 Sep 2026).
Figures that sources disagreed on are given as 'about'.
"""
from h import S, plain, key, trap, note, h, p, ul, table

SECTIONS = [

S("ca-budget", "Union Budget 2026-27", (
plain("The Budget for 2026-27 was presented on <b>1 February 2026</b> by Finance Minister <b>Nirmala Sitharaman</b> — her 9th Budget in a row. "
      "Exams ask the headline numbers, the agriculture allocation and the names of new schemes. The concepts (deficits, Articles) are in [[x-budget]].")
+ h("Headline numbers")
+ table(["Item", "Figure"],
  ["Total spending", "<b>₹53.47 lakh crore</b> (+7.7%)"],
  ["Fiscal deficit", "<b>4.3% of GDP</b> (2025-26 revised: 4.4%); revenue deficit 1.5%"],
  ["Capital expenditure", "<b>₹12.2 lakh crore</b> (3.1% of GDP); effective capex ₹17.1 lakh crore"],
  ["Centre's debt", "55.6% of GDP; target about <b>50% by March 2031</b> (debt is now the fiscal anchor)"],
  ["Three 'Kartavya' (duties)", "Sustain growth; fulfil aspirations; inclusive access — 'Sabka Saath, Sabka Vikas'"],
  ["16th Finance Commission", "Accepted: states' share of central taxes stays <b>41%</b> (2026–31)"],
  ["Income tax", "No rate change; the new <b>Income-tax Act, 2025</b> came into force on 1 April 2026"])
+ h("Agriculture in the Budget")
+ table(["Item", "Allocation 2026-27"],
  ["Ministry of Agriculture and Farmers Welfare", "<b>₹1,40,529 crore</b> (+5.4%)"],
  ["DARE / <b>ICAR</b>", "₹9,967 crore (about 3% <b>less</b> than 2025-26)"],
  ["<b>PM-KISAN</b>", "<b>₹63,500 crore</b> — the biggest scheme, about 45% of the ministry's budget"],
  ["Modified Interest Subvention Scheme (KCC loans)", "₹22,600 crore"],
  ["<b>PMFBY</b> (crop insurance)", "₹12,200 crore — lowest since 2019-20"],
  ["Krishonnati Yojana", "₹11,200 crore (+65%)"],
  ["RKVY", "₹8,550 crore"], ["PM-AASHA (MSP support)", "₹7,200 crore"],
  ["National Mission on Natural Farming", "₹750 crore"])
+ h("New things announced for farmers and villages")
+ table(["Announcement", "What it is"],
  ["<b>Bharat-VISTAAR</b>", "Multilingual <b>AI advisory</b> for farmers combining AgriStack data and ICAR advice; launched 17 Feb 2026 in Jaipur; voice assistant 'Bharati', helpline <b>155261</b>"],
  ["High-value agriculture", "Coconut, sandalwood, cocoa, cashew (coasts); agar (North-East); almonds, walnuts, pine nuts (hills)"],
  ["Coconut Promotion Scheme", "Replace old, unproductive coconut trees"],
  ["Cashew and cocoa programme", "Make Indian cashew and cocoa premium global brands by 2030"],
  ["Fisheries", "Develop 500 reservoirs and Amrit Sarovars; Fish FPOs on the coasts"],
  ["Animal husbandry", "Livestock FPOs; subsidy for private veterinary colleges and hospitals (20,000+ more vets)"],
  ["<b>SHE-Marts</b>", "Self-Help Entrepreneur Marts — shops owned by women's SHGs (next step after Lakhpati Didi)"],
  ["Mahatma Gandhi Gram Swaraj initiative", "Khadi and handloom"])
+ h("Other big Budget announcements")
+ ul("<b>Biopharma SHAKTI</b> — ₹10,000 crore over 5 years.", "<b>India Semiconductor Mission 2.0</b>; Electronics Component Manufacturing Scheme raised to ₹40,000 crore.",
     "<b>Rare Earth Corridors</b> in Odisha, Kerala, Andhra Pradesh and Tamil Nadu.", "SME Growth Fund ₹10,000 crore; Container Manufacturing Scheme ₹10,000 crore.",
     "Carbon capture (CCUS) ₹20,000 crore over 5 years.", "Seven high-speed rail corridors; 20 new national waterways; Surat–Dankuni freight corridor.",
     "Three new All India Institutes of Ayurveda; a girls' hostel in every district; Khelo India Mission.")
+ trap("ICAR's budget was <b>cut</b> slightly (about 3%) even though the agriculture ministry's total went up. PMFBY's allocation is the <b>lowest since 2019-20</b>. "
       "Fiscal deficit target is <b>4.3%</b>, not 4.4% (that was 2025-26).")
+ key("Budget 1 Feb 2026, 9th by Sitharaman; fiscal deficit 4.3%; capex ₹12.2 lakh crore; agriculture ministry ₹1.41 lakh crore; PM-KISAN ₹63,500 crore; "
      "Bharat-VISTAAR = AI advisory for farmers; SHE-Marts; Biopharma SHAKTI; debt anchor 50% by 2031. The next Budget is due 1 Feb 2027.",
      "Most likely to be asked")
)),

S("ca-schemes", "Other Schemes and Missions in the News", (
plain("These schemes were launched, changed or reviewed in 2025–26. For each, learn the <b>year, outlay and target</b>.")
+ h("Agriculture")
+ table(["Scheme", "Launched", "Key facts"],
  ["<b>PM Dhan-Dhaanya Krishi Yojana</b>", "Launched 11 Oct 2025", "₹24,000 crore a year for 6 years; <b>100 low-performing farm districts</b>; joins up 36 schemes of 11 ministries"],
  ["<b>Mission for Aatmanirbharta in Pulses</b>", "Cabinet 1 Oct 2025", "₹11,440 crore, 2025-26 to 2030-31; target 350 lakh tonnes; 100% procurement of <b>tur, urad, masoor</b>"],
  ["National Mission on Edible Oils – Oilseeds", "Cabinet 3 Oct 2024", "₹10,103 crore, 2024-25 to 2030-31; cut edible-oil imports"],
  ["<b>National Mission on Natural Farming</b>", "Cabinet 25 Nov 2024", "₹2,481 crore; target 7.5 lakh ha and 1 crore farmers — by June 2026 it covered 18.9 lakh ha; 'Krishi Sakhis' train farmers"],
  ["<b>Digital Agriculture Mission / AgriStack</b>", "Cabinet 2 Sept 2024", "Digital <b>Farmer ID</b> for every farmer — <b>11 crore Farmer IDs</b> reached on 23 Oct 2026 (target date 31 Mar 2027)"],
  ["10,000 FPOs scheme", "2020", "Target of 10,000 Farmer Producer Organisations achieved"],
  ["Kisan Credit Card (KCC)", "1998", "Budget 2025 raised the interest-subvention loan limit from ₹3 lakh to <b>₹5 lakh</b>; interest 7%, 4% with prompt repayment"],
  ["Clean Plant Programme", "Cabinet Aug 2024", "₹1,766 crore; virus-free planting material for fruit crops"],
  ["<b>Khet Bachaao Abhiyaan 2026</b>", "2026", "ICAR farmer outreach campaign; kharif phase June 2026 (launched at Raisen, MP), rabi phase 22 Oct – 30 Nov 2026 (Karnal)"])
+ h("Rural employment — the big change of 2026")
+ table(["Fact", "Answer"],
  ["New law", "<b>VB-G RAM G Act, 2025</b> — Viksit Bharat – Guarantee for Rozgar and Ajeevika Mission (Gramin)"],
  ["In force", "<b>1 July 2026</b>; <b>MGNREGA (2005) was repealed</b> on that day"],
  ["Guarantee", "<b>125 days</b> of work a year for a rural household (MGNREGA gave 100)"],
  ["Wages", "Paid weekly, or at most within 15 days"],
  ["Farm season pause", "States may pause public works for up to 60 days in sowing and harvest seasons, so farm labour is available"],
  ["Budget 2026-27", "About ₹95,692 crore from the Centre"])
+ h("Other Cabinet decisions (2026)")
+ table(["Scheme", "Decision"],
  ["PM-KISAN continued", "For 2026-27 to 2030-31, ₹3.15 lakh crore (31 July 2026)"],
  ["PM Surya Sarovar Yojana", "5,000 MW of <b>floating solar</b> on reservoirs, ₹5,070 crore"],
  ["Samudra Manthan", "National offshore oil and gas exploration scheme, ₹84,084 crore"],
  ["PM-DHARA", "₹1.86 lakh crore for state power transmission to carry renewable energy (30 Sept 2026)"])
+ h("Farm output records (2025-26)")
+ table(["Item", "Figure"],
  ["Foodgrains, final estimate (Nov 2026)", "<b>378.54 million tonnes</b> — record (2024-25: 357.73 MT)"],
  ["Rice / wheat", "155.15 MT / 122.06 MT — both records"],
  ["Pulses / oilseeds", "27.24 MT / 43.26 MT (oilseeds a record)"],
  ["Horticulture, 3rd advance estimate (17 Nov 2026)", "<b>386.92 MT</b> — record, larger than foodgrains"])
+ trap("MGNREGA is <b>no longer</b> the rural jobs law — VB-G RAM G replaced it on 1 July 2026, with <b>125</b> days, not 100. "
       "PM Dhan-Dhaanya covers <b>100 districts</b> (low productivity), not 100 blocks.")
+ key("VB-G RAM G: 125 days, from 1 July 2026, MGNREGA repealed; PM Dhan-Dhaanya: 100 districts, ₹24,000 crore a year; Pulses Mission ₹11,440 crore; "
      "11 crore Farmer IDs (AgriStack); foodgrains 2025-26 = 378.54 MT, horticulture 386.92 MT (both records).",
      "Most likely to be asked")
)),

S("ca-farm", "PM-KISAN, PMFBY and e-NAM", (
plain("These three schemes are circled on the slide because they are asked almost every year. PM-KISAN gives <b>cash</b>, PMFBY gives "
      "<b>insurance</b>, and e-NAM gives an <b>online market</b>.",
      analogy="Think of a farmer's year: PM-KISAN puts money in the pocket before sowing, PMFBY protects the crop while it grows, "
              "and e-NAM helps sell it at a fair price after harvest.")
+ h("PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)")
+ table(["Fact", "Answer"],
  ["Launched", "<b>24 February 2019</b> at <b>Gorakhpur</b> (UP); effective from 1 Dec 2018"],
  ["Type", "<b>Central Sector Scheme</b> (100% funded by the Centre), Ministry of Agriculture and Farmers Welfare"],
  ["Benefit", "<b>₹6,000 a year</b> in <b>3 instalments of ₹2,000</b>, paid straight into bank accounts (DBT)"],
  ["Who gets it", "All landholding farmer families (husband, wife and minor children)"],
  ["Not eligible", "Institutional landholders; present or past holders of constitutional posts, ministers, MPs, MLAs, mayors; government employees (except Group D/MTS); "
   "pensioners getting ₹10,000+ a month; <b>income-tax payers</b>; doctors, engineers, lawyers, CAs, architects"],
  ["Must do", "Aadhaar-based <b>e-KYC</b>"],
  ["Latest instalment", "<b>24th</b> — <b>30 Oct 2026</b>, from <b>Bhildi, Banaskantha (Gujarat)</b>, about ₹18,680 crore to 9.34 crore farmer families"],
  ["Earlier 2026 instalments", "22nd — 13 March 2026, Guwahati; 23rd — 20 June 2026, Tarakeswar (Hooghly, West Bengal)"],
  ["Paid so far", "More than ₹4.47 lakh crore in 23 instalments (by July 2026); about 1 in 4 beneficiaries is a woman"],
  ["Continued", "Cabinet approved it for <b>2026-27 to 2030-31</b> (₹3.15 lakh crore)"],
  ["Pension partner scheme", "<b>PM Kisan Maandhan Yojana</b> (12 Sept 2019, Ranchi): small and marginal farmers aged 18–40 pay ₹55–200 a month; "
   "<b>₹3,000 a month pension at 60</b>; LIC manages the fund"])
+ h("PMFBY (Pradhan Mantri Fasal Bima Yojana)")
+ table(["Fact", "Answer"],
  ["Launched", "Approved <b>18 Feb 2016</b>; from <b>kharif 2016</b>. Replaced NAIS and MNAIS"],
  ["Farmer's premium", "<b>Kharif 2%</b>, <b>rabi 1.5%</b>, commercial and horticultural crops <b>5%</b> of the sum insured — the rest is paid by government"],
  ["Government share of premium", "Centre : State = <b>50 : 50</b>; <b>90 : 10</b> for North-Eastern and Himalayan states"],
  ["Voluntary", "Optional for all farmers since <b>kharif 2020</b> (earlier compulsory for loanee farmers)"],
  ["Risks covered", "Prevented sowing, standing crop (drought, flood, pests, disease), post-harvest losses (14 days in the field), localised calamities (hailstorm, landslide, inundation, cloudburst, natural fire)"],
  ["<b>New from kharif 2026</b>", "Crop loss from <b>wild animal attack</b> added as the 5th localised-risk cover (report within 72 hours with a geotagged photo); <b>paddy inundation</b> brought back"],
  ["Extended", "PMFBY and RWBCIS extended to 2025-26 with ₹69,515.71 crore (Cabinet, 1 Jan 2025), plus a <b>Fund for Innovation and Technology (FIAT)</b> of ₹824.77 crore"],
  ["Scale", "2024-25 a record: 4 crore+ farmers; since 2016, over ₹2 lakh crore of claims paid"],
  ["States back in", "West Bengal (kharif 2026), Bihar (rabi 2026-27), Jharkhand (kharif 2024), Andhra Pradesh (kharif 2022)"],
  ["Sister scheme", "<b>RWBCIS</b> — Restructured Weather Based Crop Insurance Scheme (pays on weather data, not on yield)"])
+ table(["Tech tool", "What it does"],
  ["<b>YES-TECH</b>", "Yield Estimation System based on Technology — satellites estimate yield (30%, rising to 50% weight)"],
  ["<b>WINDS</b>", "Weather Information Network and Data System — automatic weather stations and rain gauges"],
  ["<b>CROPIC</b>", "Collects geotagged photos of crops through the season"],
  ["<b>DigiClaim</b>", "Pays claims digitally (since kharif 2022)"],
  ["<b>AIDE</b> app", "Enrols farmers at their door"],
  ["Krishi Rakshak Portal and helpline <b>14447</b>", "Complaints and help (Jan 2024)"],
  ["NCIP", "National Crop Insurance Portal"])
+ h("e-NAM (National Agriculture Market)")
+ table(["Fact", "Answer"],
  ["Launched", "<b>14 April 2016</b> (Ambedkar Jayanti), with 21 mandis in 8 states"],
  ["Run by", "<b>SFAC</b> — Small Farmers' Agribusiness Consortium, under the Agriculture Ministry"],
  ["What it is", "One online trading portal that links <b>APMC mandis</b> across states — 'One Nation, One Market'"],
  ["Mandis linked", "<b>1,656</b> mandis in 23 states and 4 UTs (2026)"],
  ["Users", "About <b>1.8 crore farmers</b>, 2.7 lakh traders, 4,700+ FPOs"],
  ["Commodities", "<b>247</b> tradable (9 added in Oct 2025, e.g., tea, ashwagandha roots, mustard oil, broken rice)"],
  ["Trade so far", "About ₹4.84 lakh crore (2016 – March 2026)"],
  ["<b>Platform of Platforms (PoP)</b>", "Launched <b>14 July 2022</b> — links e-NAM with other private and government trading platforms"],
  ["Support", "Up to ₹75 lakh per mandi for e-NAM equipment; works in 12 languages"])
+ trap("PM-KISAN is a <b>Central Sector</b> scheme (100% Centre), not a centrally sponsored one. PMFBY premium for <b>rabi is 1.5%</b>, kharif 2%, commercial 5%. "
       "e-NAM is run by <b>SFAC</b>, not NABARD. PMFBY became <b>voluntary</b> in 2020.")
+ key("PM-KISAN: 24 Feb 2019, Gorakhpur, ₹6,000 in 3 instalments, Central Sector; 24th instalment 30 Oct 2026 from Banaskantha (Gujarat). "
      "PMFBY: 2016, premium 2% / 1.5% / 5%, Centre–State 50:50 (90:10 NE), wild-animal damage covered from kharif 2026. "
      "e-NAM: 14 April 2016, SFAC, 1,656 mandis, 247 commodities, Platform of Platforms 2022.",
      "Most likely to be asked")
)),

S("ca-msp", "Latest MSPs (Kharif 2026-27, Rabi 2027-28)", (
plain("The rules of MSP (CACP, 22 crops, 1.5 × A2+FL) are in [[x-msp]]. This section has the <b>latest prices</b>. Exams ask: the MSP of "
      "<b>paddy and wheat</b>, which crop got the <b>biggest increase</b>, and which got the <b>highest margin</b> over cost.")
+ h("Kharif Marketing Season 2026-27 (approved by CCEA, 13 May 2026) — ₹ per quintal")
+ table(["Crop", "MSP 2026-27", "Previous", "Increase"],
  ["<b>Paddy (common)</b>", "<b>2,441</b>", "2,369", "+72"], ["Paddy (Grade A)", "2,461", "2,389", "+72"],
  ["Jowar (hybrid)", "4,023", "3,699", "+324"], ["Bajra", "2,900", "2,775", "+125"],
  ["Ragi", "5,205", "4,886", "+319"], ["Maize", "2,410", "2,400", "+10"],
  ["Tur (arhar)", "8,450", "8,000", "+450"], ["Moong", "8,780", "8,768", "+12"],
  ["Urad", "8,200", "7,800", "+400"], ["Groundnut", "7,517", "7,263", "+254"],
  ["<b>Sunflower seed</b>", "8,343", "7,721", "<b>+622 (biggest)</b>"], ["Soybean (yellow)", "5,708", "5,328", "+380"],
  ["Sesamum", "<b>10,346</b> (highest MSP)", "9,846", "+500"], ["Nigerseed", "10,052", "9,537", "+515"],
  ["Cotton (medium staple)", "8,267", "7,710", "+557"], ["Cotton (long staple)", "8,667", "8,110", "+557"])
+ p("Highest margin over cost: <b>moong (61%)</b>, then bajra and maize (56%), tur (54%), urad (51%); all others 50%.")
+ h("Rabi Marketing Season 2027-28 (approved by CCEA, 30 Sept 2026) — ₹ per quintal")
+ table(["Crop", "MSP 2027-28", "Previous", "Increase"],
  ["<b>Wheat</b>", "<b>2,610</b>", "2,585", "+25"], ["Barley", "2,286", "2,150", "+136"],
  ["Gram", "5,958", "5,875", "+83"], ["Lentil (masur)", "7,390", "7,000", "+390"],
  ["Rapeseed-mustard", "6,613", "6,200", "+413"], ["<b>Safflower</b>", "7,215", "6,540", "<b>+675 (biggest)</b>"])
+ p("Wheat has the highest margin over cost among rabi crops (about 106%; cost ₹1,264 per quintal).")
+ h("Other support prices")
+ table(["Crop", "Price", "Note"],
  ["<b>Sugarcane — FRP 2026-27</b>", "<b>₹365</b> per quintal (+₹10)", "At 10.25% sugar recovery; approved 5 May 2026; from 1 Oct 2026"],
  ["Copra 2026 season", "Milling ₹12,027; ball ₹12,500 per quintal", "Bought by NAFED and NCCF"],
  ["Raw jute 2026-27", "₹5,925 per quintal (+₹275)", "Bought by the Jute Corporation of India"])
+ trap("Wheat ₹2,610 is for <b>rabi marketing season 2027-28</b> (the crop sown in late 2026 and sold in 2027). Paddy ₹2,441 is for <b>kharif 2026-27</b>. "
       "Sugarcane gets an <b>FRP of ₹365</b>, not an MSP. Biggest rise: sunflower (kharif), safflower (rabi).")
+ key("Paddy ₹2,441 (KMS 2026-27); wheat ₹2,610 (RMS 2027-28); sugarcane FRP ₹365 (2026-27); biggest increase — sunflower +₹622, safflower +₹675; "
      "highest margin — moong 61% (kharif), wheat (rabi); highest MSP — sesamum ₹10,346.",
      "Most likely to be asked")
)),
]

REFRESH = [

S("ca-refresh", "Refresh Before the Exam (January 2027 Checklist)", (
plain("These notes are dated <b>1 December 2026</b>. Some events happen between now and the exam. Spend one hour in the last week "
      "checking these and writing the answers in the margin.")
+ table(["Check", "Why"],
  ["World Chess Championship result (Gukesh vs Sindarov, Geneva)", "Ends mid-December 2026"],
  ["G20 Summit, Miami (14–15 Dec 2026) — outcome and the 2027 president", "Summits are asked"],
  ["RBI policy, 2–4 Dec 2026 — repo rate", "Repo is 5.50% now; it may change"],
  ["Next UN Secretary-General", "Guterres's term ends 31 Dec 2026"],
  ["Next Chief Justice of India", "Justice Surya Kant retires 9 Feb 2027"],
  ["Padma awards 2027 (25 Jan) and Republic Day 2027 chief guest", "Always asked"],
  ["PM-KISAN 25th instalment", "Usually Feb–March"],
  ["Copra MSP for the 2027 season", "Approved around December"],
  ["Budget 2027-28 (1 Feb 2027)", "Only if the exam is after it"],
  ["CPI for Nov and Dec 2026; Q3 GDP (end of Feb)", "Numbers in [[x-numbers]]"],
  ["ASEAN and BRICS chairs for 2027, COP32 dates (Ethiopia)", "Summit questions"])
+ note("Good monthly sources: PIB 'Year End Review 2026' of the Agriculture Ministry (comes out in December — read it), "
       "and any monthly current-affairs PDF for December 2026 and January 2027.")
)),
]
