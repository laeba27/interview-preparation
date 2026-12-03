from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 2 — Climate and the Monsoon"
NAV = "Climate &amp; Monsoon"


def _x(month, day):
    """x position on the monsoon-calendar strip (15 May → 20 Oct)."""
    start = {5: 120, 6: 151, 7: 181, 8: 212, 9: 243, 10: 273}
    doy = start[month] + day
    return 40 + (doy - 135) * 680 / 158


def journey_svg():
    top, bot = 80, 110
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 185" role="img" aria-label="Normal dates of monsoon onset and withdrawal across India, from 22 May to 15 October">']
    months = [((5, 15), (6, 1), "May"), ((6, 1), (7, 1), "June"), ((7, 1), (8, 1), "July"),
              ((8, 1), (9, 1), "August"), ((9, 1), (10, 1), "September"), ((10, 1), (10, 20), "Oct")]
    for (m1, d1), (m2, d2), _ in months:
        a, b = _x(m1, d1), _x(m2, d2)
        out.append(f'<rect class="d-box" x="{a:.0f}" y="{top}" width="{b - a:.0f}" height="{bot - top}" rx="4"/>')
    for (m1, d1), (m2, d2) in [((6, 1), (7, 8)), ((9, 17), (10, 15))]:
        a, b = _x(m1, d1), _x(m2, d2)
        out.append(f'<rect class="d-fill-accent" x="{a:.0f}" y="{top}" width="{b - a:.0f}" height="{bot - top}" rx="4"/>')
        out.append(f'<rect class="d-box-accent" x="{a:.0f}" y="{top}" width="{b - a:.0f}" height="{bot - top}" rx="4"/>')
    for (m1, d1), (m2, d2), name in months:
        a, b = _x(m1, d1), _x(m2, d2)
        out.append(f'<text class="d-mono" x="{(a + b) / 2:.0f}" y="99" text-anchor="middle">{name}</text>')
    onset = [((5, 22), 75, "22 May", "Andaman Sea"), ((6, 1), 190, "1 June", "Kerala (onset)"),
             ((6, 4), 305, "4 June", "Chennai"), ((6, 11), 420, "11 June", "Mumbai, Kolkata"),
             ((6, 27), 535, "27 June", "Delhi"), ((7, 8), 650, "8 July", "covers all India")]
    for (m, d), lx, date, place in onset:
        ex = _x(m, d)
        out.append(f'<path class="d-dash" d="M{ex:.0f} {top}L{lx} 52"/>')
        out.append(f'<text class="d-accent-text" x="{lx}" y="28" text-anchor="middle">{date}</text>')
        out.append(f'<text class="d-sub" x="{lx}" y="44" text-anchor="middle">{place}</text>')
    withdraw = [((9, 17), 480, "17 Sept", "withdrawal begins"), ((9, 25), 600, "25 Sept", "leaves Delhi"),
                ((10, 15), 705, "15 Oct", "leaves India")]
    for (m, d), lx, date, place in withdraw:
        ex = _x(m, d)
        out.append(f'<path class="d-dash" d="M{ex:.0f} {bot}L{lx} 140"/>')
        out.append(f'<text class="d-label" x="{lx}" y="156" text-anchor="middle">{date}</text>')
        out.append(f'<text class="d-sub" x="{lx}" y="172" text-anchor="middle">{place}</text>')
    out.append('</svg>')
    out.append('<figcaption>The monsoon\'s <b>normal</b> calendar, as revised by IMD in 2020. Shaded: the advance '
               '(1 June → 8 July) and the withdrawal, which starts in west Rajasthan (17 Sept → 15 Oct). Real dates move by a week or more each year.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


SECTIONS = [

# ---------------------------------------------------------------------------
S("ac-controls", "What Controls India's Climate", (
plain("<b>Weather</b> is the state of the air on one day (hot, rainy, windy). <b>Climate</b> is the average weather of a place over a long time — usually <b>30 years or more</b>.",
      "India has a <b>tropical monsoon</b> climate. 'Monsoon' comes from the Arabic word <b>mausim</b>, meaning 'season'. It means a <b>seasonal reversal of winds</b>: wet sea-to-land winds in summer, dry land-to-sea winds in winter.",
      "The whole country shares one rhythm (the monsoon) — this is the <b>unity</b>. But temperature and rain differ hugely from place to place — this is the <b>diversity</b>.",
      analogy="Weather is your mood today; climate is your personality. A cheerful person can have one bad day — a desert can have one rainy day.")
+ h("The main controls, one by one")
+ table(["Factor", "What it does", "Indian example"],
  ["<b>Latitude</b>", "Places near the equator get more direct sun and stay hot all year. Far from the equator, there are hot summers and cold winters.",
   "The <b>Tropic of Cancer (23.5°N)</b> runs through the middle of India. South of it is the tropical zone; north of it is the sub-tropical zone."],
  ["<b>The Himalayas</b>", "A huge wall to the north. (1) Blocks icy winds from Central Asia in winter. (2) Traps the summer monsoon winds and makes them drop their rain on India.",
   "Because of this wall, even north India (north of the Tropic) behaves like a tropical monsoon land."],
  ["<b>Land and water</b>", "Land heats and cools fast; sea heats and cools slowly. This difference creates the pressure difference that drives the monsoon.",
   "Hot Thar desert in May (low pressure) vs cooler Indian Ocean (high pressure)."],
  ["<b>Distance from the sea (continentality)</b>", "The sea keeps coastal places mild (small gap between summer and winter). Inland places have extreme climate.",
   "Mumbai, Thiruvananthapuram: mild all year. Delhi, Amritsar: very hot summers, cold winters."],
  ["<b>Altitude (height)</b>", "Temperature falls by about <b>6.5°C for every 1,000 m</b> you climb (the <b>normal lapse rate</b>).",
   "In January, Agra is about 16°C while Darjeeling is about 4°C (NCERT). Hill stations: Shimla, Ooty, Munnar."],
  ["<b>Relief (shape of the land)</b>", "Mountains facing the wind (<b>windward</b> side) get heavy rain; the far side (<b>leeward</b>) stays dry — a <b>rain-shadow</b>.",
   "Western Ghats: Mangaluru very wet, Bengaluru/Pune much drier. Aravallis lie <b>parallel</b> to the wind, so they don't stop it — Rajasthan stays dry."],
  ["<b>Pressure and winds</b>", "Surface winds, upper-air winds (jet streams) and moving storms (western disturbances, cyclones) bring or block rain.",
   "Western disturbances bring winter rain to Punjab; cyclones hit Odisha and Andhra in Oct–Nov."],
  ["<b>Jet streams</b>", "Narrow, very fast winds about 9–15 km up. Their position switches the monsoon on and off. Details in [[ac-mechanism]].",
   "The westerly jet must move north of the Himalayas before the monsoon can burst over India."],
  ["<b>Ocean conditions far away</b>", "Warm or cool sea water in the Pacific (El Niño / La Niña) and the Indian Ocean (IOD) change Indian rainfall.",
   "El Niño years like 2009, 2015 and 2026 gave weak monsoons."])
+ key("The Tropic of Cancer passes through <b>8 states</b>: <b>Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram</b>. Memory line: 'Go Run MP CJ West To Mizoram'.")
+ h("India's extremes (NCERT examples)")
+ table(["What", "Place", "Figure"],
  ["Highest temperature ever recorded", "<b>Phalodi</b>, Jodhpur district, Rajasthan", "<b>51.0°C</b> (19 May 2016)"],
  ["Very cold winters", "<b>Dras</b> (Ladakh), Leh", "About <b>−45°C</b>; Dras is often called one of the coldest inhabited places in the world"],
  ["Same December day, mild south", "Thiruvananthapuram", "About 22°C when Dras is around −45°C"],
  ["Wettest", "<b>Mawsynram</b> and <b>Cherrapunji (Sohra)</b>, Meghalaya", "Over <b>1,000 cm</b> a year"],
  ["Driest", "<b>Jaisalmer</b> (western Rajasthan), <b>Leh</b> (Ladakh)", "Well under 20 cm a year; parts of Ladakh and the far west of Rajasthan get under 10 cm"],
  ["Biggest day–night gap", "Thar desert", "Can be 15–20°C in one day — sand heats and cools fast"],
  ["Smallest yearly temperature gap", "Kerala and island coasts", "A few degrees — the sea keeps it steady"])
+ trap("The Tropic of Cancer splits India almost in half, yet India is called a <b>tropical monsoon</b> country as a whole. The reason is the <b>Himalayas</b>: they keep out cold polar air and keep the monsoon in, so the north behaves like the tropics in summer.")
+ trap("Rajasthan is dry <b>not</b> because it has no mountains, but because the <b>Aravallis run parallel</b> (south-west to north-east) to the Arabian Sea monsoon winds. The winds slide along the hills instead of being forced to rise.")
+ key("Climate = average of <b>30+ years</b>. Temperature drops about <b>6.5°C per km</b> of height. Himalayas = <b>climatic divide</b> between India and Central Asia. Coasts = <b>equable</b> (mild) climate; interior = <b>continental</b> (extreme) climate.")
+ key("1) Tropic of Cancer: 23.5°N, 8 states (Mizoram the easternmost, Gujarat the westernmost). "
      "2) Himalayas block cold winds and trap the monsoon. "
      "3) Highest temperature: Phalodi 51°C (2016). "
      "4) Wettest: Mawsynram; driest: Jaisalmer / Leh. "
      "5) Aravallis are parallel to monsoon winds → Rajasthan dry. "
      "6) Lapse rate ≈ 6.5°C per 1,000 m. "
      "7) 'Monsoon' from Arabic <i>mausim</i>.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-seasons", "The Four Seasons, Western Disturbances and Local Winds", (
plain("The <b>India Meteorological Department (IMD)</b> divides the year into <b>four seasons</b>. Our traditional calendar has <b>six ritus</b>. Learn both — the exam asks both.",
      analogy="Think of the year as a play in four acts: a cool quiet start, a hot build-up, a long wet climax, and a slow ending.")
+ table(["IMD season", "Months", "Also called", "Main features"],
  ["<b>Winter</b>", "<b>January–February</b>", "Cold weather season", "Dry land-to-sea winds; clear skies; cold north; western disturbances bring rain/snow to the north-west"],
  ["<b>Pre-monsoon</b>", "<b>March–May</b>", "Hot weather season, summer", "Rising heat; loo; dust storms; thunderstorms (kalbaisakhi, mango showers)"],
  ["<b>South-west monsoon</b>", "<b>June–September</b>", "Rainy season", "Moist sea-to-land winds; about <b>three-quarters</b> of India's yearly rain"],
  ["<b>Post-monsoon</b>", "<b>October–December</b>", "Retreating monsoon / north-east monsoon season", "Clear skies, 'October heat'; cyclones; rain on the <b>Tamil Nadu</b> coast"])
+ h("The six traditional seasons (ritus)")
+ table(["Ritu", "Hindu months", "Roughly"],
  ["Vasanta (spring)", "Chaitra–Vaisakha", "March–April"], ["Grishma (summer)", "Jyeshtha–Ashadha", "May–June"],
  ["Varsha (rains)", "Shravana–Bhadra", "July–August"], ["Sharad (autumn)", "Ashvin–Kartika", "September–October"],
  ["Hemanta (pre-winter)", "Margashirsha–Pausha", "November–December"], ["Shishira (winter)", "Magha–Phalguna", "January–February"])
+ h("1. Winter (January–February)")
+ ul("A <b>high-pressure</b> area builds over north-west India and Central Asia (cold, heavy air). Winds blow <b>from land to sea</b> — these are the north-east <b>trade winds</b>. Being from land, they are dry.",
     "<b>January is the coldest month</b> in most of north India. Temperature falls from south to north: Chennai about 24–25°C, the northern plains 10–15°C, frost and cold waves in Punjab, Haryana, Rajasthan.",
     "Dense <b>fog</b> over the Indo-Gangetic plains disrupts trains and flights.",
     "The south has no real winter — the sea keeps it warm.")
+ h("Western disturbances — the farmer's winter gift")
+ plain("<b>Western disturbances (WDs)</b> are low-pressure systems (small storms) that start over the <b>Mediterranean Sea</b> (and are refreshed over the Caspian Sea and West Asia). The <b>sub-tropical westerly jet stream</b> carries them east into India in winter.",
       "They bring <b>light rain to the plains</b> of Punjab, Haryana, Delhi, western UP and Rajasthan, and <b>snow to the western Himalayas</b>. The winter rain in the north-west is locally called <b>'mahawat'</b>.")
+ table(["Why WDs matter", "Explanation"],
  ["<b>Rabi crops</b>", "A little winter rain at the right time helps <b>wheat, barley, mustard and gram</b> (chickpea). Rain in January–February is called 'worth its weight in gold' for wheat."],
  ["<b>Snow = summer water</b>", "Himalayan snowfall melts in summer and feeds rivers like the Indus, Sutlej and Ganga."],
  ["<b>Cold waves and fog</b>", "After a WD passes, cold north-west winds follow — cold waves and fog."],
  ["<b>Risk</b>", "Untimely WDs in March–April bring <b>hail and unseasonal rain</b> that flatten ripe wheat."])
+ trap("Winter rain in <b>Punjab/Haryana</b> comes from <b>western disturbances</b> (Mediterranean origin). Winter rain in <b>Tamil Nadu</b> comes from the <b>north-east monsoon</b> (Bay of Bengal). Two different causes — exams love mixing them.")
+ h("2. Pre-monsoon / hot weather season (March–May)")
+ ul("The sun moves north, and the heat belt moves with it: about <b>38°C on the Deccan in March</b>, <b>42°C in Gujarat and Madhya Pradesh in April</b>, <b>45°C+ in north-west India in May</b> (NCERT).",
     "By late May a long low-pressure belt, the <b>heat low / monsoon trough</b>, stretches from the <b>Thar desert</b> to the <b>Chhotanagpur plateau</b>. This low will later pull the monsoon winds in.",
     "The south is less hot (sea influence); the hottest month in the south is usually April–May, in the north May–June.")
+ h("Local winds and storms — high exam value")
+ table(["Name", "Where", "When", "What it is / why it matters"],
  ["<b>Loo</b>", "North and north-west plains (Punjab to Bihar)", "May–June afternoons", "Hot, dry, dusty west winds; temperature 45–50°C; can cause <b>heat stroke</b>"],
  ["<b>Andhi</b> (dust storm)", "Rajasthan, Punjab, Haryana, western UP", "May–June", "Violent dust storms; sometimes followed by a light shower that cools the air"],
  ["<b>Mango showers</b>", "<b>Kerala</b> and coastal <b>Karnataka</b>", "April–May (end of summer)", "Pre-monsoon thundershowers; help mangoes ripen early"],
  ["<b>Blossom showers</b> (also cherry blossom / <b>coffee showers</b>)", "<b>Kerala</b> and <b>Karnataka</b> (Kodagu/Coorg, Chikkamagaluru)", "March–April", "Make <b>coffee</b> plants flower; without them the coffee crop suffers"],
  ["<b>Kalbaisakhi</b> / <b>Nor'westers</b>", "<b>West Bengal</b>, Odisha, Assam, Bihar", "April–May evenings", "Violent thunderstorms coming from the north-west. 'Kal-baisakhi' = 'calamity of the month of Baisakh'. Rain helps <b>tea, jute and (aus) rice</b>"],
  ["<b>Bardoli chheerha</b> / 'tea showers'", "<b>Assam</b>", "April–May", "Assamese names for the nor'westers; good for <b>tea</b>"],
  ["<b>Mahawat</b>", "Punjab, Haryana, Rajasthan", "December–February", "Winter rain from western disturbances; good for rabi wheat"],
  ["<b>'October heat'</b>", "Northern plains and much of India", "October", "Hot and humid weather after the monsoon leaves — clear skies + wet ground"])
+ trap("<b>Kalbaisakhi = Nor'westers</b> (Bengal), and in <b>Assam</b> they are called <b>Bardoli chheerha</b> or tea showers. Mango showers = <b>Kerala/Karnataka</b>; coffee (blossom) showers = <b>Karnataka/Kerala</b>. Loo = <b>north Indian plains</b>, not Rajasthan alone.")
+ h("3. South-west monsoon (June–September)")
+ p("The main rainy season — about <b>75%</b> of India's yearly rain. Its mechanism, arrival and branches are covered in [[ac-mechanism]] and [[ac-progress]].")
+ h("4. Post-monsoon / retreating monsoon (October–December)")
+ ul("The sun moves south; the low over north India weakens and shifts to the <b>Bay of Bengal</b>. The monsoon withdraws step by step from the north-west.",
     "Skies clear and temperature rises again for a few weeks — <b>'October heat'</b>, made sticky by moist ground.",
     "The low over the Bay gives birth to <b>tropical cyclones</b> in October–November (see [[ac-cyclones]]).",
     "The <b>north-east monsoon</b>: dry north-east winds cross the Bay of Bengal, pick up moisture and rain on <b>Tamil Nadu, Puducherry, south coastal Andhra Pradesh, Kerala and south interior Karnataka</b>. Tamil Nadu gets close to <b>half</b> of its yearly rain in October–December (the coast, like Chennai, even more).")
+ key("Why is Tamil Nadu dry in June–September? (1) It lies in the <b>rain-shadow</b> of the Western Ghats for the Arabian Sea branch, and (2) the <b>Bay of Bengal branch blows parallel</b> to its coast. So its main rain comes later, from the north-east monsoon.")
+ key("1) IMD's four seasons and months: Jan–Feb, Mar–May, Jun–Sep, Oct–Dec. "
      "2) Western disturbances: Mediterranean origin, carried by the westerly jet → winter rain for <b>wheat</b>. "
      "3) Mango showers: Kerala/Karnataka. Blossom (coffee) showers: Karnataka/Kerala. "
      "4) Kalbaisakhi = Nor'westers, West Bengal; Bardoli chheerha = Assam. "
      "5) Loo: hot dry winds, northern plains, May–June. "
      "6) Tamil Nadu coast: main rain Oct–Dec (NE monsoon). "
      "7) 'October heat' after monsoon withdrawal.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-mechanism", "How the Monsoon Works: Theories, Jet Streams, El Niño and IOD", (
plain("No single cause explains the monsoon. Scientists add several ideas together: <b>heating of land</b>, the <b>northward shift of the ITCZ</b>, <b>jet streams</b> high in the sky, heating of the <b>Tibetan plateau</b>, and <b>ocean conditions</b> in the Pacific and Indian Oceans.",
      analogy="A car needs fuel, a working engine and the handbrake released. Land heating is the fuel, the ITCZ and Somali jet are the engine, and the westerly jet moving away from India is the handbrake being released.")
+ h("1. Classical (thermal) theory — land–sea breeze on a giant scale")
+ ul("Proposed by <b>Edmond Halley</b> (1686).",
     "In summer the land (especially the Thar and north-west India) heats much more than the Indian Ocean. Hot air rises → <b>low pressure over land</b>. The cooler ocean has <b>high pressure</b>.",
     "Wind blows from high to low pressure, so moist air flows from sea to land → rain. In winter the opposite happens.",
     "<b>Weakness</b>: it cannot explain the sudden 'burst', the breaks, or why rain differs so much year to year.")
+ h("2. ITCZ (dynamic) theory")
+ ul("The <b>Inter-Tropical Convergence Zone (ITCZ)</b> is a belt of low pressure where the trade winds of the two hemispheres meet. Air rises there and forms clouds. It follows the overhead sun.",
     "In July the ITCZ moves north to about <b>20°–25°N</b> and lies over the Ganga plain. There it is called the <b>monsoon trough</b>.",
     "The <b>south-east trade winds</b> of the southern hemisphere are pulled across the equator. The <b>Coriolis force</b> (the effect of Earth's spin) turns them to the right, so they become <b>south-west winds</b> — the south-west monsoon.",
     "Linked with the German meteorologist <b>H. Flohn</b> (1950s).")
+ h("3. Jet streams")
+ plain("A <b>jet stream</b> is a narrow river of very fast wind high in the sky (about 9–15 km up). India has two that matter.")
+ table(["", "<b>Sub-tropical Westerly Jet (STWJ)</b>", "<b>Tropical Easterly Jet (TEJ)</b>"],
  ["Direction", "Blows from west to east", "Blows from east to west"],
  ["When over India", "<b>Winter</b> (October–May): lies south of the Himalayas; splits into two around Tibet", "<b>Summer</b> (June–September) only"],
  ["Where", "Over north India (about 25–30°N)", "Over the peninsula, about 15°N, roughly 13–15 km high"],
  ["Role", "Brings <b>western disturbances</b>. While it stays south of the Himalayas, the monsoon cannot start. In early June it <b>jumps north of the Tibetan plateau</b> → the monsoon <b>bursts</b>.", "Forms because of the heated Tibetan plateau. A <b>strong TEJ = strong monsoon</b>; helps tropical depressions form and move west across India."],
  ["Remember", "Its exit = handbrake off", "Discovered by Indian scientist <b>P. Koteswaram</b> (1958)"])
+ h("4. Tibetan plateau heating")
+ ul("The Tibetan plateau is huge and about <b>4–5 km high</b>. In summer it heats the air high up directly, like a <b>raised hot-plate</b>.",
     "This creates an <b>upper-air high pressure</b> (anticyclone) over Tibet. Air flowing out of it to the south becomes the <b>Tropical Easterly Jet</b>, which sinks over the southern Indian Ocean and strengthens the Mascarene High — completing a giant loop.",
     "Heavy <b>winter snow over Tibet and Eurasia</b> delays this heating and tends to <b>weaken</b> the monsoon (an idea first used by H. F. Blanford of IMD in the 1880s).")
+ h("5. Mascarene High and the Somali jet")
+ table(["Feature", "What it is", "Role"],
  ["<b>Mascarene High</b>", "A <b>high-pressure</b> area in the southern Indian Ocean, near the <b>Mascarene Islands</b> (Mauritius, Réunion), east of Madagascar", "The 'pump' that pushes air north towards India. A stronger Mascarene High → stronger monsoon winds"],
  ["<b>Somali jet</b> (Findlater jet)", "A strong <b>low-level</b> wind (about 1–1.5 km up) that crosses the equator along the coast of <b>Somalia/East Africa</b> and turns east over the Arabian Sea", "Carries most of the moisture to the <b>west coast</b> of India. Also causes upwelling of cold water off Somalia and Oman"])
+ h("Putting it together — the sequence")
+ ol("April–May: the land and Tibet heat up; a low forms over the Thar and the Ganga plain.",
     "The Mascarene High strengthens in the southern Indian Ocean.",
     "The ITCZ moves north; south-east trades cross the equator and turn into south-west winds; the Somali jet sets up.",
     "Early June: the westerly jet leaves north India and moves north of Tibet; the easterly jet sets up over the peninsula.",
     "The monsoon <b>bursts</b> over Kerala (~1 June) and moves north in surges (see [[ac-progress]]).",
     "September: the land cools, the ITCZ moves south, the westerly jet returns, and the monsoon withdraws.")
+ h("El Niño, La Niña and ENSO")
+ plain("<b>El Niño</b> (Spanish for 'the little boy', i.e. the Christ child — it shows up near Christmas) is an unusual <b>warming</b> of the sea surface in the central and eastern <b>Pacific Ocean</b>, off Peru. <b>La Niña</b> ('the little girl') is the opposite: unusual <b>cooling</b> there.",
       "The <b>Southern Oscillation</b> is a see-saw of air pressure between <b>Tahiti</b> (east Pacific) and <b>Darwin</b> (Australia). It was discovered by <b>Sir Gilbert Walker</b>, Director-General of IMD, in the 1920s. Ocean and air act together, so the whole thing is called <b>ENSO</b> (El Niño–Southern Oscillation).",
       analogy="Imagine a bathtub where the water is usually pushed to one end (Asia) by the wind. If the wind weakens, the warm water sloshes back to the other end (Peru) — and the clouds and rain follow the warm water away from India.")
+ table(["", "<b>El Niño</b>", "<b>La Niña</b>"],
  ["Pacific off Peru", "Warmer than normal", "Cooler than normal"],
  ["Trade winds", "Weak (sometimes reverse)", "Stronger than normal"],
  ["Rising air and rain", "Shift east, over the central Pacific; air <b>sinks</b> over India and Indonesia", "Strong rising air over Indonesia and the Indian Ocean"],
  ["Indian monsoon", "<b>Usually weak</b>; droughts, heat", "<b>Usually good or excess</b>; floods possible; colder winters"],
  ["Indian years", "Deficient monsoons in <b>2002, 2009, 2014, 2015</b>; below normal 2023; <b>2026</b> (87% of normal)", "Normal-to-above-normal monsoons in 2020, 2021 and 2022 (a rare three-year La Niña)"],
  ["Measured by", "Niño 3.4 sea temperature at least <b>+0.5°C</b> above normal for several months", "Niño 3.4 at least <b>0.5°C</b> below normal"])
+ note("<b>ENSO status (as of November 2026):</b> a <b>strong El Niño</b> is under way. NOAA kept an El Niño Advisory in force in its November 2026 update and expected strong conditions to last through January–March 2027, possibly weakening in early 2027. This El Niño developed during the 2026 monsoon, which ended at only <b>87%</b> of normal (IMD). Check the latest status before the exam.")
+ h("Indian Ocean Dipole (IOD)")
+ plain("The <b>IOD</b> (sometimes called the 'Indian Niño') is a temperature difference between the <b>western Indian Ocean</b> (near Africa/Arabian Sea) and the <b>eastern Indian Ocean</b> (near Indonesia/Sumatra). Identified in <b>1999</b> by N. H. Saji and T. Yamagata.")
+ table(["Phase", "Sea temperature", "Effect on India"],
  ["<b>Positive IOD</b>", "West (Arabian Sea side) <b>warmer</b>, east (Indonesia) cooler", "<b>Helps</b> the monsoon — more moisture and rising air near India. Can cancel a bad El Niño (1997: strong El Niño, yet normal rain). In 2019 a strong positive IOD helped India get 110% rain"],
  ["<b>Negative IOD</b>", "West <b>cooler</b>, east warmer", "<b>Weakens</b> the monsoon — clouds move towards Indonesia/Australia"],
  ["Neutral", "Near normal on both sides", "Little effect"])
+ h("Madden–Julian Oscillation (MJO)")
+ ul("The <b>MJO</b> is a large band of clouds and rain that travels <b>eastward</b> along the equator, going round the world in about <b>30–60 days</b>. Named after Roland Madden and Paul Julian (1971).",
     "When its wet phase is over the <b>Indian Ocean</b>: monsoon <b>onset</b> is helped, rain spells are <b>active</b>, and cyclones form more easily in the Bay of Bengal and Arabian Sea.",
     "When its wet phase moves to the Pacific: a lull or <b>break</b> in Indian rain.",
     "ENSO and IOD act over a whole <b>season</b>; the MJO acts over <b>weeks</b>.")
+ trap("<b>El Niño</b> = warm Pacific = <b>bad</b> for the Indian monsoon. <b>Positive IOD</b> = warm western Indian Ocean = <b>good</b> for the monsoon. Do not assume 'warm = bad' everywhere — it depends on <b>which</b> ocean.")
+ trap("Not every El Niño year is a drought year, and not every drought is in an El Niño year. 1997 had a very strong El Niño but normal rain (positive IOD rescued it). ENSO tilts the odds; it does not decide alone.")
+ key("1) Thermal theory: Halley (1686) — land heats faster than sea. "
      "2) ITCZ over the Ganga plain in July = <b>monsoon trough</b>; south-east trades turn into south-west winds (Coriolis force). "
      "3) Westerly jet moves north of the Himalayas → monsoon bursts; Tropical Easterly Jet (Koteswaram) over the peninsula in summer. "
      "4) Mascarene High (near Mauritius) and Somali jet push moisture to India. "
      "5) El Niño = warm Pacific → weak monsoon; La Niña → good monsoon. "
      "6) Southern Oscillation: Tahiti–Darwin pressure see-saw; Gilbert Walker. "
      "7) Positive IOD helps; negative IOD hurts. "
      "8) MJO: eastward-moving, 30–60 days.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-progress", "Onset, Branches, Breaks and Withdrawal of the Monsoon", (
plain("The monsoon does not arrive everywhere at once. It enters at the southern tip of India, then sweeps north and west in pulses, covering the whole country in about five weeks. It leaves in the reverse direction.",
      analogy="Think of a tide coming in over a beach — it advances in waves, sometimes pauses, then rushes again; and it goes out slowly.")
+ journey_svg()
+ h("Normal dates (IMD revision of 2020)")
+ p("In <b>April 2020</b> IMD revised the 'normal' dates. Onset dates are based on <b>1961–2019</b> data and withdrawal dates on <b>1971–2019</b>. The Kerala onset date (1 June) did not change.")
+ table(["Event", "New normal date", "Old normal date"],
  ["Reaches the Andaman Sea", "22 May", "—"],
  ["<b>Onset over Kerala</b>", "<b>1 June</b>", "1 June (unchanged)"],
  ["Chennai", "4 June", "1 June"],
  ["Mumbai", "11 June", "10 June"],
  ["Kolkata", "11 June", "10 June"],
  ["Delhi", "<b>27 June</b>", "—"],
  ["<b>Covers the whole country</b>", "<b>8 July</b>", "15 July"],
  ["<b>Withdrawal begins</b> (from west Rajasthan)", "<b>17 September</b>", "1 September"],
  ["Leaves Delhi", "25 September", "—"],
  ["Leaves the whole country", "<b>15 October</b>", "15 October"])
+ trap("After the 2020 revision: the monsoon covers India <b>a week earlier (8 July, not 15 July)</b> and starts withdrawing <b>more than two weeks later (17 Sept, not 1 Sept)</b>. Older books still print the old dates.")
+ h("How IMD declares onset over Kerala")
+ ul("After <b>10 May</b>, if at least <b>60% of 14 listed stations</b> in Kerala and coastal Karnataka get <b>2.5 mm or more rain for two days in a row</b>, onset can be declared on the second day —",
     "provided the <b>westerly winds</b> are deep and strong enough, and satellites show thick clouds (low outgoing long-wave radiation).",
     "So the onset is a declared event based on <b>rain + wind + cloud</b> rules, not just 'the first rain'.")
+ h("'Burst' of the monsoon")
+ p("The onset over Kerala often comes suddenly, with heavy rain, thunder and strong winds for several days. This sudden start is called the <b>burst of the monsoon</b>. Temperature drops sharply.")
+ h("The two branches")
+ table(["", "<b>Arabian Sea branch</b>", "<b>Bay of Bengal branch</b>"],
  ["Strength", "<b>Stronger</b> (the Arabian Sea is bigger, and most of the branch reaches India)", "Weaker"],
  ["First hits", "<b>Western Ghats</b> (Kerala, Karnataka, Goa, Konkan)", "<b>Myanmar coast</b> and <b>north-east India</b> (Meghalaya, Assam)"],
  ["Path", "Splits into three: (1) hits the Western Ghats — heavy rain on the windward side; (2) enters central India through the <b>Narmada–Tapi</b> valleys; (3) goes into <b>Saurashtra, Kachchh and Rajasthan</b> — little rain, because the Aravallis are parallel", "Trapped by the funnel-shaped <b>Khasi–Garo–Jaintia hills</b> (record rain at Mawsynram), then turned <b>west</b> by the Himalayas, moving up the Ganga plain"],
  ["Meets", "Both branches merge over the north-western Ganga plain (around Delhi/Punjab)", ""])
+ h("Rain falls as you go west up the Ganga plain")
+ table(["City", "Approx. SW monsoon/annual rain (NCERT)"],
  ["Kolkata", "~119 cm"], ["Patna", "~105 cm"], ["Prayagraj (Allahabad)", "~76 cm"], ["Delhi", "~56 cm"])
+ p("The Bay branch loses moisture as it moves inland. So rain <b>decreases from east to west</b> in the north Indian plains. On the peninsula, rain <b>decreases from the west coast eastward</b> over the Deccan (rain-shadow).")
+ h("Monsoon trough, depressions and breaks")
+ ul("The <b>monsoon trough</b> is a low-pressure line running roughly from <b>Ganganagar (Rajasthan) to the head of the Bay of Bengal</b>. Its position decides where it rains.",
     "<b>Monsoon depressions</b> (lows from the Bay of Bengal) travel west-north-west along the trough and give most of the rain to central and north India.",
     "<b>Active spell</b>: trough in its normal place, depressions coming in → widespread rain.",
     "<b>Break in the monsoon</b>: rain stops over most of India for a week or more, usually in <b>July–August</b>. Main cause: the trough shifts north to the <b>Himalayan foothills</b>. Then the plains dry up, but the foothills and north-east get very heavy rain → <b>floods in Assam and Bihar</b>. On the west coast, breaks happen when winds blow parallel to the coast.",
     "Breaks hurt <b>kharif</b> crops at sowing or flowering time.")
+ h("Withdrawal (retreat)")
+ ul("Withdrawal starts from <b>west Rajasthan around 17 September</b> and ends around <b>15 October</b> from the whole country (the south peninsula then moves into the north-east monsoon).",
     "IMD's signs of withdrawal: no rain for about 5 days in a region, a dry high-pressure (anticyclone) forming over the north-west, and less moisture in the air.",
     "<b>The onset is sudden; the retreat is gradual.</b>")
+ h("Recent monsoon years (IMD figures)")
+ table(["Year", "Kerala onset", "Covered all India", "Season rain (% of LPA)", "Note"],
  ["2023", "8 June", "2 July", "94% — below normal", "El Niño year"],
  ["2024", "30 May", "2 July", "108%", "Above normal"],
  ["2025", "<b>24 May</b> (earliest since 2009)", "<b>29 June</b> (9 days early)", "<b>108%</b>", "Above normal"],
  ["<b>2026</b>", "<b>4 June</b> (3 days late)", "<b>9 July</b>", "<b>87% — deficient</b> (759.4 mm)", "Reached Andamans early (16 May); withdrawal began 19 Sept; El Niño developing; East &amp; NE India got its lowest rain since 1901"])
+ note("2026 figures are from IMD's 'Salient Features of the 2026 Southwest Monsoon' (30 September 2026): 87% of LPA, the 13th lowest since 1901. June 65%, July 101%, August 84%, September 92% of LPA.")
+ trap("Mumbai and Delhi do <b>not</b> always get the monsoon in order. In 2023 both got it on the <b>same day</b> (25 June). The normal dates are averages, not rules.")
+ key("1) Onset over Kerala: <b>1 June</b>. Covers India: <b>8 July</b>. Withdrawal starts: <b>17 September</b> (west Rajasthan). Leaves India: <b>15 October</b>. "
      "2) Revised by IMD in <b>2020</b>. "
      "3) 'Burst' = sudden, violent onset. "
      "4) Arabian Sea branch is stronger; first hits the Western Ghats. Bay branch hits the north-east, then turns west along the Ganga plain. "
      "5) Break = trough shifts to the Himalayan foothills; floods in Assam/Bihar. "
      "6) Rain decreases east → west in the Ganga plain (Kolkata > Patna > Prayagraj > Delhi). "
      "7) 2026 monsoon: 87% of LPA — deficient.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-rainfall", "Rainfall Distribution and Climatic Regions (Köppen)", (
plain("India gets on average about <b>115–120 cm</b> of rain a year, but it is very unevenly spread — over 1,000 cm in parts of Meghalaya and under 10 cm in Ladakh.",
      "Roughly: <b>June–September ~75%</b>, October–December ~11–13%, March–May ~10%, January–February ~2–3%.",
      analogy="It is like a family where one child gets a full plate and another gets crumbs — the average looks fine, but it hides the gap.")
+ h("Wettest and driest places")
+ table(["Record", "Place", "Why"],
  ["<b>Highest average rainfall in the world</b>", "<b>Mawsynram</b> (East Khasi Hills, Meghalaya) — about 1,180 cm a year", "Bay branch is trapped in a funnel of the Khasi hills and forced up steeply"],
  ["Second wettest", "<b>Cherrapunji (Sohra)</b>, a few km away", "Same reason. Holds the world records for the most rain in <b>12 months</b> (August 1860–July 1861, about 2,650 cm) and in <b>one month</b> (July 1861, about 930 cm)"],
  ["Driest regions", "<b>Western Rajasthan</b> (Jaisalmer, Barmer), <b>Ladakh</b> (Leh)", "Rajasthan: Aravallis parallel to wind, no barrier. Ladakh: rain-shadow behind the Great Himalaya"],
  ["Interesting contrast", "<b>Shillong</b> gets much less rain than Cherrapunji, though only ~50 km away", "Shillong lies on the leeward (rain-shadow) side of the hills"],
  ["Rain-shadow in the north-east", "<b>Guwahati</b> and parts of central Assam", "Lies behind the Shillong plateau"])
+ h("Isohyets and rainfall regions")
+ p("An <b>isohyet</b> is a line on a map joining places with <b>equal rainfall</b> (iso = equal, hyetos = rain). Similar map lines: <b>isotherm</b> (equal temperature), <b>isobar</b> (equal pressure).")
+ table(["Annual rain", "Regions (NCERT)", "Typical farming"],
  ["<b>Over 200 cm</b> (very high)", "West coast and Western Ghats; sub-Himalayan areas of the north-east; Garo–Khasi–Jaintia hills; Andaman &amp; Nicobar", "Rice, plantation crops (tea, coffee, rubber, spices, coconut)"],
  ["<b>100–200 cm</b> (high)", "Southern Gujarat, east Tamil Nadu, Odisha, Jharkhand, Bihar, eastern MP, Chhattisgarh, northern Ganga plain along the foothills, Cachar valley, Manipur", "Rice, jute (east), sugarcane"],
  ["<b>50–100 cm</b> (low)", "Western UP, Delhi, Haryana, Punjab, Jammu, eastern Rajasthan, Gujarat, the Deccan plateau", "Wheat, millets, pulses, cotton — irrigation needed"],
  ["<b>Under 50 cm</b> (inadequate)", "Western Rajasthan, Kachchh, Ladakh, parts of Punjab/Haryana, interior Deccan (rain-shadow)", "Bajra, pastoralism; dry farming"])
+ h("Main rain-shadow areas")
+ ul("<b>Leeward side of the Western Ghats</b>: Pune, Marathwada, interior Karnataka (north Karnataka), Rayalaseema (Andhra Pradesh). These are drought-prone.",
     "<b>Ladakh</b> (behind the Great Himalaya and Zaskar ranges) — cold desert.",
     "<b>Tamil Nadu</b> during the SW monsoon (leeward of the Ghats).",
     "<b>Shillong, Guwahati</b> (behind the Khasi hills / Shillong plateau).")
+ h("Variability — the less rain, the less reliable")
+ p("Rainfall <b>variability</b> (measured by the <b>coefficient of variation</b>) tells how much rain changes from year to year. Rule: <b>low-rainfall areas have the highest variability</b>.")
+ table(["Variability", "Where"],
  ["Less than 25% (reliable)", "West coast, Western Ghats, north-eastern peninsula, eastern Ganga plains, north-east India, Uttarakhand, Himachal"],
  ["25–50%", "Most of the rest of India"],
  ["More than 50% (unreliable)", "Western Rajasthan, northern Jammu &amp; Kashmir/Ladakh, interior Deccan"])
+ h("Köppen's classification of India's climate")
+ plain("<b>Wladimir Köppen</b> grouped climates by temperature and rainfall (and the natural vegetation they support). Capital letters give the main type; small letters add detail.")
+ table(["Letter", "Meaning"],
  ["A", "Tropical — every month warm (above 18°C)"], ["B", "Dry (arid/semi-arid)"], ["C", "Warm temperate — mild winters"],
  ["D", "Cold, snowy forest climate"], ["E", "Polar / very cold (in India, high mountains)"],
  ["w", "Dry <b>winter</b>"], ["s", "Dry <b>summer</b>"], ["m", "Monsoon — short dry season, heavy rain"],
  ["h", "Hot (dry climates)"], ["S / W", "Steppe (semi-arid) / desert"], ["g", "'Ganges type' — hottest month comes <b>before</b> the summer solstice (May–June, before the rains)"],
  ["f, c", "No dry season; cool short summer"], ["t", "Tundra"])
+ table(["Code", "Type", "Region in India (NCERT)"],
  ["<b>Amw</b>", "Monsoon with short dry season", "<b>West coast south of Goa</b> (Konkan–Malabar; Kerala, coastal Karnataka)"],
  ["<b>As</b>", "Monsoon with <b>dry summer</b>", "<b>Coromandel coast</b> — coastal Tamil Nadu and adjoining Andhra Pradesh (rain in winter)"],
  ["<b>Aw</b>", "Tropical savanna", "Most of the <b>peninsular plateau</b> south of the Tropic of Cancer"],
  ["<b>BShw</b>", "Semi-arid steppe", "<b>North-western Gujarat</b>, parts of western Rajasthan and Punjab"],
  ["<b>BWhw</b>", "Hot desert", "<b>Extreme western Rajasthan</b> (Thar)"],
  ["<b>Cwg</b>", "Monsoon with dry winter", "<b>Ganga plain</b>, eastern Rajasthan, northern Madhya Pradesh, most of north-east India"],
  ["<b>Dfc</b>", "Cold humid winter, short summer", "<b>Arunachal Pradesh</b>"],
  ["<b>E</b> (Et, EF)", "Polar / tundra", "Higher areas of <b>Jammu &amp; Kashmir, Ladakh, Himachal Pradesh</b>; mountain areas of <b>Uttarakhand</b> (tundra, Et)"])
+ trap("<b>As</b> (dry summer) is the <b>Coromandel coast of Tamil Nadu</b> — the only part of India where the summer is the dry season and the rain comes in winter (NE monsoon). <b>Amw</b> is the <b>west</b> coast. Don't swap them.")
+ trap("<b>Mawsynram</b> has the highest <b>average</b> rainfall; <b>Cherrapunji</b> holds the record for the most rain in <b>12 months</b> (1860–61) and in <b>one month</b>. Both are in the <b>Khasi hills</b> of Meghalaya. Cherrapunji's official name is now <b>Sohra</b>.")
+ key("1) Mawsynram — wettest (average); Cherrapunji/Sohra — record single year. "
      "2) Driest: Jaisalmer (west Rajasthan), Leh (Ladakh). "
      "3) Isohyet = line of equal rainfall. "
      "4) Rain-shadow: Pune/Marathwada, north interior Karnataka, Rayalaseema, Ladakh, Shillong. "
      "5) Low rain = high variability (west Rajasthan > 50%). "
      "6) Köppen: Amw = west coast; As = Coromandel; Aw = peninsular plateau; BWhw = west Rajasthan; Cwg = Ganga plain; Dfc = Arunachal; E = high Himalaya. "
      "7) About 75% of rain falls June–September.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-cyclones", "Tropical Cyclones and How They Are Named", (
plain("A <b>tropical cyclone</b> is a huge, spinning storm that forms over warm seas. Air spirals inward towards a centre of very low pressure, rises, and makes towering clouds. In the northern hemisphere it spins <b>anticlockwise</b>.",
      "The calm centre is the <b>eye</b>; the ring of the most violent winds and rain around it is the <b>eye-wall</b>. The biggest killer is usually the <b>storm surge</b> — sea water pushed onto the land.",
      analogy="Like water swirling down a bathtub drain — but sideways, hundreds of kilometres wide, and fed by the heat of a warm sea.")
+ h("Conditions needed")
+ ul("Sea surface temperature above about <b>26–27°C</b> (a deep layer of warm water) — the fuel.",
     "<b>Coriolis force</b> — so they do not form within about <b>5° of the equator</b>.",
     "Low <b>vertical wind shear</b> (winds at the top and bottom of the storm similar) — this is why few cyclones form in the <b>monsoon months</b>, when the shear is strong.",
     "A pre-existing low-pressure area and moist air.")
+ h("Bay of Bengal vs Arabian Sea")
+ table(["", "<b>Bay of Bengal</b>", "<b>Arabian Sea</b>"],
  ["Frequency", "<b>Far more</b> — roughly <b>4 times</b> as many as the Arabian Sea", "Fewer"],
  ["Why", "Warmer, shallower, less salty surface water; leftovers of Pacific typhoons enter from the South China Sea; funnel shape", "Cooler water (upwelling off Somalia and Oman); drier air from Arabia"],
  ["States hit", "Odisha, Andhra Pradesh, Tamil Nadu, West Bengal (and Bangladesh, Myanmar)", "Gujarat, Maharashtra (and Oman, Pakistan)"],
  ["Trend", "Most numerous", "Becoming <b>more frequent and intense</b> as the sea warms (e.g. Tauktae 2021, Biparjoy 2023)"])
+ table(["Cyclone season", "Months", "Note"],
  ["Pre-monsoon", "<b>April–May</b> (and early June)", "Secondary peak (e.g. Fani, Amphan, Yaas, Remal)"],
  ["Post-monsoon", "<b>October–December</b>", "<b>Main peak</b>, especially <b>November</b> (e.g. Phailin, Hudhud, Montha, Ditwah)"])
+ h("IMD classification of low-pressure systems")
+ table(["Category", "Wind speed (km/h)", "Knots"],
  ["Low-pressure area", "below 31", "below 17"],
  ["Depression (D)", "31–49", "17–27"],
  ["Deep Depression (DD)", "50–61", "28–33"],
  ["<b>Cyclonic Storm (CS)</b> — gets a name", "<b>62–88</b>", "34–47"],
  ["Severe Cyclonic Storm (SCS)", "89–117", "48–63"],
  ["Very Severe Cyclonic Storm (VSCS)", "118–166", "64–89"],
  ["Extremely Severe Cyclonic Storm (ESCS)", "167–221", "90–119"],
  ["<b>Super Cyclonic Storm (SuCS)</b>", "<b>222 and above</b>", "120 and above"])
+ h("The naming system")
+ ul("North Indian Ocean cyclones are named by <b>IMD's Regional Specialised Meteorological Centre (RSMC), New Delhi</b>, using a list made by the <b>WMO/ESCAP Panel on Tropical Cyclones</b>.",
     "Naming was agreed in <b>2000</b>; the first named storm was <b>Onil</b> (2004, Gujarat). The first list had 64 names from 8 countries and ended with <b>Amphan</b> (2020).",
     "Since 2018 the panel has <b>13 member countries</b>: <b>Bangladesh, India, Iran, Maldives, Myanmar, Oman, Pakistan, Qatar, Saudi Arabia, Sri Lanka, Thailand, UAE, Yemen</b> (alphabetical order — names are used in this order).",
     "New list (published <b>April 2020</b>): <b>169 names</b> — 13 from each country. First used: <b>Nisarga</b> (Bangladesh, June 2020, Maharashtra).",
     "A storm gets a name only when it reaches <b>Cyclonic Storm</b> strength (<b>62 km/h</b>). Names are used <b>once only</b> — never repeated.",
     "Rules: neutral to politics, religion and gender; not offensive; at most <b>8 letters</b>; easy to pronounce.")
+ table(["India's 13 names in the 2020 list"], ["Gati, Tej, <b>Murasu</b>, Aag, Vyom, Jhar, Probaho, Neer, Prabhanjan, Ghurni, Ambud, Jaladhi, Vega"])
+ h("Recent named cyclones (as of November 2026)")
+ table(["Cyclone", "Year", "Sea", "Name from", "Landfall / note"],
  ["Fani", "2019 (May)", "Bay", "Bangladesh", "Odisha (Puri) — rare summer ESCS"],
  ["<b>Amphan</b>", "2020 (May)", "Bay", "Thailand", "West Bengal–Bangladesh; Super Cyclonic Storm; last name of the old list"],
  ["Nisarga", "2020 (June)", "Arabian Sea", "Bangladesh", "Maharashtra; first name of the new list"],
  ["Tauktae", "2021 (May)", "Arabian Sea", "Myanmar", "Gujarat (Saurashtra)"],
  ["Yaas", "2021 (May)", "Bay", "Oman", "Odisha"],
  ["<b>Biparjoy</b>", "2023 (June)", "Arabian Sea", "Bangladesh", "Gujarat (Kachchh); one of the longest-lasting in the Arabian Sea"],
  ["Michaung", "2023 (Dec)", "Bay", "Myanmar", "Andhra Pradesh; floods in Chennai"],
  ["Remal", "2024 (May)", "Bay", "Oman", "Bangladesh–West Bengal"],
  ["Dana", "2024 (Oct)", "Bay", "Qatar", "Odisha"],
  ["Fengal", "2024 (Nov–Dec)", "Bay", "Saudi Arabia", "Tamil Nadu–Puducherry"],
  ["Shakhti", "2025 (Oct)", "Arabian Sea", "Sri Lanka", "Stayed at sea"],
  ["<b>Montha</b>", "2025 (Oct)", "Bay", "Thailand", "Andhra Pradesh (near Kakinada)"],
  ["Senyar", "2025 (Nov)", "Strait of Malacca area", "UAE", "Rare storm very close to the equator; hit Indonesia (Sumatra)"],
  ["<b>Ditwah</b>", "2025 (Nov)", "Bay (SW)", "Yemen", "Sri Lanka, then Tamil Nadu coast"],
  ["<b>Arnab</b>", "2026 (Oct)", "Bay", "Bangladesh", "Andhra Pradesh (near Yanam); VSCS; first named storm of 2026"],
  ["<b>Murasu</b>", "2026 (Oct–Nov)", "Bay", "<b>India</b> (Tamil: a drum)", "Andhra Pradesh (Ongole–Chirala); SCS"],
  ["<b>Akvan</b>", "2026 (Nov)", "Bay", "Iran", "Odisha (near Gopalpur); SCS"])
+ note("<b>Next names in line (as of 30 November 2026):</b> Kaani (Maldives), Ngamann (Myanmar), Sail (Oman), Sahab (Pakistan), Lulu (Qatar). Check for any new storm before the exam.")
+ h("Famous older cyclones")
+ ul("<b>1999 Odisha Super Cyclone</b> (unnamed, October 1999) — about 10,000 deaths; led to Odisha's disaster authority (OSDMA).",
     "<b>Phailin</b> (2013, Odisha) and <b>Hudhud</b> (2014, Visakhapatnam) — mass evacuations kept deaths low; showed India's improved warning system.")
+ trap("Cyclones are <b>rare in July–August</b> even though the sea is warm — strong wind shear during the monsoon tears them apart. The two seasons are <b>April–May</b> and <b>October–December</b>.")
+ trap("A <b>depression</b> is not named. Naming starts at <b>Cyclonic Storm (62 km/h, 34 knots)</b>. The name comes from the <b>next country in the list</b>, not from the country that gets hit.")
+ key("1) Bay of Bengal gets ~4× more cyclones than the Arabian Sea. "
      "2) Seasons: April–May and October–December (peak November). "
      "3) Named by RSMC New Delhi; WMO/ESCAP panel; <b>13 countries</b>; 2020 list of <b>169 names</b>. "
      "4) Named at Cyclonic Storm ≥ 62 km/h; Super Cyclonic Storm ≥ 222 km/h. "
      "5) Anticlockwise in the northern hemisphere; calm eye. "
      "6) 2026 storms: Arnab (Bangladesh), Murasu (India), Akvan (Iran). "
      "7) India's names include Gati, Tej, Murasu, Aag, Vyom.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-hazards", "Droughts, Floods, Heat Waves and Climate Change", (
plain("Because so much of India's farming depends on the monsoon, a weak or badly timed monsoon means <b>drought</b>, and too much rain in a short time means <b>floods</b>. Rising temperatures are adding <b>heat waves</b> to this list.")
+ h("Types of drought")
+ table(["Type", "What it means", "Example sign"],
  ["<b>Meteorological</b>", "Rainfall far below normal for a long time", "IMD: rain deficiency of <b>more than 25%</b> — 'moderate' if 26–50%, 'severe' if more than 50%"],
  ["<b>Hydrological</b>", "Surface and ground water run low — rivers, reservoirs, wells, lakes", "Dry tanks, falling water table — can come even after normal rain if water was over-used"],
  ["<b>Agricultural</b>", "<b>Soil moisture</b> too low for crops during the growing season", "Crops wilt; sowing fails; yields fall"],
  ["<b>Ecological</b>", "Natural ecosystems (forests, grasslands, wetlands) suffer", "Fodder shortage, animal deaths"])
+ ul("IMD calls a year an <b>all-India drought year</b> when the season's rain is more than <b>10% below normal</b> and more than <b>20% of the country</b> is under drought.",
     "Drought-prone areas: <b>western Rajasthan</b> and Kachchh (extreme), eastern Rajasthan, Marathwada, Vidarbha, north interior Karnataka, <b>Rayalaseema</b>, interior Tamil Nadu, <b>Bundelkhand</b>, south Jharkhand, interior Odisha.",
     "The <b>Manual for Drought Management</b> (Ministry of Agriculture, 2016; updated 2020) declares drought using rainfall, sown area, <b>vegetation index</b> (satellite), <b>soil moisture</b> and water storage — not rain alone.",
     "Old programmes: <b>Drought Prone Areas Programme (DPAP), 1973</b>; <b>Desert Development Programme (DDP), 1977–78</b>. Today: watershed development, PM Krishi Sinchayee Yojana ('Har Khet Ko Pani', 'Per Drop More Crop').")
+ trap("A <b>hydrological</b> drought can follow even a normal monsoon if groundwater is over-pumped. And an <b>agricultural</b> drought can happen with normal total rain if the rain comes in a few heavy bursts with long dry gaps.")
+ h("Floods")
+ ul("The <b>Rashtriya Barh Ayog</b> (National Flood Commission, report 1980) put India's flood-prone area at about <b>40 million hectares</b> (about one-eighth of the country).",
     "Most flood-prone: <b>Assam, Bihar, Uttar Pradesh, West Bengal</b>, Odisha's deltas. <b>Bihar</b> is the most flood-prone state; the <b>Kosi</b> is called the 'Sorrow of Bihar' (see the Rivers part for river details).",
     "Causes: heavy monsoon rain, breaks that dump rain on the foothills, silted river beds, cyclones, dam releases, deforestation, and urban drains choked in cities (<b>urban floods</b> — Mumbai 2005, Chennai 2015).",
     "<b>Cloudburst</b>: IMD defines it as about <b>10 cm (100 mm) of rain in one hour</b> over a small area (roughly 20–30 sq km) — common in Uttarakhand and Himachal; causes flash floods and landslides.",
     "<b>Central Water Commission (CWC)</b> issues flood forecasts for rivers; IMD gives the rain forecast.")
+ h("Heat waves and cold waves (IMD criteria)")
+ table(["", "Heat wave", "Cold wave"],
  ["When it can be considered", "Maximum temperature at least <b>40°C in the plains</b>, <b>37°C on the coast</b>, <b>30°C in the hills</b>", "Minimum temperature at or below <b>10°C in the plains</b> (0°C in the hills)"],
  ["By departure from normal", "Heat wave: <b>4.5–6.4°C above normal</b>. Severe: more than 6.4°C above", "Cold wave: <b>4.5–6.4°C below normal</b>. Severe: more than 6.4°C below"],
  ["By actual value", "Heat wave if maximum ≥ <b>45°C</b>; severe if ≥ <b>47°C</b> (plains)", "Cold wave if minimum ≤ <b>4°C</b>; severe if ≤ <b>2°C</b> (plains)"])
+ ul("Heat wave belt: Rajasthan, Punjab, Haryana, UP, Bihar, Odisha, Vidarbha, Telangana, Andhra Pradesh — mainly <b>April–June</b>.",
     "<b>Ahmedabad</b> made South Asia's <b>first Heat Action Plan</b> (2013) after the 2010 heat wave.",
     "<b>Terminal heat</b>: a sudden hot spell in <b>March</b> when wheat grains are filling makes them shrivel. The 2022 March heat cut wheat yields and India restricted wheat exports in May 2022.")
+ h("IMD colour-coded weather warnings")
+ table(["Colour", "Meaning", "Action"],
  ["<b>Green</b>", "No warning", "No action needed"], ["<b>Yellow</b>", "Watch", "Be aware / be updated"],
  ["<b>Orange</b>", "Alert", "Be prepared"], ["<b>Red</b>", "Warning", "Take action"])
+ h("Climate change and Indian agriculture")
+ ul("India's average temperature rose by about <b>0.7°C between 1901 and 2018</b> (Ministry of Earth Sciences report, 2020). <b>2024</b> was India's <b>warmest year since records began in 1901</b> (IMD).",
     "Monsoon rain: total amount has not changed much, but there are <b>fewer rainy days and more very heavy rain events</b>, and longer dry spells — bad for rain-fed crops.",
     "Effects on farms: <b>heat stress on wheat</b> (terminal heat), lower rice yields with hot nights, more <b>pests and diseases</b>, water stress, <b>sea-level rise</b> and <b>salt water entering</b> deltas (Sundarbans, Krishna–Godavari), melting glaciers changing river flows.",
     "Responses: <b>National Action Plan on Climate Change (NAPCC, 2008)</b> with 8 missions, one being the <b>National Mission for Sustainable Agriculture (NMSA)</b>; ICAR's <b>NICRA</b> (2011) and climate-resilient villages; heat- and flood-tolerant varieties; zero tillage, direct-seeded rice, micro-irrigation; crop insurance (<b>PM Fasal Bima Yojana, 2016</b>).",
     "India's long-term goal: <b>net zero emissions by 2070</b> (announced at COP26, Glasgow, 2021).")
+ key("1) Four drought types: meteorological, hydrological, agricultural, ecological. "
      "2) IMD meteorological drought: deficiency > 25% (severe > 50%). "
      "3) Flood-prone area ~40 million ha (Rashtriya Barh Ayog); Bihar most flood-prone; Kosi = Sorrow of Bihar. "
      "4) Cloudburst ≈ 100 mm in an hour over a small area. "
      "5) Heat wave: ≥ 40°C plains and 4.5°C+ above normal, or ≥ 45°C; severe ≥ 47°C. "
      "6) IMD colours: green, yellow, orange, red. "
      "7) NAPCC 2008 (8 missions, incl. NMSA); NICRA 2011; net zero by 2070.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-forecast", "IMD, Monsoon Forecasts and the Kharif Calendar", (
plain("For a farmer, the two big questions every year are: <b>When will the rain come?</b> and <b>How much will come?</b> IMD answers both with forecasts, and its words — LPA, normal, deficient — appear in the news and in exam questions.")
+ h("India Meteorological Department (IMD)")
+ table(["Fact", "Detail"],
  ["Founded", "<b>1875</b> (it celebrated <b>150 years</b> on 15 January 2025)"],
  ["Headquarters", "<b>New Delhi</b> ('Mausam Bhavan', Lodhi Road). It began in <b>Calcutta</b>, then moved to Shimla, Pune and finally Delhi (1944)."],
  ["First head", "<b>H. F. Blanford</b> (Imperial Meteorological Reporter)"],
  ["Ministry", "<b>Ministry of Earth Sciences (MoES)</b>"],
  ["Regional role", "Its <b>RSMC New Delhi</b> tracks and names cyclones for the North Indian Ocean (see [[ac-cyclones]])"],
  ["Network", "Country divided into <b>36 meteorological sub-divisions</b> and four broad regions: North-west, Central, South Peninsula, East &amp; North-east"],
  ["Recent", "<b>Mission Mausam</b> (approved September 2024) to make India 'weather-ready and climate-smart'; new supercomputers <b>Arka</b> (IITM Pune) and <b>Arunika</b> (NCMRWF Noida), 2024"])
+ h("Long Period Average (LPA)")
+ plain("The <b>LPA</b> is the average June–September rainfall over the whole country for a fixed 50-year period. It is the 'normal' against which each year is compared.",
       "<b>Current LPA = 87 cm (868.6 mm), based on 1971–2020.</b> IMD adopted it in 2022. The earlier LPA was <b>88 cm (880.6 mm)</b> for 1961–2010.",
       analogy="LPA is like a class average. Saying the monsoon is '87% of LPA' is like saying a student scored 87% of the class average.")
+ h("Forecast categories (all-India, June–September)")
+ table(["Category", "Rain as % of LPA"],
  ["<b>Deficient</b>", "Less than 90%"], ["<b>Below normal</b>", "90–95%"], ["<b>Normal</b>", "96–104%"],
  ["<b>Above normal</b>", "105–110%"], ["<b>Excess</b>", "More than 110%"])
+ h("Categories for actual rain in a sub-division, state or district")
+ table(["Category", "Departure from normal"],
  ["Large excess", "+60% or more"], ["Excess", "+20% to +59%"], ["<b>Normal</b>", "<b>−19% to +19%</b>"],
  ["Deficient", "−20% to −59%"], ["Large deficient", "−60% to −99%"], ["No rain", "−100%"])
+ trap("Two different scales. For the <b>whole country's season</b>, 'normal' is a narrow band (<b>96–104%</b> of LPA in forecasts). For a <b>district or sub-division</b>, 'normal' is wide (<b>±19%</b>). And the LPA is <b>87 cm</b> now (1971–2020), not 89 or 88 cm as older books say.")
+ h("When IMD forecasts")
+ ul("<b>First-stage long-range forecast: mid-April</b> (e.g. 13 April 2026: 92% of LPA, ±5%).",
     "<b>Updated forecast: end of May</b>, with forecasts for June, the four regions, and the <b>monsoon core zone</b> (the central belt of mostly rain-fed farming). 2026 update (29 May): 90% of LPA.",
     "Kerala onset date forecast in mid-May; then monthly and weekly forecasts, and daily district warnings.",
     "Tools: dynamical computer models (<b>Monsoon Mission</b>, MoES, 2012 — the coupled model developed at IITM Pune) plus statistical models.")
+ h("The monsoon and the crop calendar")
+ plain("Roughly <b>half of India's net sown area is rain-fed</b>. So the monsoon decides kharif sowing, reservoir and groundwater levels for rabi, and rural incomes. (Crop details are in the Crops part.)")
+ table(["Season", "Sown", "Harvested", "Link to climate", "Main crops"],
  ["<b>Kharif</b>", "<b>June–July</b>, with the monsoon's arrival", "September–October", "Needs heat + monsoon rain; a late onset or a July break delays sowing", "Rice, maize, jowar, bajra, cotton, soybean, groundnut, tur (arhar), moong, urad, jute, sugarcane (planted)"],
  ["<b>Rabi</b>", "October–November, after the monsoon", "March–April", "Needs cool winters; uses stored soil moisture, irrigation and <b>western disturbance</b> rain", "Wheat, barley, gram, mustard, peas, lentil"],
  ["<b>Zaid</b>", "March", "June", "Short summer season between rabi and kharif, irrigated", "Watermelon, muskmelon, cucumber, vegetables, fodder, moong"])
+ ul("<b>Contingency crop plans</b>: <b>ICAR–CRIDA</b> has prepared district-level plans for 600+ districts — what to sow if the monsoon is late or fails (e.g. switch from long-duration rice to short-duration pulses or millets).",
     "<b>Agromet advisories</b>: IMD and ICAR run <b>Gramin Krishi Mausam Sewa (GKMS)</b>. Agro-Met Field Units at State Agricultural Universities and ICAR institutes issue district/block advisories <b>twice a week (Tuesday and Friday)</b>.",
     "Phone apps: <b>Meghdoot</b> (agromet advice for farmers, by IMD, IITM and ICAR), <b>Mausam</b> (weather), <b>Damini</b> (lightning alerts, IITM Pune).")
+ h("Key institutes")
+ table(["Institute", "Where", "Year", "Role"],
  ["<b>IMD</b> — India Meteorological Department", "New Delhi", "1875", "National weather service; forecasts, warnings, cyclone naming (RSMC)"],
  ["<b>IITM</b> — Indian Institute of Tropical Meteorology", "<b>Pune</b>", "1962", "Monsoon research; Monsoon Mission models; Damini app; supercomputers (Pratyush, Arka)"],
  ["<b>NCMRWF</b> — National Centre for Medium Range Weather Forecasting", "<b>Noida</b> (UP)", "1988", "3–10 day forecasts with computer models; supercomputers (Mihir, Arunika)"],
  ["<b>INCOIS</b> — Indian National Centre for Ocean Information Services", "Hyderabad", "1999", "Ocean forecasts, <b>tsunami early warning</b>, potential fishing zone advisories"],
  ["<b>ICAR–CRIDA</b> — Central Research Institute for Dryland Agriculture", "<b>Hyderabad</b>", "1985", "Rain-fed/dryland farming; contingency plans; leads <b>NICRA</b> and the agrometeorology project (AICRPAM)"],
  ["<b>NICRA</b> — National Innovations in Climate Resilient Agriculture", "ICAR network (led by CRIDA)", "<b>2011</b>", "Research + demonstration of climate-resilient technologies in vulnerable districts (climate-resilient villages)"],
  ["<b>ICAR–CAZRI</b> — Central Arid Zone Research Institute", "<b>Jodhpur</b>", "1959", "Desert and arid-zone farming, sand-dune fixing"],
  ["ICAR–NIASM — National Institute of Abiotic Stress Management", "Baramati (Maharashtra)", "2009", "Drought, heat, salinity stress on crops"],
  ["<b>ICRISAT</b> (international)", "Patancheru, Hyderabad", "1972", "Crops of the semi-arid tropics: sorghum, pearl millet, chickpea, pigeonpea, groundnut"])
+ trap("<b>IITM is in Pune</b>; <b>NCMRWF is in Noida</b>; <b>CRIDA is in Hyderabad</b>; <b>CAZRI is in Jodhpur</b>; <b>IMD HQ is in New Delhi</b> (but began in Calcutta). The monsoon research body is IITM, not IMD Pune — though IMD also has a big office in Pune.")
+ key("1) IMD: 1875, HQ New Delhi, under MoES; 150 years in 2025. "
      "2) LPA = <b>87 cm (868.6 mm), 1971–2020</b>; earlier 88 cm (1961–2010). "
      "3) Categories: deficient &lt; 90, below normal 90–95, normal 96–104, above normal 105–110, excess &gt; 110 (% of LPA). "
      "4) Forecasts: mid-April, updated end of May. "
      "5) Kharif sown with the monsoon (June–July); rabi helped by western disturbances. "
      "6) IITM Pune; NCMRWF Noida; CRIDA Hyderabad; CAZRI Jodhpur; NICRA 2011. "
      "7) GKMS agromet advisories twice a week; Meghdoot and Damini apps.", "Most likely to be asked")
)),

# ---------------------------------------------------------------------------
S("ac-zones", "Agro-Climatic and Agro-Ecological Zones", (
plain("India is too varied to plan farming the same way everywhere. So experts divided it into <b>zones</b> with similar climate, soil and land shape. Each zone can then get the crops, research stations and schemes that suit it.",
      "There are <b>three famous zoning systems</b>, each made by a different body for a different purpose. The exam usually asks: <b>who made it, and how many zones?</b>",
      analogy="A school splits students into sections by level so each class can be taught properly. Zoning does the same for farmland.")
+ table(["System", "Made by", "Number", "Year", "Based on", "Purpose"],
  ["<b>Agro-climatic regions</b>", "<b>Planning Commission</b> (Agro-Climatic Regional Planning project, led by Y. K. Alagh)", "<b>15</b>", "1988–89 (Seventh Plan)", "Soil, climate (rain, temperature), water resources, physiography", "Broad regional planning of agriculture for the whole country"],
  ["<b>Agro-climatic zones</b>", "<b>ICAR</b>, under the <b>National Agricultural Research Project (NARP)</b>", "<b>127</b>", "From 1979 (World Bank-aided)", "Rainfall, temperature, soil, cropping pattern, district boundaries — within each state", "Location-specific research; each zone has a <b>zonal research station</b> of a State Agricultural University"],
  ["<b>Agro-ecological regions (AERs)</b>", "<b>ICAR–NBSS&amp;LUP, Nagpur</b> (National Bureau of Soil Survey and Land Use Planning)", "<b>20</b> regions, split into <b>60 sub-regions</b> (AESRs)", "1990 (regions); 1992 onwards (sub-regions)", "<b>Physiography, soils, bio-climate and length of growing period (LGP)</b>", "Scientific land-use planning — matching crops to land"])
+ trap("<b>15</b> = Planning Commission (agro-climatic <b>regions</b>). <b>127</b> = NARP/ICAR (agro-climatic <b>zones</b>). <b>20 and 60</b> = NBSS&amp;LUP Nagpur (agro-<b>ecological</b> regions and sub-regions). The numbers and makers are the whole question.")
+ h("Planning Commission's 15 agro-climatic regions")
+ table(["No.", "Region", "Main areas"],
  ["1", "<b>Western Himalayan</b>", "Jammu &amp; Kashmir, Ladakh, Himachal Pradesh, Uttarakhand"],
  ["2", "<b>Eastern Himalayan</b>", "Sikkim, Arunachal Pradesh, hills of Assam and the other north-eastern states, Darjeeling (West Bengal)"],
  ["3", "<b>Lower Gangetic Plains</b>", "West Bengal (plains)"],
  ["4", "<b>Middle Gangetic Plains</b>", "Bihar, eastern Uttar Pradesh"],
  ["5", "<b>Upper Gangetic Plains</b>", "Western and central Uttar Pradesh"],
  ["6", "<b>Trans-Gangetic Plains</b>", "Punjab, Haryana, Delhi, Chandigarh, Ganganagar (Rajasthan)"],
  ["7", "<b>Eastern Plateau and Hills</b>", "Jharkhand, Chhattisgarh, interior Odisha, parts of West Bengal, MP and Maharashtra"],
  ["8", "<b>Central Plateau and Hills</b>", "Bundelkhand, much of Madhya Pradesh, eastern Rajasthan"],
  ["9", "<b>Western Plateau and Hills</b>", "Deccan Maharashtra, parts of Madhya Pradesh and Rajasthan"],
  ["10", "<b>Southern Plateau and Hills</b>", "Interior Karnataka, Telangana, Rayalaseema, interior Tamil Nadu"],
  ["11", "<b>East Coast Plains and Hills</b>", "Coastal Odisha, Andhra Pradesh, Tamil Nadu, Puducherry"],
  ["12", "<b>West Coast Plains and Ghats</b>", "Kerala, Goa, coastal Karnataka and Maharashtra (Konkan), Nilgiris"],
  ["13", "<b>Gujarat Plains and Hills</b>", "Gujarat (including Saurashtra and Kachchh)"],
  ["14", "<b>Western Dry Region</b>", "Western Rajasthan (Thar)"],
  ["15", "<b>Island Region</b>", "Andaman &amp; Nicobar Islands, Lakshadweep"])
+ key("Memory trick for the 15: <b>2 Himalayan</b> (West, East) + <b>4 Gangetic</b> (Lower, Middle, Upper, Trans) + <b>4 Plateau</b> (East, Central, West, South) + <b>2 Coasts</b> (East, West) + <b>Gujarat</b> + <b>Western Dry</b> + <b>Islands</b> = 15.")
+ h("Length of growing period (LGP) — the key idea behind AERs")
+ plain("<b>LGP</b> is the number of days in a year when there is <b>enough moisture in the soil</b> (from rain plus stored water) and a suitable temperature for crops to grow. A long LGP allows long-duration crops or two crops; a short LGP allows only quick crops like bajra.")
+ table(["Bio-climate", "Rough LGP", "Example"],
  ["Arid", "less than 90 days", "Western Rajasthan, Ladakh (cold arid), Kachchh"],
  ["Semi-arid", "90–150 days", "Deccan plateau, Malwa, Telangana, Haryana"],
  ["Sub-humid", "150–210 days", "Ganga plain, Chhattisgarh, Chhotanagpur"],
  ["Humid to per-humid", "more than 210 days", "Western Ghats, north-east hills, Assam, islands"])
+ h("The 20 agro-ecological regions (NBSS&amp;LUP)")
+ table(["AER", "Region", "Bio-climate"],
  ["1", "Western Himalayas (Ladakh)", "<b>Cold arid</b>"],
  ["2", "Western plain, Kachchh and part of Kathiawar", "Hot arid"],
  ["3", "Deccan plateau (parts of Karnataka and Andhra Pradesh)", "Hot arid"],
  ["4", "Northern plain and central highlands including the Aravallis", "Hot semi-arid"],
  ["5", "Central (Malwa) highlands, Gujarat plains and Kathiawar", "Hot semi-arid"],
  ["6", "Deccan plateau (Maharashtra, Karnataka)", "Hot semi-arid"],
  ["7", "Deccan plateau (Telangana) and Eastern Ghats", "Hot semi-arid"],
  ["8", "Eastern Ghats, Tamil Nadu uplands and Deccan (Karnataka) plateau", "Hot semi-arid"],
  ["9", "Northern plain (Punjab–UP–Bihar belt)", "Hot sub-humid (dry)"],
  ["10", "Central highlands (Malwa, Bundelkhand, eastern Satpura)", "Hot sub-humid"],
  ["11", "Eastern plateau (Chhattisgarh)", "Hot sub-humid"],
  ["12", "Eastern (Chhotanagpur) plateau and Eastern Ghats", "Hot sub-humid"],
  ["13", "Eastern plain (north Bihar, eastern UP)", "Hot sub-humid (moist)"],
  ["14", "Western Himalayas (J&amp;K, Himachal, Uttarakhand)", "Warm sub-humid to humid"],
  ["15", "Bengal and Assam plains", "Hot sub-humid to humid"],
  ["16", "Eastern Himalayas (Sikkim, Arunachal, Darjeeling)", "Warm per-humid"],
  ["17", "North-eastern hills (Purvachal)", "Warm per-humid"],
  ["18", "Eastern coastal plain", "Hot sub-humid to semi-arid"],
  ["19", "Western Ghats and coastal plain", "Hot humid to per-humid"],
  ["20", "Andaman &amp; Nicobar and Lakshadweep islands", "Hot humid to per-humid"])
+ note("Learn the logic rather than all 20: regions 1–3 are <b>arid</b>, 4–8 <b>semi-arid</b>, 9–13 <b>sub-humid</b>, 14–17 the <b>Himalaya and north-east</b>, 18–20 <b>coasts and islands</b>. AER 1 (Ladakh) is the only <b>cold arid</b> one.")
+ h("Other useful terms")
+ ul("Textbook rain bands for un-irrigated farming: <b>dry farming</b> under about <b>75 cm</b> of rain a year (crops face long dry spells); <b>dryland farming</b> about 75–115 cm; <b>rain-fed farming</b> above about 115 cm. CRIDA works on all three.",
     "<b>Agro-climatic zonal planning</b>: making crop plans, varieties and schemes zone by zone instead of state by state.")
+ key("1) Planning Commission: <b>15 agro-climatic regions</b> (1988–89). "
      "2) NARP (ICAR): <b>127 agro-climatic zones</b>. "
      "3) NBSS&amp;LUP Nagpur: <b>20 agro-ecological regions</b>, <b>60 sub-regions</b>. "
      "4) AERs are based on physiography, soils, bio-climate and <b>length of growing period</b>. "
      "5) LGP = days with enough soil moisture for crops. "
      "6) Western Dry Region = western Rajasthan; Trans-Gangetic Plains = Punjab–Haryana. "
      "7) AER 1 = Ladakh, cold arid.", "Most likely to be asked")
)),
]
