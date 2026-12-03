from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 7 — Election Commission and Elections"
NAV = "Elections"

SECTIONS = [

S("p-eci", "The Election Commission of India (Articles 324–329)", (
plain("The Election Commission is an independent constitutional body that runs elections to <b>Parliament</b>, <b>state legislatures</b> and the offices of <b>President</b> and <b>Vice-President</b>. Local body elections (panchayats, municipalities) are run by separate <b>State Election Commissions</b> (Art. 243K, 243ZA).")
+ table(["Point", "Detail"],
  ["Set up", "<b>25 Jan 1950</b> — so 25 January is <b>National Voters' Day</b> (since 2011)"],
  ["Article", "<b>324</b> — superintendence, direction and control of elections"],
  ["Members", "Chief Election Commissioner (CEC) + 2 Election Commissioners. Single-member until 1989; multi-member permanently since <b>1993</b>"],
  ["Appointment", "By the President on the recommendation of a selection committee: the <b>Prime Minister</b>, the <b>Leader of the Opposition</b> in the Lok Sabha and a <b>Union Cabinet minister</b> chosen by the PM — under the <b>CEC and Other ECs Act, 2023</b> (after the Supreme Court's Anoop Baranwal judgment)"],
  ["Term", "<b>6 years or till age 65</b>, whichever is earlier"],
  ["Removal", "CEC: like a Supreme Court judge. Other ECs: by the President on the CEC's recommendation"],
  ["Decisions", "By majority"],
  ["First CEC", "<b>Sukumar Sen</b> — ran the first general election (1951–52)"],
  ["CEC now", "<b>Gyanesh Kumar</b> (since Feb 2025)"])
+ h("What it does")
+ ul("Prepares <b>electoral rolls</b>; issues voter ID (<b>EPIC</b>, introduced under CEC <b>T.N. Seshan</b>, 1993).",
     "Fixes the election schedule; enforces the <b>Model Code of Conduct</b> (a voluntary code, not a law; first used in Kerala, 1960).",
     "Recognises political parties and gives symbols. There are <b>6 national parties</b> (2023 review): BJP, INC, BSP, CPI(M), AAP, NPP.",
     "Advises the President/Governor on disqualification of members (Art. 103, 192).")
+ h("Election facts")
+ ul("<b>Universal adult franchise</b> (Art. 326); voting age lowered from <b>21 to 18</b> by the <b>61st Amendment</b> (1988, in force 1989).",
     "Laws: <b>Representation of the People Act 1950</b> (seats, electoral rolls) and <b>1951</b> (conduct of elections, disqualifications, offences).",
     "<b>EVMs</b>: first used in 1982 (Paravur, Kerala); in all constituencies since the <b>2004</b> Lok Sabha election. <b>VVPAT</b> first used in 2013 (Noksen, Nagaland). <b>NOTA</b> since 2013 (PUCL judgment).",
     "<b>Delimitation Commission</b>: redraws constituency boundaries; its orders cannot be challenged in court. Delimitation is frozen until after the first census after 2026.",
     "Electoral bonds (2018) were <b>struck down</b> by the Supreme Court in <b>Feb 2024</b> (ADR case).",
     "'One Nation, One Election' — the 129th Constitution Amendment Bill (Dec 2024) was sent to a Joint Parliamentary Committee.")
+ h("Anti-defection law (Tenth Schedule)")
+ ul("Added by the <b>52nd Amendment (1985)</b> under Rajiv Gandhi.",
     "A member is disqualified if they voluntarily give up party membership, or vote against the party whip. An independent who joins a party, or a nominated member who joins one after 6 months, is also disqualified.",
     "Exception: a <b>merger</b> backed by <b>2/3</b> of the legislature party. The old exception for a 1/3 'split' was removed by the <b>91st Amendment (2003)</b>.",
     "The <b>Speaker/Chairman</b> decides; the decision can be reviewed by courts (<b>Kihoto Hollohan, 1992</b>).")
+ trap("The ECI does <b>not</b> conduct panchayat or municipal elections — State Election Commissions do. The CEC can be removed only like a Supreme Court judge, but the other Election Commissioners can be removed on the CEC's recommendation.")
)),
]

AMEND_PART = "Part 8 — Constitutional Amendments"
AMEND_NAV = "Amendments"

