from h import S, plain, key, trap, note, h, p, ul, table

INTRO_PART = "Part 1 — The Exam"
INTRO_NAV = "The Exam"

INTRO_SECTIONS = [

S("e-exam", "What the Exams Ask From Economy", (
plain("Economy questions come in two kinds. <b>Static</b> questions test concepts that never change: what GDP at factor cost is, what the repo rate does, how a fiscal deficit is defined. <b>Current</b> questions test this year's numbers: the latest repo rate, the Budget, a new scheme. Learn the concepts once; refresh the numbers before every exam.",
      analogy="Think of the economy as a household. GDP is what the family earns, inflation is prices going up at the shop, the RBI is the strict elder who controls how much cash is in the house, and the Budget is the family's yearly plan of income and spending.")
+ table(["Exam", "Typical share", "Style"],
  ["<b>UPSC CSE Prelims</b>", "Roughly 12–20 of 100", "Concept statements (which tool reduces liquidity?), Budget terms, schemes, reports and organisations"],
  ["<b>SSC CGL / CHSL / MTS / CPO</b>", "Usually 2–4 of 25 GA questions", "Definitions, 'who publishes', 'when launched', RBI and Budget one-liners"],
  ["<b>ICAR / ASRB GK papers</b>", "A few", "SSC-like one-liners plus agricultural economics (MSP, KCC, PM-KISAN)"])
+ h("Your syllabus → where it is on this page")
+ table(["Syllabus topic", "Covered in"],
  ["Basic economics", "<a href=\"#e-basics\">Part 2</a> — concepts, sectors, planning and the 1991 reforms"],
  ["GDP and national income", "<a href=\"#e-gdp\">Part 3</a> — definitions, methods, the new 2022-23 series"],
  ["Inflation", "<a href=\"#e-inflation\">Part 4</a> — types, causes, CPI and WPI, how it is controlled"],
  ["Banking system", "<a href=\"#e-bank-history\">Part 5</a> — history, types of banks, NPAs, payments, markets"],
  ["RBI", "<a href=\"#e-rbi\">Part 6</a> — functions, currency, monetary policy tools, MPC, current rates"],
  ["Budget", "<a href=\"#e-budget\">Part 7</a> — receipts, spending, deficits, FRBM, Budget 2026-27"],
  ["Taxation", "<a href=\"#e-tax\">Part 8</a> — direct and indirect taxes, income tax, GST, Finance Commission"],
  ["Poverty and unemployment", "<a href=\"#e-poverty\">Part 9</a> — poverty lines, MPI, types of unemployment, PLFS"],
  ["Government economic schemes", "<a href=\"#e-schemes-money\">Part 10</a> — schemes by sector, plus agricultural economics for ICAR"],
  ["Quick revision", "<a href=\"#e-orgs\">Part 11</a> — international bodies, reports, office holders, terms"])
+ ul("Every section: <b>In plain words</b> → tables and lists → <b>Remember</b> and <b>Exam trap</b> boxes.",
     "Numbers that change (repo rate, inflation, growth, Budget figures) carry a date. They are correct as of <b>November 2026</b> — check the news before the exam.")
)),
]

PART = "Part 2 — Basic Economics"
NAV = "Basic Economics"

