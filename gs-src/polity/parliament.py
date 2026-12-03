from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 5 — Parliament"
NAV = "Parliament"

PARLIAMENT_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="Parliament of India: the President, the Rajya Sabha and the Lok Sabha">
  <rect class="d-fill-accent" x="270" y="15" width="220" height="56" rx="8"/><rect class="d-box-accent" x="270" y="15" width="220" height="56" rx="8"/>
  <text class="d-accent-text" x="380" y="39" text-anchor="middle">President</text>
  <text class="d-sub" x="380" y="57" text-anchor="middle">part of Parliament, not a member</text>
  <rect class="d-box" x="40" y="115" width="300" height="100" rx="8"/>
  <text class="d-label" x="190" y="139" text-anchor="middle">Rajya Sabha (Council of States)</text>
  <text class="d-sub" x="190" y="159" text-anchor="middle">max 250 · now 245 (233 elected + 12 nominated)</text>
  <text class="d-sub" x="190" y="177" text-anchor="middle">permanent; 1/3 retire every 2 years; 6-year term</text>
  <text class="d-sub" x="190" y="195" text-anchor="middle">chaired by the Vice-President · min age 30</text>
  <rect class="d-box" x="420" y="115" width="300" height="100" rx="8"/>
  <text class="d-label" x="570" y="139" text-anchor="middle">Lok Sabha (House of the People)</text>
  <text class="d-sub" x="570" y="159" text-anchor="middle">max 550 (530 states + 20 UTs) · now 543</text>
  <text class="d-sub" x="570" y="177" text-anchor="middle">5-year term; can be dissolved</text>
  <text class="d-sub" x="570" y="195" text-anchor="middle">chaired by the Speaker · min age 25</text>
  <path class="d-line" d="M330 71 L210 113"/><path class="d-line" d="M430 71 L550 113"/>
  <text class="d-mono" x="380" y="170" text-anchor="middle">Art. 79</text>
