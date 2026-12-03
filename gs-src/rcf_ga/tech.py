"""Part 5 — IT and technology awareness for an IT officer. Researched 2 Dec 2026 (PIB factsheets, newsonair,
NPCI data via Inc42, ISRO mission pages, IBM/ACM). Technical subjects themselves are on govt-it-officer.html.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 5 — IT and Technology Awareness"
NAV = "IT &amp; Tech Awareness"

SECTIONS = [

S("r-tech-ai", "AI, Semiconductors and Quantum", (
plain("As an IT candidate you are likely to get a few 'tech current affairs' questions: government missions, their <b>outlay and launch year</b>, "
      "and India's firsts.")
+ h("IndiaAI Mission")
+ table(["Fact", "Answer"],
  ["Approved", "<b>March 2024</b>, <b>₹10,371.92 crore</b> (5 years), under MeitY"],
  ["Compute", "<b>38,000+ GPUs</b> made available at about ₹65 per GPU-hour (Feb 2026)"],
  ["<b>AIKosh</b>", "National platform of datasets and models (7,500+ datasets)"],
  ["Indian foundation models", "First four chosen: <b>Sarvam</b>, Soket, Gnani, Gan; now 12 incl. <b>BharatGen</b> (IIT Bombay), Tech Mahindra, Fractal. Launched: Sarvam 30B/105B, BharatGen Param2"],
  ["<b>AI Impact Summit</b>", "<b>16–20 Feb 2026</b> (some events to 21 Feb), Bharat Mandapam, New Delhi — first in the series in the Global South; <b>New Delhi Declaration on AI Impact</b> (signed by about 88 countries and bodies, incl. US, China, EU)"],
  ["AI rules", "<b>India AI Governance Guidelines</b> (MeitY, 5 Nov 2025): 7 'sutras', 6 pillars; no separate AI law"])
+ h("India Semiconductor Mission (ISM)")
+ table(["Fact", "Answer"],
  ["ISM 1.0", "Dec 2021, ₹76,000 crore; <b>12 projects</b> approved (≈ ₹1.64 lakh crore) in Gujarat, UP, Punjab, Assam, Odisha, Andhra Pradesh"],
  ["First fab", "<b>Tata Electronics – PSMC</b> (Taiwan), <b>Dholera</b>, Gujarat"],
  ["First big chip plant (assembly/test)", "<b>Micron</b>, <b>Sanand</b>, Gujarat"],
  ["<b>ISM 2.0</b>", "Announced in Budget 2026-27; Cabinet approved <b>₹1.27 lakh crore</b> (July 2026)"],
  ["SEMICON India 2026", "5th edition, 17–19 Sept 2026, Yashobhoomi (New Delhi); theme 'Silicon to Systems'"])
+ h("Quantum and supercomputing")
+ ul("<b>National Quantum Mission</b>: approved 2023, <b>₹6,003.65 crore</b>, 2023-24 to 2030-31, run by DST; 4 thematic hubs. "
     "India achieved <b>1,000+ km of quantum-secure communication</b> (April 2026).",
     "QpiAI <b>'Indus'</b> — 25-qubit quantum computer (Bengaluru, 2025).",
     "Supercomputers: <b>PARAM Rudra</b> (2024, National Supercomputing Mission), <b>AIRAWAT</b> (AI supercomputer, Pune).",
     "<b>Turing Award 2025</b> (announced March 2026): <b>Charles H. Bennett</b> and <b>Gilles Brassard</b> — quantum information science, <b>BB84</b> quantum key distribution.")
+ trap("IndiaAI Mission outlay is about <b>₹10,372 crore</b>; the Quantum Mission is about <b>₹6,003 crore</b>; ISM 2.0 is <b>₹1.27 lakh crore</b>. "
       "Dholera has the <b>fab</b> (wafer-making); Sanand (Micron) is <b>assembly and test</b>.")
+ key("IndiaAI Mission March 2024, ₹10,372 crore, 38,000+ GPUs, AIKosh, Sarvam; AI Impact Summit Feb 2026 New Delhi; ISM 2.0 ₹1.27 lakh crore; "
      "Tata–PSMC fab Dholera; Micron Sanand; Quantum Mission ₹6,003 crore; Turing 2025 — Bennett & Brassard (BB84).",
      "Most likely to be asked")
)),

S("r-tech-law", "Digital Laws and Rules", (
plain("These are the laws an IT officer in a PSU must know, because the company has to follow them.")
+ table(["Law / rule", "Key facts"],
  ["<b>IT Act, 2000</b>", "India's first cyber law; Section 66 (hacking), 66C (identity theft), 66D (cheating by impersonation), 43A (compensation); CERT-In under Section 70B"],
  ["<b>IT (Intermediary) Amendment Rules 2026</b>", "In force <b>20 Feb 2026</b>: AI-generated content must be <b>labelled</b>; takedown on official order within <b>3 hours</b> (was 36); deepfake nudity within <b>2 hours</b>"],
  ["<b>Digital Personal Data Protection Act, 2023</b>", "Consent-based use of personal data; 'Data Fiduciary' and 'Data Principal'; penalty up to <b>₹250 crore</b>; Data Protection Board (1 chair + 4 members)"],
  ["<b>DPDP Rules, 2025</b>", "Notified <b>13–14 Nov 2025</b>; phased over 18 months — full duties from about <b>May 2027</b>"],
  ["<b>Telecommunications Act, 2023</b>", "Replaced the Indian Telegraph Act, 1885; satellite spectrum by administrative allotment"],
  ["<b>Online Gaming Act, 2025</b>", "Bans <b>online money games</b>; Rules in force <b>1 May 2026</b>; Online Gaming Authority of India under MeitY; e-sports promoted"],
  ["CERT-In directions (2022)", "Cyber incidents must be reported within <b>6 hours</b>; logs kept for 180 days"],
  ["Cyber help", "<b>1930</b> helpline and cybercrime.gov.in, run by <b>I4C</b> (Ministry of Home Affairs); <b>Sanchar Saathi</b> (DoT) — 14 lakh+ lost phones recovered"])
+ trap("DPDP penalty cap is <b>₹250 crore</b> per breach. CERT-In reporting time is <b>6 hours</b>. The <b>3-hour</b> rule is for takedowns under the 2026 IT Rules. "
       "I4C is under the <b>Home Ministry</b>, CERT-In under <b>MeitY</b>.")
+ key("DPDP Act 2023, Rules Nov 2025 (full by May 2027), ₹250 crore; IT Rules 2026: label AI content, 3-hour takedown; Online Gaming Act 2025 (money games banned); "
      "CERT-In 6 hours; helpline 1930.",
      "Most likely to be asked")
)),

S("r-tech-dpi", "Digital Public Infrastructure, Telecom and Space", (
plain("India's 'digital public infrastructure' (DPI) — Aadhaar, UPI, DigiLocker — is often called the <b>India Stack</b>. Exams ask records and firsts.")
+ table(["Item", "Fact"],
  ["<b>UPI</b> record", "<b>October 2026</b>: <b>25.47 billion</b> transactions worth <b>₹31.53 lakh crore</b> (first month above ₹30 lakh crore)"],
  ["UPI abroad", "Live in <b>11 countries</b>: UAE, France, Bhutan, Sri Lanka, Nepal, Singapore, Mauritius, Qatar, Cambodia, Greece, Maldives"],
  ["NPCI", "Set up 2008 by RBI + IBA; MD &amp; CEO <b>Dilip Asbe</b>; runs UPI, RuPay, IMPS, FASTag, AePS, BHIM"],
  ["e-Rupee (CBDC)", "RBI pilot since Dec 2022 (retail); still small"],
  ["<b>BSNL 4G</b>", "Fully indigenous 4G stack launched <b>27 Sept 2025</b> at Jharsuguda (Odisha) — built by <b>Tejas</b> (radio), <b>C-DOT</b> (core), <b>TCS</b> (integration); 5G-ready"],
  ["6G", "Bharat 6G Vision (2023) — aim to lead 6G by 2030; Bharat 6G Alliance"])
+ h("ISRO in 2025–26")
+ table(["Mission", "Date", "Result"],
  ["<b>NISAR</b> (with NASA) on GSLV-F16", "30 July 2025", "Success — first joint ISRO–NASA Earth satellite"],
  ["PSLV-C62 / EOS-N1", "12 Jan 2026", "<b>Failed</b> (2nd PSLV failure in a row)"],
  ["<b>GSLV-F18 / NVS-03</b> (NavIC)", "30 Oct 2026", "Success — carries an Indian atomic clock"],
  ["<b>Gaganyaan G1</b> (uncrewed, with robot Vyommitra)", "Not yet flown", "Expected 2027; crewed flight 2027–28"],
  ["Bharatiya Antariksh Station", "—", "First module by 2028, full station by 2035"],
  ["SpaDeX", "16 Jan 2025", "India became the 4th country to dock two satellites in space"])
+ trap("UPI works in <b>11</b> countries as of Aug 2026. NISAR is a joint <b>ISRO–NASA</b> mission. Gaganyaan's first uncrewed flight has <b>not</b> happened yet.")
+ key("UPI Oct 2026 record 25.47 bn / ₹31.53 lakh crore; UPI in 11 countries; NPCI 2008, Dilip Asbe; BSNL indigenous 4G Sept 2025 (Tejas, C-DOT, TCS); "
      "NISAR July 2025; NVS-03 Oct 2026; Gaganyaan G1 pending.",
      "Most likely to be asked")
)),
]
