from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 4 — Modern India"
NAV = "Modern India"

FREEDOM_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 170" role="img" aria-label="Phases of the freedom struggle from 1885 to 1947 with key events">
  <rect class="d-box" x="40" y="70" width="219" height="30" rx="4"/>
  <text class="d-label" x="149" y="90" text-anchor="middle">Moderates 1885–1905</text>
  <rect class="d-box" x="259" y="70" width="154" height="30" rx="4"/>
  <text class="d-label" x="336" y="90" text-anchor="middle">Extremists 1905–18</text>
  <rect class="d-fill-accent" x="413" y="70" width="307" height="30" rx="4"/><rect class="d-box-accent" x="413" y="70" width="307" height="30" rx="4"/>
  <text class="d-accent-text" x="566" y="90" text-anchor="middle">Gandhian era 1919–47</text>
  <path class="d-dash" d="M40 56V70M303 56V70M413 56V70M534 56V70M665 56V70"/>
  <text class="d-accent-text" x="40" y="34">1885</text><text class="d-sub" x="40" y="50">INC founded</text>
  <text class="d-accent-text" x="303" y="34" text-anchor="middle">1909</text><text class="d-sub" x="303" y="50" text-anchor="middle">Morley–Minto</text>
  <text class="d-accent-text" x="413" y="34" text-anchor="middle">1919</text><text class="d-sub" x="413" y="50" text-anchor="middle">Jallianwala Bagh</text>
  <text class="d-accent-text" x="534" y="34" text-anchor="middle">1930</text><text class="d-sub" x="534" y="50" text-anchor="middle">Dandi March</text>
  <text class="d-accent-text" x="665" y="34" text-anchor="middle">1942</text><text class="d-sub" x="665" y="50" text-anchor="middle">Quit India</text>
  <path class="d-dash" d="M259 100V114M424 100V114M588 100V114M720 100V114"/>
  <text class="d-accent-text" x="259" y="130" text-anchor="middle">1905</text><text class="d-sub" x="259" y="146" text-anchor="middle">Bengal partition</text>
  <text class="d-accent-text" x="424" y="130" text-anchor="middle">1920</text><text class="d-sub" x="424" y="146" text-anchor="middle">Non-Cooperation</text>
  <text class="d-accent-text" x="588" y="130" text-anchor="middle">1935</text><text class="d-sub" x="588" y="146" text-anchor="middle">GoI Act</text>
  <text class="d-accent-text" x="720" y="130" text-anchor="end">1947</text><text class="d-sub" x="720" y="146" text-anchor="end">Independence</text>