AMEND_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 190" role="img" aria-label="Three ways to amend the Constitution">
  <rect class="d-box" x="20" y="20" width="230" height="150" rx="8"/>
  <text class="d-label" x="135" y="44" text-anchor="middle">1. Simple majority</text>
  <text class="d-sub" x="135" y="62" text-anchor="middle">like an ordinary law</text>
  <text class="d-sub" x="135" y="80" text-anchor="middle">NOT counted under Art. 368</text>
  <text class="d-mono" x="135" y="108" text-anchor="middle">new states (Art. 2–4)</text>
  <text class="d-mono" x="135" y="126" text-anchor="middle">citizenship · quorum</text>
  <text class="d-mono" x="135" y="144" text-anchor="middle">salaries · 2nd Schedule</text>
  <rect class="d-box" x="265" y="20" width="230" height="150" rx="8"/>
  <text class="d-label" x="380" y="44" text-anchor="middle">2. Special majority</text>
  <text class="d-sub" x="380" y="62" text-anchor="middle">majority of total membership</text>
  <text class="d-sub" x="380" y="80" text-anchor="middle">+ 2/3 present and voting</text>
  <text class="d-mono" x="380" y="108" text-anchor="middle">Fundamental Rights</text>
  <text class="d-mono" x="380" y="126" text-anchor="middle">Directive Principles</text>
  <text class="d-mono" x="380" y="144" text-anchor="middle">most other provisions</text>
  <rect class="d-fill-accent" x="510" y="20" width="230" height="150" rx="8"/><rect class="d-box-accent" x="510" y="20" width="230" height="150" rx="8"/>
  <text class="d-accent-text" x="625" y="44" text-anchor="middle">3. Special + states</text>
  <text class="d-sub" x="625" y="62" text-anchor="middle">special majority, then</text>
  <text class="d-sub" x="625" y="80" text-anchor="middle">half the state legislatures</text>
  <text class="d-mono" x="625" y="108" text-anchor="middle">President's election</text>
  <text class="d-mono" x="625" y="126" text-anchor="middle">SC/HCs · 7th Schedule</text>
  <text class="d-mono" x="625" y="144" text-anchor="middle">GST Council · Art. 368</text>
