from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 6 — Reserve Bank of India"
NAV = "RBI"

CORRIDOR_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="RBI policy corridor: MSF and Bank Rate 5.75 per cent at the top, repo rate 5.50 per cent in the middle, standing deposit facility 5.25 per cent at the bottom">
  <rect class="d-box" x="40" y="20" width="420" height="210" rx="8"/>
  <text class="d-label" x="250" y="44" text-anchor="middle">The policy corridor (as of Nov 2026)</text>
  <path class="d-line" d="M80 80 L420 80"/>
  <text class="d-label" x="90" y="72">MSF rate = Bank Rate</text>
  <text class="d-mono" x="410" y="72" text-anchor="end">5.75%</text>
  <text class="d-sub" x="90" y="98">ceiling: banks borrow overnight from the RBI in an emergency</text>
  <rect class="d-fill-accent" x="80" y="118" width="340" height="40" rx="6"/><rect class="d-box-accent" x="80" y="118" width="340" height="40" rx="6"/>
  <text class="d-accent-text" x="95" y="143">Repo rate (policy rate)</text>
  <text class="d-mono" x="410" y="143" text-anchor="end">5.50%</text>
  <path class="d-line" d="M80 190 L420 190"/>
  <text class="d-label" x="90" y="182">Standing Deposit Facility</text>
  <text class="d-mono" x="410" y="182" text-anchor="end">5.25%</text>
  <text class="d-sub" x="90" y="208">floor: banks park surplus money with the RBI, no collateral</text>
  <rect class="d-box" x="500" y="20" width="220" height="95" rx="8"/>
  <text class="d-label" x="610" y="46" text-anchor="middle">CRR — 3%</text>
  <text class="d-sub" x="610" y="66" text-anchor="middle">cash kept with the RBI</text>
  <text class="d-sub" x="610" y="84" text-anchor="middle">no interest paid</text>
  <rect class="d-box" x="500" y="135" width="220" height="95" rx="8"/>
  <text class="d-label" x="610" y="161" text-anchor="middle">SLR — 18%</text>
  <text class="d-sub" x="610" y="181" text-anchor="middle">kept by the bank itself</text>
  <text class="d-sub" x="610" y="199" text-anchor="middle">gold, cash, govt securities</text>
