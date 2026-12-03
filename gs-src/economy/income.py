from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — GDP and National Income"
NAV = "GDP &amp; National Income"

GDP_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="From GVA to national income: add product taxes to get GDP, add net factor income from abroad to get GNP, subtract depreciation to get NNP, subtract net indirect taxes to get national income">
  <rect class="d-box" x="20" y="20" width="160" height="58" rx="8"/>
  <text class="d-label" x="100" y="44" text-anchor="middle">GVA</text>
  <text class="d-sub" x="100" y="63" text-anchor="middle">at basic prices</text>
  <rect class="d-box" x="210" y="20" width="160" height="58" rx="8"/>
  <text class="d-label" x="290" y="44" text-anchor="middle">GDP</text>
  <text class="d-sub" x="290" y="63" text-anchor="middle">at market prices</text>
  <rect class="d-box" x="400" y="20" width="160" height="58" rx="8"/>
  <text class="d-label" x="480" y="44" text-anchor="middle">GNP</text>
  <text class="d-sub" x="480" y="63" text-anchor="middle">at market prices</text>
  <rect class="d-box" x="400" y="160" width="160" height="58" rx="8"/>
  <text class="d-label" x="480" y="184" text-anchor="middle">NNP</text>
  <text class="d-sub" x="480" y="203" text-anchor="middle">at market prices</text>
  <rect class="d-fill-accent" x="580" y="160" width="165" height="58" rx="8"/><rect class="d-box-accent" x="580" y="160" width="165" height="58" rx="8"/>
  <text class="d-accent-text" x="662" y="184" text-anchor="middle">National income</text>
  <text class="d-sub" x="662" y="203" text-anchor="middle">= NNP at factor cost</text>
  <path class="d-line" d="M180 49 L203 49"/><polygon class="d-arrow" points="210,49 202,44 202,54"/>
  <path class="d-line" d="M370 49 L393 49"/><polygon class="d-arrow" points="400,49 392,44 392,54"/>
  <path class="d-line" d="M480 78 L480 153"/><polygon class="d-arrow" points="480,160 475,152 485,152"/>
  <path class="d-line" d="M560 189 L573 189"/><polygon class="d-arrow" points="580,189 572,184 572,194"/>
  <text class="d-mono" x="193" y="108" text-anchor="middle">+ product taxes</text>
  <text class="d-mono" x="193" y="124" text-anchor="middle">− product subsidies</text>
  <text class="d-mono" x="383" y="108" text-anchor="middle">+ net factor</text>
  <text class="d-mono" x="383" y="124" text-anchor="middle">income from abroad</text>
  <text class="d-mono" x="560" y="112" text-anchor="middle">− depreciation</text>
  <text class="d-mono" x="660" y="240" text-anchor="middle">− net indirect taxes</text>
