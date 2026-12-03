from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 6 — Supreme Court and High Courts"
NAV = "Judiciary"

SECTIONS = [

S("p-sc", "The Supreme Court (Articles 124–147)", (
plain("India has a <b>single, integrated</b> judiciary: the Supreme Court at the top, High Courts in the states, and subordinate courts below them. The Supreme Court is the final court of appeal and the <b>guardian of the Constitution</b> and of Fundamental Rights.",
      analogy="Think of a pyramid: district courts at the base, High Courts in the middle, the Supreme Court at the tip. A case can climb up the pyramid on appeal, and what the tip decides binds everyone below (Art. 141).")
+ table(["Point", "Detail"],
  ["Inaugurated", "<b>28 Jan 1950</b>, replacing the Federal Court (1937)"],
  ["Strength", "Originally 8 (Chief Justice + 7); 34 from 2019; <b>38</b> (CJI + 37) since 2026 — Supreme Court (Number of Judges) Amendment Act, 2026 (Parliament fixes the number by law)"],
  ["Appointment", "By the President. In practice through the <b>collegium</b> (CJI + 4 senior-most judges) — from the Second (1993) and Third (1998) Judges cases. The <b>NJAC</b> (99th Amendment, 2014) was struck down in <b>2015</b>"],
  ["Qualifications", "Citizen and either: 5 years as a High Court judge, or 10 years as a High Court advocate, or a distinguished jurist (in the President's view)"],
  ["Oath", "Before the President"], ["Retirement age", "<b>65</b> (High Court: <b>62</b>)"],
  ["Removal (Art. 124(4))", "By the President after each House passes an address with a <b>special majority</b> (majority of total membership + 2/3 of those present and voting), on grounds of <b>proved misbehaviour or incapacity</b>. Procedure in the Judges (Inquiry) Act, 1968. <b>No judge has been removed</b>; the first motion (Justice V. Ramaswami, 1993) failed"],
  ["Salary", "Charged on the Consolidated Fund; cannot be reduced during the term except in a financial emergency"],
  ["Seat (Art. 130)", "<b>Delhi</b>; can sit elsewhere if the CJI decides with the President's approval"])
+ h("Jurisdiction")
+ table(["Type", "Article", "Meaning"],
  ["<b>Original</b>", "131", "Disputes between the Centre and states, or between states — only the Supreme Court can hear them"],
  ["<b>Writ</b>", "32", "Enforce Fundamental Rights"],
  ["<b>Appellate</b>", "132–134, <b>136</b>", "Appeals in constitutional, civil and criminal cases; <b>Special Leave Petition</b> (Art. 136) against any court or tribunal (except military)"],
  ["<b>Advisory</b>", "<b>143</b>", "Opinion to the President on law or fact; not binding"],
  ["Court of record", "129", "Its records are evidence; it can punish for <b>contempt</b>"],
  ["Review", "137", "Can review its own judgments"],
  ["Complete justice", "142", "Can pass any order needed to do complete justice"])
+ h("Judicial review and activism")
+ ul("<b>Judicial review</b>: the power to strike down laws and orders that break the Constitution (Art. 13, 32, 226). Borrowed from the <b>USA</b>.",
     "<b>Basic structure doctrine</b>: Kesavananda Bharati (1973) — Parliament can amend any part, but not the basic structure. Decided by a <b>13-judge bench</b>, the largest ever.",
     "<b>PIL (Public Interest Litigation)</b>: started around 1979–80 by Justices <b>P.N. Bhagwati</b> and <b>V.R. Krishna Iyer</b>; anyone can approach the court for people who cannot. <b>Hussainara Khatoon (1979)</b> on undertrial prisoners is often called the first PIL.")
+ h("Firsts")
+ ul("First Chief Justice: <b>H.J. Kania</b>. First woman judge: <b>Fathima Beevi</b> (1989).",
     "Chief Justice of India from 24 Nov 2025: <b>Justice Surya Kant</b> (53rd CJI).")
+ trap("Supreme Court judges retire at <b>65</b>, High Court judges at <b>62</b>. Disputes between states go to the Supreme Court under <b>original</b> jurisdiction (Art. 131), not appellate. The advisory opinion (Art. 143) is <b>not binding</b> on the President.")
)),

S("p-hc", "High Courts and Subordinate Courts", (
plain("Each state has a High Court, but two or more states can share one (Art. 231). There are <b>25</b> High Courts.")
+ table(["Point", "Detail"],
  ["Articles", "214–231 (Part VI)"],
  ["Appointment", "By the President, after consulting the CJI and the state's Governor (collegium: CJI + 2 senior-most Supreme Court judges)"],
  ["Qualifications", "Citizen; 10 years in a judicial office or 10 years as a High Court advocate (no 'distinguished jurist' route)"],
  ["Oath", "Before the <b>Governor</b>"], ["Retirement", "<b>62</b>"], ["Removal", "Same way as a Supreme Court judge"],
  ["Writs (Art. 226)", "For Fundamental Rights <b>and</b> other legal rights — wider than the Supreme Court's Art. 32"],
  ["Supervision (Art. 227)", "Over all courts and tribunals in its area (except military)"])
+ h("Facts to remember")
+ ul("Oldest: <b>Calcutta</b>, Bombay and Madras High Courts (1862); Calcutta was the first.",
     "Newest: <b>Andhra Pradesh</b> High Court at Amaravati (2019), the 25th.",
     "Largest by judges: <b>Allahabad</b>.",
     "Shared High Courts: <b>Bombay</b> (Maharashtra, Goa, Dadra &amp; Nagar Haveli and Daman &amp; Diu); <b>Guwahati</b> (Assam, Nagaland, Mizoram, Arunachal); <b>Punjab &amp; Haryana</b> at Chandigarh (Punjab, Haryana, Chandigarh); <b>Madras</b> (Tamil Nadu, Puducherry); <b>Kerala</b> (Kerala, Lakshadweep); <b>Calcutta</b> (West Bengal, Andaman &amp; Nicobar); <b>J&amp;K and Ladakh</b>.",
     "Among UTs, <b>Delhi</b> has its own High Court; J&amp;K and Ladakh share one; the other UTs come under a state's High Court.")
+ h("Below the High Courts")
+ ul("<b>District courts</b>: the District Judge (civil) is also the Sessions Judge (criminal). District judges are appointed by the Governor in consultation with the High Court (Art. 233).",
     "<b>Lok Adalats</b>: 'people's courts' for settling disputes by agreement; statutory under the <b>Legal Services Authorities Act, 1987</b>; their award is final, with no appeal. <b>NALSA</b> gives free legal aid (Art. 39A).",
     "<b>Gram Nyayalayas</b> (2008): village-level courts.",
     "<b>Fast-track</b> and <b>family courts</b> for quicker justice.")
+ trap("High Court judges take their oath before the <b>Governor</b>, but are appointed and removed by the <b>President</b>. A High Court judge can be transferred by the President after consulting the CJI.")
)),
]