</svg>
<figcaption>The three phases of the national movement, drawn to scale (1885–1947). Above the bar: events that changed the mood; below: turning points in method or law.</figcaption>
</figure>
"""

SECTIONS = [  # reordered into SECTIONS / FREEDOM_SECTIONS at the bottom

S("europeans", "The Europeans Arrive and the British Win Bengal", (
plain("Europeans came by sea for <b>spices and textiles</b>. They set up trading posts (factories), then forts, then fought each other and Indian rulers. By 1765 the English East India Company was collecting the revenue of Bengal — the real start of British rule.")
+ table(["Power", "Key facts"],
  ["<b>Portuguese</b>", "<b>Vasco da Gama</b> reached <b>Calicut</b> (ruler: the Zamorin) in <b>1498</b>. Almeida — first viceroy ('blue water policy'). <b>Albuquerque</b> took <b>Goa</b> from Bijapur in 1510. First to come, last to leave (Goa freed 1961)."],
  ["<b>Dutch</b>", "Company formed 1602; first factory at <b>Masulipatnam</b> (1605). Lost to Travancore at Colachel (1741) and to the English at Bedara (1759)."],
  ["<b>English</b>", "East India Company charter on <b>31 Dec 1600</b> (Elizabeth I). First factory Masulipatnam (1611); permanent factory at <b>Surat (1613)</b>. <b>Madras</b> — Fort St George (1639). <b>Bombay</b> — dowry from Portugal to Charles II (1661), given to the Company in 1668. <b>Calcutta</b> — Job Charnock (1690); Fort William."],
  ["Danes", "Tranquebar (Tamil Nadu, 1620), Serampore (Bengal)."],
  ["<b>French</b>", "Company formed 1664; first factory Surat (1668); <b>Pondicherry</b> (1674). Governor <b>Dupleix</b> fought the English in the Carnatic wars."])
+ h("Carnatic wars (English vs French)")
+ table(["War", "Years", "Result"],
  ["First", "1746–48", "Ended by the Treaty of Aix-la-Chapelle; Madras returned to the English"],
  ["Second", "1749–54", "Robert Clive's defence of <b>Arcot</b>; Dupleix recalled"],
  ["Third", "1756–63", "<b>Battle of Wandiwash (1760)</b> — Eyre Coote beat Count de Lally; French power ended"])
+ h("Bengal: Plassey to Diwani")
+ table(["Year", "Event"],
  ["1756", "<b>Siraj-ud-Daulah</b> takes Calcutta ('Black Hole' story)"],
  ["<b>23 June 1757</b>", "<b>Battle of Plassey</b> — Clive wins because <b>Mir Jafar</b> betrays Siraj. Mir Jafar made Nawab"],
  ["1760", "<b>Mir Qasim</b> made Nawab; moves capital to Munger"],
  ["<b>22 Oct 1764</b>", "<b>Battle of Buxar</b> — Hector Munro defeats <b>Mir Qasim, Shuja-ud-Daulah (Awadh) and Shah Alam II</b>"],
  ["<b>1765</b>", "<b>Treaty of Allahabad</b> — the Company gets the <b>Diwani</b> (revenue rights) of Bengal, Bihar and Orissa. Clive's <b>dual government</b> (1765–72)"],
  ["1770", "Great Bengal famine"],
  ["1772", "Warren Hastings ends dual government"])
+ key("Plassey (1757) made the British king-makers in Bengal; <b>Buxar (1764) made them masters</b> — it was a real military victory over three Indian powers.")
)),

S("company-rule", "Expansion and Policies of Company Rule (1765–1857)", (
plain("The Company grew by <b>wars</b> (Mysore, Maratha, Sikh), by <b>treaties</b> that made rulers dependent (Subsidiary Alliance) and by <b>annexation rules</b> (Doctrine of Lapse). At home, it squeezed land revenue through three systems.")
+ h("Wars of expansion")
+ table(["Wars", "Key points"],
  ["<b>Anglo-Mysore</b> (4)", "1st (1767–69) Hyder wins, Treaty of Madras · 2nd (1780–84) Treaty of Mangalore · 3rd (1790–92) Cornwallis, <b>Treaty of Seringapatam</b>, Tipu loses half his land · 4th (<b>1799</b>) Wellesley; <b>Tipu killed at Srirangapatna</b>"],
  ["<b>Anglo-Maratha</b> (3)", "1st (1775–82) Treaty of <b>Salbai</b> · 2nd (1803–05) after the Treaty of Bassein · 3rd (1817–18) Peshwaship abolished"],
  ["<b>Anglo-Sikh</b> (2)", "1st (1845–46) Treaty of Lahore · 2nd (1848–49) <b>Punjab annexed</b> (Dalhousie)"])
+ h("Subsidiary Alliance and Doctrine of Lapse")
+ table(["Policy", "Who", "How it worked", "First / famous cases"],
  ["<b>Subsidiary Alliance</b>", "<b>Lord Wellesley</b> (1798)", "The ruler keeps a British army in his state and pays for it (or gives land); accepts a British Resident; cannot employ other Europeans or make war or treaties without British consent", "<b>Hyderabad</b> first (1798); Mysore, Awadh, Peshwa (Bassein, 1802)"],
  ["<b>Doctrine of Lapse</b>", "<b>Lord Dalhousie</b>", "If a ruler died without a natural heir, an adopted son could not inherit; the state 'lapsed' to the British", "<b>Satara</b> first (1848), Jaitpur, Sambalpur, Udaipur, <b>Jhansi</b> (1853), <b>Nagpur</b> (1854)"])
+ trap("<b>Awadh</b> (1856) was annexed for 'misgovernment', <b>not</b> under the Doctrine of Lapse. Under Subsidiary Alliance the ruler had to accept <b>British</b> troops — he could not keep an independent army of his choice.")
+ h("Land revenue systems")
+ table(["System", "Year / by", "Area", "Who paid the state"],
  ["<b>Permanent Settlement</b> (Zamindari)", "<b>1793, Cornwallis</b>", "Bengal, Bihar, Orissa, Varanasi (~19% of British India)", "<b>Zamindar</b> — made owner of the land; revenue fixed forever; 'sunset law' for late payment"],
  ["<b>Ryotwari</b>", "<b>Thomas Munro &amp; Alexander Read</b> (Madras, 1820)", "Madras, Bombay, Assam (~51%)", "<b>Ryot</b> (the peasant) directly; revised every 20–30 years"],
  ["<b>Mahalwari</b>", "<b>Holt Mackenzie</b> (1822); later R.M. Bird under Bentinck", "NW Provinces (UP), Punjab, central India (~30%)", "The <b>village (mahal)</b> as a whole"])
+ h("Governors-General: one line each")
+ table(["Governor-General", "Remember for"],
  ["<b>Warren Hastings</b> (1772–85)", "First GG of Bengal (Regulating Act 1773); Supreme Court at Calcutta (1774); <b>Asiatic Society</b> founded by William Jones (1784)"],
  ["<b>Cornwallis</b> (1786–93)", "<b>Permanent Settlement</b>; Cornwallis Code; 'father of the civil services in India'"],
  ["<b>Wellesley</b> (1798–1805)", "<b>Subsidiary Alliance</b>; 4th Mysore war; Fort William College (1800)"],
  ["Lord Hastings (1813–23)", "3rd Anglo-Maratha war; end of the Pindaris"],
  ["<b>William Bentinck</b> (1828–35)", "<b>Abolished sati (1829)</b>; suppressed thuggee; <b>English Education Act (1835)</b> after Macaulay's Minute; <b>first GG of India</b> (Charter Act 1833)"],
  ["Charles Metcalfe (1835–36)", "Freed the press — 'liberator of the Indian press'"],
  ["<b>Dalhousie</b> (1848–56)", "<b>Doctrine of Lapse</b>; first <b>railway</b> (Bombay–Thane, 16 April 1853); telegraph; Post Office Act (1854); <b>Wood's Despatch</b> (1854); annexed Punjab and Awadh"],
  ["<b>Canning</b> (1856–62)", "<b>Last GG and first Viceroy</b>; Hindu Widows' Remarriage Act (1856); revolt of 1857; universities at Calcutta, Bombay, Madras (1857); Indian Penal Code (1860)"])
)),

S("revolt-1857", "The Revolt of 1857", (
plain("In 1857 Indian soldiers (sepoys) of the Company's army rose up, and many rulers, landlords and peasants joined them across north and central India. It was crushed by 1858, but it ended Company rule: India passed to the <b>British Crown</b>.")
+ h("Causes")
+ ul("<b>Political</b>: Doctrine of Lapse, annexation of Awadh (1856), plan to end the Mughal title.",
     "<b>Economic</b>: heavy land revenue, ruin of crafts, loss of land by old landlords (taluqdars).",
     "<b>Military</b>: low pay; General Service Enlistment Act (1856) — sepoys could be sent overseas.",
     "<b>Immediate</b>: the new <b>Enfield rifle</b> cartridges, said to be greased with cow and pig fat.")
+ h("Where and who")
+ table(["Centre", "Indian leader", "British officer who suppressed it"],
  ["Barrackpore (29 Mar 1857)", "<b>Mangal Pandey</b> attacked officers; hanged", "—"],
  ["<b>Meerut (10 May 1857)</b>", "Revolt begins; sepoys march to Delhi", "—"],
  ["<b>Delhi</b>", "<b>Bahadur Shah Zafar</b> (symbolic head); <b>Bakht Khan</b> (real commander)", "John Nicholson, Hodson"],
  ["<b>Kanpur</b>", "<b>Nana Saheb</b>, Tantia Tope, Azimullah Khan", "Colin Campbell"],
  ["<b>Lucknow</b>", "<b>Begum Hazrat Mahal</b>", "Colin Campbell (Henry Lawrence killed)"],
  ["<b>Jhansi</b>", "<b>Rani Lakshmibai</b> (died at Gwalior, June 1858)", "<b>Hugh Rose</b>"],
  ["<b>Arrah / Jagdishpur (Bihar)</b>", "<b>Kunwar Singh</b>", "William Taylor, Vincent Eyre"],
  ["Faizabad", "Maulvi Ahmadullah", "—"], ["Bareilly", "Khan Bahadur Khan", "—"])
+ h("Results")
+ ul("<b>Government of India Act 1858</b>: Company rule ended; India under the Crown. A <b>Secretary of State for India</b> (with a 15-member Council of India) in London; the Governor-General also became <b>Viceroy</b>.",
     "<b>Queen Victoria's Proclamation</b> read by Canning at <b>Allahabad, 1 Nov 1858</b>: no more annexations, Doctrine of Lapse dropped, religious non-interference.",
     "Army reorganised: more British soldiers, Indians kept away from artillery; 'divide and rule'.")
+ h("What historians called it")
+ ul("<b>V.D. Savarkar</b> — <i>The Indian War of Independence, 1857</i> (1909).",
     "<b>S.N. Sen</b> — <i>Eighteen Fifty-Seven</i> (official centenary history).",
     "<b>R.C. Majumdar</b> — 'neither the first, nor national, nor a war of independence'.",
     "British writers called it a 'Sepoy Mutiny'.")
+ trap("The revolt <b>began at Meerut on 10 May 1857</b>. Mangal Pandey's act at Barrackpore (March) came earlier but did not start the general revolt. Canning was Viceroy during the revolt — not Dalhousie.")
)),

S("reform", "Social and Religious Reform Movements", (
plain("In the 19th century Indian thinkers questioned practices like <b>sati</b>, child marriage, the ban on widow remarriage and untouchability. They used reason, ancient texts and English education to argue for change. This awakening is often called the <b>Indian Renaissance</b>.")
+ table(["Organisation", "Year, place", "Founder", "Remember"],
  ["Atmiya Sabha / <b>Brahmo Samaj</b>", "1815 / <b>1828</b>, Calcutta", "<b>Raja Ram Mohan Roy</b>", "Against sati and idol worship; 'father of the Indian Renaissance'; papers <i>Sambad Kaumudi</i> and <i>Mirat-ul-Akhbar</i>"],
  ["Tattvabodhini Sabha", "1839", "Debendranath Tagore", "Revived the Brahmo Samaj"],
  ["Brahmo Samaj of India", "1866", "Keshab Chandra Sen", "Split; later the Sadharan Brahmo Samaj (1878)"],
  ["Young Bengal", "1820s", "<b>Henry Vivian Derozio</b>", "Radical students of Hindu College"],
  ["<b>Prarthana Samaj</b>", "1867, Bombay", "Atmaram Pandurang (with M.G. Ranade)", "Inter-caste dining, widow remarriage"],
  ["<b>Satyashodhak Samaj</b>", "1873, Pune", "<b>Jyotiba Phule</b>", "Against caste; book <i>Gulamgiri</i>; with Savitribai Phule opened a girls' school (1848)"],
  ["<b>Arya Samaj</b>", "<b>1875, Bombay</b>", "<b>Dayanand Saraswati</b>", "'Go back to the Vedas'; <i>Satyarth Prakash</i>; shuddhi; DAV schools (Lahore, 1886)"],
  ["<b>Theosophical Society</b>", "1875, New York; HQ at Adyar (Madras) from 1882", "Madame Blavatsky, Col. Olcott", "<b>Annie Besant</b> led it in India; Central Hindu College, Benares (1898)"],
  ["Aligarh Movement / MAO College", "<b>1875</b>, Aligarh", "<b>Sir Syed Ahmad Khan</b>", "Modern education for Muslims; became AMU (1920)"],
  ["<b>Ramakrishna Mission</b>", "<b>1897</b>, Calcutta (HQ later at Belur Math)", "<b>Swami Vivekananda</b>", "Service to humanity; Chicago Parliament of Religions (1893)"],
  ["Deoband Movement", "1866", "Muhammad Qasim Nanautavi, Rashid Ahmad Gangohi", "Darul Uloom, Deoband"],
  ["SNDP Yogam", "1903, Kerala", "<b>Sree Narayana Guru</b>", "'One caste, one religion, one God for man'"],
  ["Servants of India Society", "1905, Pune", "<b>Gopal Krishna Gokhale</b>", "Trained national workers"],
  ["Self-Respect Movement", "1925, Tamil Nadu", "<b>E.V. Ramasamy 'Periyar'</b>", "Against caste and Brahmin dominance"],
  ["Bahishkrit Hitakarini Sabha", "1924", "<b>B.R. Ambedkar</b>", "Mahad Satyagraha (1927) for water rights; paper <i>Mooknayak</i>"])
+ h("Laws that came from reform")
+ table(["Law", "Year", "Linked to"],
  ["Sati abolished (Regulation XVII)", "<b>1829</b>", "Bentinck, with Ram Mohan Roy's campaign"],
  ["Hindu Widows' Remarriage Act", "<b>1856</b>", "<b>Ishwar Chandra Vidyasagar</b>; passed under Canning"],
  ["Age of Consent Act", "1891", "Behramji Malabari's campaign"],
  ["Child Marriage Restraint Act (<b>Sarda Act</b>)", "<b>1929</b>", "Harbilas Sarda; girls 14, boys 18"])
+ trap("Arya Samaj was founded in <b>Bombay</b> (1875), not Lahore — Lahore became its stronghold later. Ramakrishna Mission was founded by <b>Vivekananda</b> (1897), after Ramakrishna's death (1886).")
)),

S("early-nationalism", "Rise of Nationalism: Congress, Moderates and Extremists (1885–1918)", (
plain("Western education, newspapers, railways and shared anger at British policies gave Indians a sense of one nation. Early associations led to the <b>Indian National Congress</b> in 1885.",
      "The <b>Moderates</b> (1885–1905) used petitions and speeches. The <b>Extremists</b> (1905–18) wanted <b>Swaraj</b> and used boycott and mass action, starting with the protests against the partition of Bengal.")
+ h("Before the Congress")
+ table(["Association", "Year", "Founder"],
  ["Landholders' Society", "1838", "Dwarkanath Tagore"], ["British Indian Association", "1851", "Calcutta landlords"],
  ["East India Association (London)", "1866", "Dadabhai Naoroji"], ["Poona Sarvajanik Sabha", "1870", "M.G. Ranade"],
  ["<b>Indian Association</b>", "1876", "Surendranath Banerjee, Ananda Mohan Bose"], ["Madras Mahajan Sabha", "1884", "M. Viraraghavachari and others"])
+ h("The Congress is born")
+ ul("Founded <b>28 Dec 1885</b> at <b>Bombay</b> (Gokuldas Tejpal Sanskrit College), with <b>A.O. Hume</b>. 72 delegates. First president <b>W.C. Bonnerjee</b>.",
     "'Safety valve' theory: the claim that Hume wanted a safe outlet for Indian anger.",
     "<b>Dadabhai Naoroji</b> — the <b>Drain Theory</b> (<i>Poverty and Un-British Rule in India</i>, 1901); 'Grand Old Man of India'; first Indian elected to the British House of Commons (1892).")
+ h("Moderates vs Extremists")
+ table(["", "Moderates", "Extremists"],
  ["Leaders", "Gokhale, Pherozeshah Mehta, Surendranath Banerjee, Dadabhai Naoroji", "<b>Lal-Bal-Pal</b> (Lala Lajpat Rai, Bal Gangadhar Tilak, Bipin Chandra Pal), Aurobindo Ghosh"],
  ["Aim", "Reforms within British rule", "Swaraj"],
  ["Method", "Prayer, petition, protest", "Boycott, swadeshi, national education, mass action"])
+ ul("<b>Tilak</b>: papers <i>Kesari</i> (Marathi) and <i>Mahratta</i> (English); Ganapati (1893) and Shivaji (1895) festivals; <i>Gita Rahasya</i> (written in Mandalay jail); 'Swaraj is my birthright and I shall have it'; Valentine Chirol called him the 'father of Indian unrest'.")
+ h("1905–1918 in order")
+ table(["Year", "Event"],
  ["<b>1905</b>", "<b>Partition of Bengal</b> by <b>Curzon</b> (effective <b>16 Oct 1905</b>, a day of mourning; Tagore's Raksha Bandhan). <b>Swadeshi and Boycott movement</b>."],
  ["1906", "Calcutta session (Dadabhai Naoroji) uses the word <b>Swaraj</b>. <b>Muslim League</b> founded at <b>Dhaka</b> (30 Dec) under Aga Khan and Nawab Salimullah."],
  ["<b>1907</b>", "<b>Surat split</b> — Moderates and Extremists part ways."],
  ["<b>1909</b>", "<b>Morley–Minto Reforms</b> (Indian Councils Act): <b>separate electorates</b> for Muslims."],
  ["<b>1911</b>", "Delhi Durbar (George V): partition of Bengal cancelled; <b>capital to move from Calcutta to Delhi</b>."],
  ["1913", "<b>Ghadar Party</b>, San Francisco (Lala Har Dayal, Sohan Singh Bhakna)."],
  ["1914", "<b>Komagata Maru</b> incident."],
  ["1915", "<b>Gandhi returns</b> from South Africa (9 Jan)."],
  ["<b>1916</b>", "<b>Home Rule Leagues</b> — Tilak (April, Belgaum) and Annie Besant (Sept, Madras). <b>Lucknow Pact</b>: Congress–League unity; Moderates and Extremists reunite."],
  ["1917", "<b>August Declaration</b> by Montagu: 'responsible government' as the goal."])
+ trap("The Muslim League was founded at <b>Dhaka</b>, not Lucknow or Aligarh. Separate electorates came in <b>1909</b> (Morley–Minto); the Congress <b>accepted</b> them in the 1916 Lucknow Pact.")
)),

S("gandhian", "The Gandhian Era (1917–1947)", (
plain("Gandhi brought <b>satyagraha</b> — truth-force, non-violent resistance — and turned the movement into a <b>mass</b> movement of peasants, workers, women and students. There were three big waves: <b>Non-Cooperation (1920–22)</b>, <b>Civil Disobedience (1930–34)</b> and <b>Quit India (1942)</b>.")
+ FREEDOM_SVG
+ h("Gandhi's first struggles in India")
+ table(["Movement", "Year", "Issue"],
  ["<b>Champaran</b> (Bihar)", "<b>1917</b>", "Indigo farmers forced to grow indigo on 3/20 of land (<i>tinkathia</i>). Invited by <b>Rajkumar Shukla</b>. First civil disobedience in India"],
  ["<b>Ahmedabad mill strike</b>", "1918", "Wages; Gandhi's <b>first hunger strike</b> in India (with Anasuya Sarabhai)"],
  ["<b>Kheda</b> (Gujarat)", "1918", "Crop failure, tax remission; first non-cooperation; <b>Vallabhbhai Patel</b> joined"])
+ h("From Rowlatt to Non-Cooperation")
+ ul("<b>Rowlatt Act</b> (March 1919): arrest without trial — 'no vakil, no daleel, no appeal'. Gandhi's first all-India protest.",
     "<b>Jallianwala Bagh</b>, Amritsar, <b>13 April 1919</b> (Baisakhi): <b>General Dyer</b> fired on a peaceful crowd. Tagore gave up his knighthood. <b>Hunter Committee</b> enquired. <b>Udham Singh</b> later shot <b>Michael O'Dwyer</b> (Lt-Governor of Punjab) in London (1940).",
     "<b>Khilafat Movement</b> (1919–24): Ali brothers (Muhammad Ali, Shaukat Ali), Abul Kalam Azad.",
     "<b>Non-Cooperation Movement</b>: launched <b>1 Aug 1920</b> (Tilak died that day); confirmed at Calcutta (Sept) and Nagpur (Dec) sessions. Boycott of schools, courts, councils, foreign cloth.",
     "<b>Chauri Chaura</b> (Gorakhpur), <b>5 Feb 1922</b>: a mob burnt a police station, killing 22 policemen → Gandhi <b>withdrew</b> the movement.",
     "<b>Swaraj Party</b> (1923): C.R. Das and Motilal Nehru — fight from inside the councils.")
+ h("From Simon to Civil Disobedience")
+ ul("<b>Simon Commission</b> (came Feb 1928): <b>all-white</b>, so boycotted — 'Simon Go Back'. <b>Lala Lajpat Rai</b> died after a lathi charge at Lahore.",
     "<b>Nehru Report</b> (1928, Motilal Nehru): dominion status. Jinnah answered with his <b>14 points</b> (1929).",
     "<b>Lahore session</b> (Dec 1929, President <b>Jawaharlal Nehru</b>, on the Ravi): <b>Purna Swaraj</b> as the goal; <b>26 Jan 1930</b> celebrated as Independence Day.",
     "<b>Dandi March</b>: <b>12 March – 6 April 1930</b>, Sabarmati to Dandi (Navsari, Gujarat), with <b>78 followers</b>; broke the salt law → <b>Civil Disobedience Movement</b>. Also: Dharasana raid (Sarojini Naidu), <b>Vedaranyam</b> march (C. Rajagopalachari, Tamil Nadu), <b>Khudai Khidmatgars</b> / 'Red Shirts' of <b>Khan Abdul Ghaffar Khan</b> (NWFP).",
     "<b>Round Table Conferences</b> in London: 1st (1930–31, Congress absent) · 2nd (1931, <b>Gandhi attended</b> as the only Congress representative) · 3rd (1932, Congress absent). <b>Ambedkar attended all three.</b>",
     "<b>Gandhi–Irwin Pact</b> (5 March 1931): CDM suspended; Gandhi to attend the 2nd RTC. <b>Karachi session</b> (1931, Patel) passed the resolution on <b>Fundamental Rights</b> and economic policy.",
     "<b>Communal Award</b> (Aug 1932, Ramsay MacDonald) gave separate electorates to the Depressed Classes → Gandhi's fast in Yerwada jail → <b>Poona Pact</b> (24 Sept 1932, Gandhi–Ambedkar): <b>reserved seats in joint electorates</b> instead.")
+ h("Towards freedom (1935–1947)")
+ table(["Year", "Event"],
  ["1937", "Elections under the 1935 Act; Congress forms ministries in most provinces"],
  ["1939", "Congress ministries resign over India being dragged into World War II; League's 'Day of Deliverance'"],
  ["1940", "<b>Lahore Resolution</b> of the Muslim League (23 March) — demand for Pakistan. <b>August Offer</b> (Linlithgow). <b>Individual Satyagraha</b> — first satyagrahi <b>Vinoba Bhave</b>, second Nehru"],
  ["1942", "<b>Cripps Mission</b> — dominion status after the war; Gandhi: 'a post-dated cheque'. <b>Quit India</b> resolution, <b>8 Aug 1942</b>, Gowalia Tank, Bombay — '<b>Do or Die</b>'. Leaders arrested next morning; <b>Usha Mehta</b> ran the secret Congress Radio; <b>Aruna Asaf Ali</b> hoisted the flag; parallel governments at <b>Ballia</b>, <b>Tamluk</b> and <b>Satara</b>"],
  ["1943", "<b>Subhas Chandra Bose</b> takes over the <b>INA</b> in Singapore; <b>Azad Hind government</b> (21 Oct 1943); 'Delhi Chalo'; 'Give me blood and I will give you freedom'"],
  ["1945", "<b>Shimla Conference</b> (Wavell) fails. <b>INA trials</b> at the Red Fort (Shah Nawaz Khan, Prem Sahgal, G.S. Dhillon)"],
  ["1946", "<b>RIN mutiny</b> (Feb, Bombay). <b>Cabinet Mission</b> (Pethick-Lawrence, Cripps, A.V. Alexander) — no Pakistan; groups of provinces; a Constituent Assembly. League's <b>Direct Action Day (16 Aug)</b>. Interim government (Sept). Constituent Assembly meets (<b>9 Dec</b>)"],
  ["1947", "Attlee's statement (20 Feb). <b>Mountbatten Plan (3 June)</b> — partition. <b>Indian Independence Act</b> (July). <b>Independence, 15 Aug 1947</b>"])
+ trap("Chauri Chaura (1922) ended the <b>Non-Cooperation</b> movement, not Civil Disobedience. Gandhi attended only the <b>second</b> Round Table Conference. The Poona Pact gave <b>reserved seats</b> — it <b>removed</b> separate electorates for the Depressed Classes.")
)),

S("revolutionaries", "Revolutionaries, Peasant and Tribal Movements", (
plain("Alongside the Congress, two other streams fought British rule: <b>revolutionaries</b> who believed in armed action, and <b>peasants and tribals</b> who rose against landlords, moneylenders, indigo planters and forest laws.")
+ h("Revolutionaries")
+ table(["Event / group", "Year", "People"],
  ["Murder of plague commissioner Rand (Pune)", "1897", "<b>Chapekar brothers</b>"],
  ["Abhinav Bharat", "1904", "<b>V.D. Savarkar</b> and brother Ganesh"],
  ["Anushilan Samiti / <b>Jugantar</b>", "1902 / 1906, Bengal", "Pramathanath Mitra; <b>Barindra Kumar Ghosh</b>"],
  ["India House, London", "1905", "<b>Shyamji Krishna Varma</b>; Madan Lal Dhingra shot Curzon Wyllie (1909)"],
  ["Muzaffarpur bomb", "1908", "<b>Khudiram Bose</b>, Prafulla Chaki (target: Kingsford) → Alipore Bomb Case (Aurobindo acquitted)"],
  ["Bomb on Viceroy Hardinge, Delhi", "1912", "<b>Rash Behari Bose</b>"],
  ["Hindustan Republican Association", "1924, Kanpur", "Sachindranath Sanyal, Ramprasad Bismil"],
  ["<b>Kakori train robbery</b>", "<b>9 Aug 1925</b>", "<b>Ramprasad Bismil, Ashfaqulla Khan</b>, Rajendra Lahiri, Roshan Singh (hanged)"],
  ["<b>HSRA</b> (Hindustan Socialist Republican Association)", "1928, Delhi (Feroz Shah Kotla)", "<b>Chandrashekhar Azad, Bhagat Singh</b>"],
  ["Saunders shot (Lahore)", "Dec 1928", "Bhagat Singh, Rajguru — revenge for Lala Lajpat Rai"],
  ["<b>Bomb in the Central Legislative Assembly</b>", "<b>8 April 1929</b>", "<b>Bhagat Singh, Batukeshwar Dutt</b> — 'Inquilab Zindabad'; no one meant to be hurt"],
  ["<b>Chittagong armoury raid</b>", "<b>18 April 1930</b>", "<b>Surya Sen</b> ('Masterda'), Pritilata Waddedar, Kalpana Dutt"],
  ["Execution of Bhagat Singh, Sukhdev, Rajguru", "<b>23 March 1931</b>", "Lahore Conspiracy Case; Azad died at Alfred Park, Allahabad (Feb 1931)"])
+ h("Peasant and tribal movements")
+ table(["Movement", "Year", "Area", "Leader / point"],
  ["Sanyasi–Fakir rebellion", "1770s", "Bengal", "Backdrop of Bankim's <i>Anandamath</i> (which has 'Vande Mataram')"],
  ["Paika rebellion", "1817", "Odisha", "Bakshi Jagabandhu"],
  ["Kol uprising", "1831–32", "Chotanagpur", "Buddho Bhagat"],
  ["<b>Santhal Hul</b>", "<b>1855–56</b>", "Rajmahal hills (Jharkhand)", "<b>Sidhu and Kanhu</b>; led to the Santhal Parganas district"],
  ["<b>Indigo revolt</b>", "<b>1859–60</b>", "Bengal", "Digambar and Bishnu Biswas; play <i>Nil Darpan</i> by <b>Dinabandhu Mitra</b>"],
  ["Kuka (Namdhari) movement", "1860s–70s", "Punjab", "Baba Ram Singh"],
  ["Pabna revolt", "1873–76", "Bengal", "Agrarian leagues against zamindars"],
  ["Deccan riots", "1875", "Maharashtra", "Against moneylenders"],
  ["<b>Munda Ulgulan</b>", "<b>1899–1900</b>", "Ranchi region", "<b>Birsa Munda</b> ('Dharti Aba'); led to the Chotanagpur Tenancy Act (1908). His birthday, 15 Nov, is Janjatiya Gaurav Divas"],
  ["Moplah (Mappila) revolt", "1921", "Malabar (Kerala)", "Tenants vs landlords; 'Wagon tragedy'"],
  ["Rampa rebellion", "1922–24", "Andhra", "<b>Alluri Sitarama Raju</b>"],
  ["<b>Bardoli Satyagraha</b>", "<b>1928</b>", "Gujarat", "Against a 30% tax rise; women gave <b>Vallabhbhai Patel</b> the title '<b>Sardar</b>'"],
  ["Tebhaga", "1946", "Bengal", "Sharecroppers demanded two-thirds of the crop"],
  ["Telangana", "1946–51", "Hyderabad state", "Against the Nizam's landlords"])
+ ul("<b>All India Kisan Sabha</b> (1936, Lucknow): president <b>Swami Sahajanand Saraswati</b>.",
     "<b>AITUC</b> (1920): first president <b>Lala Lajpat Rai</b>.")
)),

S("constitutional", "Constitutional Development under the British (1773–1947)", (
plain("These Acts show how British control grew and how Indians slowly got a share in law-making. This topic overlaps with <b>Polity</b>, so it is asked in both history and polity questions.")
+ table(["Act", "Main points"],
  ["<b>Regulating Act 1773</b>", "Governor of Bengal → <b>Governor-General of Bengal</b> (Warren Hastings) with a council of 4. <b>Supreme Court at Calcutta</b> (1774). First step to control the Company."],
  ["<b>Pitt's India Act 1784</b>", "<b>Board of Control</b> (political) + Court of Directors (commercial) — 'dual control'."],
  ["Charter Act 1813", "Company's trade <b>monopoly ended</b> (except tea and China); ₹1 lakh a year for education; missionaries allowed."],
  ["<b>Charter Act 1833</b>", "GG of Bengal → <b>Governor-General of India</b> (Bentinck the first). Company's trade fully ended. Law Commission (Macaulay)."],
  ["Charter Act 1853", "Legislative work separated from executive; <b>open competition</b> for the civil services. Last Charter Act."],
  ["<b>GoI Act 1858</b>", "Rule passes to the <b>Crown</b>; Secretary of State for India; Viceroy."],
  ["Indian Councils Act 1861", "Indians nominated to the Viceroy's legislative council; portfolio system; ordinances."],
  ["Indian Councils Act 1892", "Indirect election (via local bodies, universities); budget could be discussed."],
  ["<b>Indian Councils Act 1909</b> (Morley–Minto)", "<b>Separate electorates for Muslims</b>; first Indian in the Viceroy's Executive Council (<b>S.P. Sinha</b>). Minto: 'father of communal electorates'."],
  ["<b>GoI Act 1919</b> (Montagu–Chelmsford)", "<b>Dyarchy in the provinces</b> (reserved and transferred subjects); <b>bicameral</b> central legislature; separate electorates extended to Sikhs, Christians, Anglo-Indians; a Public Service Commission (set up in 1926); review after 10 years (→ Simon Commission)."],
  ["<b>GoI Act 1935</b>", "<b>Provincial autonomy</b>; dyarchy at the centre (never applied); All-India Federation (never formed); <b>three lists</b> (federal, provincial, concurrent); <b>Federal Court</b> (1937); RBI; bicameral legislatures in 6 provinces; Burma separated. Longest Act passed by Britain for India."],
  ["<b>Indian Independence Act 1947</b>", "Two dominions, India and Pakistan, from 15 Aug 1947; Constituent Assembly made sovereign; office of Secretary of State abolished."])
+ key("Big pattern: <b>1773</b> control the Company → <b>1858</b> Crown takes over → <b>1909</b> separate electorates → <b>1919</b> dyarchy in provinces → <b>1935</b> provincial autonomy → <b>1947</b> independence.")
+ trap("Dyarchy in the <b>provinces</b> came in 1919. The 1935 Act removed it from the provinces and proposed it at the <b>centre</b>. The first GG of India was Bentinck (1833); the first GG of Bengal was Warren Hastings (1773).")
)),

S("viceroys", "Viceroys of India: Who Did What", (
plain("A favourite SSC question pattern: 'During whose time did X happen?' Learn the viceroy with the one or two events of his time.")
+ table(["Viceroy", "Years", "Events"],
  ["<b>Canning</b>", "1856–62", "1857 revolt; first Viceroy; Indian Councils Act 1861"],
  ["Lawrence", "1864–69", "Telegraph link with Europe (1865); Bhutan war; famine commission after the Orissa famine (1866)"],
  ["<b>Mayo</b>", "1869–72", "First (non-synchronous) census 1872; financial decentralisation; assassinated in the Andamans"],
  ["<b>Lytton</b>", "1876–80", "<b>Vernacular Press Act</b> and Arms Act (1878); Delhi Durbar 1877 (Victoria 'Empress of India'); famine 1876–78"],
  ["<b>Ripon</b>", "1880–84", "Repealed the VP Act; <b>local self-government (1882)</b>; first regular census 1881; Hunter Commission on education; <b>Ilbert Bill</b> (1883); first Factory Act (1881)"],
  ["Dufferin", "1884–88", "<b>INC founded (1885)</b>"],
  ["Lansdowne", "1888–94", "Indian Councils Act 1892; <b>Durand Line</b> (1893)"],
  ["<b>Curzon</b>", "1899–1905", "<b>Partition of Bengal (1905)</b>; Universities Act 1904; Ancient Monuments Act 1904; Police Commission"],
  ["Minto II", "1905–10", "Muslim League (1906); Surat split (1907); Morley–Minto Reforms (1909)"],
  ["<b>Hardinge II</b>", "1910–16", "Delhi Durbar 1911; <b>partition annulled</b>; <b>capital to Delhi</b> (announced 1911)"],
  ["<b>Chelmsford</b>", "1916–21", "Rowlatt Act; Jallianwala Bagh; Montford Reforms; Non-Cooperation"],
  ["Reading", "1921–26", "Chauri Chaura; Moplah revolt; Swaraj Party; Kakori"],
  ["<b>Irwin</b>", "1926–31", "Simon Commission; Lahore session; Dandi March; Gandhi–Irwin Pact; 1st RTC"],
  ["<b>Willingdon</b>", "1931–36", "2nd and 3rd RTC; Communal Award; Poona Pact; GoI Act 1935"],
  ["<b>Linlithgow</b>", "1936–43", "Longest-serving; August Offer; Cripps Mission; Quit India"],
  ["<b>Wavell</b>", "1943–47", "Shimla Conference; Cabinet Mission; Direct Action Day"],
  ["<b>Mountbatten</b>", "1947–48", "Last Viceroy; 3 June Plan; first Governor-General of free India"],
  ["C. Rajagopalachari", "1948–50", "Only Indian (and last) Governor-General"])
+ trap("Local self-government = <b>Ripon</b> ('father of local self-government'). The decision to shift the capital = <b>Hardinge II</b> (1911); New Delhi was inaugurated in 1931 under Irwin.")
)),
]


FREEDOM_PART = "Part 5 — Indian Freedom Struggle"
FREEDOM_NAV = "Freedom Struggle"

_by_id = {s.sid: s for s in SECTIONS}
FREEDOM_SECTIONS = [_by_id[i] for i in ("early-nationalism", "gandhian", "revolutionaries")]
SECTIONS = [_by_id[i] for i in ("europeans", "company-rule", "revolt-1857", "reform", "constitutional", "viceroys")]
