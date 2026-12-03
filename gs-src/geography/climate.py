from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 4 — Climate, Soils, Vegetation and Wildlife"
NAV = "Climate, Soils &amp; Forests"

MONTHS = "JFMAMJJASOND"


def seasons_svg():
    x0, w = 40, 56
    groups = [(0, 2, "Winter", False), (2, 5, "Summer (pre-monsoon)", False),
              (5, 9, "South-west monsoon", True), (9, 12, "Post-monsoon (NE monsoon)", False)]
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 160" role="img" aria-label="The four seasons of India across the twelve months, with monsoon dates">']
    for a, b, name, acc in groups:
        x, width = x0 + a * w, (b - a) * w
        if acc:
            out.append(f'<rect class="d-fill-accent" x="{x}" y="45" width="{width}" height="40" rx="4"/>')
        out.append(f'<rect class="{"d-box-accent" if acc else "d-box"}" x="{x}" y="45" width="{width}" height="40" rx="4"/>')
        out.append(f'<text class="{"d-accent-text" if acc else "d-label"}" x="{x + width / 2:.0f}" y="34" text-anchor="middle">{name}</text>')
    for i, m in enumerate(MONTHS):
        out.append(f'<text class="d-mono" x="{x0 + i * w + w / 2:.0f}" y="70" text-anchor="middle">{m}</text>')
    marks = [(96, 1, "Western disturbances"), (208, 2, "Loo · mango showers"), (320, 1, "1 Jun: onset, Kerala"),
             (389, 2, "8 Jul: covers all India"), (518, 1, "17 Sep: withdrawal starts"), (628, 2, "Oct–Dec: rain on TN coast")]
    for x, lvl, label in marks:
        y = 114 if lvl == 1 else 138
        out.append(f'<path class="d-dash" d="M{x} 85V{y - 12}"/>')
        out.append(f'<text class="d-sub" x="{x}" y="{y}" text-anchor="middle">{label}</text>')
    out.append('</svg>')
    out.append('<figcaption>The four seasons used by the India Meteorological Department (IMD), with the <b>normal</b> monsoon dates (revised by IMD in 2020). Real onset dates move by a week or two each year.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


SECTIONS = [

S("g-climate", "Climate and the Monsoon", (
plain("India has a <b>tropical monsoon</b> climate. 'Monsoon' means a <b>seasonal reversal of winds</b>: in summer, moist winds blow from the sea to the land and bring rain; in winter, dry winds blow from the land to the sea.",
      "About <b>three-quarters</b> of India's yearly rain falls in the four monsoon months, June to September.",
      analogy="In summer the land heats up faster than the sea, like a hot pan next to a bucket of water. Air rises over the hot land, and moist sea air rushes in to take its place — bringing rain.")
+ seasons_svg()
+ h("What controls India's climate")
+ ul("<b>Latitude</b>: the Tropic of Cancer splits India into tropical and sub-tropical zones.",
     "<b>The Himalayas</b>: block cold Central Asian winds in winter and trap the monsoon winds, so the rain falls on India.",
     "<b>Distance from the sea</b>: coasts have mild (maritime) climates; the interior has extreme (continental) climates.",
     "<b>Jet streams</b> and the movement of the <b>ITCZ</b> (Inter-Tropical Convergence Zone) northwards in summer.",
     "<b>El Niño</b> (warm Pacific) usually <b>weakens</b> the monsoon; a <b>positive Indian Ocean Dipole (IOD)</b> helps it.")
+ h("How the south-west monsoon arrives")
+ ul("Two branches: the <b>Arabian Sea branch</b> hits the Western Ghats first; the <b>Bay of Bengal branch</b> goes to the north-east and then west along the Ganga plains.",
     "The windward side of the Western Ghats gets heavy rain; the leeward (east) side is a <b>rain-shadow</b> area (interior Maharashtra and Karnataka).",
     "<b>Mawsynram</b> (and nearby Cherrapunji/Sohra) in Meghalaya get the most rain in the world — the Bay branch is trapped by the funnel-shaped Khasi hills.",
     "Driest places: <b>western Rajasthan</b> (Jaisalmer) and <b>Leh</b> (Ladakh).",
     "Tamil Nadu's coast gets most of its rain in <b>October–December</b> from the retreating (north-east) monsoon, because the SW monsoon passes parallel to it.")
+ h("Local winds and storms")
+ table(["Name", "Where", "What"],
  ["<b>Loo</b>", "North Indian plains", "Hot, dry, dusty winds in May–June afternoons"],
  ["<b>Mango showers</b>", "Kerala, Karnataka", "Pre-monsoon rain that helps mangoes ripen"],
  ["<b>Blossom (cherry) showers</b>", "Karnataka, Kerala", "Help coffee plants flower"],
  ["<b>Kalbaisakhi (Nor'westers)</b>", "West Bengal, Assam", "Violent evening thunderstorms in April–May; in Assam called 'tea showers'"],
  ["<b>Western disturbances</b>", "North-west India", "Winter rain from the Mediterranean — good for <b>wheat</b> (rabi)"],
  ["'October heat'", "Plains", "Hot, humid weather when the monsoon retreats"])
+ trap("The <b>NE monsoon</b> gives rain to <b>Tamil Nadu</b> in winter; the SW monsoon gives most of the country its rain in summer. Winter rain in Punjab comes from <b>western disturbances</b>, not the monsoon.")
)),

S("g-soils", "Soils", (
plain("Soil is broken-down rock mixed with dead plants. Its type depends on the parent rock, rain and temperature. ICAR groups India's soils into <b>8 major types</b>.")
+ table(["Soil", "Where", "Good for", "Remember"],
  ["<b>Alluvial</b>", "Northern plains, river deltas, coasts", "Rice, wheat, sugarcane, pulses", "<b>Largest area</b> (about 40%+); rich in potash; poor in phosphorus (NCERT) and usually nitrogen; bhangar (old) and khadar (new)"],
  ["<b>Black (Regur)</b>", "Deccan Traps — Maharashtra, Gujarat, MP, parts of Karnataka/Telangana", "<b>Cotton</b> ('black cotton soil'), soybean, jowar", "From <b>basalt</b>; holds water; swells when wet, cracks when dry (<b>self-ploughing</b>); rich in iron, lime, magnesium; poor in nitrogen, phosphorus, humus"],
  ["<b>Red and yellow</b>", "Eastern and southern Deccan, Odisha, Chhattisgarh", "Millets, pulses, groundnut (with fertiliser)", "Red from <b>iron oxide</b>; yellow when hydrated; poor in nitrogen and humus"],
  ["<b>Laterite</b>", "Heavy-rain, hot areas: Western Ghats, Kerala, Karnataka, Odisha, NE hills", "Tea, coffee, <b>cashew</b>, rubber", "Formed by <b>leaching</b>; acidic; hardens in air — used for <b>bricks</b>"],
  ["Arid (desert)", "Western Rajasthan", "Bajra, with irrigation", "Sandy, saline; low humus"],
  ["Saline and alkaline", "Dry areas, over-irrigated Punjab/Haryana, coasts", "Barley, salt-tolerant crops after treatment (gypsum)", "Called <b>reh, kallar, usar</b>"],
  ["Peaty and marshy", "Kerala (<b>kari</b> soils), Sundarbans, coastal Odisha", "Rice (after drainage)", "Rich in organic matter; acidic"],
  ["Forest and mountain", "Himalayan and hill slopes", "Tea, fruits, spices", "Thin; humus-rich in valleys, acidic on top"])
+ ul("Soil erosion: <b>gullies and ravines</b> (Chambal badlands), sheet erosion, wind erosion in Rajasthan. Remedies: contour ploughing, terraces, shelter belts, strip cropping.",
     "<b>Soil Health Card</b> scheme (2015): tells each farmer the nutrients in their soil.")
+ key("<b>Black</b> = cotton + basalt + self-ploughing. <b>Laterite</b> = leaching + cashew + bricks. <b>Red</b> = iron oxide. <b>Alluvial</b> = largest area.")
)),

S("g-forests", "Natural Vegetation and Wildlife", (
plain("What grows naturally depends mostly on <b>rainfall</b>. More rain → taller, evergreen forests; less rain → deciduous trees, then thorny scrub.")
+ table(["Forest type", "Rainfall", "Where", "Trees"],
  ["<b>Tropical evergreen</b> (rainforest)", "Over 200 cm", "Western Ghats, NE, Andaman &amp; Nicobar", "Ebony, mahogany, rosewood, rubber"],
  ["<b>Tropical deciduous</b> (monsoon forests)", "70–200 cm", "Most of India — the <b>most widespread</b> type", "<b>Teak</b>, <b>sal</b>, sandalwood, bamboo, shisham"],
  ["<b>Thorn and scrub</b>", "Below 70 cm", "Rajasthan, Gujarat, dry Deccan", "Acacia, babool, khejri, cactus"],
  ["<b>Montane</b>", "Varies with height", "Himalayas, Nilgiris (<b>shola</b>)", "Oak, chestnut, deodar, pine, fir; alpine meadows high up"],
  ["<b>Mangrove (tidal)</b>", "Coastal deltas", "<b>Sundarbans</b> (largest), Bhitarkanika, Godavari–Krishna deltas, Andamans", "<b>Sundari</b> tree; roots stick out of the mud"])
+ ul("<b>India State of Forest Report 2023</b> (released Dec 2024): forest cover about <b>21.76%</b> of the area; forest + tree cover about <b>25.17%</b>. The National Forest Policy (1988) target is 33%.",
     "Largest forest area: <b>Madhya Pradesh</b>, then Arunachal Pradesh and Chhattisgarh. Highest share of area under forest (state): <b>Mizoram</b>.")
+ h("Protected areas")
+ table(["Park / reserve", "State", "Known for"],
  ["<b>Jim Corbett</b>", "Uttarakhand", "<b>First national park</b> (1936, as Hailey NP); Project Tiger started here (1973)"],
  ["<b>Kaziranga</b>", "Assam", "<b>One-horned rhinoceros</b>; UNESCO"], ["<b>Gir</b>", "Gujarat", "<b>Asiatic lion</b> — its only wild home"],
  ["<b>Sundarbans</b>", "West Bengal", "Royal Bengal tiger in mangroves; UNESCO"], ["<b>Hemis</b>", "Ladakh", "<b>Largest national park</b>; snow leopard"],
  ["<b>Keibul Lamjao</b>", "Manipur", "Only floating park; Sangai (brow-antlered deer)"], ["Kanha", "MP", "Barasingha (swamp deer)"],
  ["Keoladeo (Bharatpur)", "Rajasthan", "Birds; UNESCO"], ["Manas", "Assam", "Tigers, pygmy hog; UNESCO"],
  ["Silent Valley", "Kerala", "Lion-tailed macaque"], ["Eravikulam", "Kerala", "Nilgiri tahr"], ["Dachigam", "J&amp;K", "Hangul (Kashmir stag)"],
  ["<b>Kuno</b>", "MP", "<b>Cheetahs</b> brought from Namibia (2022) and South Africa — Project Cheetah"],
  ["Desert NP", "Rajasthan", "Great Indian Bustard"], ["Great Himalayan NP; Nanda Devi &amp; Valley of Flowers", "Himachal; Uttarakhand", "UNESCO natural sites"])
+ h("Conservation projects and counts")
+ ul("<b>Project Tiger</b> 1973 (Corbett first). India has about <b>three-quarters</b> of the world's wild tigers. Tiger reserves: <b>58</b> (as of 2025 — the number keeps rising).",
     "<b>Project Elephant</b> 1992. <b>Project Cheetah</b> 2022.",
     "<b>Biosphere reserves</b>: 18; first was the <b>Nilgiri</b> (1986); <b>13</b> are in UNESCO's Man and Biosphere network (the Cold Desert reserve, Himachal, became the 13th in Sept 2025). Largest: Kachchh.",
     "<b>Ramsar wetlands</b>: India joined in 1982; first sites <b>Chilika</b> and <b>Keoladeo</b>. <b>103</b> as of Nov 2026 (100th: Surha Tal, UP, June 2026; latest: Sukhna Lake and Sauj Jheel, Oct 2026) — the count keeps rising, so check the official list before the exam. <b>Tamil Nadu</b> has the most.")
+ trap("Largest national park = <b>Hemis</b> (Ladakh), not Corbett — Corbett is the <b>oldest</b>. Most widespread forest = tropical <b>deciduous</b>, not evergreen.")
)),
]