</svg>
<figcaption>The repo rate sits in the middle of a corridor 0.25 percentage points wide on each side. Raising these rates or the reserve ratios <b>sucks money out</b> (fights inflation); cutting them <b>pumps money in</b> (supports growth). Rates change at MPC meetings — check the latest.</figcaption>
</figure>
"""

SECTIONS = [

S("e-rbi", "The RBI: History and Functions", (
plain("The <b>Reserve Bank of India</b> is India's <b>central bank</b>. It prints the currency, controls how much money flows in the economy, keeps prices stable, regulates banks and manages the country's foreign-exchange reserves.",
      analogy="Ordinary banks are the shops; the RBI is the wholesaler that supplies them money, sets the price of money (the interest rate) and inspects their books.")
+ table(["Fact", "Detail"],
  ["Set up", "<b>1 April 1935</b> under the <b>RBI Act, 1934</b>, on the advice of the <b>Hilton Young Commission</b> (1926)"],
  ["Headquarters", "First Calcutta; moved to <b>Mumbai</b> in 1937"],
  ["Nationalised", "<b>1 January 1949</b>"],
  ["First Governor", "Sir <b>Osborne Smith</b>; first Indian Governor <b>C.D. Deshmukh</b> (1943)"],
  ["Only Governor to become PM", "<b>Dr Manmohan Singh</b> (Governor 1982–85)"],
  ["Present Governor", "<b>Sanjay Malhotra</b> (26th, since December 2024); four Deputy Governors"],
  ["Run by", "Central Board of Directors — Governor, up to 4 Deputy Governors and directors appointed by the Centre"],
  ["Emblem", "A <b>tiger</b> and a <b>palm tree</b>"],
  ["Accounting year", "April–March (since 2020-21; was July–June)"])
+ h("Functions")
+ table(["Role", "What it means"],
  ["<b>Issuer of currency</b>", "Sole right to issue banknotes (Section 22). Exception: the <b>₹1 note</b> and all <b>coins</b> are issued by the <b>Government</b> (Finance Ministry); the RBI only distributes them"],
  ["<b>Banker to the government</b>", "Keeps the Centre's and states' accounts; manages government borrowing (public debt)"],
  ["<b>Banker's bank</b>", "Banks keep reserves with it; <b>lender of last resort</b> in a crisis"],
  ["<b>Monetary authority</b>", "Sets the repo rate and other tools to keep inflation near target"],
  ["<b>Regulator of banks</b>", "Licenses, inspects and can supersede banks (Banking Regulation Act, 1949); also NBFCs"],
  ["<b>Custodian of forex</b>", "Manages foreign-exchange reserves and the rupee's exchange rate (FEMA, 1999)"],
  ["Payment systems", "Regulates them under the Payment and Settlement Systems Act, 2007"],
  ["Developmental", "Financial inclusion, priority sector lending, financial literacy"])
+ h("Currency facts")
+ ul("Note issue follows the <b>Minimum Reserve System</b> (since 1957): the RBI must hold at least <b>₹200 crore</b> of gold and foreign assets, of which ₹115 crore in gold.",
     "Notes are printed at <b>Nashik</b> and <b>Dewas</b> (government's SPMCIL) and at <b>Mysuru</b> and <b>Salboni</b> (RBI's own company). Coins are minted at Mumbai, Hyderabad, Kolkata and Noida. Security paper comes from Narmadapuram (Hoshangabad) and Mysuru.",
     "<b>Demonetisation</b>: 1946, 1978 and <b>8 November 2016</b> (old ₹500 and ₹1,000 notes). The ₹2,000 note was <b>withdrawn from circulation</b> in May 2023 but is still legal tender.",
     "Currency notes carry the <b>Governor's</b> signature; the ₹1 note carries the <b>Finance Secretary's</b>.")
+ h("Money supply")
+ table(["Measure", "Made of", "Remember"],
  ["M0 (reserve money)", "Currency in circulation + bankers' deposits with the RBI + other deposits with the RBI", "'High-powered money'"],
  ["M1 (narrow money)", "Currency with the public + demand deposits + other deposits with the RBI", "Most liquid"],
  ["M2", "M1 + savings deposits with post offices", ""],
  ["M3 (broad money)", "M1 + <b>time (fixed) deposits</b> with banks", "Most commonly used measure"])
+ trap("The ₹1 note is issued by the <b>Government of India</b>, not the RBI, and is signed by the <b>Finance Secretary</b>. Coins are also the government's. The RBI was a <b>private shareholders' bank</b> until it was nationalised in 1949.")
)),

S("e-monetary", "Monetary Policy: Tools and the MPC", (
plain("<b>Monetary policy</b> is how the RBI controls the amount and cost of money. To fight inflation it makes money <b>dearer and scarcer</b> ('tightening' or 'hawkish'); to support growth it makes money <b>cheaper and more plentiful</b> ('easing' or 'dovish').")
+ CORRIDOR_SVG
+ h("Quantitative tools")
+ table(["Tool", "Meaning", "To fight inflation"],
  ["<b>Repo rate</b>", "Rate at which the RBI lends to banks overnight against government securities. The main <b>policy rate</b>", "Raise"],
  ["Reverse repo rate", "Rate the RBI pays banks for parking money (against securities). Replaced as the floor by the SDF in 2022 and now hardly used", "Raise"],
  ["<b>Standing Deposit Facility (SDF)</b>", "Banks park surplus funds with the RBI <b>without</b> collateral; floor of the corridor (repo − 0.25)", "Raise"],
  ["<b>Marginal Standing Facility (MSF)</b>", "Emergency overnight borrowing, even by dipping into SLR securities; ceiling of the corridor (repo + 0.25)", "Raise"],
  ["<b>Bank Rate</b>", "Long-term lending rate to banks without securities; now set equal to MSF; used for penalties", "Raise"],
  ["<b>CRR</b> (Cash Reserve Ratio)", "Share of deposits banks keep as <b>cash with the RBI</b>; earns no interest", "Raise"],
  ["<b>SLR</b> (Statutory Liquidity Ratio)", "Share of deposits banks keep <b>themselves</b> in gold, cash or approved securities (Banking Regulation Act; ceiling 40%)", "Raise"],
  ["<b>Open Market Operations (OMO)</b>", "RBI buys or sells government securities", "<b>Sell</b> (absorbs money)"],
  ["LAF (Liquidity Adjustment Facility)", "Umbrella for repo, reverse repo, SDF and variable-rate repo auctions (since 2000)", ""],
  ["Market Stabilisation Scheme (2004)", "Special bonds to soak up excess money from large foreign inflows", ""])
+ h("Qualitative tools")
+ ul("<b>Margin requirement</b> — the gap between the value of the security and the loan given against it.",
     "<b>Moral suasion</b> — persuading banks through meetings and letters.",
     "Selective credit control, credit rationing and direct action against a bank.")
+ h("Monetary Policy Committee (MPC)")
+ ul("Created in <b>2016</b> by amending the RBI Act (Finance Act, 2016; Section 45ZB). First meeting October 2016.",
     "<b>6 members</b>: 3 from the RBI (Governor as chair, a Deputy Governor, one more RBI officer) + <b>3 external</b> members appointed by the Centre for 4 years.",
     "Meets at least <b>4 times</b> a year (in practice 6); quorum 4; each member one vote; the <b>Governor has a casting vote</b> in a tie.",
     "Decides only the <b>repo rate</b> (and its stance); CRR and SLR are decided by the RBI itself.")
+ h("Recent path of the repo rate")
+ table(["When", "Repo rate"],
  ["Feb 2023 – Jan 2025", "6.50% (held)"], ["Feb 2025 → June 2025", "Cut to 6.25%, 6.00%, then 5.50%"],
  ["Dec 2025", "Cut to 5.25%; CRR cut to <b>3%</b> in stages (Sept–Nov 2025)"],
  ["Aug 2026", "5.25% held (neutral stance)"],
  ["<b>Oct 2026</b>", "<b>Raised to 5.50%</b> (stance: calibrated tightening) as inflation rose; SDF 5.25%, MSF and Bank Rate 5.75%"])
+ note("Rates as of November 2026. The next MPC meeting is in early December 2026; check the RBI website for the latest repo rate.")
+ key("All rates go the same way to fight inflation: <b>raise</b> repo, SDF, MSF, Bank Rate, CRR, SLR; <b>sell</b> bonds in OMO. Corridor: <b>SDF = repo − 0.25</b>, <b>MSF = Bank Rate = repo + 0.25</b>.")
+ trap("CRR money stays <b>with the RBI</b>; SLR assets stay <b>with the bank</b>. The MPC sets the <b>repo rate</b> only — not CRR or SLR. In OMO, the RBI <b>buying</b> bonds <b>injects</b> money.")
)),
]
