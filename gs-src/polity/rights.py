from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — Rights, Duties and Directive Principles"
NAV = "Rights, Duties &amp; DPSP"

SECTIONS = [

S("p-fr", "Fundamental Rights (Part III, Articles 12–35)", (
plain("Fundamental Rights are the basic freedoms every person (or every citizen) has against the State. They are <b>justiciable</b>: if one is violated, you can go straight to the <b>Supreme Court</b> (Art. 32) or a <b>High Court</b> (Art. 226).",
      "Part III is called the <b>Magna Carta</b> of India. There were <b>7</b> rights originally; the <b>right to property</b> was removed by the <b>44th Amendment (1978)</b> and is now only a legal right under <b>Article 300A</b>. So there are <b>6</b> now.",
      analogy="Fundamental Rights are like a fence around each person: the government cannot cross it, and if it tries, the courts will stop it.")
+ table(["Right", "Articles", "Key points"],
  ["<b>1. Right to Equality</b>", "14–18", "<b>14</b> equality before law (Britain) and equal protection of laws (USA) · <b>15</b> no discrimination on religion, race, caste, sex, place of birth · <b>16</b> equal opportunity in public jobs · <b>17</b> <b>untouchability abolished</b> · <b>18</b> titles abolished (military and academic honours allowed)"],
  ["<b>2. Right to Freedom</b>", "19–22", "<b>19</b> six freedoms: speech and expression; assemble peacefully without arms; form associations, unions, co-operatives; move freely; reside and settle; any profession or trade · <b>20</b> protection in conviction (no retrospective punishment, no double jeopardy, no forced self-incrimination) · <b>21</b> <b>life and personal liberty</b> · <b>21A</b> free education for children <b>6–14</b> (86th Amendment, 2002) · <b>22</b> protection against arbitrary arrest and detention"],
  ["<b>3. Right against Exploitation</b>", "23–24", "<b>23</b> bans human trafficking and forced labour (begar) · <b>24</b> no child below <b>14</b> in factories, mines or hazardous work"],
  ["<b>4. Right to Freedom of Religion</b>", "25–28", "<b>25</b> conscience and free profession, practice and propagation of religion · 26 manage religious affairs · 27 no tax to promote a religion · 28 no religious instruction in fully state-funded schools"],
  ["<b>5. Cultural and Educational Rights</b>", "29–30", "<b>29</b> protect language, script, culture · <b>30</b> minorities can set up and run their own educational institutions"],
  ["<b>6. Right to Constitutional Remedies</b>", "<b>32</b>", "Go to the Supreme Court to enforce rights. Ambedkar called Article 32 the '<b>heart and soul</b>' of the Constitution"])
+ h("The five writs (Art. 32 — Supreme Court; Art. 226 — High Courts)")
+ table(["Writ", "Meaning", "Used to"],
  ["<b>Habeas corpus</b>", "'To have the body'", "Produce a detained person before the court — protects against illegal detention"],
  ["<b>Mandamus</b>", "'We command'", "Order a public official or body to do its legal duty"],
  ["<b>Prohibition</b>", "'To forbid'", "Stop a lower court/tribunal from going beyond its jurisdiction (while the case is on)"],
  ["<b>Certiorari</b>", "'To be certified'", "Quash an order already passed by a lower court/tribunal without jurisdiction"],
  ["<b>Quo warranto</b>", "'By what authority'", "Ask a person by what right they hold a <b>public office</b>"])
+ h("Points that are asked again and again")
+ ul("Rights only for <b>citizens</b>: Articles <b>15, 16, 19, 29, 30</b>. The others (14, 20, 21, 21A, 22, 23–28) apply to foreigners too.",
     "Article 21 has been read widely: right to privacy (<b>Puttaswamy, 2017</b>), livelihood, clean environment, speedy trial, shelter, dignity. <b>Maneka Gandhi (1978)</b>: any law taking away liberty must be 'just, fair and reasonable'.",
     "During a national emergency, Articles <b>20 and 21 can never be suspended</b> (44th Amendment). Article 19 is suspended automatically only when the emergency is on grounds of war or external aggression (Art. 358).",
     "High Courts can issue writs for Fundamental Rights <b>and</b> other legal rights, so Art. 226 is <b>wider</b> than Art. 32. Art. 32 itself is a Fundamental Right; Art. 226 is not.",
     "<b>Article 13</b> makes laws that break Fundamental Rights void — the basis of judicial review.",
     "<b>EWS</b> reservation of 10% (103rd Amendment, 2019) was added through Articles 15(6) and 16(6).")
+ trap("The right to property is <b>not</b> a Fundamental Right since 1978 — it is a <b>constitutional/legal right</b> under Art. 300A. The right to <b>education</b> is Art. <b>21A</b>, not 45 (Art. 45 is now a Directive Principle about early childhood care).")
)),

S("p-fd", "Fundamental Duties (Part IV-A, Article 51A)", (
plain("Rights come with duties. The <b>Swaran Singh Committee</b> (1976) recommended them, and the <b>42nd Amendment (1976)</b> added <b>10</b> duties in a new <b>Article 51A</b>. The <b>86th Amendment (2002)</b> added the <b>11th</b>. The idea came from the <b>USSR</b> constitution.",
      "They apply only to <b>citizens</b> and are <b>not enforceable</b> in court by themselves, though Parliament can make laws to enforce them.")
+ p("It shall be the duty of every citizen of India:")
+ table(["", "Duty"],
  ["(a)", "Abide by the Constitution and respect its ideals and institutions, the <b>National Flag</b> and the <b>National Anthem</b>"],
  ["(b)", "Cherish and follow the noble ideals of the <b>freedom struggle</b>"],
  ["(c)", "Uphold and protect the <b>sovereignty, unity and integrity</b> of India"],
  ["(d)", "<b>Defend the country</b> and render national service when called upon"],
  ["(e)", "Promote <b>harmony</b> and common brotherhood; renounce practices <b>derogatory to the dignity of women</b>"],
  ["(f)", "Value and preserve our rich <b>composite culture</b>"],
  ["(g)", "Protect and improve the <b>natural environment</b> — forests, lakes, rivers, wildlife — and have compassion for living creatures"],
  ["(h)", "Develop the <b>scientific temper</b>, humanism and the spirit of inquiry and reform"],
  ["(i)", "Safeguard <b>public property</b> and abjure violence"],
  ["(j)", "Strive towards <b>excellence</b> in all spheres of individual and collective activity"],
  ["(k)", "Parent or guardian to provide <b>opportunities for education</b> to their child aged <b>6–14</b> (added by the 86th Amendment, 2002)"])
+ ul("The Swaran Singh Committee had suggested 8 duties; the government added 10.",
     "The <b>Verma Committee</b> (1999) found that several existing laws already enforce some duties.")
+ trap("Fundamental Duties are in <b>Part IV-A</b>, a single article <b>51A</b>. 42nd Amendment = 10 duties; 86th = the 11th. Paying taxes and voting are <b>not</b> on the list.")
)),

S("p-dpsp", "Directive Principles of State Policy (Part IV, Articles 36–51)", (
plain("Directive Principles are <b>instructions to the government</b> on what kind of society to build — a welfare state. They came from the <b>Irish</b> constitution. They are <b>not justiciable</b> (Article 37): courts cannot force the government to follow them, but they are 'fundamental in the governance of the country'. Ambedkar called them a '<b>novel feature</b>'.",
      analogy="Fundamental Rights are what the government must <b>not</b> do to you; Directive Principles are what the government <b>should</b> try to do for you.")
+ table(["Type", "Articles and what they say"],
  ["<b>Socialist</b>", "<b>38</b> welfare state, reduce inequality · <b>39</b> adequate livelihood, equal pay for equal work, no concentration of wealth, protect children · <b>39A</b> equal justice and <b>free legal aid</b> · <b>41</b> right to work, education, public help in old age · <b>42</b> just working conditions, <b>maternity relief</b> · <b>43</b> living wage · <b>43A</b> workers in management · <b>47</b> nutrition and public health"],
  ["<b>Gandhian</b>", "<b>40</b> organise <b>village panchayats</b> · <b>43</b> promote cottage industries · <b>43B</b> co-operative societies · <b>46</b> promote interests of SCs, STs and weaker sections · <b>47</b> <b>prohibition</b> of intoxicating drinks and harmful drugs · <b>48</b> ban <b>cow slaughter</b>, improve breeds"],
  ["<b>Liberal-intellectual</b>", "<b>44</b> <b>Uniform Civil Code</b> · <b>45</b> early childhood care and education below 6 · <b>48</b> modern agriculture and animal husbandry · <b>48A</b> protect <b>environment</b>, forests and wildlife · <b>49</b> protect <b>monuments</b> · <b>50</b> <b>separate the judiciary from the executive</b> · <b>51</b> promote <b>international peace</b>"])
+ h("Added later")
+ ul("<b>42nd Amendment (1976)</b>: 39(f) children's development, <b>39A</b> free legal aid, <b>43A</b> workers' participation, <b>48A</b> environment.",
     "<b>44th (1978)</b>: Art. 38(2) — reduce inequalities in income.",
     "<b>86th (2002)</b>: rewrote Art. 45 (early childhood care), since education for 6–14 became Art. 21A.",
     "<b>97th (2011)</b>: Art. 43B — co-operative societies.")
+ h("Rights vs Directive Principles in court")
+ table(["Case", "Year", "Held"],
  ["Champakam Dorairajan", "1951", "Fundamental Rights prevail over Directive Principles"],
  ["Golaknath", "1967", "Parliament cannot amend Fundamental Rights to carry out DPSP"],
  ["Kesavananda Bharati", "1973", "Parliament can amend Fundamental Rights but not the <b>basic structure</b>"],
  ["<b>Minerva Mills</b>", "1980", "The <b>balance</b> between Fundamental Rights and DPSP is itself part of the basic structure"])
+ key("Laws that put DPSP into practice: Minimum Wages Act, MGNREGA (Art. 41), Legal Services Authorities Act (39A), Panchayati Raj (Art. 40, then the 73rd Amendment), Wildlife Protection Act (48A), maternity benefit laws (42).")
+ trap("Uniform Civil Code = Art. <b>44</b>; village panchayats = Art. <b>40</b>; separation of judiciary = Art. <b>50</b>; environment = Art. <b>48A</b>; international peace = Art. <b>51</b>.")
)),
]
