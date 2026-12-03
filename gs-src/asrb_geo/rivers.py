from h import S, plain, key, trap, note, h, p, ul, ol, table

PART = "Part 1 — Rivers and Drainage"
NAV = "Rivers"


def prayag_svg():
    y = 88
    prayags = [(120, "Vishnuprayag", "Dhauliganga", ""), (245, "Nandprayag", "Nandakini", ""),
               (370, "Karnaprayag", "Pindar", "(Pindari glacier)"), (495, "Rudraprayag", "Mandakini", "(Kedarnath)"),
               (620, "Devprayag", "Bhagirathi", "(Gangotri – Gaumukh)")]
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 190" role="img" aria-label="The five prayags on the Alaknanda from upstream to downstream: '
           'Vishnuprayag, Nandprayag, Karnaprayag, Rudraprayag and Devprayag, where the Ganga begins">']
    out.append('<text class="d-sub" x="20" y="22">Alaknanda rises at the Satopanth glacier near Badrinath. Read left → right = upstream → downstream.</text>')
    out.append(f'<path class="d-line" d="M20 {y}H740"/>')
    out.append(f'<text class="d-sub" x="20" y="{y - 10}">Alaknanda</text>')
    out.append(f'<text class="d-accent-text" x="740" y="{y - 10}" text-anchor="end">Ganga →</text>')
    for i, (x, name, trib, src) in enumerate(prayags):
        acc = i == 4
        out.append(f'<path class="d-line" d="M{x - 40} 148L{x} {y}"/>')
        if acc:
            out.append(f'<rect class="d-fill-accent" x="{x - 8}" y="{y - 8}" width="16" height="16" rx="3"/>')
        out.append(f'<rect class="{"d-box-accent" if acc else "d-box"}" x="{x - 8}" y="{y - 8}" width="16" height="16" rx="3"/>')
        out.append(f'<text class="d-mono" x="{x}" y="{y - 40}" text-anchor="middle">{i + 1}</text>')
        out.append(f'<text class="{"d-accent-text" if acc else "d-label"}" x="{x}" y="{y - 22}" text-anchor="middle">{name}</text>')
        out.append(f'<text class="d-sub" x="{x - 40}" y="164" text-anchor="middle">{trib}</text>')
        if src:
            out.append(f'<text class="d-sub" x="{x - 40}" y="180" text-anchor="middle">{src}</text>')
    out.append('</svg>')
    out.append('<figcaption>The <b>Panch Prayag</b> (five holy confluences) in Uttarakhand. At each one a river (below) joins the '
               'Alaknanda. At the fifth, <b>Devprayag</b>, the Alaknanda meets the <b>Bhagirathi</b> and the joint river is called '
               'the <b>Ganga</b>. Order to learn: <b>V–N–K–R–D</b>.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


SECTIONS = [

# ---------------------------------------------------------------- 1
S("ar-basics", "Drainage Basics: Words, Two River Families, Patterns", (
plain("<b>Drainage</b> means the way water flows away from land through rivers and streams. All the rivers that join together form a <b>river system</b>. The whole area whose water ends up in one river is that river's <b>drainage basin</b> (or catchment area).",
      "India's rivers come in two families: the <b>Himalayan</b> rivers of the north and the <b>Peninsular</b> rivers of the south. Almost every exam question on rivers starts from this split.",
      analogy="Think of a drainage basin as a giant funnel. Every drop of rain that falls inside the funnel's rim ends up in the same spout — the river's mouth. The rim is the <b>water divide</b>.")
+ h("Words you must know")
+ table(["Word", "Meaning", "Indian example"],
  ["<b>Drainage basin / catchment</b>", "Area drained by one river and its tributaries", "Ganga basin — the largest in India"],
  ["<b>Water divide / watershed</b>", "High ground separating two basins", "<b>Western Ghats</b> (main divide of the Peninsula); the <b>Ambala</b> upland / Delhi ridge between the Indus and Ganga basins"],
  ["<b>Tributary</b>", "A river that <b>joins</b> a bigger river", "Yamuna is a tributary of the Ganga"],
  ["<b>Distributary</b>", "A channel that <b>leaves</b> the main river (usually in a delta)", "Hooghly leaves the Ganga"],
  ["<b>Confluence</b>", "Point where two rivers meet (Hindi: <i>prayag / sangam</i>)", "Devprayag, Prayagraj (Triveni Sangam)"],
  ["<b>Left / right bank</b>", "Sides seen while <b>facing downstream</b>", "Gomti, Ghaghara, Kosi = left bank of the Ganga; Yamuna, Son = right bank"],
  ["<b>Perennial</b> river", "Flows all year", "Ganga, Brahmaputra (snow + rain)"],
  ["<b>Doab</b>", "Land between two rivers that meet", "Ganga–Yamuna doab; Punjab doabs (see [[ar-indus]])"],
  ["<b>Braided channel</b>", "River splits into many channels around sand bars because of heavy silt", "Brahmaputra in Assam"],
  ["<b>Delta</b>", "Triangle of silt dropped at the mouth", "Sundarbans (Ganga–Brahmaputra)"],
  ["<b>Estuary</b>", "Funnel-shaped mouth where tides wash the silt away", "Narmada, Tapi"])
+ h("Himalayan vs Peninsular rivers")
+ table(["Feature", "Himalayan rivers", "Peninsular rivers"],
  ["Main rivers", "Indus, Ganga, Brahmaputra and their tributaries", "Mahanadi, Godavari, Krishna, Kaveri, Narmada, Tapi"],
  ["Source of water", "<b>Snow-melt + rain</b> → <b>perennial</b>", "<b>Rain only</b> → mostly seasonal; low water in summer"],
  ["Age", "Young (the Himalayas are young)", "Much older; flow on the ancient Peninsular block"],
  ["Stage", "Youthful in the mountains (deep V-valleys, gorges), mature in the plains", "Mature; have reached their base level"],
  ["Valleys", "Deep gorges, I- and V-shaped valleys", "Broad, shallow valleys"],
  ["Course", "Meander a lot; <b>change course</b> often (Kosi)", "Fixed, straight-ish courses; very little meandering"],
  ["Basin size", "Very large (Ganga basin about 8.6 lakh sq km in India)", "Smaller (largest is Godavari, about 3.13 lakh sq km)"],
  ["Silt load", "Very heavy", "Lighter"],
  ["Mouth", "Huge delta (Ganga–Brahmaputra)", "East-flowing: deltas; west-flowing: estuaries"],
  ["Irrigation and navigation", "Ideal for canals; navigable in the plains (National Waterways 1 and 2)", "Need dams; mostly not navigable"],
  ["Hydro power", "Large potential in the mountains", "Good where they drop off plateaus (waterfalls)"])
+ trap("'Peninsular rivers are seasonal' is the textbook rule, but the <b>Kaveri</b> is the big exception: its upper basin gets the <b>south-west monsoon</b> (June–Sept) and its lower basin in Tamil Nadu gets the <b>north-east monsoon</b> (Oct–Dec), so it flows almost all year with less ups and downs.")
+ h("Where India's water goes")
+ ul("About <b>77%</b> of India's drainage area drains into the <b>Bay of Bengal</b> (Ganga, Brahmaputra, Mahanadi, Godavari, Krishna, Kaveri …).",
     "About <b>23%</b> drains into the <b>Arabian Sea</b> (Indus, Narmada, Tapi, Mahi, Sabarmati, Periyar …).",
     "A small part has <b>inland drainage</b> — the water never reaches the sea. It ends in a lake or sinks into the sand: the <b>Luni</b> (Rann of Kachchh), the <b>Ghaggar</b> (vanishes in the Thar near Hanumangarh), and the streams feeding <b>Sambhar</b> lake.",
     "Why do most Peninsular rivers flow <b>east</b>? The Peninsular block is <b>tilted</b> — high in the west (Western Ghats), low in the east. The Western Ghats act as the main water divide.",
     "Why do the Narmada and Tapi flow <b>west</b>? They run in <b>rift valleys</b> (long trough-shaped cracks formed when land sank between two faults). The <b>Damodar</b> also flows in a rift valley (NCERT), but it flows east.")
+ p("<b>Basin sizes (NCERT)</b>: <b>14 major</b> basins (over 20,000 sq km — Ganga, Brahmaputra, Indus, Godavari, Krishna, Mahanadi, Narmada, Tapi, Kaveri, Mahi, Pennar, Sabarmati, Brahmani–Baitarani, Barak), <b>44 medium</b> basins (2,000–20,000 sq km, e.g. Periyar, Subarnarekha) and many minor ones.")
+ h("Drainage patterns")
+ p("A <b>drainage pattern</b> is the shape the river and its tributaries make on a map. It depends on the slope and the rocks underneath.")
+ table(["Pattern", "What it looks like", "Why it forms", "Indian example (as given in exam books)"],
  ["<b>Dendritic</b>", "Like the branches of a tree", "Same kind of rock everywhere; gentle slope. The commonest pattern", "Rivers of the <b>northern plains</b> (Ganga, Indus in the plains); most Peninsular rivers"],
  ["<b>Trellis</b>", "Main streams run parallel; small tributaries join at <b>right angles</b>", "Folded rocks — alternate hard ridges and soft valleys", "Old folded hills of <b>Singhbhum</b> (Jharkhand); parallel valleys of the outer Himalayas"],
  ["<b>Radial</b>", "Rivers flow <b>outwards</b> in all directions from a central high point", "A dome, peak or volcano", "<b>Amarkantak</b> (Narmada, Son, Johila; Mahanadi rises nearby); <b>Girnar</b> hills (Gujarat); Mikir hills (Assam)"],
  ["<b>Centripetal</b>", "Rivers flow <b>inwards</b> from all sides into a hollow or lake", "A basin or depression", "<b>Loktak lake</b> (Manipur) — the NCERT example"],
  ["<b>Parallel</b>", "Many rivers flow side by side", "Steep, even slope", "Short <b>west-flowing rivers of the Western Ghats</b>"])
+ h("Rivers by how they formed")
+ table(["Type", "Meaning", "Examples"],
  ["<b>Antecedent</b>", "Existed before the mountain rose; cut a gorge as it rose", "Indus, Sutlej, Brahmaputra (Dihang gorge), Arun–Kosi, Subansiri, Gandak"],
  ["<b>Consequent</b>", "Follow the original slope of the land", "Godavari, Krishna, Kaveri (flow east down the tilt of the Peninsula)"],
  ["<b>Superimposed</b>", "Formed on a younger rock cover, then cut down into older rocks below, keeping the old course", "Damodar, Subarnarekha, Chambal, Banas"])
+ key("Radial = <b>out</b> from a hill (Amarkantak). Centripetal = <b>in</b> to a lake (Loktak). Trellis = right angles (Singhbhum). Dendritic = tree (plains). Parallel = Western Ghats.")
+ key("Bay of Bengal ≈ <b>77%</b> of India's drainage area, Arabian Sea ≈ <b>23%</b>. Rift-valley rivers: <b>Narmada, Tapi</b> (west) and <b>Damodar</b> (east). Antecedent rivers: <b>Indus, Sutlej, Brahmaputra, Kosi, Subansiri</b>. Inland drainage: <b>Luni, Ghaggar</b>, Sambhar streams.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 2
S("ar-indus", "The Indus System and the Indus Waters Treaty", (
plain("The <b>Indus (Sindhu)</b> gave India its name. It rises in Tibet, flows north-west through Ladakh, turns south through Pakistan and falls into the <b>Arabian Sea</b> near Karachi. Five rivers of Punjab join it from the east: <b>Jhelum, Chenab, Ravi, Beas and Sutlej</b>. 'Punjab' means 'land of five waters'.",
      "Only about a <b>third</b> of the Indus basin is in India — in Ladakh, Jammu &amp; Kashmir, Himachal Pradesh and Punjab.")
+ h("The Indus river itself")
+ ul("<b>Source</b>: a glacier near <b>Bokhar Chu</b> in the <b>Kailash range</b>, Tibet, close to Lake <b>Mansarovar</b>. In Tibet it is called <b>Singi Khamban</b> ('Lion's mouth').",
     "<b>Length</b>: about <b>2,880 km</b> (NCERT Class 11); NCERT Class 9 rounds it to 2,900 km. Only about <b>1,114 km</b> is in India (counting the whole of J&amp;K and Ladakh as Indian territory).",
     "<b>Course</b>: flows north-west between the <b>Ladakh and Zaskar ranges</b>, past <b>Leh</b>; cuts a deep gorge near <b>Gilgit</b>; enters Pakistan near Chillar; comes out of the hills at <b>Attock</b>, where the <b>Kabul</b> river joins it from the right.",
     "<b>Himalayan tributaries</b> (in Ladakh/Gilgit-Baltistan): <b>Shyok</b>, <b>Nubra</b>, Gilgit, <b>Zaskar</b>, Hunza, Shigar, Gasting, <b>Dras</b>.",
     "<b>Right-bank tributaries from the west</b> (Pakistan/Afghanistan): <b>Kabul</b>, Kurram, Tochi, Gomal, Viboa, Sangar.",
     "<b>Panjnad</b>: the five Punjab rivers unite into one stream called the Panjnad, which joins the Indus a little above <b>Mithankot</b> (Pakistan).",
     "<b>Mouth</b>: Arabian Sea, east of Karachi — a large delta.")
+ h("The five Punjab rivers (west → east)")
+ table(["River (old name)", "Source", "Length (approx.)", "Course and key facts", "Projects"],
  ["<b>Jhelum</b> (Vitasta)", "Spring at <b>Verinag</b>, foot of the <b>Pir Panjal</b>, south-east Kashmir valley", "≈ 725 km", "Flows through <b>Srinagar</b> and <b>Wular lake</b>; leaves India through a deep gorge; joins the Chenab near <b>Jhang</b> (Pakistan). <b>Kishanganga (Neelum)</b> is its tributary", "Uri (Baramulla), Kishanganga (330 MW, Bandipora), Tulbul navigation project at Wular"],
  ["<b>Chenab</b> (Asikni)", "<b>Chandra + Bhaga</b> meet at <b>Tandi</b> near Keylong (Lahaul, HP) — so it is also called <b>Chandrabhaga</b>", "≈ 1,180 km in India before Pakistan", "<b>Largest tributary of the Indus</b> (by volume). Flows through Kishtwar, Doda, Ramban, Reasi, Akhnoor", "Salal, Baglihar, Dul Hasti, Pakal Dul, Ratle, Kiru; <b>Chenab rail bridge</b> (Reasi) — world's highest railway arch bridge, opened June 2025"],
  ["<b>Ravi</b> (Parushni / Iravati)", "<b>Kullu hills</b>, west of the <b>Rohtang pass</b> (HP)", "≈ 720 km", "Flows through the <b>Chamba valley</b> between the Pir Panjal and Dhauladhar; forms part of the India–Pakistan border; joins the Chenab near Sarai Sidhu. <b>Lahore</b> is on the Ravi", "Ranjit Sagar (Thein) dam, Shahpurkandi dam (Pathankot), Madhopur headworks (Upper Bari Doab canal)"],
  ["<b>Beas</b> (Vipasa)", "<b>Beas Kund</b> near the <b>Rohtang pass</b>, about 4,000 m", "≈ 460–470 km", "Flows through the <b>Kullu valley</b> (Manali, Kullu, Mandi); gorges at Kati and Largi in the Dhauladhar; <b>flows entirely in India</b>; meets the Sutlej at <b>Harike</b> (Punjab)", "<b>Pong dam</b> (Maharana Pratap Sagar, Kangra); Pandoh dam (Mandi) — sends Beas water to the Sutlej"],
  ["<b>Sutlej</b> (Shatudri)", "<b>Rakas Tal</b> near Mansarovar, Tibet (≈ 4,555 m); called <b>Langchen Khambab</b> in Tibet", "≈ 1,450 km total; ≈ 1,050 km in India", "Flows ≈ 400 km parallel to the Indus in Tibet; enters India at <b>Shipki La</b> (HP); <b>antecedent</b>; comes out of the hills at <b>Ropar (Rupnagar)</b>; joins the Chenab in Pakistan to form the Panjnad", "<b>Bhakra Nangal</b>, Nathpa Jhakri (1,500 MW), Kol dam, Karcham Wangtoo; Harike barrage → <b>Indira Gandhi canal</b>; Sirhind canal (Ropar)"])
+ key("Order <b>west → east</b>: <b>J</b>helum – <b>C</b>henab – <b>R</b>avi – <b>B</b>eas – <b>S</b>utlej. Memory line: '<b>J</b>ust <b>C</b>all <b>R</b>avi <b>B</b>efore <b>S</b>unset'.")
+ key("Old (Rigvedic) names: Sindhu = Indus, <b>Vitasta</b> = Jhelum, <b>Asikni</b> = Chenab, <b>Parushni / Iravati</b> = Ravi, <b>Vipasa</b> = Beas, <b>Shatudri</b> = Sutlej. These come up in history and geography papers alike.")
+ h("The Punjab doabs")
+ p("A <b>doab</b> ('two waters') is the strip of land between two rivers. Punjab's doabs are fertile, canal-irrigated wheat-and-rice land.")
+ table(["Doab", "Between", "Memory hook"],
  ["<b>Bist doab</b> (Bist-Jalandhar)", "<b>B</b>eas and <b>S</b>utlej", "B + S"],
  ["<b>Bari doab</b>", "<b>B</b>eas and <b>R</b>avi", "Ba + Ri"],
  ["<b>Rechna doab</b>", "<b>R</b>avi and <b>Ch</b>enab", "Re + Chna"],
  ["<b>Chaj doab</b>", "<b>Ch</b>enab and <b>J</b>helum", "Ch + J"],
  ["<b>Sind Sagar doab</b>", "Jhelum/Chenab and the <b>Indus</b>", "Largest; in Pakistan"])
+ trap("The <b>Chenab</b> is the <b>largest</b> tributary of the Indus (most water). The <b>Sutlej</b> is the <b>longest</b> of the five. The <b>Beas</b> is the only one that flows <b>entirely within India</b>. The <b>Sutlej and the Indus</b> both rise in <b>Tibet</b>; the Jhelum, Chenab, Ravi and Beas rise in India.")
+ trap("The Beas joins the Sutlej at <b>Harike</b> — inside India. So India's three 'eastern rivers' (Ravi, Beas, Sutlej) enter Pakistan as only two streams: the Ravi and the Sutlej.")
+ h("Indus Waters Treaty, 1960")
+ table(["Point", "Detail"],
  ["Signed", "<b>19 September 1960</b>, at <b>Karachi</b>"],
  ["By", "PM <b>Jawaharlal Nehru</b> and President <b>Ayub Khan</b> (Pakistan); the <b>World Bank</b> helped negotiate and also signed"],
  ["Eastern rivers", "<b>Ravi, Beas, Sutlej</b> → given to <b>India</b> for unrestricted use (about 33 million acre-feet a year)"],
  ["Western rivers", "<b>Indus, Jhelum, Chenab</b> → mainly to <b>Pakistan</b> (about 135 MAF). India may use them for drinking, limited irrigation and <b>run-of-the-river</b> hydro power (plants that do not store much water)"],
  ["The split", "India gets roughly <b>20%</b> of the system's water, Pakistan roughly <b>80%</b>"],
  ["Machinery", "<b>Permanent Indus Commission</b> (one commissioner from each side). Disputes go to a Neutral Expert or a Court of Arbitration"],
  ["Recent disputes", "Pakistan objected to India's <b>Kishanganga</b> (Jhelum basin) and <b>Ratle</b> (Chenab) projects. India asked to modify the treaty (2023, 2024)"],
  ["Status <i>(as of Nov 2026)</i>", "India put the treaty <b>'in abeyance'</b> (on hold) on <b>23 April 2025</b>, a day after the <b>Pahalgam</b> terror attack, and says it stays on hold until Pakistan stops supporting cross-border terrorism. A Court of Arbitration at The Hague ruled (Aug 2026) that the treaty is still in force; India does not recognise that court and rejected the ruling"])
+ note("Projects that let India use its full share of the eastern rivers: <b>Bhakra</b> (Sutlej), <b>Pong</b> (Beas), <b>Ranjit Sagar</b> and the <b>Shahpurkandi</b> dam (Ravi, completed 2024 — stops Ravi water that used to flow unused into Pakistan), and the <b>Indira Gandhi canal</b>.")
+ trap("Treaty rivers: <b>E</b>astern = <b>RBS</b> to India; <b>W</b>estern = <b>IJC</b> to Pakistan. Don't flip them — the Indus itself and the <b>Chenab</b> (where India's biggest Kashmir hydro projects are) are <b>western</b> rivers.")
+ key("Indus: Bokhar Chu / Kailash, Tibet; ≈ 2,880 km; Ladakh; joins Arabian Sea near Karachi. <b>Chenab</b> = largest tributary (Chandra + Bhaga at Tandi). <b>Jhelum</b> from Verinag, through Wular. <b>Beas</b> from Beas Kund, meets Sutlej at Harike. <b>Sutlej</b> from Rakas Tal, enters at Shipki La. Indus Waters Treaty <b>1960</b>, World Bank: Ravi-Beas-Sutlej to India, Indus-Jhelum-Chenab to Pakistan; India put it <b>in abeyance in April 2025</b>.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 3
S("ar-ganga", "The Ganga System", (
plain("The <b>Ganga</b> is India's most important river. It drains about a quarter of the country, feeds the most crowded farm belt on earth, and is India's <b>National River</b> (declared <b>4 November 2008</b>). Its basin — about <b>8.6 lakh sq km</b> in India alone — is the <b>largest river basin in India</b>.",
      "The Ganga is made by two head-streams, the <b>Bhagirathi</b> and the <b>Alaknanda</b>. Many rivers join it from the Himalayas on the north (left bank) and from the Peninsular plateau on the south (right bank).")
+ h("From source to sea")
+ ul("<b>Bhagirathi</b>: rises at the <b>Gangotri glacier</b> at <b>Gaumukh</b> (about 3,900 m), Uttarkashi district, Uttarakhand. Tehri dam is on it.",
     "<b>Alaknanda</b>: rises at the <b>Satopanth glacier</b> above <b>Badrinath</b>.",
     "They meet at <b>Devprayag</b>; from here the river is called the <b>Ganga</b>.",
     "Enters the plains at <b>Haridwar</b>. Flows past Kannauj, Kanpur, <b>Prayagraj</b> (Yamuna joins), Varanasi, Ghazipur, <b>Patna</b>, Bhagalpur.",
     "<b>Length</b>: about <b>2,525 km</b> — the <b>longest river in India</b>. NCERT shares it as Uttarakhand 110 km, <b>Uttar Pradesh 1,450 km</b> (longest stretch), Bihar 445 km, West Bengal 520 km. Most GK books say it flows through <b>five</b> states because it also touches <b>Jharkhand</b> (Sahibganj district) for a short stretch.",
     "Turns south near the <b>Rajmahal hills</b>. At <b>Farakka</b> (West Bengal) it splits: the <b>Bhagirathi–Hooghly</b> flows south to Kolkata; the main stream enters <b>Bangladesh as the Padma</b>.",
     "In Bangladesh the Padma joins the <b>Jamuna</b> (Brahmaputra) and then the <b>Meghna</b>; the joint river enters the Bay of Bengal as the Meghna.",
     "Together they build the <b>Ganga–Brahmaputra delta</b>, the <b>largest delta in the world</b>, whose seaward part is the <b>Sundarbans</b> mangrove forest.")
+ prayag_svg()
+ table(["Prayag (in order)", "River joining the Alaknanda", "District (Uttarakhand)"],
  ["1. <b>Vishnuprayag</b>", "<b>Dhauliganga</b>", "Chamoli (near Joshimath)"],
  ["2. <b>Nandprayag</b>", "<b>Nandakini</b>", "Chamoli"],
  ["3. <b>Karnaprayag</b>", "<b>Pindar</b> (from Pindari glacier)", "Chamoli"],
  ["4. <b>Rudraprayag</b>", "<b>Mandakini</b> (from Chorabari glacier near Kedarnath)", "Rudraprayag"],
  ["5. <b>Devprayag</b>", "<b>Bhagirathi</b> → river becomes the <b>Ganga</b>", "Tehri Garhwal"])
+ trap("All five prayags are on the <b>Alaknanda</b>, not the Bhagirathi. The Ganga begins at <b>Devprayag</b>, not at Gangotri and not at Haridwar (Haridwar is where it enters the plains). <b>Prayagraj</b> (Allahabad) is not one of the Panch Prayag — it is the Ganga–Yamuna confluence.")
+ h("Left-bank (northern) tributaries — mostly Himalayan")
+ table(["River", "Source", "Key facts", "Joins the Ganga at / near"],
  ["<b>Ramganga</b>", "Garhwal hills near <b>Gairsain</b>, Uttarakhand", "Flows through <b>Corbett</b> National Park (Kalagarh dam); Moradabad, Bareilly", "<b>Kannauj</b> (UP)"],
  ["<b>Gomti</b>", "<b>Fulhar Jheel</b>, <b>Pilibhit</b> (UP) — a <b>plains</b> river", "<b>Lucknow</b>, Sultanpur, <b>Jaunpur</b>; fed by rain and groundwater, not snow", "Near Varanasi (Kaithi)"],
  ["<b>Ghaghara</b>", "<b>Mapchachungo</b> glacier, Tibet; called <b>Karnali</b> in Nepal", "Gets the <b>Sarda</b> (Kali), Rapti (Gorakhpur) and Saryu; <b>Ayodhya</b> is on the <b>Saryu</b> stretch. <b>Largest tributary of the Ganga by volume</b>; second-longest after the Yamuna", "<b>Chhapra</b> (Bihar)"],
  ["<b>Sarda / Kali</b>", "<b>Milam glacier</b>, Nepal Himalaya (as Goriganga)", "Called <b>Kali / Mahakali</b> on the <b>India–Nepal border</b>; Tanakpur barrage; Pancheshwar project (Mahakali Treaty 1996)", "Joins the Ghaghara"],
  ["<b>Gandak</b>", "Nepal Himalaya between <b>Dhaulagiri and Everest</b> (Kali Gandaki + Trishuli)", "Enters India in <b>West Champaran</b> (Bihar); Valmikinagar barrage (Gandak agreement 1959)", "<b>Sonpur / Hajipur</b>, opposite Patna"],
  ["Burhi Gandak, Bagmati", "Nepal hills / Bihar", "Flood-prone rivers of north Bihar", "Ganga / Kosi"],
  ["<b>Kosi</b>", "Tibet, north of <b>Everest</b> (main stream <b>Arun</b>) + Nepal; called <b>Sapta Kosi</b> (seven streams)", "<b>Antecedent</b>; very heavy silt; has shifted its course about <b>120 km westward</b> in 200+ years; Kosi barrage at Bhimnagar (Nepal), India–Nepal Kosi agreement 1954; 2008 Kusaha breach flood. <b>'Sorrow of Bihar'</b>", "Near Kursela (Katihar, Bihar)"],
  ["<b>Mahananda</b>", "<b>Darjeeling</b> hills (WB)", "Flows past Siliguri; the <b>last left-bank tributary</b> of the Ganga", "Near the Bangladesh border (West Bengal / Bangladesh)"])
+ h("Right-bank (southern) tributaries — mostly from the Peninsular plateau")
+ table(["River", "Source", "Key facts", "Joins"],
  ["<b>Yamuna</b>", "<b>Yamunotri glacier</b>, western slope of <b>Banderpunch</b> range (Uttarakhand)", "<b>Longest tributary of the Ganga</b> (≈ 1,376 km). Delhi, Mathura, Agra", "Ganga at <b>Prayagraj</b> (Triveni Sangam)"],
  ["<b>Son</b>", "<b>Amarkantak</b> plateau (MP)", "Largest southern tributary; series of falls at the plateau edge; Bansagar dam (MP); <b>Rihand</b> tributary has the Rihand dam (Govind Ballabh Pant Sagar); Indrapuri barrage, Dehri-on-Sone (Bihar)", "Ganga near <b>Patna</b> (Arrah side)"],
  ["Tamsa (Tons of the south), Punpun", "Kaimur hills / Chotanagpur", "Small rivers", "Ganga"],
  ["<b>Damodar</b>", "<b>Chotanagpur</b> plateau (Palamu–Latehar, Jharkhand)", "Flows east through a <b>rift valley</b> rich in <b>coal</b>; main tributary <b>Barakar</b>; once '<b>Sorrow of Bengal</b>' for its floods, now tamed by the <b>Damodar Valley Corporation</b> (1948)", "Joins the <b>Hooghly</b> (not the main Ganga) south of Kolkata"])
+ h("The Yamuna and its tributaries")
+ table(["River", "Source", "Bank", "Key facts", "Joins the Yamuna"],
  ["<b>Tons</b>", "Banderpunch area (Uttarakhand)", "Right", "Largest Himalayan tributary of the Yamuna", "Near Kalsi (Dehradun)"],
  ["Hindan", "Upper Doab (Saharanpur)", "Left", "Ghaziabad; very polluted", "Near Noida"],
  ["<b>Chambal</b>", "<b>Janapav hills near Mhow</b>, Malwa plateau (MP)", "Right", "≈ 960 km (some sources ≈ 1,020); flows <b>north</b>; <b>ravines (badlands)</b>; dams: <b>Gandhi Sagar</b> (MP), <b>Rana Pratap Sagar</b> (Rawatbhata), <b>Jawahar Sagar</b>, Kota barrage (Rajasthan); <b>National Chambal Sanctuary</b> for <b>gharials</b> (MP–Rajasthan–UP). Tributaries: <b>Banas</b>, Kali Sindh, Parbati, <b>Shipra</b> (Ujjain)", "Near Etawah — <b>Pachnada</b>, where five rivers meet (Yamuna, Chambal, Sind, Kwari, Pahuj)"],
  ["Sind", "Malwa plateau (MP)", "Right", "Flows through Datia", "Near Pachnada"],
  ["<b>Betwa</b> (Vetravati)", "Vindhyas near <b>Bhopal</b> (Raisen)", "Right", "≈ 590 km; Vidisha, <b>Orchha</b>; Rajghat and <b>Matatila</b> dams", "<b>Hamirpur</b> (UP)"],
  ["<b>Ken</b>", "Kaimur–Vindhyan hills (Katni–Jabalpur, MP)", "Right", "≈ 427 km; flows through <b>Panna</b> National Park; Raneh falls; <b>Ken–Betwa link</b> (see [[ar-disputes]])", "Chilla, near <b>Banda</b> (UP)"])
+ trap("The <b>Chambal, Betwa, Ken and Sind</b> join the <b>Yamuna</b>, not the Ganga directly. The <b>Son</b> joins the Ganga directly. The <b>Damodar</b> joins the <b>Hooghly</b>. The <b>Gomti</b> is a left-bank tributary that rises in the <b>plains</b>, not in the Himalayas.")
+ h("Hooghly, Farakka and the Bangladesh link")
+ ul("<b>Hooghly (Bhagirathi–Hooghly)</b>: the <b>distributary</b> of the Ganga that flows past <b>Kolkata</b> and <b>Haldia</b> into the Bay of Bengal. Kolkata (Syama Prasad Mookerjee Port) is India's <b>only major river port</b>.",
     "<b>Farakka Barrage</b> (Murshidabad district, West Bengal, commissioned <b>1975</b>): a barrage (low dam with gates) across the Ganga. A feeder canal sends water into the Hooghly to <b>flush out silt</b> and keep Kolkata port navigable.",
     "<b>Ganga Water Treaty, 1996</b> (India–Bangladesh): shares the lean-season (1 January – 31 May) flow at Farakka. Signed by PM <b>H.D. Deve Gowda</b> and PM <b>Sheikh Hasina</b> for <b>30 years</b>. It expires on <b>12 December 2026</b>; renewal talks were under way but no new deal had been signed (as of Nov 2026).",
     "<b>National Waterway 1</b>: <b>Haldia – Prayagraj</b> on the Ganga–Bhagirathi–Hooghly, ≈ 1,620 km — the <b>longest national waterway</b>.",
     "<b>Gangetic river dolphin</b> (<i>susu</i>): India's <b>National Aquatic Animal</b> (2009). Protected in the <b>Vikramshila Gangetic Dolphin Sanctuary</b>, Bhagalpur (Bihar).")
+ trap("'Sorrow of Bihar' = <b>Kosi</b>. 'Sorrow of Bengal' = <b>Damodar</b>. Don't swap them. The Kosi is a <b>left-bank</b> Himalayan river; the Damodar is a <b>right-bank</b> plateau river.")
+ key("Ganga: Bhagirathi (Gangotri–Gaumukh) + Alaknanda (Satopanth) at <b>Devprayag</b>; ≈ <b>2,525 km</b>, longest in India; National River <b>2008</b>; largest basin. Panch Prayag order <b>V-N-K-R-D</b> (Dhauliganga, Nandakini, Pindar, Mandakini, Bhagirathi). <b>Yamuna</b> = longest tributary, joins at Prayagraj. <b>Ghaghara</b> = largest by volume. <b>Gomti</b> = plains-fed. <b>Kosi</b> = Sorrow of Bihar; <b>Damodar</b> = Sorrow of Bengal, DVC 1948. <b>Farakka</b> 1975; Ganga Water Treaty 1996 ends Dec 2026.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 4
S("ar-brahmaputra", "The Brahmaputra and the North-East Rivers", (
plain("The <b>Brahmaputra</b> rises in Tibet, flows east across Tibet for a long way, swings round the eastern end of the Himalayas, and then flows <b>west</b> through Assam before turning south into Bangladesh. It changes its name several times on the way — a favourite exam question.",
      "It carries <b>more water</b> than any other river in India and a huge load of silt, so in Assam it is <b>braided</b> (split into many channels) and floods almost every year.")
+ h("One river, many names")
+ table(["Where", "Name", "Remember"],
  ["Tibet", "<b>Tsangpo</b> / Yarlung Tsangpo ('the purifier')", "Rises at the <b>Chemayungdung glacier</b> of the Kailash range near Mansarovar; flows east about 1,200 km. Main right-bank tributary in Tibet: Rango Tsangpo"],
  ["The great bend", "—", "Cuts a very deep gorge round <b>Namcha Barwa</b> (7,755 m) — the Yarlung Tsangpo Grand Canyon, one of the deepest in the world"],
  ["Arunachal Pradesh", "<b>Siang</b> / <b>Dihang</b>", "Enters India <b>west of Sadiya</b>"],
  ["Assam", "<b>Brahmaputra</b>", "Gets this name after the <b>Dibang</b> and <b>Lohit</b> join near Sadiya; flows ≈ 750 km through the Assam valley"],
  ["Bangladesh", "<b>Jamuna</b>", "Enters Bangladesh near <b>Dhubri</b>; the <b>Teesta</b> joins it; it then meets the Padma (Ganga) and the Meghna"])
+ ul("<b>Length</b>: about <b>2,900 km</b> in all, of which roughly 900 km (often printed as 916 km) is in India. Sources vary.",
     "<b>States</b>: Arunachal Pradesh and Assam (its basin also covers Meghalaya, Nagaland, Sikkim and north Bengal).",
     "<b>National Waterway 2</b>: <b>Sadiya – Dhubri</b> (≈ 891 km) on the Brahmaputra.",
     "It is often called a 'male' river in Indian tradition ('son of Brahma') — most Indian rivers have female names.")
+ h("Tributaries")
+ table(["River", "Bank", "Source / where", "Key facts"],
  ["<b>Dibang</b> (Sikang)", "Left", "Dibang valley, Arunachal", "Head-stream; Dibang Multipurpose Project (2,880 MW) under construction"],
  ["<b>Lohit</b>", "Left", "Tibet (Zayul), enters Arunachal", "Parshuram Kund pilgrimage; <b>Dhola–Sadiya (Bhupen Hazarika) Setu</b>, 9.15 km (2017) — one of India's longest river bridges"],
  ["Burhi Dihing", "Left", "Patkai hills, Arunachal", "Oil region of Digboi / Dibrugarh"],
  ["Dhansiri (South)", "Left", "Nagaland (Laisang peak)", "Dimapur, Golaghat"],
  ["Kopili", "Left", "Meghalaya / Assam hills", "Kopili hydro project"],
  ["<b>Subansiri</b>", "Right", "Tibet; <b>antecedent</b>", "<b>Largest tributary</b> of the Brahmaputra; Subansiri Lower project (2,000 MW) on the Assam–Arunachal border"],
  ["<b>Kameng</b> (Jia Bhoreli)", "Right", "Tawang area, Arunachal", "Nameri National Park"],
  ["<b>Manas</b>", "Right", "Bhutan", "Flows through <b>Manas National Park</b> (UNESCO World Heritage)"],
  ["Sankosh", "Right", "Bhutan", "Assam–Bengal border area"],
  ["<b>Teesta</b>", "Right", "Glaciers of <b>north Sikkim</b> (Cholamu lake area)", "Lifeline of Sikkim; flows into north Bengal; joins the Brahmaputra (Jamuna) <b>in Bangladesh</b>. India–Bangladesh Teesta water-sharing deal is still not signed. Oct 2023 glacial lake outburst (South Lhonak lake) washed away the Teesta-III dam at Chungthang"])
+ trap("The <b>Dibang and Lohit</b> are <b>left-bank</b> tributaries (NCERT), even though they come from the north-east. The <b>Teesta</b> joins in <b>Bangladesh</b>, not in India. The largest tributary is the <b>Subansiri</b>.")
+ h("River islands")
+ table(["Island", "River", "Remember"],
  ["<b>Majuli</b>", "Brahmaputra (Assam)", "<b>Largest river island in the world</b> (Guinness, 2016); made India's <b>first island district</b> (2016); Vaishnavite <b>satras</b> (monasteries); shrinking from erosion"],
  ["<b>Umananda</b> (Peacock Island)", "Brahmaputra at <b>Guwahati</b>", "Often called the <b>smallest inhabited river island</b>"],
  ["Srirangam", "Kaveri / Kollidam (Tamil Nadu)", "Ranganathaswamy temple, Tiruchirappalli"],
  ["Srirangapatna, Shivanasamudra", "Kaveri (Karnataka)", "Tipu Sultan's capital; waterfall and old hydro plant"],
  ["Omkareshwar (Mandhata)", "Narmada (MP)", "Jyotirlinga temple on an 'Om'-shaped island"])
+ h("Other north-east rivers")
+ ul("<b>Barak</b>: rises in the <b>Manipur hills</b>; flows through Manipur, Mizoram and Assam (<b>Silchar</b>); enters Bangladesh as the <b>Surma</b> and <b>Kushiyara</b>, which join the <b>Meghna</b>. The Barak valley is the second big valley of Assam. Tipaimukh dam (Manipur) is proposed.",
     "<b>Kaladan</b>: rises in Myanmar's Chin hills, flows through Mizoram and back into Myanmar to the sea at Sittwe; the <b>Kaladan Multi-modal Transit Project</b> links Kolkata to Mizoram via Sittwe port.")
+ h("Dams upstream — a current issue")
+ p("China began building a giant hydro project on the lower Yarlung Tsangpo at <b>Medog (Motuo)</b>, Tibet, near the Arunachal border, in <b>July 2025</b> (planned ≈ 60,000 MW). India's answer is the proposed <b>Siang Upper Multipurpose Project</b> (≈ 11,000 MW, Upper Siang, Arunachal), which was still at the pre-feasibility stage (as of mid-2026). India and China have only data-sharing MoUs on the Brahmaputra, no water treaty.")
+ key("Brahmaputra: <b>Chemayungdung glacier</b> near Mansarovar; ≈ <b>2,900 km</b>; names <b>Tsangpo → Siang/Dihang → Brahmaputra → Jamuna</b>; bends round <b>Namcha Barwa</b>; enters India west of <b>Sadiya</b>, leaves near <b>Dhubri</b>. Left bank: <b>Dibang, Lohit</b>, Burhi Dihing, Dhansiri. Right bank: <b>Subansiri</b> (largest), Kameng, Manas, Sankosh, Teesta (joins in Bangladesh). <b>Majuli</b> = largest river island, first island district. NW-2 = Sadiya–Dhubri.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 5
S("ar-peninsular", "Peninsular Rivers: East-Flowing and West-Flowing", (
plain("Peninsular rivers are older than the Himalayan ones. Most rise in the <b>Western Ghats</b> and flow <b>east</b> across the Deccan into the <b>Bay of Bengal</b>, building fertile <b>deltas</b>. A few flow <b>west</b> into the <b>Arabian Sea</b>: two big ones (Narmada, Tapi) through rift valleys, and many short, fast streams down the steep western face of the Ghats.",
      "Order of size of the four great east-flowing rivers: <b>Godavari &gt; Krishna &gt; Mahanadi &gt; Kaveri</b>.")
+ note("Lengths in this part follow <b>NCERT Class 11</b> (India: Physical Environment), the source most exam books copy. NCERT Class 9 gives rounder figures (Godavari ≈ 1,500 km, Mahanadi ≈ 860 km, Kaveri ≈ 760 km), and state or Wikipedia figures differ again. In an exam, pick the option closest to these numbers.")
+ h("East-flowing rivers")
+ table(["River", "Origin", "Length", "States", "Mouth / delta", "Main tributaries", "Projects and facts"],
  ["<b>Mahanadi</b>", "Near <b>Sihawa</b>, Dhamtari (old Raipur) district, <b>Chhattisgarh</b>", "≈ 851 km", "Chhattisgarh, Odisha", "Bay of Bengal near False Point / Paradip; delta from <b>Cuttack</b>", "<b>Seonath</b> (longest), Hasdeo, Mand, <b>Ib</b>, Jonk, <b>Tel</b>", "<b>Hirakud dam</b> (Sambalpur); Satkosia gorge; once called 'sorrow of Odisha'; Mahanadi tribunal (Odisha vs Chhattisgarh)"],
  ["<b>Godavari</b>", "<b>Trimbakeshwar</b>, Nashik, <b>Maharashtra</b>", "≈ <b>1,465 km</b>", "Maharashtra, Telangana, Andhra Pradesh (basin also MP, Chhattisgarh, Odisha, Karnataka)", "Delta below <b>Rajahmundry</b> (splits into Gautami and Vasishta)", "Right/south: Pravara, <b>Manjira</b>, Maner. Left/north: Purna, <b>Pranhita</b> (= Penganga + Wardha + Wainganga), <b>Indravati</b>, <b>Sabari</b>", "<b>Longest Peninsular river</b>; <b>largest Peninsular basin</b> (≈ 3.13 lakh sq km); '<b>Dakshin Ganga</b>' / 'Vriddha Ganga'. Jayakwadi (Paithan), Sriram Sagar (Pochampad), <b>Kaleshwaram</b> lift (Telangana), <b>Polavaram</b> (AP, national project). Nashik Kumbh; Bhadrachalam"],
  ["<b>Krishna</b>", "Near <b>Mahabaleshwar</b>, Sahyadri, Maharashtra", "≈ <b>1,401 km</b>", "Maharashtra, Karnataka, Telangana, Andhra Pradesh", "Delta below <b>Vijayawada</b> (Prakasam barrage); sea near Hamsaladeevi", "<b>Koyna</b>, Panchganga, <b>Ghataprabha</b>, <b>Malaprabha</b>, <b>Bhima</b> (from Bhimashankar; Pandharpur), <b>Tungabhadra</b> (Tunga + Bhadra), <b>Musi</b> (Hyderabad)", "Second-largest east-flowing river. <b>Almatti</b> (Karnataka), <b>Srisailam</b>, <b>Nagarjuna Sagar</b> (Telangana–AP); Koyna dam (MH). Sangli, Vijayawada, Amaravati"],
  ["<b>Kaveri (Cauvery)</b>", "<b>Talakaveri</b>, <b>Brahmagiri</b> hills, <b>Kodagu (Coorg)</b>, Karnataka", "≈ 800 km", "Karnataka, Tamil Nadu (basin also Kerala, Puducherry)", "Delta in <b>Thanjavur</b> region; sea at Poompuhar; splits at Srirangam into Kaveri and <b>Kollidam (Coleroon)</b>", "Harangi, <b>Hemavati</b>, Shimsha, Arkavathi (left); <b>Kabini</b>, Suvarnavathi, <b>Bhavani</b>, Noyyal, <b>Amaravati</b> (right)", "Flows almost all year (both monsoons). <b>KRS</b> (Mandya), <b>Mettur</b> (Salem), <b>Grand Anicut (Kallanai)</b> by Karikala Chola; Shivanasamudra and Hogenakkal falls. Basin ≈ 56% TN, 41% Karnataka, 3% Kerala"],
  ["<b>Pennar (Penna)</b>", "<b>Nandi hills</b>, Chikkaballapur (old Kolar district), Karnataka", "≈ 597 km", "Karnataka, Andhra Pradesh", "Bay of Bengal near <b>Nellore</b>", "Jayamangali, Kunderu, Chitravathi, Papagni, Cheyyeru", "<b>Gandikota gorge</b> ('Grand Canyon of India', Kadapa); Somasila dam; flows through dry Rayalaseema"],
  ["<b>Subarnarekha</b>", "<b>Nagri</b> village near <b>Ranchi</b>, Jharkhand", "≈ 395 km (some books ≈ 470)", "Jharkhand, West Bengal, Odisha", "Bay of Bengal near Talsari (Balasore)", "<b>Kharkai</b> (joins at <b>Jamshedpur</b>), Raru, Kanchi", "Name means 'streak of gold' (gold specks in its sand); <b>Hundru falls</b>; Chandil dam. Rain-fed; drains three states"],
  ["<b>Brahmani</b>", "<b>South Koel + Sankh</b> meet at Vedvyas near <b>Rourkela</b> (Odisha)", "≈ 799 km", "Jharkhand, Chhattisgarh, Odisha", "Joint delta with the <b>Baitarani</b> at Dhamra", "South Koel, Sankh", "Rourkela steel plant; <b>Rengali dam</b>; Talcher coal; delta holds <b>Bhitarkanika</b> mangroves (saltwater crocodiles)"],
  ["<b>Vaigai</b>", "Varusanadu hills / Cardamom hills (Western Ghats), Theni, Tamil Nadu", "≈ 258 km", "Tamil Nadu", "Usually ends in the Ramanathapuram 'big tank' / Palk Bay — often does not reach the sea", "Suruliyar, Manjalar", "<b>Madurai</b>; Vaigai dam; receives <b>Periyar</b> water through the Mullaperiyar tunnel"])
+ key("<b>Amarkantak</b> (MP) gives the <b>Narmada</b> (west), the <b>Son</b> (north) and the Johila. The <b>Mahanadi</b> rises nearby at Sihawa (Chhattisgarh). <b>Trimbakeshwar</b> = Godavari; <b>Mahabaleshwar</b> = Krishna; <b>Talakaveri</b> = Kaveri; <b>Multai</b> = Tapi.")
+ h("West-flowing rivers")
+ table(["River", "Origin", "Length", "States", "Mouth", "Main tributaries", "Projects and facts"],
  ["<b>Narmada</b> (Rewa)", "<b>Amarkantak</b> plateau, Anuppur, MP (≈ 1,057 m)", "≈ <b>1,312 km</b>", "<b>MP</b> (most of it), Maharashtra (border stretch), <b>Gujarat</b>", "<b>Gulf of Khambhat</b>, south of <b>Bharuch</b>, through a ≈ 34 km wide <b>estuary</b>", "<b>Tawa</b> (largest), Hiran, Banjar, Burhner, Kolar, Orsang", "<b>Largest west-flowing river</b> of the Peninsula; flows in a <b>rift valley</b> between the <b>Vindhyas (north)</b> and <b>Satpuras (south)</b>; <b>Marble Rocks</b> and <b>Dhuandhar falls</b> at Bhedaghat (Jabalpur); Kapildhara falls. Dams: <b>Sardar Sarovar</b> (Gujarat), <b>Indira Sagar</b>, Omkareshwar, Bargi, Maheshwar (MP). Narmada Bachao Andolan. 'Lifeline of MP / Gujarat'"],
  ["<b>Tapi (Tapti)</b>", "<b>Multai</b>, <b>Betul</b> district, Satpura range, MP", "≈ <b>724 km</b>", "MP, <b>Maharashtra</b> (≈ 79% of basin), Gujarat", "Arabian Sea / Gulf of Khambhat near <b>Surat</b> (estuary)", "<b>Purna</b>, Girna, Panjhara, Bori, Waghur", "Second-largest west-flowing river; rift valley <b>south of the Satpuras</b>, parallel to the Narmada. <b>Ukai</b> dam, <b>Kakrapar</b> weir (and atomic plant) in Gujarat; Hathnur (MH). Burhanpur, Bhusawal, Surat"],
  ["<b>Mahi</b>", "Vindhya range, <b>Dhar</b> district, MP", "≈ 583 km", "MP, Rajasthan, Gujarat", "Gulf of Khambhat", "Som, Anas, Panam", "Makes a U-turn and so <b>crosses the Tropic of Cancer twice</b>. <b>Mahi Bajaj Sagar</b> (Banswara, Rajasthan), Kadana (Gujarat)"],
  ["<b>Sabarmati</b>", "<b>Aravalli</b> hills, Udaipur district, Rajasthan", "≈ 371 km", "Rajasthan, Gujarat", "Gulf of Khambhat", "Wakal, Sei, Hathmati, <b>Watrak</b>", "<b>Ahmedabad</b> and <b>Gandhinagar</b>; Sabarmati Ashram; Dharoi dam; riverfront"],
  ["<b>Luni</b>", "Near <b>Pushkar / Ajmer</b> (Aravallis), Rajasthan", "≈ 495 km", "Rajasthan, Gujarat", "<b>No sea</b> — ends in the marshes of the <b>Rann of Kachchh</b> (inland drainage)", "<b>Jawai</b>, Sukri, Bandi, Jojri", "Largest river of west Rajasthan; seasonal; water turns <b>salty after Balotra</b> — called 'Lavanavari' (salt river)"],
  ["Mandovi (Mahadayi), Zuari", "Western Ghats (Karnataka)", "short", "Karnataka, Goa", "Arabian Sea at Panaji / Mormugao (estuaries)", "—", "Goa's lifelines; <b>Dudhsagar</b> falls on the Mandovi; Mahadayi tribunal"],
  ["<b>Sharavati</b>", "Ambutirtha, <b>Shivamogga</b>, Karnataka", "≈ 128 km", "Karnataka", "Arabian Sea at Honnavar", "—", "<b>Jog falls</b>; Linganamakki dam (hydro power)"],
  ["<b>Periyar</b>", "Sivagiri hills (Western Ghats), Kerala", "≈ <b>244 km</b>", "Kerala", "Arabian Sea / Vembanad backwaters near Kochi", "Mullayar, Cheruthoni", "<b>Longest river of Kerala</b>, 'lifeline of Kerala'; <b>Idukki</b> arch dam; <b>Mullaperiyar</b> dam (1895) diverts water east to Tamil Nadu"],
  ["Bharathapuzha (Nila)", "Anamalai hills, Tamil Nadu", "≈ 209 km", "TN, Kerala", "Arabian Sea at Ponnani", "—", "Longest river of Kerala after the Periyar; largest basin in Kerala"],
  ["Pamba", "Western Ghats, Kerala", "≈ 176 km", "Kerala", "Vembanad lake", "—", "<b>Sabarimala</b>; 'Dakshina Bhagirathi'; snake-boat races"])
+ trap("NCERT calls the <b>Periyar</b> the '<b>second largest</b>' river of Kerala — it means by <b>catchment area</b> (the Bharathapuzha's basin is slightly bigger). By <b>length</b> the Periyar is the <b>longest</b> river of Kerala. Kerala has <b>44</b> rivers: 41 flow west, only <b>3 flow east</b> (Kabini, Bhavani, Pambar).")
+ trap("The <b>Tapi</b> is south of the Satpuras; the <b>Narmada</b> is between the Vindhyas and the Satpuras. Both end in the <b>Gulf of Khambhat</b> region with <b>estuaries</b>, not deltas. The <b>Mahi</b> (not the Narmada) crosses the Tropic of Cancer twice.")
+ h("Why the two coasts end so differently: delta vs estuary")
+ table(["", "Delta", "Estuary"],
  ["What it is", "A triangle of new land made of silt dropped at the river's mouth (named after the Greek letter Δ)", "A funnel-shaped, open mouth where river water mixes with sea tides"],
  ["Needs", "Lots of silt; gentle slope; shallow, calm sea with weak tides", "Strong tides that carry the silt away; little silt; often hard-rock or rift-valley beds"],
  ["Coast", "<b>East coast</b> (Bay of Bengal)", "<b>West coast</b> (Arabian Sea)"],
  ["Examples", "<b>Ganga–Brahmaputra</b> (Sundarbans, world's largest), <b>Mahanadi</b> (Cuttack–Puri), <b>Brahmani–Baitarani</b> (Bhitarkanika), <b>Godavari and Krishna</b> (the 'KG delta' — oil and gas, rice), <b>Kaveri</b> (Thanjavur)", "<b>Narmada</b>, <b>Tapi</b>, Mahi, Sabarmati, Mandovi–Zuari, Periyar; the <b>Hooghly</b> mouth is also estuarine"],
  ["Farm value", "Very fertile — 'rice bowls' (Thanjavur = rice bowl of Tamil Nadu; Krishna–Godavari delta)", "Good harbours (Surat, Bharuch, Mormugao) but little new farm land"])
+ key("East-flowing by length: <b>Godavari 1,465 &gt; Krishna 1,401 &gt; Mahanadi 851 &gt; Kaveri 800</b>. West-flowing: <b>Narmada 1,312 &gt; Tapi 724</b>. Narmada and Tapi: <b>rift valleys, estuaries</b>, Gulf of Khambhat. Godavari = <b>Dakshin Ganga</b>, largest Peninsular basin. Kaveri = flows all year (both monsoons). <b>Mahi crosses the Tropic of Cancer twice</b>. <b>Luni</b> ends in the Rann of Kachchh. <b>Periyar</b> = longest river of Kerala.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 6
S("ar-master", "Master River Table, Superlatives and Classic Confusions", (
plain("One table to revise everything. Lengths are approximate and follow NCERT where NCERT gives a figure; other books may differ by a few per cent. 'Ends in' tells you where the river finally goes.")
+ table(["River", "Origin", "Length (km)", "Ends in", "States (main)", "Key tributaries", "Dams / projects"],
  ["<b>Indus</b>", "Bokhar Chu, Kailash range, Tibet", "2,880 (1,114 in India)", "Arabian Sea (Pakistan)", "Ladakh", "Jhelum, Chenab, Ravi, Beas, Sutlej; Shyok, Zaskar, Kabul", "—"],
  ["<b>Jhelum</b>", "Verinag, Pir Panjal", "≈ 725", "Chenab (Pakistan)", "J&amp;K", "Kishanganga, Lidder", "Uri, Kishanganga, Tulbul"],
  ["<b>Chenab</b>", "Chandra + Bhaga at Tandi (HP)", "≈ 1,180 in India", "Sutlej → Panjnad → Indus", "HP, J&amp;K", "Marusudar", "Salal, Baglihar, Dul Hasti, Ratle"],
  ["<b>Ravi</b>", "Kullu hills near Rohtang", "≈ 720", "Chenab (Pakistan)", "HP, J&amp;K, Punjab", "Ujh", "Ranjit Sagar (Thein), Shahpurkandi"],
  ["<b>Beas</b>", "Beas Kund, Rohtang", "≈ 460", "Sutlej at Harike", "HP, Punjab", "Parbati (HP)", "Pong, Pandoh"],
  ["<b>Sutlej</b>", "Rakas Tal, Tibet", "≈ 1,450", "Chenab → Indus (Pakistan)", "HP, Punjab", "Spiti, Beas", "Bhakra Nangal, Nathpa Jhakri, Harike"],
  ["<b>Ganga</b>", "Gangotri (Gaumukh) + Satopanth; Devprayag", "≈ 2,525", "Bay of Bengal (as Padma/Meghna)", "Uttarakhand, UP, Bihar, Jharkhand, WB", "Yamuna, Son, Ramganga, Gomti, Ghaghara, Gandak, Kosi, Mahananda", "Tehri (Bhagirathi), Farakka"],
  ["<b>Yamuna</b>", "Yamunotri, Banderpunch", "≈ 1,376", "Ganga at Prayagraj", "Uttarakhand, HP, Haryana, Delhi, UP", "Tons, Hindan, Chambal, Sind, Betwa, Ken", "Hathnikund, Okhla barrages"],
  ["<b>Chambal</b>", "Janapav hills, Mhow (MP)", "≈ 960", "Yamuna (near Etawah)", "MP, Rajasthan, UP", "Banas, Kali Sindh, Parbati, Shipra", "Gandhi Sagar, Rana Pratap Sagar, Jawahar Sagar, Kota"],
  ["<b>Son</b>", "Amarkantak (MP)", "≈ 784", "Ganga near Patna", "MP, UP, Jharkhand, Bihar", "Rihand, North Koel", "Bansagar, Rihand (GB Pant Sagar)"],
  ["<b>Ghaghara</b>", "Mapchachungo glacier, Tibet", "≈ 1,080", "Ganga at Chhapra", "UP, Bihar", "Sarda, Rapti", "—"],
  ["<b>Gandak</b>", "Nepal Himalaya", "≈ 630", "Ganga at Sonpur", "Bihar, UP", "Kali Gandaki, Trishuli", "Valmikinagar barrage"],
  ["<b>Kosi</b>", "Tibet / Nepal (Arun)", "≈ 720", "Ganga near Kursela", "Bihar", "Arun, Sun Kosi, Tamur", "Kosi barrage (Nepal)"],
  ["<b>Damodar</b>", "Chotanagpur (Palamu)", "≈ 592", "Hooghly", "Jharkhand, WB", "Barakar, Konar", "DVC: Tilaiya, Konar, Maithon, Panchet"],
  ["<b>Brahmaputra</b>", "Chemayungdung glacier, Tibet", "≈ 2,900 (≈ 916 in India)", "Bay of Bengal (as Jamuna/Meghna)", "Arunachal, Assam", "Subansiri, Kameng, Manas, Teesta; Dibang, Lohit, Dhansiri", "Subansiri Lower, Dibang (u/c)"],
  ["<b>Mahanadi</b>", "Sihawa, Chhattisgarh", "≈ 851", "Bay of Bengal", "Chhattisgarh, Odisha", "Seonath, Hasdeo, Ib, Tel", "Hirakud"],
  ["<b>Godavari</b>", "Trimbakeshwar, Nashik", "≈ 1,465", "Bay of Bengal", "MH, Telangana, AP", "Manjira, Pranhita, Indravati, Sabari", "Jayakwadi, Sriram Sagar, Kaleshwaram, Polavaram"],
  ["<b>Krishna</b>", "Mahabaleshwar", "≈ 1,401", "Bay of Bengal", "MH, Karnataka, Telangana, AP", "Koyna, Bhima, Tungabhadra, Ghataprabha, Malaprabha, Musi", "Almatti, Srisailam, Nagarjuna Sagar, Koyna"],
  ["<b>Kaveri</b>", "Talakaveri, Brahmagiri (Kodagu)", "≈ 800", "Bay of Bengal", "Karnataka, Tamil Nadu", "Hemavati, Kabini, Bhavani, Amaravati", "KRS, Mettur, Grand Anicut"],
  ["<b>Pennar</b>", "Nandi hills, Karnataka", "≈ 597", "Bay of Bengal (Nellore)", "Karnataka, AP", "Chitravathi, Papagni", "Somasila"],
  ["<b>Subarnarekha</b>", "Nagri, near Ranchi", "≈ 395", "Bay of Bengal", "Jharkhand, WB, Odisha", "Kharkai", "Chandil"],
  ["<b>Brahmani</b>", "South Koel + Sankh (Rourkela)", "≈ 799", "Bay of Bengal (Dhamra)", "Jharkhand, Odisha", "South Koel, Sankh", "Rengali"],
  ["<b>Narmada</b>", "Amarkantak (MP)", "≈ 1,312", "Arabian Sea (Gulf of Khambhat), estuary", "MP, MH, Gujarat", "Tawa, Hiran, Banjar", "Sardar Sarovar, Indira Sagar, Omkareshwar, Bargi"],
  ["<b>Tapi</b>", "Multai, Betul (MP)", "≈ 724", "Arabian Sea near Surat, estuary", "MP, MH, Gujarat", "Purna, Girna", "Ukai, Kakrapar"],
  ["<b>Mahi</b>", "Vindhyas, Dhar (MP)", "≈ 583", "Gulf of Khambhat", "MP, Rajasthan, Gujarat", "Som, Anas", "Mahi Bajaj Sagar, Kadana"],
  ["<b>Sabarmati</b>", "Aravallis, Udaipur (Raj.)", "≈ 371", "Gulf of Khambhat", "Rajasthan, Gujarat", "Watrak, Hathmati", "Dharoi"],
  ["<b>Luni</b>", "Near Pushkar / Ajmer", "≈ 495", "Rann of Kachchh (inland)", "Rajasthan, Gujarat", "Jawai, Sukri", "—"],
  ["<b>Periyar</b>", "Sivagiri hills, Kerala", "≈ 244", "Arabian Sea (Kochi)", "Kerala", "Mullayar", "Idukki, Mullaperiyar"])
+ h("Superlatives ('longest / largest / first')")
+ table(["Question", "Answer", "Note"],
  ["Longest river of India", "<b>Ganga</b> (≈ 2,525 km)", "The Indus and Brahmaputra are longer in total, but most of their course is outside India"],
  ["Largest river basin in India", "<b>Ganga</b>", "≈ 26% of India's area"],
  ["River carrying the most water", "<b>Brahmaputra</b>", "Highest discharge in India"],
  ["Longest Peninsular river / largest Peninsular basin", "<b>Godavari</b>", "'Dakshin Ganga'"],
  ["Second-longest Peninsular river", "<b>Krishna</b>", ""],
  ["Largest west-flowing river", "<b>Narmada</b>", "Second: Tapi"],
  ["Longest tributary in India / of the Ganga", "<b>Yamuna</b>", ""],
  ["Largest tributary of the Ganga by volume", "<b>Ghaghara</b>", "Largest southern tributary: <b>Son</b>"],
  ["Largest tributary of the Indus", "<b>Chenab</b>", "Longest of the five Punjab rivers: Sutlej"],
  ["Largest tributary of the Brahmaputra", "<b>Subansiri</b>", ""],
  ["Longest river of Kerala", "<b>Periyar</b>", ""],
  ["Longest river flowing entirely within Rajasthan", "<b>Banas</b> (Chambal tributary)", "Longest river <i>in</i> Rajasthan: Chambal"],
  ["Largest river island", "<b>Majuli</b> (Brahmaputra)", "First island district (2016)"],
  ["Largest delta", "<b>Ganga–Brahmaputra (Sundarbans)</b>", "World's largest"],
  ["Largest freshwater lake", "<b>Wular</b> (Jhelum)", "See [[ar-lakes]]"],
  ["Highest dam", "<b>Tehri</b> (Bhagirathi), ≈ 260 m", "Highest <i>concrete gravity</i> dam: Bhakra (≈ 226 m)"],
  ["Longest dam", "<b>Hirakud</b> (Mahanadi)", "≈ 4.8 km main dam; ≈ 25.8 km with dykes"],
  ["Largest reservoir by storage", "<b>Indira Sagar</b> (Narmada, MP)", "GK books call <b>Govind Ballabh Pant Sagar</b> (Rihand) the largest man-made lake — see the trap below"],
  ["Oldest working dam / weir", "<b>Grand Anicut (Kallanai)</b>, Kaveri", "Built by <b>Karikala Chola</b> (about 2nd century CE)"],
  ["First multipurpose river valley project of independent India", "<b>Damodar Valley Corporation</b> (1948)", "Modelled on the Tennessee Valley Authority (USA)"],
  ["Longest canal", "<b>Indira Gandhi canal</b> (≈ 649 km)", "From Harike barrage into Rajasthan"],
  ["First river-linking project under the NPP", "<b>Ken–Betwa</b>", "See [[ar-disputes]]"],
  ["Longest national waterway", "<b>NW-1</b> (Haldia–Prayagraj, Ganga)", ""],
  ["National River / National Aquatic Animal", "<b>Ganga</b> (2008) / <b>Gangetic dolphin</b> (2009)", ""])
+ h("Nicknames")
+ table(["Nickname", "River"],
  ["Sorrow of Bihar", "<b>Kosi</b>"], ["Sorrow of Bengal", "<b>Damodar</b>"],
  ["Sorrow of Odisha (old)", "Mahanadi"], ["Sorrow of Assam (sometimes)", "Brahmaputra"],
  ["Dakshin Ganga / Vriddha Ganga", "<b>Godavari</b> (some books also call the Kaveri 'Dakshin Ganga')"],
  ["Lifeline of Madhya Pradesh / Gujarat", "Narmada"], ["Lifeline of Kerala", "Periyar"],
  ["Streak of gold", "Subarnarekha"], ["Salt river (Lavanavari)", "Luni"],
  ["Red river (Lohit = red)", "Brahmaputra / Lohit"], ["Dakshina Bhagirathi", "Pamba"])
+ h("Classic confusions")
+ ul("<b>Son vs Sone vs Sonbhadra</b>: same river (Son); rises at Amarkantak but flows <b>north</b> to the Ganga, opposite to the Narmada.",
     "<b>Two Saraswatis, two Sabarmatis</b>: NCERT says the Luni starts near Pushkar as two streams named Saraswati and Sabarmati — not the Gujarat Sabarmati.",
     "<b>Ghaggar</b> is identified by many with the lost Vedic <b>Saraswati</b>; it is a seasonal river that dies in the Thar. It is <b>not</b> a Ganga tributary.",
     "<b>Tons</b>: there are two — a Himalayan Tons (tributary of the Yamuna) and a southern Tons/Tamsa (tributary of the Ganga).",
     "<b>Mahananda vs Mahanadi</b>: Mahananda = Ganga tributary from Darjeeling; Mahanadi = Peninsular river of Chhattisgarh–Odisha.",
     "<b>Jamuna vs Yamuna</b>: Jamuna = Brahmaputra in Bangladesh; Yamuna = Ganga tributary in India.",
     "<b>Indravati</b> is a tributary of the <b>Godavari</b> (Chitrakote falls), not the Mahanadi.",
     "<b>Bhima, Tungabhadra, Koyna, Musi</b> → Krishna. <b>Manjira, Wardha, Wainganga, Penganga, Indravati</b> → Godavari. <b>Kabini, Bhavani, Hemavati, Amaravati</b> → Kaveri. <b>Tawa</b> → Narmada. <b>Purna</b> → Tapi (another Purna joins the Godavari).")
+ key("Longest = <b>Ganga</b>; most water = <b>Brahmaputra</b>; longest Peninsular = <b>Godavari</b>; largest west-flowing = <b>Narmada</b>; longest tributary = <b>Yamuna</b>; largest Indus tributary = <b>Chenab</b>; highest dam = <b>Tehri</b>; longest dam = <b>Hirakud</b>; first multipurpose project = <b>DVC</b>; first river link = <b>Ken–Betwa</b>.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 7
S("ar-dams", "Dams, Barrages, Canals and Multipurpose Projects", (
plain("A <b>dam</b> is a tall wall that stores water in a reservoir. A <b>barrage</b> is a low wall with many gates that raises the water level just enough to send it into canals. A <b>multipurpose project</b> uses one dam for several jobs at once: irrigation, hydro power, flood control, drinking water, fishing and tourism.",
      "Nehru called the big dams the '<b>temples of modern India</b>' (said of Bhakra Nangal). Exams ask 'which dam is on which river in which state' more than anything else in this topic.",
      analogy="A dam is like a water tank on the roof; a barrage is like a speed-breaker on the road that slows the water so it can be turned into a side lane (the canal).")
+ h("Himalayan and northern projects")
+ table(["Project", "River", "State", "Remember"],
  ["<b>Bhakra Nangal</b>", "<b>Sutlej</b>", "Bhakra dam: <b>Himachal (Bilaspur)</b>; Nangal dam: <b>Punjab</b>", "≈ 226 m concrete gravity dam; reservoir <b>Gobind Sagar</b>; serves Punjab, Haryana, Rajasthan, HP; run by the Bhakra Beas Management Board"],
  ["<b>Pong</b>", "<b>Beas</b>", "Himachal (Kangra)", "Reservoir <b>Maharana Pratap Sagar</b> — a Ramsar wetland"],
  ["Ranjit Sagar (Thein)", "<b>Ravi</b>", "Punjab / J&amp;K border", "Pathankot area"],
  ["Salal, Baglihar, Dul Hasti, Ratle", "<b>Chenab</b>", "J&amp;K", "Run-of-river projects; Ratle under construction"],
  ["Uri, Kishanganga", "Jhelum, Kishanganga", "J&amp;K", "Kishanganga diverts water to the Jhelum basin (Wular)"],
  ["<b>Tehri</b>", "<b>Bhagirathi</b>", "<b>Uttarakhand</b>", "<b>Highest dam in India</b> (≈ 260 m, earth-and-rock fill); Sunderlal Bahuguna led protests; with the Koteshwar dam downstream"],
  ["<b>Rihand</b>", "Rihand (Son tributary)", "<b>Uttar Pradesh</b> (Sonbhadra)", "Reservoir <b>Govind Ballabh Pant Sagar</b>"],
  ["Bansagar", "<b>Son</b>", "Madhya Pradesh", "Joint project of MP, UP and Bihar"],
  ["<b>Gandhi Sagar</b>", "<b>Chambal</b>", "MP (Mandsaur)", "First of the Chambal valley dams (joint MP–Rajasthan project)"],
  ["Rana Pratap Sagar, Jawahar Sagar, Kota barrage", "Chambal", "Rajasthan", "Rawatbhata atomic plant is near Rana Pratap Sagar"],
  ["Matatila, Rajghat", "<b>Betwa</b>", "UP / MP border", "Bundelkhand"],
  ["<b>Damodar Valley Corporation</b>", "<b>Damodar</b> and Barakar", "<b>Jharkhand, West Bengal</b>", "1948; first multipurpose project; dams <b>Tilaiya</b> and <b>Maithon</b> (Barakar), <b>Konar</b> (Konar), <b>Panchet</b> (Damodar); Durgapur barrage"],
  ["<b>Farakka barrage</b>", "<b>Ganga</b>", "West Bengal (Murshidabad)", "1975; feeds the Hooghly; Ganga treaty with Bangladesh"],
  ["Subansiri Lower", "Subansiri", "Assam–Arunachal", "2,000 MW; NHPC"],
  ["Dibang", "Dibang", "Arunachal", "2,880 MW; under construction — set to be India's largest hydro project"])
+ h("Peninsular projects")
+ table(["Project", "River", "State", "Remember"],
  ["<b>Hirakud</b>", "<b>Mahanadi</b>", "<b>Odisha</b> (Sambalpur)", "Opened <b>1957</b>; <b>longest dam in India</b>; earthen dam with long dykes; Hirakud reservoir is a Ramsar site"],
  ["Rengali", "Brahmani", "Odisha (Angul)", "Flood control of the Brahmani–Baitarani delta"],
  ["Jayakwadi", "<b>Godavari</b>", "Maharashtra (Paithan)", "Reservoir Nath Sagar"],
  ["Sriram Sagar (Pochampad)", "Godavari", "Telangana (Nizamabad)", ""],
  ["<b>Kaleshwaram</b>", "Godavari", "Telangana", "Huge multi-stage <b>lift irrigation</b> scheme (lifts water uphill with pumps); Medigadda barrage damaged in 2023"],
  ["<b>Polavaram</b>", "Godavari", "Andhra Pradesh", "Declared a <b>national project</b> under the AP Reorganisation Act 2014"],
  ["<b>Koyna</b>", "Koyna (Krishna)", "Maharashtra (Satara)", "Large hydro station; 1967 Koynanagar earthquake"],
  ["<b>Almatti</b> (Lal Bahadur Shastri)", "<b>Krishna</b>", "Karnataka", "Upper Krishna Project"],
  ["<b>Srisailam</b>", "Krishna", "Andhra Pradesh–Telangana", "Deep gorge in the Nallamala hills"],
  ["<b>Nagarjuna Sagar</b>", "<b>Krishna</b>", "<b>Telangana–Andhra Pradesh</b> (Nalgonda–Palnadu)", "Built 1955–67; one of the world's largest <b>masonry</b> (stone) dams"],
  ["<b>Tungabhadra</b>", "<b>Tungabhadra</b>", "<b>Karnataka</b> (Hosapete)", "Joint project of Karnataka and Andhra Pradesh; reservoir Pampa Sagar; near Hampi"],
  ["<b>Krishnaraja Sagar (KRS)</b>", "<b>Kaveri</b>", "<b>Karnataka</b> (Mandya)", "Designed by <b>Sir M. Visvesvaraya</b> (1932); <b>Brindavan Gardens</b>"],
  ["<b>Mettur</b> (Stanley reservoir)", "<b>Kaveri</b>", "<b>Tamil Nadu</b> (Salem)", "1934; feeds the Kaveri delta"],
  ["<b>Grand Anicut (Kallanai)</b>", "Kaveri", "Tamil Nadu (near Tiruchirappalli)", "Oldest water-diversion structure still in use"],
  ["<b>Sardar Sarovar</b>", "<b>Narmada</b>", "<b>Gujarat</b> (Kevadia / Ekta Nagar)", "≈ 163 m concrete gravity dam; foundation stone 1961, inaugurated 2017; serves Gujarat, MP, Maharashtra, Rajasthan; <b>Statue of Unity</b> is just downstream"],
  ["<b>Indira Sagar</b>", "Narmada", "MP (Khandwa)", "<b>Largest reservoir in India</b> by storage"],
  ["Omkareshwar", "Narmada", "MP", "Large <b>floating solar</b> park on the reservoir"],
  ["<b>Ukai</b>", "<b>Tapi</b>", "Gujarat", "Kakrapar weir and atomic plant are downstream"],
  ["Mahi Bajaj Sagar", "Mahi", "Rajasthan (Banswara)", "Banswara — 'city of a hundred islands'"],
  ["<b>Idukki</b>", "<b>Periyar</b>", "Kerala", "Tall <b>arch dam</b> between the Kuravan and Kurathi hills"],
  ["<b>Mullaperiyar</b>", "Periyar", "Kerala (operated by Tamil Nadu)", "Built 1895 (John Pennycuick); sends water east to the Vaigai basin; Kerala–TN dispute"])
+ trap("<b>Tungabhadra dam</b> is on the <b>Tungabhadra</b> in <b>Karnataka</b>, not on the Krishna. <b>Nagarjuna Sagar</b> and <b>Srisailam</b> are on the <b>Krishna</b>. <b>Mettur</b> is in Tamil Nadu, <b>KRS</b> in Karnataka — both on the Kaveri. <b>Bhakra</b> is in HP, <b>Nangal</b> in Punjab.")
+ trap("'Largest artificial lake' in many SSC books = <b>Govind Ballabh Pant Sagar</b> (Rihand, UP). 'Largest reservoir by storage' = <b>Indira Sagar</b> (MP). If both appear, read the exact words of the question.")
+ h("Major canals")
+ table(["Canal", "Takes water from", "Serves", "Remember"],
  ["<b>Indira Gandhi canal</b> (old Rajasthan canal)", "<b>Harike barrage</b> (Sutlej–Beas confluence, Punjab)", "<b>Thar desert</b>, west Rajasthan (Sri Ganganagar, Hanumangarh, Bikaner, Jaisalmer)", "Started 1958; renamed 1984; <b>longest canal in India</b> (≈ 649 km: 204 km feeder + 445 km main canal); turned desert into wheat, cotton and mustard land, but also caused <b>waterlogging and salinity</b>"],
  ["Gang canal", "Sutlej (Hussainiwala, Ferozepur)", "Sri Ganganagar", "Built 1927 by Maharaja Ganga Singh of Bikaner"],
  ["Sirhind canal", "Sutlej at <b>Ropar</b>", "Punjab, Haryana", "1880s"],
  ["Western and Eastern Yamuna canals", "Yamuna (Hathnikund / Tajewala)", "Haryana; west UP", "Western Yamuna canal goes back to Firoz Shah Tughlaq (14th century)"],
  ["<b>Upper Ganga canal</b>", "Ganga at <b>Haridwar</b>", "Ganga–Yamuna doab (UP)", "Opened 1854 (Proby Cautley)"],
  ["Sharda canal", "Sarda at Banbasa", "UP", "Among the largest canal networks in UP"],
  ["Telugu Ganga", "Krishna (Srisailam)", "Rayalaseema and <b>Chennai</b> drinking water", "Inter-state supply scheme"],
  ["Narmada main canal", "Sardar Sarovar", "Gujarat → Rajasthan", "≈ 458 km in Gujarat; one of the world's largest lined (concrete-floored) irrigation canals"])
+ note("<b>Sir Arthur Cotton</b> built the <b>Dowleswaram anicut</b> on the Godavari (1852) and the Krishna delta works — he is remembered as the father of irrigation in the Godavari districts. <b>Sir M. Visvesvaraya</b> (KRS dam; automatic flood gates) — his birthday, 15 September, is <b>Engineers' Day</b>.")
+ key("Bhakra Nangal – <b>Sutlej</b> – HP/Punjab; Hirakud – <b>Mahanadi</b> – Odisha; Tehri – <b>Bhagirathi</b> – Uttarakhand; Sardar Sarovar – <b>Narmada</b> – Gujarat; Nagarjuna Sagar – <b>Krishna</b> – Telangana/AP; Tungabhadra – Karnataka; Mettur – <b>Kaveri</b> – TN; KRS – Kaveri – Karnataka; Ukai – <b>Tapi</b>; Gandhi Sagar – <b>Chambal</b>; Pong – <b>Beas</b>; DVC – <b>Damodar</b> (1948); Farakka – Ganga (1975); Indira Gandhi canal from <b>Harike</b>.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 8
S("ar-lakes", "Lakes, Waterfalls and Cities on Rivers", (
plain("A <b>lake</b> is a large body of still water in a hollow of the land. Lakes are <b>freshwater</b> (river-fed, low salt), <b>brackish</b> (a mix of sea and river water, as in coastal lagoons) or <b>saline</b> (salty, usually in dry areas where water evaporates and leaves salt behind).",
      "A <b>lagoon</b> is a shallow coastal lake cut off from the sea by a sand bar, but still connected by a narrow mouth. Most big lakes on India's east coast are lagoons.")
+ h("How Indian lakes formed")
+ table(["Type", "How", "Examples"],
  ["Ox-bow", "Cut-off meander of a river", "<b>Kanwar Tal (Kabartal)</b>, Bihar — Asia's largest freshwater ox-bow lake; Ansupa (Odisha)"],
  ["Lagoon", "Sand bar cuts off part of the sea", "<b>Chilika, Pulicat, Vembanad, Ashtamudi</b>, Kolleru (between deltas)"],
  ["Crater (meteorite)", "Hollow made by a meteorite", "<b>Lonar</b> (Maharashtra)"],
  ["Playa / desert", "Shallow salty basins of inland drainage", "<b>Sambhar</b>, Didwana, Pachpadra, Lunkaransar (Rajasthan)"],
  ["Man-made", "Dams and old tanks", "Gobind Sagar, GB Pant Sagar, <b>Jaisamand (Dhebar)</b>, Hussain Sagar, Bhojtal (Bhopal), Rajsamand"])
+ h("Lakes to know")
+ table(["Lake", "State / UT", "Type", "Remember"],
  ["<b>Wular</b>", "J&amp;K", "Freshwater", "<b>Largest freshwater lake in India</b>; the <b>Jhelum</b> flows through it; Ramsar site (1990); Tulbul project"],
  ["<b>Dal</b>", "J&amp;K (Srinagar)", "Freshwater", "Houseboats, shikaras, <b>floating gardens</b>; Char Chinar"],
  ["<b>Pangong Tso</b>", "Ladakh – Tibet", "Brackish / saline", "≈ 134 km long; about one-third in India; crosses the <b>LAC</b>"],
  ["<b>Loktak</b>", "Manipur", "Freshwater", "<b>Largest freshwater lake in north-east India</b>. Famous for <b>phumdis</b> — floating mats of plants, soil and dead matter. On the phumdis lies <b>Keibul Lamjao National Park</b>, the <b>world's only floating national park</b>, home of the <b>Sangai</b> (brow-antlered deer, Manipur's state animal). Ramsar 1990; on the Montreux Record (list of threatened Ramsar sites). Centripetal drainage"],
  ["<b>Chilika</b>", "Odisha", "Brackish lagoon", "<b>Largest coastal (brackish-water) lagoon in India</b>, often called second-largest in the world; India's <b>first Ramsar site</b> (1981, with Keoladeo); <b>Irrawaddy dolphins</b>; Nalabana bird sanctuary; removed from the Montreux Record in 2002 — first in Asia"],
  ["<b>Pulicat</b>", "Andhra Pradesh – Tamil Nadu", "Brackish lagoon", "<b>Second-largest</b> brackish lagoon; the barrier island <b>Sriharikota</b> (ISRO launch site) separates it from the sea; flamingos"],
  ["<b>Kolleru</b>", "Andhra Pradesh", "Freshwater", "Between the <b>Godavari and Krishna deltas</b>; one of India's largest freshwater lakes; Ramsar; pelicans"],
  ["<b>Vembanad</b>", "Kerala", "Brackish lagoon", "<b>Longest lake in India</b>, largest in Kerala; Kochi port (Willingdon Island) is on it; <b>Nehru Trophy boat race</b> (Punnamada part, Alappuzha); Kumarakom; Vembanad–Kol Ramsar site; Thanneermukkom salt barrier"],
  ["<b>Sambhar</b>", "Rajasthan", "Saline", "<b>Largest inland salt lake in India</b>; salt production; flamingos; Ramsar (1990); fed by seasonal streams (Mendha, Rupangarh)"],
  ["<b>Jaisamand (Dhebar)</b>", "Rajasthan (Udaipur)", "Artificial", "Built 1685; one of Asia's largest artificial lakes"],
  ["Bhojtal (Upper Lake)", "Madhya Pradesh (Bhopal)", "Artificial", "Built by Raja Bhoj; Bhopal also called 'City of Lakes'"],
  ["<b>Lonar</b>", "Maharashtra (Buldhana)", "Saline-alkaline", "Formed by a <b>meteorite impact</b> in basalt rock; Ramsar (2020)"],
  ["Hussain Sagar", "Telangana (Hyderabad)", "Artificial", "Heart-shaped; Buddha statue; joins Hyderabad and Secunderabad"],
  ["Kanwar Tal (Kabartal)", "Bihar (Begusarai)", "Ox-bow, freshwater", "Bihar's first Ramsar site (2020)"],
  ["Harike", "Punjab", "Man-made wetland", "At the Sutlej–Beas confluence; Ramsar (1990)"],
  ["Nainital, Bhimtal, Sattal", "Uttarakhand (Kumaon)", "Freshwater", "Bhimtal is the largest Kumaon lake"])
+ trap("'Largest lake' questions: <b>freshwater</b> = <b>Wular</b>; <b>brackish / coastal lagoon</b> = <b>Chilika</b>; <b>inland salt</b> = <b>Sambhar</b>; <b>longest</b> = <b>Vembanad</b>; <b>largest in the north-east</b> = <b>Loktak</b>; <b>floating national park</b> = <b>Keibul Lamjao</b> (on Loktak). Some books call Vembanad the 'largest lake in India' if its whole wetland is counted — Chilika is the usual answer for largest lake by water area.")
+ h("Waterfalls")
+ p("Heights below are those most often printed in exam books; measured figures differ from source to source (some count only the main drop, others the total of several steps).")
+ table(["Waterfall", "River", "State", "Height (approx.)", "Remember"],
  ["<b>Kunchikal</b>", "Varahi", "Karnataka (Shivamogga–Udupi)", "≈ 455 m (several cascades)", "Highest by total drop in many lists"],
  ["<b>Nohkalikai</b>", "Rain-fed stream", "Meghalaya (near Cherrapunji / Sohra)", "≈ 340 m", "<b>Tallest single-plunge</b> waterfall in India"],
  ["Barehipani", "Budhabalanga", "Odisha (Similipal)", "≈ 399 m (two tiers)", "Highest in Odisha"],
  ["<b>Dudhsagar</b>", "<b>Mandovi</b>", "Goa–Karnataka border", "≈ 310 m", "'Sea of milk'; railway line crosses it"],
  ["<b>Jog (Gersoppa)</b>", "<b>Sharavati</b>", "Karnataka (Shivamogga)", "≈ 253 m", "Four streams: <b>Raja, Rani, Rover, Rocket</b>; the classic SSC answer for 'highest waterfall'"],
  ["Lodh (Budha Ghagh)", "Burha", "Jharkhand (Latehar)", "≈ 143 m", "Highest in Jharkhand"],
  ["<b>Hundru</b>", "<b>Subarnarekha</b>", "Jharkhand (Ranchi)", "≈ 98 m", "Ranchi also has <b>Dassam</b> (Kanchi) and <b>Jonha</b> falls"],
  ["<b>Shivanasamudra</b> (Gaganachukki, Bharachukki)", "<b>Kaveri</b>", "Karnataka", "≈ 98 m", "One of <b>Asia's first major hydro-electric plants (1902)</b>, built to power the Kolar gold fields. (India's very first hydel plant was a small one at <b>Sidrapong, Darjeeling, 1897</b>)"],
  ["Gokak", "Ghataprabha", "Karnataka", "≈ 52 m", "Horseshoe shape"],
  ["<b>Dhuandhar</b>", "<b>Narmada</b>", "MP (Bhedaghat, Jabalpur)", "≈ 30 m", "'Smoke cascade'; Marble Rocks"],
  ["<b>Chitrakote</b>", "<b>Indravati</b>", "Chhattisgarh (Bastar)", "≈ 30 m", "<b>Widest</b> waterfall in India; '<b>Niagara of India</b>'"],
  ["<b>Hogenakkal</b>", "<b>Kaveri</b>", "Tamil Nadu (Dharmapuri)", "≈ 20 m", "Coracle rides; Karnataka–TN border"],
  ["Athirappilly", "Chalakudy", "Kerala (Thrissur)", "≈ 25 m", "Also nicknamed 'Niagara of India' in Kerala tourism"])
+ trap("'Highest waterfall in India' — check the options. SSC keys usually say <b>Jog</b>; by total height <b>Kunchikal</b> is higher; <b>Nohkalikai</b> is the tallest single plunge. 'Niagara of India' = <b>Chitrakote</b> (Indravati, Chhattisgarh) — the standard answer. Jog is on the <b>Sharavati</b>, not the Kaveri.")
+ h("Cities on river banks")
+ table(["City", "River", "City", "River"],
  ["Srinagar", "<b>Jhelum</b>", "Leh", "Indus"],
  ["Ludhiana, Ferozepur", "Sutlej", "Lahore (Pakistan)", "Ravi"],
  ["Delhi, Mathura, <b>Agra</b>, Etawah", "<b>Yamuna</b>", "Haridwar, Rishikesh, Kanpur, Kannauj", "Ganga"],
  ["<b>Prayagraj</b>", "Ganga + Yamuna", "<b>Varanasi</b>, Patna, Bhagalpur, Munger", "Ganga"],
  ["<b>Lucknow</b>, Jaunpur", "<b>Gomti</b>", "<b>Ayodhya</b>", "Saryu (Ghaghara)"],
  ["Gorakhpur", "Rapti", "Bareilly, Moradabad", "Ramganga"],
  ["Kolkata, Howrah, Haldia", "<b>Hooghly</b>", "Durgapur, Bokaro", "Damodar"],
  ["Kota", "<b>Chambal</b>", "<b>Ujjain</b>", "<b>Shipra</b>"],
  ["Indore", "Khan (Kanh)", "Orchha, Vidisha", "Betwa"],
  ["<b>Jabalpur</b>, Narmadapuram (Hoshangabad), <b>Bharuch</b>", "<b>Narmada</b>", "<b>Surat</b>, Burhanpur", "<b>Tapi</b>"],
  ["<b>Ahmedabad</b>, Gandhinagar", "<b>Sabarmati</b>", "Vadodara", "Vishwamitri"],
  ["Nashik, Nanded, <b>Rajahmundry</b>, Bhadrachalam", "<b>Godavari</b>", "<b>Vijayawada</b>, Sangli, Amaravati", "<b>Krishna</b>"],
  ["<b>Hyderabad</b>", "<b>Musi</b>", "Pune", "Mula–Mutha"],
  ["Kurnool, Hampi", "Tungabhadra", "Pandharpur", "Bhima (Chandrabhaga)"],
  ["Srirangapatna, <b>Tiruchirappalli</b>, Erode", "<b>Kaveri</b>", "<b>Madurai</b>", "<b>Vaigai</b>"],
  ["Nellore", "Pennar", "Chennai", "Adyar, Cooum"],
  ["<b>Cuttack</b>, Sambalpur", "<b>Mahanadi</b>", "Rourkela", "Brahmani"],
  ["<b>Jamshedpur</b>, Ranchi", "Subarnarekha (+ Kharkai)", "Mangaluru", "Netravati"],
  ["<b>Guwahati</b>, Dibrugarh, Tezpur, Dhubri", "<b>Brahmaputra</b>", "Silchar", "Barak"],
  ["Panaji", "Mandovi", "Badrinath", "Alaknanda"])
+ trap("<b>Hyderabad</b> is on the <b>Musi</b> (a Krishna tributary), not the Godavari or Krishna. <b>Lucknow</b> is on the <b>Gomti</b>. <b>Ujjain</b> is on the <b>Shipra</b>. <b>Surat</b> is on the Tapi; <b>Bharuch</b> on the Narmada; <b>Ahmedabad</b> on the Sabarmati. <b>Agra</b> is on the Yamuna, not the Ganga.")
+ key("<b>Wular</b> = largest freshwater lake (Jhelum). <b>Chilika</b> = largest brackish lagoon, first Ramsar site (1981, with Keoladeo), Irrawaddy dolphins. <b>Loktak</b> + phumdis + <b>Keibul Lamjao</b> (only floating NP, Sangai). <b>Sambhar</b> = largest inland salt lake. <b>Vembanad</b> = longest lake. <b>Pulicat</b> — Sriharikota. <b>Lonar</b> = meteorite crater. <b>Jog</b> on Sharavati; <b>Chitrakote</b> (Indravati) = Niagara of India; <b>Dhuandhar</b> on the Narmada; <b>Shivanasamudra</b> (Kaveri) = early hydro plant (1902); Sidrapong (Darjeeling, 1897) = India's first.", "Most likely to be asked")
)),

# ---------------------------------------------------------------- 9
S("ar-disputes", "Water Disputes, River Linking and Rivers in Farming", (
plain("Rivers cross state borders, so states quarrel over how much water each may take. India's Constitution and laws set up <b>tribunals</b> (special courts of judges) to settle these quarrels. The government also plans to <b>link rivers</b> — move surplus water from flood-prone basins to dry ones through canals. Both topics, and the role of rivers in farming, come up in an agriculture-tilted GK paper.")
+ h("The legal framework")
+ table(["Item", "What it says"],
  ["<b>Entry 17, State List</b>", "Water (irrigation, canals, drainage, storage, hydro power) is a <b>state subject</b> …"],
  ["<b>Entry 56, Union List</b>", "… but Parliament can regulate and develop <b>inter-state rivers</b> in the public interest"],
  ["<b>Article 262</b>", "Parliament may make a law to settle inter-state river disputes and may <b>bar the Supreme Court</b> (and other courts) from hearing them"],
  ["<b>Inter-State River Water Disputes Act, 1956</b>", "The Centre sets up a tribunal when a state asks and talks fail. After the <b>2002</b> amendment, a tribunal's award has the same force as a <b>Supreme Court decree</b>; time limits were added"],
  ["<b>River Boards Act, 1956</b>", "Allows river boards for inter-state rivers (hardly used)"],
  ["Central Water Commission (CWC)", "Technical body for water resources (set up 1945)"],
  ["Ministry of <b>Jal Shakti</b>", "Formed <b>2019</b> by merging the water-resources and drinking-water ministries"])
+ h("Inter-state water dispute tribunals")
+ table(["Tribunal", "Set up", "States", "Outcome / status"],
  ["Krishna WDT-I (Bachawat)", "1969", "Maharashtra, Karnataka, Andhra Pradesh", "Award 1973 (published 1976)"],
  ["Godavari WDT (Bachawat)", "1969", "Maharashtra, Karnataka, MP, Odisha, AP", "Award 1980"],
  ["<b>Narmada WDT</b>", "1969", "<b>Gujarat, MP, Maharashtra, Rajasthan</b>", "Award 1979; Narmada Control Authority 1980; cleared Sardar Sarovar"],
  ["<b>Ravi–Beas Tribunal</b> (Eradi)", "1986", "<b>Punjab, Haryana, Rajasthan</b>", "Linked to the unfinished <b>SYL canal</b>; still unresolved"],
  ["<b>Cauvery WDT</b>", "1990", "<b>Karnataka, Tamil Nadu, Kerala, Puducherry</b>", "Final award 2007. <b>Supreme Court, 16 Feb 2018</b>: Tamil Nadu 404.25 TMC ft, Karnataka 284.75, Kerala 30, Puducherry 7. <b>Cauvery Water Management Authority</b> (CWMA) set up <b>June 2018</b>. Mekedatu dam plan still disputed"],
  ["Krishna WDT-II (Brijesh Kumar)", "2004", "Maharashtra, Karnataka, AP (Telangana added later)", "Award 2010/2013; extra terms in 2023 to split AP's share with Telangana; not final"],
  ["Vansadhara WDT", "2010", "Odisha, Andhra Pradesh", "Award 2017"],
  ["<b>Mahadayi (Mandovi) WDT</b>", "2010", "<b>Goa, Karnataka, Maharashtra</b>", "Award 2018; Karnataka's Kalasa–Banduri diversion is the flashpoint"],
  ["<b>Mahanadi WDT</b>", "<b>2018</b>", "<b>Odisha vs Chhattisgarh</b>", "No award yet; term extended to <b>13 January 2027</b> (as of Nov 2026); tribunal has urged the two states to settle"])
+ note("Some quarrels go straight to the Supreme Court instead of a tribunal: <b>Mullaperiyar</b> (Kerala vs Tamil Nadu — the 1895 dam in Kerala run by TN; the Court let TN keep water at 142 ft in 2014) and the <b>SYL canal</b> (Punjab vs Haryana). The <b>Dam Safety Act, 2021</b> covers safety of large dams.")
+ h("International river agreements")
+ table(["Agreement", "With", "River", "Key point"],
  ["<b>Indus Waters Treaty, 1960</b>", "Pakistan", "Indus system", "World Bank; eastern rivers to India, western to Pakistan; <b>in abeyance since April 2025</b> (see [[ar-indus]])"],
  ["Kosi Agreement, 1954", "Nepal", "Kosi", "Kosi barrage in Nepal"],
  ["Gandak Agreement, 1959", "Nepal", "Gandak", "Valmikinagar barrage"],
  ["<b>Mahakali Treaty, 1996</b>", "Nepal", "Mahakali (Sarda)", "Tanakpur barrage, Pancheshwar project"],
  ["<b>Ganga Water Treaty, 1996</b>", "Bangladesh", "Ganga at Farakka", "30 years; <b>expires 12 Dec 2026</b>; renewal under talks (as of Nov 2026)"],
  ["Teesta", "Bangladesh", "Teesta", "<b>No treaty</b> — draft deal (2011) blocked by West Bengal's objections"],
  ["Brahmaputra", "China", "Yarlung Tsangpo", "No treaty; only flood-season <b>data-sharing MoUs</b> and an Expert Level Mechanism (2006)"])
+ h("Interlinking of rivers (ILR)")
+ ul("Idea: carry <b>surplus</b> water from rivers that flood (mostly Himalayan) to rivers that run dry (mostly Peninsular). K.L. Rao proposed a Ganga–Cauvery link (1972); Captain Dastur proposed a 'Garland Canal' (1977).",
     "<b>National Perspective Plan (NPP), 1980</b>: prepared by the Ministry of Irrigation and the CWC. It identified <b>30 links</b>: <b>14 Himalayan</b> and <b>16 Peninsular</b>.",
     "<b>National Water Development Agency (NWDA)</b>, set up in <b>1982</b>, studies the links and prepares the reports.",
     "Older inter-basin transfers already working: the <b>Periyar project</b> (Mullaperiyar, 1895, Periyar → Vaigai), the Kurnool–Cuddapah canal, <b>Telugu Ganga</b>, and the <b>Indira Gandhi canal</b>.")
+ table(["Link project", "Rivers / states", "Status (as of Nov 2026)"],
  ["<b>Ken–Betwa Link Project</b>", "Ken → Betwa; <b>Madhya Pradesh and Uttar Pradesh</b> (Bundelkhand)", "<b>First link under the NPP</b> to be built. MoA signed <b>22 March 2021</b> (World Water Day); Cabinet approval Dec 2021 (≈ ₹44,605 crore, mostly central funds); <b>foundation stone 25 Dec 2024</b> at Khajuraho. <b>Daudhan dam</b> on the Ken inside <b>Panna Tiger Reserve</b> + a ≈ 220 km link canal; meant to irrigate ≈ 10.6 lakh ha and supply drinking water. Under construction; resettlement and loss of tiger and vulture habitat are the main worries. Run by the Ken–Betwa Link Project Authority"],
  ["Modified Parbati–Kalisindh–Chambal–ERCP", "Chambal basin; <b>Rajasthan and MP</b>", "Second big link: MoA signed <b>5 Dec 2024</b>; merges Rajasthan's Eastern Rajasthan Canal Project with MP's schemes"],
  ["Godavari–Krishna–Pennar–Kaveri", "Telangana, AP, Karnataka, TN", "Report prepared; states not yet agreed"],
  ["Damanganga–Pinjal", "Gujarat–Maharashtra", "For Mumbai's drinking water; report stage"],
  ["Par–Tapi–Narmada", "Gujarat–Maharashtra", "Shelved in 2022 after tribal protests"],
  ["Manas–Sankosh–Teesta–Ganga", "Himalayan component", "Needs Bhutan's / Nepal's cooperation; on paper"])
+ trap("Ken and Betwa both rise in <b>Madhya Pradesh</b> and both are <b>tributaries of the Yamuna</b>. The Ken is the <b>surplus</b> (donor) river; water goes <b>from Ken to Betwa</b>. The dam is <b>Daudhan</b>, in <b>Panna</b>.")
+ h("Rivers and agriculture")
+ ul("<b>Alluvial plains and deltas</b> built by rivers are India's richest farm land — the Indo-Gangetic plain and the east-coast deltas. (Soil types are covered in the Soils part.)",
     "<b>Rice bowls</b>: Kaveri delta (<b>Thanjavur</b> = rice bowl of Tamil Nadu), <b>Krishna–Godavari delta</b> (Andhra Pradesh), Mahanadi basin (<b>Chhattisgarh</b> is called the 'rice bowl of India').",
     "<b>Canal-irrigated states</b>: <b>Punjab, Haryana</b> and western <b>UP</b> (Bhakra, Sirhind, Yamuna and Ganga canals); <b>Rajasthan</b> (Indira Gandhi and Gang canals); the delta districts of <b>AP, Telangana, Tamil Nadu and Odisha</b>.",
     "<b>Tank irrigation</b> (stored rainwater in small reservoirs) is typical of the hard-rock south: <b>Tamil Nadu, Telangana</b> (Mission Kakatiya restored old tanks), Karnataka, AP.",
     "<b>Wells and tube-wells</b> now water <b>about 60%</b> of India's net irrigated area; <b>canals about a quarter</b>; tanks only a few per cent (land-use statistics, 2020s).",
     "<b>Punjab</b> has the highest share of its farm land irrigated (nearly all of it); <b>Uttar Pradesh</b> has the largest net irrigated area.",
     "<b>Command area</b>: the land a canal or project can water. The <b>Command Area Development</b> programme (1974–75) builds field channels so water actually reaches every farm. Today it runs under <b>PMKSY</b>.",
     "<b>PMKSY</b> (Pradhan Mantri Krishi Sinchayee Yojana, <b>2015</b>): slogans '<b>Har Khet Ko Pani</b>' (water to every field) and '<b>More crop per drop</b>' (drip and sprinkler). It absorbed the <b>Accelerated Irrigation Benefit Programme (AIBP, 1996)</b>.",
     "<b>Problems of canal irrigation</b>: <b>waterlogging</b> and <b>salinity / alkalinity</b> (white salt crust on soil — <i>reh, kallar, usar</i>) in Punjab, Haryana, the Indira Gandhi canal area and parts of UP; over-use of water for rice and sugarcane.",
     "<b>Floods</b>: about <b>40 million hectares</b> are flood-prone (Rashtriya Barh Ayog, 1976). Worst-hit: <b>Bihar</b> (Kosi, Gandak), <b>Assam</b> (Brahmaputra), UP, West Bengal, Odisha. Floods also leave fresh silt that renews soil fertility.")
+ h("Cleaning the rivers")
+ table(["Programme", "Year", "Key facts"],
  ["Ganga Action Plan", "1985–86", "First river clean-up plan; launched at <b>Varanasi</b> by PM Rajiv Gandhi"],
  ["National River Conservation Plan", "1995", "Extended the idea to other rivers"],
  ["National Ganga River Basin Authority", "2009", "Ganga declared National River in 2008"],
  ["<b>Namami Gange</b>", "<b>2014</b> (approved 2015)", "Integrated Ganga conservation mission run by the <b>National Mission for Clean Ganga (NMCG)</b>; first phase ₹20,000 crore; <b>Namami Gange Mission-II</b> extended it to <b>March 2026</b> with ₹22,500 crore. Covers sewage treatment, riverfronts, ghats, biodiversity (dolphins, turtles) and 'Arth Ganga' (river-linked livelihoods, natural farming along the banks). The <b>National Ganga Council</b> is chaired by the <b>Prime Minister</b>. (A further extension beyond March 2026 had not been confirmed in sources checked in Nov 2026.)"])
+ key("Article <b>262</b> + Inter-State River Water Disputes Act <b>1956</b>. Cauvery: tribunal 1990, SC verdict <b>2018</b>, <b>CWMA</b>. Mahadayi: Goa–Karnataka–MH. Mahanadi: Odisha vs Chhattisgarh (2018). Ravi–Beas: Punjab–Haryana–Rajasthan (SYL). NPP <b>1980</b>: 30 links (14 Himalayan + 16 Peninsular); NWDA 1982. <b>Ken–Betwa</b> = first link, MP + UP, Daudhan dam in Panna, foundation stone Dec 2024. <b>Namami Gange</b> 2014, NMCG. PMKSY 2015: 'Har Khet Ko Pani'.", "Most likely to be asked")
)),
]
