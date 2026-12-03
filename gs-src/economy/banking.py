from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 5 — Banking System"
NAV = "Banking"

SECTIONS = [

S("e-bank-history", "Evolution and Structure of Indian Banking", (
plain("A bank takes <b>deposits</b> from people who have spare money and gives <b>loans</b> to people who need it, earning the difference in interest. Indian banking grew from British-era presidency banks to a large public-sector system after nationalisation, and opened up to private banks after 1991.")
+ h("Milestones")
+ table(["Year", "Event"],
  ["1770", "<b>Bank of Hindustan</b>, Calcutta — first bank in India"],
  ["1806 / 1840 / 1843", "Presidency banks: Bank of Bengal, Bank of Bombay, Bank of Madras"],
  ["1881", "Oudh Commercial Bank — first bank with limited liability run entirely by Indians"],
  ["1894", "<b>Punjab National Bank</b> (Lahore) — first bank with only Indian capital; Lala Lajpat Rai among its founders"],
  ["1921", "Presidency banks merged into the <b>Imperial Bank of India</b>"],
  ["1935", "<b>Reserve Bank of India</b> set up (1 April)"],
  ["1949", "RBI nationalised (1 Jan); <b>Banking Regulation Act</b>"],
  ["1955", "Imperial Bank → <b>State Bank of India</b> (1 July), on the All India Rural Credit Survey Committee's advice (A.D. Gorwala)"],
  ["<b>1969</b>", "<b>14</b> banks nationalised (19 July) — deposits over ₹50 crore; PM Indira Gandhi"],
  ["<b>1980</b>", "<b>6</b> more banks nationalised (15 April) — deposits over ₹200 crore"],
  ["1975", "<b>Regional Rural Banks</b> — first, Prathama Bank (Moradabad, 2 Oct 1975)"],
  ["1982", "<b>NABARD</b> (12 July), on the Sivaraman Committee's advice"],
  ["1991–93", "Narasimham Committee → new private banks allowed (HDFC Bank, ICICI Bank, Axis Bank)"],
  ["2015", "Licences for <b>payments banks</b> and <b>small finance banks</b> (Nachiket Mor Committee)"],
  ["2020", "10 public-sector banks merged into 4 → <b>12 public-sector banks</b> remain"],
  ["2025", "'One State, One RRB' — Regional Rural Banks merged to <b>28</b> (from 1 May 2025)"])
+ h("Types of banks")
+ table(["Type", "Remember"],
  ["Scheduled bank", "Listed in the <b>2nd Schedule of the RBI Act</b>; can borrow from the RBI"],
  ["Public-sector banks (12)", "Government holds the majority. SBI is the largest bank in India"],
  ["Private-sector banks", "Old (before 1991) and new (after 1993)"],
  ["Foreign banks", "Branches or subsidiaries of foreign banks"],
  ["<b>Regional Rural Banks</b>", "RRB Act 1976; owned <b>Centre 50 : sponsor bank 35 : state 15</b>; serve small farmers and rural poor"],
  ["Cooperative banks", "Owned by members; urban and rural; dual control (RBI + Registrar of Cooperative Societies) — RBI's powers widened by the 2020 amendment to the Banking Regulation Act"],
  ["<b>Small finance banks</b>", "Serve small businesses and the unbanked; minimum capital ₹200 crore; <b>75%</b> of loans to priority sectors"],
  ["<b>Payments banks</b>", "Take deposits up to <b>₹2 lakh</b> per customer; <b>cannot lend</b> or issue credit cards (India Post Payments Bank, Airtel Payments Bank)"],
  ["Local area banks", "Small private banks in a few districts"])
+ h("Development financial institutions")
+ table(["Institution", "Year", "For"],
  ["<b>NABARD</b>", "1982", "Agriculture and rural development; refinances rural banks; HQ Mumbai"],
  ["EXIM Bank", "1982", "Exports and imports"], ["National Housing Bank", "1988", "Housing finance (now owned by the government)"],
  ["<b>SIDBI</b>", "1990", "Small industries (MSMEs); HQ <b>Lucknow</b>"],
  ["<b>NaBFID</b>", "2021", "Long-term infrastructure finance"])
+ trap("In 1969 <b>14</b> banks were nationalised, in 1980 <b>6</b>. Payments banks can take deposits but <b>cannot give loans</b>. RRB share: Centre 50%, sponsor bank 35%, state 15%.")
)),

S("e-bank-terms", "Banking Terms, NPAs and Payments", (
plain("Exams ask about bank health (bad loans), the safety of deposits, the rules banks must follow, and how money moves digitally.")
+ h("Bad loans")
+ ul("<b>NPA (Non-Performing Asset)</b>: a loan whose interest or instalment is overdue for <b>more than 90 days</b>.",
     "NPA classes: <b>sub-standard</b> (NPA up to 12 months) → <b>doubtful</b> (over 12 months) → <b>loss</b> (cannot be recovered).",
     "<b>Twin balance sheet problem</b>: stressed company balance sheets and stressed bank balance sheets at the same time (Economic Survey 2016-17).",
     "Gross NPAs of banks fell from over 11% (2018) to a multi-year low of about 2–2.5% by 2025.")
+ table(["Law / body", "Year", "Does"],
  ["Debt Recovery Tribunals", "1993", "Fast recovery of bank loans"],
  ["<b>SARFAESI Act</b>", "2002", "Lets banks seize and sell a defaulter's security <b>without going to court</b>"],
  ["<b>Insolvency and Bankruptcy Code (IBC)</b>", "2016", "Time-bound resolution (330 days at most); NCLT decides; Insolvency and Bankruptcy Board of India regulates"],
  ["NARCL ('bad bank')", "2021", "Buys large bad loans from banks"])
+ h("Safety rules")
+ ul("<b>Deposit insurance</b>: <b>DICGC</b> (an RBI subsidiary) insures up to <b>₹5 lakh</b> per depositor per bank (raised from ₹1 lakh in 2020).",
     "<b>Basel norms</b> — global banking rules from the Basel Committee at the <b>Bank for International Settlements</b> (Basel, Switzerland). Basel III asks for 8% capital; India asks for <b>9%</b> plus a 2.5% capital-conservation buffer.",
     "<b>Priority sector lending</b>: commercial banks must lend <b>40%</b> of credit to priority sectors (agriculture 18%, micro enterprises, weaker sections, education, housing, renewable energy).",
     "<b>KYC</b> (Know Your Customer) — identity checks under the Prevention of Money Laundering Act, 2002.",
     "<b>CASA</b> — current account + savings account deposits; cheap money for banks.")
+ h("Digital payments")
+ table(["System", "Remember"],
  ["<b>NEFT</b>", "Batch transfers; no minimum; 24×7 since Dec 2019"],
  ["<b>RTGS</b>", "Real-time, high value — minimum <b>₹2 lakh</b>; 24×7 since Dec 2020"],
  ["<b>IMPS</b>", "Instant, 24×7, up to ₹5 lakh; run by NPCI"],
  ["<b>UPI</b>", "Launched <b>2016</b> by <b>NPCI</b>; the world's largest real-time payment system by volume; UPI Lite, UPI 123PAY (feature phones), linked abroad (Singapore, UAE, France and others)"],
  ["<b>NPCI</b>", "Set up 2008 by banks under RBI guidance; runs UPI, RuPay (2012), IMPS, FASTag (NETC), AePS, BHIM app"],
  ["<b>e-Rupee (CBDC)</b>", "RBI's digital currency; pilots from <b>Nov 2022</b> (wholesale) and <b>Dec 2022</b> (retail)"])
+ h("Money and capital markets")
+ table(["Market", "Instruments", "Regulator"],
  ["<b>Money market</b> (loans up to 1 year)", "Call money (1 day), <b>Treasury bills</b> (91, 182, 364 days — issued by the RBI for the Centre), commercial paper (companies), certificates of deposit (banks)", "RBI"],
  ["<b>Capital market</b> (over 1 year)", "Shares, bonds, debentures, mutual funds", "<b>SEBI</b> (1988; statutory 1992; HQ Mumbai)"],
  ["Insurance", "Life and general insurance", "<b>IRDAI</b> (1999; HQ Hyderabad)"],
  ["Pensions", "NPS, Atal Pension Yojana", "<b>PFRDA</b> (2003; statutory 2013)"])
+ ul("<b>BSE</b> (1875) — Asia's oldest stock exchange; index <b>Sensex</b> (30 shares). <b>NSE</b> (1992) — index <b>Nifty 50</b>.",
     "<b>FDI</b> — foreign direct investment (lasting stake, 10% or more). <b>FPI</b> — foreign portfolio investment (shares and bonds; 'hot money').",
     "<b>Bull</b> market = rising prices; <b>bear</b> market = falling prices. <b>IPO</b> = a company's first public sale of shares.")
+ trap("A loan becomes an NPA after <b>90</b> days overdue, not 30 or 180. Deposit insurance is <b>₹5 lakh per depositor per bank</b>, not per account. RTGS has a <b>minimum</b> (₹2 lakh); NEFT has none.")
)),
]
