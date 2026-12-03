from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 7 — Budget"
NAV = "Budget"

DEFICIT_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="How the deficits relate: fiscal deficit equals borrowing; primary deficit is fiscal deficit minus interest; revenue deficit is the part of borrowing spent on day-to-day costs">
  <text class="d-label" x="40" y="34">Total spending</text>
  <rect class="d-box" x="200" y="16" width="520" height="30" rx="4"/>
  <text class="d-sub" x="460" y="36" text-anchor="middle">revenue spending + capital spending</text>
  <text class="d-label" x="40" y="84">Money in (not borrowed)</text>
  <rect class="d-box" x="200" y="66" width="340" height="30" rx="4"/>
  <text class="d-sub" x="370" y="86" text-anchor="middle">revenue receipts + non-debt capital receipts</text>
  <rect class="d-fill-accent" x="540" y="66" width="180" height="30" rx="4"/><rect class="d-box-accent" x="540" y="66" width="180" height="30" rx="4"/>
  <text class="d-accent-text" x="630" y="86" text-anchor="middle">Fiscal deficit</text>
  <text class="d-label" x="40" y="134">Fiscal deficit split</text>
  <rect class="d-box" x="540" y="116" width="70" height="30" rx="4"/>
  <text class="d-sub" x="575" y="136" text-anchor="middle">interest</text>
  <rect class="d-box" x="610" y="116" width="110" height="30" rx="4"/>
  <text class="d-sub" x="665" y="136" text-anchor="middle">primary deficit</text>
  <path class="d-dash" d="M540 96 L540 116"/><path class="d-dash" d="M720 96 L720 116"/>
  <text class="d-mono" x="40" y="186">Fiscal deficit  = total spending − (revenue receipts + non-debt capital receipts) = borrowing</text>
  <text class="d-mono" x="40" y="206">Primary deficit = fiscal deficit − interest payments</text>
  <text class="d-mono" x="40" y="226">Revenue deficit = revenue spending − revenue receipts</text>
