from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 8 — Taxation"
NAV = "Taxation"

SECTIONS = [

S("e-tax", "Types of Taxes and Income Tax", (
plain("A <b>tax</b> is a compulsory payment to the government with no direct service in return. Article <b>265</b>: no tax can be levied or collected except by authority of <b>law</b>.")
+ table(["", "Direct tax", "Indirect tax"],
  ["Who bears it", "The person who pays it (burden cannot be shifted)", "Paid by the seller but <b>passed on</b> to the buyer"],
  ["Examples", "<b>Income tax</b>, <b>corporate tax</b>, securities transaction tax, capital gains tax", "<b>GST</b>, customs duty, excise on petrol and liquor, stamp duty"],
  ["Nature", "Usually <b>progressive</b>", "Usually <b>regressive</b> (poor and rich pay the same rate)"],
  ["Board", "<b>CBDT</b> (Central Board of Direct Taxes)", "<b>CBIC</b> (Central Board of Indirect Taxes and Customs)"])
+ ul("Both boards were created under the <b>Central Boards of Revenue Act, 1963</b>, in the Department of Revenue.",
     "<b>Progressive</b>: rate rises with income (income tax). <b>Proportional</b>: same rate for all. <b>Regressive</b>: takes a bigger share of a poor person's income.",
     "Adam Smith's <b>canons of taxation</b>: equity, certainty, convenience, economy.",
     "<b>Tax buoyancy</b>: how much tax revenue grows when GDP grows (includes rate changes). <b>Tax elasticity</b>: the same, but without rate changes.",
     "<b>Cess</b> — a tax for a specific purpose (Health and Education Cess 4%). <b>Surcharge</b> — a tax on tax for high incomes. Neither is shared with states.",
     "Abolished taxes: estate duty (1985), gift tax (1998), wealth tax (2015), dividend distribution tax (2020).")
+ h("Income tax")
+ ul("The <b>Income-tax Act, 2025</b> replaced the Income-tax Act, 1961 from <b>1 April 2026</b>. It is shorter and uses a single <b>'tax year'</b> in place of 'previous year' and 'assessment year'.",
     "The <b>new regime</b> is the default (since 2023-24); the old regime with deductions (80C etc.) is optional.",
     "Since Budget 2025: <b>no income tax up to ₹12 lakh</b> a year under the new regime (₹12.75 lakh for salaried people, with the ₹75,000 standard deduction), through a rebate. Budget 2026 left the rates unchanged.")
+ table(["Income (new regime)", "Rate"],
  ["Up to ₹4 lakh", "Nil"], ["₹4–8 lakh", "5%"], ["₹8–12 lakh", "10%"], ["₹12–16 lakh", "15%"],
  ["₹16–20 lakh", "20%"], ["₹20–24 lakh", "25%"], ["Above ₹24 lakh", "30%"])
+ ul("<b>Corporate tax</b> (2019): <b>22%</b> for companies giving up exemptions; 15% for new manufacturing companies (for those that began by March 2024).",
     "<b>TDS</b> (tax deducted at source) and <b>TCS</b> (tax collected at source). <b>PAN</b> is issued by the Income Tax Department.",
     "<b>Direct tax</b> collections now exceed indirect tax collections at the Centre.")
+ trap("Income tax is levied by the <b>Centre</b> (Union List), but the money is shared with the states. Agricultural income is <b>exempt</b> from central income tax — only states can tax it. Cesses and surcharges are <b>not</b> shared with states.")
)),

S("e-gst", "GST and the Finance Commission", (
plain("<b>GST (Goods and Services Tax)</b> replaced a tangle of central and state taxes with one tax on the supply of goods and services. It is a <b>destination-based</b> tax: it goes to the state where the goods are consumed, not where they are made.")
+ table(["Fact", "Detail"],
  ["Idea", "<b>Kelkar Task Force</b> (2003); announced in the 2006-07 Budget (P. Chidambaram); Empowered Committee of state FMs (first chair Asim Dasgupta)"],
  ["Constitutional basis", "<b>101st Amendment Act, 2016</b> (122nd Amendment Bill); first state to ratify: <b>Assam</b>"],
  ["Launched", "Midnight of <b>30 June – 1 July 2017</b>; 1 July is GST Day"],
  ["New articles", "<b>246A</b> (Centre and states can both levy GST), <b>269A</b> (IGST on inter-state trade), <b>279A</b> (GST Council)"],
  ["<b>GST Council</b>", "Chair: <b>Union Finance Minister</b>; members: MoS Finance and state finance ministers. Centre has 1/3 of the votes, states 2/3; decisions need a <b>3/4 majority</b>"],
  ["Parts", "<b>CGST</b> (Centre) + <b>SGST / UTGST</b> (state) on sales within a state; <b>IGST</b> on sales between states and imports"],
  ["Technology", "<b>GSTN</b> (GST Network) runs the IT system; e-way bills for moving goods; GST Appellate Tribunal for disputes"])
+ h("Rates — 'GST 2.0' (from 22 September 2025)")
+ table(["Slab", "Covers"],
  ["Nil", "Fresh food, milk, health and life insurance for individuals, many essential items"],
  ["<b>5%</b>", "Daily-use and essential goods (merit rate)"],
  ["<b>18%</b>", "Most other goods and services (standard rate)"],
  ["<b>40%</b>", "Luxury and 'sin' goods — tobacco products, pan masala, aerated drinks, large cars"],
  ["Special", "3% gold and jewellery; 0.25% rough diamonds"])
+ ul("The earlier 12% and 28% slabs were removed; the <b>compensation cess</b> (to make good states' losses for the first years) <b>ended on 1 February 2026</b>. Tobacco and pan masala now pay 40% GST plus a separate central excise duty or the Health Security se National Security Cess (laws of December 2025).",
     "<b>Outside GST</b>: alcohol for drinking (permanently, by the Constitution); petrol, diesel, crude oil, natural gas and aviation turbine fuel (until the GST Council decides); electricity; stamp duty.",
     "Taxes merged into GST: central excise (mostly), service tax, VAT, entry tax, octroi, luxury and entertainment tax (mostly).",
     "<b>Input tax credit</b>: tax paid on inputs is subtracted from tax on output, ending 'tax on tax' (cascading).")
+ h("Finance Commission (Article 280)")
+ ul("Set up by the President every <b>5 years</b> to recommend how central taxes are shared: <b>vertical</b> (Centre vs all states) and <b>horizontal</b> (among the states). A chair + 4 members.",
     "1st Finance Commission: <b>K.C. Neogy</b> (1951). 14th: Y.V. Reddy (42%). 15th: <b>N.K. Singh</b> (41%, 2021–26).",
     "<b>16th: Arvind Panagariya</b>, for <b>2026–31</b>. Kept the states' share at <b>41%</b> (states had asked for 50%). Added each state's <b>contribution to GDP</b> as a new criterion; no revenue-deficit grants. Accepted by the Centre in Budget 2026-27.")
+ trap("GST came through the <b>101st</b> Amendment (2016), not the 122nd — 122 was the bill number. The GST Council is chaired by the <b>Union Finance Minister</b>, not the PM. Alcohol for human consumption is outside GST by the <b>Constitution</b>; petrol is outside only until the Council decides.")
)),
]