</svg>
<figcaption>Article 79: Parliament = the <b>President</b> + the <b>Rajya Sabha</b> (upper house, represents the states) + the <b>Lok Sabha</b> (lower house, directly elected). The government is answerable to the Lok Sabha.</figcaption>
</figure>
"""

SECTIONS = [

S("p-parliament", "Structure of Parliament (Articles 79–122)", (
plain("Parliament makes laws for the country, controls the government's money and holds the government to account. It has two Houses, so India has a <b>bicameral</b> legislature (from Britain).")
+ PARLIAMENT_SVG
+ table(["", "Lok Sabha", "Rajya Sabha"],
  ["Elected by", "People directly (first-past-the-post)", "Elected MLAs of states and some UTs (proportional representation, single transferable vote)"],
  ["Size", "Max 550 elected (2 Anglo-Indian nominations ended by the 104th Amendment, 2019); now 543", "Max 250 (238 elected + 12 nominated); now 245"],
  ["Term", "5 years; can be dissolved earlier; can be extended 1 year at a time during a national emergency", "Permanent; members serve 6 years; 1/3 retire every 2 years"],
  ["Minimum age", "<b>25</b>", "<b>30</b>"],
  ["Presiding officer", "<b>Speaker</b>, elected by the House", "<b>Chairman</b> = Vice-President (not a member); a Deputy Chairman is elected"],
  ["Money bills", "Introduced only here; final say", "Can only recommend within <b>14 days</b>"],
  ["No-confidence motion", "Only here", "Cannot remove the government"],
  ["Special powers", "—", "<b>Art. 249</b>: allow Parliament to legislate on a State List subject; <b>Art. 312</b>: create a new All-India Service (both by 2/3 vote)"])
+ ul("Lok Sabha seats among states are frozen on the <b>1971 census</b> until the first census after <b>2026</b> (84th Amendment).",
     "Uttar Pradesh sends the most members to both Houses (80 Lok Sabha, 31 Rajya Sabha).",
     "The Speaker stays in office after the Lok Sabha is dissolved, until just before the new House first meets. The Speaker resigns to the <b>Deputy Speaker</b>; is removed by a Lok Sabha resolution passed by an effective majority after 14 days' notice; has a <b>casting vote</b> only in a tie; decides whether a bill is a <b>money bill</b>; presides over <b>joint sittings</b>.",
     "<b>Speaker pro tem</b>: a senior member appointed by the President to swear in new members and conduct the Speaker's election.",
     "First Speaker: <b>G.V. Mavalankar</b>. First woman Speaker: <b>Meira Kumar</b>.",
     "<b>Quorum</b>: one-tenth of the members of the House.")
+ trap("Rajya Sabha members are elected by <b>MLAs</b>, not by the people. The Vice-President chairs the Rajya Sabha but is <b>not a member</b> of it, so cannot vote except to break a tie.")
)),

S("p-lawmaking", "Sessions, Motions and How Laws Are Made", (
h("Sessions and devices")
+ ul("Three sessions a year by convention: <b>Budget</b> (Feb–May), <b>Monsoon</b> (July–Sept), <b>Winter</b> (Nov–Dec). The gap between two sessions cannot exceed <b>6 months</b> (Art. 85).",
     "<b>Summon</b> = call a session (President). <b>Adjourn</b> = pause a sitting (presiding officer). <b>Prorogue</b> = end a session (President). <b>Dissolve</b> = end the Lok Sabha itself (President).",
     "<b>Question Hour</b> — the first hour of a sitting. Starred questions get oral answers (supplementaries allowed); unstarred get written answers; short-notice questions are on urgent matters.",
     "<b>Zero Hour</b> — right after Question Hour; an <b>Indian innovation</b> (since 1962), not in the rules.",
     "<b>Adjournment motion</b> — to discuss an urgent public matter; Lok Sabha only; needs 50 members.",
     "<b>No-confidence motion</b> — Lok Sabha only; needs 50 members to admit; no reason needed; if passed, the government must resign. It is in the Lok Sabha <b>rules</b>, not the Constitution.",
     "<b>Censure motion</b> — must state reasons; criticises the government, but the government need not resign.",
     "<b>Calling attention motion</b> — draw a minister's attention to an urgent matter (also an Indian innovation).")
+ h("Types of bills")
+ table(["Bill", "Article", "Rules"],
  ["Ordinary bill", "107–108", "Either House; if the Houses disagree, the President can call a <b>joint sitting</b>"],
  ["<b>Money bill</b>", "<b>110</b>", "Only taxes, borrowing, Consolidated Fund etc. Introduced <b>only in the Lok Sabha</b>, only by a minister, with the President's recommendation. The <b>Speaker certifies</b> it (final). The Rajya Sabha must return it in <b>14 days</b>, with recommendations only. No joint sitting. The President cannot return it"],
  ["Financial bill", "117", "Has money-bill matters plus others; Lok Sabha only, but the Rajya Sabha can amend or reject"],
  ["<b>Constitution amendment bill</b>", "<b>368</b>", "Either House; special majority in <b>each</b> House separately; <b>no joint sitting</b>; President must assent"])
+ h("Joint sitting (Art. 108)")
+ ul("Called by the President when the Houses disagree on an <b>ordinary</b> (or financial) bill. Presided over by the <b>Speaker</b>; decided by a simple majority of members present and voting — so the bigger Lok Sabha usually wins.",
     "Not for money bills or Constitution amendment bills.",
     "Held only <b>three</b> times: <b>Dowry Prohibition Bill (1961)</b>, <b>Banking Service Commission (Repeal) Bill (1978)</b>, <b>Prevention of Terrorism Bill (2002)</b>.")
+ h("Money and the budget")
+ ul("The Constitution calls the budget the <b>Annual Financial Statement</b> (Art. 112); the word 'budget' does not appear.",
     "<b>Consolidated Fund of India</b> (Art. 266) — all government revenue and loans; spending needs Parliament's approval. <b>Contingency Fund</b> (Art. 267) — for emergencies; held by the President. <b>Public Account</b> — money the government holds for others (provident fund, deposits).",
     "Spending 'charged' on the Consolidated Fund (President's salary, judges' salaries, CAG) is <b>not voted</b> on.",
     "The separate Railway Budget was merged with the Union Budget in <b>2017</b>.")
+ h("Parliamentary committees")
+ table(["Committee", "Members", "Remember"],
  ["<b>Public Accounts Committee (PAC)</b>", "22 (15 Lok Sabha + 7 Rajya Sabha)", "Examines the <b>CAG's</b> audit reports; chairman from the <b>opposition</b> by convention (since 1967)"],
  ["<b>Estimates Committee</b>", "30, <b>all Lok Sabha</b>", "<b>Largest</b>; suggests economies in spending"],
  ["Committee on Public Undertakings", "22 (15 + 7)", "Examines public-sector companies"],
  ["Departmentally related standing committees", "24", "Examine each ministry's demands and bills"])
+ trap("Only <b>3</b> joint sittings so far, and none for a money bill or an amendment bill. The Estimates Committee has <b>no</b> Rajya Sabha members. Who decides if a bill is a money bill? The <b>Speaker</b>.")
)),
]
