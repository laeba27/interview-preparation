"""Part 3 — Soils (ASRB–ICAR geography page).

Soil formation and profile, physical and chemical properties, ICAR's eight soil groups, the USDA orders found in
India, plant nutrients, problem soils, erosion and conservation, and the schemes/institutes/days that GK papers ask.
Area shares differ between books: the commonly printed NCERT/ICAR figures are given and the spread is noted.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 3 — Soils"
NAV = "Soils"


def profile_svg():
    """A soil profile: O, A, E, B, C, R horizons, top to bottom."""
    x, w, y = 100, 160, 30
    layers = [("O", 26, "Organic layer", "Fallen leaves and humus. Thick in forests, missing in ploughed fields.", False),
              ("A", 52, "Topsoil", "Dark, mixed humus and minerals. Most roots, worms and microbes live here.", True),
              ("E", 36, "Eluviation layer", "Pale, 'washed-out' layer. Water carries clay, iron and humus down.", False),
              ("B", 56, "Subsoil", "Illuviation: the washed-down clay, iron and lime collect here.", False),
              ("C", 52, "Weathered parent rock", "Broken, partly rotted rock. Little life; the raw material of soil.", False),
              ("R", 40, "Bedrock", "Solid, unweathered rock (granite, basalt...).", False)]
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 330" role="img" aria-label="A soil profile with six horizons from the top: O organic, '
           'A topsoil, E eluviation, B subsoil, C weathered parent rock and R bedrock">']
    top = y
    for letter, ht, name, desc, acc in layers:
        if acc:
            out.append(f'<rect class="d-fill-accent" x="{x}" y="{y}" width="{w}" height="{ht}"/>')
        out.append(f'<rect class="{"d-box-accent" if acc else "d-box"}" x="{x}" y="{y}" width="{w}" height="{ht}"/>')
        out.append(f'<text class="{"d-accent-text" if acc else "d-mono"}" x="{x + w / 2:.0f}" y="{y + ht / 2 + 4:.0f}" text-anchor="middle">{letter} horizon</text>')
        out.append(f'<path class="d-dash" d="M{x + w} {y + ht / 2:.0f}H{x + w + 26}"/>')
        out.append(f'<text class="{"d-accent-text" if acc else "d-label"}" x="{x + w + 32}" y="{y + ht / 2 - 3:.0f}">{name}</text>')
        out.append(f'<text class="d-sub" x="{x + w + 32}" y="{y + ht / 2 + 12:.0f}">{desc}</text>')
        y += ht
    solum_end = top + 26 + 52 + 36 + 56
    out.append(f'<path class="d-line" d="M{x - 14} {top}H{x - 22}V{solum_end}H{x - 14}"/>')
    out.append(f'<text class="d-label" x="{x - 30}" y="{(top + solum_end) / 2:.0f}" text-anchor="end">Solum</text>')
    out.append(f'<text class="d-sub" x="{x - 30}" y="{(top + solum_end) / 2 + 15:.0f}" text-anchor="end">(true soil)</text>')
    out.append(f'<text class="d-sub" x="{x + w / 2:.0f}" y="{y + 20}" text-anchor="middle">Depth increases downwards ↓</text>')
    out.append('</svg>')
    out.append('<figcaption>A soil profile is a vertical cut through the soil, like a slice of layered cake. Not every '
               'soil shows all six layers: young soils (new alluvium, desert sand) may have only A over C.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


def ph_svg():
    """The soil pH scale with the usual ranges and crops."""
    x0, unit = 60, 80          # pH 3 sits at x0; one pH unit = 80 px
    def X(v):
        return x0 + (v - 3) * unit
    bands = [(3, 5.5, "Strongly acidic", False), (5.5, 6.5, "Mild acid", False), (6.5, 7.5, "Neutral", True),
             (7.5, 8.5, "Mild alkali", False), (8.5, 11, "Strongly alkaline (sodic)", False)]
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 190" role="img" aria-label="Soil pH scale from 3 to 11: strongly acidic below 5.5, '
           'mildly acidic 5.5 to 6.5, neutral 6.5 to 7.5, mildly alkaline 7.5 to 8.5, strongly alkaline above 8.5, with suitable crops">']
    for a, b, name, acc in bands:
        xa, width = X(a), (b - a) * unit
        if acc:
            out.append(f'<rect class="d-fill-accent" x="{xa}" y="40" width="{width}" height="36" rx="3"/>')
        out.append(f'<rect class="{"d-box-accent" if acc else "d-box"}" x="{xa}" y="40" width="{width}" height="36" rx="3"/>')
        out.append(f'<text class="{"d-accent-text" if acc else "d-sub"}" x="{xa + width / 2:.0f}" y="63" text-anchor="middle">{name}</text>')
    for v in range(3, 12):
        out.append(f'<text class="d-mono" x="{X(v)}" y="94" text-anchor="middle">{v}</text>')
    out.append(f'<text class="d-label" x="{X(3)}" y="26">← more acidic (more H⁺ ions)</text>')
    out.append(f'<text class="d-label" x="{X(11)}" y="26" text-anchor="end">more alkaline (more OH⁻) →</text>')
    marks = [(X(4.25), 1, "Tea, pineapple, rubber"), (X(6.0), 1, "Potato, coffee, oats"),
             (X(7.0), 2, "Most crops: wheat, maize, pulses"), (X(8.0), 1, "Barley, cotton, mustard"),
             (X(9.75), 1, "Usar: gypsum needed")]
    for x, lvl, label in marks:
        yy = 128 if lvl == 1 else 158
        out.append(f'<path class="d-dash" d="M{x:.0f} 76V{yy - 12}"/>')
        out.append(f'<text class="d-sub" x="{x:.0f}" y="{yy}" text-anchor="middle">{label}</text>')
    out.append('</svg>')
    out.append('<figcaption>pH 7 is neutral. Each step of 1 is a <b>ten-fold</b> change: pH 5 is ten times more acidic '
               'than pH 6. Most plant nutrients are easiest to take up between about <b>6.5 and 7.5</b>. Crop ranges are '
               'approximate and differ a little between books.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


SECTIONS = [

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-formation", "What Soil Is, How It Forms, and the Soil Profile", (
plain("<b>Soil</b> is the thin, loose top layer of the land in which plants grow. It is a mix of <b>broken rock "
      "pieces</b> (minerals), <b>organic matter</b> (dead and rotting plants and animals, called <b>humus</b> once it "
      "is well rotted), <b>water</b>, <b>air</b> and countless living things (bacteria, fungi, earthworms).",
      "Soil is not just 'dirt'. It forms very slowly — a commonly quoted figure is <b>a few hundred to about a thousand "
      "years for 2.5 cm (one inch)</b> — but it can be washed away in one heavy storm. That is why soil is treated as a "
      "<b>non-renewable</b> resource on a human time-scale.",
      analogy="Think of soil as a slow-cooked dish: the rock is the raw ingredient, the climate is the stove, plants and "
              "worms are the cooks who stir it, the slope decides whether it spills, and time decides how well it is cooked.")
+ h("What a good soil is made of (by volume)")
+ table(["Part", "Share in an 'ideal' loam soil", "Why it matters"],
  ["Mineral matter (sand, silt, clay)", "<b>About 45%</b>", "The skeleton; supplies K, Ca, Mg and other minerals"],
  ["Organic matter (humus)", "<b>About 5%</b>", "Small share but huge effect: holds water and nutrients, feeds microbes, gives dark colour"],
  ["Water", "<b>About 25%</b>", "Dissolves nutrients so roots can drink them"],
  ["Air", "<b>About 25%</b>", "Roots and microbes need oxygen to breathe"])
+ key("The <b>45 : 5 : 25 : 25</b> split (mineral : organic : water : air). Half of a good soil is <b>pore space</b> "
      "(water + air).")
+ h("Words to know")
+ table(["Term", "Meaning"],
  ["<b>Pedology</b>", "Study of soil as a natural body — how it forms, its layers, its classification"],
  ["<b>Edaphology</b>", "Study of soil in relation to plants and crops (soil fertility, nutrients)"],
  ["<b>Pedogenesis</b>", "The process of soil formation"],
  ["<b>V. V. Dokuchaev</b> (Russia)", "Called the <b>father of soil science / pedology</b>; first showed that climate and vegetation, not just rock, shape soil"],
  ["<b>Weathering</b>", "Breaking of rock in place: <b>physical</b> (heat–cold, frost), <b>chemical</b> (oxidation, hydration, carbonation, solution) and <b>biological</b> (roots, lichens, burrowing animals)"],
  ["<b>Humus</b>", "Dark, well-rotted organic matter; acts like a sponge and a nutrient store"],
  ["<b>Regolith</b>", "All the loose material above solid bedrock (soil + weathered rock)"])
+ h("The five soil-forming factors")
+ p("The American soil scientist <b>Hans Jenny</b> (1941) summed these up as <b>S = f (cl, o, r, p, t)</b> — soil is a "
    "function of <b>cl</b>imate, <b>o</b>rganisms, <b>r</b>elief, <b>p</b>arent material and <b>t</b>ime "
    "(memory aid: <b>CLORPT</b>).")
+ table(["Factor", "What it does", "Indian example"],
  ["<b>Parent material</b> (passive)", "The rock or sediment the soil comes from. Decides texture, colour and the starting minerals.",
   "<b>Basalt</b> of the Deccan Traps → black soil; <b>granite and gneiss</b> → red soil; river silt → alluvial soil"],
  ["<b>Climate</b> (active — the <b>most important</b> factor)", "Rain and temperature control the speed of weathering, leaching and humus build-up.",
   "Heavy rain + heat → leaching → <b>laterite</b> (Kerala, Western Ghats). Dry heat → salts and kankar build up → <b>arid soil</b> (Rajasthan)"],
  ["<b>Organisms</b> (active)", "Plants add organic matter; microbes rot it to humus; earthworms mix and aerate (Charles Darwin called them 'nature's ploughs').",
   "Forest floors in the Himalaya are humus-rich; grassland soils are dark and fertile"],
  ["<b>Relief</b> (topography — passive)", "Slope decides drainage and erosion. Steep slopes keep losing soil, so it stays thin; flat valleys collect deep soil.",
   "Thin soils on Himalayan slopes; deep alluvium in the plains; waterlogged soils in low-lying deltas"],
  ["<b>Time</b> (passive)", "The longer a soil develops, the more distinct its layers become.",
   "<b>Khadar</b> (new alluvium) has hardly any layers; <b>bhangar</b> (old alluvium) has kankar layers"])
+ trap("Climate is the most important <b>active</b> factor in the long run, even though parent material decides what a "
       "young soil starts with. Two different rocks under the same hot, wet climate can end up as similar lateritic soils.")
+ h("Where the soil material comes from")
+ table(["Kind", "How it got there", "Examples in India"],
  ["<b>Residual (in situ / sedentary)</b>", "Formed on the spot, from the rock lying below", "<b>Black</b>, <b>red</b> and <b>laterite</b> soils of the Peninsula"],
  ["<b>Alluvial (fluvial)</b>", "Carried and laid down by <b>rivers</b>", "Indo-Gangetic–Brahmaputra plains, coastal deltas"],
  ["<b>Aeolian</b>", "Carried by <b>wind</b>", "Thar desert sands; <b>bhur</b> (wind-blown sand patches on the Ganga–Yamuna doab); loess"],
  ["<b>Glacial</b>", "Dropped by <b>glaciers</b> (moraines)", "High Himalaya"],
  ["<b>Lacustrine</b>", "Laid down in old <b>lakes</b>", "<b>Karewas</b> of the Kashmir valley — famous for <b>saffron</b> (Pampore), almonds, walnuts"],
  ["<b>Colluvial</b>", "Slid down slopes by gravity", "Foot of hill slopes"])
+ h("Soil-forming processes (how climate 'cooks' the soil)")
+ table(["Process", "Climate", "What happens", "Result"],
  ["<b>Laterisation</b>", "Hot and very wet, with a dry spell", "Rain washes away silica and bases (Ca, Mg, K); <b>iron and aluminium oxides stay behind</b>", "<b>Laterite</b> — red, acidic, brick-like"],
  ["<b>Podzolisation</b>", "Cool and humid, under conifers", "Acid leaf litter strips iron and aluminium from the top layer, leaving a bleached grey E layer", "Podzols (high Himalayan forests; not common in India)"],
  ["<b>Calcification</b>", "Dry / semi-arid", "Too little rain to wash lime out; calcium carbonate collects lower down", "<b>Kankar</b> layers in arid soils and bhangar"],
  ["<b>Salinisation</b>", "Hot, dry; or over-irrigated", "Evaporation pulls salty water up through tiny pores (<b>capillary action</b>); salt is left on top", "Saline soils, white crusts"],
  ["<b>Gleisation (gleying)</b>", "Waterlogged", "No oxygen, so iron is 'reduced'", "Grey, bluish or greenish mottled soil"],
  ["<b>Humification</b>", "Grasslands, forests", "Dead matter turns into dark humus", "Dark, fertile topsoil (Mollisols)"])
+ h("The soil profile — the layers (horizons)")
+ profile_svg()
+ table(["Horizon", "Name", "What it contains"],
  ["<b>O</b>", "Organic", "Leaf litter and humus on the surface"],
  ["<b>A</b>", "<b>Topsoil</b>", "Humus mixed with minerals; darkest, most fertile, most roots and biological activity. Also a zone of <b>eluviation</b> (loss by leaching)"],
  ["<b>E</b>", "Eluviated layer", "Light-coloured; clay, iron and humus have been washed out of it"],
  ["<b>B</b>", "<b>Subsoil</b>", "Zone of <b>illuviation</b> (gain): clay, iron, aluminium, lime washed from above collect here. NCERT calls it the <b>transition</b> zone between A and C"],
  ["<b>C</b>", "Parent material", "Loose, weathered rock — the first stage of soil formation"],
  ["<b>R</b>", "Bedrock", "Unweathered rock"])
+ ul("<b>Eluviation</b> = washing <b>out</b> (E for 'exit'). <b>Illuviation</b> = washing <b>in</b> (I for 'in').",
     "<b>Leaching</b> = dissolved nutrients and bases carried downwards by percolating rain water. Heavy rain → strong leaching → acidic, poor soil.",
     "<b>Solum</b> = the 'true soil' = A + E + B (with O) — the part changed by soil-forming processes.",
     "NCERT (Class 11) uses a simple three-layer version: <b>A</b> (top, organic matter + minerals), <b>B</b> (transition), <b>C</b> (loose parent material), sitting on bedrock.")
+ trap("The layer where material <b>collects</b> is <b>B</b> (illuviation), not A. The <b>C</b> horizon is weathered parent "
       "rock, not bedrock — bedrock is <b>R</b>. In the three-layer NCERT version, A, B, C are used and bedrock is not lettered.")
+ key("Soil = minerals + humus + water + air + life. Factors = <b>CLORPT</b> (Jenny); climate is the key active factor. "
      "Profile from top: <b>O–A–E–B–C–R</b>. Topsoil = A; subsoil = B (illuviation); parent rock = C. "
      "Residual soils: black, red, laterite. Transported: alluvial (river), aeolian (wind), karewa (lake).",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-properties", "Texture, Structure, Colour, pH and Organic Carbon", (
plain("Two soils can look alike and still behave very differently. Farmers and soil scientists judge a soil by its "
      "<b>texture</b> (size of particles), <b>structure</b> (how particles clump), <b>colour</b>, <b>pH</b> "
      "(acid or alkaline) and <b>organic carbon</b> (how much humus it has).")
+ h("Texture — the size of the particles")
+ table(["Particle", "Size (USDA system)", "Size (International / Atterberg system)", "Feels like", "Behaviour"],
  ["<b>Gravel</b>", "Above 2 mm", "Above 2 mm", "Pebbles", "Not counted as 'soil' (fine earth)"],
  ["<b>Sand</b>", "<b>2 to 0.05 mm</b>", "2 to 0.02 mm", "Gritty", "Big pores: drains fast, holds little water and few nutrients, easy to plough ('light soil')"],
  ["<b>Silt</b>", "0.05 to 0.002 mm", "0.02 to 0.002 mm", "Smooth, floury", "In between; fertile; easily eroded"],
  ["<b>Clay</b>", "<b>Below 0.002 mm (2 micrometres)</b>", "Below 0.002 mm", "Sticky when wet, hard when dry", "Tiny pores: holds the most water and nutrients but drains badly; hard to plough ('heavy soil')"])
+ ul("<b>Loam</b> = a balanced mix of sand, silt and clay (roughly 40 : 40 : 20). It is the <b>best general farming soil</b> — drains well yet holds enough water and nutrients.",
     "The <b>soil textural triangle</b> (USDA) sorts soils into <b>12 texture classes</b> (sand, loamy sand, sandy loam, loam, silt loam, silt, sandy clay loam, clay loam, silty clay loam, sandy clay, silty clay, clay) from their sand–silt–clay percentages.",
     "Texture is a <b>permanent</b> property — a farmer cannot change it in practice. Structure, pH and organic matter can be improved.",
     "<b>Water-holding capacity</b>: clay &gt; loam &gt; silt loam &gt; sand. <b>Infiltration</b> (how fast water soaks in): sand fastest, clay slowest.")
+ trap("'Light' and 'heavy' soil refer to <b>how easy it is to plough</b>, not to weight. Sandy soil is called light, "
       "clay soil heavy — although dry sand actually weighs more per cubic metre (higher bulk density) than clay.")
+ h("Structure — how the particles clump together")
+ p("Particles join into small lumps called <b>aggregates</b> or <b>peds</b>, glued by humus, clay and microbial gums. "
    "Good structure leaves channels for air, water and roots.")
+ table(["Structure", "Shape", "Where it is found"],
  ["<b>Granular / crumb</b>", "Small rounded crumbs (like breadcrumbs)", "Topsoil rich in humus — the <b>best</b> structure for crops"],
  ["<b>Blocky</b> (angular / sub-angular)", "Cube-like blocks", "Subsoil (B horizon)"],
  ["<b>Prismatic / columnar</b>", "Vertical pillars (columnar = with rounded tops)", "Subsoil of dry regions; <b>columnar</b> is typical of <b>sodic (alkali)</b> soils"],
  ["<b>Platy</b>", "Flat plates, like a stack of coins", "Compacted layers, plough pans"],
  ["<b>Single-grained</b>", "No clumping at all", "Loose sand (desert soils)"],
  ["<b>Massive</b>", "One solid mass", "Hard clays with no cracks"])
+ ul("<b>Particle density</b> of mineral soil is about <b>2.65 g/cm³</b> (density of the solid bits alone).",
     "<b>Bulk density</b> (including pores) is usually about 1.1–1.6 g/cm³ — lower in well-structured, humus-rich soil, higher in compacted soil.",
     "<b>Porosity</b> of a good soil is about <b>50%</b>.")
+ h("Colour — what it tells you")
+ table(["Colour", "Cause", "Typical Indian soil"],
  ["<b>Red</b>", "<b>Iron oxide</b> (haematite) spread as a thin coat over the particles — the soil is not always iron-rich, the iron is just widely diffused and oxidised", "Red soils of the Deccan; laterite"],
  ["<b>Yellow</b>", "<b>Hydrated</b> iron oxide (iron hydroxide, e.g. limonite/goethite) — the same iron with water attached", "Red &amp; yellow soils in wetter, shaded parts (Chhattisgarh, Odisha, Meghalaya)"],
  ["<b>Black / dark</b>", "In black soils: <b>titaniferous magnetite</b> and a clay–humus complex from basalt; in other soils: plenty of humus", "Black (regur) soil; peaty soils; forest topsoil"],
  ["<b>White / grey crust</b>", "Salts (sodium, calcium, magnesium) left by evaporation; or heavy leaching", "Saline soils (reh, kallar)"],
  ["<b>Grey / bluish-green mottles</b>", "Waterlogging — no oxygen, iron is reduced (gleying)", "Paddy fields, marshes"],
  ["<b>Light grey to ash grey</b>", "Fine river silt, low humus", "Alluvial soils of the plains"])
+ note("Soil scientists describe colour with the <b>Munsell colour chart</b>, using hue (the colour), value (lightness) and chroma (strength).")
+ trap("Black soil's colour is <b>not</b> mainly from humus — black soil is actually <b>poor</b> in humus/organic matter. "
       "Books credit <b>titaniferous magnetite</b> (and the parent basalt). Red colour = iron <b>oxide</b>; yellow = iron oxide in <b>hydrated</b> form.")
+ h("Soil pH (soil reaction)")
+ plain("<b>pH</b> measures how acidic or alkaline something is, on a scale of 0 to 14. <b>7 is neutral</b>; below 7 is acidic; above 7 is alkaline (basic).",
        analogy="Lemon juice is about pH 2, pure water 7, baking soda about 9. Most crops like their soil close to water — slightly acidic to neutral.")
+ ph_svg()
+ table(["pH range", "Soil reaction", "Where in India", "Crops that suit / tolerate"],
  ["Below 5.5", "<b>Strongly acidic</b>", "North-East, Kerala, Western Ghats, hill soils, laterite, peaty kari soils", "<b>Tea</b> (likes about 4.5–5.5), pineapple, rubber, cashew; potato and rice tolerate acidity"],
  ["5.5 – 6.5", "Moderately / slightly acidic", "Red and lateritic soils, Himalayan forest soils", "Coffee, potato, oats, groundnut, millets, rice"],
  ["<b>6.5 – 7.5</b>", "<b>Neutral</b> (best range)", "Most alluvial soils", "Most crops: wheat, maize, pulses, vegetables, sugarcane"],
  ["7.5 – 8.5", "Moderately alkaline", "Black soils (lime-rich), arid soils, many Indo-Gangetic soils", "Barley, cotton, sugar beet, mustard, jowar"],
  ["Above 8.5", "<b>Strongly alkaline — sodic</b>", "Usar / reh / kallar lands of UP, Haryana, Punjab", "Little grows until <b>gypsum</b> is applied; then rice, barley, dhaincha, Karnal grass"])
+ ul("Each unit is a <b>ten-fold</b> change (pH 5 is 10 times as acidic as pH 6, and 100 times as acidic as pH 7).",
     "Acidic soils lock up <b>phosphorus</b> and <b>molybdenum</b> and release toxic <b>aluminium</b> and manganese. Alkaline soils lock up <b>iron, zinc, manganese and copper</b>.",
     "Molybdenum is the odd one out among micronutrients: it becomes <b>more</b> available as pH rises.",
     "Fix: acidic soil → add <b>lime</b>; alkaline (sodic) soil → add <b>gypsum</b>. Details in section [[as-soil-problems]].")
+ h("Electrical conductivity (EC) and cation exchange capacity (CEC)")
+ ul("<b>EC</b> measures the amount of dissolved salt, in <b>deci-siemens per metre (dS/m)</b>. A soil with EC above <b>4 dS/m</b> is called <b>saline</b>.",
     "<b>CEC</b> is the soil's power to hold positively charged nutrients (Ca²⁺, Mg²⁺, K⁺, NH₄⁺) on clay and humus surfaces and release them to roots — a 'nutrient bank'. "
     "CEC is <b>high</b> in clay-rich black soils (swelling <b>montmorillonite</b> clay) and humus-rich soils; <b>low</b> in sandy, red and lateritic soils (non-swelling <b>kaolinite</b> clay).")
+ h("Soil organic carbon (SOC)")
+ plain("<b>Soil organic carbon</b> is the carbon held in the soil's organic matter. It is the best single sign of soil health: more carbon "
        "means more humus, better structure, more water held and more microbes. Soil organic matter ≈ organic carbon × <b>1.724</b>.")
+ table(["Organic carbon %", "Rating (as used on the Soil Health Card and in Indian labs)"],
  ["Below 0.5%", "<b>Low</b>"], ["0.5 – 0.75%", "Medium"], ["Above 0.75%", "High"])
+ ul("Most cultivated Indian soils are <b>low in organic carbon</b> (often below 0.5%), because <b>high temperatures</b> make microbes burn up organic matter fast, crop residues are removed or burnt, and little manure is added.",
     "Highest organic carbon: <b>peaty/marshy</b> soils and <b>forest and mountain</b> soils. Lowest: <b>arid (desert)</b> soils.",
     "Ways to raise it: farmyard manure, compost, <b>green manuring</b> (dhaincha, sunhemp), crop residue retention (not burning), cover crops, zero tillage, agroforestry.",
     "The '<b>4 per 1000</b>' initiative (launched by France at the Paris climate summit, COP21, 2015) argues that raising soil carbon by 0.4% a year could offset much of the yearly rise in atmospheric CO₂.")
+ trap("Soil is the <b>largest land store of carbon</b> — it holds more carbon than all plants and the atmosphere combined. "
       "Burning paddy stubble (Punjab, Haryana) destroys both organic matter and soil microbes.")
+ key("Sand 2–0.05 mm; silt 0.05–0.002 mm; <b>clay below 0.002 mm</b>. <b>Loam</b> = best balanced soil. Clay holds most water; sand drains fastest. "
      "Best structure = <b>granular/crumb</b>. Red = iron oxide; yellow = hydrated iron oxide; black soil = titaniferous magnetite. "
      "pH <b>7 neutral</b>, best range <b>6.5–7.5</b>; <b>tea likes acidic</b> soil; saline = EC &gt; 4 dS/m. Indian soils are generally <b>low in organic carbon</b>.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-alluvial-black", "ICAR Soil Groups (1): Alluvial and Black Soils", (
plain("India's soils have been grouped in several ways. The ones that matter for the exam:",
      "<b>1. J. W. Leather (1898)</b> made the first scientific grouping into <b>four</b> types: alluvial, black (regur), red and laterite.",
      "<b>2. ICAR</b> set up the <b>All India Soil Survey Committee in 1953</b>, which divided Indian soils into <b>eight major groups</b> "
      "(the classification in every NCERT book and in this page): alluvial, black, red &amp; yellow, laterite, arid (desert), saline &amp; alkaline, "
      "peaty &amp; marshy, and forest &amp; mountain soils.",
      "<b>3. USDA Soil Taxonomy</b> — the modern international system. <b>NBSS&amp;LUP, Nagpur</b> uses it to map India's soils into <b>orders</b> (see section [[as-soil-compare]]).")
+ h("Alluvial soil — the largest and most important group")
+ table(["Feature", "Alluvial soil"],
  ["How formed", "<b>Transported</b> soil: silt, sand and clay laid down by the <b>Indus, Ganga and Brahmaputra</b> systems and by peninsular rivers in their deltas"],
  ["Area", "<b>Largest soil group</b>: about <b>40%</b> of India's area (NCERT); many guides print about 43% (ICAR estimate). Total roughly 15 lakh km²"],
  ["Where", "Whole <b>northern plains</b> from Punjab to Assam (Punjab, Haryana, UP, Bihar, West Bengal, Assam); <b>Narmada and Tapi</b> valleys; coastal plains; <b>deltas</b> of the Mahanadi, Godavari, Krishna and Kaveri. Narrows to a strip in Rajasthan and Gujarat."],
  ["Colour", "Light grey to ash grey. Delta alluvium of the Peninsula is darker where rivers bring material eroded from basalt."],
  ["Texture", "Sandy loam to clay. Sandier and coarser in the upper valleys and near the foothills; finer and more clayey downstream, towards the deltas"],
  ["Rich in", "<b>Potash</b> (potassium) and lime"],
  ["Poor in", "<b>Phosphorus</b> (NCERT) and usually <b>nitrogen</b> and humus. Responds very well to fertiliser and irrigation"],
  ["Water", "Good water-holding and drainage — porous; easy to irrigate (canals, tube-wells)"],
  ["Crops", "<b>Rice, wheat, sugarcane</b>, maize, pulses, oilseeds, cotton; <b>jute</b> in the delta (West Bengal, Assam); vegetables and fruits"])
+ h("The four kinds of northern alluvium (from the hills down to the plains)")
+ table(["Belt", "Where / width", "What it is like", "Farming"],
  ["<b>Bhabar</b>", "Narrow belt right at the <b>foot of the Shiwaliks</b> — <b>8–10 km</b> wide (NCERT; some books say up to 16 km)", "Pebbles and boulders dumped by mountain streams. Water is so porous that <b>streams sink underground and disappear</b>", "Not fit for crops; forests"],
  ["<b>Terai</b>", "South of bhabar, about <b>10–20 km</b> wide (NCERT; some books say 15–30 km)", "The underground streams <b>re-emerge</b>: <b>wet, swampy, marshy</b> land with thick forests and wildlife", "Much was cleared and drained after 1947 (refugee settlement, Uttarakhand–UP) — now very productive: wheat, rice, sugarcane. Fertile <b>Mollisols</b> (Pantnagar)"],
  ["<b>Bhangar</b>", "Higher ground <b>above</b> the flood level, away from the river", "<b>Old</b> alluvium; darker, more clayey; contains <b>kankar</b> (lime nodules — calcareous concretions)", "Fertile but less than khadar; needs irrigation"],
  ["<b>Khadar</b>", "Low flood plains <b>next to the river</b>", "<b>New</b> alluvium, renewed by floods <b>almost every year</b>; fine, sandy-silty, no kankar", "<b>Most fertile</b> — ideal for intensive farming"])
+ ul("Memory aid: <b>Kh</b>adar = <b>K</b>id (young, new); <b>Bh</b>angar = <b>B</b>uzurg (old).",
     "<b>Bhur</b>: small sandy, wind-blown deposits along the Ganga–Yamuna doab — less fertile.",
     "<b>Reh / kallar</b>: salty white crusts that form on badly drained bhangar under canal irrigation (see section [[as-soil-problems]]).",
     "<b>Delta</b> alluvium (Sundarbans, Godavari–Krishna, Kaveri) is the finest, youngest alluvium — the heart of rice farming in the south and east.")
+ trap("<b>Khadar is new and more fertile; bhangar is old and has kankar.</b> Exams love to swap them. Also: in the bhabar, "
       "rivers <b>disappear</b>; in the terai they <b>reappear</b>.")
+ trap("Alluvial soil is <b>rich in potash, poor in phosphorus</b> (NCERT). Do not confuse with black soil, which is <b>rich in lime, iron, magnesia, alumina and potash</b> but poor in phosphorus, nitrogen and organic matter.")
+ h("Black soil (regur) — the cotton soil")
+ table(["Feature", "Black soil"],
  ["Other names", "<b>Regur</b> (from the Telugu word <i>reguda</i>), <b>black cotton soil</b>; sometimes called 'tropical chernozem'"],
  ["How formed", "<b>Residual</b> soil formed by weathering of <b>basalt</b> lava rocks of the <b>Deccan Traps</b> (Cretaceous lava flows), in a semi-arid climate. Some black soils also formed on other rocks under similar climates."],
  ["Area", "About <b>15%</b> of India (books range from about 15% to 16.6%) — the <b>third largest</b> group in most books, after alluvial and red"],
  ["Where", "<b>Deccan plateau</b>: <b>Maharashtra</b> (largest area), <b>Malwa plateau</b> of Madhya Pradesh, <b>Gujarat</b> (Saurashtra), northern Karnataka, Telangana, western Andhra Pradesh, parts of Tamil Nadu (Coimbatore, Madurai, Tirunelveli) and Chhattisgarh. Typically along the <b>Godavari and Krishna</b> valleys too"],
  ["Colour", "Deep black to grey; credited to <b>titaniferous magnetite</b> and the clay–humus complex from basalt"],
  ["Texture", "<b>Clayey</b>, very fine, deep (often more than a metre in the valleys, thin on uplands)"],
  ["Clay mineral", "<b>Montmorillonite</b> (smectite) — a clay that <b>swells</b> when wet and <b>shrinks</b> when dry"],
  ["Rich in", "<b>Lime (calcium carbonate), iron, magnesia, alumina, potash</b>"],
  ["Poor in", "<b>Nitrogen, phosphorus and organic matter</b> (humus)"],
  ["Water", "<b>Highest water-holding capacity</b> of all Indian soils. Holds moisture for months, so crops can grow on stored moisture after the rains (rainfed cotton, rabi jowar, chickpea)"],
  ["pH", "Neutral to alkaline (about 7.5–8.5) because of the lime"],
  ["Crops", "<b>Cotton</b> (classic), <b>soybean</b> (Malwa — MP is the 'soya state'), jowar, wheat, gram (chickpea), linseed, sunflower, groundnut, tobacco, citrus; <b>sugarcane</b> where irrigated"])
+ h("Why black soil is called 'self-ploughing'")
+ plain("When the monsoon comes, the montmorillonite clay soaks up water and <b>swells</b>; it becomes <b>very sticky</b> and hard to work. "
        "In summer it dries and <b>shrinks</b>, opening <b>deep, wide cracks</b>. Loose topsoil falls into the cracks and the soil is "
        "turned over by itself — so it gets air without being ploughed.",
        analogy="Like a sponge that puffs up when soaked and wrinkles and cracks when it dries out in the sun.")
+ ul("Farmers must plough black soil <b>just after the first shower</b> or before the monsoon — when dry it is like stone, when wet it is like glue.",
     "Engineers dislike black cotton soil: its swelling and shrinking <b>cracks roads and buildings</b>.",
     "Because it is poor in nitrogen and phosphorus, cotton on black soil needs N and P fertiliser.")
+ trap("Black soil holds water <b>well</b> but <b>drains badly</b>; red soil is the opposite (porous). Black soil is <b>residual</b> (from basalt), "
       "not transported. It is <b>poor</b> in humus despite being black.")
+ key("ICAR's <b>8 groups</b> came from the <b>All India Soil Survey Committee (1953)</b>; Leather (1898) had 4. "
      "<b>Alluvial = largest (about 40%)</b>, rich in potash, poor in phosphorus; <b>khadar = new, most fertile; bhangar = old, kankar</b>; "
      "bhabar = pebbles, streams vanish; terai = marshy, streams reappear. "
      "<b>Black = regur = basalt (Deccan Traps) = cotton</b>; montmorillonite clay; <b>self-ploughing</b>; highest water-holding; rich in lime/iron/magnesia, "
      "poor in N, P, humus; largest area in <b>Maharashtra</b>.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-other-groups", "ICAR Soil Groups (2): Red &amp; Yellow, Laterite, Arid, Saline, Peaty, Forest", (
plain("The other six groups. For each, link three things: <b>the climate</b> (how it formed), <b>the colour reason</b>, and "
      "<b>the crop it is famous for</b>. That triangle answers most questions.")
+ h("Red and yellow soil")
+ table(["Feature", "Red and yellow soil"],
  ["How formed", "<b>Residual</b> soil from <b>old crystalline and metamorphic rocks</b> (granite, gneiss) under <b>low to moderate rainfall</b>"],
  ["Area", "About <b>18%</b> of India (often printed as 18.5%) — the <b>second largest</b> group in most books"],
  ["Where", "<b>Eastern and southern Deccan</b>: <b>Tamil Nadu</b>, Karnataka, Andhra Pradesh, Telangana, <b>Odisha, Chhattisgarh, Jharkhand</b> (Chota Nagpur plateau), eastern MP, parts of the Western Ghats' piedmont, Meghalaya, southern UP (Bundelkhand), Aravalli parts of Rajasthan. NCERT: red soils ring the black soil zone of the Deccan."],
  ["Colour", "<b>Red</b> because <b>iron is widely diffused</b> through the crystalline rocks and oxidised (iron oxide). <b>Yellow</b> where the iron oxide is <b>hydrated</b> (wetter, shaded areas)"],
  ["Texture", "Sandy to loamy; light, porous, friable. <b>Fine-grained</b> red/yellow soils (lowlands) are fertile; <b>coarse-grained</b> ones in dry uplands are poor"],
  ["Rich in", "Iron; potash in some areas"],
  ["Poor in", "<b>Nitrogen, phosphorus and humus</b> (NCERT); also often lime"],
  ["Water", "<b>Low water-holding</b> — drains fast; needs irrigation"],
  ["pH", "Slightly acidic to neutral"],
  ["Crops", "With fertiliser and irrigation: <b>groundnut</b>, <b>ragi</b> and other millets, pulses, rice, tobacco, potato, cotton, fruit (orchards)"])
+ h("Laterite soil")
+ table(["Feature", "Laterite soil"],
  ["Name", "From the Latin <b><i>later</i> = brick</b>"],
  ["How formed", "<b>High temperature and heavy rainfall</b> with <b>alternate wet and dry</b> seasons. Rain <b>leaches</b> away silica and lime (bases); <b>iron oxide and aluminium</b> compounds are left behind. This is <b>laterisation</b> (see section [[as-soil-formation]])"],
  ["Area", "About <b>3.7%</b> in many books (figures differ)"],
  ["Where", "<b>Kerala, Karnataka</b> (Malnad), <b>Tamil Nadu</b> (Nilgiris and other hills), <b>Goa</b>, coastal Maharashtra (Konkan — Ratnagiri, Sindhudurg), <b>Odisha</b> and <b>Meghalaya / Assam</b> hills, Madhya Pradesh plateau tops, parts of West Bengal and Jharkhand (Rajmahal hills). NCERT lists Karnataka, Kerala, TN, MP and the hilly areas of Odisha and Assam"],
  ["Colour", "Red to reddish-brown (iron oxide)"],
  ["Rich in", "<b>Iron oxide and aluminium</b>; NCERT also says potash is 'in excess'"],
  ["Poor in", "<b>Organic matter, nitrogen, phosphate and calcium</b>"],
  ["pH", "<b>Acidic</b> (because the bases are leached out)"],
  ["Special", "<b>Hardens like brick</b> when exposed to air (it is cut into blocks and used as <b>building bricks</b> in Kerala and Goa). Laterite is also linked to <b>bauxite</b> (aluminium ore) deposits"],
  ["Crops", "<b>Cashew</b> (red laterite of TN, AP, Kerala), <b>tea, coffee, rubber</b>, coconut, arecanut, cinchona. With manure and fertiliser, rice and ragi"])
+ note("Some books call these 'lateritic' soils. Humus can be high under dense forest in laterite areas, but it is quickly lost once the forest is cleared — bacteria work fast in the heat.")
+ trap("Laterite = <b>leaching</b> (heavy rain), red soil = <b>low rain</b>. Both are red, both are poor in N and humus — the clue is the <b>rainfall</b> "
       "and <b>brick-making</b>. Laterite is <b>acidic</b>; adding <b>lime</b> improves it.")
+ h("Arid (desert) soil")
+ table(["Feature", "Arid soil"],
  ["How formed", "Dry climate, high temperature, fast evaporation; mostly <b>wind-blown sand</b> plus weathered local rock. Physical weathering dominates"],
  ["Area", "About <b>4.4%</b> (often printed 4.42%)"],
  ["Where", "<b>Western Rajasthan</b> (Thar), Kachchh (Gujarat), south-west Haryana and Punjab. Cold arid soils in <b>Ladakh</b>"],
  ["Colour", "Red to brown"],
  ["Texture", "<b>Sandy</b>; single-grained; low water-holding"],
  ["Rich in", "Soluble <b>salts</b>; <b>phosphate is normal</b> (NCERT)"],
  ["Poor in", "<b>Humus, nitrogen</b> and moisture"],
  ["Special", "<b>Kankar</b> layer in the lower horizons, because <b>calcium content increases downwards</b>; the kankar layer <b>restricts the infiltration</b> of water. Saline in places"],
  ["Crops", "With irrigation it becomes productive — the <b>Indira Gandhi Canal</b> area in Rajasthan now grows wheat, cotton, mustard. Rainfed: <b>bajra</b>, moth, guar, jowar; drought-hardy trees like khejri"])
+ h("Saline and alkaline soil")
+ table(["Feature", "Saline and alkaline soil"],
  ["Local names", "<b>Reh, kallar, usar, thur</b> (some books add rakar, karl and chopan)"],
  ["How formed", "Salts (of sodium, potassium, magnesium) collect on top where <b>evaporation exceeds rainfall</b>, drainage is poor, or <b>canal over-irrigation</b> raises the water table and <b>capillary action</b> pulls salty water up. On coasts, sea water floods in"],
  ["Area", "About 1.3% in the ICAR grouping; CSSRI today estimates about <b>6.73 million ha</b> of salt-affected land (about 2% of India)"],
  ["Where", "Western <b>Gujarat</b> (Kachchh, Saurashtra coast), <b>Rann of Kachchh</b> (salt brought by the SW monsoon winds), deltas of the east coast, <b>Sundarbans</b>, arid Rajasthan; canal-irrigated <b>Punjab and Haryana</b>; sodic usar lands of <b>Uttar Pradesh</b>"],
  ["Rich in", "Sodium, potassium, magnesium salts"],
  ["Poor in", "<b>Nitrogen and calcium</b>; low organic matter. Infertile, does not support most vegetation"],
  ["Remedy", "<b>Gypsum</b> for alkaline (sodic) soils; leaching + drainage for saline soils; salt-tolerant crops (details in section [[as-soil-problems]])"],
  ["Crops", "After treatment: <b>barley</b>, rice, cotton, sugar beet, berseem, dhaincha; salt-tolerant varieties"])
+ h("Peaty and marshy soil")
+ table(["Feature", "Peaty and marshy soil"],
  ["How formed", "<b>Heavy rainfall and high humidity</b>, waterlogged land; dead plants pile up faster than they can rot (no oxygen) — <b>organic matter 40–50%</b>"],
  ["Area", "Very small — under 1–2% (books differ)"],
  ["Where", "<b>Kerala</b> (<b>kari</b> soils of Alappuzha and Kottayam — Kuttanad), <b>Sundarbans</b> delta, coastal <b>Odisha</b>, <b>Tamil Nadu</b> coast, northern <b>Bihar</b>, southern Uttarakhand, coastal West Bengal"],
  ["Colour", "<b>Heavy and black</b>"],
  ["Rich in", "<b>Organic matter / humus</b> (highest of all groups)"],
  ["Poor in", "Phosphate and potash"],
  ["pH", "Kerala's kari soils are <b>strongly acidic</b>. NCERT notes that 'at many places' peaty soils are alkaline too — so the reaction varies"],
  ["Crops", "<b>Rice</b> (after drainage), coconut; mangrove vegetation in deltas"])
+ note("<b>Kuttanad</b> (Kerala) is famous for farming <b>below sea level</b> on such soils — a GIAHS (Globally Important Agricultural Heritage System, FAO) site.")
+ h("Forest and mountain soil")
+ table(["Feature", "Forest and mountain soil"],
  ["How formed", "In forested hills and mountains where enough rain falls; the soil depends on the <b>mountain environment</b> — slope, height, vegetation"],
  ["Area", "About <b>8%</b> in many books (often 7.9%)"],
  ["Where", "<b>Himalaya</b> (J&amp;K, Himachal, Uttarakhand, Sikkim, Arunachal), <b>Western and Eastern Ghats</b>, hills of the Peninsula and North-East"],
  ["Texture", "<b>Loamy and silty on valley sides</b>; <b>coarse-grained on upper slopes</b>; thin, stony, immature at high altitudes"],
  ["Composition", "Rich in humus in the valleys and lower slopes; on snow-bound Himalayan heights they are <b>acidic with low humus</b> (denudation)"],
  ["Poor in", "Potash, phosphorus and lime"],
  ["Crops", "<b>Tea, coffee</b>, spices (cardamom, pepper), temperate <b>fruits</b> (apple, plum, peach), wheat, maize, barley in valleys"])
+ trap("Peaty soil = <b>most organic matter</b>; arid soil = <b>least</b>. Forest soils are fertile in <b>valleys</b> but acidic and poor on <b>high slopes</b>. "
       "<b>Kari</b> = acidic peaty soil of Kerala; <b>karewa</b> = lake deposits of Kashmir (saffron) — similar-sounding, completely different.")
+ key("<b>Red</b> = granite/gneiss + low rain + iron diffused; yellow = hydrated; second largest (about 18%); groundnut, ragi. "
      "<b>Laterite</b> = Latin 'brick' + heavy rain + <b>leaching</b>; acidic; rich in iron &amp; aluminium; <b>cashew, tea, coffee, rubber</b>; bricks; bauxite. "
      "<b>Arid</b> = sandy, saline, kankar lower down, low N and humus, normal phosphate; bajra. "
      "<b>Saline</b> = reh/kallar/usar; gypsum. <b>Peaty</b> = 40–50% organic matter; kari soils of Kerala. "
      "<b>Forest</b> = loamy valleys, coarse upper slopes, acidic at heights; tea, fruits.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-compare", "Master Comparison Table and USDA Soil Orders in India", (
plain("One table to revise all eight groups, then the modern USDA names that newer questions and agriculture papers use. "
      "<b>Area shares are approximate</b>: NCERT gives only the alluvial figure (about 40%); the other numbers are the ones most "
      "commonly printed in guides from older ICAR estimates, and different books disagree by a few per cent. Learn the "
      "<b>order</b>: <b>alluvial &gt; red &gt; black</b>, then forest, arid, laterite, saline, peaty.")
+ h("All eight ICAR groups at a glance")
+ table(["Soil", "Approx. share", "Formed by / from", "Colour reason", "Rich in", "Poor in", "Water-holding", "Key states", "Signature crops"],
  ["<b>Alluvial</b>", "<b>~40%</b> (NCERT); ~43% in many guides", "River deposits (transported)", "Grey silt", "Potash, lime", "Phosphorus, nitrogen, humus", "Good", "UP, Punjab, Haryana, Bihar, WB, Assam; deltas", "Rice, wheat, sugarcane, jute"],
  ["<b>Red &amp; yellow</b>", "~18%", "Granite, gneiss; low rain", "Iron oxide (yellow = hydrated)", "Iron", "N, P, humus", "Low", "TN, Karnataka, AP, Odisha, Chhattisgarh, Jharkhand", "Groundnut, ragi, millets, pulses"],
  ["<b>Black (regur)</b>", "~15%", "<b>Basalt</b> (Deccan Traps)", "Titaniferous magnetite", "Lime, iron, magnesia, alumina, potash", "N, P, organic matter", "<b>Highest</b>", "Maharashtra, MP, Gujarat, Karnataka, Telangana", "<b>Cotton</b>, soybean, jowar"],
  ["<b>Forest &amp; mountain</b>", "~8%", "Mountain environment", "Dark humus in valleys", "Humus (valleys)", "Potash, P, lime", "Varies", "Himalayan states, Ghats, NE", "Tea, coffee, spices, fruits"],
  ["<b>Arid (desert)</b>", "~4.4%", "Dry heat; wind-blown sand", "Red-brown", "Salts; phosphate normal", "Humus, N, moisture", "Very low", "W Rajasthan, Kachchh", "Bajra, guar (irrigated wheat)"],
  ["<b>Laterite</b>", "~3.7%", "Heavy rain + heat → <b>leaching</b>", "Iron oxide", "Iron, aluminium (potash per NCERT)", "N, P, Ca, organic matter", "Low", "Kerala, Karnataka, Goa, Odisha, Meghalaya", "<b>Cashew</b>, tea, coffee, rubber"],
  ["<b>Saline &amp; alkaline</b>", "~1.3%", "Evaporation, over-irrigation, sea water", "White salt crust", "Na, K, Mg salts", "N, Ca", "Poor drainage", "Gujarat, Rajasthan, Punjab, Haryana, UP", "Barley (after gypsum)"],
  ["<b>Peaty &amp; marshy</b>", "&lt;1–2%", "Waterlogging, heavy rain", "Black (organic)", "<b>Organic matter 40–50%</b>", "P, K", "Waterlogged", "Kerala, Sundarbans, Odisha, N Bihar", "Rice"])
+ h("USDA soil taxonomy — the soil orders found in India")
+ plain("The USDA (United States Department of Agriculture) system has <b>12 soil orders</b> worldwide. Each name ends in <b>-sol</b> (Latin <i>solum</i>, soil). "
        "NCERT (Class 11, <i>India: Physical Environment</i>) gives this table for India, based on ICAR/NBSS&amp;LUP mapping.")
+ table(["Order", "Area (thousand ha)", "Share (NCERT)", "Meaning of the name", "Nearest ICAR group / where"],
  ["<b>Inceptisols</b>", "1,30,372", "<b>39.74%</b> — largest", "<i>Inceptum</i> = beginning: young soils with weakly developed layers", "Older alluvium (bhangar) of the Ganga plains, many red and hill soils"],
  ["<b>Entisols</b>", "92,131", "<b>28.08%</b>", "'Recent' soils with almost no layers", "New alluvium (<b>khadar</b>, deltas), desert sands, coastal sands, steep slopes"],
  ["<b>Alfisols</b>", "44,448", "13.55%", "Al + Fe (aluminium, iron); clay-enriched subsoil, fairly fertile", "<b>Red soils</b> of the Peninsula (some laterite)"],
  ["<b>Vertisols</b>", "27,960", "8.52%", "<i>Verto</i> = turn — soils that 'turn themselves over' (swell and crack)", "<b>Black soils</b> of the Deccan"],
  ["<b>Aridisols</b>", "14,069", "4.28%", "Arid = dry", "<b>Desert soils</b> of Rajasthan, Kachchh"],
  ["<b>Ultisols</b>", "8,250", "2.51%", "'Ultimate' — very old, strongly leached, acidic", "Laterite and acid red soils of high-rainfall areas (Kerala, NE, Western Ghats)"],
  ["<b>Mollisols</b>", "1,320", "0.40%", "<i>Mollis</i> = soft; dark, humus-rich, fertile", "<b>Terai</b> of Uttarakhand (Pantnagar), Himalayan foothill forests"],
  ["Others", "9,503", "2.92%", "Includes <b>Oxisols</b> (most highly weathered, iron–aluminium oxides) and <b>Histosols</b> (organic, peat)", "Oxisols: small patches in high-rainfall south and NE (laterite); Histosols: peaty kari soils of Kerala, marshes"])
+ ul("Not significant in India: <b>Andisols</b> (volcanic ash), <b>Spodosols</b> (cold podzols), <b>Gelisols</b> (permafrost — only tiny high-Himalayan patches).",
     "In India <b>Inceptisols</b> lead, so 'largest soil order in India' = Inceptisols.")
+ trap("By ICAR groups the largest is <b>alluvial</b>; by USDA orders the largest is <b>Inceptisols</b> (about 40%), then <b>Entisols</b> (about 28%). "
       "Alluvium is split between the two (young = Entisols, older = Inceptisols). <b>Vertisols = black soil</b> (not Alfisols); <b>Alfisols = red soil</b>.")
+ h("Superlatives and classic confusions")
+ table(["Question", "Answer"],
  ["Largest soil group (ICAR)", "<b>Alluvial</b> (about 40%)"],
  ["Second / third largest", "<b>Red &amp; yellow</b>, then <b>black</b> (most books)"],
  ["Most fertile", "Alluvial — <b>khadar</b> more than bhangar"],
  ["Highest water-holding capacity", "<b>Black</b> (clayey, montmorillonite)"],
  ["Self-ploughing soil", "<b>Black</b> (swells and cracks)"],
  ["Soil used to make bricks", "<b>Laterite</b> (Latin <i>later</i> = brick)"],
  ["Soil formed by leaching", "<b>Laterite</b>"],
  ["Highest organic matter", "<b>Peaty and marshy</b> (40–50%)"],
  ["Lowest organic matter / humus", "<b>Arid</b>"],
  ["Soil from basalt", "<b>Black</b>; from granite/gneiss → <b>red</b>"],
  ["Red colour due to", "<b>Iron oxide</b> (yellow when hydrated)"],
  ["Kankar nodules", "<b>Bhangar</b> and lower layers of <b>arid</b> soil"],
  ["Soil best for cotton / cashew / tea / jute / saffron", "Black / laterite / acidic hill and laterite soils (Assam tea grows on acidic alluvium) / delta alluvium / karewa"],
  ["Usar, reh, kallar", "<b>Saline–alkaline</b> soils"],
  ["Kari soil", "<b>Peaty</b>, acidic — Kerala"],
  ["Regur", "Black soil"])
+ key("Share order: <b>alluvial (~40%) &gt; red (~18%) &gt; black (~15%) &gt; forest (~8%) &gt; arid (~4.4%) &gt; laterite (~3.7%) &gt; saline (~1.3%) &gt; peaty</b> — numbers vary by book, the order does not. "
      "USDA in India: <b>Inceptisols 39.74% (largest) &gt; Entisols 28.08% &gt; Alfisols 13.55% &gt; Vertisols 8.52%</b>. "
      "<b>Vertisols = black</b>; <b>Alfisols = red</b>; <b>Aridisols = desert</b>; <b>Mollisols = terai</b>; <b>Histosols = peat</b>.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-nutrients", "Plant Nutrients, Deficiency Symptoms and Fertilisers", (
plain("Plants need <b>17 essential elements</b>. Three — <b>carbon, hydrogen and oxygen</b> — come from air and water. The other "
      "<b>14 come from the soil</b>. They are grouped by <b>how much</b> the plant needs, not by how important they are: a plant "
      "missing a tiny amount of zinc suffers just as much as one missing nitrogen.",
      analogy="Like a recipe: you need a lot of flour (nitrogen) and only a pinch of salt (zinc) — but leave out the salt and the dish still fails. "
              "This is Liebig's <b>Law of the Minimum</b>: growth is limited by whichever nutrient is scarcest.")
+ table(["Group", "Elements", "Note"],
  ["Non-mineral (from air &amp; water)", "C, H, O", "Taken in as CO₂ and H₂O"],
  ["<b>Primary macronutrients</b>", "<b>N, P, K</b>", "Needed in the largest amounts; the main fertilisers"],
  ["<b>Secondary macronutrients</b>", "<b>Ca, Mg, S</b>", "Needed in moderate amounts"],
  ["<b>Micronutrients</b> (trace elements)", "<b>Zn, Fe, Mn, Cu, B, Mo, Cl, Ni</b>", "Needed in tiny amounts. <b>Nickel</b> was the last to be added (late 1980s), making the count 17. <b>Molybdenum</b> is needed in the smallest amount"])
+ note("<b>Beneficial</b> (not essential for all plants): sodium, silicon (rice, sugarcane), cobalt (for nitrogen fixation in legume nodules), selenium.")
+ h("Mobile and immobile nutrients — where symptoms appear first")
+ plain("A <b>mobile</b> nutrient can be moved by the plant from old leaves to new leaves when it runs short, so the <b>older (lower) leaves</b> "
        "show the symptom first. An <b>immobile</b> nutrient cannot be moved, so the <b>young (top) leaves and buds</b> suffer first.")
+ table(["Mobile → older leaves first", "Immobile → young leaves / growing tips first"],
  ["<b>N, P, K, Mg</b> (also Mo, Cl in part)", "<b>Ca, S, Fe, B, Cu, Mn</b> (Zn partly)"])
+ h("What each nutrient does and what its shortage looks like")
+ table(["Nutrient", "Main job", "Deficiency symptom", "Named disorders (exam favourites)"],
  ["<b>Nitrogen (N)</b>", "Part of <b>chlorophyll</b>, proteins, amino acids; leafy growth", "<b>Yellowing of older leaves</b> (chlorosis from the bottom up), stunted, pale plant", "—"],
  ["<b>Phosphorus (P)</b>", "Energy carrier (<b>ATP</b>), DNA; <b>root growth</b>, flowering, seed and grain formation", "<b>Purple / reddish</b> or dark-green leaves, poor roots, late maturity", "—"],
  ["<b>Potassium (K)</b>", "Opens and closes stomata (water control), enzymes, stem strength, <b>disease resistance</b>, crop quality", "<b>Scorching / browning of leaf edges</b> (marginal necrosis) on older leaves; weak stems (lodging)", "—"],
  ["<b>Calcium (Ca)</b>", "Builds <b>cell walls</b>; growing tips", "Young leaves and buds die back; fruit rots", "<b>Blossom-end rot</b> of tomato; bitter pit of apple"],
  ["<b>Magnesium (Mg)</b>", "The <b>central atom of chlorophyll</b>", "<b>Interveinal</b> yellowing of <b>older</b> leaves (veins stay green)", "'Sand drown' of tobacco"],
  ["<b>Sulphur (S)</b>", "Proteins (amino acids cysteine, methionine), <b>oil content</b> of oilseeds, pungency of mustard and onion", "Uniform yellowing of <b>young</b> leaves", "'Tea yellows'"],
  ["<b>Zinc (Zn)</b>", "Enzymes, growth hormone (auxin)", "Small, narrow leaves; rust-brown spots; stunted growth", "<b>Khaira disease of rice</b>; white bud of maize; little leaf / rosette of fruit trees"],
  ["<b>Iron (Fe)</b>", "Needed to <b>make</b> chlorophyll", "<b>Interveinal chlorosis of young leaves</b> — common on alkaline and calcareous soils, upland rice, sugarcane", "Lime-induced chlorosis"],
  ["<b>Manganese (Mn)</b>", "Photosynthesis (splitting water), enzymes", "Interveinal chlorosis with grey/brown spots on young leaves", "<b>Grey speck of oats</b>; <b>marsh spot of peas</b>"],
  ["<b>Copper (Cu)</b>", "Enzymes, lignin", "Die-back of tips, twisted leaves", "<b>Exanthema / die-back of citrus</b>; 'reclamation disease' of cereals"],
  ["<b>Boron (B)</b>", "Cell walls, <b>pollen and seed set</b>, sugar movement", "Hollow, cracked, corky tissues; poor fruit set", "<b>Brown heart / hollow stem of cauliflower</b>; <b>heart rot of sugar beet</b>; internal cork of apple; fruit cracking of pomegranate/litchi"],
  ["<b>Molybdenum (Mo)</b>", "<b>Nitrogen fixation</b> (nitrogenase enzyme) and nitrate reduction", "Pale, cupped leaves; legumes fix less N", "<b>Whiptail of cauliflower</b>"],
  ["<b>Chlorine (Cl)</b>", "Water balance, photosynthesis", "Wilting, bronzing", "—"],
  ["<b>Nickel (Ni)</b>", "Part of the enzyme <b>urease</b> (breaks down urea)", "Urea builds up to toxic levels in leaves", "'Mouse-ear' of pecan"])
+ trap("<b>Khaira</b> disease of rice = <b>zinc</b> deficiency (first reported from <b>Pantnagar</b>, Uttarakhand, by Y. L. Nene in the 1960s) — "
       "it is <b>not</b> caused by a fungus or virus. <b>Whiptail</b> of cauliflower = <b>molybdenum</b>; <b>brown heart</b> of cauliflower = <b>boron</b>. "
       "Both are cauliflower — keep them apart.")
+ trap("Interveinal chlorosis of <b>old</b> leaves = <b>magnesium</b>; of <b>young</b> leaves = <b>iron</b>. Whole old leaf yellow = <b>nitrogen</b>.")
+ h("Nutrient status of Indian soils")
+ ul("<b>Nitrogen</b>: deficient in almost all Indian soils — the most widely deficient <b>macronutrient</b> and the most used fertiliser.",
     "Phosphorus: low to medium in most soils (especially red, laterite and black soils). Potassium: generally medium to high (alluvial and black soils are rich), but being mined out by intensive cropping.",
     "<b>Zinc</b> is traditionally called the <b>most widespread micronutrient deficiency</b> in Indian soils (about <b>36–40%</b> of samples deficient in older all-India surveys), followed by <b>boron</b> (about 23%) and iron (about 13%); copper and manganese deficiencies are much less common.",
     "Newer ICAR–IISS Bhopal data (2.4 lakh samples, published 2021), counting 'latent' (hidden) deficiency too, put <b>sulphur</b> first (about 59%), then <b>zinc</b> (about 51%) and <b>boron</b> (about 45%).",
     "Soils also commonly lack <b>organic carbon</b> (see section [[as-soil-properties]]).")
+ trap("If a question asks for the most common <b>micronutrient</b> deficiency in India, answer <b>zinc</b>. If it asks about <b>secondary</b> nutrients, the answer is <b>sulphur</b>. "
       "Zinc sulphate is the usual fix for khaira.")
+ h("Common fertilisers and what they contain")
+ table(["Fertiliser", "Nutrient content (approx.)", "Note"],
  ["<b>Urea</b>", "<b>46% N</b>", "Most used fertiliser in India; highest N content of common solids. <b>Neem-coated</b> urea made 100% compulsory in 2015 (slows release, stops diversion)"],
  ["<b>DAP</b> (di-ammonium phosphate)", "<b>18% N + 46% P₂O₅</b>", "Second most used; main phosphorus source"],
  ["<b>SSP</b> (single super phosphate)", "16% P₂O₅ + about 11–12% S + calcium", "Also supplies sulphur — good for oilseeds"],
  ["<b>MOP</b> (muriate of potash, KCl)", "<b>60% K₂O</b>", "India imports almost all its potash"],
  ["Ammonium sulphate", "About 20.6% N + 24% S", "Acidifying"],
  ["Zinc sulphate", "About 21% Zn (heptahydrate) / 33% (monohydrate)", "For zinc deficiency (khaira)"],
  ["Gypsum (calcium sulphate)", "Calcium + sulphur", "Reclaims sodic soils; S for groundnut"],
  ["<b>Nano urea</b> (liquid)", "Nitrogen as nano-particles, sprayed on leaves", "Developed by <b>IFFCO</b>; launched 2021 (Kalol, Gujarat). Nano DAP followed in 2023"])
+ ul("Recommended <b>N : P : K</b> use ratio for India is generally given as <b>4 : 2 : 1</b>; actual use is far more nitrogen-heavy, which harms soil health.",
     "Phosphorus and potash are shown as P₂O₅ and K₂O (oxide form) on fertiliser bags — a convention, not the actual chemical in the bag.")
+ h("Organic sources and biofertilisers")
+ table(["Source", "What it is / does", "Used with"],
  ["<b>Rhizobium</b>", "Bacteria in <b>root nodules of legumes</b>; fix air nitrogen (symbiotic)", "Pulses, soybean, groundnut, berseem"],
  ["<b>Azotobacter</b>", "Free-living nitrogen-fixing bacteria (aerobic)", "Wheat, vegetables, cotton"],
  ["<b>Azospirillum</b>", "Lives close to roots (associative) and fixes N", "Cereals, millets, sugarcane"],
  ["<b>Blue-green algae</b> (cyanobacteria: Anabaena, Nostoc)", "Fix nitrogen in standing water", "<b>Paddy</b>"],
  ["<b>Azolla</b>", "A small water fern hosting <b>Anabaena azollae</b>; fixes N and adds organic matter", "<b>Paddy</b> fields"],
  ["<b>Frankia</b>", "Actinomycete that nodulates non-legume trees", "Casuarina, alder"],
  ["<b>PSB</b> (phosphate-solubilising bacteria)", "Release locked-up phosphorus (Pseudomonas, Bacillus)", "Most crops"],
  ["<b>Mycorrhiza</b> (VAM)", "Fungi that extend roots; improve <b>phosphorus</b> and water uptake", "Most crops, trees"],
  ["<b>Green manure</b>", "A crop grown and ploughed in while green", "<b>Dhaincha</b> (Sesbania), <b>sunhemp</b> (Crotalaria), cowpea; <b>Gliricidia</b> leaves (green-leaf manure)"],
  ["FYM, compost, vermicompost", "Rotted dung, residues; vermicompost made by earthworms (Eisenia fetida)", "All soils — raises organic carbon"])
+ key("17 essential elements; <b>macro: N, P, K + Ca, Mg, S</b>; <b>micro: Zn, Fe, Mn, Cu, B, Mo, Cl, Ni</b>. "
      "<b>Khaira of rice = zinc</b>; whiptail of cauliflower = Mo; brown heart of cauliflower / heart rot of beet = B; grey speck of oats = Mn; "
      "blossom-end rot = Ca; Mg = centre of chlorophyll. Old-leaf symptoms = mobile (N, P, K, Mg); young-leaf = immobile (Ca, S, Fe, B). "
      "Most widespread micronutrient deficiency in India = <b>zinc</b>. Urea 46% N; DAP 18-46-0; MOP 60% K₂O; ideal NPK <b>4:2:1</b>. "
      "Rhizobium = legumes; Azolla/BGA = paddy.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-problems", "Problem Soils and Their Reclamation", (
plain("A <b>problem soil</b> is one that cannot grow normal crops because of a chemical or physical defect — too acidic, too salty, "
      "too much sodium, or too wet. <b>Reclamation</b> means treating it so it can be farmed again. The single most-asked pair: "
      "<b>acidic soil → lime; alkaline (sodic) soil → gypsum</b>.")
+ h("Saline vs sodic (alkali) vs saline-sodic — the lab definitions")
+ table(["Soil", "EC (salt)", "pH", "ESP (exchangeable sodium %)", "Look", "Main salts"],
  ["<b>Saline</b>", "<b>More than 4 dS/m</b>", "Below 8.5", "Below 15", "<b>White crust</b> on top ('white alkali'); soil stays crumbly", "Chlorides and sulphates of Na, Ca, Mg (neutral salts)"],
  ["<b>Sodic / alkali</b>", "Below 4 dS/m", "<b>Above 8.5</b> (can reach 10+)", "<b>Above 15</b>", "Dark, sticky when wet, <b>hard and cloddy</b> when dry; dark crust from dissolved humus ('black alkali'); water stands on top", "<b>Sodium carbonate and bicarbonate</b>"],
  ["<b>Saline-sodic</b>", "More than 4", "Around or below 8.5", "Above 15", "Behaves like saline until salts are washed out — then turns sodic", "Both"])
+ plain("Why sodium is so harmful: sodium makes clay particles <b>disperse</b> (fall apart). The soil loses its crumbs, pores close up, "
        "water cannot soak in and roots cannot breathe. Salt in saline soil causes '<b>physiological drought</b>' — the water outside the root is so "
        "salty that the plant cannot pull it in, and wilts even in wet soil.",
        analogy="Pickles stay preserved because salt pulls water out of cells. Plant roots in saline soil face the same pull.")
+ h("How each problem soil is fixed")
+ table(["Problem", "Cause", "Where in India", "Reclamation", "Tolerant crops"],
  ["<b>Acidic soil</b> (pH &lt; 6.5; serious below 5.5)", "Heavy rain <b>leaches</b> out Ca, Mg, K; acidic parent rock; organic acids; ammonium fertilisers. Problems: <b>aluminium and iron toxicity</b>, P locked up, Ca/Mg/Mo short",
   "<b>North-East</b>, <b>Kerala</b>, Western Ghats, Odisha, Jharkhand, West Bengal, Himachal, hill and laterite areas", "<b>Liming</b>: ground limestone (CaCO₃), <b>dolomite</b> (adds Mg too), quicklime; basic slag (steel-plant waste); paper-mill sludge; wood ash. Add organic matter",
   "Tea, pineapple, rubber, potato, rice, oats, cassava"],
  ["<b>Saline soil</b>", "Evaporation &gt; rainfall; rising water table under canals; sea-water flooding",
   "Gujarat coast &amp; Rann, Rajasthan, coastal deltas, Sundarbans, Haryana, Punjab", "<b>Leaching</b> with good-quality water + <b>sub-surface drainage</b> (buried perforated pipes) to carry salts away; avoid over-irrigation; mulch to cut evaporation",
   "<b>Barley</b>, cotton, sugar beet, date palm, mustard, salt-tolerant rice"],
  ["<b>Sodic / alkaline soil</b> (usar, reh, kallar)", "Sodium carbonate builds up in poorly drained plains under irrigation",
   "<b>Indo-Gangetic plains</b> — <b>Uttar Pradesh</b> (largest sodic area), Haryana, Punjab; also parts of Bihar, MP", "<b>Gypsum</b> (calcium sulphate): <b>calcium replaces sodium</b> on the clay, then sodium sulphate is <b>leached</b> away. Also pyrite, phosphogypsum, sulphur, <b>press-mud</b> (sugar-mill waste), FYM, green manure (dhaincha)",
   "<b>Rice</b> first (standing water helps leaching), barley, wheat (Kharchia-65, KRL varieties), <b>Karnal grass</b>, dhaincha; trees: Prosopis, babul (Acacia nilotica)"],
  ["<b>Waterlogged soil</b>", "Water table rises close to the surface (within about 2 m): <b>canal seepage</b>, over-irrigation, flat land, poor drainage; often leads to salinity",
   "Canal commands of <b>Punjab, Haryana</b>, Rajasthan (Indira Gandhi Canal), deltas, Kerala lowlands", "<b>Lining canals</b>, surface and sub-surface <b>drainage</b>, <b>conjunctive use</b> (pump groundwater along with canal water), <b>bio-drainage</b> (trees like eucalyptus pump water out)",
   "Rice, jute, para grass"])
+ ul("<b>Salt-affected land in India</b>: about <b>6.73 million ha</b> (ICAR-CSSRI) — about <b>2.96 m ha saline</b> and <b>3.77 m ha sodic</b>. "
     "<b>Gujarat</b> has the largest salt-affected area (mostly saline); <b>Uttar Pradesh</b> the largest sodic area. Estimates differ slightly by source.",
     "CSSRI's <b>gypsum technology</b> has helped reclaim roughly 2 million ha of sodic land (mainly UP, Haryana, Punjab).",
     "Salt-tolerant crop varieties from <b>CSSRI, Karnal</b>: rice <b>CSR</b> series (e.g. CSR-30 basmati), wheat <b>KRL</b> series; the old Indian salt-tolerant wheat <b>Kharchia-65</b> comes from Rajasthan.",
     "Acid soils are thought to cover roughly <b>a quarter to a third of India's cultivable land</b> (estimates vary by source and pH cut-off).")
+ trap("<b>Lime</b> corrects <b>acidity</b>; <b>gypsum</b> corrects <b>sodicity/alkalinity</b> (it is not used to make soil more alkaline). "
       "<b>Saline</b> soils need <b>water and drainage</b>, not gypsum — there is little sodium to replace. "
       "pH above <b>8.5</b> and ESP above <b>15</b> = sodic; EC above <b>4 dS/m</b> = saline.")
+ trap("<b>Reh, kallar, usar, thur</b> all mean salt/alkali-affected barren land — not a soil 'type' with a separate parent rock. "
       "Usar is mainly a <b>UP</b> term; kallar/thur are <b>Punjab</b> terms.")
+ key("Acidic → <b>lime</b> (dolomite if Mg is short); <b>sodic/alkaline → gypsum</b> + leaching; <b>saline → leaching + drainage</b>; waterlogging → drainage, canal lining, bio-drainage. "
      "Saline: EC &gt; 4 dS/m, pH &lt; 8.5; Sodic: pH &gt; 8.5, ESP &gt; 15. Salt-affected area ≈ <b>6.73 m ha</b>; largest in <b>Gujarat</b> (saline), <b>UP</b> (sodic). "
      "Barley is the classic salt-tolerant crop; tea is the classic acid-loving crop. Institute: <b>CSSRI Karnal</b>.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-erosion", "Soil Erosion, Land Degradation and Conservation", (
plain("<b>Soil erosion</b> is the removal of the top layer of soil by <b>water, wind</b> (or ice and gravity) faster than new soil can form. "
      "Because the topsoil holds most of the humus and nutrients, erosion steals the most valuable part first. "
      "It is often called a '<b>creeping death</b>' of the soil.",
      "Main human causes: <b>deforestation</b>, <b>overgrazing</b>, <b>shifting cultivation</b> (<b>jhum</b> in the North-East), ploughing "
      "<b>up and down</b> slopes, mining, construction, and leaving fields bare between crops.")
+ h("Water erosion — four stages, from mild to severe")
+ table(["Type", "What happens", "Can normal ploughing fix it?", "Example"],
  ["<b>Splash</b> (raindrop) erosion", "Raindrops hit bare soil like tiny bombs and throw particles up — the <b>first stage</b>", "—", "Any bare field in heavy rain"],
  ["<b>Sheet erosion</b>", "A <b>thin, even layer</b> of topsoil is washed off over a wide area. Hard to notice — hence the most <b>dangerous</b> in the long run", "Not visible, so not noticed", "Gentle slopes of the Deccan and plains"],
  ["<b>Rill erosion</b>", "Run-off gathers into small <b>finger-like channels</b> (a few cm deep)", "<b>Yes</b> — rills are smoothed out by ploughing", "Sloping farmland"],
  ["<b>Gully erosion</b>", "Rills deepen into large <b>gullies</b> (deep channels)", "<b>No</b> — too deep", "Chota Nagpur, Shiwalik foothills"],
  ["<b>Ravines / badlands</b>", "A network of deep gullies cuts the land into useless '<b>badlands</b>'", "No", "<b>Chambal</b> valley (MP, Rajasthan, UP) — the most famous; also Yamuna, Mahi, Sabarmati, Kali Sindh, Betwa valleys"])
+ ul("<b>Stream-bank erosion</b>: rivers cut their banks during floods (Brahmaputra in Assam; <b>Majuli</b> island has shrunk because of it).",
     "<b>Landslides</b> on steep, deforested slopes (Himalaya, Western Ghats) remove soil in one go.",
     "Water erosion is the <b>most widespread</b> form of soil erosion and land degradation in India.",
     "An often-quoted estimate (Dhruva Narayana and Ram Babu, 1983) is that India loses about <b>5.3 billion tonnes</b> of soil a year — about 16 tonnes per hectare.")
+ h("Wind erosion")
+ ul("Common in <b>Rajasthan</b>, Kachchh, south-west Haryana and Punjab — dry, sandy, little vegetation, strong winds in May–June.",
     "Wind moves soil in three ways: <b>saltation</b> (grains bounce along — the <b>largest share</b>, roughly half to three-quarters), <b>suspension</b> (fine dust carried high, as in dust storms), and <b>surface creep</b> (larger grains roll).",
     "Shifting sand dunes (crescent-shaped <b>barchans</b>) bury fields, roads and canals.")
+ h("Soil conservation — the methods")
+ table(["Method", "How it works", "Best for / where"],
  ["<b>Contour ploughing</b>", "Ploughing <b>across</b> the slope, along contour lines; each furrow acts as a small dam", "Gentle slopes"],
  ["<b>Terrace farming</b> (bench terraces)", "Cutting the slope into flat <b>steps</b>; slows run-off", "Steep slopes — <b>Himalaya</b>, Western and Eastern Ghats, NE hills"],
  ["<b>Contour bunding</b>", "Earth banks along contours to hold rain where it falls", "Low-rainfall, gently sloping land (Deccan)"],
  ["<b>Strip cropping</b>", "Alternate strips of <b>row crops</b> (e.g. maize, which leave soil exposed) and <b>cover crops</b> (grass, legumes) that hold soil", "Slopes; windy areas"],
  ["<b>Shelter belts / wind breaks</b>", "Rows of trees planted across the wind direction to cut wind speed", "<b>Rajasthan</b> desert margins, Punjab — checks dunes and wind erosion"],
  ["<b>Mulching</b>", "Covering the soil with straw, leaves or plastic; stops splash, saves moisture", "Dry areas; orchards; vegetables"],
  ["<b>Check dams</b>, gully plugging", "Small barriers across gullies and streams slow water, trap silt and recharge groundwater", "Gullies, ravines, watersheds"],
  ["<b>Cover crops</b>, crop rotation", "Never leave soil bare; legumes add nitrogen", "Everywhere"],
  ["<b>Afforestation</b>, controlled grazing", "Roots bind soil; canopy breaks raindrops", "Hills, ravines, catchments"],
  ["<b>Conservation agriculture</b>", "Zero/minimum tillage, residue retention (e.g. Happy Seeder in Punjab), crop diversification", "Rice–wheat belt"],
  ["<b>Watershed management</b>", "Treating a whole catchment (ridge to valley) together", "Ralegan Siddhi and Hiware Bazar (Maharashtra), Sukhomajri (Haryana) — famous examples"])
+ trap("Contour ploughing is <b>across</b> the slope (parallel to the contour lines), never up and down. "
       "<b>Shelter belts</b> fight <b>wind</b> erosion; <b>terraces</b> fight <b>water</b> erosion on steep slopes. "
       "<b>Rills</b> can be ploughed out; <b>gullies</b> cannot.")
+ h("Land degradation and desertification — the numbers")
+ table(["Fact", "Detail"],
  ["<b>Desertification and Land Degradation Atlas of India</b>", "By ISRO's <b>Space Applications Centre (SAC), Ahmedabad</b>, published June 2021"],
  ["Degraded area (2018–19)", "About <b>97.85 million ha</b> — <b>29.7%</b> of India's geographical area (up from about 94.5 m ha in 2011–13)"],
  ["Biggest process", "<b>Water erosion</b> (about 11% of India's area), then vegetation degradation (about 9%) and <b>wind erosion</b> (about 5.5%)"],
  ["States", "<b>Rajasthan</b> has the largest degraded area, followed by states such as Maharashtra, Gujarat, Ladakh, J&amp;K, Karnataka and Jharkhand. Jharkhand, Rajasthan, Delhi, Gujarat and Goa have more than half their area affected"],
  ["India's target", "Restore <b>26 million ha</b> of degraded land by <b>2030</b> — announced when India hosted <b>UNCCD COP-14</b> (Greater Noida, September 2019)"],
  ["Related day", "<b>World Day to Combat Desertification and Drought — 17 June</b>"])
+ note("'Land degradation' is wider than soil erosion: it includes salinity, waterlogging, loss of vegetation, mining damage and urban spread. "
       "'Desertification' is land degradation in dry (arid, semi-arid, dry sub-humid) areas.")
+ key("Water erosion stages: <b>splash → sheet → rill → gully → ravine</b>. <b>Chambal ravines</b> (MP–Rajasthan–UP) = badlands. Wind erosion: <b>Rajasthan</b>; saltation biggest. "
      "Fixes: contour ploughing (across slope), <b>terracing</b> (steep hills), strip cropping, <b>shelter belts</b> (wind), mulching, check dams. "
      "ISRO SAC atlas (2021): <b>97.85 m ha = 29.7%</b> degraded; water erosion the top cause; target <b>26 m ha restored by 2030</b>. "
      "Jhum = shifting cultivation (NE) causes erosion.",
      "Most likely to be asked")
)),

# ---------------------------------------------------------------------------------------------------------------
S("as-soil-schemes", "Soil Health Card, Institutes and Important Days", (
plain("This is the 'current affairs' corner of soils: the main government scheme, the ICAR institutes that work on soil (ASRB recruits for "
      "ICAR, so the institute names and cities matter), and the international days and years.")
+ h("Soil Health Card (SHC) scheme")
+ table(["Point", "Detail"],
  ["Launched", "<b>19 February 2015</b> by the Prime Minister at <b>Suratgarh</b> (Sri Ganganagar district, <b>Rajasthan</b>). 19 Feb is observed as <b>Soil Health Card Day</b>"],
  ["Slogan", "<b>'Swasth Dhara, Khet Hara'</b> (healthy earth, green farm)"],
  ["Ministry", "Ministry of Agriculture &amp; Farmers Welfare"],
  ["What the card gives", "The soil's nutrient status and a <b>crop-wise recommendation</b> of the fertilisers and amendments the farmer should use"],
  ["Parameters tested — <b>12</b>", "<b>Macro: N, P, K</b>; <b>secondary: S</b>; <b>micro: Zn, Fe, Cu, Mn, B</b>; <b>physical/chemical: pH, EC, OC</b> (organic carbon)"],
  ["How samples are taken", "On a <b>grid</b>: one sample per about <b>2.5 ha in irrigated</b> and <b>10 ha in rainfed</b> areas"],
  ["How often", "Originally every <b>2 years</b>; recent government documents (2025) describe the card as issued once every <b>3 years</b>"],
  ["Cards issued", "Over <b>25 crore</b> by July 2025; about <b>25.9 crore</b> by mid-2026 (as of Nov 2026 — the count keeps rising)"],
  ["Status now", "Since 2022–23 it runs as the 'Soil Health &amp; Fertility' component of the <b>Rashtriya Krishi Vikas Yojana (RKVY)</b>. Centre pays about ₹190 per sample"])
+ trap("SHC tests <b>12</b> parameters: N-P-K (3) + S (1) + Zn-Fe-Cu-Mn-B (5) + pH-EC-OC (3) = 12. "
       "It does <b>not</b> test Ca, Mg, Mo, Cl or Ni. Launched at <b>Suratgarh, Rajasthan</b> in <b>2015</b> — not 2014 (that was when the scheme was announced in the budget).")
+ h("Other schemes and moves linked to soil health")
+ ul("<b>Neem-coated urea</b> — 100% compulsory from 2015.",
     "<b>PM-PRANAM</b> (2023): rewards states that cut chemical fertiliser use.",
     "<b>National Mission on Natural Farming</b> (approved November 2024): chemical-free farming using local cow-based inputs.",
     "<b>Paramparagat Krishi Vikas Yojana</b> (PKVY, 2015): organic farming in clusters.",
     "<b>Per Drop More Crop</b> (micro-irrigation) reduces waterlogging and salinity risks.")
+ h("Key ICAR institutes and bodies on soil")
+ table(["Institute", "Location", "Works on"],
  ["<b>NBSS&amp;LUP</b> — National Bureau of Soil Survey and Land Use Planning", "<b>Nagpur</b> (Maharashtra)", "<b>Soil survey and soil maps</b> of India, land-use planning; uses USDA taxonomy. Set up 1976"],
  ["<b>IISS</b> — Indian Institute of Soil Science", "<b>Bhopal</b> (MP)", "Soil health, fertility, nutrient management, soil biology. Set up 1988"],
  ["<b>CSSRI</b> — Central Soil Salinity Research Institute", "<b>Karnal</b> (Haryana)", "<b>Saline, sodic and waterlogged soils</b>; gypsum technology; salt-tolerant varieties. Set up 1969"],
  ["<b>IISWC</b> — Indian Institute of Soil and Water Conservation (formerly CSWCRTI)", "<b>Dehradun</b> (Uttarakhand)", "<b>Soil erosion</b> and water conservation, watershed management"],
  ["<b>CAZRI</b> — Central Arid Zone Research Institute", "<b>Jodhpur</b> (Rajasthan)", "<b>Desert / arid</b> lands, sand-dune fixing, shelter belts. Set up 1959"],
  ["<b>CRIDA</b> — Central Research Institute for Dryland Agriculture", "<b>Hyderabad</b> (Telangana)", "Rainfed and dryland farming"],
  ["Soil and Land Use Survey of India (SLUSI)", "New Delhi (with regional centres)", "Soil survey for the Ministry of Agriculture (not an ICAR body)"],
  ["Indian Society of Soil Science", "New Delhi", "Professional society of soil scientists"])
+ trap("Do not mix the cities: <b>Nagpur</b> = soil survey (NBSS&amp;LUP); <b>Bhopal</b> = soil science (IISS); <b>Karnal</b> = salinity (CSSRI — Karnal also has NDRI dairy and wheat research); "
       "<b>Dehradun</b> = soil &amp; water conservation (IISWC); <b>Jodhpur</b> = arid zone (CAZRI); <b>Hyderabad</b> = dryland (CRIDA).")
+ h("International days, years and bodies")
+ table(["Day / year / body", "Detail"],
  ["<b>World Soil Day — 5 December</b>", "Recommended by the International Union of Soil Sciences (2002), led by <b>Thailand</b>; FAO backed it; the <b>UN General Assembly</b> (Dec 2013) fixed 5 Dec, first observed officially in <b>2014</b>. The date is the birthday of Thailand's late <b>King Bhumibol Adulyadej</b>, who championed soil conservation"],
  ["Recent World Soil Day themes", "2023: 'Soil and water, a source of life'; 2024: 'Caring for soils: measure, monitor, manage'; 2025: '<b>Healthy soils for healthy cities</b>'; 2026: reported to focus on <b>soil compaction</b> (check the FAO announcement)"],
  ["<b>International Year of Soils — 2015</b>", "Declared by the UN General Assembly; run by FAO. (India launched the Soil Health Card the same year)"],
  ["International Decade of Soils", "<b>2015–2024</b> (declared by the International Union of Soil Sciences)"],
  ["<b>Global Soil Partnership</b>", "Set up by <b>FAO</b> in <b>2012</b>; runs World Soil Day"],
  ["<b>UNCCD</b>", "UN Convention to Combat Desertification (1994); India hosted <b>COP-14</b> in 2019"],
  ["Desertification &amp; Drought Day", "<b>17 June</b>"])
+ key("SHC: <b>19 Feb 2015, Suratgarh (Rajasthan)</b>; '<b>Swasth Dhara, Khet Hara</b>'; <b>12 parameters</b> (N, P, K, S, Zn, Fe, Cu, Mn, B, pH, EC, OC); grid 2.5 ha irrigated / 10 ha rainfed; now under RKVY; 25+ crore cards. "
      "<b>NBSS&amp;LUP Nagpur</b>, <b>IISS Bhopal</b>, <b>CSSRI Karnal</b>, <b>IISWC Dehradun</b>, <b>CAZRI Jodhpur</b>. "
      "<b>World Soil Day 5 Dec</b> (first official 2014, Thai king's birthday); <b>International Year of Soils 2015</b>; desertification day 17 June.",
      "Most likely to be asked")
)),
]
