"""Current affairs — March and April 2026, in detail.

Researched 3 Dec 2026. Sources: PIB releases (via the Cavalier PIB monthly compendium, April 2026), newsonair, DAE, RBI,
NITI Aayog order of 24 Apr 2026, ECI schedule (newsonair), Abel Prize and Templeton Prize official sites, Al Jazeera / Reuters
reports (Nepal, Myanmar, Hungary, Hormuz), and monthly compilations (Adda247 'Hindu Review' March 2026, Drishti 'Saraansh'
March and April 2026, Oswaal March and April 2026, Officers' Pulse April 2026) used as leads and cross-checked.
Items that only one compilation carried and that could not be checked were left out.
Consistent with asrb_gk/current.py, asrb_gk/schemes.py, rcf_ga/fert.py and rcf_ga/tech.py.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

# ───────────────────────────────────────────── MARCH 2026 ─────────────────────────────────────────────

MAR_SECTIONS = [

S("c-mar-national", "March 2026 — National", (
plain("March 2026 was shaped by the <b>West Asia war</b> (US–Israel strikes on Iran from 28 February and the closure of the "
      "<b>Strait of Hormuz</b>), which hit India's gas, LPG and fertiliser supplies. At home, the Election Commission announced "
      "<b>Assembly polls in four states and one UT</b>, the Cabinet cleared big schemes (<b>BHAVYA</b> industrial parks, a revamped "
      "<b>UDAN</b>), and the Supreme Court gave key rulings on <b>passive euthanasia</b> and <b>SC status after conversion</b>.")

+ h("Assembly elections announced — 4 states and 1 UT (15 March)")
+ p("On <b>15 March 2026</b> the Election Commission of India (ECI), headed by Chief Election Commissioner <b>Gyanesh Kumar</b>, "
    "announced polls for <b>Assam, Kerala, Tamil Nadu, West Bengal and Puducherry</b> — <b>824 seats</b> in all, about "
    "<b>17.4 crore voters</b> and 2.19 lakh polling stations. The Model Code of Conduct (MCC) came into force at once. "
    "Counting for all five was fixed for <b>4 May 2026</b>.")
+ table(["State / UT", "Seats", "Polling", "Note"],
  ["Assam", "126", "9 April (one phase)", "Term was to end 20 May"],
  ["Kerala", "140", "9 April (one phase)", "Term was to end 23 May"],
  ["Puducherry (UT)", "30", "9 April (one phase)", "UT with a legislature"],
  ["Tamil Nadu", "234", "23 April (one phase)", "Term was to end 10 May"],
  ["West Bengal", "294", "23 and 29 April (two phases)", "Only state with more than one phase"])
+ ul("The ECI is a constitutional body under <b>Article 324</b>; the Model Code of Conduct has no law behind it — it rests on consensus among parties.",
     "Results (4 May): BJP's Suvendu Adhikari became West Bengal's first BJP CM; TVK's C. Joseph Vijay became Tamil Nadu CM; "
     "V.D. Satheesan (UDF) became Kerala CM — see the May notes.")

+ h("West Asia war — India's response")
+ p("The US and Israel began strikes on Iran on <b>28 February 2026</b>; Iran's Supreme Leader <b>Ali Khamenei</b> was killed and Iran "
    "effectively shut the <b>Strait of Hormuz</b> in early March. India gets most of its LNG, much of its LPG and a large part of its crude "
    "through Hormuz. The Prime Minister set up <b>seven Empowered Groups</b> of officials to handle the energy, trade and supply impact. "
    "Exporters hit by the conflict got the <b>RELIEF</b> scheme (Resilience and Logistics Intervention for Export Facilitation, "
    "₹497 crore, DGFT). India <b>chose not to join</b> the IEA-led release of oil from strategic reserves (India is an IEA associate, not a member).")
+ ul("Strait of Hormuz: links the Persian Gulf to the Gulf of Oman and the Arabian Sea; Iran on the north, Oman (Musandam) on the south; about a fifth of world oil and LNG trade passes through it.",
     "India's Strategic Petroleum Reserves (ISPRL): Visakhapatnam, Mangaluru and Padur — 5.33 million tonnes.")

+ h("Cabinet decisions")
+ table(["Decision", "Detail"],
  ["<b>BHAVYA</b> scheme (18 March)", "<b>₹33,660 crore</b> to build <b>100 plug-and-play industrial parks</b> across India"],
  ["Revamped (modified) <b>UDAN</b> (25 March)", "Regional air-connectivity scheme renewed with <b>₹28,840 crore</b>, aiming at about 120 new destinations (UDAN began 2016, Ministry of Civil Aviation)"],
  ["<b>Jal Jeevan Mission</b>", "Extended up to <b>December 2028</b>; states sign reform-linked MoUs under 'JJM 2.0' (Meghalaya was the 12th, 27 March)"],
  ["IVFRT scheme", "Immigration, Visa, Foreigners Registration and Tracking continued for 2026–31"],
  ["Madurai airport", "Declared an <b>international airport</b>"],
  ["Small Hydro Power scheme", "₹2,584.60 crore for 2026-27 to 2030-31, to add 1,500 MW"],
  ["Cotton MSP operations", "₹1,718.56 crore to the Cotton Corporation of India for MSP buying of the 2023-24 crop"],
  ["NH-927 (UP)", "₹6,969 crore, Barabanki–Bahraich highway"])

+ h("Supreme Court rulings")
+ ul("<b>Harish Rana case</b> — the Court allowed withdrawal of life support for Harish Rana, in a vegetative state since a fall in 2013; "
     "the first time it applied its passive-euthanasia rules (Common Cause, 2018; simplified 2023) to an individual patient. "
     "Right to die with dignity flows from <b>Article 21</b>.",
     "<b>SC status and conversion</b> — a bench of Justices P.K. Mishra and Manmohan held that a person who converts to Christianity and "
     "practises it <b>loses Scheduled Caste status</b> (and protection under the SC/ST Atrocities Act). Basis: Clause 3 of the "
     "<b>Constitution (Scheduled Castes) Order, 1950</b> — SC status only for Hindus, Sikhs (added 1956) and Buddhists (1990). "
     "SC lists are notified under <b>Article 341</b>.")

+ h("Parliament and states")
+ ul("<b>Transgender Persons (Protection of Rights) Amendment Bill, 2026</b> passed by Lok Sabha — it removes the right to "
     "<b>self-identify</b> gender (recognised in <b>NALSA v Union of India, 2014</b>) and requires certification by a district medical "
     "board. A Supreme Court-appointed panel (chair: Justice Asha Menon) asked the government to withdraw it.",
     "<b>Gujarat</b> Assembly passed a <b>Uniform Civil Code Bill, 2026</b> — the <b>second state after Uttarakhand</b> (Article 44 is the UCC directive).",
     "<b>Karnataka</b> Budget proposed a <b>social-media ban for children under 16</b>.",
     "Rajasthan renamed Mount Abu as <b>Aburaj</b>, Kaman as Kamvan and Jahazpur as Yagyapur; Tuticorin Airport renamed <b>Thoothukudi Airport</b>.",
     "<b>Sadhvi Niranjan Jyoti</b> took charge as Chairperson, <b>National Commission for Backward Classes</b> (constitutional body, Article 338B, 102nd Amendment 2018).",
     "A <b>National Dental Commission</b> was set up, replacing the Dental Council of India.")

+ h("PM's record and visits")
+ ul("On <b>22 March 2026</b> Narendra Modi became India's <b>longest-serving elected head of government</b> (as CM and PM together, "
     "8,931 days), passing Sikkim's <b>Pawan Kumar Chamling</b>.",
     "<b>8 March</b>: PM opened Delhi Metro's <b>first ring corridor</b> — the Pink Line (Majlis Park–Maujpur stretch) now forms a loop of about 71.6 km; foundation laid for Phase-V(A).",
     "<b>13–14 March</b>: PM in Assam and West Bengal — projects worth about ₹66,000 crore; land pattas for about 3.5 lakh tea-garden families; "
     "<b>PM-KISAN 22nd instalment</b> released from <b>Guwahati (13 March)</b>; 120 MW Lower Kopili hydro project; India's first fully automated bulk terminal at Haldia.",
     "<b>Noida International Airport (Jewar)</b>, UP — Phase I (about ₹11,200 crore, 12 million passengers a year) was set for inauguration on 28 March.")

+ h("Census 2027 preparations")
+ p("Home Minister Amit Shah unveiled the mascots <b>'Pragati'</b> and <b>'Vikas'</b> and four digital tools (made by <b>C-DAC</b>) for "
    "India's <b>first digital census</b>; sand artist <b>Sudarshan Pattnaik</b> was named brand ambassador. House-listing began on <b>1 April 2026</b>.")

+ h("In news — places and firsts")
+ table(["Item", "Detail"],
  ["<b>Kalinjar Fort hill</b> (Banda, UP)", "Declared a <b>National Geo-heritage Site</b> by the Geological Survey of India; shows the 'Eparchaean Unconformity' (about 2.5-billion-year-old Bundelkhand granite under about 1.2-billion-year-old Kaimur sandstone)"],
  ["Kolli Hills (Namakkal, TN)", "Tamil Nadu's first <b>Dark Sky Park</b>, at Ariyur Shola"],
  ["Soundala (Ahilyanagar, Maharashtra)", "Gram Sabha declared it a 'caste-free village'"],
  ["V.O. Chidambaranar Port (Thoothukudi)", "First Indian port to use a <b>Digital Twin</b> platform"],
  ["Kusunpur (Kendrapara, Odisha)", "Odisha's first 'smart village' under a CSIR initiative"],
  ["Indira Gandhi Memorial Tulip Garden, Srinagar", "Asia's largest; opened 16 March with about 18 lakh tulips"])
+ trap("Gujarat is the <b>second</b> state with a UCC Bill — <b>Uttarakhand</b> was first (2024; Goa has had a common civil code since Portuguese times). "
       "West Bengal voted in <b>two</b> phases; all others in one. Counting was on <b>4 May</b>, not in April.")
+ key("Poll schedule 15 Mar — Assam, Kerala, Puducherry 9 Apr; TN 23 Apr; WB 23 &amp; 29 Apr; counting 4 May; 824 seats; "
      "BHAVYA ₹33,660 cr, 100 industrial parks; revamped UDAN ₹28,840 cr; JJM to Dec 2028; Gujarat UCC Bill (2nd after Uttarakhand); "
      "Harish Rana — passive euthanasia allowed (Art. 21); convert to Christianity loses SC status (1950 Order); "
      "Modi longest-serving elected head of government (22 Mar, passed Chamling); PM-KISAN 22nd from Guwahati 13 Mar; "
      "Kalinjar = National Geo-heritage Site; Census mascots Pragati &amp; Vikas; seven Empowered Groups on West Asia.",
      "Most likely to be asked")
)),

S("c-mar-economy", "March 2026 — Economy, Banking and Business", (
plain("The war pushed up oil and gas prices and made forecasters cut India's 2026-27 growth outlook. The government kept the "
      "<b>4% inflation target</b> for another five years, the new <b>Income-tax Act, 2025</b> was readied for 1 April, and SEBI and the "
      "RBI made several rule changes.")

+ h("Inflation target retained for 2026–31")
+ p("The Centre, in consultation with the RBI, kept the <b>CPI inflation target at 4%</b> with a band of <b>2% to 6%</b> for "
    "<b>1 April 2026 – 31 March 2031</b> — the second renewal of the flexible inflation targeting (FIT) framework adopted in 2016. "
    "Legal basis: <b>Section 45ZA of the RBI Act, 1934</b>. The six-member Monetary Policy Committee (MPC) sets the repo rate to meet it.")

+ h("Data released in March")
+ table(["Indicator", "Figure", "Note"],
  ["CPI (retail) inflation, Feb 2026", "<b>3.21%</b> (Jan: 2.75%)", "New CPI series, <b>base year 2024</b>; food weight cut to about 36.75%"],
  ["WPI inflation, Feb 2026", "2.13%", "Fourth straight monthly rise"],
  ["Eight core industries, Feb 2026", "2.3%", "Steel and cement up; crude, gas, refinery output down"],
  ["Gross GST, Feb 2026", "About ₹1.83 lakh crore (+1%)", "—"],
  ["Forex reserves", "Record <b>$728.49 billion</b> (27 Feb)", "Gold and foreign-currency assets up"],
  ["GDP growth 2025-26", "<b>7.6%</b> (second advance estimate)", "New GDP series, <b>base year 2022-23</b> (old base 2011-12)"],
  ["EPF interest 2025-26", "<b>8.25%</b> retained", "239th CBT meeting, chaired by Mansukh Mandaviya"])

+ h("Growth forecasts cut after the war")
+ table(["Agency", "India growth forecast", "Detail"],
  ["OECD (interim outlook)", "<b>6.1%</b> for 2026-27", "Down 0.1 point; world growth 2.9% in 2026"],
  ["Fitch Ratings", "6.7% for 2026-27", "7.5% for 2025-26"],
  ["CRISIL", "7.1% for 2026-27", "Report 'Wading through Squally Waters'"],
  ["S&amp;P Global", "7.1% for 2026-27", "—"],
  ["Goldman Sachs", "5.9% for calendar 2026", "Down from 7%"])

+ h("RBI and banking")
+ ul("RBI's <b>622nd Central Board meeting</b> in <b>Patna</b> approved its 2026-27 budget and the medium-term strategy <b>'Utkarsh 2029'</b> (2026–29).",
     "New dividend rules: a bank's dividend payout is linked to its <b>CET1 capital ratio</b> (no dividend at CET1 of 8% or less), from 2027.",
     "RBI bought <b>₹1 lakh crore</b> of government bonds through <b>open market operations (OMO)</b> to ease year-end liquidity.",
     "RBI and the <b>Bank of Japan</b> amended their <b>$75 billion</b> bilateral swap arrangement.",
     "<b>Digital Payments Awareness Week</b> (9–13 March), campaign 'Thoda Dhyan Se'.",
     "<b>Bank of Baroda</b> raised <b>₹10,000 crore</b> through India's first green infrastructure bond issue of that size.",
     "<b>Keki Mistry</b> became interim Chairman of <b>HDFC Bank</b> after Atanu Chakraborty resigned.")

+ h("SEBI, markets and tax")
+ ul("Finance Ministry eased <b>minimum public shareholding</b> rules — large companies can list with <b>2.5%</b> public shareholding (was 5%), with longer time to reach 25%.",
     "SEBI's AI tool <b>'Sudarshan'</b> removed over 1.2 lakh misleading 'finfluencer' posts; SEBI started a 'Verified App' label; allowed age-based <b>Life Cycle Funds</b>.",
     "Finance Minister <b>Nirmala Sitharaman</b> launched <b>PRARAMBH 2026</b>, an outreach for the move to the <b>Income-tax Act, 2025</b> (in force 1 April 2026).",
     "CBIC's <b>Eligible Manufacturer Importers</b> scheme (1 April 2026 – 31 March 2028): clear goods first, pay customs duty monthly.",
     "<b>Credit Guarantee Scheme for Microfinance Institutions 2.0</b> (from 20 March).")

+ h("Reports and rankings")
+ table(["Report", "Publisher", "India / headline"],
  ["<b>Fiscal Health Index 2026</b> (2nd edition, 11 March)", "<b>NITI Aayog</b>", "<b>Odisha 1st</b> (score 73.1), then Goa, Jharkhand"],
  ["Hurun Global Rich List 2026", "Hurun", "India <b>308</b> billionaires (3rd after US and China); Mukesh Ambani richest in Asia; Elon Musk world's richest"],
  ["Forbes World's Billionaires 2026", "Forbes", "Record <b>3,428</b> billionaires"],
  ["Brand Finance Banking 500", "Brand Finance", "ICBC (China) most valuable bank; SBI and HDFC Bank listed"])

+ h("Trade and business")
+ ul("India's goods and services exports for April–February 2025-26: <b>$790.86 billion</b> (+5.79%). China became India's <b>third-largest export market</b> in February.",
     "Trump announced a <b>$300 billion</b> 'America First Refining' refinery at Brownsville, Texas, backed by <b>Reliance Industries</b> — the first big new US refinery in about 50 years.",
     "<b>NMDC</b> (Navratna, Ministry of Steel) became the first Indian miner to produce <b>50 million tonnes</b> of iron ore in a year (2025-26).",
     "Tata Steel approved merging <b>Neelachal Ispat Nigam Ltd</b> into itself.",
     "Competition Commission of India cleared Japan's <b>MUFG</b> investing about ₹39,618 crore in <b>Shriram Finance</b>.",
     "<b>JICA</b> signed four ODA loans worth about ₹16,420 crore (Bengaluru Metro Phase 3, Mumbai Metro Line 11, Maharashtra healthcare, Punjab horticulture).",
     "<b>World Bank</b>: about $300 million for Uttar Pradesh's <b>Clean Air</b> programme.")
+ trap("New base years: <b>GDP 2022-23</b>, <b>CPI 2024</b> (WPI still 2011-12). The inflation target is <b>4% ± 2</b>, renewed to <b>March 2031</b>, "
       "under <b>Section 45ZA</b> of the RBI Act. The Fiscal Health Index is by <b>NITI Aayog</b>, not the RBI.")
+ key("Inflation target 4% (2–6%) kept for 2026–31, Sec 45ZA; CPI Feb 3.21% (base 2024); GDP 2025-26 7.6% (base 2022-23); "
      "forex record $728.49 bn; EPF 8.25%; OECD 6.1% for FY27; Fiscal Health Index — Odisha 1st (NITI); India 308 billionaires (Hurun, 3rd); "
      "RBI board in Patna, 'Utkarsh 2029'; PRARAMBH 2026 for the Income-tax Act 2025; minimum listing float 2.5%; RELIEF scheme ₹497 cr for exporters.",
      "Most likely to be asked")
)),

S("c-mar-intl", "March 2026 — International", (
plain("The <b>US–Israel war on Iran</b> dominated the month: a new Supreme Leader, a shut <b>Strait of Hormuz</b> and attacks on Gulf "
      "energy sites. In the neighbourhood, <b>Nepal</b> elected a new party in a landslide and <b>Balen Shah</b> became its youngest PM. "
      "India hosted the <b>Raisina Dialogue</b> with Finland's President as chief guest.")

+ h("The Iran war and the Strait of Hormuz")
+ ul("<b>28 Feb</b>: US–Israel strikes on Iran begin; Supreme Leader <b>Ali Khamenei</b> is killed. <b>1 March</b>: Ayatollah <b>Alireza Arafi</b> named interim leader.",
     "Early March: Iran's <b>Assembly of Experts</b> chose <b>Mojtaba Khamenei</b> (56, son of Ali Khamenei) as the <b>third Supreme Leader</b> of the Islamic Republic (after Khomeini and Ali Khamenei).",
     "Iran effectively closed the <b>Strait of Hormuz</b> (from about 2 March); shipping nearly stopped and LNG prices jumped over 50%.",
     "<b>18–19 March</b>: after Israel hit Iran's <b>South Pars</b> gas field, Iran struck Qatar's <b>Ras Laffan</b> LNG complex, damaging 2 of its 14 trains (about 17% of Qatar's capacity).",
     "A US submarine sank the Iranian frigate <b>IRIS Dena</b> off Sri Lanka as it returned from India's <b>International Fleet Review and MILAN 2026</b> (Visakhapatnam), carrying the war into the Indian Ocean.",
     "Impact on India: LNG supplies from Qatar cut; urea plants ran at about half capacity and fertiliser output fell about 25% in March; India turned to the US and others for LPG.")

+ h("Nepal — landslide for RSP; Balen Shah PM (27 March)")
+ p("Nepal's first election after the 2025 <b>'Gen Z' protests</b> was held on <b>5 March 2026</b>. The <b>Rastriya Swatantra Party (RSP)</b> won "
    "<b>182 of 275</b> seats — the biggest majority in over six decades; Nepali Congress got 38 and CPN-UML 25. Former Kathmandu mayor and rapper "
    "<b>Balendra (Balen) Shah</b>, 35, beat four-time PM <b>K.P. Sharma Oli</b> in <b>Jhapa-5</b> and was sworn in as Nepal's <b>youngest PM on 27 March</b>, "
    "replacing interim PM <b>Sushila Karki</b>. Bhumika Shrestha became Nepal's first transgender woman MP.")
+ ul("Nepal's House of Representatives: 275 seats (165 first-past-the-post + 110 proportional); majority 138.")

+ h("11th Raisina Dialogue and Finland's state visit")
+ p("The <b>11th Raisina Dialogue</b> (MEA and Observer Research Foundation) was held in <b>New Delhi, 5–7 March 2026</b>, theme "
    "<b>'Saṁskāra — Assertion, Accommodation, Advancement'</b>; PM Modi inaugurated it. <b>Chief guest: Finland's President Alexander Stubb</b>, "
    "on a state visit (4–7 March). India and Finland raised ties to a <b>Strategic Partnership in Digitalisation and Sustainability</b> "
    "(6G, AI, quantum, green hydrogen, migration) and aim to double trade by 2030; Finland backed India's permanent UNSC seat.")

+ h("Other visits and agreements")
+ table(["Partner", "What happened"],
  ["<b>Canada</b>", "PM <b>Mark Carney</b>'s visit: roadmap to reset ties; <b>uranium supply</b> and critical-minerals pacts (2 March)"],
  ["Indonesia", "India to help restore the <b>Prambanan</b> temple complex (9th-century Hindu temple, Yogyakarta)"],
  ["Bhutan", "Postal-cooperation MoU (Thimphu)"],
  ["Malawi", "1,000 tonnes of rice as drought aid (El Niño)"],
  ["Uzbekistan", "Indo-CIS pharma-nutraceutical corridor"],
  ["Philippines / Maldives", "Talks started on a preferential trade agreement / free trade agreement"],
  ["Romania", "Ratified the <b>International Solar Alliance</b> framework agreement"])

+ h("Leaders and elections abroad")
+ table(["Country", "Leader / event"],
  ["Chile", "<b>José Antonio Kast</b> (Republican Party) sworn in as President, 11 March"],
  ["Thailand", "<b>Anutin Charnvirakul</b> re-elected Prime Minister"],
  ["Iran", "<b>Mojtaba Khamenei</b> — third Supreme Leader"],
  ["Nepal", "<b>Balen Shah</b> — PM, 27 March"])

+ h("Global bodies and reports")
+ ul("<b>WTO 14th Ministerial Conference (MC14)</b>: <b>Yaoundé, Cameroon</b>, 26–29 March 2026 (166 members). India opposed bringing the plurilateral "
     "Investment Facilitation for Development (IFD) agreement into the WTO rulebook.",
     "<b>World Happiness Report 2026</b> (20 March): <b>Finland 1st for the 9th year</b>; India <b>116th of 147</b>.",
     "<b>Global Terrorism Index 2026</b> (Institute for Economics and Peace, Sydney): <b>Pakistan</b> most affected; India <b>13th</b>.",
     "<b>SIPRI</b> arms-transfer report: India the world's <b>2nd-largest arms importer</b> in 2021–25 (8.2%), after Ukraine; Russia, France, US main suppliers.",
     "WTO trade outlook: world goods trade growth to slow to 1.9% in 2026.",
     "<b>Argentina</b> formally left the WHO (the US left in January 2026). WHO certified <b>Denmark</b> as the first EU country to end mother-to-child HIV and syphilis transmission; <b>Chile</b> the first in the Americas to eliminate leprosy.",
     "<b>Indonesia</b> began a social-media ban for under-16s (28 March); Brazil tightened rules for minors.")
+ trap("Mojtaba Khamenei is Iran's <b>third</b> Supreme Leader, not second. Balen Shah defeated <b>K.P. Sharma Oli</b> (not Prachanda) and replaced "
       "interim PM <b>Sushila Karki</b>. Raisina 2026's chief guest was <b>Finland's</b> President Stubb. MC14 was in <b>Cameroon</b> (MC13 was Abu Dhabi, 2024).")
+ key("War from 28 Feb; Ali Khamenei killed; Mojtaba Khamenei 3rd Supreme Leader; Hormuz shut early March; Ras Laffan (Qatar) hit 18–19 Mar; "
      "IRIS Dena sunk off Sri Lanka; Nepal poll 5 Mar — RSP 182/275; Balen Shah PM 27 Mar (youngest, beat Oli in Jhapa-5); "
      "Raisina 11th, 5–7 Mar, theme 'Saṁskāra', chief guest Alexander Stubb; India–Finland Strategic Partnership in Digitalisation and Sustainability; "
      "WTO MC14 Yaoundé 26–29 Mar; Happiness — Finland 1st, India 116th; GTI — India 13th; SIPRI — India 2nd-largest importer; Chile President Kast.",
      "Most likely to be asked")
)),

S("c-mar-scitech", "March 2026 — Science, Technology, Space and Defence", (
plain("Defence news was about <b>exercises with partners</b> (Seychelles, Japan, the US-led Sea Dragon) and new deals. In science, "
      "the <b>Abel</b> and <b>Turing</b> prizes were announced, ISRO tested its cryogenic engine, and NASA re-planned its Moon programme.")

+ h("Military exercises")
+ table(["Exercise", "With / where", "Detail"],
  ["<b>LAMITIYE-2026</b>", "India–<b>Seychelles</b>, Victoria (Seychelles), 9–20 March", "11th edition; first with all three Indian services (INS Trikand, IAF C-130)"],
  ["<b>Dharma Guardian</b>", "India–<b>Japan</b> (Ground Self-Defense Force), Chaubattia (Uttarakhand), ended 8 March", "7th edition; counter-terrorism"],
  ["<b>Sea Dragon 2026</b>", "US 7th Fleet-led, <b>Guam</b>", "Anti-submarine warfare with Japan, Australia, NZ, South Korea"],
  ["<b>Kakadu 2026</b>", "Australia (Darwin), over 19 nations", "INS Nilgiri took part"],
  ["<b>Vayushakti-26</b>", "IAF, <b>Pokhran</b> (Rajasthan)", "Fire-power demonstration, 130+ aircraft; President Murmu chief guest"],
  ["Kalari Leap", "IAF Southern Air Command, Lakshadweep–Minicoy", "Joint drill with special forces and Coast Guard"],
  ["Freedom Shield / Cold Response", "US–South Korea / NATO (Norway, Finland)", "Foreign exercises in the news"])

+ h("Defence deals and tests")
+ ul("MoD signed deals worth about <b>₹5,083 crore</b> for <b>ALH Mk-III</b> helicopters (Coast Guard) and <b>Shtil</b> air-defence missiles (Navy).",
     "DRDO and the Navy tested the indigenous <b>ADC-150</b> air-droppable container from a <b>P-8I</b> aircraft.",
     "IAF showed <b>Vayu Baan</b>, a helicopter-launched drone system.",
     "Sagar Defence laid the foundation of an autonomous-vessel shipbuilding centre at Nellore.")

+ h("Space and science")
+ ul("ISRO ground-tested the <b>CE20</b> cryogenic engine (14 March) — the engine of LVM3's upper stage.",
     "<b>Agnikul Cosmos</b> test-fired a 3D-printed booster engine; Gujarat's first sounding-rocket launch at <b>Dholera</b>.",
     "<b>LIGO-India</b> (gravitational-wave observatory, Hingoli, Maharashtra): construction contract to <b>L&amp;T</b>.",
     "<b>NASA</b> dropped the <b>Lunar Gateway</b> station and announced a Moon surface base; Artemis II was readied for April.",
     "CERN's LHCb reported the <b>Ξcc⁺ (Xi-cc-plus)</b> baryon, a particle with two charm quarks.",
     "Government approved <b>104 projects (₹271 crore)</b> for <b>6G</b> research.",
     "<b>Abel Prize 2026</b> (Norwegian Academy, 19 March): <b>Gerd Faltings</b> (Germany) — arithmetic geometry; proved the <b>Mordell conjecture</b>. First German winner.",
     "<b>Turing Award 2025</b> (announced March 2026): <b>Charles H. Bennett</b> and <b>Gilles Brassard</b> — quantum information science, <b>BB84</b> quantum key distribution.")

+ h("Health")
+ ul("PM launched a nationwide <b>free HPV vaccination</b> drive for <b>14-year-old girls</b>, from <b>Ajmer</b> — against cervical cancer.",
     "International Malaria Conference, New Delhi, 7–9 March.",
     "World Obesity Atlas 2026: India now second for childhood obesity.")
+ trap("LAMITIYE is with <b>Seychelles</b> ('friendship' in Creole); Dharma Guardian with <b>Japan</b>; Sea Dragon is <b>US-led</b> in Guam. "
       "Abel = mathematics (Norway); Turing = computing (ACM).")
+ key("LAMITIYE-2026 Seychelles, 9–20 Mar, 11th, first tri-service; Dharma Guardian (Japan) Chaubattia; Sea Dragon Guam; Kakadu Darwin; Vayushakti-26 Pokhran; "
      "₹5,083 cr — ALH Mk-III + Shtil; CE20 cryo test 14 Mar; Abel — Gerd Faltings (19 Mar); Turing — Bennett &amp; Brassard (BB84); "
      "NASA scraps Lunar Gateway; HPV drive for 14-year-old girls from Ajmer; 6G — 104 projects.",
      "Most likely to be asked")
)),

S("c-mar-env", "March 2026 — Environment and Agriculture", (
plain("Agriculture felt the war first: <b>LNG shortages cut urea output</b>. On the environment side, the Cabinet cleared India's "
      "<b>new climate targets (NDC) for 2031–35</b>, a new plant was named after singer Zubeen Garg, and GI-tagged produce from Assam went abroad.")

+ h("Fertiliser shock from the Hormuz closure")
+ p("About <b>86%</b> of the fertiliser sector's LNG comes from West Asia. With Hormuz shut, urea plants ran at about <b>half capacity</b> and "
    "fertiliser output fell about <b>25% in March 2026</b>. Gas allocation was prioritised for fertiliser and city gas. Supplies recovered after "
    "Hormuz reopened (17 April). In March the government also amended the <b>Fertiliser Control Order</b> on nano fertilisers: the advised dose "
    "became <b>75% normal fertiliser + 25% nano</b>, and <b>forced sale (tagging)</b> of nano products with urea or DAP was banned.")
+ ul("Fertiliser Control Order (FCO) 1985 is issued under the Essential Commodities Act, 1955.",
     "Urea MRP: ₹242 per 45-kg bag (unchanged since 2018); P&amp;K fertilisers are under the Nutrient Based Subsidy (NBS, since 1 April 2010).")

+ h("Climate targets — new NDC for 2031–35")
+ p("The Union Cabinet approved India's updated <b>Nationally Determined Contribution</b> under the Paris Agreement for <b>2031–2035</b>: cut the "
    "<b>emissions intensity of GDP by 47% by 2035</b> (from 2005 levels), raise <b>non-fossil</b> sources to about <b>60%</b> of installed power capacity, "
    "and build an extra carbon sink of <b>3.5–4 billion tonnes CO₂e</b> through forests. (Old NDC: 45% by 2030, 50% non-fossil by 2030, 2.5–3 billion tonnes.) "
    "India had already crossed about 52% non-fossil capacity. The NDC was submitted to the UNFCCC on 27 April.")

+ h("Agriculture")
+ table(["Item", "Detail"],
  ["<b>PM-KISAN 22nd instalment</b>", "13 March, Guwahati — ₹2,000 each to about 9.3 crore farmers"],
  ["Wheat procurement target", "About <b>30.3 million tonnes</b> for Rabi Marketing Season 2026-27"],
  ["Horticulture estimate", "About <b>3,707 lakh tonnes</b> (+4.5%)"],
  ["Cotton", "₹1,718.56 crore to CCI for MSP buying (2023-24 crop); India became the biggest supplier of cotton products to the US in 2025"],
  ["Bhavantar (price-deficiency) for mustard", "Centre extended support for Madhya Pradesh's Bhavantar Bhugtan Yojana for mustard"],
  ["Coconut", "Agriculture Minister Shivraj Singh Chouhan held a national coconut stakeholders' meet at IIT Madras (7 March); India leads world output (about 30%)"],
  ["GI exports", "<b>Karbi Anglong ginger</b> to London (first time); <b>Joha rice</b> (Assam) to the UK and Italy (APEDA)"],
  ["States", "Telangana released about ₹9,000 crore under <b>Rythu Bharosa</b>; Karnataka's ₹100 crore 'CM Krishi Vistara'; Chhattisgarh's <b>Gaudham Yojana</b> (1,460 cattle shelters); Himachal approved a <b>hemp</b> farming pilot"],
  ["NDDB", "Three MoUs with Himachal Pradesh (Kangra milk union, plants at Nahan and Nalagarh)"])

+ h("Biodiversity and conservation")
+ ul("<b>Osbeckia zubeengargiana</b> — new pink-flowered shrub (family Melastomataceae) found in <b>Manas National Park</b>, Assam, named after singer <b>Zubeen Garg</b>.",
     "<b>National Biodiversity Authority</b> set up an expert committee on <b>invasive alien species</b> (21 March).",
     "India submitted its first <b>national report on the Nagoya Protocol</b> (access and benefit sharing) and its 7th national report to the CBD.",
     "Andhra Pradesh's <b>Project HANUMAN</b> — rescue vehicles and wildlife centres to cut human–animal conflict; compensation for deaths raised to ₹10 lakh.",
     "Varanasi set a Guinness record — over 2.5 lakh saplings planted in one hour (Miyawaki method).",
     "India and Germany began a €20 million climate-resilience programme (Himalayas, Western Ghats, North-East).",
     "<b>Stockholm Water Prize 2026</b>: <b>Kaveh Madani</b>, Director of UN University's Institute for Water, Environment and Health.",
     "UN's <b>International Year of the Woman Farmer 2026</b>: India hosted a Global Conference on Women in Agri-Food Systems (New Delhi).")
+ trap("The new NDC is for <b>2031–35</b> with a <b>2035</b> target year (47% intensity cut); the old one was 45% by <b>2030</b>. "
       "Karbi Anglong ginger and Joha rice are both from <b>Assam</b>. Manas is a tiger reserve and World Heritage Site in Assam.")
+ key("Hormuz closure cut urea output (~half capacity; output −25% in March); 86% of fertiliser LNG from West Asia; FCO nano rule 75:25, no tagging; "
      "NDC 2031–35 — 47% intensity cut by 2035, ~60% non-fossil, 3.5–4 bn t sink; PM-KISAN 22nd 13 Mar Guwahati; wheat target ~30.3 MT; "
      "Osbeckia zubeengargiana (Manas); Karbi Anglong ginger to London; Joha rice to UK/Italy; Stockholm Water Prize — Kaveh Madani.",
      "Most likely to be asked")
)),

S("c-mar-people", "March 2026 — Awards, Appointments, Deaths and Books", (
plain("March is literary-awards month in India: the <b>60th Jnanpith</b> went to Tamil poet <b>Vairamuthu</b> and the <b>Sahitya Akademi</b> "
      "awards for 2025 were announced. Abroad, <i>One Battle After Another</i> won Best Picture at the <b>98th Oscars</b>.")

+ h("Indian literary awards")
+ ul("<b>60th Jnanpith Award (for 2025)</b> — <b>R. Vairamuthu</b>, Tamil poet and film lyricist (announced 14 March). Third Tamil winner after "
     "P.V. Akilan (1975) and D. Jayakanthan (2002). The 59th went to Vinod Kumar Shukla (Hindi). Jnanpith started in 1961 (first winner G. Sankara Kurup, 1965).",
     "<b>Sahitya Akademi Awards 2025</b> (announced 16 March; given 31 March, New Delhi) — 24 languages; ₹1 lakh, a copper plaque and a shawl each.")
+ table(["Language", "Winner — work (genre)"],
  ["English", "<b>Navtej Sarna</b> — <i>Crimson Spring</i> (novel)"],
  ["Hindi", "<b>Mamta Kalia</b> — <i>Jeete Jee Allahabad</i> (memoir)"],
  ["Bengali", "Prasun Bandyopadhyay — <i>Shrestha Kabita</i> (poetry)"],
  ["Malayalam", "N. Prabhakaran — <i>Maayaamanushyar</i> (novel)"],
  ["Tamil", "Sa. Tamilselvan — literary criticism"],
  ["Sanskrit", "Mahamahopadhyaya Sadhu Bhadreshdas — poetry"],
  ["Urdu", "Pritpal Singh Betab — <i>Safar Jaari Hai</i> (poetry)"],
  ["Marathi", "Raju Baviskar — <i>Kalyanilya Resha</i> (autobiography)"])

+ h("98th Academy Awards (Oscars) — 15 March, Dolby Theatre, Los Angeles")
+ table(["Category", "Winner"],
  ["Best Picture", "<b><i>One Battle After Another</i></b> (6 Oscars in all — the night's biggest winner)"],
  ["Best Director", "<b>Paul Thomas Anderson</b> — <i>One Battle After Another</i>"],
  ["Best Actor", "<b>Michael B. Jordan</b> — <i>Sinners</i> (most nominated film, 16)"],
  ["Best Actress", "<b>Jessie Buckley</b> — <i>Hamnet</i> (dir. Chloé Zhao)"],
  ["Supporting Actor / Actress", "Sean Penn (his 3rd Oscar) / Amy Madigan (<i>Weapons</i>)"],
  ["International Feature", "<i>Sentimental Value</i> (Norway)"],
  ["Animated Feature", "<i>KPop Demon Hunters</i>"],
  ["Firsts", "New <b>Best Casting</b> category; Autumn Durald Arkapaw first woman to win Best Cinematography. India's <i>Homebound</i> (Neeraj Ghaywan) made the International Feature shortlist"])

+ h("Other awards")
+ table(["Award", "Winner"],
  ["<b>Abel Prize 2026</b> (mathematics)", "Gerd Faltings (Germany)"],
  ["<b>World Food Prize 2026</b>", "<b>Huub Lelieveld</b> (Netherlands) — global food-safety science; founded the Global Harmonization Initiative (2004)"],
  ["<b>Stockholm Water Prize 2026</b>", "Kaveh Madani"],
  ["META Lifetime Achievement (theatre)", "<b>Amol Palekar</b>"],
  ["GSMA Lifetime Achievement (MWC Barcelona)", "<b>Sunil Bharti Mittal</b>"],
  ["BCCI Naman Awards", "Polly Umrigar Award — <b>Shubman Gill</b>; best woman — <b>Smriti Mandhana</b>; C.K. Nayudu Lifetime — Rahul Dravid and Roger Binny"],
  ["TIME Women of the Year 2026", "<b>Safeena Husain</b> (Educate Girls)"])

+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["Governor of <b>Bihar</b> (43rd)", "<b>Syed Ata Hasnain</b>", "Retired Lt Gen"],
  ["Governor of <b>Himachal Pradesh</b>", "<b>Kavinder Gupta</b>", "Sworn in 10 March"],
  ["Governor of <b>Maharashtra</b>", "<b>Jishnu Dev Varma</b>", "Sworn in 10 March"],
  ["Chairperson, NCBC", "<b>Sadhvi Niranjan Jyoti</b>", "Former Union MoS"],
  ["India's Ambassador to <b>China</b>", "<b>Vikram K. Doraiswami</b>", "Was High Commissioner to the UK"],
  ["High Commissioner to the <b>UK</b>", "<b>Periasamy Kumaran</b>", "Replaces Doraiswami"],
  ["Vice Chief of Army Staff", "<b>Lt Gen Dhiraj Seth</b>", "Named in March; took over 1 April (became Army Chief 30 June)"],
  ["Interim Chairman, HDFC Bank", "<b>Keki Mistry</b>", "After Atanu Chakraborty resigned"],
  ["Whole-time member, SEBI", "K.V. Ramana Murty", "—"],
  ["Drugs Controller General of India", "Dr Rajeev Singh Raghuvanshi", "Reappointed"],
  ["Municipal Commissioner, <b>BMC</b> (Mumbai)", "<b>Ashwini Bhide</b>", "First woman in the post (31 March)"],
  ["Prime Minister of <b>Nepal</b>", "<b>Balendra (Balen) Shah</b>", "27 March; youngest"],
  ["Supreme Leader of <b>Iran</b>", "<b>Mojtaba Khamenei</b>", "Third holder"],
  ["President of <b>Chile</b>", "<b>José Antonio Kast</b>", "11 March"],
  ["President, Cannes jury (79th festival)", "Park Chan-wook", "First Korean"])

+ h("Deaths")
+ table(["Person", "Known for"],
  ["<b>Ali Khamenei</b>", "Iran's Supreme Leader since 1989; killed in the US–Israel strikes (28 Feb)"],
  ["<b>H.K. Dua</b> (88)", "Veteran editor, former Rajya Sabha MP"],
  ["<b>Hermann Kulke</b> (87)", "German historian of India (Odisha, Jagannath cult)"],
  ["Lance Havildar K.G. George (95)", "Hero of the 1965 India–Pakistan war"],
  ["Utsav Charan Das (80)", "Padma Shri; Ghoda Nacha folk dancer (Odisha)"],
  ["Kushal Das (66)", "Former General Secretary, All India Football Federation"])

+ h("Books")
+ ul("<i>Mahatma: A Great Communicator</i> — Dr Dhiraj Kakadia (released by Mansukh Mandaviya).")
+ trap("Jnanpith 2025 = <b>60th</b> (Vairamuthu, Tamil); Sahitya Akademi <b>English</b> 2025 = Navtej Sarna, <b>Hindi</b> = Mamta Kalia. "
       "Best Actor went to Michael B. Jordan, not Leonardo DiCaprio. The World Food Prize is the 'Nobel of agriculture' (founded by Norman Borlaug).")
+ key("60th Jnanpith — R. Vairamuthu (Tamil, 3rd Tamil winner); Sahitya Akademi 2025 — English Navtej Sarna (<i>Crimson Spring</i>), Hindi Mamta Kalia; "
      "Oscars 98th (15 Mar) — <i>One Battle After Another</i>, P.T. Anderson, Michael B. Jordan, Jessie Buckley; World Food Prize — Huub Lelieveld; "
      "Abel — Gerd Faltings; Bihar Governor Syed Ata Hasnain; Ambassador to China Vikram Doraiswami; NCBC — Sadhvi Niranjan Jyoti; "
      "BMC's first woman commissioner Ashwini Bhide; Ali Khamenei killed.",
      "Most likely to be asked")
)),

S("c-mar-sports", "March 2026 — Sports", (
plain("<b>India won the Men's T20 World Cup</b> at home on 8 March — its third T20 title and the first time any team won back-to-back "
      "or at home. Lakshya Sen reached the All England final.")

+ h("ICC Men's T20 World Cup 2026 — India champions")
+ p("The <b>10th</b> Men's T20 World Cup was hosted by <b>India and Sri Lanka</b> (7 February – 8 March 2026), with <b>20 teams</b>. In the final at the "
    "<b>Narendra Modi Stadium, Ahmedabad</b> on <b>8 March</b>, India (captain <b>Suryakumar Yadav</b>) made <b>255/5</b> and bowled out "
    "<b>New Zealand</b> (captain Mitchell Santner) for 159 — winning by <b>96 runs</b>.")
+ table(["Fact", "Detail"],
  ["India's titles", "<b>3rd</b> — 2007, 2024, 2026; first team with three T20 titles, first to defend the title, first to win at home"],
  ["Player of the Final", "<b>Jasprit Bumrah</b> — 4/15"],
  ["Player of the Tournament", "<b>Sanju Samson</b> — 321 runs (89 in the final)"],
  ["Most runs", "Sahibzada Farhan (Pakistan), 383"],
  ["Most wickets", "Bumrah and Varun Chakravarthy, 14 each"],
  ["Reward", "BCCI announced ₹131 crore for the team"],
  ["Milestone", "Bumrah reached <b>500 international wickets</b> in the semi-final against England (Wankhede)"])

+ h("Other results")
+ table(["Event", "Result"],
  ["<b>All England Open</b> badminton (Birmingham)", "<b>Lakshya Sen</b> runner-up — lost the final to Lin Chun-yi (Chinese Taipei)"],
  ["Chess", "<b>Mayank Chakraborty</b> — India's <b>94th Grandmaster</b>, first from Assam"],
  ["World Para Athletics Grand Prix, New Delhi (11–13 March)", "India topped the table"],
  ["National Para Athletics Championship", "Kalinga Stadium, Bhubaneswar, 19–21 March"],
  ["Athletics", "Lokesh Sathyanathan — first Indian past 8 m in indoor long jump (8.01 m)"],
  ["Khelo India Tribal Games (1st)", "Chhattisgarh — Raipur, Jagdalpur, Surguja, 26 March – 6 April (Karnataka topped)"],
  ["Future host", "<b>Bhubaneswar</b> to host the <b>World Athletics Indoor Championships 2028</b>"],
  ["Women's sport", "Launch of ASMITA women's athletics league (8 March)"])

+ h("World sport")
+ ul("<b>IOC</b> approved a policy to protect the female category from the <b>LA 2028</b> Olympics — one-time <b>SRY gene</b> screening; transgender women "
     "and most athletes with differences of sex development not eligible. IOC President: <b>Kirsty Coventry</b>.",
     "<b>Iran</b> withdrew from the FIFA World Cup 2026 because of the war.",
     "Spain's <b>Carolina Marín</b> (Rio 2016 Olympic champion, 3-time world champion) retired.",
     "F1: George Russell won the season-opening Australian GP; <b>Kimi Antonelli</b> won the Chinese GP (he went on to win the 2026 title).")
+ trap("The 2026 final was against <b>New Zealand</b> in <b>Ahmedabad</b>, not Colombo. Player of the Final = Bumrah; Player of the Tournament = Samson. "
       "India's earlier T20 titles: 2007 (Johannesburg) and 2024 (Barbados).")
+ key("T20 WC 2026 — India beat NZ by 96 runs, Ahmedabad, 8 Mar; 255/5; captain Suryakumar Yadav; 3rd title (2007, 2024, 2026); "
      "PoTM final Bumrah 4/15; Player of Tournament Sanju Samson; hosts India &amp; Sri Lanka, 20 teams; Lakshya Sen All England runner-up; "
      "Mayank Chakraborty 94th GM (Assam); Bhubaneswar — World Indoors 2028; IOC SRY test from LA 2028.",
      "Most likely to be asked")
)),

S("c-mar-days", "March 2026 — Important Days", (
plain("March days often asked: <b>Women's Day (8)</b>, <b>World Water Day (22)</b>, <b>Wildlife Day (3)</b>, <b>Forest Day (21)</b>, <b>TB Day (24)</b>. "
      "Learn the date and the 2026 theme.")
+ table(["Date", "Day", "2026 theme / note"],
  ["1 March", "World Civil Defence Day", "'Managing Environmental Risk for a Resilient Future'"],
  ["1 March", "Zero Discrimination Day", "UNAIDS"],
  ["3 March", "<b>World Wildlife Day</b>", "'Medicinal and Aromatic Plants: Conserving Health, Heritage and Livelihoods'; marks CITES signing (1973)"],
  ["3 March", "World Hearing Day", "'From Communities to Classrooms: Hearing Care for All Children'"],
  ["4 March", "National Safety Day (India)", "Founding of the National Safety Council (1966)"],
  ["7 March", "<b>Jan Aushadhi Diwas</b>", "Generic medicines (PMBJP); Janaushadhi week 1–7 March"],
  ["8 March", "<b>International Women's Day</b>", "UN theme 'Rights. Justice. Action. For ALL Women and Girls.'"],
  ["12 March (2nd Thursday)", "World Kidney Day", "'Kidney Health for All'"],
  ["14 March", "International Day of Mathematics (Pi Day)", "'Mathematics and Hope'"],
  ["15 March", "World Consumer Rights Day", "'Safe Products, Confident Consumers'"],
  ["16 March", "National Vaccination Day (India)", "First oral polio dose, 1995"],
  ["20 March", "International Day of Happiness; World Sparrow Day", "World Happiness Report released"],
  ["21 March", "<b>International Day of Forests</b>", "'Forests and Economies'"],
  ["21 March", "World Poetry Day; World Down Syndrome Day; World Day for Glaciers", "—"],
  ["22 March", "<b>World Water Day</b>", "'<b>Water and Gender</b>'"],
  ["22 March", "Bihar Diwas", "Bihar separated from Bengal, 1912"],
  ["23 March", "Shaheed Diwas; World Meteorological Day", "Bhagat Singh, Rajguru, Sukhdev hanged 1931; WMO founded 1950"],
  ["24 March", "World Tuberculosis Day", "Robert Koch found the TB germ, 1882"],
  ["28 March", "Earth Hour", "8:30–9:30 pm; 'Give An Hour For Earth'"],
  ["31 March (2026)", "Mahavir Jayanti", "PM opened the Samrat Samprati Museum at Koba, Gandhinagar"])
+ note("2026 is the UN <b>International Year of the Woman Farmer</b> and of <b>Rangelands and Pastoralists</b>.")
+ trap("World Water Day (22 March) and World Forestry Day (21 March) are a day apart; World Meteorological Day is 23 March. "
       "National Vaccination Day (16 March) is not World Immunisation Week (last week of April).")
+ key("Women's Day 8 Mar ('Rights. Justice. Action.'); Wildlife Day 3 Mar (medicinal and aromatic plants); Water Day 22 Mar ('Water and Gender'); "
      "Forests Day 21 Mar ('Forests and Economies'); TB Day 24 Mar; Meteorological Day 23 Mar; Jan Aushadhi Diwas 7 Mar; Consumer Rights 15 Mar.",
      "Most likely to be asked")
)),
]


# ───────────────────────────────────────────── APRIL 2026 ─────────────────────────────────────────────

APR_SECTIONS = [

S("c-apr-national", "April 2026 — National", (
plain("April brought the <b>new financial year</b> (the <b>Income-tax Act, 2025</b> took effect on 1 April), the start of <b>Census 2027</b> "
      "house-listing, and polling in four states and Puducherry. In Parliament, the <b>Constitution (131st Amendment) Bill</b> on "
      "delimitation failed, and on 24 April the government <b>reconstituted NITI Aayog</b> with <b>Ashok Kumar Lahiri</b> as Vice-Chairperson.")

+ h("New financial year — what changed on 1 April 2026")
+ ul("The <b>Income-tax Act, 2025</b> replaced the Income-tax Act, 1961; it uses a single <b>'tax year'</b> in place of 'previous year' and 'assessment year'. "
     "Rules fell from 510 to <b>333</b> and forms from 399 to <b>190</b>. Tax rates did not change.",
     "The Income Tax Department launched a new website and an AI assistant, <b>'Kar Saathi'</b> (2 April), under the <b>PRARAMBH</b> outreach.",
     "The <b>4% inflation target</b> (2–6%) for 2026–31 began; SEBI's mutual-fund intraday-borrowing rules and CBIC's deferred-duty scheme for manufacturers also started.",
     "Three Army Commands changed hands (1 April): Western — Lt Gen Pushpendra Pal Singh; Southern — Lt Gen Sandeep Jain; Eastern — Lt Gen V.M.B. Krishnan; Lt Gen <b>Dhiraj Seth</b> became Vice Chief.")

+ h("Census 2027 begins (1 April)")
+ p("Phase I — <b>House-listing and Housing Census</b> — began on 1 April 2026 (April–September), first in states and UTs such as Odisha, Goa, Karnataka, "
    "Mizoram, Sikkim and A&amp;N Islands. It is India's <b>first digital census</b> (mobile app plus <b>self-enumeration</b>); <b>President Droupadi Murmu</b> was the first "
    "to self-enumerate. Outlay <b>₹11,718.24 crore</b>; reference date <b>1 March 2027</b> (1 October 2026 for snow-bound areas). It is the <b>16th</b> census overall and "
    "8th since Independence, and will also count <b>caste</b>.")
+ ul("Census is a Union subject (entry 69, Union List); conducted under the <b>Census Act, 1948</b> by the Registrar General and Census Commissioner (MHA).")

+ h("Assembly polls held")
+ table(["Date", "Where"],
  ["9 April", "Assam (126), Kerala (140), Puducherry (30)"],
  ["23 April", "Tamil Nadu (234) and West Bengal phase 1"],
  ["29 April", "West Bengal phase 2 (294 seats in all)"])
+ p("Counting was on <b>4 May</b>. The ECI used a 'Know Your Candidate' module and a youth-voter campaign.")

+ h("Parliament — delimitation bill fails")
+ p("On <b>17 April 2026</b> the <b>Constitution (131st Amendment) Bill, 2026</b> — moved with a <b>Delimitation Bill, 2026</b> — <b>failed in the Lok Sabha</b> "
    "because it did not get the <b>special (two-thirds) majority</b> needed under <b>Article 368</b>. It sought to enlarge the Lok Sabha (to as many as 850 members) "
    "and speed up <b>women's reservation</b> (one-third of seats, 106th Amendment, 2023). Southern states feared losing relative weight if seats were redrawn by population.")
+ ul("Delimitation: Articles <b>82</b> (Lok Sabha) and <b>170</b> (Assemblies); seat totals frozen on the 1971 census till the first census after 2026 (84th Amendment, 2001).",
     "Also passed: <b>Jan Vishwas (Amendment) Bill, 2026</b> — decriminalises more minor offences (successor to the 2023 Act).",
     "Lok Sabha passed the <b>Andhra Pradesh Reorganisation (Amendment) Bill, 2026</b> making <b>Amaravati</b> the state's capital (effective from 2 June 2024) — the first time Parliament named a state capital by law.")

+ h("NITI Aayog reconstituted (24 April)")
+ p("A Cabinet Secretariat order of <b>24 April 2026</b> reconstituted NITI Aayog. Economist and former Chief Economic Adviser <b>Ashok Kumar Lahiri</b> became "
    "<b>Vice-Chairperson</b>, replacing <b>Suman K. Bery</b>. Full-time members: <b>Rajiv Gauba</b> (former Cabinet Secretary, the only one kept on), "
    "<b>K.V. Raju</b>, <b>Gobardhan Das</b>, <b>M. Srinivas</b> (AIIMS Director) and <b>Abhay Karandikar</b> (DST Secretary). Two more members were added on 2 May.")
+ ul("NITI Aayog replaced the Planning Commission on <b>1 January 2015</b>; Chairperson = PM; Governing Council = all CMs and LGs.",
     "CEO: Nidhi Chhibber held charge from February; <b>Anurag Jain</b> took charge as CEO on 17 August 2026.")

+ h("Cabinet decisions")
+ table(["Decision", "Detail"],
  ["<b>NBS rates for Kharif 2026</b> (8 April)", "About <b>₹41,534 crore</b> for P&amp;K fertilisers, 1 April – 30 September 2026 (see Environment)"],
  ["<b>Kamala</b> (1,720 MW) and <b>Kalai-II</b> (1,200 MW) hydro projects, Arunachal (8 April)", "Together about ₹40,175 crore — Kamala on a Subansiri tributary (NHPC JV), Kalai-II on the <b>Lohit</b> (THDC JV)"],
  ["<b>Bharat Maritime Insurance Pool</b>", "Sovereign guarantee of <b>₹12,980 crore</b> — covers hull, cargo, P&amp;I and <b>war risk</b> for ships trading with India"],
  ["Dearness allowance", "<b>2%</b> hike for central employees and pensioners (18 April)"],
  ["PMGSY-III", "Extended till 2028"],
  ["Jaipur Metro Phase-2", "41 km, 36 stations, ₹13,037.66 crore"],
  ["Airports", "New airports at <b>Warangal</b> and <b>Adilabad</b> (Telangana) cleared"])

+ h("Infrastructure opened")
+ ul("<b>14 April</b>: <b>Delhi–Dehradun Economic Corridor</b> (about 210 km, about ₹11,868 crore) — Delhi to Dehradun in about 2.5 hours; has Asia's longest elevated wildlife corridor (Rajaji).",
     "<b>29 April</b>: <b>Ganga Expressway</b> — <b>594 km</b>, <b>Meerut to Prayagraj</b>, 12 districts; inaugurated by the PM at Hardoi (UPEIDA).",
     "<b>30 April</b>: first direct passenger train from <b>Jammu to Srinagar</b> — Vande Bharat extended to Jammu Tawi via the USBRL line (Chenab bridge).",
     "Major ports handled a record <b>915 million tonnes</b> in 2025-26 (+7%); Deendayal (Kandla) top.")

+ h("States and other news")
+ ul("<b>Meghalaya</b> gave <b>Khasi and Garo</b> full official-language status alongside English (17 April).",
     "Telangana declared <b>cancer a notifiable disease</b> (7 April) and launched the <b>Bhu Bharati</b> land-records portal (replacing Dharani).",
     "<b>NCERT</b> was granted <b>deemed university</b> status (distinct category).",
     "MeitY set up the <b>AI Governance and Economic Group (AIGEG)</b>, chaired by Ashwini Vaishnaw, and a Technology and Policy Expert Committee.",
     "<b>Panchayat Advancement Index 2.0</b> released on National Panchayati Raj Day (24 April).",
     "Odisha's Mukhyamantri Annapurna Yojana; Punjab's stricter law on sacrilege of Guru Granth Sahib.")
+ trap("The 131st Amendment Bill <b>failed</b> (no two-thirds majority) — it is not law. The NITI Vice-Chairperson is <b>Ashok Kumar Lahiri</b> (not Suman Bery); "
       "the CEO from August is <b>Anurag Jain</b>. The Ganga Expressway runs <b>Meerut–Prayagraj</b>, not Delhi–Varanasi.")
+ key("Income-tax Act 2025 in force 1 Apr ('tax year'; 333 rules, 190 forms); Kar Saathi; Census 2027 house-listing from 1 Apr — first digital, self-enumeration, ₹11,718 cr, reference 1 Mar 2027; "
      "polls 9, 23, 29 Apr; 131st Amendment Bill failed 17 Apr; Amaravati capital Bill; NITI reconstituted 24 Apr — VC Ashok Kumar Lahiri (replaced Suman Bery), members Gauba, Raju, Das, Srinivas, Karandikar; "
      "Kamala 1,720 MW + Kalai-II 1,200 MW; Bharat Maritime Insurance Pool ₹12,980 cr; Delhi–Dehradun corridor 14 Apr; Ganga Expressway 594 km 29 Apr; Khasi &amp; Garo official in Meghalaya.",
      "Most likely to be asked")
)),

S("c-apr-economy", "April 2026 — Economy, Banking and Business", (
plain("The RBI's first policy of 2026-27 (<b>8 April</b>) held the repo rate at <b>5.25%</b> but cut its growth forecast and raised its inflation "
      "forecast because of the war. India signed a <b>free trade agreement with New Zealand</b>, and the <b>UAE said it would leave OPEC</b>.")

+ h("RBI monetary policy — 6–8 April 2026")
+ p("The MPC's <b>60th meeting</b>, chaired by Governor <b>Sanjay Malhotra</b>, voted unanimously to keep the <b>repo rate at 5.25%</b> with a "
    "<b>neutral</b> stance.")
+ table(["Item", "Figure"],
  ["Repo rate", "<b>5.25%</b> (unchanged)"],
  ["SDF / MSF and Bank Rate", "5.00% / 5.50%"],
  ["GDP growth forecast 2026-27", "<b>6.9%</b> (2025-26 estimate: 7.6%)"],
  ["CPI inflation forecast 2026-27", "<b>4.6%</b> (2025-26: about 2.1%)"],
  ["New", "First-ever <b>core inflation</b> projection — 4.4%"],
  ["Risks", "Growth risks tilted down and inflation risks up, due to West Asia energy prices"])
+ note("Later in 2026 the RBI raised the repo rate to 5.50% (7 October) as inflation climbed.")

+ h("Data released in April")
+ table(["Indicator", "Figure"],
  ["CPI inflation, March 2026", "<b>3.40%</b> (base 2024) — 13-month high; rural 3.63%, urban 3.11%"],
  ["WPI inflation, March 2026", "Rose to a three-month high (fuel and power up)"],
  ["Gross GST, March 2026", "About <b>₹2 lakh crore</b> (+8%)"],
  ["Unemployment (PLFS monthly), March 2026", "5.1% (Feb: 4.9%)"],
  ["Exports 2025-26 (goods + services)", "Record, about <b>$860 billion</b> (+4.2%)"],
  ["Defence exports 2025-26", "Record <b>₹38,424 crore</b> (+63%)"],
  ["GeM", "Cumulative GMV ₹18.4 lakh crore; over ₹5 lakh crore in 2025-26"])

+ h("Growth forecasts for 2026-27")
+ p("RBI <b>6.9%</b>. The spring outlooks of the <b>IMF</b> (World Economic Outlook), <b>World Bank</b> and <b>ADB</b> (Asian Development Outlook) put India at about "
    "<b>6.5–6.9%</b>, all citing the West Asia energy shock; India stayed the fastest-growing major economy.")

+ h("Trade and global economy")
+ ul("<b>India–New Zealand FTA</b> signed on <b>27 April</b> at Bharat Mandapam by <b>Piyush Goyal</b> and NZ Trade Minister <b>Todd McClay</b>. "
     "Talks were launched on 16 March 2025 and concluded in a record nine months. NZ removes duty on all Indian exports; about $20 billion of NZ investment "
     "over 15 years is planned; India kept <b>dairy</b> and sensitive farm goods protected.",
     "India–Australia ECTA completed four years (signed 2 April 2022); Australia gives zero duty on all Indian goods from 2026.",
     "<b>UAE</b> announced (end-April) that it will <b>leave OPEC and OPEC+ from 1 May 2026</b> after nearly six decades, to pump more freely. "
     "OPEC: founded 1960 (Baghdad), HQ <b>Vienna</b>.",
     "India and South Korea set a target of <b>$50 billion</b> trade by 2030 (see International).")

+ h("Banking, markets and insurance")
+ ul("<b>UPI</b> completed <b>10 years</b> (pilot launched by NPCI on 11 April 2016; public launch 25 Aug 2016).",
     "RBI approved <b>Emirates NBD</b> buying up to <b>74%</b> of <b>RBL Bank</b> — a path to foreign-bank status.",
     "RBI cancelled the licences of some weak urban co-operative banks.",
     "IRDAI kept <b>LIC, GIC Re and New India Assurance</b> as Domestic Systemically Important Insurers.",
     "NITI Aayog report <b>'From Borrowers to Builders'</b>: women hold ₹76 lakh crore of loans — 26% of all credit.")
+ trap("The April policy <b>held</b> the repo at 5.25% (no change); the hike to 5.50% came only in <b>October</b>. The India–NZ FTA was signed in "
       "<b>April 2026</b> (talks concluded Dec 2025). UAE's exit from OPEC took effect on <b>1 May</b>.")
+ key("RBI 8 Apr — repo 5.25% unchanged, neutral, 60th MPC; GDP 6.9%, CPI 4.6%, first core forecast 4.4%; CPI Mar 3.40% (base 2024); "
      "GST Mar ~₹2 lakh cr; exports FY26 ~$860 bn; defence exports ₹38,424 cr; "
      "India–NZ FTA 27 Apr (Goyal–McClay, 9 months, dairy protected); UAE leaves OPEC from 1 May; UPI 10 years (2016); "
      "Emirates NBD up to 74% in RBL Bank.",
      "Most likely to be asked")
)),

S("c-apr-intl", "April 2026 — International", (
plain("A <b>two-week US–Iran ceasefire</b> brokered by Pakistan led to <b>Iran reopening the Strait of Hormuz on 17 April</b>. Elections changed "
      "governments in <b>Hungary</b> (Orbán out after 16 years) and gave Myanmar's army chief the <b>presidency</b>. South Korea's President "
      "made a state visit to India.")

+ h("US–Iran ceasefire and the reopening of Hormuz")
+ ul("Early April: the US and Iran agreed to a <b>two-week ceasefire</b>, <b>mediated by Pakistan</b> (talks in Islamabad), under which the US paused strikes and Iran was to reopen Hormuz.",
     "<b>17 April 2026</b>: Iran announced the <b>Strait of Hormuz open</b> to commercial shipping, through set corridors, tied to a ceasefire in Lebanon; oil prices fell over 10% in a day. "
     "A US naval blockade of Iranian ports continued, and Iran warned it could close the strait again.",
     "The Indian Navy kept ships deployed to protect Indian shipping in the region; gas supplies to Indian fertiliser plants returned to normal by May.",
     "Reports say a later US–Iran memorandum (June) provided for the gradual lifting of shipping restrictions.")

+ h("Elections and new leaders")
+ table(["Country", "What happened"],
  ["<b>Hungary</b> (12 April)", "<b>Péter Magyar</b>'s <b>Tisza</b> party won <b>141 of 199</b> seats (53.2% of votes) — a two-thirds majority; record turnout of about 79%. "
   "<b>Viktor Orbán</b> (Fidesz) conceded, ending <b>16 years</b> in power. Magyar (45) became PM"],
  ["<b>Myanmar</b> (3 April)", "Parliament elected army chief <b>Min Aung Hlaing</b> as <b>President</b> — 429 of 584 votes (rival Nyo Saw 126). He first gave up the army post (new commander-in-chief: Ye Win Oo). "
   "<b>Nan Ni Ni Aye</b> became the first woman Vice-President. He led the 2021 coup against Aung San Suu Kyi"],
  ["Vietnam", "Gen <b>Phan Van Giang</b> became Deputy PM and Defence Minister"])

+ h("India's diplomacy")
+ table(["Visit / meeting", "Outcome"],
  ["<b>South Korea</b> — President <b>Lee Jae Myung</b>'s state visit (summit 20 April)", "<b>Joint Strategic Vision 2026–2030</b> for the Special Strategic Partnership; framework on <b>shipbuilding</b>, shipping and maritime logistics; 'India–Korea Digital Bridge'; NPCI–KFTC payments link; trade target <b>$50 billion by 2030</b>; Korea joined India's Indo-Pacific Oceans Initiative"],
  ["Austria — Chancellor <b>Christian Stocker</b>", "Visit to India; business forum and joint economic commission"],
  ["Russia — First Deputy PM Denis Manturov (2 April)", "Trade, fertilisers, connectivity"],
  ["Vice-President C.P. Radhakrishnan", "Visit to <b>Sri Lanka</b>"],
  ["Defence Minister Rajnath Singh", "Visit to <b>Germany</b> (Berlin); <b>SCO Defence Ministers' meeting, Bishkek</b>"],
  ["9th Indian Ocean Conference (Mauritius)", "India opposed attacks on shipping and civilians in West Asia; India–Mauritius oil and gas supply deal"],
  ["Mozambique", "5th Joint Defence Working Group, Maputo (1–2 April)"])

+ h("Other world news")
+ ul("<b>Japan</b> scrapped its 'five categories' limit on arms exports, allowing sales of lethal weapons to 17 partner countries (including India).",
     "<b>India withdrew its bid to host COP33 (2028)</b>; South Korea is the remaining candidate.",
     "The <b>UAE</b> said it would leave <b>OPEC</b> and OPEC+ from 1 May 2026 (see Economy).")
+ trap("Hormuz was reopened by <b>Iran</b> on <b>17 April</b> under a ceasefire mediated by <b>Pakistan</b> — not Qatar or Oman. Hungary's new PM is "
       "<b>Péter Magyar</b> (Tisza), not a Fidesz leader. Myanmar's President was chosen by <b>parliament</b>, not a direct vote.")
+ key("US–Iran 2-week ceasefire (Pakistan-mediated, Islamabad); Hormuz reopened 17 Apr; Hungary 12 Apr — Tisza 141/199, Magyar PM, Orbán out after 16 yrs; "
      "Myanmar — Min Aung Hlaing President 3 Apr (429/584), first woman VP Nan Ni Ni Aye; Bulgaria — Rumen Radev; "
      "Lee Jae Myung state visit — Joint Strategic Vision 2026–30, $50 bn trade by 2030; India withdrew COP33 bid; UAE exit from OPEC.",
      "Most likely to be asked")
)),

S("c-apr-scitech", "April 2026 — Science, Technology, Space and Defence", (
plain("The <b>Prototype Fast Breeder Reactor</b> at Kalpakkam reached <b>first criticality on 6 April</b>, taking India into stage two of its "
      "nuclear programme. NASA's <b>Artemis II</b> flew four astronauts around the Moon, and the Navy added a third nuclear-missile submarine.")

+ h("PFBR Kalpakkam attains first criticality (6 April)")
+ p("India's <b>500 MWe Prototype Fast Breeder Reactor (PFBR)</b> at <b>Kalpakkam, Tamil Nadu</b> attained <b>first criticality</b> (start of a controlled chain reaction) "
    "at 8:25 pm on <b>6 April 2026</b>, after clearance from the Atomic Energy Regulatory Board. Designed by <b>IGCAR</b> and built by <b>BHAVINI</b> "
    "(Bharatiya Nabhikiya Vidyut Nigam Ltd), it is <b>sodium-cooled</b> and uses <b>uranium–plutonium mixed oxide (MOX)</b> fuel; it 'breeds' more fissile "
    "fuel than it burns. Construction began in 2004 (target was 2010).")
+ ul("India's <b>three-stage programme</b> (Homi J. Bhabha): Stage 1 — pressurised heavy-water reactors on natural uranium; Stage 2 — <b>fast breeders</b> on plutonium; Stage 3 — <b>thorium</b> (India has large thorium reserves).",
     "Earlier: Fast Breeder Test Reactor (FBTR), Kalpakkam, 1985. The <b>SHANTI Act, 2025</b> opened civil nuclear power to private players; target 100 GW by 2047.")

+ h("Space")
+ ul("<b>Artemis II</b> (NASA) launched on <b>1 April 2026</b> — the first crewed flight to the Moon's vicinity since Apollo 17 (1972); crew Reid Wiseman, Victor Glover, "
     "Christina Koch and Jeremy Hansen (Canada). It flew around the Moon, set a record for the farthest humans have travelled from Earth, and returned safely.",
     "<b>Skyroot Aerospace</b> moved <b>Vikram-1</b>, India's first privately built orbital rocket, to Sriharikota.",
     "NSIL and Dhruva Space agreed to make space-grade solar panels; ISRO plans space labs in universities (IN-SPACe).",
     "ISRO's YUVIKA young-scientist programme has trained 1,320 school students so far.")

+ h("Defence — ships, submarines and deals")
+ table(["Item", "Detail"],
  ["<b>INS Aridaman</b>", "India's <b>3rd SSBN</b> (nuclear-powered ballistic-missile submarine, Arihant class) inducted — three SSBNs now; after INS Arihant (2016) and INS Arighat (2024)"],
  ["<b>INS Taragiri</b>", "Commissioned <b>3 April</b> at Visakhapatnam — 4th <b>Project 17A</b> (Nilgiri-class) stealth frigate, built by MDL"],
  ["<b>Dunagiri</b>", "5th Project 17A frigate delivered (built by GRSE, Kolkata)"],
  ["INS Sanshodhak; 'Malwan'", "Survey vessel inducted; second anti-submarine shallow-water craft 'Malwan' delivered (31 March, Cochin Shipyard)"],
  ["NASM-SR", "DRDO's first <b>salvo</b> launch of the Naval Anti-Ship Missile – Short Range from a Navy helicopter"],
  ["Deals", "<b>₹975 crore</b> TRAWL mine-ploughs for T-72/T-90 tanks (BEML and EPH); ₹1,950 crore mountain radars from BEL"],
  ["DRDO", "Unveiled tracked and wheeled armoured platforms (VRDE, Ahilyanagar); foundation of a Large Cavitation Tunnel at NSTL, Visakhapatnam"])

+ h("Exercises and deployments")
+ table(["Exercise", "With / where"],
  ["<b>CYCLONE-IV</b>", "India–<b>Egypt</b> special forces, <b>Anshas</b> (Egypt), 9–17 April"],
  ["<b>DUSTLIK</b> (7th)", "India–<b>Uzbekistan</b>, Namangan, 12–25 April"],
  ["IN–SLN <b>DIVEX</b> (4th)", "India–Sri Lanka diving exercise, Colombo, 21–28 April (INS Nireekshak)"],
  ["<b>IMEX TTX 2026</b>", "IONS maritime table-top exercise, <b>Kochi</b>; India took the <b>IONS chair for 2026–28</b>"],
  ["<b>IOS SAGAR</b>", "INS Sunayna with crew from <b>16 friendly nations</b>, flagged off from Mumbai 2 April (Malé, Phuket, Jakarta)"],
  ["Dweep Shakti", "Tri-service island-defence exercise"],
  ["Lokayan 26", "Sail ship INS Sudarshini — first Indian Navy visit to the <b>Canary Islands</b>"],
  ["Ran Samwad (2nd)", "Tri-service seminar on multi-domain operations, Bengaluru, 9–10 April"],
  ["Naval Commanders' Conference", "First edition at the new Nausena Bhawan, New Delhi"])

+ h("Technology")
+ ul("India's <b>first chip fabrication plant</b> SEZ notified — <b>Tata</b>'s unit at <b>Dholera</b>, Gujarat (about ₹91,000 crore), 9 April.",
     "Foundation of India's first <b>3D glass-substrate semiconductor packaging</b> unit at Bhubaneswar, Odisha.",
     "<b>1,000 km</b> quantum key distribution network shown under the <b>National Quantum Mission</b> (QNu Labs).",
     "Silicon-photonics solutions launched at IIT Madras under the India Semiconductor Mission.",
     "India <b>3rd</b> in renewable-energy installed capacity (IRENA 2026, passing Brazil) and <b>4th</b> in wind power (56.1 GW).")
+ trap("PFBR is <b>500 MWe</b>, sodium-cooled, MOX-fuelled, at <b>Kalpakkam</b> (not Tarapur); it marks <b>stage 2</b>. INS Aridaman is the <b>third</b> SSBN. "
       "CYCLONE is with <b>Egypt</b>; DUSTLIK with <b>Uzbekistan</b>.")
+ key("PFBR first criticality 6 Apr — 500 MWe, Kalpakkam, BHAVINI/IGCAR, MOX, sodium, stage 2; Artemis II launched 1 Apr (crewed lunar flyby); "
      "INS Aridaman — 3rd SSBN; INS Taragiri (P-17A, 3 Apr); CYCLONE-IV Egypt; DUSTLIK Uzbekistan; IOS SAGAR 16 nations; India chairs IONS 2026–28; "
      "Tata fab at Dholera notified; 1,000-km QKD.",
      "Most likely to be asked")
)),

S("c-apr-env", "April 2026 — Environment and Agriculture", (
plain("The Cabinet fixed <b>Kharif 2026 fertiliser subsidy</b> rates on <b>8 April</b> as the war kept prices high. India named its "
      "<b>99th Ramsar site</b>, an India-born cheetah gave birth in the wild, and India <b>submitted its new climate targets</b> and dropped its COP33 bid.")

+ h("NBS subsidy for Kharif 2026 (Cabinet, 8 April)")
+ p("The Cabinet approved <b>Nutrient Based Subsidy</b> rates for phosphatic and potassic (P&amp;K) fertilisers for <b>Kharif 2026 (1 April – 30 September)</b>, "
    "costing about <b>₹41,534 crore</b> — about ₹4,317 crore more than Kharif 2025 (₹37,216 crore). It covers <b>28 grades</b> of P&amp;K fertilisers, including DAP.")
+ table(["Nutrient", "Subsidy (₹ per kg)"],
  ["Nitrogen (N)", "47.32"], ["Phosphate (P)", "52.76"], ["Potash (K)", "2.38"], ["Sulphur (S)", "3.16"])
+ ul("NBS has run since <b>1 April 2010</b> (Department of Fertilizers, Ministry of Chemicals and Fertilizers); urea is outside NBS and has a fixed MRP.",
     "DAP's MRP stays ₹1,350 per 50-kg bag, with a special package of ₹3,500 per tonne for companies.",
     "Total fertiliser subsidy for 2026-27 (NBS + urea) is about ₹1.71 lakh crore.")

+ h("Wetlands, wildlife and climate")
+ ul("<b>Shekha Jheel Bird Sanctuary</b> (Aligarh, UP) became India's <b>99th Ramsar site</b>; it lies on the Central Asian Flyway. (Tamil Nadu still has the most Ramsar sites.)",
     "<b>Kuno National Park</b> (MP): India-born cheetah <b>KGP12</b> (daughter of Gamini) gave birth to four cubs in the wild — the first wild birth by an India-born cheetah since Project Cheetah began (Sept 2022).",
     "A <b>Great Indian Bustard</b> chick hatched in <b>Kutch</b> (Gujarat) after a decade, using the 'jumpstart' method (egg from the Rajasthan breeding centre placed in a wild nest).",
     "Blackbuck reintroduced in <b>Barnawapara</b> sanctuary (Chhattisgarh); a female black panther came to Visakhapatnam zoo.",
     "25 <b>Himalayan griffon vultures</b> died in <b>Dudhwa</b> Tiger Reserve (UP), suspected poisoning.",
     "<b>IUCN</b> listed the <b>Emperor penguin</b> as <b>Endangered</b> (sea-ice loss).",
     "Supreme Court warned MP, Rajasthan and UP over illegal sand mining in the <b>National Chambal Gharial Sanctuary</b> (home to most wild gharials).",
     "India <b>submitted its NDC for 2031–35</b> to the UNFCCC on 27 April and <b>withdrew its bid to host COP33</b> (2028).",
     "Six women won the <b>Goldman Environmental Prize 2026</b> — the first all-female line-up.",
     "First assessment 'State of India's Bats' and a study that India's forests could store much more carbon by 2100.")

+ h("Agriculture and food")
+ ul("Gas supplies to fertiliser plants improved after Iran declared Hormuz open (17 April), but shipping stayed disrupted until the US–Iran peace deal in mid-June 2026.",
     "<b>FSSAI</b> banned the use of <b>ashwagandha leaves</b> in supplements (15 April).",
     "Defence Minister Rajnath Singh opened the 'Unnat Krishi Mahotsav' farm-technology fair (11 April).",
     "<b>Poshan Pakhwada</b> (8th edition) on nutrition began 8 April.")
+ trap("NBS covers <b>P&amp;K</b> fertilisers (and from 2026 ammonium sulphate), <b>not urea</b>. Shekha Jheel is in <b>Uttar Pradesh</b> (Aligarh). "
       "The first wild birth by an <b>India-born</b> cheetah was at <b>Kuno</b>, not Gandhi Sagar.")
+ key("NBS Kharif 2026 — Cabinet 8 Apr, ~₹41,534 cr, 1 Apr–30 Sep; N 47.32, P 52.76, K 2.38, S 3.16 ₹/kg; 28 grades; "
      "Shekha Jheel (Aligarh) 99th Ramsar site — UP has most (12); KGP12 cubs at Kuno; GIB chick in Kutch (jumpstart); Emperor penguin Endangered; "
      "NDC submitted 27 Apr; COP33 bid withdrawn; FSSAI bans ashwagandha leaves in supplements.",
      "Most likely to be asked")
)),

S("c-apr-people", "April 2026 — Awards, Appointments, Deaths and Books", (
plain("April's big change was at <b>NITI Aayog</b>. The <b>Templeton Prize</b> went to Cambridge palaeontologist Simon Conway Morris. "
      "India lost the legendary singer <b>Asha Bhosle</b> and photographer <b>Raghu Rai</b>.")

+ h("Awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Templeton Prize 2026</b>", "<b>Simon Conway Morris</b> (UK)", "Announced 21 April; Cambridge evolutionary palaeobiologist (Burgess Shale, 'convergent evolution'); about $1.4 million. 2025: Patriarch Bartholomew"],
  ["Laureus World Sports Awards", "<b>Carlos Alcaraz</b> and <b>Aryna Sabalenka</b>", "Sportsman and Sportswoman of the Year; Team: Paris Saint-Germain"],
  ["Goldman Environmental Prize 2026", "Six women", "First all-female group"],
  ["US Army War College Hall of Fame", "<b>Gen Upendra Dwivedi</b>", "Then Army Chief"],
  ["President's Police Colour", "Odisha Police", "Highest honour for a police force"])

+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["<b>Vice-Chairperson, NITI Aayog</b>", "<b>Ashok Kumar Lahiri</b>", "24 April; replaced Suman K. Bery"],
  ["Full-time members, NITI Aayog", "Rajiv Gauba, K.V. Raju, Gobardhan Das, M. Srinivas, Abhay Karandikar", "24 April"],
  ["<b>Vice Chief of Army Staff</b>", "<b>Lt Gen Dhiraj Seth</b>", "1 April (Army Chief from 30 June)"],
  ["GOC-in-C, Western / Southern / Eastern Command", "Lt Gen Pushpendra Pal Singh / Sandeep Jain / V.M.B. Krishnan", "1 April"],
  ["High Commissioner to <b>Bangladesh</b>", "Dinesh Trivedi (IFS)", "—"],
  ["Secretary, Information and Broadcasting", "Chanchal Kumar", "—"],
  ["CMD, <b>BPCL</b> / CMD, <b>POWERGRID</b>", "Sanjay Khanna / Burra Vamsi Rama Mohan", "—"],
  ["MD &amp; CEO, <b>Yes Bank</b>", "Vinay Muralidhar Tonse", "From 6 April (replaced Prashant Kumar)"],
  ["Chair, NASSCOM", "Srikanth Velamakanni", "—"],
  ["Chair, BCCI men's selection committee", "Ajit Agarkar", "Reappointed"],
  ["Chair, BWF Athletes' Commission", "<b>P.V. Sindhu</b>", "Gets a vote on the BWF Council"],
  ["President of <b>Myanmar</b>", "<b>Min Aung Hlaing</b>", "Elected 3 April"],
  ["Prime Minister-elect of <b>Hungary</b>", "<b>Péter Magyar</b>", "Won 12 April"])

+ h("Deaths")
+ table(["Person", "Known for"],
  ["<b>Asha Bhosle</b> (92), 12 April", "Legendary playback singer; <b>Dadasaheb Phalke Award (2000)</b>, Padma Vibhushan (2008); sister of Lata Mangeshkar; among the most-recorded singers"],
  ["<b>Raghu Rai</b> (83), 26 April", "Photojournalist; Padma Shri (1971); Magnum Photos member; Bhopal gas tragedy pictures"],
  ["<b>Mohsina Kidwai</b> (94), 8 April", "Former Union Minister; Rajya Sabha MP from Chhattisgarh"],
  ["<b>Col Sonam Wangchuk</b> (retd)", "<b>Maha Vir Chakra</b>, Kargil 1999; the 'Lion of Ladakh'"],
  ["Nadendla Bhaskara Rao (90)", "Former Andhra Pradesh CM; TDP co-founder"],
  ["Jim Whittaker", "First American to climb Everest (1963)"],
  ["Oscar Schmidt", "Brazilian basketball great"])

+ h("Books")
+ table(["Book", "Author", "Note"],
  ["<i>Tides of Time: Bharat's History through Murals in Parliament</i>", "<b>Sudha Murty</b>", "Released by Vice-President C.P. Radhakrishnan, 1 April, Samvidhan Sadan"],
  ["<i>The Curious and the Classified</i>", "Gen <b>M.M. Naravane</b> (former Army Chief)", "—"],
  ["<i>A Road Well Travelled</i>", "R.K. Raghavan (former CBI Director)", "Autobiography"])
+ trap("Asha Bhosle won the Phalke Award in <b>2000</b>; Lata Mangeshkar in 1989. The Templeton Prize is for science-and-spiritual questions, "
       "not literature. NITI's VC is Lahiri; its CEO from August is Anurag Jain.")
+ key("NITI VC Ashok Kumar Lahiri (24 Apr, replaced Suman Bery); VCOAS Dhiraj Seth (1 Apr); Templeton — Simon Conway Morris (21 Apr); "
      "Laureus — Alcaraz &amp; Sabalenka; P.V. Sindhu BWF Athletes' Commission chair; Asha Bhosle died 12 Apr (Phalke 2000); Raghu Rai died 26 Apr; "
      "Col Sonam Wangchuk MVC died; Sudha Murty's <i>Tides of Time</i>; Naravane's <i>The Curious and the Classified</i>.",
      "Most likely to be asked")
)),

S("c-apr-sports", "April 2026 — Sports", (
plain("April was <b>IPL</b> month (RCB went on to retain the title on 31 May). Indian athletes did well in chess, long jump and shooting, "
      "and Karnataka won the first <b>Khelo India Tribal Games</b>.")
+ table(["Event", "Result / news"],
  ["<b>Khelo India Tribal Games</b> (1st edition, Chhattisgarh, ended 6 April)", "<b>Karnataka</b> topped the medal table"],
  ["IPL 2026", "<b>Bhuvneshwar Kumar</b> became the first fast bowler to take <b>200 IPL wickets</b>; Virat Kohli first to 4,000 runs in IPL run-chases"],
  ["ICC Players of the Month (March)", "<b>Sanju Samson</b> and <b>Amelia Kerr</b> (NZ)"],
  ["Wisden Leading Cricketers", "Mitchell Starc and <b>Deepti Sharma</b>"],
  ["Chess", "<b>Aronyak Ghosh</b> — India's <b>95th Grandmaster</b>"],
  ["Athletics", "<b>Murali Sreeshankar</b> won at the Indian Athletics Series with 8.15 m (long jump)"],
  ["Shooting (junior)", "Palak Gulia and Mukesh Nelavalli — gold with a junior world record, 10 m air pistol mixed team"],
  ["Cue sports", "<b>Pankaj Advani</b> won his first National 9-Ball Pool title (Ludhiana)"],
  ["Squash", "Suraj Kumar Chand won the HCL PSA Challenger, Chennai"],
  ["Honours", "Stands named after <b>Rahul Dravid</b> and <b>Anil Kumble</b> at Chinnaswamy Stadium, Bengaluru"],
  ["Retirements", "Viktor Axelsen (Denmark, two-time Olympic badminton champion); Rassie van der Dussen (South Africa)"],
  ["Hosting", "<b>Goa</b> to host the SAFF Women's Championship 2026; FIFA picked India for its Women's Development Programme"])
+ note("Later results to remember: IPL 2026 — RCB beat Gujarat Titans (31 May, Ahmedabad); FIFA World Cup 2026 — Spain.")
+ trap("Aronyak Ghosh is the <b>95th</b> GM (Mayank Chakraborty, March, was the 94th). Bhuvneshwar is the first <b>fast bowler</b> to 200 IPL wickets "
       "(Yuzvendra Chahal, a spinner, got there first overall).")
+ key("Khelo India Tribal Games 1st — Chhattisgarh, Karnataka top; Bhuvneshwar first pacer to 200 IPL wickets; Aronyak Ghosh 95th GM; "
      "Sreeshankar 8.15 m; ICC POTM March — Samson &amp; Amelia Kerr; Wisden — Starc &amp; Deepti Sharma; Axelsen retired; Goa hosts SAFF Women's 2026.",
      "Most likely to be asked")
)),

S("c-apr-days", "April 2026 — Important Days", (
plain("April days often asked: <b>World Health Day (7)</b>, <b>Earth Day (22)</b>, <b>Civil Services Day (21)</b>, <b>Panchayati Raj Day (24)</b>, "
      "<b>Malaria Day (25)</b>, <b>Ambedkar Jayanti (14)</b> and <b>National Maritime Day (5)</b>.")
+ table(["Date", "Day", "2026 theme / note"],
  ["1 April", "<b>Odisha Day (Utkal Divas)</b>", "Odisha province formed 1936 — first state formed on a linguistic basis"],
  ["2 April", "World Autism Awareness Day", "'Autism and Humanity – Every Life Has Value'"],
  ["4 April", "International Day for Mine Awareness", "—"],
  ["5 April", "<b>National Maritime Day</b> (63rd)", "SS Loyalty's voyage, Mumbai to London, 1919; first observed 1964"],
  ["6 April", "Day of Sport for Development and Peace", "UN"],
  ["7 April", "<b>World Health Day</b>", "WHO founded 7 April 1948"],
  ["10 April", "World Homoeopathy Day", "Birth anniversary of Samuel Hahnemann; 'Homoeopathy for Sustainable Health'"],
  ["11 April", "National Safe Motherhood Day", "Birth anniversary of Kasturba Gandhi"],
  ["12 April", "International Day of Human Space Flight", "Yuri Gagarin, 1961"],
  ["13 April", "Jallianwala Bagh (1919) remembrance; Baisakhi", "Khalsa founded by Guru Gobind Singh, 1699"],
  ["14 April", "<b>Ambedkar Jayanti</b> (135th)", "B.R. Ambedkar born 1891, Mhow"],
  ["17 April", "World Haemophilia Day", "'Diagnosis: First Step to Care'"],
  ["18 April", "World Heritage Day", "ICOMOS"],
  ["21 April", "<b>National Civil Services Day</b> (18th)", "Sardar Patel's 'steel frame' speech, 1947; PM's Awards for Excellence in Public Administration"],
  ["22 April", "<b>Earth Day</b>", "'<b>Our Power, Our Planet</b>'; first Earth Day 1970"],
  ["23 April", "World Book and Copyright Day", "UNESCO"],
  ["24 April", "<b>National Panchayati Raj Day</b>", "73rd Amendment in force 24 April 1993; Panchayat Advancement Index 2.0 released"],
  ["24–30 April", "World Immunisation Week", "'For every generation, vaccines work'"],
  ["25 April", "<b>World Malaria Day</b>", "'Driven to End Malaria: Now We Can. Now We Must.'"],
  ["26 April", "World Intellectual Property Day", "'IP and Sports: Ready, Set, Innovate'"],
  ["28 April", "World Day for Safety and Health at Work", "ILO"],
  ["29 April", "International Dance Day", "—"])
+ trap("Civil Services Day is <b>21 April</b> (Patel, 1947); Panchayati Raj Day is <b>24 April</b> (73rd Amendment in force, 1993). "
       "National Maritime Day (5 April) honours the SS Loyalty, 1919.")
+ key("Odisha Day 1 Apr (1936); Maritime Day 5 Apr (SS Loyalty 1919); World Health Day 7 Apr; Homoeopathy Day 10 Apr; Ambedkar Jayanti 14 Apr; "
      "Civil Services Day 21 Apr; Earth Day 22 Apr ('Our Power, Our Planet'); Panchayati Raj Day 24 Apr; Malaria Day 25 Apr; IP Day 26 Apr ('IP and Sports').",
      "Most likely to be asked")
)),
]

PARTS = [("March 2026", "March", MAR_SECTIONS), ("April 2026", "April", APR_SECTIONS)]
