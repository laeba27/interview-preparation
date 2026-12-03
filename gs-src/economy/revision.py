from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 11 — Quick Revision"
NAV = "Quick Revision"

SECTIONS = [

S("e-orgs", "International Organisations and Reports", (
table(["Organisation", "Set up", "HQ", "Remember"],
  ["<b>IMF</b>", "1944 Bretton Woods (working 1945)", "Washington, DC", "Short-term balance-of-payments help; <b>Special Drawing Rights (SDR)</b>; India a founder member"],
  ["<b>World Bank</b> group", "1944 Bretton Woods", "Washington, DC", "Long-term development loans: IBRD, <b>IDA</b> (soft loans to poorest), IFC (private sector), MIGA, ICSID"],
  ["<b>WTO</b>", "1 Jan 1995 (replaced GATT, 1947)", "<b>Geneva</b>", "Trade rules and disputes; ministerial conference every 2 years"],
  ["Asian Development Bank", "1966", "<b>Manila</b>", "Japan and the USA largest shareholders; India a founder"],
  ["<b>New Development Bank</b> (BRICS)", "2014 (Fortaleza); working 2015", "<b>Shanghai</b>", "First president <b>K.V. Kamath</b> (India)"],
  ["<b>Asian Infrastructure Investment Bank</b>", "2016", "<b>Beijing</b>", "China largest, <b>India second-largest</b> shareholder"],
  ["Bank for International Settlements", "1930", "<b>Basel</b>", "'Central bank of central banks'; Basel norms"],
  ["OECD", "1961", "Paris", "Rich-country club; India is not a member"],
  ["UNCTAD", "1964", "Geneva", "Trade and development; <i>World Investment Report</i>"])
+ h("Who publishes which report")
+ table(["Report", "By"],
  ["<i>World Economic Outlook</i>, <i>Global Financial Stability Report</i>", "<b>IMF</b>"],
  ["<i>World Development Report</i>, <i>Global Economic Prospects</i>, <i>Ease of Doing Business</i> (stopped 2021)", "<b>World Bank</b>"],
  ["<i>Human Development Report</i> (HDI), global MPI (with OPHI)", "<b>UNDP</b>"],
  ["<i>Global Gender Gap</i>, <i>Global Competitiveness</i>, <i>Global Risks</i>", "<b>World Economic Forum</b> (Davos)"],
  ["<i>World Investment Report</i>", "UNCTAD"], ["<i>World Trade Report</i>", "WTO"],
  ["<i>World Happiness Report</i>", "UN Sustainable Development Solutions Network"],
  ["<i>Global Innovation Index</i>", "WIPO"],
  ["<i>Financial Stability Report</i> (twice a year), <i>Monetary Policy Report</i>", "<b>RBI</b>"],
  ["<i>Economic Survey</i>", "Finance Ministry (Chief Economic Adviser)"],
  ["National MPI, SDG India Index", "NITI Aayog"])
+ trap("IMF and World Bank are both in <b>Washington</b>; the WTO is in <b>Geneva</b>. The NDB is in <b>Shanghai</b>, the AIIB in <b>Beijing</b>. <i>Ease of Doing Business</i> was a World Bank report, discontinued in 2021.")
)),

S("e-terms", "Terms Exams Love", (
table(["Term", "Meaning"],
  ["<b>Balance of payments</b>", "Record of all transactions with the world: <b>current account</b> (trade in goods and services, remittances, income) + <b>capital account</b> (FDI, FPI, loans)"],
  ["Current account deficit", "Paying more for imports of goods and services than earning from exports, net of remittances"],
  ["<b>Trade deficit</b>", "Goods imports > goods exports (India runs one; services exports partly make up)"],
  ["<b>Devaluation</b> / depreciation", "Rupee's value cut by the government / falls through the market"],
  ["Convertibility", "Rupee is fully convertible on the <b>current</b> account (since 1994), only partly on the capital account"],
  ["Forex reserves", "Foreign currency assets, gold, SDRs and IMF reserve position, held by the RBI"],
  ["<b>Remittances</b>", "Money sent home by workers abroad — India receives the most in the world"],
  ["<b>Disinvestment</b>", "Government selling its stake in public-sector companies (DIPAM manages it)"],
  ["<b>Fiscal policy</b> vs <b>monetary policy</b>", "Government's taxing and spending vs RBI's money and interest rates"],
  ["Crowding out", "Heavy government borrowing pushes up interest rates and squeezes private investment"],
  ["Repo vs reverse repo", "RBI lends to banks vs RBI borrows from banks"],
  ["Hawkish / dovish", "Leaning to fight inflation (raise rates) / to support growth (cut rates)"],
  ["<b>Recession</b>", "Two quarters in a row of falling real GDP"],
  ["Depression", "A long, deep recession (Great Depression 1929)"],
  ["Stagflation", "High inflation with stagnant growth"],
  ["Demographic dividend", "Growth boost from a large working-age population"],
  ["Blue economy / green economy", "Ocean-based / environment-friendly economic activity"],
  ["Gig economy", "Short-term, platform-based work (delivery, ride-hailing)"],
  ["<b>Special Economic Zone</b>", "Area with special tax and trade rules for exports (SEZ Act 2005; Asia's first EPZ: Kandla, 1965)"],
  ["Angel tax", "Tax on startup funding above fair value — abolished in 2024"],
  ["Laffer / Phillips / Lorenz curves", "Tax rate vs revenue / inflation vs unemployment / income inequality"]))
),

S("e-holders", "Who Holds the Office Now", (
note("Correct as of November 2026. Office holders change — check the news before the exam.")
+ table(["Office", "Holder"],
  ["Finance Minister", "Nirmala Sitharaman"],
  ["RBI Governor", "Sanjay Malhotra (26th, since Dec 2024)"],
  ["Chief Economic Adviser", "V. Anantha Nageswaran"],
  ["NITI Aayog Vice-Chairperson / CEO", "Ashok Kumar Lahiri (April 2026) / Anurag Jain (Aug 2026)"],
  ["SEBI Chairperson", "Tuhin Kanta Pandey (March 2025)"],
  ["16th Finance Commission chair", "Arvind Panagariya"],
  ["IMF Managing Director", "Kristalina Georgieva"],
  ["World Bank President", "Ajay Banga"],
  ["WTO Director-General", "Ngozi Okonjo-Iweala"],
  ["NDB President", "Dilma Rousseff"])
+ h("Key numbers to refresh before the exam")
+ table(["Number", "Value (Nov 2026)"],
  ["Repo rate", "5.50% (raised Oct 2026)"], ["SDF / MSF and Bank Rate", "5.25% / 5.75%"],
  ["CRR / SLR", "3% / 18%"], ["CPI inflation target", "4% (band 2–6%) until March 2031"],
  ["CPI inflation, Oct 2026", "6.09%"], ["GDP growth 2025-26 (new series, provisional, June 2026)", "7.7%"],
  ["Fiscal deficit target 2026-27", "4.3% of GDP"], ["States' share of central taxes", "41%"],
  ["Deposit insurance", "₹5 lakh"], ["GST slabs", "5%, 18%, 40%"]))
),

S("e-plan", "How to Study This (15-Day Plan)", (
table(["Days", "Do this"],
  ["1–2", "Part 2: basic concepts, market forms, sectors, Five-Year Plans, 1991 reforms."],
  ["3–4", "Part 3: the GDP ladder — draw it from memory; base years and who publishes what."],
  ["5–6", "Part 4: types of inflation, CPI vs WPI, the inflation target."],
  ["7–8", "Parts 5–6: banking history, types of banks, NPAs; RBI functions and every monetary tool (which way each moves to fight inflation)."],
  ["9–10", "Part 7: budget articles, receipts and spending, the four deficits."],
  ["11", "Part 8: direct vs indirect taxes, GST facts, Finance Commissions."],
  ["12", "Part 9: poverty committees and their numbers, types of unemployment, PLFS."],
  ["13–14", "Part 10: schemes — make a one-page table of year + one key number each."],
  ["15", "Part 11 + every Exam trap box. Then real past papers and this month's news."])
+ h("Books and sources that match this page")
+ ul("<b>NCERT</b> Class 11 <i>Indian Economic Development</i>; Class 12 <i>Introductory Macroeconomics</i>; Class 9–10 economics for basics.",
     "<b>Ramesh Singh</b>, <i>Indian Economy</i>, or <b>Sanjiv Verma</b>, <i>The Indian Economy</i> — standard UPSC books.",
     "<b>SSC</b>: Lucent's economy chapters with this page are enough.",
     "Each year: the <b>Economic Survey</b> summary, the <b>Budget</b> highlights (PIB / PRS), and RBI's <b>monetary policy statements</b>.")
)),
]
