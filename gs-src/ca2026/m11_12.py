"""Current affairs — November 2026 and December 2026 (1–3 Dec, plus events scheduled for the rest of December).

Researched 3 Dec 2026. Sources: UNFCCC, Carbon Brief and ENB (COP31); newsonair / All India Radio (Booker, Quad, ASEAN, Pralay,
GDP); DD News (GDP, WPI); MoSPI CPI press release; Booker Prize site and NPR; White House / Australian PM joint Quad release;
Drishti IAS (ASEAN–India and EAS outcomes); Chinese MFA (APEC Shenzhen Outlook); Commonwealth Secretariat and Wikipedia (CHOGM);
Wikipedia (World Chess Championship 2026, UNSG selection 2026, US elections 2026, Men's Asian Champions Trophy 2026, India tour of
New Zealand 2026–27, North Indian Ocean cyclones 2026); GKToday and Barristery monthly lists used as leads.
Already-verified figures (GDP Q2, CPI, WPI, GST Oct, Rabi NBS, foodgrain and horticulture estimates) match asrb_gk/numbers.py,
asrb_gk/schemes.py and rcf_ga/fert.py. Items that could not be confirmed were left out.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

# ───────────────────────────── NOVEMBER 2026 ─────────────────────────────

NOV_SECTIONS = [

S("c-nov-national", "November 2026 — National", (
plain("November's big national stories: the Cabinet cleared a Constitution amendment to raise the Lok Sabha ceiling to "
      "<b>850 seats</b>, a <b>two-year extension for Agniveers</b>, a ₹77,101-crore package (mostly fertiliser subsidy), and new schemes "
      "for critical minerals and construction equipment. Nepal's Prime Minister made his first visit, and India hosted the IORA "
      "ministers' meeting.")
+ h("Constitution (132nd Amendment) Bill, 2026 — Lok Sabha ceiling of 850 seats (Cabinet, 27 Nov)")
+ p("On <b>27 November</b> the Union Cabinet approved the <b>Constitution (132nd Amendment) Bill, 2026</b>. It raises the "
    "<b>maximum</b> size of the Lok Sabha to <b>850</b> seats (up to 815 from states and 35 from Union Territories). Today the Lok Sabha "
    "has <b>543</b> elected seats. The ceiling for state Assemblies would rise from 500 to 650. Seats would be re-drawn by a new "
    "delimitation, with each state's relative share protected; a <b>Delimitation (Second) Bill, 2026</b> is to replace the bill pending "
    "since April. It is a bill, <b>not yet law</b>.")
+ p("Why it matters: seat numbers have been frozen on the <b>1971 Census</b> since the 42nd Amendment (1976), extended by the "
    "<b>84th Amendment (2001)</b>. The earlier <b>131st Amendment Bill</b> failed to get the special majority on 17 April 2026. "
    "The bill also links the start of <b>women's reservation</b> (one-third of seats, <b>106th Amendment</b>, in force from "
    "16 April 2026) to the first delimitation after this amendment.")
+ ul("Articles involved: <b>81</b> (composition of Lok Sabha), <b>82</b> (readjustment after each census), <b>170</b> (state Assemblies), "
     "<b>330/332</b> (SC/ST seats), <b>334A</b> (women's reservation), <b>368</b> (amendment procedure).",
     "A change in representation of states needs a <b>special majority</b> in both Houses and ratification by at least <b>half the states</b> (Art. 368(2)).")
+ h("Cabinet, 4 November — Agniveers, critical minerals, statistics")
+ table(["Decision", "Detail"],
  ["<b>Agniveers: two-year extension</b>", "Up to <b>75%</b> of each batch may serve 2 more years after the 4-year term (voluntary), with higher pay and a bigger Seva Nidhi; "
   "they can then seek absorption. Announced by CDS Gen N.S. Raja Subramani. The first batch (2022) leaves: Navy 21 Nov, IAF 21 Dec, Army 31 Dec 2026"],
  ["<b>Capex Support Scheme to Promote Critical Mineral Processing</b>", "<b>₹2,814 crore</b>, 2026-27 to 2030-31; 30% capital subsidy for <b>4 plants — 2 lithium, 2 nickel</b> "
   "(minimum 30,000 t and 50,000 t); cobalt recovered as a by-product. Minister: G. Kishan Reddy (Coal and Mines)"],
  ["Statistical system upgrade", "About <b>₹4,371 crore</b> to modernise data collection (MoSPI)"])
+ p("Background: the <b>Agnipath scheme</b> began on <b>14 June 2022</b> — 4-year engagement (6 months' training), up to 25% absorbed, no pension, "
    "a lump-sum Seva Nidhi on exit.")
+ h("Cabinet, 11 November — ₹77,101-crore package")
+ table(["Item", "Amount / detail"],
  ["<b>P&amp;K fertiliser subsidy, Rabi 2026-27</b> (1 Oct 2026 – 31 Mar 2027)", "<b>₹62,370 crore</b> (Rabi 2025-26: ₹37,952 crore) — see Environment and agriculture"],
  ["<b>Yuge Yugeen Bharat National Museum</b>", "<b>₹3,230 crore</b>, in North and South Block, New Delhi"],
  ["Noida–Greater Noida Metro (Aqua Line extension)", "₹2,390 crore; 8.45 km, Sector 51 to Greater Noida Sector 4, 5 elevated stations"],
  ["<b>Credit Guarantee Fund for Micro Units (CGFMU)</b>", "Extended to <b>31 March 2031</b>, corpus <b>₹5,000 crore</b> — guarantees <b>PM Mudra Yojana</b> loans"],
  ["<b>Stand-Up India</b>", "Extended to 31 March 2031 (loans of ₹10 lakh–₹1 crore for SC/ST and women entrepreneurs; launched 5 April 2016)"])
+ h("Cabinet, 25 November — infrastructure and manufacturing")
+ table(["Decision", "Detail"],
  ["<b>Construction and Infrastructure Equipment (CIE) scheme</b>", "<b>₹11,000 crore</b>, 8 years (2026-27 to 2033-34), Ministry of Heavy Industries; sales-linked incentive of 13% falling to 8%; "
   "covers tunnel boring machines, ship-to-shore cranes, excavators. India's CIE industry is the world's 3rd largest"],
  ["<b>Greenfield airport at Silchar</b> (Doloo, Cachar, Assam)", "<b>₹2,014 crore</b>, by AAI; 2,705-m runway for A-320; 1 million passengers a year; replaces the civil enclave on defence land"],
  ["<b>Second container terminal, Kamarajar Port</b> (Ennore, Tamil Nadu)", "<b>₹4,288 crore</b>, PPP (DBFOT), 40-year concession, 2 million TEU a year. Kamarajar is India's only corporatised major port"],
  ["India–Singapore MoU", "Aviation maintenance, repair and overhaul (MRO)"],
  ["<b>NIPU-2026</b> (National Investment Policy for Urea)", "Six brownfield urea projects of 1.27 MTPA each = <b>7.62 MTPA</b>, about ₹54,000–55,000 crore: MFL Chennai, NFL Nangal, KRIBHCO Shahjahanpur, "
   "Chambal Gadepan, IFFCO/IPL Jagdishpur, and <b>Matix Panagarh (the only coal-gasification one)</b>; five use LNG. Policy notified 30 July 2026"])
+ h("Nepal PM Balen Shah's first visit (22–23 Nov)")
+ p("Nepal's Prime Minister <b>Balendra (Balen) Shah</b> — in office since March 2026 — made India his first bilateral visit. "
    "<b>Eight MoUs</b> were signed on 23 November (satellite communication using the <b>South Asia Satellite</b>, police training, governance, "
    "health, traditional medicine, livestock, fisheries, urban development). India announced a development package of "
    "<b>NPR 24,000 crore</b> (about ₹15,000 crore) for post-flood rebuilding.")
+ ul("Launched: <b>Sarayu–Kamala Express</b> (Ayodhya–Janakpur); Dharchula–Darchula motorable bridge; ICP at Banbasa.",
     "Foundation stone: <b>669 MW Lower Arun</b> hydro project; petroleum terminal at Jhapa (Siliguri–Jhapa pipeline). "
     "Phase II of the <b>Motihari–Amlekhgunj</b> oil pipeline (South Asia's first cross-border oil pipeline, 2019) dedicated.")
+ h("Other national news")
+ table(["Date", "Event", "Detail"],
  ["2 Nov", "8 <b>Next Generation Corvettes</b> ordered", "₹53,866.50 crore — GRSE (5) and Goa Shipyard (3); replace Khukri and Kora classes; first ship by 2030"],
  ["5–6 Nov", "GRAP Stage III in Delhi-NCR", "Air pollution curbs; Punjab had 2,787 stubble-burning cases by 6 Nov"],
  ["11–13 Nov", "Kulgam attack and encounter (J&amp;K)", "3 CRPF men hurt on 11 Nov; the LeT commander behind it killed on 18 Nov"],
  ["26 Nov", "<b>77th Constitution Day</b>", "Updated Constitution released in all <b>22 Eighth Schedule languages</b>; Samvidhan Divas declared in 2015"],
  ["27 Nov", "<b>25th IORA Council of Ministers</b>, New Delhi", "India chairs IORA 2025–27; 23 members, 12 dialogue partners; vision <b>MAHASAGAR</b>"],
  ["28 Nov", "Supreme Court on election age", "Refused a plea to lower the minimum age to contest (25 for Lok Sabha/Assembly, 30 for Rajya Sabha/Council — Articles 84 and 173); petition withdrawn"],
  ["28 Nov", "<b>NAVYA 2.0</b> launched, Haridwar", "Vocational training for adolescent girls; MWCD and MSDE; 100 districts in 24 states/UTs"],
  ["28 Nov", "Thiruparankundram Hill, Madurai", "CRPF took security control after a Supreme Court order"],
  ["Nov", "Vayo Samman Rashtriya Abhiyan", "Campaign for senior citizens, launched 4 Nov (linked to Atal Vayo Abhyuday Yojana)"])
+ trap("850 is a <b>ceiling</b>, not the new number of seats, and the 132nd Amendment is still a <b>bill</b>. The present Lok Sabha size (543) rests on the "
       "<b>1971</b> Census. Agnipath allows 25% absorption; the new rule lets <b>75%</b> serve <b>two extra years</b> — it is not 75% permanent absorption.")
+ key("132nd Amendment Bill (Cabinet 27 Nov) — Lok Sabha ceiling 850 (815 states + 35 UTs), Assemblies 650; Agniveer 2-year extension for 75% (4 Nov); "
      "critical-mineral processing ₹2,814 crore (lithium, nickel); Rabi NBS ₹62,370 crore (11 Nov); CGFMU (Mudra guarantees) and Stand-Up India to 2031; "
      "CIE scheme ₹11,000 crore; Silchar airport ₹2,014 crore; Kamarajar 2nd container terminal ₹4,288 crore; NIPU-2026 six urea plants 7.62 MTPA; "
      "Nepal PM Balen Shah visit — 8 MoUs, Lower Arun 669 MW; IORA ministers in New Delhi (27 Nov); 8 NGC corvettes ₹53,866.5 crore.",
      "Most likely to be asked")
)),

S("c-nov-economy", "November 2026 — Economy, Banking and Business", (
plain("November's data showed fast growth with high inflation: <b>GDP grew 7.9%</b> in July–September, but <b>retail inflation (6.09%)</b> "
      "crossed the RBI's 6% upper limit and <b>wholesale inflation hit 12.29%</b>, driven by fuel. The US also threatened a tariff "
      "under <b>Section 301</b>.")
+ h("Data released in November 2026")
+ table(["Indicator", "Figure", "Released / note"],
  ["<b>GDP, Q2 2026-27</b> (July–Sept)", "<b>7.9%</b> (Q1: 7.8%)", "30 Nov, MoSPI (base 2022-23). Beat the RBI's projection of 7.2%; agriculture/primary sector weak, manufacturing and construction strong"],
  ["<b>CPI inflation, October</b>", "<b>6.09%</b> (Sept: 5.54%)", "12 Nov, NSO (base 2024). Rural 6.63%, urban 5.41%; <b>food inflation 8.94%</b>. First breach of the 6% upper limit in about two years"],
  ["<b>WPI inflation, October</b>", "<b>12.29%</b> (Sept: 11.39%)", "Mid-Nov, DPIIT (base 2022-23). Highest in the new series; <b>fuel and power 32.84%</b>; primary articles 9.24%"],
  ["<b>GST, October</b>", "<b>₹2.31 lakh crore</b> gross (+22.9%)", "1 Nov; April–October total ₹14.78 lakh crore (+13.2%)"],
  ["Forex reserves", "<b>$719.55 billion</b>", "Week to 6 Nov (record: $785.7 bn, Sept 2026)"])
+ p("Why it matters: CPI above 6% is a <b>failure of the inflation target</b> if it lasts three quarters in a row; the RBI's next MPC meeting is "
    "<b>2–4 December</b>. The repo rate is <b>5.50%</b> after the October 2026 hike.")
+ h("RBI and regulators")
+ table(["Date", "Action", "Detail"],
  ["3 Nov", "<b>IRDAI</b> four-part motor policy", "Third-party, occupant/pillion liability, personal accident, own damage; uniform wording and sale on <b>Bima Sugam</b> from <b>15 Dec 2026</b>"],
  ["23 Nov", "<b>RBI D-SIB list 2026</b>", "Unchanged: <b>SBI</b> (bucket 4, extra CET1 0.80%), <b>HDFC Bank</b> (bucket 2, 0.40%), <b>ICICI Bank</b> (bucket 1, 0.20%)"],
  ["25 Nov", "<b>Rahul Madan</b> took charge as IBBI Chairperson", "Succeeded Ravi Mital (retired Sept 2026). IBBI set up in 2016 under the Insolvency and Bankruptcy Code"],
  ["27 Nov", "White Label ATM Operators Directions, 2026", "Net worth <b>₹100 crore</b> at all times; ATMs in metro:semi-urban:rural ratio of at least 1:2:3; under the Payment and Settlement Systems Act, 2007"],
  ["Nov", "RBI allows NSE to start corporate bond index futures", "—"])
+ h("Trade: USTR Section 301 finding (25–26 Nov)")
+ p("On <b>25 November</b> the US Trade Representative held that India's industrial policies (Make in India, Atmanirbhar Bharat, PLI) create "
    "'structural excess capacity' that burdens US trade, and proposed a tariff of <b>up to 25%</b> on all Indian goods (17% if a reciprocal trade deal is reached). "
    "India <b>rejected</b> the finding on 26 November. The probe began on 11 March 2026 and covered 16 economies; hearings start 25 January 2027.")
+ h("Business and markets")
+ table(["Item", "Detail"],
  ["<b>NSE</b> — world's 3rd-largest listed exchange operator", "Market value about $64 billion on 26 Nov, ahead of Deutsche Börse and LSE (behind CME and ICE). NSE listed on 24 Sept 2026"],
  ["<b>BPCL</b> Ramayapatnam refinery (Andhra Pradesh)", "Board approved ₹1.27 lakh crore (28 Nov): 9 MMTPA refinery + 1.5 MMTPA ethylene cracker"],
  ["Hindustan Zinc", "₹80,000 crore expansion plan (Nov)"],
  ["PLI review (NITI Aayog with IIM Ahmedabad)", "14 sectors to March 2026: investment about ₹2.4 lakh crore, production about ₹22.7 lakh crore, about 8.5 lakh jobs"],
  ["<b>Climate Change Performance Index 2027</b>", "India <b>28th</b> (down 5 from 23rd); top 3 places left empty, Denmark 4th; released 11 Nov at COP31 by Germanwatch, NewClimate Institute and CAN"])
+ trap("CPI comes from the <b>NSO (MoSPI)</b> on the 12th; WPI comes from <b>DPIIT</b> around the 14th. The RBI targets <b>CPI</b>, so the 6.09% reading — "
       "not the 12.29% WPI — is the one that breaches the 2–6% band. D-SIB bucket 4 (SBI) needs the <b>highest</b> extra capital.")
+ key("GDP Q2 FY27 7.9% (30 Nov; Q1 7.8%); CPI Oct 6.09%, food 8.94% (above 6% limit); WPI Oct 12.29%, fuel and power 32.84%; GST Oct ₹2.31 lakh crore; "
      "repo 5.50% before the 2–4 Dec MPC; D-SIBs SBI, HDFC, ICICI; IBBI chair Rahul Madan; white-label ATM net worth ₹100 crore; "
      "USTR Section 301 — up to 25% tariff proposed, India rejected; NSE 3rd-largest exchange operator; CCPI 2027 India 28th; IRDAI motor rules from 15 Dec.",
      "Most likely to be asked")
)),

S("c-nov-intl", "November 2026 — International", (
plain("A summit-heavy month: <b>CHOGM</b> in Antigua, <b>COP31</b> in Antalya, the <b>ASEAN–India, East Asia and Quad</b> summits in Manila, "
      "and <b>APEC</b> in Shenzhen. In the US, the Democrats won both Houses of Congress. The race for the next UN Secretary-General was still open.")
+ h("Summits in November 2026")
+ table(["Summit", "When / where", "Key facts and outcome"],
  ["<b>CHOGM</b> (28th)", "3–4 Nov, <b>St John's, Antigua and Barbuda</b>", "Theme 'Accelerating Partnerships and Investment for a Prosperous Commonwealth'; chair PM <b>Gaston Browne</b>; "
   "communiqué on climate finance for small island states, WTO reform, Commonwealth Trade Portal. India was represented by <b>S. Jaishankar</b>. "
   "Secretary-General: Shirley Ayorkor Botchwey (Ghana). 56 members"],
  ["<b>COP31</b> (UN climate)", "9–22 Nov, <b>Antalya, Türkiye</b>", "Presidency Türkiye (President <b>Murat Kurum</b>); Australia's Chris Bowen 'President of negotiations'. "
   "The 'Antalya Pact' cover text was <b>rejected</b>; see Environment"],
  ["<b>23rd ASEAN–India Summit</b> and <b>21st East Asia Summit</b>", "17 Nov, <b>Manila</b> (Philippines chair)", "2026 = <b>ASEAN–India Year of Maritime Cooperation</b>; joint statement on disaster preparedness; "
   "India offered <b>free e-visas</b> to citizens of all 11 ASEAN states; long-term maritime cooperation plan"],
  ["<b>Quad Leaders' Summit</b>", "17 Nov, Manila", "Modi, Trump, Albanese, Takaichi; <b>Indo-Pacific Maritime Surveillance Collaboration</b>; AI, cyber and undersea-cable work; "
   "first <b>Quad Business Leaders' Forum</b> in early 2027"],
  ["<b>APEC</b> Leaders' Meeting", "Ended 19 Nov, <b>Shenzhen, China</b>", "Adopted the '<b>Shenzhen Outlook</b>: Building an Asia-Pacific Community to Prosper Together'; 21 economies; "
   "next host <b>Vietnam (2027)</b>. India is not an APEC member"])
+ h("India at the East Asia Summit — four proposals")
+ ol("Seafarers' Safety Initiative.", "EAS Cyber Crime Conference at the National Forensic Sciences University.",
     "EAS Maritime Heritage Festival at <b>Lothal</b> (Gujarat), where the National Maritime Heritage Complex is being built.",
     "EAS University Heads Conclave at <b>Nalanda</b> in 2027.")
+ ul("ASEAN: founded <b>8 Aug 1967</b> (Bangkok Declaration), HQ <b>Jakarta</b>, <b>11 members</b> after <b>Timor-Leste</b> joined in 2025.",
     "EAS: first summit Kuala Lumpur 2005; US and Russia joined in 2011; now 19 countries. India–ASEAN: Comprehensive Strategic Partnership since 2022; Act East Policy since 2014.",
     "Quad: India, US, Japan, Australia; revived in 2017 (began after the 2004 tsunami).")
+ h("India's bilateral and multilateral diplomacy")
+ table(["Date", "Event", "Detail"],
  ["7 Nov", "India–EU conclude <b>Horizon Europe</b> association talks", "EU's research programme, €93.5 billion (2021–27); association expected from January 2027"],
  ["Nov", "<b>ITU</b> Plenipotentiary Conference, Doha", "India elected to the ITU Council (2027–30) and chosen to host the next Plenipotentiary (<b>PP-30, 2030</b>). ITU HQ: Geneva"],
  ["18–19 Nov", "4th <b>India–Japan 2+2</b> dialogue, Tokyo (scheduled)", "Rajnath Singh and S. Jaishankar with Shinjiro Koizumi and Toshimitsu Motegi"],
  ["22–23 Nov", "Nepal PM Balen Shah in India", "8 MoUs; see National"],
  ["27 Nov", "25th IORA Council of Ministers", "New Delhi; India chair 2025–27"],
  ["28 Nov", "5th <b>India–Denmark Joint Commission</b>, New Delhi", "Joint Action Plan <b>2027–31</b> for the Green Strategic Partnership (2020)"])
+ h("Elections and leaders abroad")
+ table(["Country / body", "What happened"],
  ["<b>USA</b> — midterm elections, 3 Nov", "<b>Democrats won both the House and the Senate</b> — first full Democratic control of Congress since 2023; a check on President Trump's last two years"],
  ["<b>European Central Bank</b>", "EU leaders backed <b>Pablo Hernández de Cos</b> (Spain, head of the BIS) on 26 Nov to succeed Christine Lagarde; formal appointment due in December; 8-year term"],
  ["<b>UN Secretary-General race</b>", "Straw polls on 5, 20 and 30 Nov. On 30 Nov <b>Rebeca Grynspan</b> (Costa Rica) led with 11 'encourage' votes but still had 2 'discourage' votes from permanent members. "
   "Other candidates include Lana Nusseibeh (UAE), Carolyn Rodrigues-Birkett (Guyana), Rafael Grossi (Argentina). No one recommended yet; <b>Guterres's term ends 31 Dec 2026</b>"],
  ["<b>Miss Universe</b> (75th)", "<b>Jennifer Barreto (Puerto Rico)</b>, San Juan — first married woman and mother to win; India's Kaziah Liz Mejo reached the top 30"])
+ trap("The 2026 East Asia Summit was the <b>21st</b> and the ASEAN–India summit the <b>23rd</b> — both in <b>Manila</b>. APEC 2026 was in <b>Shenzhen</b>, and the "
       "2027 host is Vietnam. CHOGM was in <b>Antigua and Barbuda</b> (the 2024 one was in Samoa). The UN Secretary-General is <b>appointed by the General Assembly</b> "
       "on the <b>Security Council's</b> recommendation, where the P5 have a veto.")
+ key("CHOGM 28th — St John's, Antigua (3–4 Nov), chair Gaston Browne; COP31 Antalya 9–22 Nov; 23rd ASEAN–India and 21st EAS — Manila 17 Nov, "
      "ASEAN–India Year of Maritime Cooperation, free e-visas for ASEAN; Quad — Manila 17 Nov, Maritime Surveillance Collaboration; APEC — Shenzhen Outlook, "
      "next Vietnam; US midterms — Democrats won both Houses; Horizon Europe deal 7 Nov; India to host ITU PP-30 (2030); ECB — Hernández de Cos; "
      "UNSG — Grynspan leads, not chosen yet; Miss Universe — Jennifer Barreto (Puerto Rico).",
      "Most likely to be asked")
)),

S("c-nov-scitech", "November 2026 — Science, Technology, Space and Defence", (
plain("Defence led the month: the <b>Pralay</b> missile test, the order for eight <b>Next Generation Corvettes</b>, and delivery of the last "
      "<b>Project 17A</b> frigate. ISRO worked to bring the <b>PSLV</b> back after two failures. Several naval exercises were held with "
      "Oman, Myanmar, Japan and Canada.")
+ h("Missiles and weapons")
+ table(["Date", "System", "Detail"],
  ["5 Nov", "<b>Pralay</b>", "Quasi-ballistic surface-to-surface missile (DRDO), tested from <b>Dr APJ Abdul Kalam Island</b> off Odisha in user-evaluation trials; induction 'imminent'"],
  ["Nov", "<b>Bhargavastra</b>", "Low-cost counter-drone (micro-missile) system completed field trials at Pokhran"],
  ["23 Nov", "<b>JWALA MK-1</b>", "Counter-drone system tested"])
+ h("Navy")
+ table(["Date", "Event", "Detail"],
  ["2 Nov", "<b>8 Next Generation Corvettes</b> ordered", "₹53,866.50 crore; <b>GRSE (5)</b> and <b>Goa Shipyard (3)</b>; first Navy-designed warships given to DPSUs by competition"],
  ["27 Nov", "<b>Vindhyagiri</b> delivered", "<b>7th and last</b> Project 17A (Nilgiri-class) stealth frigate, built by GRSE Kolkata; 149 m, 6,670 t, BrahMos and Barak-8; 75% indigenous; "
   "commissioning within 2 months. Four P17A ships were built by MDL Mumbai, three by GRSE"])
+ h("Military exercises")
+ table(["Exercise", "With", "Where / when"],
  ["<b>Naseem Al Bahr</b> (15th)", "Oman (navy)", "Muscat, about 8–12 Nov; INS Surat. First held 1993"],
  ["<b>IMNEX-26</b> (8th)", "Myanmar (navy)", "Visakhapatnam and Bay of Bengal, 10–14 Nov; INS Rana and INS Sumedha"],
  ["<b>Sea Vigil-26</b>", "India only (coastal security)", "Began about 11 Nov, along the whole coast"],
  ["<b>JAIMEX 2026</b>", "Japan (navy)", "Mid-Nov; INS Sahyadri"],
  ["Navy exercise", "Canada", "At sea, about 19 Nov"],
  ["<b>Harimau Shakti-VI</b>", "Malaysia (army)", "Malaysia, from 20 Nov"],
  ["<b>Surya Kiran</b>", "Nepal (army)", "Began 23 Nov"])
+ p("The Quad also announced its <b>first joint military exercise</b>, planned for 2027 (reported 18 Nov).")
+ h("Space")
+ ul("<b>12 Nov</b> — ISRO static-tested an upgraded <b>PSLV third stage (PS3)</b> at Sriharikota. The PS3 failed on <b>PSLV-C61</b> (May 2025, EOS-09 lost) and "
     "<b>PSLV-C62</b> (12 Jan 2026, EOS-N1 lost); the PSLV stayed grounded until it is fixed.",
     "<b>Gaganyaan G1</b> (first uncrewed flight) slipped again; reports in late November said it was unlikely before early 2027.",
     "<b>Chandrayaan-3</b> data showed three distinct layers in the lunar soil near the south pole (Nov).",
     "Abroad: ESA's <b>Hera</b> sent images of the Didymos–Dimorphos asteroid pair hit by NASA's DART (2022); ESA–JAXA <b>BepiColombo</b> confirmed safe in Mercury orbit; "
     "<b>Voyager 1</b> reached one light-day (about 26 billion km) from Earth.")
+ h("Technology and health")
+ table(["Item", "Detail"],
  ["<b>BharatGen Patram 1.5</b>", "Indian document-AI model (BharatGen is the government-backed Indian-language AI programme)"],
  ["Bengaluru Tech Summit 2026", "Theme 'AI &amp; Beyond'"],
  ["WHO", "First guidelines for type 1 diabetes in adults (Nov)"],
  ["Measles", "The US, Mexico and Bolivia lost 'measles elimination' status (Nov)"],
  ["Bird flu", "H5N1 confirmed at a poultry farm in Cuddalore (TN); India readied an indigenous H5N1 chicken vaccine"],
  ["World AMR Awareness Week", "18–24 Nov"])
+ trap("Pralay is a <b>quasi-ballistic</b> surface-to-surface missile, not a cruise missile. Project 17A has <b>7</b> frigates (MDL 4, GRSE 3); Vindhyagiri was the "
       "<b>last</b>. The PSLV failures were in the <b>third stage</b> (solid), not the cryogenic stage.")
+ key("Pralay test 5 Nov (Kalam Island, Odisha); 8 NGC corvettes ₹53,866.5 crore (GRSE 5, GSL 3); Vindhyagiri — 7th and last P17A frigate (GRSE, 27 Nov); "
      "Naseem Al Bahr — Oman (15th); IMNEX — Myanmar (8th); JAIMEX — Japan; Harimau Shakti — Malaysia; Surya Kiran — Nepal; Sea Vigil-26 — coastal; "
      "PSLV PS3 test 12 Nov after C61 and C62 failures; Gaganyaan G1 delayed to 2027.",
      "Most likely to be asked")
)),

S("c-nov-env", "November 2026 — Environment and Agriculture", (
plain("<b>COP31</b> in Antalya ended without its main deal. Two cyclones, <b>Murasu</b> and <b>Akvan</b>, hit the east coast. For farmers, the "
      "Cabinet nearly doubled the <b>Rabi fertiliser subsidy</b>, and the final 2025-26 estimates showed record <b>foodgrain</b> and "
      "<b>horticulture</b> output — but a weak monsoon pointed to the biggest fall in wheat area in 26 years.")
+ h("COP31, Antalya (9–22 November)")
+ p("The 31st UN climate conference was held in <b>Antalya, Türkiye</b>, under an unusual deal: <b>Türkiye</b> held the presidency (COP President "
    "<b>Murat Kurum</b>) and <b>Australia</b> (Chris Bowen) led the negotiations. It closed at 7:33 pm on 22 November — nearly <b>50 hours late</b>, the "
    "longest COP on record.")
+ table(["Outcome", "Detail"],
  ["<b>'Antalya Pact' rejected</b>", "The main cover decision was blocked by at least 32 countries (EU, UK, small islands) — no clear words on fossil fuels or a new adaptation-finance goal"],
  ["Adopted", "Phased work on the <b>just transition mechanism</b> (to be agreed at COP32); a taskforce for the <b>59 adaptation indicators</b>; Article 6 carbon-market rules; "
   "Climate Finance Work Programme to 2028; Adaptation Fund board reform; critical minerals named in a COP decision for the first time"],
  ["Failed", "<b>Sharm el-Sheikh joint work on agriculture and food security</b> — no agreement for the 2nd year; ocean, methane and mountain texts lost"],
  ["Outside the talks", "About 80 countries backed '35 by 35' (electricity = 35% of final energy use by 2035). <b>India and Sweden</b> launched <b>LeadIT 3.0</b> (industry transition)"],
  ["India", "Spoke for the <b>Like-Minded Developing Countries</b>; criticised the cover text for side-lining mandated items such as finance"],
  ["Next", "<b>COP32: Addis Ababa, Ethiopia</b>, 8–19 Nov 2027"])
+ h("Cyclones (Bay of Bengal)")
+ table(["Name (given by)", "Landfall", "Category"],
  ["Arnab (Bangladesh — 'ocean')", "Near Yanam / Andhra coast, 28–29 Oct", "Very severe cyclonic storm — first named storm of 2026"],
  ["<b>Murasu</b> (India — Tamil for a drum)", "Between <b>Ongole and Chirala, Andhra Pradesh</b>, night of 2–3 Nov", "Severe cyclonic storm"],
  ["<b>Akvan</b> (Iran — a mythical storm demon)", "Near <b>Gopalpur, Odisha</b>, 20 Nov (weakened)", "Severe cyclonic storm at peak"])
+ p("Names come from the list of 13 WMO/ESCAP Panel countries (2020 list of 169 names), used in turn. Next names: <b>Kaani</b>, Ngamann, Sail.")
+ h("Agriculture")
+ table(["Item", "Detail"],
  ["<b>NBS rates, Rabi 2026-27</b> (Cabinet 11 Nov)", "Per kg: <b>N ₹94.21</b>, <b>P ₹66.11</b>, K ₹2.38, S ₹10.42; total <b>₹62,370 crore</b> (+64%) — raised because ammonia, DAP and LNG prices jumped after the West Asia crisis; "
   "<b>DAP stays ₹1,350 per 50-kg bag</b>"],
  ["<b>Foodgrains 2025-26, final estimate</b>", "<b>378.54 million tonnes</b> — record (2024-25: 357.73 MT); rice 155.15 MT, wheat 122.06 MT, pulses 27.24 MT, oilseeds 43.26 MT (record)"],
  ["<b>Horticulture 2025-26, 3rd advance estimate</b> (17 Nov)", "<b>386.92 MT</b> — record, larger than foodgrains"],
  ["Wheat sowing", "Area forecast to fall about 6% to 31.6 million ha — steepest fall since 2000-01 — after the weakest monsoon in over a decade; wheat MSP (RMS 2027-28) ₹2,610"],
  ["<b>NIPU-2026</b> urea projects (25 Nov)", "Six plants, 7.62 MTPA extra urea; Matix Panagarh uses coal gasification"],
  ["<b>National Gopal Ratna Awards 2026</b>", "Announced 20 Nov, presented <b>26 Nov</b> (National Milk Day) in <b>Patna</b> by Union Minister Rajiv Ranjan (Lalan) Singh; under the Rashtriya Gokul Mission; top prize ₹5 lakh"],
  ["Milk", "India produced 247.87 MT of milk in 2024-25 — world's largest producer"])
+ h("Wildlife and places in the news")
+ table(["Item", "Detail"],
  ["<b>Cheetahs: 62</b> in India", "4 cubs born in the wild at <b>Kuno</b> (MP) on about 20 Nov to KOMG 3, the first Botswana-born female to breed in India; 43 of the 62 are India-born. Kuno targets 80 by 2027"],
  ["<b>Lonar Lake</b> (Buldhana, Maharashtra)", "Added to the IUGS 'Third 100 Geological Heritage Sites' (confirmed 13 Nov) — a meteorite crater in basalt, about 1.88 km wide. Earlier Indian IUGS sites: Mawmluh Cave (2022), Deccan Traps at Mahabaleshwar (2024)"],
  ["Maharashtra tiger plans", "Withdrew Tiger Conservation Plans of Sahyadri, Melghat, Pench and Bor (18 Nov) — sent without state approval (Section 38V, Wild Life Act)"],
  ["Coral reefs", "All 13 South Asian coral-reef ecoregions assessed as <b>critically endangered</b>"],
  ["Antarctic ozone hole 2026", "7th largest on record"],
  ["New species", "Two cave geckos (Meghalaya); a scorpion (Similipal, Odisha); catfish <i>Exostoma nasibarbatum</i> (Manipur); Indian bramble shark named a separate species"],
  ["Wayanad (Kerala)", "Set to be India's first e-waste-free district"])
+ trap("COP31's host was <b>Türkiye</b>, but <b>Australia</b> chaired the negotiations; COP32 is in <b>Ethiopia</b>, not Australia. Cyclone <b>Murasu</b> was named by "
       "<b>India</b> and hit <b>Andhra Pradesh</b>; <b>Akvan</b> was named by Iran and hit <b>Odisha</b>. The NBS rate for potash (K) did <b>not</b> change.")
+ key("COP31 Antalya 9–22 Nov — presidency Türkiye (Murat Kurum), negotiations Australia; Antalya Pact rejected; agriculture talks failed; COP32 Addis Ababa Nov 2027; "
      "Cyclone Murasu (India's name) — Ongole, AP, 2–3 Nov; Akvan (Iran) — Gopalpur, Odisha, 20 Nov; Rabi NBS ₹62,370 crore, N ₹94.21/kg; DAP ₹1,350; "
      "foodgrains 378.54 MT, horticulture 386.92 MT (records); Gopal Ratna — Patna 26 Nov; cheetahs 62; Lonar Lake — IUGS geoheritage; CCPI India 28th.",
      "Most likely to be asked")
)),

S("c-nov-people", "November 2026 — Awards, Appointments, Deaths and Books", (
plain("Top items: <b>M. John Harrison</b> won the <b>Booker Prize</b>; the <b>National Sports Awards</b> were given with <b>no Khel Ratna</b>; "
      "IFFI's Golden Peacock went to the Portuguese film <i>Aquí</i>; <b>Graça Machel</b> received the Indira Gandhi Peace Prize. "
      "Deaths included social reformer <b>Bunker Roy</b> and painter <b>Arpita Singh</b>.")
+ h("Awards")
+ table(["Award", "Winner", "Detail"],
  ["<b>Booker Prize 2026</b> (9 Nov, London)", "<b>M. John Harrison</b> (UK), <i>The End of Everything</i>", "At 81 the <b>oldest</b> winner and the <b>first science-fiction</b> writer to win; £50,000; judges chaired by <b>Mary Beard</b>"],
  ["<b>National Sports Awards 2025</b> (13 Nov, Rashtrapati Bhavan)", "<b>No Khel Ratna</b>; 17 Arjuna awards", "Arjuna incl. Tejaswin Shankar (decathlon), Divya Deshmukh and Vidit Gujrathi (chess); Arjuna (lifetime): <b>I. Arumainayagam</b> (1962 Asian Games football gold); "
   "Tenzing Norgay National Adventure Awards also given"],
  ["<b>57th IFFI</b>, Goa (20–28 Nov)", "Golden Peacock: <i>Aquí</i> (Tiago Guedes, Portugal–France)", "Best Director: Volker Schlöndorff (<i>Visitation</i>); Best Actor: <b>Rishab Shetty</b> (<i>Kantara: A Legend – Chapter 1</i>); "
   "Best Actress: Maya O'Rourke (<i>The Meltdown</i>); Country of Honour: <b>Spain</b>"],
  ["<b>Indira Gandhi Prize</b> for Peace, Disarmament and Development (2025)", "<b>Graça Machel</b> (Mozambique)", "Given 19 Nov in New Delhi; ₹1 crore"],
  ["<b>Infosys Prize 2026</b> (12 Nov)", "Six winners under 40", "Karthik Sastry (economics), Swarun Kumar (engineering/CS), Gautam Bhatia (humanities — constitutional law), Isha Jain (life sciences), "
   "Riddhipratim Basu (mathematics), Manoj Kumar Joshi (physical sciences); $100,000 each"],
  ["<b>Kamaladevi Chattopadhyay NIF Book Prize</b> 2026", "<b>Sam Dalrymple</b>, <i>Shattered Lands: Five Partitions and the Making of Modern Asia</i>", "₹15 lakh; announced 26 Nov"],
  ["Venice Biennale (61st art exhibition)", "India Pavilion won the <b>Visitors' Lion</b>", "'Geographies of Distance: Remembering Home', curated by Amin Jaffer (25 Nov)"],
  ["Mahatma Phule Samata Puraskar", "Javed Akhtar", "Lyricist and writer"],
  ["Miss Universe (75th)", "Jennifer Barreto (Puerto Rico)", "San Juan, Puerto Rico"])
+ h("Appointments")
+ table(["Post", "Person", "Note"],
  ["IBBI Chairperson", "<b>Rahul Madan</b>", "25 Nov; replaced Ravi Mital"],
  ["European Central Bank President (designate)", "<b>Pablo Hernández de Cos</b> (Spain)", "Backed by EU leaders 26 Nov; will succeed Christine Lagarde; first Spaniard to lead the ECB"],
  ["Army Director General Information Technology", "Lt Gen Sushil Chander Mahant", "7 Nov"],
  ["Tata International Chairman", "T.V. Narendran", "Nov"],
  ["IOA athletes' representatives", "Anju Bobby George (top), Rani Rampal, Dola Banerjee, Saina Nehwal; men: Gagan Narang, Yogeshwar Dutt, Vijender Singh, Kamlesh Mehta", "IOA elections, Nov"])
+ h("Deaths")
+ table(["Person", "Known for"],
  ["Ved Rahi (93)", "Dogri writer and film-maker (early Nov)"],
  ["Dr Ashok Kumar Mahapatra (74)", "Neurosurgeon (early Nov)"],
  ["Alan Jones (80)", "Australian; 1980 Formula One world champion"],
  ["<b>Arpita Singh</b> (89), 9 Nov", "Modernist painter; Padma Bhushan 2011"],
  ["<b>Bunker Roy</b> (81), 10 Nov", "Founder of the <b>Barefoot College</b>, Tilonia (Rajasthan) — trained rural 'solar mamas'"],
  ["Ujjal Biswas (72), 11 Nov", "Former West Bengal minister"],
  ["Strobe Talbott (80)", "US Deputy Secretary of State; led the <b>Jaswant Singh–Talbott talks</b> after the 1998 Pokhran tests"],
  ["Ramrao Wadkute, 22 Nov", "Rajya Sabha MP"])
+ trap("The 2026 <b>Booker</b> (English novel, November) went to M. John Harrison; the <b>International Booker</b> (translated fiction, May) went to <i>Taiwan Travelogue</i>. "
       "The <b>Indira Gandhi Prize</b> is given by a trust, not the government. No Khel Ratna was given for the 2025 cycle.")
+ key("Booker 2026 — M. John Harrison, <i>The End of Everything</i> (oldest, first sci-fi); National Sports Awards 13 Nov — no Khel Ratna, 17 Arjuna; IFFI 57th — <i>Aquí</i>, "
      "Rishab Shetty best actor, Spain country of honour; Indira Gandhi Prize — Graça Machel; Infosys Prize — 6 winners; NIF Book Prize — Sam Dalrymple; "
      "IBBI — Rahul Madan; ECB — Hernández de Cos; died — Bunker Roy (Barefoot College), Arpita Singh, Strobe Talbott.",
      "Most likely to be asked")
)),

S("c-nov-sports", "November 2026 — Sports", (
plain("Indian hockey had a double: the men won the <b>Asian Champions Trophy</b> at home in Mohali and the women won theirs in Bhopal. "
      "The <b>World Chess Championship</b> began in Geneva on 24 November, and <b>Javokhir Sindarov</b> took a two-point lead over <b>D. Gukesh</b>.")
+ h("World Chess Championship 2026 (from 24 Nov)")
+ p("Defending champion <b>D. Gukesh</b> (India) plays challenger <b>Javokhir Sindarov</b> (Uzbekistan, winner of the 2026 Candidates) at the "
    "Fondation Martin Bodmer, Cologny, near <b>Geneva</b>. Up to 14 classical games, first to 7½ points; prize fund <b>$2.5 million</b>; tie-breaks on 12 Dec if needed.")
+ table(["Game", "Date", "Result"],
  ["1–4", "24–28 Nov", "All drawn (2–2)"],
  ["5", "29 Nov", "<b>Sindarov won</b> (White)"],
  ["6", "30 Nov", "<b>Sindarov won</b> with Black in 25 moves"],
  ["7", "2 Dec", "Drawn — <b>Sindarov 4½, Gukesh 2½</b>"])
+ h("Hockey")
+ table(["Event", "Result"],
  ["<b>Men's Asian Champions Trophy</b> (27 Oct – 5 Nov, Jalandhar and Mohali)", "<b>India beat Japan 4–1</b> in the final (Mohali, 5 Nov) — India's <b>6th</b> title; Malaysia 3rd. "
   "<b>Harmanpreet Singh</b> top scorer (10) and best player; he scored his 250th international goal"],
  ["<b>Women's Asian Champions Trophy</b> (Bhopal)", "<b>India beat China 3–1</b> (28 Nov) — record <b>4th</b> title, third in a row; Deepika Sehrawat scored twice"])
+ h("Cricket — India in New Zealand")
+ table(["Format", "Result"],
  ["T20Is (Oct–1 Nov)", "India won 3–2 (captain Shreyas Iyer)"],
  ["ODIs (4–15 Nov)", "India won 3–1 (one no-result)"],
  ["Tests (captain <b>Shubman Gill</b>)", "Both drawn — 1st at Wellington (India 720/9 declared), 2nd at Christchurch (27 Nov – 1 Dec); series 0–0"],
  ["<b>Mohammed Shami</b>", "Retired from Test cricket on 6 Nov — 64 Tests, 229 wickets"],
  ["Records", "Rishabh Pant set a World Test Championship sixes record; Dhruv Jurel scored fifties at No. 7 in both Tests"])
+ h("Other results")
+ table(["Event", "Result"],
  ["<b>Davis Cup</b> Finals (Bologna)", "<b>Italy</b> beat Spain 2–1 (29 Nov) — 4th title in a row"],
  ["<b>Youth Olympic Games</b>, Dakar (Senegal)", "India 10 medals (2 gold, 3 silver, 5 bronze); <b>Ambekar Meetei</b> — India's first YOG boxing gold (50 kg, 12 Nov)"],
  ["IBSF World Snooker (women), Indore", "<b>Anupama Ramachandran</b> retained her title"],
  ["WTA Chennai Open", "Magda Linette (Poland)"],
  ["Badminton", "An Se-young (Korea) won the Korea Open, her 11th title of 2026"],
  ["Shooting", "Niraj Kumar and Vivaan Kapoor won India's early quota places for LA 2028"])
+ h("Hosting and sports governance")
+ ul("<b>Thomas and Uber Cup Finals 2028</b> (world men's and women's badminton team events) — awarded to <b>New Delhi</b> (BWF, 25 Nov); last held in India in 2014.",
     "<b>2036 Olympics</b> — India presented its roadmap for <b>Ahmedabad</b> to the IOC Future Host Commission (26 Nov). Ahmedabad already hosts the <b>2030 Commonwealth Games</b>.",
     "<b>National Sports Awards</b> presented on 13 Nov — see Awards.")
+ trap("The men's Asian Champions Trophy final was against <b>Japan</b> (4–1), the women's against <b>China</b> (3–1). In chess, <b>Gukesh is the defending champion</b>; "
       "Sindarov is the challenger from Uzbekistan. The Youth Olympics 2026 were in <b>Dakar</b> — the first Olympic event in Africa.")
+ key("Chess WCh — Gukesh vs Sindarov, Geneva from 24 Nov, Sindarov leads 4½–2½ after 7 games; men's ACT — India beat Japan 4–1, Mohali, 6th title, Harmanpreet best player; "
      "women's ACT — India beat China 3–1, Bhopal, 4th title; Shami retired from Tests (229 wkts); Davis Cup — Italy (4th in a row); YOG Dakar — Ambekar Meetei boxing gold; "
      "Thomas and Uber Cup 2028 — New Delhi; 2036 Olympic bid — Ahmedabad.",
      "Most likely to be asked")
)),

S("c-nov-days", "November 2026 — Important Days", (
plain("November days most often asked: <b>Children's Day</b> (14 Nov), <b>Janjatiya Gaurav Divas</b> (15 Nov), <b>Constitution Day</b> and "
      "<b>National Milk Day</b> (both 26 Nov). For each, learn the person or event it marks.")
+ table(["Date", "Day", "Note"],
  ["1 Nov", "World Vegan Day", "—"],
  ["5 Nov", "World Tsunami Awareness Day", "UN, since 2015"],
  ["7 Nov", "National Cancer Awareness Day (India)", "Birthday of <b>Marie Curie</b>"],
  ["9 Nov", "National Legal Services Day", "Legal Services Authorities Act, 1987 came into force (1995)"],
  ["10 Nov", "World Science Day for Peace and Development", "UNESCO"],
  ["11 Nov", "<b>National Education Day</b>", "Birthday of <b>Maulana Abul Kalam Azad</b>, first Education Minister"],
  ["12 Nov", "World Pneumonia Day", "—"],
  ["14 Nov", "<b>Children's Day</b> (India); <b>World Diabetes Day</b>", "Nehru's birthday; Diabetes Day = birthday of Frederick Banting (insulin)"],
  ["15 Nov", "<b>Janjatiya Gaurav Divas</b>", "Birth anniversary of <b>Birsa Munda</b> (1875); declared 2021; also Jharkhand Foundation Day"],
  ["16 Nov", "National Press Day; International Day for Tolerance", "Press Council of India began work in 1966"],
  ["18–24 Nov", "World AMR Awareness Week", "Antimicrobial resistance"],
  ["19 Nov", "World Toilet Day; International Men's Day", "Indira Gandhi's birth anniversary (Indira Gandhi Prize given this day)"],
  ["20 Nov", "World Children's Day", "UN Convention on the Rights of the Child (1989)"],
  ["21 Nov", "World Fisheries Day; World Television Day", "—"],
  ["22 Nov", "<b>NCC Day</b>", "Fourth Sunday of November (NCC set up in 1948)"],
  ["25 Nov", "International Day for the Elimination of Violence against Women", "Starts '16 Days of Activism' to 10 Dec"],
  ["<b>26 Nov</b>", "<b>Constitution Day</b> (77th) and <b>National Milk Day</b>", "Constitution adopted 26 Nov 1949; Milk Day = birthday of <b>Verghese Kurien</b> (Gopal Ratna Awards given)"],
  ["27 Nov", "International Day for the Elimination of Child, Early and Forced Marriage", "Reported as first observed in 2026"],
  ["29 Nov", "International Day of Solidarity with the Palestinian People", "UN"])
+ note("The 2026 UN themes for these November days could not be confirmed from official sources and are left out rather than guessed.")
+ trap("National <b>Education</b> Day (11 Nov) honours Maulana Azad; <b>Teachers'</b> Day (5 Sept) honours S. Radhakrishnan. National <b>Milk</b> Day is 26 Nov (Kurien); "
       "<b>World</b> Milk Day is 1 June.")
+ key("11 Nov National Education Day (Azad); 14 Nov Children's Day and World Diabetes Day; 15 Nov Janjatiya Gaurav Divas (Birsa Munda); 19 Nov World Toilet Day; "
      "21 Nov World Fisheries Day; NCC Day 4th Sunday; 26 Nov Constitution Day (77th) and National Milk Day (Kurien).",
      "Most likely to be asked")
)),
]

# ───────────────────────────── DECEMBER 2026 (1–3 Dec + scheduled) ─────────────────────────────

DEC_SECTIONS = [

S("c-dec-national", "December 2026 (so far) — National, Defence and Environment", (
plain("Up to 3 December. Items marked <b>scheduled</b> have not happened yet — check the outcome before the exam.")
+ h("Happened (1–3 December)")
+ table(["Date", "Event", "Detail"],
  ["1 Dec", "<b>Hornbill Festival</b> (27th edition) began", "1–10 Dec at the Naga Heritage Village, <b>Kisama</b>, near Kohima; started in 2000; called the 'Festival of Festivals'; 1 Dec is also <b>Nagaland Statehood Day</b> (1963)"],
  ["1 Dec", "<b>Jagannath Nayak</b> appointed DRDO Chairperson", "Approved by the ACC; was DG (Missiles and Strategic Systems), Hyderabad. The post was vacant since Samir V. Kamat's term ended (May 2026); Defence Secretary Rajesh Kumar Singh held charge"],
  ["1 Dec", "North East National Book Fair", "First time in <b>Kokrajhar</b> (Assam)"],
  ["1 Dec", "CMFRI patent", "Offshore seaweed-farming technology (Central Marine Fisheries Research Institute, Kochi — an ICAR institute)"],
  ["Dec", "<b>Ganga Water Treaty</b> with Bangladesh nears expiry", "Signed 12 Dec 1996 for 30 years (Farakka sharing); renewal talks not yet scheduled"])
+ h("Scheduled for the rest of December")
+ table(["Date", "Event (scheduled)", "Why it matters"],
  ["<b>4 Dec</b>", "<b>Navy Day</b>", "Marks <b>Operation Trident</b> — the Navy's 1971 missile-boat attack on Karachi"],
  ["4 Dec", "<b>RBI MPC decision</b> (meeting 2–4 Dec)", "Repo now 5.50%; CPI above 6% — check whether the rate was raised"],
  ["15 Dec", "IRDAI's new motor-insurance structure starts", "Uniform policy wording; sale via Bima Sugam"],
  ["21 Dec / 31 Dec", "First Agniveers leave the IAF / Army", "Navy batch left on 21 Nov; 75% may opt for the new 2-year extension"],
  ["By end-Dec / Jan", "<b>Vindhyagiri</b> to be commissioned", "Last Project 17A frigate"],
  ["Winter", "Wheat sowing", "Area expected to be lowest in four years after a weak monsoon"])
+ trap("Hornbill is held at <b>Kisama</b> (Kohima district), Nagaland, every 1–10 December. Navy Day (4 Dec) is about <b>1971</b>, not 1961 (Goa).")
+ key("Hornbill 27th — 1–10 Dec, Kisama (Nagaland); DRDO chief Jagannath Nayak (1 Dec); Navy Day 4 Dec (Operation Trident, 1971); RBI MPC result 4 Dec; "
      "Ganga Water Treaty (1996, 30 years) expires Dec 2026; IRDAI motor rules from 15 Dec.",
      "Most likely to be asked")
)),

S("c-dec-economy", "December 2026 (so far) — Economy", (
plain("Early December is about the <b>RBI policy</b> (decision due 4 December) and November data releases. Nothing below is final until released.")
+ table(["Date", "Release / event", "Status"],
  ["2–4 Dec", "<b>RBI Monetary Policy Committee</b>", "<b>Scheduled</b> — decision due 4 Dec. Repo 5.50%, SDF 5.25%, MSF 5.75%, stance 'calibrated tightening' before the meeting"],
  ["About 1 Dec", "GST collections for November", "Released at the start of December — note the figure (October was ₹2.31 lakh crore)"],
  ["14 Dec", "CPI inflation for November", "<b>Scheduled</b> (NSO)"],
  ["Mid-Dec", "WPI inflation for November", "<b>Scheduled</b> (DPIIT)"],
  ["1 Dec", "UNCTAD Review of Maritime Transport", "Projects <b>zero growth</b> in world seaborne trade in 2026"],
  ["Jan 2027", "USTR Section 301 comments (5 Jan) and hearings (25 Jan)", "Possible US tariff of up to 25% on Indian goods"])
+ key("RBI MPC 2–4 Dec (repo 5.50% before it); November CPI due 14 Dec; Q2 GDP 7.9% is the latest GDP figure; Q3 GDP due end-Feb 2027.",
      "Most likely to be asked")
)),

S("c-dec-intl", "December 2026 (so far) — International", (
plain("The <b>G20 summit in Miami</b> and the choice of the next <b>UN Secretary-General</b> are the two big December items still to come.")
+ h("Happened (late Nov – 3 Dec)")
+ table(["Date", "Event", "Detail"],
  ["30 Nov", "UN Secretary-General straw poll", "<b>Rebeca Grynspan</b> (Costa Rica) led with 11 'encourage' votes — the only candidate above the 9 needed — but still had 2 permanent-member 'discourage' votes"],
  ["1 Dec", "María Fernanda Espinosa (Ecuador) withdrew from the UNSG race", "Earlier withdrawals: Michelle Bachelet, Macky Sall, Virginia Gamba"])
+ h("Scheduled for the rest of December")
+ table(["Date", "Event (scheduled)", "Note"],
  ["10 Dec", "<b>Nobel Prize ceremonies</b>", "Stockholm and Oslo (Peace: <b>Navi Pillay</b>); 10 Dec is Alfred Nobel's death anniversary and Human Rights Day"],
  ["<b>14–15 Dec</b>", "<b>G20 Leaders' Summit</b> (21st), <b>Miami, USA</b>", "US presidency — check the declaration and the 2027 president"],
  ["December", "European Council to formally appoint the ECB President", "Pablo Hernández de Cos"],
  ["By 31 Dec", "<b>Next UN Secretary-General</b>", "Security Council recommends, General Assembly appoints; <b>Guterres's term ends 31 Dec 2026</b>; new SG from 1 Jan 2027"],
  ["Jan 2027", "India's association with Horizon Europe begins", "After signature"])
+ trap("The UN Secretary-General's term is <b>5 years</b> (by practice, up to two terms). Guterres (Portugal) has served since 1 Jan 2017. The G20 2026 host is the <b>USA</b>; "
       "India hosted in 2023 (New Delhi).")
+ key("G20 21st — Miami, 14–15 Dec (scheduled); UNSG — Grynspan leads after 30 Nov poll, not yet chosen, Guterres leaves 31 Dec; Nobel ceremonies 10 Dec.",
      "Most likely to be asked")
)),

S("c-dec-people", "December 2026 (so far) — Awards, Appointments and Deaths", (
table(["Date", "Item", "Detail"],
  ["1 Dec", "<b>Jagannath Nayak</b> — DRDO Chairperson", "Rank of Secretary, Department of Defence R&amp;D"],
  ["12 Dec (scheduled)", "NIF Book Prize presented to Sam Dalrymple", "At the 15th Bangalore Literature Festival"],
  ["10 Dec (scheduled)", "Nobel Prizes presented", "Physics: Francis Halzen; Peace: Navi Pillay; Literature: Anne Carson"])
+ key("DRDO chief Jagannath Nayak (1 Dec).",
      "Most likely to be asked")
)),

S("c-dec-sports", "December 2026 (so far) — Sports", (
table(["Date", "Event", "Status"],
  ["2 Dec", "World Chess Championship, Game 7", "Drawn; <b>Sindarov 4½ – Gukesh 2½</b>"],
  ["3–11 Dec", "Games 8–14 (Geneva)", "<b>Scheduled</b>; first to 7½ points wins"],
  ["12 Dec", "Rapid/blitz tie-breaks, if needed", "<b>Scheduled</b>"],
  ["1 Dec", "India–NZ 2nd Test (Christchurch) ended", "Drawn — Test series 0–0"])
+ note("Update after 12 December: write down the World Chess Champion. If Sindarov wins, he becomes the first world champion from <b>Uzbekistan</b>; "
       "Gukesh won the title in Singapore in December 2024 by beating Ding Liren, becoming the youngest undisputed champion at 18.")
+ key("Chess WCh 2026 (Geneva, 24 Nov – 12 Dec): Sindarov leads Gukesh 4½–2½ after 7 games; check the final result.",
      "Most likely to be asked")
)),

S("c-dec-days", "December 2026 — Important Days", (
plain("December has many defence, farm and rights days. Learn the event each marks.")
+ table(["Date", "Day", "Note"],
  ["1 Dec", "World AIDS Day; <b>BSF Raising Day</b>; Nagaland Statehood Day", "BSF raised 1965; Nagaland became a state in 1963"],
  ["2 Dec", "<b>National Pollution Control Day</b>", "Remembers the <b>Bhopal gas tragedy</b> (night of 2–3 Dec 1984, methyl isocyanate)"],
  ["3 Dec", "<b>International Day of Persons with Disabilities</b>; <b>National Agricultural Education Day</b>", "Agri Education Day = birthday of <b>Dr Rajendra Prasad</b>, first Union Agriculture Minister"],
  ["<b>4 Dec</b>", "<b>Navy Day</b>", "Operation Trident, 1971"],
  ["<b>5 Dec</b>", "<b>World Soil Day</b>; International Volunteer Day", "FAO; first official World Soil Day 2014 (birthday of Thailand's King Bhumibol)"],
  ["7 Dec", "<b>Armed Forces Flag Day</b>; International Civil Aviation Day", "Flag Day since 1949; ICAO's Chicago Convention signed 7 Dec 1944"],
  ["9 Dec", "International Anti-Corruption Day", "UN Convention against Corruption (2003)"],
  ["<b>10 Dec</b>", "<b>Human Rights Day</b>", "Universal Declaration of Human Rights adopted 1948"],
  ["11 Dec", "International Mountain Day; UNICEF Day", "UNICEF founded 1946"],
  ["14 Dec", "National Energy Conservation Day", "Bureau of Energy Efficiency"],
  ["<b>16 Dec</b>", "<b>Vijay Diwas</b>", "Pakistan's surrender in Dhaka, 1971 (93,000 troops)"],
  ["18 Dec", "Minorities Rights Day (India); International Migrants Day", "—"],
  ["<b>22 Dec</b>", "<b>National Mathematics Day</b>", "Birthday of <b>Srinivasa Ramanujan</b>"],
  ["<b>23 Dec</b>", "<b>Kisan Diwas</b> (National Farmers' Day)", "Birthday of <b>Chaudhary Charan Singh</b>, 5th PM"],
  ["24 Dec", "National Consumer Day", "Consumer Protection Act, 1986 got assent"],
  ["<b>25 Dec</b>", "<b>Good Governance Day</b>", "Birthday of <b>Atal Bihari Vajpayee</b>"],
  ["26 Dec", "<b>Veer Baal Diwas</b>", "Martyrdom of the younger sons of Guru Gobind Singh (Sahibzadas Zorawar Singh and Fateh Singh); declared 2022"])
+ note("2026 themes for these days were not yet published or could not be confirmed on 3 Dec 2026.")
+ trap("<b>Vijay Diwas</b> (16 Dec) is the 1971 war; <b>Kargil Vijay Diwas</b> is 26 July. National <b>Farmers'</b> Day (23 Dec) honours Charan Singh; "
       "National <b>Agricultural Education</b> Day (3 Dec) honours Rajendra Prasad. National Mathematics Day is 22 Dec, not 22 Nov.")
+ key("2 Dec Pollution Control Day (Bhopal 1984); 3 Dec Agri Education Day (Rajendra Prasad) and Disability Day; 4 Dec Navy Day; 5 Dec World Soil Day; "
      "7 Dec Flag Day; 10 Dec Human Rights Day; 16 Dec Vijay Diwas; 22 Dec Maths Day (Ramanujan); 23 Dec Kisan Diwas (Charan Singh); 25 Dec Good Governance Day.",
      "Most likely to be asked")
)),
]

PARTS = [
    ("November 2026", "November", NOV_SECTIONS),
    ("December 2026 (so far)", "December", DEC_SECTIONS),
]

SECTIONS = NOV_SECTIONS + DEC_SECTIONS  # flat list, for quick checks
