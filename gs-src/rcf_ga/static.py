"""Static GK that a chemicals-and-fertilizers PSU likes to ask: chemistry of fertilisers and industrial chemicals,
industry firsts, international bodies, business full forms. The general static GK list is notes/static-gk-250.html.
"""
from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 6 — Static GK for a Chemicals PSU"
NAV = "Static GK"

SECTIONS = [

S("r-chem", "Chemistry Behind Fertilizers and Industrial Chemicals", (
plain("RCF makes ammonia, urea, complex fertilizers and industrial chemicals. A GA paper from a chemical company often asks "
      "simple chemistry: a <b>formula</b>, a <b>process name</b>, or what a chemical is <b>used for</b>. You do not need deep chemistry.",
      analogy="A fertilizer plant is a kitchen with one main recipe: take nitrogen from the air and hydrogen from natural gas, "
              "cook them into ammonia, then turn ammonia into urea and other products.")
+ h("Key chemicals")
+ table(["Chemical", "Formula", "Made by / from", "Used for"],
  ["<b>Ammonia</b>", "NH₃", "<b>Haber–Bosch process</b>: N₂ + 3H₂ ⇌ 2NH₃; iron catalyst, about 400–500°C, 150–250 atm", "Base of all nitrogen fertilizers; refrigerant"],
  ["<b>Urea</b>", "CO(NH₂)₂", "Ammonia + carbon dioxide (Bosch–Meiser process)", "Most used fertilizer (46% N); also in resins, cattle feed, AdBlue/DEF"],
  ["Nitric acid", "HNO₃", "<b>Ostwald process</b> — ammonia oxidised over a platinum–rhodium catalyst", "Ammonium nitrate, explosives, dyes"],
  ["Ammonium nitrate", "NH₄NO₃", "Ammonia + nitric acid", "Explosives for mining, fertilizer (controlled under the Ammonium Nitrate Rules, 2012)"],
  ["Sulphuric acid", "H₂SO₄", "<b>Contact process</b> — V₂O₅ catalyst", "SSP and ammonium sulphate; 'king of chemicals'"],
  ["Phosphoric acid", "H₃PO₄", "Rock phosphate + sulphuric acid", "DAP and complex fertilizers"],
  ["Methanol", "CH₃OH", "Synthesis gas (CO + H₂)", "Formaldehyde, solvents, fuel blending"],
  ["Ammonium bicarbonate", "NH₄HCO₃", "Ammonia + CO₂ + water", "Food industry (baking), leather"],
  ["Hydrogen", "H₂", "Steam reforming of natural gas (grey) or electrolysis with renewable power (<b>green</b>)", "Feedstock for ammonia"])
+ h("Nutrient content of common fertilizers")
+ table(["Fertilizer", "Nutrients (N–P₂O₅–K₂O)", "Note"],
  ["<b>Urea</b>", "46–0–0", "Highest nitrogen of any solid fertilizer"],
  ["<b>DAP</b> (di-ammonium phosphate)", "18–46–0", "Second most used fertilizer in India"],
  ["<b>MOP</b> (muriate of potash, KCl)", "0–0–60", "India imports all of it"],
  ["<b>SSP</b> (single super phosphate)", "0–16–0 + 11% sulphur", "Made in India from rock phosphate"],
  ["Ammonium sulphate", "20.6% N + 24% S", "Good for sulphur-deficient soils"],
  ["CAN (calcium ammonium nitrate)", "25–26% N", "Neutral; used where soil is acidic"],
  ["NPK complexes", "e.g., 10–26–26, 12–32–16, 20–20–0–13, 15–15–15", "'Complex' = several nutrients in one granule"])
+ h("Plant nutrients in one line")
+ ul("<b>17 essential elements</b>. Primary (macro): <b>N, P, K</b>. Secondary: Ca, Mg, S. Micronutrients: Zn, Fe, Mn, Cu, B, Mo, Cl, Ni.",
     "Ideal NPK use ratio for Indian soils: <b>4 : 2 : 1</b>. India uses far more nitrogen than this, mainly because urea is cheap.",
     "<b>Neem coating</b> slows the release of nitrogen and stops urea being diverted to industry.",
     "Nitrogen: leaves and growth. Phosphorus: roots and flowering. Potassium: disease resistance and grain quality.")
+ trap("Haber–Bosch makes <b>ammonia</b>; Ostwald makes <b>nitric acid</b>; the Contact process makes <b>sulphuric acid</b>. "
       "Urea is <b>46%</b> nitrogen; DAP is <b>18–46–0</b>; MOP is <b>60%</b> K₂O.")
+ key("NH₃ by Haber–Bosch (iron catalyst); urea CO(NH₂)₂, 46% N; DAP 18-46-0; MOP 60% K₂O; SSP 16% P₂O₅ + 11% S; HNO₃ by Ostwald; "
      "H₂SO₄ by Contact (V₂O₅); NPK ideal 4:2:1; green hydrogen = electrolysis with renewable power.",
      "Most likely to be asked")
)),

S("r-static", "Industry Firsts, Organisations and Business Full Forms", (
plain("These are the static facts that PSU general-awareness sections repeat most often. "
      "For the wider list, see <a href=\"static-gk-250.html\">Static GK — 250 most asked</a>.")
+ h("Indian industry firsts")
+ table(["First", "Answer"],
  ["First fertilizer plant (public sector)", "<b>Sindri</b> (Jharkhand), 1951 — Fertilizer Corporation of India's first unit"],
  ["First large fertilizer factory (South India)", "<b>FACT</b>, Udyogamandal (Kerala), 1943–47"],
  ["First oil refinery", "Digboi (Assam), 1901"],
  ["First steel plant (private)", "TISCO, Jamshedpur, 1907"],
  ["First cotton mill", "Fort Gloster, near Kolkata, 1818; first successful one: Bombay, 1854"],
  ["First nuclear power plant", "Tarapur (Maharashtra), 1969"],
  ["Largest single-site refinery in the world", "Jamnagar (Reliance)"],
  ["Petrochemical / chemical hub", "<b>Gujarat</b> (Dahej, Hazira, Vadodara) and Maharashtra (Trombay–Thane–Raigad)"])
+ h("International organisations (headquarters)")
+ table(["Body", "HQ", "Body", "HQ"],
  ["FAO", "Rome", "IFAD", "Rome"], ["WFP", "Rome", "WTO", "Geneva"],
  ["ILO", "Geneva", "WHO", "Geneva"], ["IMF / World Bank", "Washington DC", "UNEP", "Nairobi"],
  ["UNIDO (industrial development)", "Vienna", "OPCW (chemical weapons)", "The Hague"],
  ["International Fertilizer Association (IFA)", "Paris", "OPEC", "Vienna"],
  ["International Solar Alliance", "Gurugram (India)", "New Development Bank", "Shanghai"],
  ["AIIB", "Beijing", "ADB", "Manila"])
+ h("Full forms often asked in PSU papers")
+ table(["Short form", "Full form", "Short form", "Full form"],
  ["CPSE", "Central Public Sector Enterprise", "DPE", "Department of Public Enterprises"],
  ["DIPAM", "Department of Investment and Public Asset Management", "MoU", "Memorandum of Understanding"],
  ["CSR", "Corporate Social Responsibility (2% of average net profit, Section 135, Companies Act 2013)", "CVO", "Chief Vigilance Officer"],
  ["CMD", "Chairman and Managing Director", "GeM", "Government e-Marketplace (2016)"],
  ["NBS", "Nutrient Based Subsidy", "FCO", "Fertiliser (Control) Order"],
  ["DAP", "Di-Ammonium Phosphate", "MOP", "Muriate of Potash"],
  ["SSP", "Single Super Phosphate", "PMKSK", "Pradhan Mantri Kisan Samriddhi Kendra"],
  ["IFFCO", "Indian Farmers Fertiliser Cooperative Ltd", "KRIBHCO", "Krishak Bharati Cooperative Ltd"],
  ["FAI", "Fertiliser Association of India", "HURL", "Hindustan Urvarak &amp; Rasayan Ltd"],
  ["LNG", "Liquefied Natural Gas", "EBITDA", "Earnings Before Interest, Taxes, Depreciation and Amortisation"],
  ["IPO / FPO / OFS", "Initial / Follow-on Public Offer / Offer for Sale", "PAT", "Profit After Tax"])
+ h("Corporate law basics")
+ ul("<b>Companies Act, 2013</b> — CSR rule (Section 135): companies with net worth ≥ ₹500 crore, turnover ≥ ₹1,000 crore or net profit ≥ ₹5 crore spend <b>2%</b> of average net profit of the last 3 years.",
     "A <b>Government company</b> has at least <b>51%</b> of its paid-up share capital held by the Central and/or State Government (Section 2(45)).",
     "CPSEs are audited by auditors appointed by the <b>CAG</b> (Article 148 office).",
     "Vigilance in PSUs is overseen by the <b>Central Vigilance Commission</b> (CVC Act 2003); Vigilance Awareness Week is around 31 Oct (Sardar Patel's birthday).")
+ trap("A Government company needs <b>51%</b> government ownership, not 50%. CSR is <b>2%</b> of the <b>average net profit of 3 years</b>, not of turnover. "
       "The OPCW (chemical weapons) is in <b>The Hague</b>; UNIDO is in <b>Vienna</b>.")
+ key("Sindri 1951 = first PSU fertilizer plant; FACT = first large fertilizer factory in Kerala; CSR 2% (Section 135); Government company ≥ 51%; "
      "FAO, IFAD, WFP — Rome; UNIDO — Vienna; ISA — Gurugram.",
      "Most likely to be asked")
)),
]
