from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 2 — Ancient India"
NAV = "Ancient India"

SECTIONS = [

S("prehistory", "Prehistory: The Stone Ages", (
plain("Before writing, people left behind only <b>tools, bones and paintings</b>. Historians split this long period by the kind of stone tools people used: rough big tools (Palaeolithic), tiny sharp tools (Mesolithic), then polished tools with farming (Neolithic). Copper joined stone in the Chalcolithic age.",
      analogy="Think of it like phone generations: same basic need (survive, eat), but each age brings a better tool kit.")
+ table(["Age", "Rough time", "What changed", "Sites to remember"],
  ["Palaeolithic (Old Stone Age)", "c. 5 lakh – 10,000 BCE", "Hunter-gatherers, hand-axes and choppers of quartzite, use of fire", "<b>Bhimbetka</b> (MP, rock shelters + paintings), Attirampakkam (TN), Hunsgi (Karnataka), Soan valley (Pakistan)"],
  ["Mesolithic (Middle)", "c. 10,000 – 6000 BCE", "<b>Microliths</b> (tiny blades), first domestication of animals", "<b>Bagor</b> (Rajasthan), <b>Adamgarh</b> (MP) — earliest evidence of domesticated animals"],
  ["Neolithic (New)", "c. 7000 – 1000 BCE", "<b>Farming</b>, polished stone tools, pottery, settled villages", "<b>Mehrgarh</b> (Balochistan; earliest farming — wheat, barley), <b>Burzahom</b> (Kashmir; pit houses, dogs buried with owners), Chirand (Bihar; bone tools), Koldihwa (UP; early rice)"],
  ["Chalcolithic (Copper-Stone)", "c. 2500 – 700 BCE", "Copper + stone tools, painted pottery, village farming", "Ahar–Banas (Rajasthan), Malwa, Kayatha, <b>Jorwe</b> and Inamgaon (Maharashtra)"])
+ key("<b>Bhimbetka</b> = rock paintings (a UNESCO site). <b>Mehrgarh</b> = first farming. <b>Burzahom</b> = pit dwellings. <b>Microliths</b> = Mesolithic.")
+ trap("Mehrgarh is in <b>Pakistan</b> (Balochistan), not India. Bhimbetka was found by V.S. Wakankar in 1957.")
)),

S("harappan", "Harappan (Indus Valley) Civilisation", (
plain("The first cities of India grew along the Indus and Ghaggar-Hakra rivers around <b>2600–1900 BCE</b> (mature phase). It was a <b>Bronze Age</b> civilisation: they used copper and bronze, not iron.",
      "They had planned towns, burnt-brick houses, covered drains, standard weights, seals and a script that <b>nobody has read yet</b>.",
      analogy="Imagine a modern planned city like Chandigarh — grid roads, drains under every street — but 4,500 years ago.")
+ h("Discovery")
+ ul("<b>Harappa</b> — 1921, Daya Ram Sahni, on the Ravi (Punjab, Pakistan). The civilisation is named after it.",
     "<b>Mohenjo-daro</b> — 1922, R.D. Banerji, on the Indus (Sindh, Pakistan). Means 'mound of the dead'.",
     "John Marshall was the Director-General of the ASI then.")
+ h("Sites and what each is famous for")
+ table(["Site", "Where", "Famous for"],
  ["Mohenjo-daro", "Sindh, Pak (Indus)", "<b>Great Bath</b>, Great Granary, bronze <b>Dancing Girl</b>, 'Priest-King' bust, Pashupati seal"],
  ["Harappa", "Punjab, Pak (Ravi)", "Rows of granaries, cemetery R-37"],
  ["Lothal", "Gujarat (Bhogava)", "<b>Dockyard</b>, bead-making factory, rice husk"],
  ["Dholavira", "Gujarat (Kutch, Khadir Bet)", "<b>Water harvesting</b> with dams and reservoirs, city in 3 parts, 'signboard'. UNESCO site (2021)"],
  ["Kalibangan", "Rajasthan (Ghaggar)", "<b>Ploughed field</b>, fire altars. Name means 'black bangles'"],
  ["Rakhigarhi", "Haryana", "<b>Largest</b> Harappan site in India"],
  ["Banawali", "Haryana", "Toy plough, barley"],
  ["Ropar (Rupnagar)", "Punjab (Sutlej)", "Dog buried with a human; first site excavated after independence"],
  ["Chanhudaro", "Sindh, Pak", "Bead-making; the only city <b>without a citadel</b>"],
  ["Surkotada", "Gujarat", "Bones claimed to be of a horse"],
  ["Alamgirpur", "UP (Hindon)", "Easternmost site"],
  ["Manda / Sutkagen Dor / Daimabad", "J&amp;K / Balochistan / Maharashtra", "Northernmost / westernmost / southernmost (bronze chariot)"])
+ h("Life and economy")
+ ul("Grid-pattern streets, <b>burnt bricks</b>, covered drains — the best drainage of the ancient world.",
     "Town split into a raised <b>citadel</b> (west) and a <b>lower town</b> (east). Dholavira had three parts.",
     "First people to grow <b>cotton</b> (Greeks later called it <i>sindon</i>). Also wheat, barley, peas, sesame.",
     "Seals mostly of <b>steatite</b>; the commonest animal on seals is the <b>unicorn</b> (one-horned bull).",
     "Script: pictographic, about 400 signs, usually written <b>right to left</b>; still undeciphered.",
     "Trade with Mesopotamia, which called the region <b>Meluhha</b>.",
     "Unknown or doubtful: <b>iron</b>, the horse (only doubtful remains), temples.")
+ trap("Iron was <b>not</b> known to the Harappans. The horse is not clearly shown on any seal. The Great Bath is at Mohenjo-daro, not Harappa. The dockyard is at Lothal, not Dholavira.")
+ key("Decline (c. 1900 BCE): floods, shift of rivers, drying of the Ghaggar-Hakra, decline of trade. The old 'Aryan invasion' theory is no longer accepted as the main cause.")
)),

S("vedic", "The Vedic Age", (
plain("The Vedic age is named after the <b>Vedas</b>, the oldest texts of India, composed in Sanskrit and passed on orally. It is split in two:",
      "<b>Early (Rig) Vedic</b>, c. 1500–1000 BCE: pastoral people in the Punjab (Sapta Sindhu) region; cattle = wealth. <b>Later Vedic</b>, c. 1000–600 BCE: settled farming in the Ganga plains, iron, bigger kingdoms, rigid varna.",
      analogy="Early Vedic is a herding tribe moving with its cows; Later Vedic is the same people settling into farming villages with a king.")
+ table(["Point", "Rig Vedic (1500–1000 BCE)", "Later Vedic (1000–600 BCE)"],
  ["Region", "Sapta Sindhu (Punjab); Saraswati the holiest river", "Ganga–Yamuna doab; Kuru–Panchala"],
  ["Economy", "Cattle-rearing (war = <i>gavishti</i>, 'search for cows')", "Agriculture; iron (<i>shyama</i> or <i>krishna ayas</i>); Painted Grey Ware"],
  ["Gods", "<b>Indra</b> (most hymns), Agni, Varuna (keeper of <i>rita</i>, cosmic order)", "<b>Prajapati</b> (creator), Vishnu, Rudra"],
  ["Polity", "Tribal chief (<i>rajan</i>); assemblies Sabha, Samiti, Vidatha", "Territorial kings; Rajasuya, Ashvamedha, Vajapeya rituals"],
  ["Society", "Varna loose, women attended assemblies", "Varna rigid and by birth; gotra; four ashramas"],
  ["Tax", "<i>Bali</i> — a voluntary offering", "Regular taxes collected"])
+ h("The four Vedas")
+ table(["Veda", "What it contains", "Remember"],
  ["Rigveda", "1028 hymns in 10 mandalas", "Oldest. <b>Gayatri Mantra</b> (Mandala 3). <b>Purusha Sukta</b> (Mandala 10) first names the four varnas. Mandala 9 is all about Soma."],
  ["Samaveda", "Hymns set to melody", "Root of Indian music"],
  ["Yajurveda", "Rules and formulas for sacrifices", "Prose + verse; Shukla (white) and Krishna (black)"],
  ["Atharvaveda", "Spells, charms, medicine, daily life", "Calls Sabha and Samiti the 'two daughters of Prajapati'"])
+ ul("<b>Upanishads</b> (about 108) — philosophy; also called Vedanta. <b>'Satyameva Jayate'</b> comes from the <b>Mundaka Upanishad</b>. The Katha Upanishad has the Yama–Nachiketa dialogue.",
     "<b>Vedangas</b> (6): Shiksha (phonetics), Kalpa (ritual), Vyakarana (grammar), Nirukta (etymology), Chhanda (metre), Jyotisha (astronomy).",
     "<b>Battle of Ten Kings</b> (Dasarajna) — on the Parushni (Ravi); King <b>Sudas</b> of the Bharata tribe won.")
+ h("Six schools of Indian philosophy")
+ table(["School", "Founder"], ["Nyaya", "Gautama"], ["Vaisheshika", "Kanada (atom theory)"], ["Samkhya", "Kapila (oldest)"], ["Yoga", "Patanjali"], ["Purva Mimamsa", "Jaimini"], ["Uttara Mimamsa (Vedanta)", "Badarayana"])
+ trap("Most <i>mentioned</i> river in the Rigveda = Sindhu (Indus). Most <i>praised</i> (\"naditama\", best of rivers) = Saraswati. Most hymns are to Indra, not Agni.")
)),

S("mahajanapadas", "Mahajanapadas and the Rise of Magadha", (
plain("By the 6th century BCE, the tribes had become <b>16 big states</b> called Mahajanapadas (listed in the Buddhist <i>Anguttara Nikaya</i>). Most were kingdoms; a few, like <b>Vajji</b> and <b>Malla</b>, were <b>republics</b> (gana-sanghas) ruled by assemblies.",
      "Out of these, <b>Magadha</b> (south Bihar) won, thanks to iron mines, fertile land, the Ganga for trade and strong kings.")
+ table(["Mahajanapada", "Capital"],
  ["<b>Magadha</b>", "Rajagriha (Girivraja), later Pataliputra"], ["Kosala", "Shravasti"], ["Vatsa", "Kaushambi"], ["Avanti", "Ujjain / Mahishmati"],
  ["Vajji (republic)", "Vaishali"], ["Malla (republic)", "Kushinagar, Pava"], ["Kashi", "Varanasi"], ["Anga", "Champa"],
  ["Kuru", "Indraprastha"], ["Panchala", "Ahichhatra, Kampilya"], ["Matsya", "Viratnagar"], ["Surasena", "Mathura"],
  ["Gandhara", "Taxila"], ["Kamboja", "Rajapura"], ["Chedi", "Shuktimati"], ["<b>Assaka (Ashmaka)</b>", "Potana — the only one <b>south of the Vindhyas</b> (on the Godavari)"])
+ h("Magadha's dynasties")
+ table(["Dynasty", "Kings and events"],
  ["Haryanka", "<b>Bimbisara</b> (friend of Buddha; marriage alliances). <b>Ajatashatru</b> (killed his father; First Buddhist Council). <b>Udayin</b> founded <b>Pataliputra</b> where the Son meets the Ganga."],
  ["Shishunaga", "Shishunaga destroyed Avanti. Kalashoka held the Second Buddhist Council at Vaishali."],
  ["Nanda", "<b>Mahapadma Nanda</b> — 'Ekarat', destroyer of Kshatriyas. <b>Dhana Nanda</b> ruled when Alexander came (326 BCE)."])
+ h("Foreign invasions")
+ ul("<b>Persian (Achaemenid)</b>: Darius I took Gandhara/Punjab (c. 518 BCE). The <b>Kharosthi</b> script (right to left) came from Aramaic.",
     "<b>Alexander</b>, 326 BCE: Battle of the <b>Hydaspes</b> (Jhelum) against <b>Porus</b>. His army refused to cross the <b>Beas</b>.")
+ key("16 Mahajanapadas → Magadha wins → Haryanka → Shishunaga → Nanda → Maurya.")
)),

S("buddhism-jainism", "Buddhism and Jainism", (
plain("Both religions began in the 6th century BCE in the Ganga plains, as a reaction against costly Vedic rituals and the power of priests. Both taught <b>non-violence</b>, rejected the authority of the Vedas and spoke in the <b>people's language</b> (Pali, Prakrit), not Sanskrit.")
+ h("Gautama Buddha")
+ table(["Event", "Place", "Symbol"],
  ["Birth (c. 563 BCE), Shakya clan; father Suddhodana, mother Mahamaya", "<b>Lumbini</b> (Nepal)", "Lotus and bull"],
  ["Great Renunciation (Mahabhinishkramana) at 29", "Kapilavastu", "Horse"],
  ["Enlightenment (Nirvana) at 35 under the pipal tree", "<b>Bodh Gaya</b> (on the Niranjana)", "Bodhi tree"],
  ["First sermon (Dharmachakra Pravartana)", "<b>Sarnath</b> (Deer Park)", "Wheel"],
  ["Death (Mahaparinirvana) at 80 (c. 483 BCE)", "<b>Kushinagar</b>", "Stupa"])
+ ul("Teaching: <b>Four Noble Truths</b> (life has suffering; desire causes it; it can end; the Eightfold Path ends it), the <b>Middle Path</b>, and the <b>Ashtangika Marga</b> (Eightfold Path).",
     "Texts: <b>Tripitaka</b> in Pali — Vinaya (rules for monks), Sutta (teachings), Abhidhamma (philosophy). <b>Jatakas</b> = stories of the Buddha's earlier births.",
     "Three jewels: Buddha, Dhamma, Sangha.")
+ table(["Council", "Year", "Place", "King", "Chair / result"],
  ["1st", "c. 483 BCE", "Rajagriha", "Ajatashatru", "Mahakassapa; Vinaya and Sutta compiled (by Upali and Ananda)"],
  ["2nd", "c. 383 BCE", "Vaishali", "Kalashoka", "Sabakami; first split (Sthaviravadins and Mahasanghikas)"],
  ["3rd", "c. 250 BCE", "Pataliputra", "Ashoka", "Moggaliputta Tissa; Abhidhamma added"],
  ["4th", "1st century CE", "Kundalvana, Kashmir", "Kanishka", "Vasumitra (Ashvaghosha deputy); split into <b>Hinayana</b> and <b>Mahayana</b>"])
+ h("Mahavira and Jainism")
+ ul("Jains have <b>24 Tirthankaras</b>. 1st: <b>Rishabhanatha</b> (Adinath). 23rd: <b>Parshvanatha</b>. 24th: <b>Vardhamana Mahavira</b>.",
     "Mahavira: born c. 540 BCE at <b>Kundagrama</b> near Vaishali; father Siddhartha, mother Trishala (a Lichchhavi princess). Gained <i>Kaivalya</i> at 42 under a sal tree near the Rijupalika river. Died at 72 at <b>Pavapuri</b> (near Rajgir).",
     "Parshvanatha gave four vows (non-violence, truth, non-stealing, non-possession); Mahavira added the fifth, <b>brahmacharya</b> (celibacy).",
     "<b>Triratna</b> (three jewels): right faith, right knowledge, right conduct.",
     "Split: <b>Digambaras</b> ('sky-clad'; Bhadrabahu, who went south with Chandragupta Maurya) and <b>Shvetambaras</b> ('white-clad'; Sthulabhadra).",
     "Councils: 1st at Pataliputra (c. 300 BCE, Sthulabhadra; 12 Angas). 2nd at <b>Vallabhi</b> (Gujarat, 512 CE, Devardhi Kshamasramana; texts written down).",
     "<b>Gommateshwara (Bahubali)</b> statue at Shravanabelagola, Karnataka — built c. 983 CE by Chamundaraya, minister of the Ganga dynasty.")
+ trap("Buddha's first sermon was at <b>Sarnath</b>, not Bodh Gaya. The 4th Buddhist council was in Kashmir under Kanishka, not Ashoka. Mahavira was the 24th Tirthankara, not the founder — Jains see Rishabhanatha as the first.")
)),

S("mauryas", "The Mauryan Empire (322–185 BCE)", (
plain("The Mauryas built India's <b>first big empire</b>, from Afghanistan to Karnataka. We know a lot about it thanks to three sources: Kautilya's <b>Arthashastra</b> (a manual on statecraft), Megasthenes' <b>Indica</b> (a Greek visitor's account) and <b>Ashoka's inscriptions</b>.")
+ table(["Ruler", "Key facts"],
  ["<b>Chandragupta Maurya</b> (322–298 BCE)", "Overthrew Dhana Nanda with <b>Chanakya</b> (Kautilya / Vishnugupta). Defeated <b>Seleucus Nicator</b> (c. 305 BCE), who sent <b>Megasthenes</b> as ambassador. Became a Jain and died at <b>Shravanabelagola</b> by <i>sallekhana</i> (fasting)."],
  ["<b>Bindusara</b> (298–273 BCE)", "Called 'Amitraghata' (slayer of foes). Followed the Ajivika sect. Greek envoy Deimachus came to his court."],
  ["<b>Ashoka</b> (c. 268–232 BCE)", "<b>Kalinga war</b> c. 261 BCE (8th year of his reign) changed him. Turned to Buddhism (guided by Upagupta). Spread <b>Dhamma</b> through Dhamma Mahamattas. Sent his son Mahendra and daughter Sanghamitra to Sri Lanka. Held the 3rd Buddhist Council."],
  ["Brihadratha", "Last Maurya; killed by his general <b>Pushyamitra Shunga</b> (c. 185 BCE)."])
+ h("Ashoka's inscriptions")
+ ul("Deciphered by <b>James Prinsep</b> in 1837.",
     "Scripts: mostly <b>Brahmi</b>; <b>Kharosthi</b> in the north-west (Shahbazgarhi, Mansehra); <b>Greek and Aramaic</b> at Kandahar.",
     "He calls himself <b>'Devanampiya Piyadasi'</b> (beloved of the gods). The name <b>'Ashoka'</b> appears only in a few minor rock edicts — <b>Maski</b> (Karnataka), Gujarra (MP), Nittur and Udegolam.",
     "<b>Major Rock Edict XIII</b> describes the Kalinga war and his regret.",
     "The <b>Lion Capital at Sarnath</b> is our National Emblem; the 24-spoke wheel is on the flag.")
+ h("Administration")
+ ul("Kautilya's <b>Saptanga</b> theory: the state has 7 limbs — king, ministers, territory, fort, treasury, army, ally.",
     "Officials: <b>Samaharta</b> (chief revenue collector), <b>Sannidhata</b> (treasurer).",
     "Megasthenes: Pataliputra was run by <b>6 committees of 5 members each</b>; Indian society had 7 'castes'.")
+ trap("Megasthenes came in Chandragupta's time, not Ashoka's. Ashoka's inscriptions are in Prakrit language (Brahmi script) — 'Brahmi' is the script, not the language.")
)),

S("post-mauryan", "After the Mauryas: Shungas, Satavahanas, Kushanas and the Sangam Age", (
plain("After 185 BCE no single empire ruled India for about 500 years. Indian dynasties (Shungas, Satavahanas) ruled in the centre and Deccan, while <b>foreign groups</b> (Indo-Greeks, Shakas, Kushanas) ruled the north-west. Trade, art and Buddhism flourished.")
+ table(["Dynasty", "Key facts"],
  ["<b>Shunga</b>", "Pushyamitra Shunga (performed Ashvamedha; grammarian <b>Patanjali</b> was his priest). Agnimitra is the hero of Kalidasa's <i>Malavikagnimitram</i>. <b>Heliodorus pillar</b> (Garuda pillar) at Besnagar (Vidisha), set up by a Greek envoy who became a Bhagavata (Vishnu devotee)."],
  ["Kanva", "Founded by Vasudeva Kanva."],
  ["<b>Satavahana</b> (Deccan)", "Founder Simuka; capital <b>Pratishthana</b> (Paithan). <b>Gautamiputra Satakarni</b> was the greatest (Nasik inscription of his mother Gautami Balashri). Kings used mothers' names. First to give <b>land grants</b> to Brahmanas and Buddhist monks. Lead coins; ship coins. King Hala wrote <i>Gathasaptashati</i> (Prakrit)."],
  ["<b>Indo-Greeks</b>", "<b>Menander</b> (Milinda) — capital Sakala (Sialkot); his talks with monk Nagasena form the <i>Milindapanho</i>. Indo-Greeks issued the first <b>gold coins</b> in India and coins with kings' portraits."],
  ["<b>Shakas</b>", "<b>Rudradaman I</b> — <b>Junagadh (Girnar) inscription</b> (c. 150 CE), the first long inscription in pure Sanskrit; repaired the Sudarshana lake."],
  ["Parthians", "Gondophernes; St. Thomas is said to have come to India in his reign."],
  ["<b>Kushanas</b>", "Kujula Kadphises; Vima Kadphises (lots of gold coins, Shiva on coins); <b>Kanishka</b> — started the <b>Saka era (78 CE)</b>, capital Purushapura (Peshawar), 4th Buddhist Council, patron of Mahayana. At his court: <b>Ashvaghosha</b> (<i>Buddhacharita</i>), <b>Nagarjuna</b> (Madhyamika philosophy), <b>Charaka</b> (medicine), Vasumitra."])
+ h("Three schools of sculpture")
+ table(["School", "Material", "Style"],
  ["<b>Gandhara</b> (NW; Kushanas)", "Grey/blue-grey schist, stucco", "Greek-Roman look: wavy hair, moustache, heavy robes. Mostly Buddhist"],
  ["<b>Mathura</b> (Kushanas)", "Spotted <b>red sandstone</b>", "Fully Indian style; Buddhist, Jain and Hindu images"],
  ["<b>Amaravati</b> (Satavahanas)", "White marble", "Narrative panels from the Buddha's life"])
+ h("Sangam Age (Tamil south, c. 300 BCE – 300 CE)")
+ ul("Three <b>Sangams</b> (assemblies of poets) under Pandya patronage, by tradition: 1st at <b>Then-Madurai</b> (now under the sea), 2nd at <b>Kapatapuram</b>, 3rd at <b>Madurai</b>. All surviving Sangam works are from the 3rd.",
     "Kingdoms: <b>Cheras</b> (Vanji/Karur; port Muziris; emblem bow), <b>Cholas</b> (Uraiyur, Puhar; tiger; <b>Karikala</b> built the Kallanai on the Kaveri), <b>Pandyas</b> (Madurai; fish; port Korkai).",
     "Books: <i>Tolkappiyam</i> (grammar), <i>Ettuthogai</i> and <i>Pattuppattu</i>, <b><i>Tirukkural</i></b> by Thiruvalluvar, the twin epics <b><i>Silappatikaram</i></b> (Ilango Adigal; story of Kannagi) and <b><i>Manimekalai</i></b> (Sittalai Sattanar).",
     "<b>Arikamedu</b> (near Puducherry) — a Roman trading post.")
+ trap("<b>Saka era (78 CE)</b> = India's national calendar, started by Kanishka (a Kushana, not a Shaka). <b>Vikram Samvat</b> starts in 57 BCE.")
)),

S("guptas", "The Gupta Age and Harsha", (
plain("The <b>Guptas</b> (c. 320–550 CE) ruled north India in a period often called the 'Classical Age': great Sanskrit literature, science, temples and gold coins. After them, <b>Harsha</b> (606–647 CE) united much of the north for one last time before the regional kingdoms.")
+ table(["Ruler", "Key facts"],
  ["Sri Gupta", "Founder."],
  ["<b>Chandragupta I</b> (c. 319–335)", "Started the <b>Gupta era (319–320 CE)</b>; married Lichchhavi princess Kumaradevi; first 'Maharajadhiraja'."],
  ["<b>Samudragupta</b> (c. 335–375)", "Conquests in the <b>Allahabad Pillar Inscription (Prayag Prashasti)</b> by his poet <b>Harisena</b>. V.A. Smith called him the <b>'Napoleon of India'</b>. Coins show him playing the veena; title 'Kaviraja'. Performed Ashvamedha."],
  ["<b>Chandragupta II 'Vikramaditya'</b> (c. 375–415)", "Defeated the Shakas of western India; Ujjain a second capital. Chinese monk <b>Fa-Hien (Faxian)</b> visited (399–414 CE). <b>Navaratnas</b> (nine gems) incl. <b>Kalidasa</b>, Amarasimha, Varahamihira (tradition). The <b>Mehrauli iron pillar</b> (rust-free) is linked to him. Daughter <b>Prabhavatigupta</b> married into the Vakatakas."],
  ["Kumaragupta I", "Founded <b>Nalanda</b> university."],
  ["Skandagupta", "Pushed back the <b>Hunas</b>; repaired the Sudarshana lake (Junagadh inscription)."])
+ h("Science and literature")
+ table(["Person", "Work / contribution"],
  ["Aryabhata", "<i>Aryabhatiya</i>; place-value system, value of π, said the earth rotates on its axis"],
  ["Varahamihira", "<i>Brihat Samhita</i>, <i>Pancha Siddhantika</i>"],
  ["Brahmagupta (7th c.)", "<i>Brahmasphuta Siddhanta</i>; rules for zero"],
  ["Kalidasa", "<i>Abhijnanashakuntalam</i>, <i>Meghadutam</i>, <i>Raghuvamsham</i>, <i>Kumarasambhavam</i>, <i>Malavikagnimitram</i>"],
  ["Vishakhadatta", "<i>Mudrarakshasa</i>, <i>Devichandraguptam</i>"],
  ["Shudraka", "<i>Mrichchhakatikam</i> (The Little Clay Cart)"],
  ["Vishnu Sharma", "<i>Panchatantra</i>"],
  ["Amarasimha", "<i>Amarakosha</i> (Sanskrit dictionary)"])
+ ul("Temples: <b>Dashavatara temple, Deogarh</b> (UP) — one of the earliest with a shikhara; brick temple at <b>Bhitargaon</b> (Kanpur).",
     "Gold coins called <b>dinara</b> — the Guptas issued the most gold coins in ancient India.",
     "Land measures <b>kulyavapa</b> and <b>dronavapa</b>; land grants to temples and Brahmanas grew.")
+ h("Harsha (Pushyabhuti dynasty, 606–647 CE)")
+ ul("Capital first Thanesar, then <b>Kannauj</b>.",
     "Chinese pilgrim <b>Hiuen Tsang (Xuanzang)</b> stayed c. 629–645 CE, studied at Nalanda, wrote <i>Si-Yu-Ki</i>. Harsha held assemblies at Kannauj and the five-yearly gift-giving at <b>Prayag</b>.",
     "Court poet <b>Banabhatta</b>: <i>Harshacharita</i>, <i>Kadambari</i>. Harsha himself wrote <i>Ratnavali</i>, <i>Nagananda</i>, <i>Priyadarshika</i>.",
     "Defeated by <b>Pulakeshin II</b> (Chalukya) on the Narmada — recorded in the <b>Aihole inscription</b> by Ravikirti.")
+ trap("Fa-Hien came under Chandragupta II; Hiuen Tsang came under Harsha. Nalanda was founded by Kumaragupta I; it was destroyed by Bakhtiyar Khalji c. 1200.")
)),

S("south-kingdoms", "Kingdoms of the South and the Tripartite Struggle (c. 550–1200)", (
plain("While the north broke into small kingdoms, the south had strong dynasties that built the great <b>temples</b>: the Chalukyas, the Pallavas, the Rashtrakutas and, above all, the <b>Cholas</b>, who even sent a navy to South-East Asia.")
+ table(["Dynasty", "Capital", "Remember"],
  ["<b>Chalukyas of Badami</b>", "Vatapi (Badami)", "<b>Pulakeshin II</b> defeated Harsha (Aihole inscription). Temples at <b>Aihole</b> ('cradle of Indian temple architecture'), Badami, <b>Pattadakal</b> (UNESCO; Virupaksha temple)."],
  ["<b>Pallavas</b>", "Kanchipuram", "<b>Mahendravarman I</b> (rock-cut temples; play <i>Mattavilasa Prahasana</i>). <b>Narasimhavarman I 'Mamalla'</b> took Vatapi (642) and built the <b>rathas at Mahabalipuram</b>. <b>Narasimhavarman II (Rajasimha)</b>: <b>Shore Temple</b> and Kailasanatha temple, Kanchi."],
  ["<b>Rashtrakutas</b>", "Manyakheta", "Founder Dantidurga. <b>Krishna I</b> built the <b>Kailasa temple at Ellora</b> (cave 16), cut from a single rock. <b>Amoghavarsha I</b> wrote <i>Kavirajamarga</i>, the first Kannada work on poetics."],
  ["<b>Cholas</b> (Imperial)", "Thanjavur, later Gangaikondacholapuram", "Founder <b>Vijayalaya</b> (c. 850). <b>Rajaraja I</b> (985–1014) built the <b>Brihadeeswara temple</b>, Thanjavur. <b>Rajendra I</b> reached the Ganga ('Gangaikondachola') and sent a navy to <b>Srivijaya</b> (SE Asia). Village self-rule recorded in the <b>Uttaramerur inscriptions</b>; members picked by lot (<i>kudavolai</i>). Bronze <b>Nataraja</b>."],
  ["Later: Hoysalas", "Dwarasamudra (Halebidu)", "Star-shaped temples at <b>Belur</b> and <b>Halebidu</b>"],
  ["Later: Kakatiyas", "Warangal", "Queen <b>Rudramadevi</b>; <b>Ramappa temple</b> (UNESCO 2021). Marco Polo visited."])
+ h("Tripartite struggle for Kannauj (8th–10th c.)")
+ p("Three powers fought for 200 years for Kannauj, the prize city of the north:")
+ ul("<b>Palas</b> of Bengal — Gopala (chosen by nobles), <b>Dharmapala</b> (founded <b>Vikramashila</b> university), Devapala. Patrons of Buddhism.",
     "<b>Gurjara-Pratiharas</b> of western India — Nagabhata II, <b>Mihira Bhoja</b>. Stopped the Arabs.",
     "<b>Rashtrakutas</b> of the Deccan.")
+ key("Ellora Kailasa = Rashtrakuta Krishna I. Shore Temple = Pallava Rajasimha. Brihadeeswara = Chola Rajaraja I. Vikramashila = Pala Dharmapala.")
)),
]