SECTIONS = [

S("e-basics", "Basic Concepts", (
plain("Economics studies how people and governments use <b>limited resources</b> to meet <b>unlimited wants</b>. Because we cannot have everything, every choice has a cost: the next-best thing we gave up (the <b>opportunity cost</b>).")
+ table(["Branch", "Studies", "Examples"],
  ["<b>Microeconomics</b>", "One consumer, one firm, one market", "Demand, supply, price of rice, a firm's profit"],
  ["<b>Macroeconomics</b>", "The whole economy", "GDP, inflation, unemployment, money supply, Budget"])
+ h("Demand and supply")
+ ul("<b>Law of demand</b>: when price rises, quantity demanded falls (other things equal). Exceptions: <b>Giffen goods</b> (cheap staples bought more when their price rises, because the poor can no longer afford better food) and <b>Veblen goods</b> (luxury items bought for show, more wanted when dearer).",
     "<b>Law of supply</b>: when price rises, sellers supply more.",
     "<b>Equilibrium price</b>: where demand equals supply.",
     "<b>Elasticity</b>: how strongly demand reacts to a price change. Necessities (salt, medicines) are <b>inelastic</b>; luxuries are <b>elastic</b>.",
     "<b>Substitutes</b> (tea and coffee): price of one up → demand for the other up. <b>Complements</b> (car and petrol): price of one up → demand for the other down.")
+ h("Factors of production and their rewards")
+ table(["Factor", "Reward"],
  ["Land (all natural resources)", "Rent"], ["Labour", "Wages"], ["Capital", "Interest"], ["Entrepreneur (organises and takes risk)", "Profit"])
+ h("Market forms")
+ table(["Market", "Sellers", "Example / remember"],
  ["Perfect competition", "Very many, identical product", "Price taker; farm produce comes close"],
  ["Monopoly", "One seller, no close substitute", "Indian Railways (passenger trains)"],
  ["Oligopoly", "A few big sellers", "Telecom, aviation, cement"],
  ["Monopolistic competition", "Many, slightly different products", "Soaps, toothpaste, restaurants (brands, advertising)"],
  ["Monopsony", "One <b>buyer</b>", "A single big employer in a town"],
  ["Duopoly", "Two sellers", "Aircraft makers (Boeing, Airbus)"])
+ h("Economic systems")
+ table(["System", "Who owns and decides", "Example"],
  ["Capitalist (market)", "Private owners; prices decide", "USA"],
  ["Socialist (command)", "The state owns and plans", "Former USSR"],
  ["<b>Mixed</b>", "Both public and private sectors", "<b>India</b> (since 1948 Industrial Policy Resolution)"])
+ h("Sectors of the economy")
+ table(["Sector", "Activities", "In India"],
  ["Primary", "Agriculture, forestry, fishing, mining", "Employs the most people (about 45% of workers, PLFS)"],
  ["Secondary", "Manufacturing, construction, electricity", "Manufacturing is weaker than in East Asian economies"],
  ["Tertiary (services)", "Trade, transport, banking, IT, government", "Largest share of GDP — over half of output"],
  ["Quaternary / quinary", "Knowledge work (research, IT) / top decision-makers", "Sub-parts of services"])
+ h("Famous laws and curves")
+ table(["Name", "Says"],
  ["<b>Gresham's law</b>", "Bad money drives good money out of circulation"],
  ["<b>Say's law</b>", "Supply creates its own demand"],
  ["<b>Engel's law</b>", "As income rises, the share spent on food falls"],
  ["<b>Phillips curve</b>", "Inflation and unemployment move in opposite directions (short run)"],
  ["<b>Laffer curve</b>", "Raising tax rates beyond a point reduces tax revenue"],
  ["<b>Kuznets curve</b>", "Inequality first rises, then falls as a country develops"],
  ["<b>Lorenz curve</b> / <b>Gini coefficient</b>", "Measure inequality; Gini 0 = perfect equality, 1 (or 100) = total inequality"],
  ["Law of diminishing marginal utility", "Each extra unit of a good gives less satisfaction than the last"])
+ key("<b>Adam Smith</b> — father of economics; <i>The Wealth of Nations</i> (1776), the 'invisible hand'. <b>J.M. Keynes</b> — father of macroeconomics; <i>General Theory</i> (1936), government spending in a slump. <b>Alfred Marshall</b> — demand and supply, elasticity. <b>Amartya Sen</b> — Nobel 1998, welfare economics, famines. <b>Abhijit Banerjee</b> — Nobel 2019 (with Esther Duflo, Michael Kremer) for experiments on fighting poverty.")
+ trap("A Giffen good is always an <b>inferior</b> good, but not every inferior good is a Giffen good. Veblen goods are luxuries, Giffen goods are cheap staples — both break the law of demand.")
)),

S("e-planning", "Planning in India", (
plain("From 1951 to 2017 India grew through <b>Five-Year Plans</b> made by the <b>Planning Commission</b>, borrowing the idea from the Soviet Union. In 2015 the Planning Commission was replaced by <b>NITI Aayog</b>, a think tank that advises rather than hands out money.")
+ h("Plans before independence")
+ table(["Plan", "By", "Year"],
  ["<i>Planned Economy for India</i> (first idea of planning)", "<b>M. Visvesvaraya</b>", "1934"],
  ["National Planning Committee", "Congress (chair <b>Jawaharlal Nehru</b>)", "1938"],
  ["<b>Bombay Plan</b>", "Eight industrialists (J.R.D. Tata, G.D. Birla and others)", "1944"],
  ["Gandhian Plan", "S.N. Agarwal", "1944"], ["People's Plan", "M.N. Roy", "1945"],
  ["Sarvodaya Plan", "Jayaprakash Narayan", "1950"])
+ h("Five-Year Plans")
+ table(["Plan", "Years", "Focus / remember"],
  ["1st", "1951–56", "<b>Agriculture</b>, irrigation; <b>Harrod–Domar</b> model; succeeded"],
  ["2nd", "1956–61", "<b>Heavy industry</b>; <b>Mahalanobis</b> model; steel plants at Bhilai, Rourkela, Durgapur"],
  ["3rd", "1961–66", "Self-reliance; <b>failed</b> (wars of 1962 and 1965, drought)"],
  ["Plan holiday", "1966–69", "Three annual plans; Green Revolution began"],
  ["4th", "1969–74", "Growth with stability; bank nationalisation (1969)"],
  ["5th", "1974–79", "<b>Garibi Hatao</b> (remove poverty); ended a year early (1978) by the Janata government"],
  ["Rolling plan", "1978–80", "Janata government's idea"],
  ["6th", "1980–85", "Poverty removal; IRDP"],
  ["7th", "1985–90", "Food, work and productivity"],
  ["Annual plans", "1990–92", "Political instability, balance-of-payments crisis"],
  ["8th", "1992–97", "Human development; first plan after the 1991 reforms"],
  ["9th", "1997–2002", "Growth with social justice and equality"],
  ["10th", "2002–07", "8% growth target; state-wise targets"],
  ["11th", "2007–12", "Faster and more inclusive growth"],
  ["12th (last)", "2012–17", "Faster, more inclusive and sustainable growth"])
+ table(["", "Planning Commission", "NITI Aayog"],
  ["Set up", "15 March 1950 (cabinet resolution)", "<b>1 January 2015</b> (cabinet resolution)"],
  ["Chair", "Prime Minister", "Prime Minister"],
  ["Role", "Made plans and <b>allocated funds</b> to states", "Think tank; <b>no power to allocate funds</b>; 'cooperative federalism'"],
  ["Body for states", "National Development Council (1952)", "<b>Governing Council</b> (all CMs and UT Lt Governors)"])
+ h("The 1991 reforms (LPG)")
+ ul("Cause: a <b>balance-of-payments crisis</b> — foreign-exchange reserves were enough for only about <b>two to three weeks</b> of imports; India pledged gold to borrow.",
     "Led by PM <b>P.V. Narasimha Rao</b> and Finance Minister <b>Dr Manmohan Singh</b>. New Industrial Policy, <b>24 July 1991</b>.",
     "<b>Liberalisation</b>: industrial licensing abolished for most industries. <b>Privatisation</b>: disinvestment in public-sector firms. <b>Globalisation</b>: lower import duties, foreign investment allowed, rupee devalued.",
     "Committees: <b>Narasimham</b> (banking, 1991 and 1998), <b>Raja Chelliah</b> (tax reform), <b>R.N. Malhotra</b> (insurance, 1994 → IRDA, 1999).")
+ trap("NITI stands for <b>National Institution for Transforming India</b>. It is <b>not</b> a constitutional or statutory body — neither was the Planning Commission. The 2nd Plan was based on the <b>Mahalanobis</b> model; the 1st on <b>Harrod–Domar</b>.")
)),
]
