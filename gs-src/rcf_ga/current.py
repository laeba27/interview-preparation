"""Current affairs one-pager for the RCF MT GA questions. Same facts as asrb_gk (researched 1 Dec 2026); each table
links to the fuller section on asrb-gk.html. If a fact changes there, change it here too.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 4 — Current Affairs (April – November 2026)"
NAV = "Current Affairs"

A = "asrb-gk.html"


def more(*pairs):
    links = ", ".join(f'<a href="{A}#{sid}">{label}</a>' for sid, label in pairs)
    return note(f"<b>Fuller notes:</b> {links} (on the ASRB–ICAR GK page).")


SECTIONS = [

S("r-ca-people", "Appointments, Awards and Sports", (
plain("PSU papers ask a few one-line current-affairs questions: <b>who was appointed, who won, where an event was held</b>. "
      "These are the facts most likely to be asked, as of 1 December 2026.")
+ h("Appointments")
+ table(["Post", "Holder"],
  ["Chief Justice of India (53rd)", "Justice <b>Surya Kant</b> (till 9 Feb 2027)"],
  ["Vice-President", "C.P. Radhakrishnan"],
  ["CDS / Army / Navy / Air Force", "Gen <b>N.S. Raja Subramani</b> / Gen <b>Dhiraj Seth</b> / Adm <b>Krishna Swaminathan</b> / ACM <b>Ashutosh Dixit</b> (all 2026)"],
  ["Chief Election Commissioner / CAG", "Gyanesh Kumar / K. Sanjay Murthy"],
  ["RBI Governor", "Sanjay Malhotra"],
  ["NITI Aayog VC / CEO", "<b>Ashok Kumar Lahiri</b> (Apr 2026) / <b>Anurag Jain</b> (Aug 2026)"],
  ["SEBI Chairperson", "Tuhin Kanta Pandey"],
  ["New CMs (May 2026)", "West Bengal — Suvendu Adhikari (first BJP CM); Tamil Nadu — C. Joseph Vijay (TVK); Kerala — V.D. Satheesan; Assam — Himanta Biswa Sarma"],
  ["UN Secretary-General", "To be chosen — Guterres's term ends 31 Dec 2026"])
+ h("Awards")
+ table(["Award", "Winner"],
  ["Jnanpith (60th)", "R. Vairamuthu (Tamil)"], ["Dadasaheb Phalke (for 2024)", "Anant Nag"],
  ["Nobel Peace / Literature 2026", "Navi Pillay / Anne Carson"], ["Booker 2026", "M. John Harrison, <i>The End of Everything</i>"],
  ["Padma awards 2026", "131 (5 Vibhushan, 13 Bhushan, 113 Shri)"], ["National Sports Awards (2025 cycle)", "No Khel Ratna; 17 Arjuna awards"])
+ h("Sports")
+ table(["Event", "Result"],
  ["Men's T20 World Cup 2026", "<b>India</b> (beat New Zealand, Ahmedabad)"], ["IPL 2026", "RCB"],
  ["FIFA World Cup 2026", "<b>Spain</b> (beat Argentina 1–0)"],
  ["Commonwealth Games 2026, Glasgow", "India 4th, 39 medals"], ["Asian Games 2026, Aichi–Nagoya", "India 4th, 85 medals (21 gold)"],
  ["CWG 2030 host", "Ahmedabad"], ["World Chess Championship (Geneva, Dec 2026)", "Gukesh vs Sindarov — check the result"])
+ key("CJI Surya Kant; Army chief Dhiraj Seth; NITI VC Ashok Lahiri; RBI Sanjay Malhotra; T20 WC — India; FIFA WC — Spain; Jnanpith — Vairamuthu; Phalke — Anant Nag.",
      "Most likely to be asked")
+ more(("ca-appointments", "appointments"), ("ca-awards", "awards"), ("ca-sports", "sports"))
)),

S("r-ca-economy", "Economy, Budget, Schemes and Summits", (
plain("For a PSU paper, economy and business questions come up more than sports. Learn the headline numbers.")
+ h("Economy numbers (as of 1 Dec 2026)")
+ table(["Item", "Figure"],
  ["GDP growth Q2 2026-27 (Jul–Sep)", "<b>7.9%</b>; 2025-26: 7.7%"], ["New base years", "GDP <b>2022-23</b>; CPI <b>2024</b>"],
  ["CPI inflation, Oct 2026", "6.09%"], ["WPI inflation, Oct 2026", "12.29% (fuel and power 32.8%)"],
  ["Repo rate", "<b>5.50%</b> (raised 7 Oct 2026); SDF 5.25%, MSF 5.75%; CRR 3%, SLR 18%"],
  ["GST collection, Oct 2026", "₹2.31 lakh crore; slabs 5% and 18% (+40%) since 22 Sept 2025"],
  ["Forex reserves", "≈ $720 billion (Nov 2026)"],
  ["Global ranks 2026", "Global Innovation Index 38th; Global Hunger Index 100th; HDI 130th (2025 report)"])
+ h("Budget 2026-27 (1 Feb 2026)")
+ ul("Fiscal deficit <b>4.3%</b> of GDP; capex <b>₹12.2 lakh crore</b>; debt target about 50% of GDP by March 2031.",
     "States' share of central taxes stays <b>41%</b> (16th Finance Commission, Arvind Panagariya).",
     "New: <b>Biopharma SHAKTI</b>, <b>India Semiconductor Mission 2.0</b>, <b>Rare Earth Corridors</b> (Odisha, Kerala, AP, TN), CCUS ₹20,000 crore, "
     "Container Manufacturing Scheme, Bharat-VISTAAR (AI advice for farmers), SHE-Marts.",
     "New <b>Income-tax Act, 2025</b> in force from 1 April 2026.")
+ h("Schemes")
+ table(["Scheme", "Fact"],
  ["<b>VB-G RAM G Act</b>", "Replaced MGNREGA on 1 July 2026; <b>125 days</b> of work"],
  ["PM-KISAN", "₹6,000 a year; 24th instalment 30 Oct 2026 (Banaskantha, Gujarat); continued to 2030-31"],
  ["PM Dhan-Dhaanya Krishi Yojana", "100 low-productivity districts, ₹24,000 crore a year"],
  ["PM Surya Sarovar Yojana", "5,000 MW floating solar"], ["Samudra Manthan", "Offshore oil and gas exploration, ₹84,084 crore"],
  ["MSP", "Paddy ₹2,441 (KMS 2026-27); wheat ₹2,610 (RMS 2027-28); sugarcane FRP ₹365"])
+ h("Summits")
+ table(["Summit", "Where"],
  ["BRICS (18th, India chair)", "<b>New Delhi</b>, 12–13 Sept 2026"], ["G7", "Évian, France (June)"],
  ["SCO", "Bishkek, Kyrgyzstan"], ["Quad, ASEAN–India, East Asia Summit", "Manila (Nov)"],
  ["G20", "Miami, USA, 14–15 Dec 2026"], ["COP31 (climate)", "Antalya, Türkiye — COP32 in Ethiopia"],
  ["AI Impact Summit", "New Delhi, Feb 2026"])
+ key("GDP Q2 7.9%; repo 5.50%; CPI base 2024, GDP base 2022-23; fiscal deficit 4.3%; VB-G RAM G 125 days; BRICS 2026 New Delhi; COP31 Antalya.",
      "Most likely to be asked")
+ more(("x-numbers", "latest economy numbers"), ("ca-budget", "Budget 2026-27"), ("ca-schemes", "schemes"), ("ca-summits", "summits"), ("ca-days", "important days"))
)),
]
