from h import S, plain, key, trap, note, h, p, ul, table

# ---------------------------------------------------------------- Part 1
INTRO_PART = "Part 1 — The Exam"
INTRO_NAV = "The Exam"

ERA_ROWS = {
    "ANCIENT": [("Stone Age", "before 3300 BCE"), ("Harappan", "2600–1900 BCE"), ("Vedic", "1500–600 BCE"),
                ("Mahajanapadas", "600–321 BCE"), ("Mauryas", "321–185 BCE"), ("Post-Mauryan", "185 BCE–300 CE"),
                ("Guptas", "320–550 CE"), ("Harsha", "606–647 CE")],
    "MEDIEVAL": [("Rajputs · Cholas", "750–1200"), ("Delhi Sultanate", "1206–1526"), ("Vijayanagara", "1336–1646"),
                 ("Bahmani", "1347–1527"), ("Mughals", "1526–1707"), ("Marathas", "1674–1818")],
    "MODERN": [("Europeans arrive", "1498"), ("Company rule", "1757–1857"), ("Revolt", "1857"),
               ("Crown rule", "1858–1947"), ("Congress", "1885"), ("Gandhian era", "1917–1947"), ("Independence", "1947")],
}


def era_svg():
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 250" role="img" aria-label="Timeline of Indian history split into ancient, medieval and modern periods">']
    xs = [20, 270, 520]
    for (title, rows), x in zip(ERA_ROWS.items(), xs):
        accent = title == "MODERN"
        if accent:
            out.append(f'<rect class="d-fill-accent" x="{x}" y="20" width="220" height="214" rx="8"/>')
        out.append(f'<rect class="{"d-box-accent" if accent else "d-box"}" x="{x}" y="20" width="220" height="214" rx="8"/>')
        out.append(f'<text class="{"d-accent-text" if accent else "d-label"}" x="{x + 110}" y="42" text-anchor="middle">{title}</text>')
        out.append(f'<path class="d-line" d="M{x + 12} 52H{x + 208}"/>')
        for i, (name, dates) in enumerate(rows):
            y = 72 + i * 21
            out.append(f'<text class="d-label" x="{x + 12}" y="{y}">{name}</text>')
            out.append(f'<text class="d-sub" x="{x + 208}" y="{y}" text-anchor="end">{dates}</text>')
    for x in (240, 490):
        out.append(f'<path class="d-line" d="M{x + 2} 127H{x + 22}"/><path class="d-arrow" d="M{x + 22} 122 l8 5 -8 5z"/>')
    out.append('</svg>')
    out.append('<figcaption>The whole story on one card. Dates are approximate (c.) for the ancient period. '
               'Exams usually treat <b>ancient</b> as up to about 1200 CE, <b>medieval</b> as 1200–1757 and <b>modern</b> as 1757–1947.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


INTRO_SECTIONS = [

S("exam", "What the Exams Ask From History", (
plain("History is in almost every government exam's <b>General Awareness / General Studies</b> section. The facts overlap a lot, so one set of notes works for all of them. What changes is the <b>depth</b>: SSC asks direct one-fact questions; UPSC mixes facts into statements where you must judge which are correct.",
      analogy="Same textbook, different examiner: SSC asks 'who built it?', UPSC asks 'which two of these three statements about it are true?'.")
+ table(["Exam", "Where history comes", "Typical share", "Style"],
  ["<b>UPSC CSE Prelims</b> (GS Paper I)", "History + Art &amp; Culture", "Roughly 10–20 of 100 questions; varies by year", "Statement-based, 'consider the following', match the pairs; modern history and culture are the steadiest"],
  ["<b>SSC CGL / CHSL / MTS / CPO / GD</b>", "General Awareness", "Usually a few (often 2–5) of 25 GA questions", "One-liners: who, when, where, which book"],
  ["<b>ICAR Assistant / technician / clerical posts</b>", "General Awareness", "A few questions, plus agriculture GK", "SSC-like; links with agriculture (see the agriculture section)"],
  ["<b>ASRB (ARS / NET / SMS / STO)</b>", "Mostly your discipline subject", "Little or none", "Check your notice — history matters only if a GK paper is listed"],
  ["State PSCs, Railways, Bank PO (Mains GA)", "General Awareness", "Varies", "SSC-like; state PSCs add state history"])
+ note("Shares are rough patterns from past papers, not official numbers — always read the latest notification. Full patterns are on the <a href=\"../syllabus/ssc-exams.html\">SSC</a>, <a href=\"../syllabus/govt-exams.html\">UPSC, Railway, Defence &amp; PSU</a> and <a href=\"../syllabus/bank-exams.html\">Bank</a> syllabus pages.")
+ h("Your syllabus → where it is on this page")
+ table(["Syllabus topic", "Covered in"],
  ["Ancient Indian history", "<a href=\"#prehistory\">Part 2</a> — Stone Age to the Cholas"],
  ["Medieval Indian history", "<a href=\"#early-medieval\">Part 3</a> — Arabs and Turks to the Marathas"],
  ["Modern Indian history", "<a href=\"#europeans\">Part 4</a> — Europeans, Company rule, 1857, reforms, Acts, Viceroys"],
  ["Indian freedom struggle", "<a href=\"#early-nationalism\">Part 5</a> — Congress, Gandhian era, revolutionaries, peasant movements"],
  ["Important historical events", "<a href=\"#chronology\">Part 6</a> — year-by-year chronology and battles"],
  ["Important personalities", "<a href=\"#people-ancient-medieval\">Part 7</a> — who's who, travellers, women leaders, titles"],
  ["(Also asked) Art, culture; agriculture GK", "<a href=\"#architecture\">Part 8</a>"])
+ h("How this page is built")
+ ul("Every section: <b>In plain words</b> → key tables and lists → <b>Remember</b> and <b>Exam trap</b> boxes. The trap boxes hold the mix-ups that past papers keep testing.",
     "For practice, use the real papers: UPSC posts past question papers on <b>upsc.gov.in</b>; SSC publishes question papers with answer keys on <b>ssc.gov.in</b> after each exam.")
+ trap("Negative marking: UPSC Prelims takes away 1/3 of the marks for a wrong answer; SSC Tier-I usually 0.50 per wrong answer. Guess only when you can remove two options.")
)),

S("timeline", "Indian History on One Page", (
era_svg()
+ h("Fifteen dates that anchor everything")
+ table(["Date", "Event"],
  ["c. 2600 BCE", "Mature Harappan cities"], ["c. 1500 BCE", "Rig Vedic period begins"], ["c. 563 / 540 BCE", "Births of the Buddha / Mahavira (traditional)"],
  ["326 BCE", "Alexander at the Hydaspes"], ["322 BCE", "Chandragupta Maurya"], ["261 BCE", "Kalinga war"],
  ["78 CE", "Saka era (Kanishka)"], ["c. 320 CE", "Gupta era"], ["1192", "Second Battle of Tarain"],
  ["1206", "Delhi Sultanate"], ["1526", "First Battle of Panipat — Mughals"], ["1757", "Plassey"],
  ["1857", "Revolt"], ["1885", "Indian National Congress"], ["15 Aug 1947", "Independence"])
+ key("Hook dates on centuries: 3 Panipats in the 16th–18th c. (<b>1526, 1556, 1761</b>); 3 'Bengal' turning points (<b>1757</b> Plassey, <b>1764</b> Buxar, <b>1765</b> Diwani).")
)),
]

# ---------------------------------------------------------------- Part 6
PART = "Part 9 — Quick Revision"
NAV = "Quick Revision"

SECTIONS = [


S("founders", "Founders, Firsts and Slogans", (
h("Organisations and founders")
+ table(["Organisation", "Year", "Founder"],
  ["Asiatic Society of Bengal", "1784", "William Jones"], ["Brahmo Samaj", "1828", "Raja Ram Mohan Roy"],
  ["Arya Samaj", "1875", "Dayanand Saraswati"], ["Indian National Congress", "1885", "A.O. Hume"],
  ["Ramakrishna Mission", "1897", "Vivekananda"], ["Servants of India Society", "1905", "G.K. Gokhale"],
  ["Muslim League", "1906", "Aga Khan, Nawab Salimullah"], ["Ghadar Party", "1913", "Lala Har Dayal, Sohan Singh Bhakna"],
  ["Home Rule League", "1916", "Tilak; Annie Besant"], ["Swaraj Party", "1923", "C.R. Das, Motilal Nehru"],
  ["HSRA", "1928", "Chandrashekhar Azad, Bhagat Singh"], ["Khudai Khidmatgar", "1929", "Khan Abdul Ghaffar Khan"],
  ["Forward Bloc", "1939", "Subhas Chandra Bose"], ["Azad Hind Government", "1943", "Subhas Chandra Bose"])
+ h("Congress sessions to remember")
+ table(["Year, place", "President", "Why it matters"],
  ["1885 Bombay", "W.C. Bonnerjee", "First session"], ["1887 Madras", "Badruddin Tyabji", "First Muslim president"],
  ["1888 Allahabad", "George Yule", "First English president"], ["1906 Calcutta", "Dadabhai Naoroji", "'Swaraj' demanded"],
  ["1907 Surat", "Rash Behari Ghosh", "Split"], ["1916 Lucknow", "A.C. Mazumdar", "Lucknow Pact, reunion"],
  ["1917 Calcutta", "<b>Annie Besant</b>", "First woman president"], ["1920 Nagpur", "C. Vijayaraghavachariar", "NCM approved; Congress reorganised on linguistic provinces"],
  ["1924 Belgaum", "<b>Mahatma Gandhi</b>", "The only session Gandhi presided over"], ["1925 Kanpur", "<b>Sarojini Naidu</b>", "First Indian woman president"],
  ["1929 Lahore", "Jawaharlal Nehru", "Purna Swaraj"], ["1931 Karachi", "Vallabhbhai Patel", "Fundamental Rights resolution"],
  ["1938 Haripura", "Subhas Chandra Bose", "National Planning Committee"], ["1939 Tripuri", "Subhas Bose (resigned) → Rajendra Prasad", "Bose beat Gandhi's candidate Pattabhi Sitaramayya"],
  ["1946 Meerut", "J.B. Kripalani", "President at independence"])
+ h("Newspapers")
+ table(["Paper", "Started by"],
  ["Bengal Gazette (1780) — India's first newspaper", "James Augustus Hicky"], ["Sambad Kaumudi", "Raja Ram Mohan Roy"],
  ["Amrita Bazar Patrika", "Sisir Kumar and Motilal Ghosh"], ["Kesari, Mahratta", "Tilak"], ["Bengalee", "Surendranath Banerjee"],
  ["Indian Opinion (South Africa)", "Gandhi"], ["Young India, Navjivan, Harijan", "Gandhi"], ["Al-Hilal", "Maulana Abul Kalam Azad"],
  ["Comrade", "Muhammad Ali"], ["New India, Commonweal", "Annie Besant"], ["Bande Mataram (1906)", "Aurobindo Ghosh as editor (started by Bipin Chandra Pal)"],
  ["Mooknayak", "B.R. Ambedkar"], ["National Herald", "Jawaharlal Nehru"], ["Ghadar", "Ghadar Party"])
+ h("Slogans")
+ table(["Slogan", "Given / popularised by"],
  ["Swaraj is my birthright and I shall have it", "Bal Gangadhar Tilak"], ["Do or Die", "Mahatma Gandhi (Quit India)"],
  ["Inquilab Zindabad", "Coined by Maulana Hasrat Mohani; popularised by Bhagat Singh"], ["Give me blood and I will give you freedom; Delhi Chalo; Jai Hind", "Subhas Chandra Bose"],
  ["Vande Mataram", "Bankim Chandra Chatterjee (<i>Anandamath</i>)"], ["Simon Go Back; Quit India", "Yusuf Meherally (coined)"],
  ["Sarfaroshi ki tamanna", "Poem by Bismil Azimabadi; made famous by Ramprasad Bismil"], ["Go back to the Vedas", "Dayanand Saraswati"],
  ["Saare Jahan Se Achha", "Muhammad Iqbal"], ["Satyameva Jayate", "Mundaka Upanishad; popularised by Madan Mohan Malaviya"])
+ h("Firsts")
+ ul("First Indian in the ICS: <b>Satyendranath Tagore</b> (1863).",
     "First Indian elected to the British Parliament: <b>Dadabhai Naoroji</b> (1892).",
     "First Indian member of the Viceroy's Executive Council: <b>S.P. Sinha</b> (1909).",
     "First person to call Gandhi 'Father of the Nation': <b>Subhas Chandra Bose</b> (1944, radio from Singapore).",
     "First Indian Nobel laureate: <b>Rabindranath Tagore</b> (Literature, 1913).",
     "First railway: Bombay–Thane, 16 April 1853. First (regular) census: 1881.")
)),

S("plan", "How to Study This (30-Day Plan)", (
table(["Days", "Do this"],
  ["1–2", "Part 1 + the timeline. Learn the 15 anchor dates by heart."],
  ["3–9", "<b>Ancient India</b> — one section a day. Next morning, write its key table from memory before reading on."],
  ["10–14", "<b>Medieval India</b>. Make a one-page chart of the Sultanate and Mughal rulers."],
  ["15–19", "<b>Modern India</b> (Part 4)."],
  ["20–23", "<b>Freedom struggle</b> (Part 5) — most marks come from here. Two days on the Gandhian era."],
  ["24", "<b>Art, culture and agriculture</b>. UPSC aspirants: add NCERT <i>An Introduction to Indian Art</i> (Class 11)."],
  ["25–27", "<b>Events and personalities</b> (Parts 6–7) — read the chronology top to bottom; cover the 'Known for' column and recall it. Re-read every Exam trap box."],
  ["28–30", "Solve real past papers (last 5 years) from upsc.gov.in / ssc.gov.in; note every new fact at the right section here."])
+ h("Books that match this page")
+ ul("<b>NCERT</b> — Class 6–8 (<i>Our Pasts</i>) and Class 12 <i>Themes in Indian History</i> I–III. The old NCERTs (R.S. Sharma, Satish Chandra, Bipan Chandra) for deeper reading.",
     "<b>Modern India</b>: Spectrum's <i>A Brief History of Modern India</i> is the usual UPSC choice.",
     "<b>SSC</b>: Lucent's General Knowledge (history chapters) is enough with this page.")
+ note("Next up, as you planned: detailed separate notes on <b>Ancient</b>, <b>Medieval</b> and <b>Modern</b> history. This page will link to them.")
)),
]