</svg>
<figcaption>Rigid where it matters, flexible elsewhere. Federal features need the states' consent (third box); the special majority is needed in <b>each House separately</b> — there is no joint sitting for amendments.</figcaption>
</figure>
"""

AMEND_SECTIONS = [

S("p-amend-process", "How the Constitution Is Amended (Article 368)", (
plain("The Constitution can be changed, but some parts are harder to change than others. Article 368 (Part XX) sets out the procedure; the idea came from <b>South Africa</b>.")
+ AMEND_SVG
+ ul("An amendment bill can start in <b>either House</b>, by a minister or a private member; no prior permission of the President is needed.",
     "Each House must pass it <b>separately</b> by a special majority; if they disagree, the bill fails (<b>no joint sitting</b>).",
     "The President <b>must</b> give assent (24th Amendment, 1971) — no veto.",
     "State legislatures cannot start an amendment (except to ask for creating or abolishing a Legislative Council, Art. 169).",
     "Limit: Parliament cannot change the <b>basic structure</b> (Kesavananda Bharati, 1973). Basic features named by courts include the supremacy of the Constitution, secularism, federalism, separation of powers, judicial review, free and fair elections, rule of law, parliamentary system.")
+ trap("Creating a new state (Art. 3) needs only a <b>simple majority</b> and is <b>not</b> an amendment under Art. 368, even though it changes the First Schedule.")
)),

S("p-amendments", "Important Amendments", (
table(["Amendment", "Year", "What it did"],
  ["<b>1st</b>", "1951", "Added the <b>Ninth Schedule</b>; new limits on free speech (public order, friendly relations with foreign states, incitement); Art. 15(4) for backward classes"],
  ["<b>7th</b>", "1956", "<b>Reorganised states on linguistic lines</b> (14 states, 6 UTs); ended Part A/B/C/D states; common High Courts"],
  ["10th / 12th / 14th", "1961 / 1962 / 1962", "Added Dadra &amp; Nagar Haveli / Goa, Daman &amp; Diu / Puducherry"],
  ["<b>24th</b>", "1971", "Parliament can amend any part including Fundamental Rights; President <b>must</b> assent to amendment bills"],
  ["26th", "1971", "Abolished <b>privy purses</b> of former princes"],
  ["36th", "1975", "<b>Sikkim</b> became a full state"],
  ["<b>42nd</b>", "1976", "'<b>Mini-Constitution</b>': added socialist, secular, integrity to the Preamble; <b>Fundamental Duties</b>; new DPSPs; moved 5 subjects (education, forests, weights and measures, protection of wild animals, administration of justice) from the State to the <b>Concurrent List</b>; ministers' advice binding on the President; tribunals"],
  ["<b>44th</b>", "1978", "Removed the <b>right to property</b> from Fundamental Rights (Art. 300A); 'armed rebellion' in place of 'internal disturbance'; Cabinet's written advice needed for emergency; Art. 20–21 cannot be suspended; President can return advice once"],
  ["<b>52nd</b>", "1985", "<b>Anti-defection law</b> (Tenth Schedule)"],
  ["<b>61st</b>", "1988", "Voting age <b>21 → 18</b>"],
  ["69th", "1991", "Delhi became the National Capital Territory with an Assembly (Art. 239AA)"],
  ["<b>73rd</b>", "1992", "<b>Panchayati Raj</b> (Part IX, 11th Schedule) — in force <b>24 April 1993</b> (National Panchayati Raj Day)"],
  ["<b>74th</b>", "1992", "<b>Municipalities</b> (Part IX-A, 12th Schedule)"],
  ["<b>86th</b>", "2002", "<b>Right to Education</b> (Art. 21A), Fundamental Duty 51A(k), new Art. 45"],
  ["<b>91st</b>", "2003", "Council of Ministers capped at <b>15%</b> of the House; removed the 'split' exception in anti-defection"],
  ["97th", "2011", "<b>Co-operative societies</b> (Part IX-B, Art. 19(1)(c), Art. 43B)"],
  ["99th", "2014", "<b>NJAC</b> for judges' appointments — struck down in 2015"],
  ["100th", "2015", "<b>India–Bangladesh land boundary</b> agreement (exchange of enclaves)"],
  ["<b>101st</b>", "2016", "<b>GST</b> (Art. 246A, 269A, 279A — GST Council)"],
  ["102nd", "2018", "Constitutional status for the <b>National Commission for Backward Classes</b> (Art. 338B)"],
  ["<b>103rd</b>", "2019", "<b>10% EWS reservation</b> (Art. 15(6), 16(6)); upheld in 2022"],
  ["104th", "2019", "Extended SC/ST seat reservation to 2030; ended Anglo-Indian nominations"],
  ["105th", "2021", "Restored states' power to list socially and educationally backward classes"],
  ["<b>106th</b>", "2023", "<b>Women's reservation</b> — one-third of seats in the Lok Sabha, state Assemblies and the Delhi Assembly (Nari Shakti Vandan Adhiniyam); takes effect after the next census and delimitation"])
+ note("The <b>106th</b> is still the latest amendment (as of Nov 2026); it was brought into force on 16 April 2026, but the women's quota itself waits for the next census and delimitation. The <b>131st Amendment Bill (2026)</b> — to enlarge the Lok Sabha to up to 850 seats so the quota could start in 2029 — was <b>defeated in the Lok Sabha on 17 April 2026</b> for want of a two-thirds majority. The 129th ('One Nation, One Election') and 130th (removal of ministers held in custody) bills are still with Joint Parliamentary Committees.")
+ trap("The 42nd Amendment (1976, Emergency) and the 44th (1978, Janata government) undo each other in several places — 42nd <b>added</b> things like Fundamental Duties; 44th <b>removed</b> the right to property and restored checks on emergency.")
)),

S("p-cases", "Landmark Supreme Court Cases", (
table(["Case", "Year", "Held"],
  ["A.K. Gopalan", "1950", "Narrow reading of Art. 21 ('procedure established by law')"],
  ["Shankari Prasad", "1951", "Parliament can amend Fundamental Rights"],
  ["Golaknath", "1967", "Parliament <b>cannot</b> amend Fundamental Rights"],
  ["<b>Kesavananda Bharati</b>", "1973", "<b>Basic structure</b> doctrine; Preamble is part of the Constitution"],
  ["Indira Gandhi v. Raj Narain", "1975", "Free and fair elections are part of the basic structure"],
  ["<b>Maneka Gandhi</b>", "1978", "Art. 21 — the procedure must be 'just, fair and reasonable'"],
  ["<b>Minerva Mills</b>", "1980", "Limited amending power and the FR–DPSP balance are basic features"],
  ["Shah Bano", "1985", "Maintenance for divorced Muslim women"],
  ["<b>Indra Sawhney</b> (Mandal)", "1992", "OBC reservation upheld; <b>50% cap</b>; creamy layer excluded"],
  ["Kihoto Hollohan", "1992", "Speaker's anti-defection decisions are open to judicial review"],
  ["<b>S.R. Bommai</b>", "1994", "Limits on President's Rule (Art. 356); majority tested on the floor; secularism is basic structure"],
  ["Vishaka", "1997", "Guidelines against sexual harassment at the workplace"],
  ["I.R. Coelho", "2007", "Ninth Schedule laws after 24 April 1973 can be reviewed"],
  ["<b>K.S. Puttaswamy</b>", "2017", "<b>Right to privacy</b> is a Fundamental Right (Art. 21)"],
  ["Shayara Bano", "2017", "Instant <b>triple talaq</b> unconstitutional"],
  ["Navtej Singh Johar", "2018", "Decriminalised consensual same-sex relations (Section 377)"],
  ["In re Article 370", "2023", "Upheld the 2019 removal of J&amp;K's special status"],
  ["Anoop Baranwal", "2023", "Independent panel for appointing Election Commissioners"],
  ["ADR (electoral bonds)", "2024", "Electoral bond scheme struck down"])
+ key("Golaknath (1967) said Parliament can't amend Fundamental Rights → 24th Amendment (1971) said it can → Kesavananda (1973) settled it: it can, but <b>not the basic structure</b>.")
)),
]
