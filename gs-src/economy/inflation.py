from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 4 — Inflation"
NAV = "Inflation"

SECTIONS = [

S("e-inflation", "Inflation: Meaning, Types and Causes", (
plain("<b>Inflation</b> is a sustained rise in the general price level, so each rupee buys less. A little inflation (around 4%) is normal in a growing economy; too much hurts the poor and savers most.",
      analogy="If a ₹100 note bought 10 cups of tea last year and only 9 this year, prices rose about 11% and the note lost about 10% of its buying power.")
+ h("By speed")
+ table(["Type", "Rate (rough)", "Remember"],
  ["Creeping", "Below 3%", "Mild; seen as healthy"], ["Walking / trotting", "3–10%", "Warning sign"],
  ["Running / galloping", "10–20% and above", "Hurts savings badly"],
  ["<b>Hyperinflation</b>", "Over 50% a <b>month</b>", "Germany 1923, Zimbabwe 2008, Venezuela"])
+ h("By cause")
+ table(["Type", "Cause", "Example"],
  ["<b>Demand-pull</b>", "Too much money chasing too few goods", "Cheap loans, big government spending, festival demand"],
  ["<b>Cost-push</b>", "Costs of production rise", "Oil price shock, higher wages, costlier raw materials"],
  ["Structural", "Supply bottlenecks in a developing economy", "Poor storage and transport for food"],
  ["Built-in (wage-price spiral)", "Workers demand higher pay → firms raise prices → repeat", ""],
  ["Imported", "Rising world prices or a weaker rupee", "Costlier crude oil and edible oil"])
+ h("Related terms")
+ table(["Term", "Meaning"],
  ["<b>Deflation</b>", "Prices actually fall (negative inflation) — sign of weak demand"],
  ["<b>Disinflation</b>", "Inflation slows down but is still positive (8% → 5%)"],
  ["<b>Reflation</b>", "Deliberately pushing prices up to pull an economy out of deflation"],
  ["<b>Stagflation</b>", "High inflation + high unemployment + low growth (1970s oil shocks)"],
  ["Skewflation", "Prices of a few items (say, onions) shoot up while overall inflation is low"],
  ["<b>Headline inflation</b>", "Inflation of the full basket"],
  ["<b>Core inflation</b>", "Inflation excluding the volatile <b>food and fuel</b> items"],
  ["Base effect", "A high or low reading last year makes this year's percentage look low or high"],
  ["Inflation tax", "Inflation reduces the real value of people's cash — like a hidden tax"])
+ h("Who gains, who loses")
+ table(["Gain", "Lose"],
  ["<b>Debtors</b> (repay in cheaper rupees)", "<b>Creditors</b> and lenders"],
  ["Businesses holding stock (profits rise)", "<b>Fixed-income earners</b> — pensioners, salaried people, savers"],
  ["Government (a large borrower)", "The poor (spend most income on food)"])
+ trap("<b>Disinflation ≠ deflation.</b> In disinflation prices still rise, only more slowly. In stagflation the Phillips curve breaks down — inflation and unemployment rise together.")
)),

S("e-inflation-measure", "Measuring and Controlling Inflation", (
plain("India measures inflation with price indices. The <b>RBI targets CPI inflation</b> (retail prices that households pay), not the wholesale index.")
+ table(["Index", "Published by", "Base year", "Remember"],
  ["<b>CPI (Combined / Rural / Urban)</b>", "<b>NSO, MoSPI</b>", "<b>2024</b> (from Feb 2026; earlier 2012)", "Used by the RBI for its inflation target; includes services; monthly, around the 12th; food weight about 37% (was about 46%)"],
  ["CPI-IW (industrial workers)", "<b>Labour Bureau</b> (Shimla), Labour Ministry", "2016", "Used for Dearness Allowance of government staff"],
  ["CPI-AL / CPI-RL (agricultural / rural labourers)", "Labour Bureau", "2019 (from 2025; earlier 1986-87)", "Used to revise rural and farm-labour wages"],
  ["<b>WPI</b>", "<b>Office of the Economic Adviser, DPIIT</b> (Commerce Ministry)", "<b>2022-23</b> (from June 2026; earlier 2011-12)", "Wholesale goods only — <b>no services</b>; manufactured products have the biggest weight"],
  ["PPI (Producer Price Index)", "Office of the Economic Adviser", "2022-23", "New in 2026; tracks prices received by producers. WPI continues alongside it for now"],
  ["GDP deflator", "NSO", "2022-23", "Widest coverage; quarterly, not monthly"])
+ h("The inflation target")
+ ul("Since 2016 the RBI follows <b>flexible inflation targeting</b> (recommended by the <b>Urjit Patel Committee</b>, 2014).",
     "Target: <b>4% CPI inflation</b> with a band of <b>2% to 6%</b>, set by the central government under <b>Section 45ZA</b> of the RBI Act. Renewed in <b>March 2026</b> for <b>April 2026 – March 2031</b>.",
     "If inflation stays outside the band for <b>three consecutive quarters</b>, the RBI must write to the government explaining why and what it will do.",
     "Latest: CPI inflation was <b>6.09% in October 2026</b> (food inflation near 9%), breaching the 6% upper limit; the RBI had already raised the repo rate in October.")
+ h("How inflation is controlled")
+ table(["Tool", "Who", "How"],
  ["<b>Monetary policy</b>", "RBI", "Raise the repo rate, CRR or SLR; sell bonds (OMO) → less money and costlier loans → lower demand"],
  ["<b>Fiscal policy</b>", "Government", "Cut spending, raise taxes, reduce the fiscal deficit"],
  ["Supply-side steps", "Government", "Release buffer stocks, cut import duty, ban exports (onion, wheat), stock limits on traders"])
+ note("Monthly inflation figures change every month. CPI is released by MoSPI around the 12th, WPI by the Commerce Ministry around the 14th.")
+ trap("The RBI's target uses <b>CPI-Combined</b>, not WPI and not CPI-IW. WPI is compiled by the <b>Commerce Ministry</b>, CPI by <b>MoSPI</b>, CPI-IW by the <b>Labour Bureau</b>. WPI has no services.")
)),
]
