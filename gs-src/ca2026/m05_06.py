"""Current affairs, May and June 2026 (notes/current-affairs-2026.html).

Researched 3 Dec 2026. Main sources: PIB releases (read from pib.gov.in, day-by-day lists for 1 May – 30 June 2026),
RBI press releases (policy of 5 June, Central Board of 22 May), MoSPI press notes (GDP 5 June, CPI, IIP), Wikipedia
pages for results abroad and sports (IPL 2026, French Open, Norway Chess, G7 Évian, UNGA 81st session, Peru and
Colombia elections), and monthly compilations (The Cavalier PIB compendium, Adda247 Hindu Review June 2026,
LawPrep) used only as leads. Items that could not be confirmed were left out.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table


# ---------------------------------------------------------------------------------------------------------------
# MAY 2026
# ---------------------------------------------------------------------------------------------------------------

MAY_SECTIONS = [

S("c-may-national", "May 2026 — National", (
plain("May 2026 was <b>election-results month</b>: votes for five Assemblies were counted on <b>4 May</b>, and the BJP formed its "
      "first government in <b>West Bengal</b>, actor <b>Vijay</b>'s TVK took power in <b>Tamil Nadu</b>, and the Congress-led UDF returned in "
      "<b>Kerala</b>. The Cabinet decided to add four Supreme Court judges, the <b>NEET-UG</b> exam was cancelled after a paper leak, "
      "and the new rural jobs law (VB–G RAM G) was notified to start on 1 July.")
+ h("Assembly election results — 4 May 2026")
+ p("Counting for <b>West Bengal, Tamil Nadu, Kerala, Assam and Puducherry</b> took place on 4 May. Three results changed the map: the "
    "<b>BJP</b> won West Bengal for the first time, ending 15 years of Trinamool Congress (TMC) rule; the new party <b>TVK</b> "
    "(Tamilaga Vettri Kazhagam) of actor Vijay became the largest party in Tamil Nadu, pushing the DMK out of power; and the "
    "Congress-led <b>UDF</b> ended 10 years of LDF rule in Kerala. The NDA kept <b>Assam</b> and <b>Puducherry</b>. In West Bengal, "
    "Chief Minister Mamata Banerjee lost her own seat, <b>Bhabanipur</b>, to Suvendu Adhikari.")
+ table(["State (seats)", "Result", "New Chief Minister (oath)"],
  ["<b>West Bengal</b> (294)", "BJP about 206, TMC about 80", "<b>Suvendu Adhikari</b> (BJP) — <b>first BJP CM</b> of the state; 9 May, Brigade Parade Ground, Kolkata; oath given by Governor <b>R.N. Ravi</b>"],
  ["<b>Tamil Nadu</b> (234; majority 118)", "TVK 108 (largest party, short of a majority), DMK 59, AIADMK 47", "<b>C. Joseph Vijay</b> (TVK) — 10 May; first non-Dravidian-party government in about 60 years"],
  ["<b>Kerala</b> (140; majority 71)", "UDF 89 (Congress 63), LDF 35", "<b>V.D. Satheesan</b> (Congress) — 18 May"],
  ["<b>Assam</b> (126; majority 64)", "NDA 102; BJP alone 82 — its first majority on its own in Assam", "<b>Himanta Biswa Sarma</b> — second term, 12 May, Khanapara (Guwahati); third straight NDA win"],
  ["<b>Puducherry</b> (30 elected)", "NDA (AINRC + BJP) kept power", "<b>N. Rangaswamy</b> (AINRC) — 13 May, fifth term"])
+ ul("The Governor appoints the Chief Minister — <b>Article 164</b>. Elections are run by the Election Commission — <b>Article 324</b>.",
     "Puducherry is a Union Territory <b>with</b> a legislature (Article 239A); Delhi and Jammu &amp; Kashmir are the other two.",
     "On 14 May the Election Commission announced <b>Phase III of the Special Intensive Revision (SIR)</b> of voter lists and asked parties to name Booth Level Agents.")
+ h("NEET-UG 2026 cancelled — re-exam on 21 June")
+ p("The <b>National Testing Agency (NTA)</b> cancelled the NEET-UG medical entrance exam held on <b>3 May</b> after questions leaked "
    "(12 May). On 25 May Education Minister <b>Dharmendra Pradhan</b> wrote to all Chief Ministers to help hold a safe <b>re-exam on "
    "21 June 2026</b>; the Cabinet Secretary personally reviewed the arrangements. The leak led to student protests in June.")
+ h("Supreme Court to get four more judges (Cabinet, 5 May)")
+ p("The Cabinet approved the <b>Supreme Court (Number of Judges) Amendment Bill, 2026</b> to raise the number of judges from "
    "<b>33 to 37, not counting the Chief Justice</b> — so the full strength becomes <b>38</b>. The aim is faster disposal of cases.")
+ ul("Article 124(1): the Constitution began with a CJI and 7 judges; Parliament can raise the number by law.",
     "Past increases under the 1956 Act: 10 (1956) → 13 (1960) → 17 (1977) → 25 (1986) → 30 (2008) → 33 (2019).")
+ h("Census 2027 field work begins")
+ p("On <b>1 May</b> the <b>houselisting</b> phase of Census 2027 began in Andhra Pradesh, Arunachal Pradesh, Haryana, Chandigarh, Madhya "
    "Pradesh and Chhattisgarh, and later in other states. For the first time people could <b>count themselves online "
    "(self-enumeration)</b>; about 82 lakh households had used it by 1 May. Census data is kept secret under the <b>Census Act, 1948</b>.")
+ h("VB–G RAM G Act to replace MGNREGA from 1 July")
+ p("On <b>11 May</b> the government notified that the <b>Viksit Bharat – Guarantee for Rozgar and Ajeevika Mission (Gramin) "
    "[VB–G RAM G] Act, 2025</b> will start on <b>1 July 2026</b>. It guarantees <b>125 days</b> of work a year (MGNREGA gave 100), with "
    "<b>₹95,692 crore</b> allocated. Old job cards stay valid.")
+ h("Other national news")
+ table(["Date", "Event"],
  ["1–2 May", "India's first <b>Multi-Lane Free Flow (MLFF)</b> barrier-less toll at Chorayasi plaza, NH-48 (Surat–Bharuch), Gujarat — cameras read number plates and FASTag, so vehicles do not stop"],
  ["2 May", "<b>R. Balasubramaniam</b> and <b>Joram Aniya</b> appointed full-time Members of NITI Aayog; <b>Cell Broadcast System</b> for disaster alerts on phones launched"],
  ["7 May", "First anniversary of <b>Operation Sindoor</b> (launched 7 May 2025)"],
  ["9 May", "Three <b>Jan Suraksha</b> schemes (PMSBY, PMJJBY, Atal Pension Yojana) completed 11 years"],
  ["10 May", "<b>PMGSY-IV</b> (rural roads) launched from Bhairunda, Sehore (MP) by Shivraj Singh Chouhan"],
  ["11 May", "<b>Somnath Amrut Mahotsav</b> — 75 years since the restored Somnath temple (Gujarat) was inaugurated on 11 May 1951; PM attended"],
  ["16 May", "<b>Sikkim's 51st Statehood Day</b> (22nd state, 16 May 1975, 36th Amendment); Vice-President C.P. Radhakrishnan attended"],
  ["26 May", "<b>High-Level Committee on Demographic Change</b> set up under Justice Prakash Prabhakar Navlekar (retd) to study illegal immigration"],
  ["27 May", "Women's share in the <b>IAS</b> reached a record <b>41%</b>"],
  ["28 May", "<b>Insolvency and Bankruptcy Code</b> (2016) completed 10 years; recovery over ₹4 lakh crore"],
  ["29 May", "<b>NFHS-6</b> (2023-24) released — see box below"])
+ h("NFHS-6 — the national health survey (29 May)")
+ p("Done by <b>IIPS Mumbai</b> for the Health Ministry in 2023-24 across 6.79 lakh households in 715 districts. Key results: "
    "<b>total fertility rate 2.0</b>; institutional (hospital) deliveries <b>90.6%</b>; full immunisation 83.8% → <b>87.1%</b>; "
    "stunting in children under five 35.5% → <b>29.3%</b>; severe wasting 7.7% → 5.2%.")
+ trap("The judge strength goes to <b>37 + the CJI = 38</b>, not 37 in all. West Bengal's first BJP CM is <b>Suvendu Adhikari</b>; Tamil Nadu's CM is "
       "<b>Vijay of TVK</b> — not DMK or AIADMK. VB–G RAM G was <b>notified</b> in May but <b>starts on 1 July</b>.")
+ key("Results 4 May; WB — Suvendu Adhikari (first BJP CM, 9 May); TN — Vijay (TVK, 108 of 234, 10 May); Kerala — V.D. Satheesan (UDF 89, 18 May); "
      "Assam — Himanta (second term, NDA 102, 12 May); Puducherry — Rangaswamy (fifth term); SC judges 33→37 + CJI; NEET-UG cancelled, re-exam 21 June; "
      "Census 2027 houselisting from 1 May with self-enumeration; VB–G RAM G 125 days from 1 July; NFHS-6 TFR 2.0, stunting 29.3%.",
      "Most likely to be asked")
)),

S("c-may-economy", "May 2026 — Economy, Banking and Business", (
plain("The RBI gave the government a <b>record surplus of ₹2.87 lakh crore</b>. The Cabinet launched <b>ECLGS 5.0</b> to help firms hurt by "
      "the West Asia war, approved two more chip units and a coal gasification scheme, and public sector banks posted record profits. "
      "Retail inflation on the new 2024 base stayed low at <b>3.48%</b> (April).")
+ h("RBI surplus transfer — 22 May")
+ p("At its <b>623rd meeting</b> in Mumbai, the RBI Central Board under Governor <b>Sanjay Malhotra</b> approved a surplus transfer of "
    "<b>₹2,86,588 crore</b> to the Central Government for 2025-26 — the highest ever. It also put <b>₹1,09,380 crore</b> into the "
    "<b>Contingent Risk Buffer (CRB)</b> and kept the CRB at <b>6.5%</b> of its balance sheet (the allowed range is 4.5–7.5% under the "
    "Economic Capital Framework). The RBI balance sheet grew 20.6% to about ₹92 lakh crore.")
+ ul("The RBI's accounting year now runs April–March (changed from July–June in 2020-21).",
     "The surplus goes to the government under <b>Section 47 of the RBI Act, 1934</b>.")
+ h("ECLGS 5.0 — credit help in the West Asia crisis (Cabinet, 5 May)")
+ p("The <b>Emergency Credit Line Guarantee Scheme 5.0</b> aims at <b>₹2.55 lakh crore</b> of extra credit, including <b>₹5,000 crore for "
    "airlines</b>. The government (through <b>NCGTC</b> — National Credit Guarantee Trustee Company) guarantees <b>100%</b> of such loans "
    "for MSMEs and <b>90%</b> for other firms and airlines, with no guarantee fee. Firms can borrow up to 20% of their peak working "
    "capital. ECLGS first came in 2020 during Covid.")
+ h("RBI — people and agreements")
+ table(["Date", "Item"],
  ["4 May", "<b>Rohit Jain</b> (Executive Director) took charge as <b>RBI Deputy Governor</b> for 3 years. Other DGs: Swaminathan J, Poonam Gupta, S.C. Murmu"],
  ["5 May", "RBI and the <b>State Bank of Vietnam</b> signed an MoU on digital payments (during the Vietnam President's visit)"],
  ["10 May", "RBI–<b>European Central Bank</b> MoU signed in Basel (at the BIS meetings) by Sanjay Malhotra and Christine Lagarde; updates the 2015 MoU"],
  ["25 May", "Expert committee on a <b>Quantum Secure and Adaptive Financial Ecosystem (Q-SAFE)</b>, convener Prof. Anil Prabhakar (IIT Madras) — to prepare banks for quantum threats to encryption"],
  ["29 May", "RBI Annual Report 2025-26 released"])
+ h("Data released in May")
+ table(["Indicator", "Figure"],
  ["CPI inflation, April 2026 (base <b>2024=100</b>)", "<b>3.48%</b>; food inflation 4.20%"],
  ["Exports, April 2026", "Total (goods + services) <b>$80.80 billion</b> (+13.6%); goods $43.56 billion"],
  ["Unemployment (PLFS monthly), April 2026", "Labour force participation 55.0%; urban unemployment 6.6%"],
  ["Scheduled commercial banks, 2025-26", "Credit growth <b>15.9%</b>"],
  ["Public sector banks, 2025-26", "Record net profit <b>₹1.98 lakh crore</b> (4th straight profitable year); gross NPA <b>1.93%</b>, net NPA 0.39% — lowest ever"],
  ["IIP base year", "Expert committee report (25 May): IIP to move from 2011-12 to <b>2022-23</b> (done on 1 June)"])
+ h("Cabinet decisions on industry")
+ table(["Decision", "Details"],
  ["Two semiconductor units (5 May)", "₹3,936 crore, both in <b>Gujarat</b>: <b>Crystal Matrix</b> (Dholera) — India's first commercial <b>Mini/Micro-LED display</b> plant on <b>GaN (gallium nitride)</b>; <b>Suchi Semicon</b> (Surat) — chip packaging (OSAT). India Semiconductor Mission now has 12 approved projects"],
  ["Ship repair facility, <b>Vadinar</b> (Gujarat) (5 May)", "₹1,570 crore by Deendayal Port Authority and Cochin Shipyard; can repair ships up to <b>300 m</b> (India could not repair ships over 230 m)"],
  ["<b>Coal/lignite gasification</b> scheme (13 May)", "<b>₹37,500 crore</b>; incentive up to 20% of plant cost (max ₹5,000 crore a project); about 75 million tonnes to be gasified; national target <b>100 MT by 2030</b>. Gasification makes syngas for urea, ammonia, methanol — cutting imports"],
  ["Nagpur airport (13 May)", "Run by <b>GMR</b> under PPP for 30 years — part of the MIHAN cargo hub"])
+ h("Business and trade")
+ ul("<b>16 May</b>: Dutch chip-machine maker <b>ASML</b> signed with <b>Tata Electronics</b> to support India's first front-end chip fab at <b>Dholera</b> (PM Modi and Dutch PM Rob Jetten present).",
     "<b>15 May</b>: <b>Rajasthan's first semiconductor plant</b> (Sahasra Semiconductors, Bhiwadi) inaugurated.",
     "<b>29 May</b>: NITI Aayog released India's first 10-year semiconductor roadmap, <b>'Future of India's Semiconductor Industry'</b>.",
     "<b>12 May</b>: <b>Bharat Maritime Insurance Pool</b> of <b>$1.5 billion</b> launched, with a government guarantee of $1.4 billion, to insure ships when global insurers pull back.",
     "<b>Trade talks</b>: India–Canada CEPA second round (4–8 May, New Delhi); Piyush Goyal in Ottawa (late May), target <b>$50 billion</b> trade; India–Korea CEPA upgrade, 12th round (New Delhi).",
     "<b>Exports</b>: first ODOP honey export (20 tonnes) from <b>Baksa, Assam to the USA</b> (APEDA); the EU put India back on its list for aquaculture exports from September 2026.",
     "<b>30 May</b>: customs duty on <b>cotton imports</b> waived from 1 June to 31 Oct 2026; export levies notified on petrol, diesel and ATF.",
     "<b>Kimberley Process</b> (stops 'blood diamond' trade, 2003): India is <b>chair for 2026</b>; mid-year meeting in <b>Mumbai, 11–14 May</b>.",
     "<b>Asian Productivity Organization</b>: India (APO chair) hosted the 68th Governing Body meeting, Bharat Mandapam, 20–22 May.",
     "<b>1 May</b>: the <b>UAE left OPEC</b> (and OPEC+) — OPEC now has 11 members.")
+ trap("The RBI <b>surplus</b> (₹2.87 lakh crore, to the government) is different from the amount kept in the <b>CRB</b> (₹1.09 lakh crore, kept by the RBI). "
       "In May, CPI was on the new <b>2024</b> base, but WPI was still on 2011-12 (it changed in June).")
+ key("RBI surplus ₹2,86,588 crore (record, 22 May, 623rd board meeting); CRB 6.5%; ECLGS 5.0 ₹2.55 lakh crore, 100% MSME/90% others, NCGTC; "
      "Rohit Jain RBI DG (4 May); CPI April 3.48% (base 2024); PSB profit ₹1.98 lakh crore, GNPA 1.93%; Crystal Matrix (GaN Mini/Micro-LED, Dholera) and Suchi Semicon; "
      "coal gasification ₹37,500 crore, 100 MT by 2030; Vadinar ship repair; ASML–Tata (Dholera fab); UAE quit OPEC; India chairs Kimberley Process 2026.",
      "Most likely to be asked")
)),

S("c-may-intl", "May 2026 — International", (
plain("PM Modi toured <b>Europe</b> (15–20 May): UAE, Netherlands, Sweden, Norway (3rd India–Nordic Summit) and Italy, and received "
      "Sweden's and Norway's highest honours and the <b>FAO Agricola Medal</b>. India hosted the Presidents of <b>Vietnam</b> and <b>Cyprus</b>. "
      "The <b>WHO declared Ebola</b> a global health emergency. The background to all this was the <b>West Asia war</b> (US and Israel "
      "against Iran, from 28 Feb 2026), which disrupted oil and gas through the Strait of Hormuz.")
+ h("Vietnam President To Lam's State visit — 5–7 May")
+ p("<b>To Lam</b> (General Secretary of Vietnam's Communist Party and President) visited India. Ties were raised to an "
    "<b>Enhanced Comprehensive Strategic Partnership</b>; a new trade target of <b>$25 billion by 2030</b> was set; Vietnam joined the "
    "<b>Indo-Pacific Oceans Initiative (IPOI)</b>. The RBI and Vietnam's central bank signed a payments MoU.")
+ ul("IPOI was launched by India at the East Asia Summit in Bangkok, 2019. India and Vietnam became Comprehensive Strategic Partners in 2016.")
+ h("PM Modi's visits — 15 to 20 May")
+ table(["Country (date)", "Main outcomes"],
  ["<b>UAE</b> (15 May)", "Met President Mohamed bin Zayed; condemned attacks on the UAE; ADNOC may store up to <b>30 million barrels</b> of crude in India's strategic reserves (Visakhapatnam; new site Chandikol, Odisha); <b>Strategic Defence Partnership</b> framework; IOCL–ADNOC LPG deal"],
  ["<b>Netherlands</b> (16–17 May)", "PM's second visit; ties raised to a <b>Strategic Partnership</b> with a Roadmap 2026–2030; Leiden University returned the 11th-century <b>Chola copper plates</b> (Anaimangalam plates, 24 plates); ASML–Tata chip pact"],
  ["<b>Sweden</b> (17–18 May, Gothenburg)", "Ties raised to a <b>Strategic Partnership</b> with PM Ulf Kristersson; PM received the <b>Royal Order of the Polar Star, Commander Grand Cross</b> from Crown Princess Victoria — first Asian leader to get it"],
  ["<b>Norway</b> (18–19 May, Oslo)", "<b>3rd India–Nordic Summit</b>, 19 May (Denmark, Finland, Iceland, Norway, Sweden) — <b>Green Technology and Innovation Strategic Partnership</b>; PM received the <b>Grand Cross of the Royal Norwegian Order of Merit</b> from King Harald V"],
  ["<b>Italy</b> (19–20 May, Rome)", "Ties raised to a <b>Special Strategic Partnership</b> with PM Giorgia Meloni; trade goal <b>€20 billion by 2029</b>; PM received the <b>FAO Agricola Medal</b> from FAO chief Qu Dongyu (20 May)"])
+ ul("The India–Nordic Summit format began in <b>2018</b> (Stockholm). The FAO is based in <b>Rome</b>.")
+ h("Visitors to India")
+ table(["Date", "Visit"],
  ["14 May", "Russian Foreign Minister <b>Sergei Lavrov</b> met PM Modi"],
  ["mid-May", "Chile's Foreign Minister Francisco Pérez Mackenna led a delegation (Chile is a copper and lithium supplier)"],
  ["20–23 May", "Cyprus President <b>Nikos Christodoulides</b> on a State visit — ties raised to a <b>Strategic Partnership</b>; Cyprus held the EU Council presidency"],
  ["late May", "Australian Foreign Minister <b>Penny Wong</b> met PM Modi"])
+ h("World health and trade")
+ ul("<b>Ebola</b>: on <b>17 May</b> the WHO declared the <b>Bundibugyo-strain</b> Ebola outbreak in <b>DR Congo and Uganda</b> a "
     "<b>Public Health Emergency of International Concern (PHEIC)</b> — its highest alert under the International Health Regulations (2005). "
     "Africa CDC declared a continental emergency. India advised against travel to DR Congo, Uganda and South Sudan.",
     "<b>79th World Health Assembly</b>, Geneva — India's delegation led by Health Minister J.P. Nadda.",
     "<b>22 May</b>: India and <b>Ethiopia</b> signed the bilateral protocol for Ethiopia's entry into the <b>WTO</b> (Geneva).",
     "<b>ITU</b>: India will host the ITU <b>Plenipotentiary Conference 2030</b> (decided at the ITU Council, Geneva, April–May 2026).",
     "India became <b>chair of the Common Criteria Development Board (CCDB)</b>, April 2026–April 2028 (IT security standards).",
     "<b>21 May</b>: the first <b>International Big Cat Alliance (IBCA) Summit</b> (planned for 1 June, New Delhi) and the <b>4th India–Africa Forum Summit</b> were <b>postponed</b>.")
+ h("BRICS meetings in India (India chairs BRICS in 2026)")
+ ul("Employment Working Group, Thiruvananthapuram (6–7 May); Youth Entrepreneurship, Indore; Justice Ministers (on mediation); first Tourism Working Group (virtual); ICT working group.",
     "India's BRICS theme 2026: <b>'Building for Resilience, Innovation, Cooperation and Sustainability'</b>. BRICS now has 11 members.")
+ h("Elections and new leaders abroad (May)")
+ table(["Country", "Result"],
  ["<b>Iraq</b>", "<b>Ali Falih Kadhim al-Zaidi</b> became Prime Minister (16 May)"],
  ["<b>Uganda</b>", "Presidential swearing-in; India sent minister Jayant Chaudhary as Special Envoy"],
  ["<b>Bahamas</b>", "PM <b>Philip Davis</b> won a second term (12 May)"],
  ["<b>Cyprus</b>", "Democratic Rally (DISY) won most seats in the parliamentary election (24 May)"],
  ["<b>Slovenia</b>", "<b>Janez Janša</b> elected Prime Minister (late May)"],
  ["<b>Malta</b>", "PM <b>Robert Abela</b>'s Labour Party won a fourth straight term (30 May)"],
  ["<b>Colombia</b>", "First round of the presidential election, 31 May — runoff in June"])
+ trap("Sweden's honour is the <b>Order of the Polar Star</b>; Norway's is the <b>Royal Norwegian Order of Merit</b>; the FAO award is the "
       "<b>Agricola Medal</b>. Italy is a <b>Special</b> Strategic Partner; Vietnam is an <b>Enhanced</b> Comprehensive Strategic Partner. "
       "The IBCA Summit was <b>postponed</b> — it did not take place on 1 June.")
+ key("To Lam visit 5–7 May — Enhanced CSP, $25 bn by 2030, Vietnam joins IPOI; PM tour 15–20 May: UAE, Netherlands (Chola copper plates returned), "
      "Sweden (Order of the Polar Star; Strategic Partnership), Norway (3rd India–Nordic Summit, Oslo, 19 May), Italy (Special Strategic Partnership; FAO Agricola Medal); "
      "Cyprus — Strategic Partnership; WHO Ebola PHEIC 17 May (Bundibugyo, DRC and Uganda); India to host ITU PP-2030; IBCA Summit postponed.",
      "Most likely to be asked")
)),

S("c-may-scitech", "May 2026 — Science, Technology and Defence", (
plain("May was a big month for missile tests: an <b>Agni missile with MIRV</b> (8 May), the <b>TARA</b> glide kit (7 May), a 1,200-second "
      "<b>scramjet</b> run (9 May) and <b>Agni-1</b> (22 May). Private firm <b>GalaxEye</b> launched the world's first <b>OptoSAR</b> "
      "satellite. New chiefs for the tri-services (CDS) and the Navy were named on 9 May.")
+ h("Missile and weapon tests")
+ table(["Date", "Test", "Key facts"],
  ["7 May", "<b>TARA</b> (Tactical Advanced Range Augmentation)", "India's <b>first indigenous glide weapon</b> kit — turns unguided bombs into precision weapons; RCI Hyderabad (DRDO) with IAF; off Odisha"],
  ["8 May", "<b>Advanced Agni with MIRV</b>", "One missile carried <b>several warheads to different targets</b> (Multiple Independently Targeted Re-entry Vehicle); from <b>Dr APJ Abdul Kalam Island</b>, Odisha. First MIRV test: Mission Divyastra (Agni-5), March 2024"],
  ["9 May", "<b>Scramjet combustor</b>", "Actively cooled, full-scale; ran over <b>1,200 seconds</b> at DRDL Hyderabad (700 s in January) — step to hypersonic cruise missiles"],
  ["19 May", "<b>ULPGM-V3</b>", "Drone-launched precision missile, trials done in <b>air-to-ground and air-to-air</b> modes near Kurnool (AP); made with BDL and Adani Defence"],
  ["22 May", "<b>Agni-1</b>", "Short-range ballistic missile; ITR Chandipur, under the Strategic Forces Command"])
+ ul("Abdul Kalam Island was earlier called <b>Wheeler Island</b>. DRDO was set up in <b>1958</b>.")
+ h("New defence chiefs named — 9 May")
+ p("<b>Lt Gen N.S. Raja Subramani</b> (retd), a former Vice Chief of Army Staff (Garhwal Rifles), was named <b>Chief of Defence Staff</b>; "
    "he took over on <b>31 May</b> as the <b>3rd CDS</b> and Secretary, Department of Military Affairs, after Gen <b>Anil Chauhan</b>. "
    "<b>Vice Adm Krishna Swaminathan</b>, a communication and electronic warfare expert, became the <b>27th Chief of the Naval Staff</b> "
    "on <b>31 May</b>, after Adm <b>Dinesh K. Tripathi</b>.")
+ ul("The CDS post was created in 2019; <b>Gen Bipin Rawat</b> was the first CDS (from 1 January 2020).",
     "Vice Adm <b>Ajay Kochhar</b> became the 48th Vice Chief of the Naval Staff (29 May); Vice Adm Sanjay Vatsayan took over Western Naval Command.")
+ h("Ships and the Navy")
+ ul("<b>Mahendragiri</b> — the last of Mazagon Dock's four Project 17A (Nilgiri-class) stealth frigates — delivered by Mazagon Dock on 30 April.",
     "<b>ICGS Achal</b>, an Adamya-class fast patrol vessel built by Goa Shipyard, commissioned into the Coast Guard (9 May).",
     "<b>Sanghmitra</b> (Yard 3039), a Next Generation Offshore Patrol Vessel, launched at GRSE Kolkata (20 May).",
     "<b>IOS Sagar</b> (INS Sunayna, with crew from 16 partner nations) ended its Indian Ocean deployment at Kochi (20 May).",
     "Sail ship <b>INS Sudarshini</b> made its first <b>trans-Atlantic crossing</b>, reaching Antigua (28 May).")
+ h("Exercises")
+ table(["Exercise", "Partners and place"],
  ["<b>CINBAX-II</b>", "India–<b>Cambodia</b>; Kampong Speu, Cambodia, 4–17 May; Indian team from the Maratha Light Infantry; UN peacekeeping drills"],
  ["<b>PRAGATI 2026</b>", "Multinational, <b>12 Indian Ocean Region armies</b>; <b>Umroi, Meghalaya</b>, 20–30 May. PRAGATI = Partnership of Regional Armies for Growth and Transformation in the IOR"],
  ["Defence talks", "10th India–Australia Defence Policy Talks (8 May, New Delhi); 16th India–Singapore Defence Policy Dialogue; first India–Algeria Joint Commission (5 May)"])
+ h("Defence industry")
+ ul("<b>15 May</b>: Rajnath Singh laid foundation stones in <b>Andhra Pradesh</b> for the <b>AMCA</b> (5th-generation stealth fighter) Core Integration and Flight Testing Centre.",
     "<b>21 May</b>: an <b>Indian War Memorial</b> opened at Imjingak, near Seoul, for India's role in the Korean War (1950–53).",
     "Suryakiran Aerobatic Team (Hawk jets, Bidar) completed <b>30 years</b>; DRDO opened a CBRN training centre in Delhi.")
+ h("Space, technology and health")
+ table(["Item", "Details"],
  ["<b>GalaxEye — Mission Drishti</b> (3 May)", "World's first <b>OptoSAR</b> satellite (optical camera + radar together, sees through clouds) and <b>India's largest privately built satellite</b>"],
  ["IMD AI forecasts (12 May)", "First AI-based <b>'Forecast of Monsoon Advance'</b> and a 1-km rainfall forecast pilot for Uttar Pradesh"],
  ["CEL solar line (14 May)", "Central Electronics Ltd's 200 MW solar module line dedicated"],
  ["IndiaAI–ICMR MoU (7 May)", "For responsible AI in health care"],
  ["<b>JANANI</b> platform (7 May)", "Journey of Antenatal, Natal and Neonatal Integrated care — upgrade of the RCH portal, with QR-coded mother-and-child cards"],
  ["<b>SEHAT</b> (11 May)", "ICMR–ICAR mission linking farming, nutrition and health (Science Excellence for Health through Agricultural Transformation)"],
  ["Hydrogen train (27 May)", "India's first indigenous hydrogen fuel-cell train to run on the <b>Jind–Sonipat</b> line (Haryana)"],
  ["IACS Kolkata", "150 years — where C.V. Raman discovered the Raman Effect (Nobel, 1930)"])
+ trap("The <b>third</b> CDS is Raja Subramani (Rawat 1st, Chauhan 2nd). The Navy chief is the <b>27th</b>. TARA is a <b>glide kit</b>, not a missile; "
       "ULPGM is <b>drone-launched</b>.")
+ key("Agni MIRV 8 May (Kalam Island); TARA 7 May — first glide weapon (RCI); scramjet 1,200 s (DRDL); Agni-1 22 May (Chandipur); ULPGM-V3 air-to-air; "
      "CDS Gen N.S. Raja Subramani (3rd, 31 May); Navy Adm Krishna Swaminathan (27th, 31 May); PRAGATI 2026 Umroi (12 nations); CINBAX-II Cambodia; "
      "GalaxEye Drishti — world's first OptoSAR; AMCA centre in AP; Indian War Memorial Seoul.",
      "Most likely to be asked")
)),

S("c-may-env", "May 2026 — Environment and Agriculture", (
plain("For farmers, May brought the <b>sugarcane FRP</b> (₹365, 5 May), the <b>Kharif MSPs for 2026-27</b> (13 May), a <b>₹5,659 crore cotton "
      "mission</b> and a <b>record foodgrain estimate of 376.56 million tonnes</b>. The IMD warned of a <b>below-normal monsoon</b> (90% of "
      "average) as <b>El Niño</b> formed.")
+ h("Sugarcane FRP 2026-27 — 5 May")
+ p("The CCEA fixed the <b>Fair and Remunerative Price</b> at <b>₹365 per quintal</b> (up ₹10) for the sugar season 2026-27 (October–September), "
    "at a basic sugar recovery of <b>10.25%</b>. About 5 crore cane farmers benefit. FRP is set under the <b>Sugarcane (Control) Order, 1966</b> "
    "on the CACP's advice; states may pay more as a State Advised Price (SAP).")
+ h("Kharif MSPs for 2026-27 — 13 May")
+ p("The CCEA raised MSPs of all 14 kharif crops. The rule (since 2018-19): MSP is at least <b>1.5 times the all-India cost (A2+FL)</b>.")
+ table(["Crop", "MSP 2026-27 (₹ per quintal)", "Increase"],
  ["<b>Paddy (common)</b>", "<b>2,441</b>", "+72"], ["Jowar (hybrid)", "4,023", "+324"], ["Bajra", "2,900", "+125"],
  ["Maize", "2,410", "+10"], ["Tur (arhar)", "8,450", "+450"], ["Moong", "8,780", "+12"], ["Urad", "8,200", "+400"],
  ["Groundnut", "7,517", "+254"], ["<b>Sunflower seed</b>", "8,343", "<b>+622 (biggest)</b>"], ["Soybean (yellow)", "5,708", "+380"],
  ["<b>Sesamum</b>", "<b>10,346</b> (highest MSP)", "+500"], ["Nigerseed", "10,052", "+515"], ["Cotton (medium staple)", "8,267", "+557"])
+ p("Highest margin over cost: <b>moong (61%)</b>, then bajra and maize (56%), tur (54%), urad (51%).")
+ h("Mission for Cotton Productivity — 5 May")
+ p("Outlay <b>₹5,659.22 crore</b> for 2026-27 to 2030-31, under the <b>5F vision — Farm to Fibre to Factory to Fashion to Foreign</b>. It "
    "promotes better seeds, <b>High Density Planting</b>, Extra Long Staple cotton and modern ginning, aiming to raise lint yield from about "
    "440 to 755 kg per hectare by 2031. Then on <b>30 May</b> the government removed customs duty on cotton imports until 31 October.")
+ h("Crop estimates and kharif preparation")
+ ul("<b>Third Advance Estimates 2025-26</b> (27 May): foodgrains a record <b>376.56 million tonnes</b> (+5.3%); rice <b>154.02 MT</b>; wheat <b>120.66 MT</b>; "
     "oilseeds 43.06 MT; sugarcane 500.06 MT; cotton 29.02 million bales. ICAR released 339 crop varieties in 2025-26.",
     "<b>Fertilisers</b> (11 May): kharif 2026 need put at 390.54 lakh tonnes; stocks of 199.65 lakh tonnes (51%) already in hand; no rise in retail prices despite the West Asia crisis.",
     "<b>National Kharif Conference</b>, New Delhi, 28–29 May; for the first time 22 state agriculture ministers met together.",
     "<b>Khet Bachao Abhiyan</b> (ICAR's soil-health campaign): by 22 May it had reached 2.71 crore people and 7.17 lakh farmers through 12,979 camps; its big kharif phase was set for <b>1–30 June</b>.")
+ h("Monsoon forecast and heat")
+ p("In its <b>second-stage forecast (29 May)</b> the IMD said June–September rainfall would be about <b>90% of the Long Period Average</b> "
    "(LPA = 87 cm, based on 1971–2020), with an 84% chance of below-normal or deficient rain, because <b>El Niño</b> was developing in the "
    "Pacific; the Indian Ocean Dipole was expected to stay neutral. (The first-stage forecast came on 13 April.) A severe <b>heatwave</b> hit "
    "north and central India in late May. There were <b>no cyclones</b> in the North Indian Ocean in May or June.")
+ h("North-East farm missions (Ministry of DoNER)")
+ table(["Mission", "State", "Outlay"],
  ["Mizoram Ginger Mission", "Mizoram", "₹189.79 crore"], ["Coffees of Nagaland", "Nagaland", "—"],
  ["Arunachal Kiwi — the USP of Arunachal", "Arunachal Pradesh", "—"], ["Tripura Queen Pineapple Mission (GI-tagged state fruit)", "Tripura", "₹236 crore"])
+ h("Wildlife and biodiversity")
+ ul("<b>Asiatic lions</b>: the Greater Gir landscape had about <b>891 lions</b> in 2025, up 32% since 2020; a 'Lion' Species Spotlight event was held at Sasan Gir (14 May).",
     "<b>Project Cheetah</b> (Kuno, MP) reviewed by Environment Minister Bhupender Yadav (19 May).",
     "<b>International Day for Biological Diversity</b> (22 May), theme <b>'Acting Locally for Global Impact'</b>; national event in Madhya Pradesh; India sent its <b>7th National Report</b> to the CBD.",
     "<b>Padma Doree</b> fabric launched — Eri ('Ahimsa') silk of the North-East woven with MP's Chanderi tradition.")
+ trap("Sugarcane gets an <b>FRP</b>, not an MSP. The <b>biggest MSP increase</b> is sunflower (+₹622) but the <b>highest MSP</b> is sesamum (₹10,346), "
       "and the <b>highest margin</b> is moong (61%). The 2026 monsoon forecast was <b>below normal (90% of LPA)</b>.")
+ key("FRP ₹365/qtl at 10.25% (5 May); Kharif MSP 13 May — paddy ₹2,441, sunflower +₹622 (biggest), sesamum ₹10,346 (highest), moong 61% margin; "
      "Cotton mission ₹5,659.22 crore, 5F vision; foodgrains 376.56 MT (3rd AE), rice 154.02, wheat 120.66 MT; IMD 29 May — 90% of LPA, El Niño; "
      "Gir lions 891; Biodiversity Day theme 'Acting Locally for Global Impact'.",
      "Most likely to be asked")
)),

S("c-may-people", "May 2026 — Awards, Appointments, Deaths and Books", (
plain("Key names of May: new <b>CDS</b> and <b>Navy chief</b>, five new <b>Chief Ministers</b>, <b>Prasoon Joshi</b> at Prasar Bharati, "
      "the <b>International Booker</b> for <i>Taiwan Travelogue</i>, the <b>Pulitzer Prizes</b>, and the death of former Uttarakhand CM "
      "<b>B.C. Khanduri</b>.")
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["<b>Chief of Defence Staff</b> (3rd)", "<b>Gen N.S. Raja Subramani</b> (retd)", "Took over 31 May; replaced Gen Anil Chauhan"],
  ["<b>Chief of the Naval Staff</b> (27th)", "<b>Adm Krishna Swaminathan</b>", "31 May; replaced Adm Dinesh K. Tripathi"],
  ["RBI Deputy Governor", "<b>Rohit Jain</b>", "4 May; 3-year term"],
  ["Chairman, <b>Prasar Bharati</b>", "<b>Prasoon Joshi</b> (lyricist)", "2 May; Prasar Bharati = Doordarshan + All India Radio"],
  ["Chairperson, <b>CBFC</b> (film censor board)", "<b>Shashi Shekhar Vempati</b>", "6 May; 3 years; replaced Prasoon Joshi"],
  ["Festival Director, <b>57th IFFI</b> (Goa)", "<b>Ashutosh Gowariker</b>", "1 May"],
  ["CEO, <b>UIDAI</b>", "<b>Saurabh Vijay</b>", "18 May; UIDAI works under the Aadhaar Act, 2016"],
  ["Full-time Members, NITI Aayog", "<b>R. Balasubramaniam</b>, <b>Joram Aniya</b>", "2 May"],
  ["CMD, SAIL", "<b>A.K. Panda</b>", "11 May"],
  ["Secretary, Ministry of MSME", "Bharat Khera", "1 May"],
  ["Vice Chief of the Naval Staff (48th)", "Vice Adm <b>Ajay Kochhar</b>", "29 May"],
  ["New Chief Ministers", "Suvendu Adhikari (WB), C. Joseph Vijay (TN), V.D. Satheesan (Kerala), Himanta Biswa Sarma (Assam), N. Rangaswamy (Puducherry)", "9–18 May"])
+ h("Awards")
+ table(["Award", "Winner", "Note"],
  ["<b>International Booker Prize 2026</b> (19 May)", "<i>Taiwan Travelogue</i> by <b>Yáng Shuāng-zǐ</b>, translated by <b>Lin King</b>", "First winner translated from <b>Mandarin</b>; £50,000 shared by author and translator"],
  ["<b>Pulitzer Prizes 2026</b> (4 May)", "Public Service: <b>The Washington Post</b>; Fiction: <i>Angel Down</i> (Daniel Kraus); History: <i>We the People</i> (Jill Lepore); Drama: <i>Liberation</i> (Bess Wohl)", "Given by Columbia University, New York (since 1917)"],
  ["<b>FAO Agricola Medal</b> 2026 (20 May)", "<b>PM Narendra Modi</b>", "For food security and farm leadership; given in Rome by FAO DG Qu Dongyu"],
  ["Sweden's <b>Royal Order of the Polar Star</b> (17 May)", "PM Modi", "Commander Grand Cross — first Asian leader"],
  ["Norway's <b>Grand Cross of the Royal Norwegian Order of Merit</b> (18 May)", "PM Modi", "Given by King Harald V"],
  ["<b>National Florence Nightingale Awards 2026</b> (12 May)", "15 nurses", "Given by President Murmu on International Nurses Day"],
  ["<b>Padma awards 2026</b>", "Investiture Ceremony-I, 25 May, Rashtrapati Bhavan", "131 awards were announced on 25 Jan 2026"],
  ["National Panchayat Awards 2025", "Announced 9 May (17 States/UTs); given on 3 June", "Ministry of Panchayati Raj"])
+ h("Deaths")
+ table(["Person", "Known for"],
  ["<b>Maj Gen B.C. Khanduri</b> (retd) (19 May, 91)", "Former <b>Chief Minister of Uttarakhand</b> (twice) and Union Minister of Road Transport (the Golden Quadrilateral years)"],
  ["<b>Suman Kalyanpur</b> (31 May, 89)", "Playback singer of Hindi and Marathi films; Padma Bhushan 2023"],
  ["<b>Edmund Phelps</b> (15 May, 92)", "US economist, <b>Nobel Prize in Economics 2006</b>"],
  ["<b>Festus Mogae</b> (8 May, 86)", "Former President of Botswana (1998–2008)"],
  ["<b>Alex Zanardi</b> (1 May, 59)", "Italian racing driver and Paralympic cycling champion"],
  ["<b>Ravi Pandit</b> (8 May, 75)", "Co-founder of KPIT Technologies"],
  ["<b>Jennifer Paes</b> (17 May, 72)", "Former India basketball player; mother of tennis star Leander Paes"])
+ h("Books")
+ ul("<i>Apnapan: Narendra Modi Sang Mere Anubhav</i> — <b>Shivraj Singh Chouhan</b> (Agriculture Minister), on 35 years of working with the PM; released 26 May.",
     "<i>Taiwan Travelogue</i> — Yáng Shuāng-zǐ (International Booker 2026).")
+ trap("Prasoon Joshi <b>moved</b> from CBFC to <b>Prasar Bharati</b>; Shashi Shekhar Vempati <b>replaced him at CBFC</b>. The International Booker is for "
       "<b>translated</b> fiction; the Booker Prize (November) is for fiction written in English.")
+ key("CDS Raja Subramani (3rd); Navy Adm Krishna Swaminathan (27th); RBI DG Rohit Jain; Prasar Bharati — Prasoon Joshi; CBFC — Shashi Shekhar Vempati; "
      "IFFI-57 director Ashutosh Gowariker; UIDAI CEO Saurabh Vijay; International Booker — Taiwan Travelogue (first from Mandarin); Pulitzer Fiction — Angel Down; "
      "PM — FAO Agricola Medal, Order of the Polar Star (Sweden), Royal Norwegian Order of Merit; died — B.C. Khanduri, Edmund Phelps.",
      "Most likely to be asked")
)),

S("c-may-sports", "May 2026 — Sports", (
plain("<b>Royal Challengers Bengaluru</b> won IPL 2026 — their second title in a row — on <b>31 May</b> in Ahmedabad. China won the "
      "<b>Thomas Cup</b> and South Korea the <b>Uber Cup</b>; India took Thomas Cup bronze. Indian wrestlers won both team titles at the "
      "U23 Asian Championships, and the French Open and Norway Chess began.")
+ h("IPL 2026 (19th edition) — final on 31 May")
+ p("<b>Royal Challengers Bengaluru (RCB)</b> beat <b>Gujarat Titans</b> (captain Shubman Gill) by <b>5 wickets</b> at the <b>Narendra Modi "
    "Stadium, Ahmedabad</b>, to <b>defend</b> their 2025 title. RCB also won the Women's Premier League in 2026 — the first franchise to win "
    "the IPL and WPL in the same year.")
+ table(["Award", "Winner"],
  ["Orange Cap (most runs)", "<b>Vaibhav Sooryavanshi</b> (Rajasthan Royals) — 776 runs"],
  ["Purple Cap (most wickets)", "<b>Kagiso Rabada</b> (Gujarat Titans) — 29 wickets"],
  ["Most Valuable Player", "Vaibhav Sooryavanshi"])
+ h("Badminton — Thomas and Uber Cup 2026")
+ p("Held at <b>Horsens, Denmark</b> (24 April – 3 May). <b>Thomas Cup</b> (men): <b>China</b> beat France in the final; India won <b>bronze</b>. "
    "<b>Uber Cup</b> (women): <b>South Korea</b> beat China (its third title). India won the Thomas Cup for the first time in 2022.")
+ h("Other results")
+ table(["Event", "Result"],
  ["<b>U23 Asian Wrestling Championships</b>, Da Nang (Vietnam)", "India won the <b>men's freestyle and women's team titles</b>; men's freestyle 9 medals (4 gold) — best ever; women 10 medals (6 gold)"],
  ["<b>22nd Asian U20 Athletics Championships</b>", "India: <b>19 medals including 10 gold</b>"],
  ["<b>Global Skills / WorldSkills</b> build-up", "India sent a team to the Taipei Capital Cup WorldSkills invitational (two silvers)"])
+ h("Events that started in May")
+ ul("<b>French Open</b> (125th edition), Roland Garros, Paris — 24 May to 7 June.",
     "<b>Norway Chess 2026</b> (14th edition), Oslo — 25 May to 5 June.",
     "<b>World Yogasana Championship</b>, the first ever, announced for <b>Ahmedabad, 4–8 June</b>.",
     "Fit India 'Sundays on Cycle' held a <b>Commonwealth Games Day</b> edition from Ahmedabad (24 May) — Ahmedabad hosts the centenary <b>CWG 2030</b>.",
     "<b>26 May</b>: rules for the <b>National Sports Governance Board</b> and the <b>National Sports Tribunal</b> notified under the National Sports Governance Act, 2025.")
+ trap("IPL 2026 was won by <b>RCB</b> (not Gujarat Titans) — RCB were <b>defending champions</b>. Thomas Cup 2026 went to <b>China</b>; India won it in <b>2022</b>.")
+ key("IPL 2026 — RCB beat GT by 5 wickets, Ahmedabad, 31 May (2nd straight title); Orange Cap Vaibhav Sooryavanshi 776; Purple Cap Kagiso Rabada 29; "
      "Thomas Cup — China (India bronze), Uber Cup — South Korea, Horsens; U23 Asian wrestling — India two team titles; French Open from 24 May; "
      "first World Yogasana Championship — Ahmedabad.",
      "Most likely to be asked")
)),

S("c-may-days", "May 2026 — Important Days", (
plain("Days with an official 2026 theme are marked. Learn the <b>date</b>, the <b>theme</b> and the <b>person or event</b> behind each day.")
+ table(["Date", "Day", "2026 theme / note"],
  ["1 May", "International Labour Day; Maharashtra Day and Gujarat Day", "States formed on 1 May 1960 (Bombay Reorganisation Act)"],
  ["1 May", "<b>Buddha Purnima</b> (2026)", "Holy relics of the Buddha shown in <b>Leh</b>, Ladakh (14 days, over 1.18 lakh visitors)"],
  ["3 May", "World Press Freedom Day; International Sun Day", "MNRE held a 'Run for Sun'"],
  ["8 May", "World Red Cross Day", "Birthday of Henry Dunant"],
  ["11 May", "<b>National Technology Day</b>", "Pokhran-II nuclear tests, 11 May 1998"],
  ["12 May", "<b>International Nurses Day</b>", "Birthday of Florence Nightingale; theme <b>'Our Nurses. Our Future. Empowered Nurses Save Lives'</b>"],
  ["12 May", "International Day of Plant Health", "'Plant Biosecurity for Food Security'"],
  ["12 May", "Sirhind Fateh Diwas", "Banda Singh Bahadur's victory at Sirhind, 1710"],
  ["15 May", "International Day of Families", "—"],
  ["16 May", "Sikkim Statehood Day (51st)", "Sikkim joined India on 16 May 1975"],
  ["17 May", "World Telecommunication and Information Society Day", "Founding of the ITU (1865)"],
  ["18 May", "International Museum Day", "—"],
  ["20 May", "<b>World Metrology Day</b>", "Theme <b>'Metrology: Building Trust in Policy Making'</b>; India launched the <b>e-Maap</b> legal metrology portal"],
  ["20 May", "<b>World Bee Day</b>", "Birthday of beekeeper Anton Janša (Slovenia); 'Bee together for people and the planet'"],
  ["21 May", "National Anti-Terrorism Day", "Death anniversary of Rajiv Gandhi (1991)"],
  ["22 May", "<b>International Day for Biological Diversity</b>", "Theme <b>'Acting Locally for Global Impact'</b>"],
  ["31 May", "<b>World No Tobacco Day</b>", "WHO theme <b>'Unmasking the Appeal – Countering Nicotine and Tobacco Addiction'</b>"],
  ["31 May", "Birth anniversary of <b>Ahilyabai Holkar</b>", "Maratha queen of Malwa"])
+ trap("<b>National</b> Technology Day is 11 May (Pokhran-II); <b>National Science Day</b> is 28 February (Raman Effect). World Bee Day (20 May) "
       "honours <b>Anton Janša</b>. Anti-Terrorism Day (21 May) marks Rajiv Gandhi's death.")
+ key("11 May — National Technology Day (Pokhran-II 1998); 12 May — Nurses Day ('Our Nurses. Our Future...'); 20 May — World Metrology Day "
      "('Metrology: Building Trust in Policy Making') and World Bee Day; 22 May — Biodiversity Day ('Acting Locally for Global Impact'); "
      "31 May — World No Tobacco Day ('Unmasking the Appeal'); 21 May — Anti-Terrorism Day.",
      "Most likely to be asked")
)),
]

# ---------------------------------------------------------------------------------------------------------------
# JUNE 2026
# ---------------------------------------------------------------------------------------------------------------

JUN_SECTIONS = [

S("c-jun-national", "June 2026 — National", (
plain("In June, <b>D.K. Shivakumar</b> became Karnataka's Chief Minister, <b>Narendra Modi</b> passed Nehru's record as the longest "
      "continuously serving elected PM (10 June), the Supreme Court got <b>five new judges</b>, and <b>West Bengal joined Ayushman Bharat "
      "PM-JAY</b>. The NEET re-exam was held on <b>21 June</b>, and the VB–G RAM G wage rates were notified before the Act began on 1 July.")
+ h("Modi becomes the longest continuously serving elected PM — 10 June")
+ p("On <b>10 June 2026</b> Narendra Modi completed <b>4,399 days</b> in a row as an elected Prime Minister, passing <b>Jawaharlal Nehru's</b> "
    "record of 4,398 continuous days as an elected PM (1952–1964). The Cabinet passed a resolution to mark it, and the NDA government also "
    "completed 12 years. (Modi first took office on 26 May 2014.)")
+ h("Karnataka gets a new Chief Minister — 3 June")
+ p("<b>D.K. Shivakumar</b> (Congress) took oath as <b>Chief Minister of Karnataka</b> on 3 June 2026, replacing <b>Siddaramaiah</b> (the party "
    "chose him on 28 May). It was a change of leader inside the same Congress government, not an election.")
+ h("Supreme Court — five new judges (1 June)")
+ p("The President appointed five judges under <b>Article 124(2)</b>: Justices <b>Sheel Nagu</b> (Chief Justice, Punjab and Haryana HC), "
    "<b>Shree Chandrashekhar</b> (CJ, Bombay HC), <b>Sanjeev Sachdeva</b> (CJ, Madhya Pradesh HC), <b>Arun Palli</b> (CJ, Jammu and Kashmir "
    "and Ladakh HC) and Senior Advocate <b>V. Mohana</b>, who came <b>directly from the Bar</b>. Justice <b>Meenakshi Madan Rai</b> became "
    "Chief Justice of the <b>Patna High Court</b> (2 June).")
+ h("West Bengal joins Ayushman Bharat PM-JAY — 8 June")
+ p("West Bengal signed an MoU with the <b>National Health Authority</b> and became the <b>36th State/UT</b> to run <b>AB PM-JAY</b>, which gives "
    "<b>₹5 lakh</b> health cover a year per poor family. The earlier TMC government had kept its own scheme, Swasthya Sathi. Now PM-JAY runs "
    "in all States and UTs. PM-JAY was launched in September 2018.")
+ h("Cabinet decisions in June")
+ table(["Date", "Decision"],
  ["3 June", "<b>₹10,000 crore</b> one-time support to oil companies to keep <b>aviation fuel (ATF)</b> prices stable for Indian airlines during the West Asia crisis"],
  ["3 June", "<b>₹9,585 crore</b>, 2-year scheme through the <b>NCR Planning Board</b> to replace old trucks and buses in Delhi–NCR (cleaner air)"],
  ["3 June", "New <b>coastal highway Rameshwar–Paradeep</b> (Odisha), about 160 km, ₹8,300.79 crore on Hybrid Annuity Mode; Khagaria–Purnea (Bihar) NH widening; Armoor–Jagtial–Mancherial (Telangana) NH-63"],
  ["10 June", "<b>Ahmedabad Metro Phase 2A</b> — Koteshwar Road to Airport, 6.03 km, 5 stations, ₹2,169 crore; network becomes 77.63 km"],
  ["late June", "Extra <b>₹30,000 crore</b> for the <b>National Investment and Infrastructure Fund (NIIF)</b> — total government commitment ₹60,000 crore (see Economy)"])
+ h("Other national news")
+ table(["Date", "Event"],
  ["1 June", "ECI announced polls to <b>27 Rajya Sabha seats</b> (24 biennial in 10 states + 3 bye-elections) and Legislative Council seats in Bihar and Karnataka; <b>Mallikarjun Kharge</b> took oath as RS member on 29 June"],
  ["3 June", "<b>National Panchayat Awards 2025</b> given to 42 panchayats (Ministry of Panchayati Raj)"],
  ["4 June", "UPSC used <b>face authentication</b> at the Civil Services Prelims; 17 projects chosen for the <b>National Awards for e-Governance 2026</b>"],
  ["9 June", "<b>₹1.25 lakh crore</b> rural development framework announced to roll out from 1 July"],
  ["11 June", "<b>11th Governing Council of NITI Aayog</b>, chaired by the PM; theme <b>'Inclusive Human Development for Viksit Bharat @2047'</b>"],
  ["17 June", "State 'Family ID' records (UP, Rajasthan Jan Aadhaar, MP Samagra, Maharashtra Mahasarathi) added to <b>DigiLocker</b>"],
  ["20 June", "16 <b>fixed-dose combination</b> medicines banned under Section 26A, Drugs and Cosmetics Act, 1940; <b>'Nirbhay Chetna'</b> launched to sensitise 17.5 lakh male panchayat members on women's safety; PM at <b>Paschimbanga Divas</b> (Tarakeswar, WB)"],
  ["21 June", "<b>NEET-UG re-examination</b> held across India"],
  ["27 June", "<b>Bharat Taxi</b>, a driver-owned cooperative cab service, launched in Gujarat by Amit Shah"],
  ["30 June", "<b>VB–G RAM G</b> wage rates notified — no state below <b>₹300 a day</b>, average rise over 10%; Act in force from 1 July. <b>FCRA 2.0</b> portal and <b>e-OCI card</b> launched"])
+ trap("Modi passed Nehru's record for the longest <b>continuous</b> run as an <b>elected</b> PM (Nehru 1952–64), not Nehru's total time from 1947. "
       "West Bengal is the <b>36th</b> State/UT in PM-JAY. Karnataka's change (Siddaramaiah → Shivakumar) was not an election.")
+ key("10 June — Modi longest continuously serving elected PM (4,399 days, beat Nehru's 4,398); 3 June — D.K. Shivakumar CM of Karnataka; "
      "1 June — 5 SC judges incl. V. Mohana from the Bar; WB 36th State/UT in AB PM-JAY (8 June); ATF support ₹10,000 crore; NCR truck/bus scheme ₹9,585 crore; "
      "Ahmedabad Metro 2A; NITI GC 11th — 'Inclusive Human Development'; NEET re-exam 21 June; VB–G RAM G wages ≥ ₹300 from 1 July.",
      "Most likely to be asked")
)),

S("c-jun-economy", "June 2026 — Economy, Banking and Business", (
plain("June brought the <b>GDP numbers for 2025-26 (7.7%)</b>, the <b>RBI's June policy (repo held at 5.25%)</b>, new base years for "
      "<b>IIP and WPI (2022-23)</b> and a new <b>Producer Price Index</b>. The <b>India–Oman CEPA</b> came into force, the India–UK trade deal "
      "got a start date, and <b>CPCL and GRSE</b> became Navratnas.")
+ h("GDP 2025-26 — Provisional Estimates (5 June)")
+ p("MoSPI's National Statistics Office put <b>real GDP growth for 2025-26 at 7.7%</b> (₹323.12 lakh crore at 2022-23 prices), up from "
    "7.1% in 2024-25. <b>Nominal GDP</b> was <b>₹346.36 lakh crore</b> (+8.9%). Real <b>GVA</b> grew 7.9%. Growth in the fourth quarter "
    "(January–March 2026) was <b>7.8%</b>. These use the new GDP base year <b>2022-23</b> (adopted 27 Feb 2026); the second advance "
    "estimate in February had said 7.6%.")
+ h("RBI monetary policy — 3–5 June")
+ p("The six-member <b>Monetary Policy Committee</b> under Governor <b>Sanjay Malhotra</b> voted <b>unanimously</b> to keep the <b>repo rate at "
    "5.25%</b>, with a <b>neutral</b> stance. It cut its 2026-27 growth forecast and raised its inflation forecast because of high oil prices "
    "from the West Asia war, a weak monsoon forecast and El Niño.")
+ table(["Item", "Value (June 2026 policy)"],
  ["Repo rate", "<b>5.25%</b> (unchanged)"], ["SDF / MSF = Bank Rate", "5.00% / 5.50%"], ["Stance", "Neutral"],
  ["GDP growth forecast 2026-27", "<b>6.6%</b>"], ["CPI inflation forecast 2026-27", "<b>5.1%</b> (core 4.7%)"])
+ ul("The repo rate stayed at 5.25% until the RBI raised it to 5.50% on 7 October 2026. Inflation target: 4% with a band of 2–6%.",
     "<b>Swaminathan J</b> was re-appointed RBI Deputy Governor for two years from 26 June.",
     "<b>19 June</b>: the RBI issued final directions for a <b>revised Kisan Credit Card (KCC) scheme</b> for banks, small finance banks, RRBs and cooperative banks.")
+ h("New base years — IIP, WPI and a Producer Price Index")
+ table(["Index", "What changed", "Latest figure"],
  ["<b>IIP</b> (MoSPI, 1 June)", "Base moved from 2011-12 to <b>2022-23</b>; from 29 June, Output PPI used as deflator", "April 2026: <b>4.9%</b> (manufacturing 6.2%); May: <b>5.1%</b>"],
  ["<b>WPI</b> (Office of the Economic Adviser, DPIIT, 15 June)", "Base moved to <b>2022-23</b>; new <b>Producer Price Indices</b> (Output PPI, trial Input PPI, Service PPI for 7 services). WPI will be published for <b>5 more years</b>, then replaced by PPI", "—"],
  ["<b>CPI</b> (base 2024=100)", "Already changed in February 2026", "May 2026: <b>3.93%</b>; food 4.78%"])
+ h("Trade agreements")
+ ul("<b>India–Oman CEPA</b> came into force on <b>1 June 2026</b> (signed 18 Dec 2025). Oman gives zero duty on <b>99.38%</b> of India's exports; India "
     "is only the second country, after the USA, with such a pact with Oman. Oman is a member of the Gulf Cooperation Council (GCC).",
     "<b>India–UK CETA</b> (Comprehensive Economic and Trade Agreement): on 17 June both sides said it will come into force on <b>15 July 2026</b>, "
     "with zero duty on about 99% of India's exports and a <b>Double Contribution Convention</b> (social security) deal.",
     "US Trade Representative <b>Jamieson Greer</b> visited New Delhi (22–24 June) for the India–US Bilateral Trade Agreement.",
     "<b>UPI</b> spread abroad: <b>Cambodia</b> (QR payments, 2 June), <b>Nepal</b> (person-to-person remittances, 6 June), <b>Greece</b> (Eurobank, 30 June).")
+ h("PSUs, banks and investment")
+ table(["Item", "Details"],
  ["<b>New Navratnas</b> (19 June)", "<b>CPCL</b> (Chennai Petroleum, an IOCL subsidiary) — 28th; <b>GRSE</b> (Garden Reach Shipbuilders, Kolkata, a defence shipyard) — 29th"],
  ["<b>PFC–REC merger</b> (30 June)", "Boards approved merging <b>REC into PFC</b>; the merged power lender will have a loan book of over <b>₹11 lakh crore</b>"],
  ["<b>NIIF</b>", "Cabinet added <b>₹30,000 crore</b>; total government commitment ₹60,000 crore. NIIF is India's sovereign-anchored fund (government holds 49%)"],
  ["Market reforms (5 June)", "Easier rules for foreign portfolio investors (FPIs) and non-residents to buy <b>government securities (G-Secs)</b> and shares"],
  ["ECLGS 5.0 (10 June)", "Guarantees crossed 1 lakh; credit guarantee scheme for microfinance (CGSMFI-2.0) extended"],
  ["Textile PLI, round 3 (10 June)", "<b>96 companies</b> approved, ₹12,822 crore investment"],
  ["Coal-to-chemicals (20 June)", "PM to lay foundation of India's first commercial <b>coal-to-ammonium nitrate</b> project, Lakhanpur (Jharsuguda, Odisha), ₹25,016 crore"])
+ h("Other numbers released in June")
+ table(["Item", "Figure"],
  ["Balance of payments, Jan–Mar 2026", "Current account <b>surplus $7.1 billion</b> (0.7% of GDP); remittances $43.5 billion"],
  ["Defence production 2025-26", "Record <b>₹1.78 lakh crore</b> (+15.6%); defence exports <b>₹38,424 crore</b>; private sector share 24%"],
  ["Seafood exports 2025-26", "Record <b>₹73,890 crore</b> ($8.46 billion); frozen shrimp the top item; USA and China the top buyers"],
  ["Ship recycling", "India <b>No. 1 in the world in 2025</b> — 35.4% share (UNCTAD); Alang, Gujarat"],
  ["Critical minerals", "<b>56</b> critical mineral blocks auctioned so far (National Critical Mineral Mission)"],
  ["Space economy", "Expected to reach <b>$45 billion</b> in a decade; over 400 space start-ups"])
+ trap("GDP 2025-26 is <b>7.7%</b> (provisional, base 2022-23) — not the old 2011-12 series. In June the repo was <b>held</b> at 5.25%; the "
       "hike to 5.50% came only in <b>October</b>. WPI is compiled by <b>DPIIT's Office of the Economic Adviser</b>; CPI and IIP by <b>MoSPI</b>.")
+ key("GDP 2025-26 7.7% (nominal ₹346.36 lakh crore), Q4 7.8% (5 June); RBI 5 June — repo 5.25%, neutral, GDP 6.6%, CPI 5.1%; IIP and WPI base 2022-23, "
      "new PPI, WPI to end in 5 years; CPI May 3.93%; Oman CEPA in force 1 June (99.38% zero duty); India–UK CETA from 15 July; CPCL 28th and GRSE 29th Navratna (19 June); "
      "PFC–REC merger; NIIF +₹30,000 crore; defence production ₹1.78 lakh crore; India No. 1 in ship recycling.",
      "Most likely to be asked")
)),

S("c-jun-intl", "June 2026 — International", (
plain("PM Modi attended the <b>G7 Summit at Évian, France</b> (15–17 June) and visited <b>France</b>, <b>Slovakia</b> (first-ever Indian PM visit) "
      "and <b>Seychelles</b> (its 50th Independence Day). Bangladesh's <b>Khalilur Rahman</b> was elected UN General Assembly President. "
      "The US and Iran agreed to end their war, and new leaders were chosen in Peru and Colombia.")
+ h("G7 Summit — Évian-les-Bains, France, 15–17 June")
+ p("The <b>52nd G7 Summit</b> was hosted by President <b>Emmanuel Macron</b> on the shore of Lake Geneva. India attended as an invited "
    "outreach partner; PM Modi spoke on AI ('safe, rapid AI rollout'), partnerships and trust, and met the leaders of the UK, Germany, the "
    "UAE and the EU. Outcomes: support for <b>Ukraine</b>; welcome for the <b>US–Iran deal</b> and reopening of the Strait of Hormuz; a "
    "non-binding <b>Critical Minerals Resilience and Production Alliance</b> (cut dependence on any single supplier of rare earths to below "
    "60% by 2030); over <b>$1 billion</b> for the Ebola response.")
+ ul("G7: USA, UK, France, Germany, Italy, Japan, Canada (+ EU). Outreach leaders who came: Brazil, Egypt, India, Kenya, South Korea, Qatar, Ukraine and the UAE; South Africa was not invited.",
     "Japan's PM <b>Sanae Takaichi</b> attended her first G7 summit. The 2025 G7 was in Kananaskis (Canada); 2024 in Apulia (Italy).")
+ h("PM Modi's visits")
+ table(["Country (date)", "Outcomes"],
  ["<b>France</b> (13–18 June)", "With Macron opened <b>Bharat Innovates 2026</b> in <b>Nice</b> (first edition abroad) in the India–France Year of Innovation; adopted the <b>India–France Innovation Roadmap 2030</b>; joint <b>AI Working Group</b>; wider <b>UPI</b> use in France; 10 more Indian start-ups at Station F; spoke at <b>VivaTech</b>, Paris"],
  ["<b>Slovakia</b> (15 June)", "<b>First visit by an Indian PM</b> since Slovakia's independence (1993); ties raised to a <b>Comprehensive Partnership</b> with PM Robert Fico; PM received the <b>Order of the White Double Cross, First Class</b> from President Peter Pellegrini"],
  ["<b>Seychelles</b> (27–29 June)", "Guest of honour at the <b>50th Independence Day</b> (29 June) — first Indian PM to attend; also 50 years of ties; received <b>'Guardian of the Blue Horizon'</b> (first time given) from President <b>Patrick Herminie</b>; India gifted a fast patrol vessel; Seychelles joined the <b>CDRI</b>"])
+ h("UN General Assembly — new President (2 June)")
+ p("<b>Khalilur Rahman</b>, Foreign Minister of <b>Bangladesh</b> (Asia-Pacific Group), was elected President of the <b>81st session</b>, defeating "
    "Cyprus's Andreas Kakouris by <b>99 votes to 91</b> — a rare contested vote. He took office when the session opened on 8 September 2026, "
    "after <b>Annalena Baerbock</b> (Germany), President of the 80th session.")
+ h("West Asia: US–Iran deal")
+ p("The war that began on <b>28 February 2026</b> (US and Israeli strikes on Iran) had choked the <b>Strait of Hormuz</b>, raising oil, gas and "
    "fertiliser costs for India. On <b>15–17 June</b> the US and Iran reached an understanding (the <b>'Islamabad Memorandum'</b>, 14 points) "
    "to end the conflict, reopen Hormuz and hold talks on Iran's nuclear programme. PM Modi welcomed it on 15 June. India then lifted its "
    "fuel-sale curbs from 1 July and restored LPG supplies.")
+ h("Visitors and meetings")
+ table(["Date", "Event"],
  ["30 May – 3 June", "<b>Myanmar President Min Aung Hlaing</b> — first official visit to India; talks on 1 June on the <b>Kaladan</b> project and the India–Myanmar–Thailand highway"],
  ["1 June", "2nd <b>India–Australia Defence Ministers' Dialogue</b>, New Delhi"],
  ["3 June", "India–South Africa agreed to scale up work in AI, digital infrastructure and advanced manufacturing"],
  ["9–10 June", "India at the <b>114th International Labour Conference</b>, Geneva"],
  ["19 June", "India elected <b>Vice-President of FATF</b> for the first time — <b>Vivek Aggarwal</b> (July 2026–June 2027). FATF: Paris, set up 1989; India a member since 2010"],
  ["22–24 June", "US Trade Representative Jamieson Greer in New Delhi"])
+ h("BRICS under India's chairship (2026)")
+ table(["Meeting", "Place and date", "Outcome"],
  ["Culture Working Group (2nd)", "Varanasi, 4–5 June", "—"],
  ["<b>13th BRICS Urbanisation Forum</b>", "New Delhi, 11–12 June", "Declaration on inclusive and resilient cities"],
  ["<b>16th BRICS Agriculture Ministers</b>", "<b>Indore</b>, June", "<b>'BRICS Indore Declaration'</b> — farmers at the centre; four new networks (natural farming to digital agriculture)"],
  ["<b>First BRICS MSME Forum</b>", "<b>Agra</b>, 19 June", "With the 3rd SME Working Group"],
  ["<b>11th BRICS Energy Ministers</b>", "<b>Gurugram</b>, 25–26 June", "Energy-track theme 'Energy for All'"])
+ ul("This is India's <b>fourth</b> BRICS chairship (2012, 2016, 2021, 2026). BRICS has 11 members; the summit was held in New Delhi in September.")
+ h("Elections and new leaders abroad (June)")
+ table(["Country", "Result"],
  ["<b>Ethiopia</b> (1 June)", "PM <b>Abiy Ahmed</b>'s Prosperity Party won"],
  ["<b>Denmark</b> (3 June)", "<b>Mette Frederiksen</b> began a third straight term as PM"],
  ["<b>Armenia</b> (7 June)", "PM <b>Nikol Pashinyan</b>'s Civil Contract party won again"],
  ["<b>Peru</b> (runoff, 7 June)", "<b>Keiko Fujimori</b> (Popular Force) beat Roberto Sánchez, 50.13% to 49.87%"],
  ["<b>Colombia</b> (runoff, 21 June)", "<b>Abelardo de la Espriella</b> beat Iván Cepeda (49.66% to 48.70%); replaces Gustavo Petro"],
  ["<b>United Kingdom</b> (22 June)", "PM <b>Keir Starmer</b> announced he would resign, starting a Labour leadership contest"])
+ h("Disasters abroad")
+ ul("<b>8 June</b>: a magnitude 7.8 earthquake hit <b>Mindanao, Philippines</b>.", "<b>24 June</b>: two strong earthquakes struck western <b>Venezuela</b>, killing thousands.")
+ trap("The 2026 G7 was in <b>Évian, France</b> — not Canada (2025) or Italy (2024). The UNGA President is from <b>Bangladesh</b> (Khalilur Rahman), "
       "not India. Slovakia's honour is the <b>Order of the White Double Cross</b>; Seychelles's is <b>'Guardian of the Blue Horizon'</b>.")
+ key("G7 52nd — Évian, France, 15–17 June (India outreach; Critical Minerals Alliance); UNGA 81st President — Khalilur Rahman (Bangladesh), 2 June, 99–91; "
      "PM in France (Bharat Innovates, Nice; Innovation Roadmap 2030), Slovakia (first PM visit; Order of the White Double Cross; Comprehensive Partnership), "
      "Seychelles (50th Independence Day; Guardian of the Blue Horizon); FATF VP — Vivek Aggarwal (first Indian); BRICS Indore Declaration; first BRICS MSME Forum Agra; "
      "Peru — Keiko Fujimori; Colombia — Abelardo de la Espriella; US–Iran Islamabad Memorandum.",
      "Most likely to be asked")
)),

S("c-jun-scitech", "June 2026 — Science, Technology and Defence", (
plain("On 21 June the PM commissioned three warships at Kolkata — <b>INS Dunagiri, INS Sanshodhak and INS Agray</b>. DRDO tested "
      "<b>RudraM-II</b> and the <b>Long Range Land Attack Cruise Missile</b>, the IAF got final clearance for the <b>Netra</b> AEW&amp;C, "
      "the <b>first women NDA cadets</b> were commissioned, and <b>Gen Dhiraj Seth</b> became Army chief. India also opened the world's first "
      "nuclear-heated <b>copper–chlorine hydrogen</b> plant.")
+ h("Three warships commissioned — Kolkata, 21 June")
+ table(["Ship", "Type", "Note"],
  ["<b>INS Dunagiri</b>", "Project 17A (Nilgiri-class) stealth frigate", "Built by GRSE, Kolkata"],
  ["<b>INS Sanshodhak</b>", "Survey Vessel (Large), Sandhayak class", "Commissioned on <b>World Hydrography Day</b> (21 June)"],
  ["<b>INS Agray</b>", "Anti-Submarine Warfare Shallow Water Craft (Arnala class)", "Hunts submarines in coastal waters"])
+ p("PM Modi commissioned all three at Syama Prasad Mookerjee Port, Kolkata. Also in June: the first of six indigenous <b>Air Cushion "
    "Vehicles (hovercraft)</b>, built by Chowgule &amp; Company, joined the Coast Guard in Goa (18 June), and <b>ICGS Akshay</b> was commissioned (27 June).")
+ h("Missile tests and systems")
+ table(["Date", "System", "Key facts"],
  ["2 June", "<b>RudraM-II</b>", "Air-to-surface missile fired from an aircraft by DRDO and IAF; hit its target with pin-point accuracy (ITR Chandipur tracking)"],
  ["12 June", "<b>Advanced Weapon System Complex</b>", "Opened by Rajnath Singh at DRDL, Hyderabad (Dr APJ Abdul Kalam Missile Complex)"],
  ["15 June", "<b>LRLACM</b> — Long Range Land Attack Cruise Missile", "From Dr APJ Abdul Kalam Island, Odisha; nodal lab: <b>ADE, Bengaluru</b>"],
  ["25 June", "<b>Netra AEW&amp;C</b>", "Airborne Early Warning and Control system got <b>Final Operational Clearance</b> (IOC was in 2017); DRDO's 'eye in the sky' for the IAF"])
+ h("People and reforms")
+ ul("<b>13 June</b>: <b>first batch of 17 women cadets trained at the NDA</b> (148th Course, joined 2022) commissioned — 9 Army, 5 Air Force, 3 Navy; President Murmu reviewed the IMA parade, Dehradun.",
     "<b>30 June</b>: <b>Gen Dhiraj Seth</b> (Armoured Corps; earlier Vice Chief) became the <b>31st Chief of the Army Staff</b>, after Gen <b>Upendra Dwivedi</b>.",
     "<b>4 June</b>: emergency financial powers of field commanders <b>doubled</b>; <b>29 June</b>: new delegation of financial powers to DRDO.",
     "<b>8 June</b>: Defence Investiture Ceremony — <b>7 Kirti Chakras</b> (2 posthumous), <b>15 Vir Chakras</b> (3 posthumous), <b>29 Shaurya Chakras</b> (1 posthumous).",
     "Contracts: ₹449 crore for 20 GNSS jammers for the Navy (10 June); ₹425 crore for 12 marine gas turbine generators (19 June).",
     "<b>Exercise Khaan Quest</b>, Ulaanbaatar (Mongolia), 20 June – 3 July — multinational UN peacekeeping exercise.")
+ h("Science and technology")
+ table(["Item", "Details"],
  ["<b>Copper–chlorine (Cu–Cl) hydrogen plant</b> (26 June)", "<b>World's first</b> hydrogen plant using the Cu–Cl thermochemical cycle heated by a nuclear reactor — the <b>Fast Breeder Test Reactor</b>, IGCAR <b>Kalpakkam</b>; BARC technology"],
  ["Kodaikanal Solar Observatory data (5 June)", "100 years of sunspot records gave new clues on the Sun's <b>11-year cycle</b> (Indian Institute of Astrophysics)"],
  ["<b>Varya</b> (12 June)", "Indigenous video-story-making AI model launched under the <b>IndiaAI Mission</b>"],
  ["Flex-fuel car (4 June)", "India's first flex-fuel passenger car (Maruti Suzuki) launched by Hardeep Singh Puri — runs on E20 to E100 blends"],
  ["Digital health (29 June)", "<b>Aarogya Setu 2.0</b>, the <b>Unified Health Interface</b>, a national Drug Registry and the Ayushman Sarathi chatbot launched by J.P. Nadda"],
  ["Ebola watch (25 June)", "<b>AIR SUVIDHA 2.0</b> portal for health screening of travellers at airports"],
  ["CSIR catalyst (4 June)", "New low-cost catalyst to make green hydrogen by splitting water"])
+ trap("<b>Sanshodhak</b> is a survey ship, <b>Dunagiri</b> a stealth frigate, <b>Agray</b> an anti-submarine craft. Gen Dhiraj Seth is the <b>31st</b> Army chief. "
       "LRLACM is a <b>cruise</b> missile (flies low like a plane); Agni is a <b>ballistic</b> missile.")
+ key("21 June — INS Dunagiri (P17A frigate), INS Sanshodhak (survey, Hydrography Day), INS Agray (ASW-SWC) commissioned, Kolkata; RudraM-II 2 June; "
      "LRLACM 15 June (ADE); Netra AEW&amp;C FOC 25 June; first 17 women NDA cadets commissioned 13 June; Gen Dhiraj Seth 31st Army chief, 30 June; "
      "world's first nuclear Cu–Cl hydrogen plant, FBTR Kalpakkam; Khaan Quest Mongolia; Varya AI model.",
      "Most likely to be asked")
)),

S("c-jun-env", "June 2026 — Environment and Agriculture", (
plain("India got its <b>100th Ramsar site</b> on World Environment Day. The <b>Khet Bachao Abhiyan</b> ran from 1 to 30 June to promote "
      "balanced fertiliser use. The <b>23rd PM-KISAN</b> instalment was paid on 20 June. But the <b>monsoon was badly delayed</b> — rain was "
      "about 43% below normal by late June as <b>El Niño</b> set in.")
+ h("India's 100th Ramsar site — 5 June")
+ p("The <b>Jai Prakash Narayan Bird Sanctuary (Surha Tal)</b> in <b>Ballia, Uttar Pradesh</b> became India's <b>100th Ramsar site</b> "
    "(wetland of international importance). Surha Tal is an <b>oxbow lake</b> near where the Ghaghara meets the Ganga, rich in migratory and resident birds.")
+ ul("Ramsar Convention: signed 1971 at <b>Ramsar, Iran</b>; India joined in <b>1982</b>; India's first sites (1981 list): <b>Chilika</b> (Odisha) and <b>Keoladeo</b> (Rajasthan).",
     "Do not confuse with Kanwar Lake (Kabartal) in Begusarai, Bihar — that was Bihar's first Ramsar site (2020).")
+ h("World Environment Day — 5 June")
+ p("Host: <b>Azerbaijan</b> (Baku), with a focus on <b>climate action</b>; theme line <b>'Inspired by Nature. For Climate. For Our Future'</b>. "
    "In India, the PM planted a tree in Surat under <b>'Ek Ped Maa Ke Naam'</b>, and <b>E85 fuel</b> (80–85% ethanol) went on sale at 48 public-sector "
    "petrol pumps, about ₹20 a litre cheaper than petrol.")
+ h("Khet Bachao Abhiyan (Save the Farm Campaign) — 1 to 30 June")
+ p("Agriculture Minister <b>Shivraj Singh Chouhan</b> launched the nationwide campaign on <b>1 June</b> at <b>Ramasiya village, Raisen district "
    "(Madhya Pradesh)</b>. Its message: <b>balanced fertiliser use</b>, soil testing and <b>Soil Health Cards</b>, natural farming and "
    "scientific farming, carried village to village by ICAR, KVKs and states. Over <b>9.42 lakh farmers</b> joined in the first days. It "
    "<b>ended on 30 June</b> at <b>Bawal (Rewari, Haryana)</b>, where the Haryana FPO Mission was also launched.")
+ h("PM-KISAN 23rd instalment — 20 June")
+ p("Released by PM Modi from <b>Tarakeswar, Hooghly (West Bengal)</b>: over <b>₹18,880 crore</b> to <b>9.44 crore</b> farmers, including 2.18 crore "
    "women. PM-KISAN pays ₹6,000 a year in three instalments of ₹2,000 (started February 2019).")
+ h("Monsoon and El Niño")
+ ul("By <b>23 June</b> the southwest monsoon was <b>significantly delayed</b> and rainfall was about <b>43% below normal</b>; the Centre told states to keep contingency (alternative crop) plans ready.",
     "<b>El Niño</b> conditions developed in June; on 23 June <b>INCOIS</b> (Hyderabad) began special <b>El Niño bulletins</b> for the maritime sector.",
     "The IMD's May forecast had already put the season at <b>90% of the long-period average</b>.")
+ h("Other farm news")
+ table(["Item", "Details"],
  ["Horticulture, 2025-26 (2nd advance estimates, 11 June)", "Production about <b>3,777.76 lakh tonnes</b>; area 301.51 lakh ha"],
  ["<b>Oilseeds Kisaan Mitra</b> (11 June)", "India's first nationwide <b>WhatsApp AI advisory</b> for oilseed farmers, by <b>ICAR-IIOR, Hyderabad</b>"],
  ["Price Support Scheme (18 June)", "Procurement of moong and other pulses and oilseeds at MSP approved for UP, Gujarat, Tamil Nadu and Haryana"],
  ["Fertiliser supply (22 June)", "Four ships with urea, DAP and sulphur crossed the <b>Strait of Hormuz</b> for kharif"],
  ["<b>Green urea</b> (June)", "Department of Fertilizers invited Expressions of Interest to set up green urea plants (urea made with green hydrogen/ammonia)"],
  ["Revised <b>Kisan Credit Card</b> rules (19 June)", "RBI's final KCC directions for all types of banks"],
  ["Mission <b>Senehjori</b> (2 June)", "DoNER mission to make Assam's golden <b>Muga silk</b> a global luxury brand"],
  ["BRICS Indore Declaration", "Adopted by the 16th BRICS Agriculture Ministers' Meeting, Indore"])
+ h("Wildlife and land")
+ ul("<b>Great Indian Bustard</b>: captive-breeding stock reached <b>94</b> birds (14 June), with 26 chicks this season.",
     "<b>World Day to Combat Desertification and Drought</b> (17 June), theme <b>'Rangelands: Recognize. Respect. Restore.'</b>: India has <b>21.76 million ha</b> under restoration against its <b>26 million ha</b> Bonn Challenge target for 2030; the second Bonn Challenge progress report was released.",
     "<b>Global Wind Day</b> (15 June) conference in <b>Goa</b>, theme <b>'Wind Energy: From Ambition to Acceleration'</b>; India is the world's 4th-largest wind market.",
     "<b>28 June</b>: workshop on <b>tiger reintroduction</b> at <b>Alwar</b> (Rajasthan); a roadmap on active management of tigers and the Project Cheetah annual report released.",
     "National Biodiversity Authority set up an <b>Agrobiodiversity Expert Committee</b> under <b>Dr P.L. Gautam</b> (13 June).",
     "India and Japan adopted rules for the <b>Joint Crediting Mechanism</b> (carbon credits) under <b>Article 6.2</b> of the Paris Agreement (16 June).")
+ trap("The 100th Ramsar site is in <b>Ballia, Uttar Pradesh</b> (Surha Tal) — not Bihar. The Khet Bachao Abhiyan <b>began in Raisen (MP)</b> and "
       "<b>ended in Rewari (Haryana)</b>. World Environment Day 2026 was hosted by <b>Azerbaijan</b> (2025: South Korea).")
+ key("100th Ramsar — Jai Prakash Narayan Bird Sanctuary (Surha Tal), Ballia, UP, 5 June; WED host Azerbaijan; Khet Bachao Abhiyan 1–30 June, "
      "Ramasiya (Raisen, MP) to Bawal (Rewari, Haryana), balanced fertiliser use; PM-KISAN 23rd — Tarakeswar, ₹18,880 crore, 9.44 crore farmers (20 June); "
      "monsoon 43% deficient by 23 June, El Niño; GIB 94; Desertification Day theme 'Rangelands: Recognize. Respect. Restore.'; Oilseeds Kisaan Mitra (ICAR-IIOR).",
      "Most likely to be asked")
)),

S("c-jun-people", "June 2026 — Awards, Appointments, Deaths and Books", (
plain("June's names: <b>Gen Dhiraj Seth</b> (Army chief), <b>D.K. Shivakumar</b> (Karnataka CM), <b>Khalilur Rahman</b> (UNGA President), "
      "<b>Vivek Aggarwal</b> (FATF Vice-President), five new Supreme Court judges, and the deaths of film-maker <b>Bharathiraja</b>, shooter "
      "<b>Jaspal Rana</b> and constitutional expert <b>Subhash C. Kashyap</b>.")
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["<b>Chief of the Army Staff</b> (31st)", "<b>Gen Dhiraj Seth</b>", "30 June; replaced Gen Upendra Dwivedi"],
  ["<b>Chief Minister, Karnataka</b>", "<b>D.K. Shivakumar</b>", "3 June; replaced Siddaramaiah"],
  ["<b>President, UN General Assembly</b> (81st)", "<b>Khalilur Rahman</b> (Bangladesh)", "Elected 2 June; took office 8 Sept"],
  ["<b>Vice-President, FATF</b>", "<b>Vivek Aggarwal</b> (IAS, Culture Secretary)", "July 2026 – June 2027; first Indian"],
  ["Chairperson, <b>National Statistical Commission</b>", "<b>Dr Saibal Chattopadhyay</b> (former Director, IIM Kolkata)", "17 June; members Shubhabrata Das, Satyendra Bahadur Singh, Madhavan Mukund"],
  ["Judges, Supreme Court", "Sheel Nagu, Shree Chandrashekhar, Sanjeev Sachdeva, Arun Palli, V. Mohana", "1 June"],
  ["Chief Justice, Patna High Court", "<b>Meenakshi Madan Rai</b>", "2 June"],
  ["RBI Deputy Governor (re-appointed)", "<b>Swaminathan J</b>", "2 years from 26 June"],
  ["Commander-in-Chief, <b>Andaman and Nicobar Command</b> (20th)", "Vice Adm <b>Vineet McCarty</b>", "1 June; India's only tri-service command"],
  ["Executive Director for India, <b>World Bank</b>", "<b>Neelkanth Mishra</b> (economist)", "June"])
+ h("Awards and honours")
+ table(["Award", "Winner", "Note"],
  ["<b>UN Military Gender Advocate of the Year</b>", "<b>Major Abhilasha Barak</b> (Indian Army)", "Serving with UNIFIL, Lebanon (7 June)"],
  ["Slovakia's <b>Order of the White Double Cross, First Class</b>", "PM Modi", "15 June, Bratislava"],
  ["Seychelles's <b>'Guardian of the Blue Horizon'</b>", "PM Modi", "28 June — first time given"],
  ["Gallantry awards (8 June)", "7 Kirti Chakras, 15 Vir Chakras, 29 Shaurya Chakras", "Defence Investiture Ceremony, Phase I"],
  ["<b>Sangeet Natak Akademi</b> awards (10 June)", "7 <b>Akademi Fellows (Akademi Ratna)</b> and 108 Akademi Puraskars for 2024 and 2025", "Fellowship limited to 40 living people at a time"],
  ["Padma awards 2026", "Civil Investiture Ceremony-II, 23 June", "Rashtrapati Bhavan"],
  ["National Awards for e-Governance 2026", "17 projects; <b>Panchayat Advancement Index</b> — Gold; <b>e-Jagriti</b> (consumer cases) — Silver", "DARPG"])
+ h("Deaths")
+ table(["Person (date)", "Known for"],
  ["<b>Bharathiraja</b> (10 June, 84)", "Tamil film director; pioneer of village-life cinema (<i>16 Vayathinile</i>)"],
  ["<b>Jaspal Rana</b> (12 June, 49)", "Pistol shooter (Asian Games gold) and coach of Manu Bhaker; Padma Shri"],
  ["<b>Dr Subhash C. Kashyap</b> (4 June, 97)", "Former Lok Sabha Secretary-General; constitutional expert and author"],
  ["<b>Salim Kumar</b> (6 June, 56)", "Malayalam actor; National Award for <i>Adaminte Makan Abu</i>"],
  ["<b>Pahlaj Nihalani</b> (4 June, 76)", "Film producer; former CBFC chairperson"],
  ["<b>Jagannath Prasad Das</b> (3 June, 90)", "Odia writer and poet"],
  ["<b>Robert A.F. Thurman</b> (16 June, 84)", "US scholar of Tibetan Buddhism; Padma Shri"],
  ["<b>David Hockney</b> (11 June, 88)", "British painter (Pop Art)"],
  ["<b>François Englert</b> (18 June, 93)", "Belgian physicist; <b>Nobel Physics 2013</b> with Peter Higgs (Higgs mechanism)"],
  ["<b>Marjane Satrapi</b> (3 June, 56)", "Iranian-French author of the graphic novel <i>Persepolis</i>"],
  ["<b>Alan Greenspan</b> (June, 100)", "Former chair of the US Federal Reserve (1987–2006)"],
  ["<b>Peabo Bryson</b> (2 June, 75)", "US singer ('A Whole New World')"])
+ h("Books released")
+ ul("<i>When Audit Matters: CAG Interventions That Made a Difference</i> — edited by former CAG <b>Vinod Rai</b>; released by the Vice-President (3 June).",
     "<i>VIP Culture in India: Power, Privilege and the Distance from Democracy</i> — released by the Vice-President (24 June).",
     "A book on the <b>Bhawaiya</b> folk music of North Bengal and Assam — released by the Vice-President (25 June).")
+ trap("The FATF Vice-President is <b>Vivek Aggarwal</b> — FATF's President is not Indian. Senior Advocate <b>V. Mohana</b> went to the Supreme Court "
       "<b>directly from the Bar</b>, not from a High Court.")
+ key("Army chief Gen Dhiraj Seth (31st, 30 June); Karnataka CM D.K. Shivakumar (3 June); UNGA President Khalilur Rahman (Bangladesh); FATF VP Vivek Aggarwal (first Indian); "
      "NSC chair Saibal Chattopadhyay; SC judges incl. V. Mohana; Abhilasha Barak — UN Military Gender Advocate; PM — Order of the White Double Cross (Slovakia), "
      "Guardian of the Blue Horizon (Seychelles); died — Bharathiraja, Jaspal Rana, Subhash Kashyap, François Englert, Alan Greenspan.",
      "Most likely to be asked")
)),

S("c-jun-sports", "June 2026 — Sports", (
plain("<b>R. Praggnanandhaa</b> won <b>Norway Chess</b>. <b>Alexander Zverev</b> and <b>Mirra Andreeva</b> won their first Grand Slams at the "
      "French Open. The <b>48-team FIFA World Cup</b> began on 11 June. India's women won the <b>FIH Hockey Nations Cup</b> and the "
      "<b>SAFF Championship</b>, and India hosted the first <b>World Yogasana Championship</b>.")
+ h("Norway Chess 2026 — Praggnanandhaa wins (Oslo, 25 May – 5 June)")
+ p("<b>R. Praggnanandhaa</b> won the Open section with 18 points, ahead of Wesley So (17) and Alireza Firouzja (15.5), beating "
    "Magnus Carlsen on the way. World champion <b>D. Gukesh</b> finished last. The women's section was won by <b>Bibisara Assaubayeva</b> "
    "(Kazakhstan); Divya Deshmukh was 5th and Humpy Koneru 6th.")
+ h("French Open 2026 (125th edition, Roland Garros, 24 May – 7 June)")
+ table(["Event", "Winner", "Note"],
  ["Men's singles", "<b>Alexander Zverev</b> (Germany)", "Beat Flavio Cobolli (Italy) in five sets; <b>first Grand Slam</b>; first German men's major champion since Boris Becker (1996)"],
  ["Women's singles", "<b>Mirra Andreeva</b> (Russia)", "Beat Maja Chwalińska (Poland); first Grand Slam, aged 19"],
  ["Men's doubles", "Marcel Granollers / Horacio Zeballos", "Defended their title"],
  ["Women's doubles", "Kateřina Siniaková / Taylor Townsend", "—"],
  ["Mixed doubles", "Sara Errani / Andrea Vavassori", "Italy"])
+ h("FIFA World Cup 2026 begins — 11 June")
+ p("The 23rd World Cup opened on <b>11 June</b> at <b>Estadio Azteca, Mexico City</b>. It was the first with <b>48 teams</b> and <b>104 matches</b>, "
    "played in <b>16 cities</b> across three hosts — <b>USA (11), Mexico (3), Canada (2)</b>. Debutants: Cape Verde, Curaçao, Jordan and "
    "Uzbekistan. (Spain won the final on 19 July.)")
+ h("Indian results")
+ table(["Event", "Result"],
  ["<b>FIH Hockey Women's Nations Cup</b> (21 June)", "<b>India won</b> (beat New Zealand in the final) — earns promotion to the <b>FIH Pro League</b>; India's second Nations Cup title (first in 2022)"],
  ["<b>SAFF Women's Championship</b> (7 June)", "<b>India won</b>, beating Bangladesh in the final — India's sixth title"],
  ["<b>Men's U18 Hockey Asia Cup</b> (6 June)", "<b>India won</b> (beat hosts Japan in the final); women's U18 team won <b>bronze</b>"],
  ["<b>AVC Men's Volleyball Cup</b>, Gandhinagar", "India's <b>first-ever medal (bronze)</b>, in the first edition hosted by India; FIVB ranking up from 60th to 42nd"],
  ["<b>First World Yogasana Championship</b>", "Ahmedabad (EKA Arena), 4–8 June; opened by PM Modi by video link"],
  ["<b>Global Skills Challenge</b>, Australia", "Team India — 3 gold, 1 silver, 1 bronze"])
+ h("Other sports news")
+ ul("<b>ICC Women's T20 World Cup</b> in England and Wales began on 12 June (final 5 July; Australia won).",
     "Shooter and coach <b>Jaspal Rana</b> died on 12 June, aged 49.",
     "The <b>National Sports Board</b> search committee was set up under the National Sports Governance Act, 2025 (15 June).")
+ trap("Norway Chess 2026 was won by <b>Praggnanandhaa</b>, not Gukesh (who came last). Zverev's first major came at the <b>French Open</b> 2026. "
       "The 2026 World Cup opened in <b>Mexico City</b> (Azteca) but the final was in New Jersey, USA.")
+ key("Norway Chess — Praggnanandhaa (Oslo; women: Assaubayeva); French Open — Zverev (first major, beat Cobolli), Andreeva (beat Chwalińska); FIFA WC from 11 June, "
      "Azteca, 48 teams, 104 matches, 16 cities; India women won FIH Nations Cup (Pro League promotion) and SAFF Championship; men's U18 Asia Cup won; "
      "AVC Volleyball Cup — India's first medal (bronze); first World Yogasana Championship, Ahmedabad.",
      "Most likely to be asked")
)),

S("c-jun-days", "June 2026 — Important Days", (
plain("June has many environment days. Learn the 2026 themes marked in bold and the host of World Environment Day.")
+ table(["Date", "Day", "2026 theme / note"],
  ["1 June", "<b>World Milk Day</b> (FAO)", "'Celebrating Women Farmers'"],
  ["2 June", "Telangana Formation Day", "Telangana became the 29th state in 2014 (now 28 states after J&amp;K became a UT in 2019)"],
  ["3 June", "<b>World Bicycle Day</b>", "<b>'Cycling for a Greener Future'</b>"],
  ["5 June", "<b>World Environment Day</b>", "Host <b>Azerbaijan</b>; <b>'Inspired by Nature. For Climate. For Our Future'</b>"],
  ["7 June", "World Food Safety Day", "—"],
  ["8 June", "World Oceans Day", "—"],
  ["12 June", "World Day Against Child Labour", "—"],
  ["14 June", "World Blood Donor Day", "Birthday of Karl Landsteiner (blood groups)"],
  ["15 June", "<b>Global Wind Day</b>", "<b>'Wind Energy: From Ambition to Acceleration'</b>; India's event in Goa"],
  ["17 June", "<b>World Day to Combat Desertification and Drought</b>", "<b>'Rangelands: Recognize. Respect. Restore.'</b> (2026 is the International Year of Rangelands and Pastoralists)"],
  ["19 June", "World Sickle Cell Day", "President Murmu at Omkareshwar (MP); National Sickle Cell Anaemia Elimination Mission screening target met early"],
  ["20 June", "World Refugee Day; Paschimbanga Divas (West Bengal Day)", "PM at Tarakeswar on Paschimbanga Divas"],
  ["21 June", "<b>12th International Day of Yoga</b>", "<b>'Yoga for Healthy Ageing'</b>; main event in <b>Kolkata</b>. Also <b>World Hydrography Day</b> and Music Day"],
  ["23 June", "Olympic Day; UN Public Service Day", "Balidan Diwas of Syama Prasad Mookerjee"],
  ["25 June", "<b>Samvidhan Hatya Diwas</b>", "Marks the Emergency declared on 25 June 1975 (Article 352)"],
  ["26 June", "International Day Against Drug Abuse and Illicit Trafficking", "'Nasha Mukt Bharat' week"],
  ["27 June", "<b>MSME Day</b>", "<b>'Human-Centered Entrepreneurship in an AI-Driven Future'</b>"],
  ["29 June", "<b>National Statistics Day</b> (20th)", "133rd birth anniversary of <b>P.C. Mahalanobis</b>; theme <b>'Unlocking the Potential of Administrative Data'</b>"],
  ["30 June", "Hul Diwas", "Santhal rebellion of 1855 (Sidhu and Kanhu Murmu)"])
+ trap("<b>National Statistics Day</b> (29 June) honours <b>P.C. Mahalanobis</b>; World Statistics Day is 20 October. IDY 2026's main event was in "
       "<b>Kolkata</b> (2025: Visakhapatnam). World Milk Day (1 June) is different from National Milk Day (26 November).")
+ key("5 June WED — Azerbaijan, 'Inspired by Nature. For Climate. For Our Future'; 21 June IDY (12th) — 'Yoga for Healthy Ageing', Kolkata; "
      "17 June Desertification Day — 'Rangelands: Recognize. Respect. Restore.'; 15 June Global Wind Day — 'From Ambition to Acceleration'; "
      "3 June Bicycle Day — 'Cycling for a Greener Future'; 29 June Statistics Day (Mahalanobis) — 'Unlocking the Potential of Administrative Data'; "
      "25 June Samvidhan Hatya Diwas.",
      "Most likely to be asked")
)),
]

PARTS = [("May 2026", "May", MAY_SECTIONS), ("June 2026", "June", JUN_SECTIONS)]
