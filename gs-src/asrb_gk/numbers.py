"""Last section of Part 3: every dated economy number in one place (refresh before the exam).

Sources checked 1 Dec 2026: MoSPI press notes (GDP Q1/Q2 FY27, CPI Oct 2026), DD News (WPI Oct 2026), RBI MPC
(Oct 2026 hike), newsonair (GST Oct 2026, forex), WIPO GII 2026, GHI 2026, PRS (16th FC).
"""
from h import S, plain, key, trap, note, h, p, ul, table

SECTIONS = [

S("x-numbers", "Latest Economy Numbers and Office Holders (Nov 2026)", (
note("Correct as of <b>1 December 2026</b>. Numbers change every month. Check them again in the week before the exam. "
     "The RBI's next policy meeting is <b>2–4 December 2026</b>, and November CPI comes out on 14 December.")
+ h("GDP")
+ table(["Item", "Figure", "Released"],
  ["New GDP base year", "<b>2022-23</b> (replaced 2011-12)", "27 Feb 2026"],
  ["GDP growth 2025-26 (provisional)", "<b>7.7%</b> real; nominal GDP ≈ <b>₹346 lakh crore</b>", "5 June 2026 (second advance estimate in Feb was 7.6%)"],
  ["Q1 2026-27 (April–June)", "<b>7.8%</b>", "31 Aug 2026"],
  ["Q2 2026-27 (July–Sept)", "<b>7.9%</b>; first half of 2026-27 = 7.9%", "30 Nov 2026"],
  ["RBI's GDP forecast for 2026-27", "7.1%", "October 2026 policy"])
+ h("Inflation")
+ table(["Item", "Figure", "Note"],
  ["New CPI base year", "<b>2024 = 100</b>", "Launched 12 Feb 2026; 358 items; food weight cut to about 37% (from 42.6%)"],
  ["CPI inflation, October 2026", "<b>6.09%</b>", "Above the RBI's 6% upper limit; food inflation 8.94%"],
  ["WPI inflation, October 2026", "<b>12.29%</b>", "WPI base 2022-23; fuel and power 32.84%"],
  ["Inflation target", "4% (band 2–6%)", "For April 2026 – March 2031"])
+ h("RBI policy rates (after the October 2026 meeting)")
+ table(["Rate", "Value"],
  ["<b>Repo rate</b>", "<b>5.50%</b> — raised by 0.25 points on 7 Oct 2026, the first hike since Feb 2023 (it was 5.25% all year before that)"],
  ["Stance", "'Calibrated tightening' (changed from neutral)"],
  ["SDF", "5.25%"], ["MSF = Bank Rate", "5.75%"], ["CRR", "3%"], ["SLR", "18%"])
+ h("Budget, tax and trade")
+ table(["Item", "Figure"],
  ["Fiscal deficit target 2026-27", "<b>4.3%</b> of GDP (2025-26 revised: 4.4%)"],
  ["Capital expenditure 2026-27", "<b>₹12.2 lakh crore</b>"],
  ["States' share of central taxes", "<b>41%</b> — 16th Finance Commission (chair Arvind Panagariya), covering 2026-27 to 2030-31; report tabled 1 Feb 2026; new criterion = a state's contribution to GDP"],
  ["GST collection, October 2026", "<b>₹2.31 lakh crore</b> gross (+23%)"],
  ["GST slabs", "5% and 18%, plus 40% for sin and luxury goods (since 22 Sept 2025)"],
  ["Forex reserves", "<b>$719.55 billion</b> (week to 6 Nov 2026); record $785.7 billion (week to 4 Sept 2026)"])
+ h("India's rank in global indices (2026)")
+ table(["Index", "India's rank", "Published by"],
  ["Global Hunger Index 2026", "<b>100th of 122</b> ('serious'); 102nd in 2025", "Concern Worldwide and Welthungerhilfe"],
  ["Global Innovation Index 2026", "<b>38th of 139</b> (unchanged); Switzerland 1st", "WIPO"],
  ["Human Development Index (HDR 2025, latest)", "<b>130th of 193</b>; HDI 0.685", "UNDP"])
+ h("Who holds the office")
+ table(["Office", "Holder"],
  ["Finance Minister", "Nirmala Sitharaman"],
  ["RBI Governor", "<b>Sanjay Malhotra</b> (26th, since 11 Dec 2024)"],
  ["RBI Deputy Governors", "Swaminathan J, Poonam Gupta, S.C. Murmu, <b>Rohit Jain</b> (from 4 May 2026, replaced T. Rabi Sankar)"],
  ["NABARD Chairman", "<b>Shaji K.V.</b> (since 7 Dec 2022)"],
  ["NITI Aayog Vice-Chairperson / CEO", "<b>Ashok Kumar Lahiri</b> (from 24 April 2026, replaced Suman Bery) / <b>Anurag Jain</b> (took charge 17 Aug 2026)"],
  ["16th Finance Commission chair", "Arvind Panagariya"],
  ["Chief Economic Adviser", "V. Anantha Nageswaran"],
  ["SEBI Chairperson", "Tuhin Kanta Pandey"])
+ key("Base years: GDP 2022-23, CPI 2024. Q2 2026-27 GDP 7.9%; 2025-26 GDP 7.7%. CPI Oct 2026 6.09%. Repo 5.50% (hiked Oct 2026). "
      "Fiscal deficit 4.3%. States' share 41%. GHI 100th, GII 38th, HDI 130th.",
      "Most likely to be asked")
)),
]
