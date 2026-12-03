"""Part 3 — PSU and business awareness. Researched 2 Dec 2026 (news reports quoting DPE, Lok Sabha reply of
10 Mar 2026 on the Public Enterprises Survey 2024-25, Business Today, Inc42). Ratna counts as of June 2026.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — PSU and Business Awareness"
NAV = "PSU &amp; Business"

SECTIONS = [

S("r-ratna", "Maharatna, Navratna and Miniratna", (
plain("Big, profitable central PSUs get a 'Ratna' status. The higher the status, the more money the board can invest <b>without asking the "
      "government</b>. RCF is a <b>Navratna</b> (since 29 August 2023).",
      analogy="It is like a credit-card limit that grows with a good track record: Miniratna gets a small limit, Navratna a bigger one, Maharatna the biggest.")
+ table(["Status", "Count (June 2026)", "Main conditions (average of last 3 years)", "Can invest without government approval"],
  ["<b>Maharatna</b> (2009)", "<b>14</b>", "Already a Navratna; listed; global presence; turnover &gt; ₹25,000 crore, net worth &gt; ₹15,000 crore, net profit &gt; ₹5,000 crore",
   "Up to <b>₹5,000 crore</b> or 15% of net worth in one project"],
  ["<b>Navratna</b> (1997)", "<b>29</b>", "Miniratna Category-I and Schedule 'A'; 'Excellent'/'Very Good' MoU rating in 3 of 5 years; score ≥ <b>60/100</b> on six parameters",
   "Up to <b>₹1,000 crore</b> or 15% of net worth per project (30% a year)"],
  ["<b>Miniratna Cat-I</b>", "About 74 (both categories)", "Profit in each of the last 3 years, pre-tax profit ≥ ₹30 crore in one of them, positive net worth", "Up to ₹500 crore or its net worth"],
  ["<b>Miniratna Cat-II</b>", "—", "Profit in each of the last 3 years, positive net worth", "Up to ₹300 crore or 50% of net worth"])
+ h("The 14 Maharatnas")
+ p("BHEL, BPCL, Coal India, GAIL, HPCL, IOCL, NTPC, ONGC, Power Grid, SAIL, PFC, REC, <b>Oil India</b> (13th, Aug 2023), <b>HAL</b> (14th, Oct 2024).")
+ h("The 29 Navratnas")
+ p("BEL, CONCOR, EIL, MTNL, NALCO, NBCC, NMDC, NLC India, RINL, Shipping Corporation, RVNL, ONGC Videsh, <b>RCF</b>, IRCON, RITES, <b>NFL</b>, HUDCO, IREDA, "
    "CWC, Mazagon Dock, RailTel, SECI, NHPC, SJVN, IRCTC, IRFC, <b>NRL</b> (27th, Dec 2025), <b>CPCL</b> (28th) and <b>GRSE</b> (29th) — both 19 June 2026.")
+ table(["Recent upgrades", "Date"],
  ["<b>RCF → Navratna</b> (first fertilizer PSU to get it)", "<b>29 Aug 2023</b>"], ["Oil India → Maharatna; ONGC Videsh → Navratna", "Aug 2023"],
  ["Mazagon Dock → Navratna", "June 2024"], ["HAL → Maharatna (14th)", "Oct 2024"], ["NHPC, SJVN, SECI, RailTel → Navratna", "Aug–Sept 2024"],
  ["IRCTC, IRFC → Navratna", "March 2025"], ["NRL → Navratna (27th)", "Dec 2025"], ["CPCL, GRSE → Navratna (28th, 29th)", "19 June 2026"])
+ h("Who looks after PSUs")
+ ul("<b>Department of Public Enterprises (DPE)</b> — grants Ratna status, frames PSU policy; under the <b>Ministry of Finance</b> since July 2021 (earlier Heavy Industries).",
     "<b>DIPAM</b> (Department of Investment and Public Asset Management) — disinvestment and asset monetisation; also under Finance.",
     "Each PSU has an <b>administrative ministry</b>: RCF's is the <b>Department of Fertilizers</b>, Ministry of Chemicals and Fertilizers.",
     "<b>Public Enterprises Survey 2024-25</b>: 226 profit-making and 63 loss-making operating CPSEs; net profit about <b>₹2.91 lakh crore</b> (down 9.6%). "
     "Top earners: Coal India, ONGC, PFC, REC, NTPC. Biggest losses: BSNL, MTNL, RINL.")
+ trap("RCF is a <b>Navratna</b>, not a Maharatna or Miniratna. Navratna began in <b>1997</b>, Maharatna in <b>2009</b>. DPE is now under the <b>Finance</b> Ministry. "
       "Maharatna's net profit condition is <b>₹5,000 crore</b>; its investment limit is also <b>₹5,000 crore</b>.")
+ key("14 Maharatnas (latest HAL, Oct 2024); 29 Navratnas (latest CPCL, GRSE, June 2026); RCF Navratna 29 Aug 2023 — first fertilizer PSU; NFL is also a Navratna; "
      "Navratna limit ₹1,000 crore, Maharatna ₹5,000 crore; DPE under Finance Ministry.",
      "Most likely to be asked")
)),

S("r-business", "Business and Corporate News (2026)", (
plain("PSU papers like corporate news: the <b>biggest IPO</b>, <b>big takeovers</b>, <b>new CEOs</b> and <b>disinvestment</b>.")
+ table(["News", "Fact"],
  ["<b>Largest IPO in India's history</b>", "<b>Jio Platforms</b> — about ₹30,213 crore; listed 28 Oct 2026 at a 21% premium"],
  ["<b>IDBI Bank sale</b>", "<b>Fairfax Financial</b> (Prem Watsa) won 60.72% (government + LIC) at ₹81 a share, ≈ ₹52,878 crore; Cabinet nod Oct 2026; RBI approval pending"],
  ["Biggest Indian pharma buy abroad", "<b>Sun Pharma</b> buying <b>Organon</b> (USA) for about $11.75 billion"],
  ["Banking", "Emirates NBD taking about 60% of <b>RBL Bank</b>; PFC–REC merger in progress"],
  ["Disinvestment receipts", "2025-26: ₹45,306 crore (incl. asset monetisation); 2026-27 target ₹80,000 crore"],
  ["Unicorns", "India <b>3rd–4th</b> in the world by count (Hurun 2026: 61); Bengaluru leads"])
+ h("Who heads what")
+ table(["Company", "Head"],
  ["<b>Apple</b>", "<b>John Ternus</b> became CEO on 1 Sept 2026; Tim Cook is executive chairman"],
  ["<b>Infosys</b>", "Salil Parekh; <b>Ashiss Kumar Dash</b> named CEO-designate (takes over 1 April 2027)"],
  ["Tata Sons", "N. Chandrasekaran (board gave him a 3rd term in Sept 2026; Tata Trusts objected)"],
  ["TCS", "K. Krithivasan"], ["Google / Alphabet", "Sundar Pichai"], ["Microsoft", "Satya Nadella"],
  ["OpenAI", "Sam Altman"], ["NPCI", "Dilip Asbe"], ["SEBI", "Tuhin Kanta Pandey"], ["LIC", "R. Doraiswamy"])
+ trap("India's biggest IPO is now <b>Jio Platforms (2026)</b>, not LIC (2022, ₹21,000 crore) or Hyundai India (2024, ₹27,870 crore). "
       "Apple's new CEO is <b>John Ternus</b>.")
+ key("Largest IPO — Jio Platforms (Oct 2026); IDBI Bank → Fairfax (60.72%); Sun Pharma–Organon; Apple CEO John Ternus; Infosys CEO-designate Ashiss Kumar Dash.",
      "Most likely to be asked")
)),
]
