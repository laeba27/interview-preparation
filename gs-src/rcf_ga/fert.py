"""Part 2 — India's fertilizer sector: policy, prices and subsidy, production and imports, plants, nano fertilizers,
green ammonia. Researched 2 Dec 2026 (PIB / pmindia via search text, Lok Sabha replies, newsonair, Business Today,
Drishti quoting PIB). Press-only figures are written as 'about' or flagged.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 2 — India's Fertilizer Sector"
NAV = "Fertilizer Sector"

SECTIONS = [

S("r-fert-policy", "Fertilizer Policy: The Timeline", (
plain("The government controls fertilizer prices so that farmers can afford them, and pays companies a <b>subsidy</b> to cover the gap. "
      "Two systems run side by side: <b>urea</b> has a fixed selling price (MRP) set by the government, while <b>P&amp;K fertilizers</b> "
      "(DAP, MOP, NPK) get a fixed subsidy per kg of nutrient (NBS) and companies set the price.",
      analogy="For urea, the government fixes the bus fare and pays the bus company whatever it costs to run. For DAP and NPK, "
              "the government gives a fixed amount per passenger, and the company decides the fare.")
+ table(["Year", "Policy", "What it did"],
  ["1955 / <b>1985</b>", "Essential Commodities Act → <b>Fertiliser (Control) Order, 1985</b>", "Fertilizer is an 'essential commodity'; FCO fixes quality standards, licences dealers, punishes diversion"],
  ["1973", "Fertilizer (Movement Control) Order", "Controls movement between states (against diversion)"],
  ["1977", "Retention Price Scheme (RPS)", "Each urea plant paid its own cost + 12% return on net worth"],
  ["1992", "Decontrol of P&amp;K", "DAP, MOP prices freed; subsidy later added as 'concession'"],
  ["2003", "New Pricing Scheme (urea)", "Replaced RPS; groups of plants by feedstock and age"],
  ["<b>1 April 2010</b>", "<b>Nutrient Based Subsidy (NBS)</b> for P&amp;K", "Fixed subsidy per kg of N, P, K, S; covers 28 grades of P&amp;K fertilizers"],
  ["2012 (amended 2014)", "New Investment Policy (NIP-2012)", "Brought 6 new urea plants (Gorakhpur, Sindri, Barauni, Ramagundam, Talcher + 2 private); expired Oct 2019"],
  ["<b>2015</b>", "<b>New Urea Policy-2015</b>; <b>gas pooling</b>; <b>100% neem-coated urea</b> (May 2015)", "Energy norms for 25 gas plants; one pooled gas price for all urea plants; neem coating stops diversion to industry"],
  ["<b>1 March 2018</b>", "<b>45-kg urea bag</b>", "Replaced the 50-kg bag"],
  ["2018", "<b>DBT in fertilizers</b>", "Subsidy paid to companies only after sale on a <b>PoS machine</b> with the buyer's Aadhaar; tracked on <b>iFMS</b>"],
  ["<b>Oct 2022</b>", "<b>One Nation One Fertiliser</b> — PM Bhartiya Janurvarak Pariyojana (PMBJP)", "Single brand '<b>Bharat</b>' (Bharat Urea, Bharat DAP...); company name only in small print; launched by the PM on 17 Oct 2022 with 600 <b>PM Kisan Samriddhi Kendras</b>"],
  ["March 2023", "<b>Nano DAP</b> notified under FCO", "IFFCO's liquid DAP; Nano Urea came in 2021"],
  ["<b>28 June 2023</b>", "<b>PM-PRANAM</b>; <b>Urea Gold</b>; MDA for organic manure", "PM-PRANAM rewards states that cut chemical fertilizer use (50% of the subsidy saved goes to the state). Urea Gold = sulphur-coated urea. ₹1,500/tonne Market Development Assistance for fermented organic manure from Gobardhan plants"],
  ["March 2026", "FCO amendments on nano fertilizers", "Dose changed to 75% normal fertilizer + 25% nano; <b>forced sale (tagging)</b> of nano fertilizers with urea/DAP banned"],
  ["<b>15 July 2026</b>", "<b>National Investment Policy for Urea-2026 (NIPU-2026)</b>", "For <b>new gas-based urea plants</b>: 8–9 plants of about 12.7 lakh tonnes each (~10 MT more); return on equity 12–16%; same rules for PSU, private and cooperative"])
+ trap("NBS (2010) applies to <b>P&amp;K</b> fertilizers, <b>not urea</b>. Urea's price is fixed by the government. The 'Bharat' brand is under <b>PMBJP</b> (One Nation One Fertiliser). "
       "PM-<b>PRANAM</b> is about <b>reducing</b> chemical fertilizer use, not about subsidy for companies.")
+ key("FCO 1985 (under ECA 1955); NBS 1 April 2010 for P&amp;K; New Urea Policy 2015 + 100% neem coating 2015; 45-kg bag 2018; DBT through PoS 2018; "
      "One Nation One Fertiliser 'Bharat' brand Oct 2022 + PMKSKs; PM-PRANAM June 2023; NIPU-2026 (July 2026) for new urea plants.",
      "Most likely to be asked")
)),

S("r-fert-subsidy", "Prices and Subsidy", (
plain("Farmers pay only a small part of the real cost of urea. The rest — often more than 80% — is the government subsidy. "
      "Fertilizer subsidy is the <b>second-largest subsidy</b> after food.")
+ h("What a farmer pays")
+ table(["Fertilizer", "Price to farmer", "Note"],
  ["<b>Urea</b>", "<b>₹242 per 45-kg bag</b> (about ₹5,380 per tonne), excluding neem-coating charge and taxes", "Fixed by government; unchanged since 1 March 2018 (when the bag went from 50 kg to 45 kg)"],
  ["<b>DAP</b>", "<b>₹1,350 per 50-kg bag</b>", "Kept unchanged for Rabi 2026-27; companies get a <b>special package of ₹3,500 per tonne</b> on top of NBS (since April 2024)"],
  ["NPK, MOP, SSP", "Set by companies", "Under NBS; must be 'reasonable'"])
+ h("NBS rates (₹ per kg of nutrient)")
+ table(["Season", "N", "P", "K", "S", "Total P&amp;K subsidy"],
  ["Rabi 2025-26", "43.02", "47.96", "2.38", "2.87", "₹37,952 crore"],
  ["Kharif 2026 (Apr–Sept, Cabinet 8 Apr 2026)", "47.32", "52.76", "2.38", "3.16", "₹41,534 crore"],
  ["<b>Rabi 2026-27</b> (Oct 2026–Mar 2027, Cabinet 11 Nov 2026)", "<b>94.21</b>", "<b>66.11</b>", "2.38", "10.42", "<b>₹62,370 crore</b> (+64%)"])
+ p("The Rabi 2026-27 rates jumped because world prices of ammonia, DAP and LNG rose after the <b>2026 West Asia / Strait of Hormuz crisis</b>. "
    "The government raised the subsidy so that the DAP price to farmers stayed at ₹1,350.")
+ h("Subsidy in the Budget")
+ table(["Year", "Fertilizer subsidy"],
  ["2025-26 (revised estimate)", "About ₹1.86 lakh crore"],
  ["<b>2026-27 (budget estimate)</b>", "About <b>₹1.71 lakh crore</b> (urea ≈ ₹1.17 lakh crore + NBS ≈ ₹54,000 crore) — likely to be exceeded because of the price shock"])
+ trap("₹242 is the price of a <b>45-kg</b> urea bag (not 50 kg). DAP is ₹1,350 for a <b>50-kg</b> bag. The NBS rate for <b>potash (K)</b> stayed at ₹2.38/kg — "
       "the big rise was for N and P.")
+ key("Urea ₹242 per 45-kg bag (since 2018); DAP ₹1,350 per 50-kg bag + ₹3,500/tonne special package; Rabi 2026-27 NBS ₹62,370 crore (N ₹94.21/kg); "
      "fertilizer subsidy 2026-27 BE ≈ ₹1.71 lakh crore; fertilizer = second-largest subsidy after food.",
      "Most likely to be asked")
)),

S("r-fert-supply", "Production, Imports and the 2026 Gas Shock", (
plain("India makes most of its own urea but still imports a large part. For phosphates it depends heavily on imports, and for "
      "potash it imports <b>everything</b>. Urea is made from <b>natural gas</b>, much of it imported as LNG from West Asia.")
+ table(["Item", "Figure"],
  ["Urea production", "306.67 lakh tonnes (2024-25); <b>293.26 lakh tonnes</b> (2025-26). Record: 314.07 LT (2023-24)"],
  ["Urea demand", "About <b>40 million tonnes</b> a year, growing about 5% a year → a gap of about 10 MT"],
  ["Urea imports 2025-26", "About <b>103.5 lakh tonnes</b> — nearly double the year before (56.5 LT)"],
  ["DAP imports 2025-26", "About 62 lakh tonnes"],
  ["Urea plants", "About <b>33 operating units</b>, capacity about 269 lakh tonnes a year; almost all <b>gas-based</b>"],
  ["Potash (MOP)", "<b>100% imported</b>"],
  ["Main import sources", "Urea: <b>Oman</b> (top), other Gulf states, Russia, China. DAP: <b>Saudi Arabia</b> (top), Morocco, Russia, China"],
  ["Total NPK use", "32.9 million tonnes of nutrients (2024-25), up from 25.6 MT in 2014-15"],
  ["Actual N:P:K ratio", "About <b>10 : 4 : 1</b> against the ideal <b>4 : 2 : 1</b> — far too much nitrogen"],
  ["Urea's share", "About 60% of all fertilizer used"])
+ h("The 2026 gas shock")
+ ul("The West Asia conflict and disruption in the <b>Strait of Hormuz</b> (March 2026) cut LNG supplies; urea plants ran at about half capacity and fertilizer output fell about 25% in March 2026.",
     "About <b>86%</b> of the fertilizer sector's LNG comes from West Asia. Iran declared Hormuz open on 17 April 2026, but shipping stayed disrupted until the <b>US–Iran peace deal in mid-June 2026</b>; four fertilizer ships crossed on 22 June.",
     "The old goal of <b>ending urea imports by the end of 2025</b> was missed. <b>NIPU-2026</b> is the new plan to close the gap.")
+ trap("Potash is <b>100%</b> imported (no Indian mines yet; Rajasthan blocks were only auctioned in 2025). Urea's feedstock is <b>natural gas</b>, not coal — "
       "except the Talcher plant, which will use <b>coal gasification</b>.")
+ key("Urea demand ≈ 40 MT, production ≈ 30 MT, imports ≈ 10 MT (2025-26); potash 100% imported; Oman top urea supplier, Saudi Arabia top DAP supplier; "
      "N:P:K ≈ 10:4:1 vs ideal 4:2:1; Hormuz crisis March 2026 cut LNG and urea output.",
      "Most likely to be asked")
)),

S("r-fert-plants", "Revived Plants and New Projects", (
plain("In the 1990s–2000s several old urea plants of the Fertilizer Corporation of India (FCIL) and Hindustan Fertilizer Corporation (HFCL) "
      "were closed. Since 2015 the government has been <b>reviving</b> them through joint ventures with gas and coal PSUs.")
+ table(["Plant", "Company (JV)", "State", "Status"],
  ["<b>Ramagundam</b>", "RFCL (NFL, EIL, FCIL)", "Telangana", "Production from March 2021; dedicated Nov 2022"],
  ["<b>Gorakhpur</b>", "<b>HURL</b> — Hindustan Urvarak &amp; Rasayan Ltd (NTPC, Coal India, IOCL, FCIL, HFCL)", "Uttar Pradesh", "Dedicated 7 Dec 2021"],
  ["<b>Sindri</b>", "HURL", "Jharkhand", "Production Nov 2022; dedicated 2 March 2024"],
  ["<b>Barauni</b>", "HURL", "Bihar", "Production Oct 2022; dedicated 2 March 2024"],
  ["<b>Talcher</b>", "<b>Talcher Fertilizers Ltd</b> (<b>RCF</b>, GAIL, Coal India, FCIL)", "Odisha", "India's first <b>coal-gasification</b> urea plant, ~1.27 MT a year; about 71% complete; target <b>December 2027</b>"],
  ["<b>Namrup-IV</b>", "BVFCL-led JV (Assam govt 40%, NFL, OIL, HURL, BVFCL)", "Assam", "Approved 19 March 2025; ₹10,601 crore; 12.7 lakh tonnes; 4 years to build"],
  ["<b>Vidarbha</b> (planned)", "<b>GAIL + RCF</b> MoU (29 July 2026)", "Maharashtra", "1.27 MT a year gas-based urea plant — <b>first project under NIPU-2026</b>"])
+ trap("RCF is a partner in <b>Talcher</b> (coal gasification, Odisha) and in the new <b>Vidarbha</b> plant with GAIL. HURL runs Gorakhpur, Sindri and Barauni; "
       "RFCL runs Ramagundam. Sindri (1951) was India's first public-sector fertilizer plant — and it was revived by HURL.")
+ key("Revived: Gorakhpur, Sindri, Barauni (HURL), Ramagundam (RFCL), Talcher (TFL — RCF/GAIL/CIL/FCIL, coal gasification, target Dec 2027). "
      "New: Namrup-IV (Assam), GAIL–RCF Vidarbha plant (first under NIPU-2026).",
      "Most likely to be asked")
)),

S("r-fert-nano", "Nano Fertilizers and Green Ammonia", (
plain("<b>Nano fertilizers</b> are liquid fertilizers with very small particles, sprayed on leaves. <b>Green ammonia</b> is ammonia made with "
      "hydrogen from renewable power instead of natural gas — the future of fertilizer plants.")
+ h("Nano fertilizers")
+ table(["Fact", "Answer"],
  ["First", "<b>IFFCO Nano Urea</b> (2021) — claimed that one <b>500 ml bottle</b> replaces one bag of urea; world's first nano urea plant at <b>Kalol</b> (Gujarat)"],
  ["Nano DAP", "Notified under FCO in <b>March 2023</b>; production at Kalol, later Aonla and Phulpur (UP)"],
  ["Nano Urea Plus", "Specifications notified April 2024 (16% N)"],
  ["Other plants", "Bengaluru, Deoghar (Jharkhand), Assam"],
  ["Sales 2025-26", "About 1.45 crore bottles of nano urea and 65 lakh of nano DAP — only 10–15% of capacity"],
  ["Doubts", "A Punjab Agricultural University study (2024) found yields fell about 13% in rice and 17% in wheat; in 2026 the FCO changed the dose to 75% normal + 25% nano, "
   "banned forced sale, and asked for trials on 12 crops under ICAR"])
+ h("Green hydrogen and green ammonia")
+ table(["Fact", "Answer"],
  ["<b>National Green Hydrogen Mission</b>", "Approved <b>4 Jan 2023</b>; ₹19,744 crore; target <b>5 million tonnes</b> of green hydrogen a year by <b>2030</b>"],
  ["<b>SIGHT</b>", "Strategic Interventions for Green Hydrogen Transition — ₹17,490 crore incentive part of the mission"],
  ["Green ammonia auctions", "SECI auctions (2025) for fertilizer plants; first price about ₹55.75/kg (Paradeep Phosphates); lowest about ₹50/kg"],
  ["Why it matters to RCF", "Ammonia plants use grey hydrogen from gas; switching to green hydrogen cuts emissions and LNG imports"])
+ trap("Nano urea was developed by <b>IFFCO</b> (a cooperative), not RCF. Green hydrogen is made by <b>electrolysis using renewable power</b>; grey hydrogen comes from natural gas; "
       "blue hydrogen is grey hydrogen with carbon capture.")
+ key("IFFCO Nano Urea 2021, Kalol, 500 ml = 1 bag (claim); Nano DAP March 2023; 2026 FCO: 75:25 dose, no forced sale. Green Hydrogen Mission Jan 2023, ₹19,744 crore, 5 MMT by 2030, SIGHT.",
      "Most likely to be asked")
)),
]