</svg>
<figcaption>The national-accounts ladder. <b>Domestic</b> = produced inside India (by anyone). <b>National</b> = earned by Indians (anywhere). <b>Gross − depreciation = Net</b>. <b>Market price − net indirect taxes = factor cost</b>.</figcaption>
</figure>
"""

SECTIONS = [

S("e-gdp", "GDP, GNP and the Other Aggregates", (
plain("<b>GDP (Gross Domestic Product)</b> is the market value of all <b>final</b> goods and services produced <b>within a country</b> in a year. Only final goods count — counting flour and then the bread made from it would count the flour twice.",
      analogy="If a farmer grows wheat worth ₹10, a miller turns it into flour worth ₹15 and a baker sells bread for ₹25, the GDP added is ₹25 — not 10 + 15 + 25. Each person's <b>value added</b> (10 + 5 + 10) also gives ₹25.")
+ GDP_SVG
+ table(["Term", "Meaning / formula"],
  ["<b>GVA</b> (Gross Value Added)", "Value of output − value of inputs used up (intermediate consumption). Shows production sector by sector"],
  ["<b>GDP</b>", "GVA at basic prices + product taxes − product subsidies"],
  ["<b>GNP</b>", "GDP + <b>net factor income from abroad (NFIA)</b> — what Indians earn abroad minus what foreigners earn in India. India's NFIA is <b>negative</b>, so its GNP is a little below GDP"],
  ["<b>NDP</b>", "GDP − depreciation (wear and tear of machines, called 'consumption of fixed capital')"],
  ["<b>NNP at factor cost</b>", "= <b>National income</b>. NNP at market prices − net indirect taxes"],
  ["Net indirect taxes", "Indirect taxes − subsidies"],
  ["Personal income", "National income − retained company profits − company taxes − social security contributions + transfer payments (pensions, scholarships)"],
  ["Personal disposable income", "Personal income − personal direct taxes (what a household can spend or save)"],
  ["<b>Per capita income</b>", "National income ÷ population"])
+ h("Nominal, real and the deflator")
+ ul("<b>Nominal GDP</b> — at <b>current</b> prices. Rises even if only prices rise.",
     "<b>Real GDP</b> — at <b>constant</b> prices of a base year. Shows true growth in output. 'GDP growth' in the news means real growth.",
     "<b>GDP deflator</b> = (nominal GDP ÷ real GDP) × 100. The <b>widest</b> measure of inflation, because it covers every good and service produced.")
+ h("Three ways to measure GDP")
+ table(["Method", "Adds up", "Formula / remember"],
  ["<b>Production</b> (value added)", "Value added by every sector", "Main method in India"],
  ["<b>Income</b>", "Incomes earned in production", "Rent + wages + interest + profit + mixed income of the self-employed"],
  ["<b>Expenditure</b>", "Spending on final goods", "<b>C + I + G + (X − M)</b>: consumption + investment + government spending + net exports"])
+ ul("In India, <b>private consumption</b> is the biggest part of GDP by expenditure (well over half).",
     "Not counted in GDP: housework by family members, sale of second-hand goods, shares and bonds bought (only the broker's fee counts), transfer payments (pensions, gifts), illegal activity.")
+ key("<b>Domestic vs national</b>: an American company's factory in Chennai adds to India's <b>GDP</b> but to America's <b>GNP</b>. Money sent home by Indians working in the Gulf adds to India's GNP, not GDP.")
+ trap("<b>National income</b> means <b>NNP at factor cost</b>, not GDP. 'Gross' includes depreciation; 'net' removes it. GVA is measured at <b>basic</b> prices, GDP at <b>market</b> prices.")
)),

S("e-gdp-india", "Measuring India's Income", (
plain("India's national accounts are compiled by the <b>National Statistics Office (NSO)</b> under the <b>Ministry of Statistics and Programme Implementation (MoSPI)</b>. Numbers are measured against a <b>base year</b>, which is updated every few years so that the basket reflects today's economy.")
+ h("History of estimates")
+ table(["Who / what", "Year", "Remember"],
  ["<b>Dadabhai Naoroji</b>", "1867–68 estimate", "First estimate of India's per capita income (₹20 a year); <i>Poverty and Un-British Rule in India</i>; the 'drain theory'"],
  ["<b>V.K.R.V. Rao</b>", "1931–32", "First scientific estimate"],
  ["National Income Committee", "1949", "Chair <b>P.C. Mahalanobis</b>; members D.R. Gadgil and V.K.R.V. Rao"],
  ["Central Statistical Organisation (CSO)", "1951", "Took over national accounts"],
  ["<b>NSO</b>", "2019", "CSO + National Sample Survey Office (NSSO) merged"])
+ h("The new GDP series (2026)")
+ ul("Released on <b>27 February 2026</b> with base year <b>2022-23</b> (previous base: 2011-12).",
     "Growth for <b>2025-26: 7.6%</b> (2024-25: 7.1%) on the new series. The size of the economy came out a few per cent smaller than in the old series.",
     "Other indices moved to new bases in 2026 too: <b>CPI → 2024</b> (Feb 2026), <b>WPI and IIP → 2022-23</b> (June 2026), with a new <b>Producer Price Index (PPI)</b>.",
     "Size: India is the world's 4th- or 5th-largest economy (about $4 trillion+). The IMF's October 2026 outlook expects India to pass Japan into 4th place in <b>2027</b>; in <b>PPP</b> terms India is <b>3rd</b> (after China and the USA).")
+ h("Release calendar")
+ table(["Release", "When"],
  ["First Advance Estimates of GDP", "Early January (used for the Budget)"],
  ["Second Advance Estimates", "End of February"],
  ["Provisional Estimates", "End of May"],
  ["Quarterly GDP", "About two months after each quarter ends"],
  ["IIP (Index of Industrial Production)", "Monthly, by NSO; the <b>Index of Core Industries</b> by the Office of the Economic Adviser (DPIIT) — <b>9</b> industries since July 2026 (base 2022-23; about 33% of IIP): coal, crude oil, natural gas, refinery products, fertilisers, steel, cement, electricity and the newly added <b>iron ore</b>. The old series had 8 (about 40% of IIP)"])
+ h("Development beyond GDP")
+ ul("<b>Human Development Index (HDI)</b> — UNDP's <i>Human Development Report</i> (since 1990); measures <b>health</b> (life expectancy), <b>education</b> (years of schooling) and <b>income</b> (GNI per capita, PPP). Devised by <b>Mahbub ul Haq</b> with <b>Amartya Sen</b>. India is in the 'medium human development' group.",
     "<b>Purchasing power parity (PPP)</b> compares what money actually buys in each country, not exchange rates.",
     "<b>Green GDP</b> subtracts environmental damage. <b>Gross National Happiness</b> — Bhutan.")
+ note("Growth rates and rankings change with every release. Check the latest NSO estimate and IMF World Economic Outlook before the exam.")
+ trap("The NSO is under <b>MoSPI</b>, not the Finance Ministry or the RBI. <b>Statistics Day</b> is <b>29 June</b> — Mahalanobis's birthday. The core industries (now <b>9</b> — iron ore added in 2026) are tracked by the <b>Commerce Ministry</b> (Office of the Economic Adviser), not MoSPI.")
)),
]
