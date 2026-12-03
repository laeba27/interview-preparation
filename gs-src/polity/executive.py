from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 4 — The Union Executive"
NAV = "Union Executive"

SECTIONS = [

S("p-president", "The President (Articles 52–62)", (
plain("The President is the <b>head of the State</b> and first citizen of India, and the supreme commander of the armed forces. But India has a parliamentary system, so the President is a <b>nominal (constitutional) head</b>: real power lies with the Council of Ministers headed by the Prime Minister (Art. 74).",
      analogy="The President is like the captain's badge on a team — every decision goes out in the President's name, but the playing decisions are taken by the Prime Minister's team.")
+ h("Election (Art. 54–55)")
+ ul("Elected <b>indirectly</b> by an <b>electoral college</b> of: the <b>elected</b> members of both Houses of Parliament + the <b>elected</b> members of state Legislative Assemblies + the elected members of the Assemblies of <b>Delhi and Puducherry</b> (added by the 70th Amendment, 1992).",
     "<b>Not</b> in the electoral college: nominated MPs, nominated MLAs, members of Legislative Councils.",
     "System: <b>proportional representation by single transferable vote</b>, secret ballot. The value of each MLA's vote depends on the state's population (1971 census).",
     "Disputes about the election go to the <b>Supreme Court</b> (Art. 71).")
+ table(["Point", "Detail"],
  ["Qualifications (Art. 58)", "Citizen of India; at least <b>35 years</b>; qualified to be a Lok Sabha member; no office of profit"],
  ["Term (Art. 56)", "<b>5 years</b>; can be re-elected any number of times"],
  ["Resignation", "Addressed to the <b>Vice-President</b>"],
  ["Oath (Art. 60)", "Administered by the <b>Chief Justice of India</b>"],
  ["Impeachment (Art. 61)", "Only ground: '<b>violation of the Constitution</b>'. Charge can start in either House, signed by 1/4 of its members, 14 days' notice; passed by <b>2/3 of the total membership</b> of the House; the other House investigates and must also pass it by 2/3. <b>Nominated</b> members <b>can</b> vote in impeachment (though not in the election). No President has been impeached"],
  ["Vacancy", "Election within <b>6 months</b>; meanwhile the Vice-President acts (if both are vacant, the Chief Justice)"])
+ h("Powers")
+ table(["Type", "Powers"],
  ["Executive", "Appoints the PM and ministers, Attorney General, CAG, Chief Election Commissioner, Governors, Supreme Court and High Court judges, UPSC members, Finance Commission"],
  ["Legislative", "Summons and prorogues Parliament, <b>dissolves the Lok Sabha</b>; calls a <b>joint sitting</b> (Art. 108); addresses the first session each year; nominates <b>12</b> members to the Rajya Sabha (literature, science, art, social service); gives assent to bills"],
  ["<b>Ordinance</b> (Art. 123)", "Can make ordinances when Parliament is not in session; they must be approved within <b>6 weeks</b> of Parliament reassembling"],
  ["Financial", "Money bills need his/her prior recommendation; controls the <b>Contingency Fund</b>; sets up the Finance Commission every 5 years"],
  ["<b>Pardoning</b> (Art. 72)", "Pardon, commutation, remission, respite, reprieve — including full pardon of a <b>death sentence</b> and court-martial sentences. The Governor's power (Art. 161) does not reach court-martial, and the standard exam answer is that only the President can fully pardon a death sentence"],
  ["Emergency", "National (352), President's Rule in a state (356), Financial (360)"],
  ["Advisory", "Can ask the Supreme Court's opinion (Art. 143)"])
+ h("Veto over bills")
+ ul("<b>Absolute veto</b> — withhold assent (used for private members' bills, or when a government falls before assent).",
     "<b>Suspensive veto</b> — return a bill once for reconsideration; if Parliament passes it again, the President must sign. Not for money bills.",
     "<b>Pocket veto</b> — sit on the bill indefinitely (no time limit is set). Used by <b>Zail Singh</b> in 1986 on the Indian Post Office (Amendment) Bill.",
     "For <b>Constitution amendment</b> bills the President <b>must</b> give assent (24th Amendment, 1971).",
     "Art. 74: the President must act on the advice of the Council of Ministers (made binding by the 42nd Amendment); can send the advice back <b>once</b> for reconsideration (44th Amendment).")
+ h("Emergency provisions (Part XVIII)")
+ table(["Type", "Article", "Grounds", "Approval by Parliament", "Used"],
  ["<b>National</b>", "352", "War, external aggression, <b>armed rebellion</b> (replaced 'internal disturbance' in 1978)", "Within <b>1 month</b>, special majority; renewed every 6 months", "<b>1962</b> (China), <b>1971</b> (Pakistan), <b>1975</b> (internal disturbance)"],
  ["<b>President's Rule</b>", "356", "Failure of constitutional machinery in a state", "Within <b>2 months</b>, simple majority; max <b>3 years</b>", "Many times; first in Punjab (1951). <b>S.R. Bommai (1994)</b> limited its misuse"],
  ["<b>Financial</b>", "360", "Threat to India's financial stability or credit", "Within 2 months", "<b>Never</b>"])
+ h("Presidents of India")
+ table(["#", "President", "Remember"],
  ["1", "<b>Dr Rajendra Prasad</b> (1950–62)", "Only one elected <b>twice</b>"], ["2", "Dr S. Radhakrishnan (1962–67)", "Teachers' Day (5 Sept) is his birthday"],
  ["3", "Dr Zakir Husain (1967–69)", "First to <b>die in office</b>; first Muslim President"], ["4", "V.V. Giri (1969–74)", "Won in the second count of preferences; was also acting President"],
  ["5", "Fakhruddin Ali Ahmed (1974–77)", "Signed the 1975 Emergency; died in office"], ["6", "N. Sanjiva Reddy (1977–82)", "Only one elected <b>unopposed</b>"],
  ["7", "Giani Zail Singh (1982–87)", "Used the <b>pocket veto</b>"], ["8", "R. Venkataraman (1987–92)", ""],
  ["9", "Dr Shankar Dayal Sharma (1992–97)", ""], ["10", "K.R. Narayanan (1997–2002)", "First Dalit President"],
  ["11", "Dr A.P.J. Abdul Kalam (2002–07)", "'Missile Man'"], ["12", "<b>Pratibha Patil</b> (2007–12)", "<b>First woman</b> President"],
  ["13", "Pranab Mukherjee (2012–17)", ""], ["14", "Ram Nath Kovind (2017–22)", ""],
  ["15", "<b>Droupadi Murmu</b> (2022– )", "First President from a <b>Scheduled Tribe</b>; second woman"])
+ trap("Nominated members do <b>not</b> vote in the President's election but <b>do</b> vote in impeachment. The President resigns to the <b>Vice-President</b>; the Vice-President resigns to the <b>President</b>.")
)),

S("p-vp", "The Vice-President (Articles 63–71)", (
plain("The Vice-President is the second-highest office. The office was modelled on the <b>American</b> Vice-President. The Vice-President is also the <b>ex-officio Chairman of the Rajya Sabha</b> (Art. 64) and acts as President when that office is vacant.")
+ table(["Point", "Detail"],
  ["Election (Art. 66)", "By an electoral college of <b>all members of both Houses of Parliament</b> — elected <b>and nominated</b>. <b>State assemblies do not vote</b>. Proportional representation, single transferable vote, secret ballot"],
  ["Qualifications", "Citizen; at least <b>35 years</b>; qualified to be a <b>Rajya Sabha</b> member"],
  ["Term", "5 years"],
  ["Resignation", "To the <b>President</b>"],
  ["Removal", "By a resolution of the <b>Rajya Sabha</b> passed by an effective majority and agreed to by the <b>Lok Sabha</b> (simple majority), after 14 days' notice. No grounds are stated; it is not called 'impeachment'"],
  ["Acting President", "For up to <b>6 months</b> when the President's office is vacant; while acting, does not preside over the Rajya Sabha"],
  ["Election disputes", "Supreme Court"])
+ ul("First Vice-President: <b>Dr S. Radhakrishnan</b> (two terms), who later became President.",
     "Jagdeep Dhankhar resigned in July 2025; <b>C.P. Radhakrishnan</b> was elected the <b>15th</b> Vice-President in September 2025.")
+ trap("The President's electoral college includes <b>state MLAs</b> but not nominated MPs; the Vice-President's includes <b>nominated MPs</b> but not MLAs.")
)),

S("p-pm", "The Prime Minister and the Council of Ministers (Articles 74–78)", (
plain("The Prime Minister is the <b>head of the government</b> — the real executive. The President appoints as PM the leader of the party or coalition that has a majority in the Lok Sabha.")
+ table(["Article", "What it says"],
  ["<b>74</b>", "A Council of Ministers headed by the PM shall aid and advise the President; the advice is binding (after the 42nd Amendment) and cannot be questioned in court"],
  ["<b>75</b>", "The President appoints the PM, and other ministers on the PM's advice. Ministers are <b>collectively responsible to the Lok Sabha</b> (75(3)). A non-member can be minister for <b>6 months</b> without becoming an MP. Size limited to <b>15%</b> of Lok Sabha strength (91st Amendment, 2003)"],
  ["<b>77</b>", "All executive action is taken in the President's name"],
  ["<b>78</b>", "Duty of the PM to keep the President informed of all decisions"])
+ h("Three ranks of ministers")
+ ul("<b>Cabinet ministers</b> — head the important ministries; form the Cabinet, the real decision-making body. (The word 'Cabinet' appears in the Constitution only in Art. 352, added by the 44th Amendment.)",
     "<b>Ministers of State</b> — with independent charge, or attached to a Cabinet minister.",
     "<b>Deputy ministers</b> — assist other ministers.")
+ h("Key points")
+ ul("The PM can be from either House. If the PM resigns or dies, the whole Council of Ministers is dissolved.",
     "Ministers are <b>individually</b> responsible to the President (hold office at the President's pleasure) and <b>collectively</b> responsible to the Lok Sabha. A government loses office if a <b>no-confidence motion</b> is passed in the Lok Sabha.",
     "A minister disqualified for defection cannot be a minister until re-elected (91st Amendment).",
     "The PM chairs <b>NITI Aayog</b> (replaced the Planning Commission in 2015), the <b>Inter-State Council</b> and the National Development Council.")
+ h("Attorney General (Art. 76)")
+ ul("The government's <b>highest law officer</b>; appointed by the President; must be qualified to be a Supreme Court judge; no fixed term.",
     "Can speak in either House of Parliament but <b>cannot vote</b>. The state equivalent is the <b>Advocate General</b> (Art. 165).",
     "First Attorney General: M.C. Setalvad.")
+ h("Prime Ministers")
+ table(["Prime Minister", "Remember"],
  ["<b>Jawaharlal Nehru</b> (1947–64)", "First and longest-serving"], ["Gulzarilal Nanda", "Acting PM twice (1964, 1966)"],
  ["Lal Bahadur Shastri (1964–66)", "'Jai Jawan Jai Kisan'; Tashkent"], ["<b>Indira Gandhi</b> (1966–77, 1980–84)", "<b>First woman</b> PM"],
  ["<b>Morarji Desai</b> (1977–79)", "First <b>non-Congress</b> PM; first to resign"], ["Charan Singh (1979–80)", "Never faced the Lok Sabha"],
  ["Rajiv Gandhi (1984–89)", "Youngest PM (40)"], ["V.P. Singh (1989–90)", "First to lose a confidence vote; Mandal report"],
  ["Chandra Shekhar (1990–91)", ""], ["P.V. Narasimha Rao (1991–96)", "First PM from south India; 1991 reforms"],
  ["Atal Bihari Vajpayee (1996, 1998–2004)", "First non-Congress PM to complete a full term"], ["H.D. Deve Gowda, I.K. Gujral (1996–98)", ""],
  ["Dr Manmohan Singh (2004–14)", "First Sikh PM"], ["<b>Narendra Modi</b> (2014– )", "Third straight term from 2024 — equalled Nehru's record"])
+ trap("A person who is not an MP can be PM or minister for up to <b>6 months</b>. Collective responsibility is to the <b>Lok Sabha</b> only, not the Rajya Sabha.")
)),
]