</svg>
<figcaption>The <b>fiscal deficit</b> is what the government must <b>borrow</b> to cover the gap. Take away the interest on old loans and what is left — the <b>primary deficit</b> — is new borrowing caused by this year's policies alone.</figcaption>
</figure>
"""

SECTIONS = [

S("e-budget", "The Budget: Receipts and Spending", (
plain("The <b>Union Budget</b> is the government's statement of expected income and spending for the next financial year (1 April to 31 March). The Constitution calls it the <b>Annual Financial Statement</b> (Article 112); the word 'budget' does not appear in it.")
+ h("Budget facts")
+ table(["Fact", "Detail"],
  ["Prepared by", "<b>Budget Division, Department of Economic Affairs</b>, Finance Ministry"],
  ["Presented on", "<b>1 February</b> since 2017 (before that, the last working day of February). Time moved from 5 pm to <b>11 am</b> in 1999 (Yashwant Sinha)"],
  ["Railway Budget", "Merged with the Union Budget in <b>2017</b> (Bibek Debroy committee)"],
  ["First budget (British India)", "<b>James Wilson</b>, 7 April 1860"],
  ["First budget of independent India", "<b>R.K. Shanmukham Chetty</b>, 26 November 1947"],
  ["First woman to present", "<b>Indira Gandhi</b> (1970, as PM holding Finance)"],
  ["First full-time woman Finance Minister", "<b>Nirmala Sitharaman</b> — Budget 2026-27 was her <b>9th in a row</b>"],
  ["Most budgets overall", "<b>Morarji Desai</b> (10)"],
  ["Economic Survey", "Prepared by the <b>Chief Economic Adviser</b>; tabled the day before the Budget"],
  ["Paperless", "Since 2021 (Union Budget mobile app)"])
+ h("Articles and steps in Parliament")
+ table(["Step", "Article"],
  ["Budget presented (Annual Financial Statement)", "112"], ["General discussion, then voting on <b>Demands for Grants</b> (Lok Sabha only)", "113"],
  ["<b>Appropriation Bill</b> — permission to withdraw money from the Consolidated Fund", "114"],
  ["<b>Finance Bill</b> — tax proposals (a money bill)", "110"],
  ["<b>Vote on account</b> — money for a few months before the full Budget passes (common in election years with an 'interim budget')", "116"],
  ["Supplementary, additional and excess grants", "115"])
+ ul("<b>Cut motions</b> (on a demand for grants): <b>policy cut</b> (reduce to ₹1 — disapproves the policy), <b>economy cut</b> (reduce by a stated amount), <b>token cut</b> (reduce by ₹100 — a specific grievance).",
     "<b>Guillotine</b>: on the last day, all remaining demands are put to vote together without discussion.")
+ h("Receipts and spending")
+ table(["", "Revenue (does not create assets or debts)", "Capital (creates assets or debts)"],
  ["<b>Receipts</b>", "<b>Tax</b> (income tax, corporate tax, GST, customs) + <b>non-tax</b> (RBI dividend, interest received, fees, PSU dividends)", "<b>Borrowings</b> (debt) + <b>non-debt</b>: recovery of loans, <b>disinvestment</b>"],
  ["<b>Spending</b>", "Interest, salaries, pensions, <b>subsidies</b> (food, fertiliser), grants to states, defence running costs", "Building roads, railways, defence equipment; loans to states and PSUs"])
+ ul("<b>Interest payments</b> are the largest single item of spending — roughly a quarter of the total.",
     "<b>Capital expenditure</b> (capex) builds future growth; the government has raised it every year since 2020.")
+ h("Types of budgets")
+ table(["Type", "Meaning"],
  ["<b>Zero-based budgeting</b>", "Every item justified from zero each year, not just last year + a bit (Peter Pyhrr, USA)"],
  ["<b>Outcome budget</b>", "Links money to results achieved (India since 2005)"],
  ["Performance budget", "Links money to work done"],
  ["<b>Gender budget</b>", "Shows money for women (India since 2005-06)"],
  ["Green budget", "Shows environmental impact"],
  ["Interim budget", "Before a general election; a vote on account until the new government's budget"])
+ trap("The Budget is in <b>Article 112</b>, called the 'Annual Financial Statement'. Demands for grants are voted only in the <b>Lok Sabha</b>. Disinvestment money is a <b>capital receipt</b>; the RBI's dividend is a <b>non-tax revenue receipt</b>.")
)),

S("e-deficits", "Deficits, FRBM and Budget 2026-27", (
plain("A <b>deficit</b> means spending more than you earn. Some borrowing is fine if it builds roads and factories; borrowing to pay salaries and interest is a warning sign.")
+ DEFICIT_SVG
+ table(["Deficit", "Formula", "Shows"],
  ["<b>Fiscal deficit</b>", "Total spending − (revenue receipts + non-debt capital receipts)", "Total borrowing needed — the most watched number"],
  ["<b>Revenue deficit</b>", "Revenue spending − revenue receipts", "Borrowing to meet day-to-day costs (bad sign)"],
  ["Effective revenue deficit", "Revenue deficit − grants to states for creating capital assets", "A truer revenue deficit (introduced 2011-12)"],
  ["<b>Primary deficit</b>", "Fiscal deficit − interest payments", "Borrowing for this year's needs, excluding old debt"],
  ["Budget deficit (old)", "Total spending − total receipts", "No longer used in India"],
  ["Monetised deficit", "Part of the deficit funded by the RBI printing money", "Ended in 1997 (ad hoc treasury bills stopped)"])
+ h("Fiscal rules")
+ ul("<b>FRBM Act, 2003</b> (Fiscal Responsibility and Budget Management) — aimed at a fiscal deficit of <b>3% of GDP</b> and an end to the revenue deficit.",
     "<b>N.K. Singh Committee</b> (2017) — use <b>debt</b> as the main anchor: general government debt 60% of GDP (Centre 40%, states 20%).",
     "From 2026-27 the Centre's anchor is <b>debt-to-GDP</b>: about <b>50% (±1%) by March 2031</b>, instead of a yearly deficit target.",
     "<b>Escape clause</b>: deficit targets can be relaxed for war, national calamity or a sharp fall in growth.")
+ h("Budget 2026-27 at a glance (presented 1 Feb 2026)")
+ table(["Item", "Figure"],
  ["Fiscal deficit", "<b>4.3%</b> of GDP (2025-26 revised: 4.4%)"],
  ["Revenue deficit", "1.5% of GDP"],
  ["Capital expenditure", "<b>₹12.2 lakh crore</b> (2025-26: ₹11.2 lakh crore)"],
  ["Total spending", "About ₹53.5 lakh crore"],
  ["Centre's debt", "About 55.6% of GDP"],
  ["Income tax", "No change in tax rates; the new <b>Income-tax Act, 2025</b> took effect on 1 April 2026"],
  ["States' share of central taxes", "<b>41%</b> — 16th Finance Commission accepted (2026–31)"])
+ note("Budget figures are 'budget estimates' (BE); they are revised the next year (RE) and finalised later (actuals). The 2027-28 Budget is due on 1 February 2027.")
+ key("Fiscal deficit = borrowing. Primary deficit = fiscal deficit − interest. If the primary deficit is zero, all borrowing is only to pay interest on old debt.")
+ trap("<b>Fiscal deficit − interest = primary deficit</b> (not revenue deficit). Revenue deficit compares only <b>revenue</b> items. Disinvestment proceeds <b>reduce</b> the fiscal deficit because they are non-debt capital receipts.")
)),
]
