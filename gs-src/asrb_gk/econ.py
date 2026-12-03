"""Part 3 — Economic Science (slide column 3): GDP, inflation, fiscal and monetary policy, Budget, GST, RBI, NABARD,
NITI Aayog, Green and White Revolution, MSP. Dated figures live in numbers.py (x-numbers) so they can be refreshed in one place.
Concept depth follows the Indian Economy page (gs-src/economy/); this page adds the agriculture slant ICAR asks for.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — Economic Science"
NAV = "Economic Science"

E = "indian-economy.html"

SECTIONS = [

S("x-gdp", "GDP: What It Is and How India Measures It", (
plain("<b>GDP (Gross Domestic Product)</b> is the market value of all <b>final</b> goods and services produced <b>inside</b> a "
      "country in one year. 'Final' means we do not count the wheat and then the bread made from it again; we count only the bread "
      "(or the value added at each step).",
      analogy="GDP is the country's yearly 'salary'. GDP growth tells you whether this year's salary is bigger than last year's.")
+ table(["Term", "Meaning", "Formula / note"],
  ["<b>GDP</b>", "Value of output produced inside India (by Indians and foreigners)", "Most used measure"],
  ["<b>GNP / GNI</b>", "Output produced by Indian residents anywhere", "GDP + Net Factor Income from Abroad (NFIA)"],
  ["<b>NDP</b>", "GDP minus wear and tear of machines", "GDP − Depreciation"],
  ["<b>NNP at factor cost</b>", "= <b>National Income</b>", "GNP − Depreciation − (Indirect taxes − Subsidies)"],
  ["<b>GVA</b>", "Value added by each sector (agriculture, industry, services)", "GDP = GVA + product taxes − product subsidies"],
  ["<b>Nominal GDP</b>", "At this year's prices", "Includes inflation"],
  ["<b>Real GDP</b>", "At base-year (constant) prices", "Removes inflation — used for 'growth rate'"],
  ["<b>GDP deflator</b>", "Price change across the whole economy", "(Nominal GDP ÷ Real GDP) × 100"],
  ["<b>Per capita income</b>", "Average income per person", "National income ÷ population"])
+ h("Three ways to measure GDP")
+ ul("<b>Production (value-added) method</b> — add the value added by every sector. India uses this for GVA.",
     "<b>Income method</b> — add wages + rent + interest + profit.",
     "<b>Expenditure method</b> — <b>C + I + G + (X − M)</b>: consumption + investment + government spending + net exports.")
+ h("Who measures it in India")
+ table(["Fact", "Answer"],
  ["Agency", "<b>National Statistics Office (NSO)</b> under the Ministry of Statistics and Programme Implementation (<b>MoSPI</b>)"],
  ["First estimate of national income", "<b>Dadabhai Naoroji</b> (1867-68; book <i>Poverty and Un-British Rule in India</i>, 1901)"],
  ["First scientific estimate", "<b>V.K.R.V. Rao</b> (1931-32)"],
  ["First official estimate after independence", "National Income Committee (1949) under <b>P.C. Mahalanobis</b>"],
  ["CSO set up", "1951 (merged with NSSO into the NSO in 2019)"],
  ["Base year", "Changed from 2011-12 to <b>2022-23</b> — see [[x-numbers]]"],
  ["Release calendar", "Quarterly GDP at the end of the second month after each quarter (e.g., July–Sept data on the last working day of November)"])
+ h("Sectors of the economy")
+ table(["Sector", "Includes", "Share in GVA (rough)"],
  ["<b>Primary</b>", "Agriculture, forestry, fishing, mining", "Agriculture and allied ≈ 16–18%"],
  ["<b>Secondary</b>", "Manufacturing, construction, electricity, gas, water", "≈ 25–28%"],
  ["<b>Tertiary</b>", "Services: trade, transport, banking, IT, public administration", "≈ 55% (largest)"])
+ p("Agriculture gives about one-sixth of GVA but employs about <b>46%</b> of workers (PLFS). That gap is why farm incomes stay low.")
+ trap("GDP counts output <b>inside</b> the country; GNP counts output by the country's <b>residents</b>. "
       "National income = <b>NNP at factor cost</b>, not GDP. Growth rates use <b>real</b> GDP (constant prices).")
+ key("GDP = C + I + G + (X − M). GNP = GDP + NFIA. NNP = GNP − depreciation. National income = NNP at factor cost. "
      "NSO under MoSPI measures it; Dadabhai Naoroji first estimate; Mahalanobis = first National Income Committee (1949).",
      "Most likely to be asked")
+ note(f'More detail: <a href="{E}#e-gdp">GDP aggregates</a>, <a href="{E}#e-gdp-india">measuring India\'s income</a>.')
)),

S("x-inflation", "Inflation", (
plain("<b>Inflation</b> is a steady rise in the general price level. When prices rise, the same ₹100 buys less. "
      "A little inflation (about 4%) is normal in a growing economy; high inflation hurts the poor most.",
      analogy="Inflation is like a slow leak in your wallet: the note stays the same, but each year it buys a little less.")
+ table(["Type", "Meaning"],
  ["<b>Demand-pull</b>", "Too much money chasing too few goods (demand rises faster than supply)"],
  ["<b>Cost-push</b>", "Costs rise (fuel, wages, raw material) and firms pass them on"],
  ["<b>Creeping / walking / galloping / hyper</b>", "Below 3% / 3–10% / 10–20%+ (double digits) / extremely high (Zimbabwe, Venezuela)"],
  ["<b>Stagflation</b>", "High inflation + low growth + high unemployment together"],
  ["<b>Deflation</b>", "Prices actually fall (negative inflation)"],
  ["<b>Disinflation</b>", "Inflation slows down but prices still rise (e.g., 6% → 4%)"],
  ["<b>Reflation</b>", "Government deliberately pushes prices up to pull an economy out of a slump"],
  ["<b>Skewflation</b>", "Prices of a few items (e.g., onion, tomato) shoot up while the rest are stable"],
  ["<b>Headline vs core</b>", "Headline = all items; core = without food and fuel (the volatile items)"])
+ h("How India measures it")
+ table(["Index", "Released by", "Measures", "Note"],
  ["<b>CPI (Combined)</b>", "NSO, MoSPI — monthly, on the 12th", "Retail prices paid by consumers",
   "<b>Used by the RBI</b> for its inflation target since 2014 (Urjit Patel Committee). Food has the largest weight. New base year 2024 — see [[x-numbers]]"],
  ["<b>WPI</b>", "Office of the Economic Adviser, <b>DPIIT</b> (Commerce Ministry) — monthly, on the 14th", "Wholesale prices of goods (no services)",
   "Base 2011-12; manufactured products have the largest weight"],
  ["CPI-IW", "<b>Labour Bureau</b>", "Prices for industrial workers", "Used for DA of government staff"],
  ["CPI-AL / CPI-RL", "<b>Labour Bureau</b>", "Agricultural / rural labourers", "Used to revise MGNREGA-type wages"],
  ["GDP deflator", "NSO", "All goods and services in GDP", "Widest measure, but only quarterly"])
+ h("Inflation target (monetary policy framework)")
+ ul("Target: <b>CPI inflation 4%</b>, with a band of <b>2% to 6%</b>, set by the Central Government under <b>Section 45ZA</b> of the RBI Act.",
     "Framework agreed between the Government and the RBI in <b>February 2015</b>; made statutory in <b>2016</b> (Finance Act amended the RBI Act).",
     "The target is fixed for 5 years at a time; it has been kept at 4% ± 2% for <b>April 2026 – March 2031</b>.",
     "If inflation stays outside the band for <b>three quarters in a row</b>, the RBI must write to the Government explaining why "
     "(this first happened in November 2022).")
+ trap("The RBI targets <b>CPI</b> (retail), not WPI. WPI has <b>no services</b>. CPI-IW and CPI-AL come from the <b>Labour Bureau</b>, "
       "not the NSO. Disinflation is <b>not</b> deflation.")
+ key("Inflation target 4% (2–6%), CPI-based, Section 45ZA, Urjit Patel Committee; CPI by NSO (MoSPI), WPI by DPIIT; "
      "food is the biggest item in CPI; stagflation = high inflation + low growth.",
      "Most likely to be asked")
+ note(f'More detail: <a href="{E}#e-inflation">types of inflation</a>, <a href="{E}#e-inflation-measure">measuring and controlling inflation</a>.')
)),

S("x-policy", "Fiscal Policy and Monetary Policy", (
plain("The government and the RBI each have a set of levers to steer the economy. The <b>government</b> uses its budget "
      "(taxes and spending): that is <b>fiscal policy</b>. The <b>RBI</b> controls the amount and price of money (interest rates): "
      "that is <b>monetary policy</b>.",
      analogy="Think of the economy as a car. Fiscal policy is the government pressing the pedal with its own money. "
              "Monetary policy is the RBI adjusting the fuel supply (interest rates) to every car on the road.")
+ table(["", "Fiscal policy", "Monetary policy"],
  ["Who", "<b>Government</b> (Finance Ministry)", "<b>RBI</b> (Monetary Policy Committee)"],
  ["Tools", "Taxes, government spending, borrowing, subsidies", "Repo rate, CRR, SLR, open market operations, SDF, MSF"],
  ["Main document", "Union Budget (Article 112)", "MPC resolution (6 meetings a year)"],
  ["To fight inflation", "Cut spending, raise taxes (<b>contractionary</b>)", "Raise repo rate, CRR, SLR; sell bonds (<b>tight / hawkish</b>)"],
  ["To boost growth", "Spend more, cut taxes (<b>expansionary</b>)", "Cut rates; buy bonds (<b>easy / dovish</b>)"],
  ["Law", "FRBM Act, 2003", "RBI Act, 1934 (MPC added 2016)"])
+ h("Monetary policy tools in one table")
+ table(["Tool", "What it is", "Type"],
  ["<b>Repo rate</b>", "Rate at which the RBI lends to banks overnight against government securities — the <b>policy rate</b>", "Quantitative"],
  ["<b>Standing Deposit Facility (SDF)</b>", "Rate the RBI pays when banks park surplus money, <b>no collateral</b> — floor of the corridor (since April 2022, replaced reverse repo as the floor)", "Quantitative"],
  ["<b>MSF (Marginal Standing Facility)</b>", "Emergency overnight borrowing by banks — ceiling of the corridor; Bank Rate is kept equal to it", "Quantitative"],
  ["<b>CRR</b>", "Share of deposits banks must keep as cash <b>with the RBI</b>; earns no interest", "Quantitative"],
  ["<b>SLR</b>", "Share of deposits banks must keep <b>themselves</b> in cash, gold or government securities", "Quantitative"],
  ["<b>OMO</b>", "RBI buys (injects money) or sells (absorbs money) government bonds", "Quantitative"],
  ["Moral suasion, selective credit control, margin requirements", "Persuasion and limits on credit to certain sectors", "Qualitative"])
+ h("Monetary Policy Committee (MPC)")
+ ul("Set up in <b>2016</b> (first meeting October 2016) under <b>Section 45ZB</b> of the RBI Act, on the advice of the <b>Urjit Patel Committee</b>.",
     "<b>6 members</b>: 3 from the RBI (Governor = chair, a Deputy Governor, one officer) + 3 external experts appointed by the Centre for 4 years.",
     "Quorum 4. Decision by majority; the <b>Governor has a casting vote</b> in a tie.",
     "Meets at least <b>4 times</b> a year (in practice 6, every two months).")
+ trap("<b>CRR</b> is kept <b>with the RBI</b>; <b>SLR</b> is kept <b>by the bank itself</b>. The <b>SDF</b> (not reverse repo) is now the floor of the "
       "corridor. Fiscal policy belongs to the <b>government</b>, monetary policy to the <b>RBI</b>.")
+ key("Fiscal = government taxes and spending; monetary = RBI and interest rates. MPC: 2016, 6 members, Governor's casting vote, Section 45ZB. "
      "Corridor: SDF (floor) &lt; repo &lt; MSF = Bank Rate (ceiling), 0.25 points apart. Current rates: [[x-numbers]].",
      "Most likely to be asked")
+ note(f'More detail: <a href="{E}#e-monetary">monetary policy tools and the MPC</a>, <a href="{E}#e-deficits">deficits and FRBM</a>.')
)),

S("x-budget", "The Union Budget and Deficits", (
plain("The <b>Budget</b> is the government's yearly plan of how much it will earn and spend. The Constitution calls it the "
      "<b>Annual Financial Statement</b> (Article 112). It covers the financial year <b>1 April – 31 March</b>.")
+ table(["Fact", "Answer"],
  ["Constitution", "<b>Article 112</b> = Annual Financial Statement; Art. 202 = state budgets; the word 'Budget' is not in the Constitution"],
  ["Money Bill", "<b>Article 110</b>; can be introduced only in the <b>Lok Sabha</b>; Rajya Sabha can hold it only 14 days"],
  ["Funds", "Consolidated Fund (<b>Art. 266</b>), Public Account (Art. 266), Contingency Fund (<b>Art. 267</b>, ₹30,000 crore, at the President's disposal)"],
  ["Date", "<b>1 February</b> (since 2017; earlier the last working day of February)"],
  ["Railway Budget", "Merged with the Union Budget in <b>2017</b> (Bibek Debroy Committee); separate since 1924 (Acworth Committee)"],
  ["First Budget of India", "<b>James Wilson</b>, 7 April 1860"],
  ["First Budget of independent India", "<b>R.K. Shanmukham Chetty</b>, 26 Nov 1947"],
  ["Most Budgets presented", "Morarji Desai (10)"],
  ["Most consecutive Budgets", "<b>Nirmala Sitharaman</b> — 1 Feb 2026 was her 9th Budget in a row (including the 2024 interim Budget), a record"],
  ["Prepared by", "Budget Division, Department of Economic Affairs, Ministry of Finance"],
  ["Halwa ceremony", "Marks the start of printing / final stage of preparation"])
+ h("Parts of the Budget")
+ table(["Account", "Receipts", "Spending"],
  ["<b>Revenue</b> (no asset created, no liability)", "Taxes (income tax, corporate tax, GST), non-tax (dividends, fees)", "Salaries, interest, subsidies, pensions"],
  ["<b>Capital</b> (creates an asset or a liability)", "Borrowing, loan recovery, disinvestment", "Roads, railways, loans given, buying assets (capex)"])
+ h("Deficits — the formulas")
+ table(["Deficit", "Formula"],
  ["<b>Fiscal deficit</b>", "Total spending − (revenue receipts + non-debt capital receipts) = <b>total borrowing</b>"],
  ["<b>Revenue deficit</b>", "Revenue spending − revenue receipts"],
  ["<b>Primary deficit</b>", "Fiscal deficit − interest payments"],
  ["Effective revenue deficit", "Revenue deficit − grants for creating capital assets"])
+ ul("<b>FRBM Act, 2003</b> — aimed at a fiscal deficit of 3% of GDP. <b>N.K. Singh Committee</b> (2017) — use debt as the anchor.",
     "From 2026-27 the Centre's fiscal anchor is its <b>debt-to-GDP ratio</b> (about 50% ± 1% by March 2031).",
     "<b>Outcome Budget</b> (2005), <b>Gender Budget</b> (2005-06), <b>Zero-based budgeting</b> (spending is re-justified from zero), "
     "<b>Green Budget</b> (environment-focused).")
+ trap("Disinvestment money is a <b>capital receipt</b> and it <b>reduces</b> the fiscal deficit. Interest payments are <b>revenue spending</b>. "
       "Primary deficit = fiscal deficit − <b>interest</b> (not − revenue deficit).")
+ key("Article 112 = Budget; Art. 110 = Money Bill; Art. 267 = Contingency Fund; 1 Feb since 2017; Rail Budget merged 2017; "
      "fiscal deficit = borrowing; primary deficit = fiscal deficit − interest; FRBM 2003. Budget 2026-27 figures: [[ca-budget]].",
      "Most likely to be asked")
)),

S("x-gst", "GST (Goods and Services Tax)", (
plain("<b>GST</b> is one tax on the supply of goods and services that replaced many older taxes (excise duty, service tax, VAT, "
      "entry tax and others). It is a <b>destination-based</b> tax: the state where the item is <b>consumed</b> gets the tax.",
      analogy="Before GST, a truck paid a different toll at every state border. GST is like one FASTag that works everywhere.")
+ table(["Fact", "Answer"],
  ["Constitution amendment", "<b>101st Amendment Act, 2016</b> (Bill was the 122nd)"],
  ["Launched", "<b>1 July 2017</b> (midnight session of Parliament); 1 July = <b>GST Day</b>"],
  ["Key Articles", "<b>246A</b> (power of Centre and states to levy GST), <b>269A</b> (IGST on inter-state supply), <b>279A</b> (GST Council)"],
  ["GST Council", "Chair: <b>Union Finance Minister</b>; members: MoS Finance + finance ministers of all states and UTs with legislatures. "
   "Centre has 1/3 of votes, states 2/3; a decision needs 3/4 of the votes"],
  ["Types", "<b>CGST</b> + <b>SGST/UTGST</b> (within a state); <b>IGST</b> (between states, and imports)"],
  ["Kept out of GST", "<b>Alcohol for drinking</b> (fully out); petrol, diesel, ATF, natural gas, crude (in law, but GST rate not yet notified); electricity"],
  ["Origin of idea", "Kelkar Task Force (2004); first announced in the Budget of 2006-07"],
  ["First country with GST", "<b>France</b> (1954)"],
  ["First state to ratify the amendment", "<b>Assam</b>"],
  ["IT backbone", "<b>GSTN</b> (GST Network) — 100% government-owned since 2022"],
  ["Appeals", "<b>GSTAT</b> — GST Appellate Tribunal"],
  ["Compensation to states", "For 5 years (to June 2022) for revenue loss; the compensation cess was wound up with GST 2.0"])
+ h("GST 2.0 — rates from 22 September 2025")
+ table(["Slab", "Applies to"],
  ["<b>0% (nil)</b>", "Fresh food, milk, paneer, bread, life and health insurance, many medicines, books"],
  ["<b>5%</b> (merit rate)", "Daily-use items, farm machinery (tractors, sprinklers, drip irrigation), fertilizer inputs, bio-pesticides, many food items"],
  ["<b>18%</b> (standard rate)", "Most goods and services (TVs, ACs, small cars, cement)"],
  ["<b>40%</b> (special / demerit rate)", "Luxury and 'sin' goods: pan masala, tobacco, aerated sugary drinks, big cars, yachts"],
  ["Special", "Gold and silver 3%; cut and polished diamonds 0.25%"])
+ p("The 56th GST Council meeting (3 Sept 2025) cut four main slabs (5, 12, 18, 28%) to two main slabs (<b>5% and 18%</b>) plus 40%. "
    "For farmers, tractors and parts, drip and sprinkler systems, and bio-pesticides moved to 5%.")
+ trap("GST Council is under <b>Article 279A</b>, not 280 (Finance Commission). It is <b>destination-based</b>, not origin-based. "
       "Petrol is <b>in</b> the GST law but taxed at zero GST until the Council fixes a date; alcohol for drinking is fully <b>outside</b>.")
+ key("101st Amendment 2016; launched 1 July 2017; Art. 279A GST Council chaired by the Union FM; Art. 246A, 269A; IGST for inter-state; "
      "GST 2.0 from 22 Sept 2025 = 5% and 18% (+ 40% demerit); first ratifying state Assam; GST Day 1 July.",
      "Most likely to be asked")
+ note(f'More detail: <a href="{E}#e-gst">GST and the Finance Commission</a>.')
)),

S("x-rbi", "Reserve Bank of India (RBI)", (
plain("The <b>RBI</b> is India's central bank: the 'bank of banks'. It prints currency, sets interest rates, manages foreign "
      "exchange and regulates banks.")
+ table(["Fact", "Answer"],
  ["Set up", "<b>1 April 1935</b> under the <b>RBI Act, 1934</b>"],
  ["Recommended by", "<b>Hilton Young Commission</b> (Royal Commission on Indian Currency and Finance, 1926)"],
  ["Idea linked to", "Dr B.R. Ambedkar's book <i>The Problem of the Rupee</i>"],
  ["Headquarters", "Kolkata at first; moved to <b>Mumbai in 1937</b>"],
  ["Nationalised", "<b>1 January 1949</b> (it began as a private shareholders' bank)"],
  ["First Governor", "<b>Sir Osborne Smith</b>; first Indian Governor <b>C.D. Deshmukh</b> (1943)"],
  ["₹1 note", "Issued by the <b>Government of India</b> (not the RBI) and signed by the <b>Finance Secretary</b>"],
  ["Central Board", "Governor + up to 4 Deputy Governors + directors nominated by the Centre"],
  ["Current Governor", "<b>Sanjay Malhotra</b> (26th, since 11 Dec 2024) — see [[x-numbers]]"],
  ["Emblem", "Tiger and palm tree"],
  ["Training and research", "CAB Pune, IGIDR Mumbai, NIBM Pune"])
+ h("Functions")
+ table(["Role", "What it means"],
  ["Monetary authority", "Sets the repo rate through the MPC to keep inflation near 4%"],
  ["Issuer of currency", "Issues all notes except ₹1 (Section 22 of the RBI Act); uses the <b>Minimum Reserve System</b> (1957): ₹200 crore of gold and foreign exchange, of which ₹115 crore gold"],
  ["Banker to the government", "Manages the accounts and the public debt of the Centre and the states"],
  ["Banker's bank / lender of last resort", "Holds banks' CRR; lends to them in emergencies (MSF)"],
  ["Regulator of banks and NBFCs", "Under the Banking Regulation Act, 1949"],
  ["Manager of foreign exchange", "Under <b>FEMA, 1999</b> (which replaced FERA, 1973)"],
  ["Payment systems", "Payment and Settlement Systems Act, 2007; NPCI (UPI, RuPay) was set up by the RBI and IBA in 2008"],
  ["Developmental role", "Priority sector lending (18% of lending for agriculture), financial inclusion"])
+ h("Agriculture links")
+ ul("<b>Priority Sector Lending</b>: 40% of a bank's lending to priority sectors, of which <b>18% to agriculture</b> (10% to small and marginal farmers).",
     "NABARD took over the RBI's agricultural-credit department in 1982 (see [[x-nabard]]).",
     "Collateral-free farm loans up to <b>₹2 lakh</b> (raised from ₹1.6 lakh, effective January 2025).")
+ trap("The RBI was <b>set up in 1935</b> but the Act is of <b>1934</b>. It was <b>nationalised in 1949</b>, not 1969 (1969 was the bank nationalisation of 14 commercial banks). "
       "The ₹1 note is signed by the <b>Finance Secretary</b>, not the RBI Governor.")
+ key("RBI: Act 1934, set up 1 April 1935, Hilton Young Commission, HQ Mumbai since 1937, nationalised 1 Jan 1949; first Indian Governor C.D. Deshmukh; "
      "current Governor Sanjay Malhotra; issues all notes except ₹1; PSL 18% to agriculture.",
      "Most likely to be asked")
+ note(f'More detail: <a href="{E}#e-rbi">RBI history and functions</a>.')
)),

S("x-nabard", "NABARD (National Bank for Agriculture and Rural Development)", (
plain("<b>NABARD</b> is India's apex bank for farm and rural credit. It mostly does <b>not</b> lend to farmers directly. "
      "It gives money (refinance) to the banks that do — cooperative banks, Regional Rural Banks and commercial banks — and it "
      "funds rural roads, irrigation and other infrastructure through state governments.",
      analogy="NABARD is a wholesaler of rural credit. The banks in villages are the retail shops; NABARD stocks their shelves.")
+ table(["Fact", "Answer"],
  ["Set up", "<b>12 July 1982</b> (Foundation Day) under the <b>NABARD Act, 1981</b>"],
  ["Recommended by", "<b>CRAFICARD</b> — Committee to Review Arrangements for Institutional Credit for Agriculture and Rural Development, chaired by <b>B. Sivaraman</b> (1979), set up by the RBI"],
  ["Took over", "The RBI's Agricultural Credit Department and the <b>Agricultural Refinance and Development Corporation (ARDC)</b>"],
  ["Headquarters", "<b>Mumbai</b>"],
  ["Ownership", "<b>100% Government of India</b> (since 2019, when the RBI's remaining share was transferred)"],
  ["Regulated by", "The RBI (it is an All-India Financial Institution, like EXIM Bank, SIDBI and NHB)"],
  ["Supervises", "Regional Rural Banks (RRBs), State Cooperative Banks and District Central Cooperative Banks"],
  ["Chairman", "See [[x-numbers]]"])
+ h("What NABARD runs — the exam favourites")
+ table(["Programme / fund", "Year", "What it is"],
  ["<b>SHG–Bank Linkage Programme</b>", "1992", "Links women's Self-Help Groups to banks — the world's largest microfinance programme"],
  ["<b>Kisan Credit Card (KCC)</b>", "August 1998", "Designed by NABARD on the <b>R.V. Gupta Committee</b>'s advice; short-term crop loans"],
  ["<b>RIDF</b> (Rural Infrastructure Development Fund)", "1995-96", "Loans to states for rural roads, bridges, irrigation; funded by banks' priority-sector shortfall"],
  ["Watershed Development Fund", "1999-2000", "Soil and water conservation in rainfed areas"],
  ["Long Term Irrigation Fund (LTIF)", "2016-17", "Finishes pending irrigation projects under PMKSY"],
  ["Micro Irrigation Fund", "2019-20", "Drip and sprinkler irrigation"],
  ["Support to FPOs", "Ongoing", "One of the agencies under the 10,000 FPO scheme (2020)"],
  ["Farm Sector Promotion Fund, Tribal Development Fund", "—", "Innovation and wadi (orchard) development"],
  ["NABARD subsidiaries", "—", "NABFINS, NABKISAN, NABSAMRUDDHI, NABVENTURES, NABSanrakshan, NABCONS"])
+ h("Related rural banks")
+ table(["Body", "Fact"],
  ["<b>Regional Rural Banks</b>", "Set up 2 October 1975 (Narasimham Working Group), RRB Act 1976; first = <b>Prathama Bank</b>, Moradabad (UP). "
   "Owned Centre 50% : sponsor bank 35% : state 15%. After the 'one state, one RRB' merger (1 May 2025) there are <b>28 RRBs</b>"],
  ["Cooperative banks", "Three tiers for short-term credit: State Cooperative Bank → District Central Cooperative Bank → Primary Agricultural Credit Society (PACS)"],
  ["Ministry of Cooperation", "Created July 2021 (first minister: Amit Shah); computerising all PACS"])
+ trap("NABARD was set up in <b>1982</b> (Act of <b>1981</b>). It <b>supervises</b> RRBs and cooperative banks, but the <b>RBI regulates</b> NABARD. "
       "KCC (1998) was designed by NABARD, on the <b>R.V. Gupta</b> Committee's advice. The first RRB was <b>Prathama Bank</b>.")
+ key("NABARD: 12 July 1982, NABARD Act 1981, CRAFICARD (B. Sivaraman), HQ Mumbai, 100% GoI; refinances rural banks; runs RIDF (1995-96), "
      "SHG–Bank Linkage (1992), KCC (1998); supervises RRBs (first RRB 1975, Prathama Bank).",
      "Most likely to be asked")
)),

S("x-niti", "NITI Aayog", (
plain("<b>NITI Aayog</b> (National Institution for Transforming India) is the government's <b>think tank</b>. It replaced the "
      "Planning Commission. Unlike the Planning Commission, it <b>does not give money</b> to states; it advises and ranks them.",
      analogy="The Planning Commission was like a parent handing out pocket money with rules. NITI Aayog is more like a coach: "
              "it gives advice, scores the players (state rankings) and lets them compete.")
+ table(["Fact", "Answer"],
  ["Set up", "<b>1 January 2015</b> by a <b>Union Cabinet resolution</b> — neither constitutional nor statutory"],
  ["Replaced", "<b>Planning Commission</b> (15 March 1950, also by a Cabinet resolution)"],
  ["Chairperson", "<b>Prime Minister</b> (ex officio)"],
  ["Vice-Chairperson / CEO", "See [[x-numbers]] (the first VC was Arvind Panagariya; the first CEO Sindhushree Khullar)"],
  ["Governing Council", "PM + all Chief Ministers + Lt Governors of UTs (and Delhi, Puducherry CMs)"],
  ["Regional Councils", "Formed for specific issues; chaired by the PM or his nominee"],
  ["Members", "Full-time members, up to 2 part-time members, up to 4 Union ministers as ex-officio members"],
  ["Motto idea", "<b>Cooperative federalism</b> ('Team India') and competitive federalism"],
  ["Development Monitoring and Evaluation Office (DMEO)", "Attached office — evaluates schemes"])
+ h("What NITI Aayog publishes and runs")
+ table(["Item", "What it is"],
  ["<b>SDG India Index</b>", "Ranks states on the UN Sustainable Development Goals (first 2018)"],
  ["<b>National Multidimensional Poverty Index</b>", "Poverty in health, education and living standards; 24.82 crore people left multidimensional poverty from 2013-14 to 2022-23"],
  ["Export Preparedness Index, India Innovation Index, Fiscal Health Index (2025)", "State rankings"],
  ["Composite Water Management Index", "Water use by states"],
  ["<b>Atal Innovation Mission</b> (2016)", "Atal Tinkering Labs in schools, Atal Incubation Centres"],
  ["<b>Aspirational Districts Programme</b> (2018)", "112 backward districts; <b>Aspirational Blocks Programme</b> (2023) for 500 blocks"],
  ["<b>Viksit Bharat @2047</b>", "Vision for a developed India by 2047; theme of Governing Council meetings"])
+ h("Planning before NITI Aayog")
+ ul("Five-Year Plans: 1st (1951–56, agriculture focus, Harrod–Domar model); 2nd (1956–61, industry, <b>Mahalanobis model</b>); "
     "<b>12th (2012–17) was the last</b>.",
     "Plan holiday 1966–69 (after the war and droughts) — the Green Revolution began in this period.",
     "<b>National Development Council</b> (1952) approved the plans.")
+ trap("NITI Aayog is <b>not</b> a constitutional or statutory body; it was formed by a <b>Cabinet resolution</b>. "
       "It has <b>no power to allocate funds</b> to states (the Finance Ministry and the Finance Commission do that).")
+ key("NITI Aayog: 1 Jan 2015, Cabinet resolution, replaced Planning Commission (1950), PM chairs; Governing Council = all CMs; "
      "think tank, cooperative federalism; SDG India Index, MPI, Atal Innovation Mission, Aspirational Districts (2018).",
      "Most likely to be asked")
)),

S("x-revolutions", "Green Revolution, White Revolution and Other Revolutions", (
plain("India was short of food in the 1960s and lived on US wheat (PL-480). The <b>Green Revolution</b> used high-yielding seeds, "
      "fertilizer and irrigation to make India self-sufficient in grain. The <b>White Revolution</b> did the same for milk "
      "through village cooperatives.")
+ h("Green Revolution")
+ table(["Fact", "Answer"],
  ["When", "Began <b>1965-66</b> (kharif 1966 HYV programme); wheat output jumped by 1968"],
  ["Father (world)", "<b>Norman Borlaug</b> — dwarf Mexican wheat; Nobel <b>Peace</b> Prize 1970"],
  ["Father (India)", "<b>M.S. Swaminathan</b> (Bharat Ratna 2024, posthumous)"],
  ["Minister", "<b>C. Subramaniam</b> (Agriculture Minister; Bharat Ratna 1998)"],
  ["Term coined by", "<b>William Gaud</b> (USAID), 1968"],
  ["Crops", "Mainly <b>wheat</b> (Lerma Rojo, Sonora-64; Indian varieties Kalyan Sona, Sonalika), later rice (IR-8 'miracle rice' from IRRI, Philippines)"],
  ["States", "<b>Punjab, Haryana, western Uttar Pradesh</b> (irrigated areas)"],
  ["Package", "HYV seeds + chemical fertilizers + pesticides + assured irrigation + credit + MSP and procurement"],
  ["Supporting bodies", "Agricultural Prices Commission and Food Corporation of India (both <b>1965</b>); IADP (1961), HYVP (1966)"],
  ["Downsides", "Regional and crop inequality, falling water tables, soil damage, overuse of urea, rice–wheat monoculture"],
  ["Next step", "<b>Evergreen Revolution</b> (Swaminathan): productivity without ecological harm; 'Second Green Revolution' for eastern India (BGREI, 2010-11)"])
+ h("White Revolution (Operation Flood)")
+ table(["Fact", "Answer"],
  ["Programme", "<b>Operation Flood</b>, launched <b>13 January 1970</b> by the NDDB"],
  ["Father", "<b>Dr Verghese Kurien</b> — 'Milkman of India'; his birthday <b>26 November</b> = <b>National Milk Day</b>"],
  ["Model", "<b>Anand pattern</b>: three tiers — village milk society → district union → state federation"],
  ["Amul", "Kaira District Cooperative Milk Producers' Union, Anand (Gujarat), <b>1946</b>; founder <b>Tribhuvandas Patel</b>; GCMMF markets 'Amul'"],
  ["NDDB", "National Dairy Development Board, <b>1965</b>, Anand (statutory body since 1987)"],
  ["Phases", "I (1970–80), II (1981–85), III (1985–96)"],
  ["Result", "India became the world's <b>largest milk producer in 1998</b> (passing the USA); about 25% of world milk today"],
  ["White Revolution 2.0", "Launched <b>September 2024</b> by the Ministry of Cooperation — raise cooperative milk procurement by 50% in 5 years"],
  ["Related days", "World Milk Day <b>1 June</b>; National Milk Day <b>26 Nov</b>"],
  ["Top milk states", "<b>Uttar Pradesh</b> > Rajasthan > Madhya Pradesh > Gujarat"])
+ h("All the 'revolutions' in one table")
+ table(["Revolution", "Field", "Linked name"],
  ["<b>Green</b>", "Foodgrains (wheat, rice)", "M.S. Swaminathan, Norman Borlaug"],
  ["<b>White</b> (Operation Flood)", "Milk", "Verghese Kurien"],
  ["<b>Blue</b>", "Fish (aquaculture); Neel Kranti Mission 2015", "Hiralal Chaudhuri, Arun Krishnan"],
  ["<b>Yellow</b>", "Oilseeds (Technology Mission on Oilseeds, 1986)", "Sam Pitroda"],
  ["<b>Golden</b>", "Horticulture (also honey)", "Nirpakh Tutej"],
  ["Golden fibre", "Jute", "—"],
  ["<b>Silver</b>", "Eggs / poultry", "Indira Gandhi (period)"],
  ["Silver fibre", "Cotton", "—"],
  ["<b>Pink</b>", "Onion, prawns, pharmaceuticals (also meat in some books)", "Durgesh Patel (onion)"],
  ["<b>Red</b>", "Meat and tomato", "Vishal Tewari"],
  ["<b>Brown</b>", "Leather, cocoa, non-conventional energy", "Hiralal Chaudhuri"],
  ["<b>Grey</b>", "Fertilizers", "—"],
  ["<b>Round</b>", "Potato", "—"],
  ["<b>Black</b>", "Petroleum (ethanol, biodiesel)", "—"],
  ["<b>Sweet</b>", "Honey (National Beekeeping and Honey Mission, 2020)", "—"],
  ["<b>Rainbow</b>", "All of agriculture together (National Agriculture Policy, 2000)", "—"],
  ["<b>Evergreen</b>", "Sustainable productivity", "M.S. Swaminathan"])
+ trap("Borlaug won the Nobel <b>Peace</b> Prize (there is no Nobel for agriculture). Operation Flood started in <b>1970</b>, but NDDB was set up in "
       "<b>1965</b> and Amul in <b>1946</b>. Golden <b>fibre</b> = jute; Golden <b>Revolution</b> = horticulture.")
+ key("Green: 1965-66, wheat, Punjab–Haryana–W. UP, Swaminathan / Borlaug / C. Subramaniam. White: Operation Flood 13 Jan 1970, Kurien, "
      "Anand pattern, NDDB 1965, Amul 1946, India largest milk producer since 1998, National Milk Day 26 Nov. Blue = fish, Yellow = oilseeds, "
      "Golden = horticulture, Silver = eggs, Round = potato, Grey = fertilizer.",
      "Most likely to be asked")
)),

S("x-msp", "MSP (Minimum Support Price)", (
plain("The <b>Minimum Support Price</b> is the price at which the government promises to buy a crop from farmers if the market "
      "price falls below it. It is a safety net: farmers know the lowest price they will get <b>before they sow</b>.",
      analogy="MSP is like a floor in a lift shaft. The market price can go up and down, but the government promises it will "
              "not let the price fall through the floor.")
+ table(["Fact", "Answer"],
  ["Recommended by", "<b>CACP</b> — Commission for Agricultural Costs and Prices (set up 1965 as the Agricultural Prices Commission; renamed 1985). "
   "An attached office of the Ministry of Agriculture and Farmers Welfare"],
  ["Approved by", "<b>Cabinet Committee on Economic Affairs (CCEA)</b>, chaired by the PM"],
  ["First MSP", "<b>Wheat, 1966-67</b> (Green Revolution period)"],
  ["Announced", "Before sowing: kharif MSPs around May–June, rabi MSPs around October"],
  ["Crops covered", "<b>22 mandated crops</b> (14 kharif + 6 rabi + 2 commercial) + MSPs for <b>toria</b> and <b>de-husked coconut</b> derived from mustard and copra"],
  ["Formula (since 2018-19 Budget)", "MSP at least <b>1.5 times</b> the all-India weighted average cost of production <b>A2+FL</b>"],
  ["Legal status", "<b>Not a legal right</b> — it is an administrative decision"],
  ["Who buys", "<b>FCI</b> (1965) and state agencies for rice and wheat; <b>NAFED</b> and NCCF for pulses and oilseeds; <b>CCI</b> for cotton; JCI for jute"],
  ["Sugarcane", "Gets <b>FRP</b> (Fair and Remunerative Price, since 2009-10) under the Sugarcane (Control) Order, 1966 — not MSP; states may add an SAP (State Advised Price)"])
+ h("The 22 mandated crops")
+ table(["Group", "Crops"],
  ["<b>Kharif (14)</b>", "Paddy, jowar, bajra, maize, ragi, arhar (tur), moong, urad, groundnut, soybean (yellow), sunflower seed, sesamum, nigerseed, cotton"],
  ["<b>Rabi (6)</b>", "Wheat, barley, gram, masur (lentil), rapeseed-mustard, safflower"],
  ["<b>Commercial (2)</b>", "Jute, copra"])
+ h("Cost concepts used by CACP")
+ table(["Cost", "Includes"],
  ["<b>A2</b>", "All paid-out costs: seeds, fertilizer, pesticides, hired labour, machinery, irrigation, fuel, land rent paid"],
  ["<b>A2 + FL</b>", "A2 + imputed value of <b>family labour</b> — the basis of today's MSP formula"],
  ["<b>C2</b>", "A2 + FL + rent of owned land + interest on owned capital — the 'comprehensive cost'"])
+ p("The <b>National Commission on Farmers</b> (chair <b>M.S. Swaminathan</b>, 2004–06) recommended MSP = <b>C2 + 50%</b>. Farmers' groups still demand "
    "this and a legal guarantee for MSP. The government's formula uses A2+FL, which is lower than C2.")
+ h("Factors CACP considers")
+ ul("Cost of production; demand and supply; price trends at home and abroad; inter-crop price parity; terms of trade between "
     "farm and non-farm sectors; effect on consumers; a minimum 50% margin over cost.")
+ h("Related schemes")
+ table(["Scheme", "What it does"],
  ["<b>PM-AASHA</b> (2018)", "Umbrella scheme to make sure farmers get MSP: <b>PSS</b> (physical procurement of pulses, oilseeds, copra), <b>PDPS</b> (pay the gap between MSP and market price), "
   "<b>MIS</b> (perishables like tomato, onion, potato)"],
  ["Price Stabilisation Fund (2015)", "Buffer stocks of onion and pulses to control prices"],
  ["Shanta Kumar Committee (2015)", "Found only about <b>6%</b> of farmers sell at MSP; suggested FCI reform"],
  ["Decentralised procurement (1997-98)", "States buy and distribute grain themselves"])
+ trap("CACP <b>recommends</b>; the <b>CCEA decides</b>. There are <b>22</b> mandated crops (24 including toria and de-husked coconut). "
       "Sugarcane gets <b>FRP</b>, not MSP. The 1.5× formula uses <b>A2+FL</b>, not C2.")
+ key("MSP: CACP (1965) recommends, CCEA approves; 22 crops (14 kharif, 6 rabi, 2 commercial); first MSP wheat 1966-67; MSP ≥ 1.5 × A2+FL since 2018-19; "
      "Swaminathan Commission wanted C2 + 50%; sugarcane = FRP; PM-AASHA 2018. Latest MSP figures: [[ca-msp]].",
      "Most likely to be asked")
)),
]
