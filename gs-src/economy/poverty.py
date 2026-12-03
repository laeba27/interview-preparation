from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 9 — Poverty and Unemployment"
NAV = "Poverty &amp; Jobs"

SECTIONS = [

S("e-poverty", "Poverty", (
plain("A person is <b>poor</b> if they cannot afford a minimum level of food, clothing, shelter, health and education. Governments draw a <b>poverty line</b> — the minimum spending needed — and count how many people fall below it (the <b>head-count ratio</b>).")
+ ul("<b>Absolute poverty</b>: below a fixed minimum (what India measures). <b>Relative poverty</b>: poor compared with others in the same society (used in rich countries).",
     "<b>Income poverty</b> looks only at money; <b>multidimensional poverty</b> also looks at health, schooling and living standards.")
+ h("Poverty estimates in India")
+ table(["Who / committee", "Year", "Method / result"],
  ["<b>Dadabhai Naoroji</b>", "1867–68", "First idea of a poverty line ('subsistence' diet)"],
  ["Planning Commission working group", "1962", "₹20 a month (rural), ₹25 (urban) per person"],
  ["<b>Y.K. Alagh</b> task force", "1979", "Calories: <b>2,400</b> a day (rural), <b>2,100</b> (urban)"],
  ["<b>Lakdawala</b> expert group", "1993", "State-wise poverty lines; CPI-AL (rural) and CPI-IW (urban)"],
  ["<b>Suresh Tendulkar</b>", "2009", "Spending basket including health and education; <b>21.9%</b> poor in 2011-12 (₹27 a day rural, ₹33 urban); 37.2% in 2004-05"],
  ["<b>C. Rangarajan</b>", "2014", "<b>29.5%</b> poor in 2011-12 (₹32 rural, ₹47 urban a day); never formally adopted"])
+ ul("Poverty data came from the NSSO's <b>consumer expenditure surveys</b>. No official poverty line has been set since the Tendulkar figures for 2011-12.",
     "The new <b>Household Consumption Expenditure Surveys (HCES)</b> for 2022-23 and 2023-24 showed spending rising and the rural–urban gap narrowing.")
+ h("Multidimensional Poverty Index (MPI)")
+ ul("Global MPI: <b>UNDP</b> and the <b>Oxford Poverty and Human Development Initiative (OPHI)</b>.",
     "National MPI by <b>NITI Aayog</b>: <b>3 dimensions</b> (health, education, standard of living) and <b>12 indicators</b> (nutrition, child and adolescent mortality, maternal health, years of schooling, school attendance, cooking fuel, sanitation, drinking water, electricity, housing, assets, bank account).",
     "NITI's 2024 paper: multidimensional poverty fell from <b>29.17%</b> (2013-14) to <b>11.28%</b> (2022-23); about <b>24.8 crore</b> people moved out. Biggest falls in UP, Bihar, MP.")
+ h("International poverty line")
+ ul("The <b>World Bank</b> raised the extreme-poverty line to <b>$3.00 a day</b> (2021 prices, PPP) in June 2025 (from $2.15).",
     "On this line, the World Bank estimates India's extreme poverty fell from about <b>27%</b> (2011-12) to about <b>5.3%</b> (2022-23).")
+ trap("Tendulkar = <b>21.9%</b>; Rangarajan = <b>29.5%</b> — both for <b>2011-12</b>. The Alagh calorie norm is 2,400 rural / 2,100 urban (rural is higher because of heavier physical work). India's national MPI is published by <b>NITI Aayog</b>, the global MPI by UNDP + OPHI.")
)),

S("e-unemployment", "Unemployment", (
plain("A person is <b>unemployed</b> if they are <b>willing and able</b> to work at the going wage but cannot find work. Students, homemakers and retired people who are not looking for work are <b>not in the labour force</b>, so they are not counted as unemployed.")
+ h("Types")
+ table(["Type", "Meaning", "Example"],
  ["<b>Disguised</b>", "More people work than needed; removing some does not reduce output (marginal productivity is zero)", "Seven family members on a farm that needs four — common in Indian agriculture"],
  ["<b>Seasonal</b>", "No work in certain months", "Farm labour between sowing and harvest"],
  ["<b>Structural</b>", "Mismatch between workers' skills and available jobs; long-term", "Typists after computers"],
  ["<b>Frictional</b>", "Short gap while changing jobs", "Between leaving one job and joining another"],
  ["<b>Cyclical</b>", "Jobs lost in a recession", "Layoffs during a slowdown"],
  ["Technological", "Machines replace workers", "Automation, AI"],
  ["Educated", "Educated people cannot find suitable work", "Graduates without jobs"],
  ["Underemployment", "Working less than full time or below one's skill", "An engineer driving a taxi"],
  ["Open", "Visibly without work", "Urban job-seekers"])
+ h("How India measures it")
+ ul("<b>Periodic Labour Force Survey (PLFS)</b> by the <b>NSO</b> (since 2017-18). Since 2025 it gives <b>monthly</b> estimates nationally and quarterly ones for rural and urban areas.",
     "<b>Usual Status</b> (principal + subsidiary; last 365 days) — gives the lowest unemployment rate. <b>Current Weekly Status (CWS)</b> — last 7 days. <b>Current Daily Status</b> — each day of the week; the highest rate.",
     "<b>Labour Force Participation Rate (LFPR)</b> = (employed + unemployed) ÷ population. <b>Worker Population Ratio (WPR)</b> = employed ÷ population. <b>Unemployment rate</b> = unemployed ÷ labour force.",
     "Latest: unemployment about <b>5%</b> (CWS, age 15+; 5.1% in July 2026); urban higher (about 6.7%) than rural (about 4.5%). Female LFPR has risen sharply since 2017-18.",
     "<b>e-Shram</b> portal (2021) — national database of unorganised workers. Four <b>Labour Codes</b> (wages, industrial relations, social security, occupational safety) came into force in November 2025.")
+ h("Employment schemes")
+ table(["Scheme", "Remember"],
  ["<b>VB-G RAM G Act, 2025</b> (Viksit Bharat – Guarantee for Rozgar and Ajeevika Mission (Gramin))", "Replaced <b>MGNREGA</b> from <b>1 July 2026</b>; <b>125 days</b> of guaranteed wage work per rural household a year (was 100); cost shared <b>60:40</b> Centre : states (90:10 for North-Eastern and Himalayan states); states may pause work for up to 60 days in peak farm seasons"],
  ["MGNREGA (2005)", "In force from 2 Feb 2006 (first in Anantapur, AP); 100 days; one-third of work for women; now repealed and replaced"],
  ["PM Viksit Bharat Rozgar Yojana (2025)", "Employment-linked incentive: up to ₹15,000 to first-time employees and support to employers for new jobs (Aug 2025 – July 2027)"],
  ["PM Internship Scheme (2024)", "Internships in top companies; ₹5,000 a month"],
  ["PMEGP (2008)", "Loans with subsidy to start small enterprises (KVIC)"],
  ["DAY-NRLM / DAY-NULM", "Self-help groups and livelihoods in villages / towns"])
+ note("PLFS figures are released monthly by MoSPI; check the latest bulletin before the exam.")
+ trap("<b>Disguised</b> unemployment is typical of Indian <b>agriculture</b>; <b>seasonal</b> is also rural. The Usual Status measure gives the <b>lowest</b> unemployment rate, Current Daily Status the <b>highest</b>. MGNREGA's 100 days became <b>125</b> under VB-G RAM G.")
)),
]
