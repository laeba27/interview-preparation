from h import S, plain, key, trap, note, h, p, ul, table

EVENTS_PART = "Part 6 — Important Historical Events"
EVENTS_NAV = "Important Events"

PEOPLE_PART = "Part 7 — Important Personalities"
PEOPLE_NAV = "Important Personalities"

EVENTS_SECTIONS = [

S("chronology", "Chronology: Events Year by Year", (
plain("The whole syllabus as one running list. Read it top to bottom once a week — dates stick better when you see what came just before and after.")
+ h("Ancient (dates are approximate)")
+ table(["Year", "Event"],
  ["c. 7000 BCE", "Farming at Mehrgarh"], ["c. 2600–1900 BCE", "Mature Harappan civilisation"],
  ["c. 1500–1000 BCE", "Rig Vedic period"], ["c. 1000–600 BCE", "Later Vedic period; iron in use"],
  ["6th c. BCE", "16 Mahajanapadas; Mahavira and the Buddha"], ["c. 483 BCE", "First Buddhist Council, Rajagriha"],
  ["c. 518 BCE", "Darius I takes Gandhara"], ["326 BCE", "Alexander defeats Porus at the Hydaspes"],
  ["322 BCE", "Chandragupta Maurya founds the Mauryan Empire"], ["c. 305 BCE", "Chandragupta defeats Seleucus; Megasthenes comes"],
  ["c. 261 BCE", "Kalinga war"], ["c. 250 BCE", "Third Buddhist Council, Pataliputra"],
  ["c. 185 BCE", "Pushyamitra Shunga ends Maurya rule"], ["57 BCE", "Vikram Samvat begins"],
  ["78 CE", "Saka era begins (Kanishka)"], ["c. 150 CE", "Rudradaman's Junagadh inscription"],
  ["319–320 CE", "Gupta era begins (Chandragupta I)"], ["399–414 CE", "Fa-Hien in India"],
  ["606 CE", "Harsha comes to the throne"], ["629–645 CE", "Hiuen Tsang in India"],
  ["642 CE", "Narasimhavarman I (Pallava) captures Vatapi"], ["c. 850 CE", "Vijayalaya founds the Chola empire"],
  ["1010", "Brihadeeswara temple, Thanjavur, completed"])
+ h("Medieval")
+ table(["Year", "Event"],
  ["712", "Muhammad bin Qasim conquers Sindh"], ["1025", "Mahmud of Ghazni loots Somnath"],
  ["1191 / 1192", "First / Second Battle of Tarain"], ["1206", "Delhi Sultanate begins (Qutbuddin Aibak)"],
  ["1236", "Razia Sultan crowned"], ["1290", "Khalji dynasty"], ["1320", "Tughlaq dynasty"],
  ["1327", "Capital moved to Daulatabad"], ["1333", "Ibn Battuta reaches Delhi"],
  ["1336", "Vijayanagara founded"], ["1347", "Bahmani kingdom founded"], ["1398", "Timur sacks Delhi"],
  ["1469", "Birth of Guru Nanak"], ["1498", "Vasco da Gama reaches Calicut"], ["1504", "Sikandar Lodi founds Agra"],
  ["1510", "Portuguese take Goa"], ["1526", "First Battle of Panipat — Mughal rule begins"],
  ["1527", "Battle of Khanwa"], ["1539 / 1540", "Chausa / Kannauj — Sher Shah defeats Humayun"],
  ["1556", "Second Battle of Panipat; Akbar's reign begins"], ["1565", "Battle of Talikota"],
  ["1576", "Battle of Haldighati"], ["1582", "Din-i-Ilahi"], ["1600", "English East India Company chartered"],
  ["1604", "Adi Granth compiled"], ["1615", "Sir Thomas Roe at Jahangir's court"],
  ["1632–53", "Taj Mahal built"], ["1674", "Shivaji crowned at Raigad"], ["1675", "Guru Tegh Bahadur executed"],
  ["1679", "Aurangzeb reimposes jizya"], ["1699", "Khalsa founded"], ["1707", "Death of Aurangzeb"],
  ["1717", "Farrukhsiyar's farman to the Company"], ["1739", "Nadir Shah's invasion; Battle of Karnal"])
+ h("Modern")
+ table(["Year", "Event"],
  ["1757", "Battle of Plassey"], ["1760", "Battle of Wandiwash"], ["1761", "Third Battle of Panipat"],
  ["1764", "Battle of Buxar"], ["1765", "Treaty of Allahabad — Diwani of Bengal"], ["1770", "Bengal famine"],
  ["1773", "Regulating Act"], ["1784", "Pitt's India Act; Asiatic Society founded"], ["1793", "Permanent Settlement"],
  ["1799", "Tipu Sultan killed"], ["1802", "Treaty of Bassein"], ["1813", "Charter Act ends trade monopoly"],
  ["1818", "End of the Peshwas"], ["1828", "Brahmo Samaj"], ["1829", "Sati abolished"],
  ["1833", "Charter Act — Governor-General of India"], ["1835", "English Education Act"],
  ["1849", "Punjab annexed"], ["1853", "First railway, Bombay–Thane"], ["1854", "Wood's Despatch"],
  ["1855–56", "Santhal Hul"], ["1856", "Awadh annexed; Widow Remarriage Act"],
  ["1857", "Revolt (from 10 May, Meerut); universities at Calcutta, Bombay, Madras"],
  ["1858", "Crown rule; Queen's Proclamation"], ["1859–60", "Indigo revolt"],
  ["1861", "Indian Councils Act"], ["1872", "First census (non-synchronous)"], ["1875", "Arya Samaj; Aligarh college"],
  ["1878", "Vernacular Press Act"], ["1881", "First regular census"], ["1882", "Ripon's local self-government"],
  ["1885", "Indian National Congress founded"], ["1893", "Vivekananda at Chicago"], ["1897", "Ramakrishna Mission"],
  ["1899–1900", "Munda Ulgulan"])
+ h("Freedom struggle")
+ table(["Year", "Event"],
  ["1905", "Partition of Bengal; Swadeshi Movement"], ["1906", "Muslim League founded; 'Swaraj' at Calcutta"],
  ["1907", "Surat split"], ["1908", "Khudiram Bose hanged; Tilak jailed in Mandalay"], ["1909", "Morley–Minto Reforms"],
  ["1911", "Partition annulled; capital to Delhi announced"], ["1913", "Ghadar Party; Tagore's Nobel"],
  ["1914", "Komagata Maru"], ["1915", "Gandhi returns to India (9 Jan)"], ["1916", "Home Rule Leagues; Lucknow Pact"],
  ["1917", "Champaran Satyagraha; August Declaration"], ["1918", "Kheda; Ahmedabad mill strike"],
  ["1919", "Rowlatt Act; Jallianwala Bagh (13 April); GoI Act"], ["1920", "Non-Cooperation and Khilafat (1 Aug)"],
  ["1922", "Chauri Chaura (5 Feb); NCM withdrawn"], ["1923", "Swaraj Party"], ["1925", "Kakori train action"],
  ["1927–28", "Simon Commission; Nehru Report; Bardoli Satyagraha"], ["1929", "Assembly bomb (8 April); Lahore session — Purna Swaraj"],
  ["1930", "First Independence Day (26 Jan); Dandi March (12 Mar–6 Apr); Chittagong raid; 1st RTC"],
  ["1931", "Gandhi–Irwin Pact; Bhagat Singh, Sukhdev, Rajguru hanged (23 Mar); Karachi session; 2nd RTC"],
  ["1932", "Communal Award; Poona Pact; 3rd RTC"], ["1935", "Government of India Act"],
  ["1937", "Provincial elections; Congress ministries"], ["1939", "World War II; Congress ministries resign; Forward Bloc"],
  ["1940", "Lahore Resolution; August Offer; Individual Satyagraha"], ["1942", "Cripps Mission; Quit India (8 Aug)"],
  ["1943", "Azad Hind Government (21 Oct); Bengal famine"], ["1945", "Shimla Conference; INA trials"],
  ["1946", "RIN mutiny; Cabinet Mission; Direct Action Day; Constituent Assembly meets (9 Dec)"],
  ["1947", "Mountbatten Plan (3 June); Independence (15 Aug)"], ["1948", "Gandhi assassinated (30 Jan)"],
  ["1950", "Constitution comes into force (26 Jan) — Republic Day"])
+ key("Pairs that are easy to swap: <b>1905</b> partition / <b>1911</b> annulled · <b>1919</b> Jallianwala / <b>1920</b> NCM · <b>1929</b> Purna Swaraj resolution / <b>1930</b> first Independence Day · <b>1942</b> Quit India / <b>1943</b> Azad Hind Government.")
)),

S("battles", "Important Battles", (
table(["Battle", "Year", "Between", "Winner / result"],
  ["Hydaspes (Jhelum)", "326 BCE", "Alexander vs Porus", "Alexander"],
  ["Kalinga", "261 BCE", "Ashoka vs Kalinga", "Ashoka; turned to Dhamma"],
  ["Tarain I", "1191", "Prithviraj Chauhan vs Muhammad Ghori", "Prithviraj"],
  ["Tarain II", "1192", "Same", "Ghori"],
  ["Chandawar", "1194", "Ghori vs Jaichand", "Ghori"],
  ["Panipat I", "1526", "Babur vs Ibrahim Lodi", "Babur — Mughal rule begins"],
  ["Khanwa", "1527", "Babur vs Rana Sanga", "Babur"],
  ["Chausa / Kannauj", "1539 / 1540", "Sher Shah vs Humayun", "Sher Shah"],
  ["Panipat II", "1556", "Akbar (Bairam Khan) vs Hemu", "Akbar"],
  ["Talikota", "1565", "Deccan sultanates vs Vijayanagara", "Sultanates"],
  ["Haldighati", "1576", "Akbar (Man Singh) vs Maharana Pratap", "Mughals"],
  ["Karnal", "1739", "Nadir Shah vs Muhammad Shah", "Nadir Shah"],
  ["Plassey", "1757", "Clive vs Siraj-ud-Daulah", "British"],
  ["Wandiwash", "1760", "British vs French", "British"],
  ["Panipat III", "1761", "Abdali vs Marathas", "Abdali"],
  ["Buxar", "1764", "British vs Mir Qasim, Shuja-ud-Daulah, Shah Alam II", "British"],
  ["Seringapatam", "1799", "British vs Tipu", "British; Tipu killed"])
)),
]

PEOPLE_SECTIONS = [

S("people-ancient-medieval", "Rulers, Thinkers and Saints (Ancient and Medieval)", (
plain("A who's-who for quick revision. Each line is the one fact exams link to that name; the period sections above have the detail.")
+ h("Ancient India")
+ table(["Person", "Known for"],
  ["Panini", "<i>Ashtadhyayi</i>, Sanskrit grammar"], ["Kautilya (Chanakya)", "<i>Arthashastra</i>; guide of Chandragupta Maurya"],
  ["Chandragupta Maurya", "Founded the Mauryan Empire; defeated Seleucus"], ["Ashoka", "Kalinga war; Dhamma; edicts"],
  ["Kharavela", "King of Kalinga; Hathigumpha inscription"], ["Kanishka", "Kushana king; Saka era; 4th Buddhist Council"],
  ["Gautamiputra Satakarni", "Greatest Satavahana king"], ["Thiruvalluvar", "<i>Tirukkural</i>"],
  ["Samudragupta", "'Napoleon of India'; Prayag Prashasti"], ["Chandragupta II", "Vikramaditya; defeated the Shakas"],
  ["Kalidasa", "<i>Abhijnanashakuntalam</i>, <i>Meghadutam</i>"], ["Aryabhata", "<i>Aryabhatiya</i>; earth's rotation"],
  ["Varahamihira", "<i>Brihat Samhita</i>"], ["Charaka / Sushruta", "Medicine / surgery"],
  ["Nagarjuna", "Madhyamika school of Mahayana"], ["Harsha", "Ruled the north from Kannauj; wrote <i>Nagananda</i>"],
  ["Pulakeshin II", "Chalukya king who stopped Harsha"], ["Rajaraja I / Rajendra I", "Chola emperors; Thanjavur temple / navy to SE Asia"],
  ["Adi Shankaracharya", "Advaita; four mathas"])
+ h("Medieval India")
+ table(["Person", "Known for"],
  ["Prithviraj Chauhan", "Won Tarain I, lost Tarain II"], ["Qutbuddin Aibak", "First Sultan of Delhi; began the Qutub Minar"],
  ["Iltutmish", "Iqta, tanka and jital; Chahalgani"], ["Razia Sultan", "Only woman Sultan of Delhi"],
  ["Balban", "'Shadow of God'; sijda and paibos"], ["Alauddin Khalji", "Market control; Malik Kafur's campaigns"],
  ["Muhammad bin Tughlaq", "Token currency; capital to Daulatabad"], ["Firoz Shah Tughlaq", "Canals; Ashokan pillars to Delhi"],
  ["Amir Khusrau", "'Tuti-e-Hind'; poet and musician"], ["Krishnadevaraya", "Vijayanagara's greatest king; <i>Amuktamalyada</i>"],
  ["Mahmud Gawan", "Bahmani minister; Bidar madrasa"], ["Kabir, Guru Nanak, Mirabai, Tulsidas, Chaitanya", "Bhakti saints"],
  ["Moinuddin Chishti / Nizamuddin Auliya", "Chishti Sufi saints of Ajmer / Delhi"], ["Babur", "Founded the Mughal Empire at Panipat (1526)"],
  ["Sher Shah Suri", "Rupiya; Grand Trunk Road"], ["Akbar", "Mansabdari; Sulh-i-kul; Din-i-Ilahi"],
  ["Todar Mal", "Akbar's revenue minister; Zabti system"], ["Abul Fazl", "<i>Akbarnama</i>, <i>Ain-i-Akbari</i>"],
  ["Tansen", "Musician at Akbar's court"], ["Maharana Pratap", "Fought Akbar at Haldighati"],
  ["Nur Jahan", "Jahangir's queen; real power at court"], ["Dara Shikoh", "Translated the Upanishads (<i>Sirr-i-Akbar</i>)"],
  ["Shivaji", "Founded the Maratha state; Ashtapradhan"], ["Guru Gobind Singh", "Founded the Khalsa"],
  ["Baji Rao I", "Greatest Peshwa general"], ["Ranjit Singh", "'Sher-e-Punjab'; Sikh kingdom at Lahore"])
+ h("Foreign travellers")
+ table(["Traveller", "From", "Came during"],
  ["Megasthenes", "Greece", "Chandragupta Maurya"], ["Fa-Hien", "China", "Chandragupta II"],
  ["Hiuen Tsang", "China", "Harsha"], ["I-Tsing", "China", "7th c. (studied at Nalanda)"],
  ["Al-Biruni", "Central Asia", "Mahmud of Ghazni"], ["Marco Polo", "Italy", "Kakatiya Rudramadevi (13th c.)"],
  ["Ibn Battuta", "Morocco", "Muhammad bin Tughlaq"], ["Nicolo de Conti", "Italy", "Deva Raya I (Vijayanagara)"],
  ["Abdur Razzaq", "Persia", "Deva Raya II (Vijayanagara)"], ["Afanasy Nikitin", "Russia", "Bahmani kingdom"],
  ["Domingo Paes", "Portugal", "Krishnadevaraya"], ["William Hawkins, Thomas Roe", "England", "Jahangir"],
  ["François Bernier", "France", "Shah Jahan and Aurangzeb"], ["Jean-Baptiste Tavernier", "France", "Shah Jahan and Aurangzeb (jeweller)"],
  ["Niccolao Manucci", "Italy", "Aurangzeb"])
)),

S("people-modern", "Reformers and Freedom Fighters", (
h("Social and religious reformers")
+ table(["Person", "Known for"],
  ["Raja Ram Mohan Roy", "Brahmo Samaj; campaign against sati; 'father of the Indian Renaissance'"],
  ["Ishwar Chandra Vidyasagar", "Widow Remarriage Act 1856; girls' schools"], ["Dayanand Saraswati", "Arya Samaj; <i>Satyarth Prakash</i>"],
  ["Swami Vivekananda", "Ramakrishna Mission; Chicago 1893"], ["Jyotiba Phule", "Satyashodhak Samaj; <i>Gulamgiri</i>"],
  ["Sir Syed Ahmad Khan", "Aligarh Movement; MAO College"], ["Sree Narayana Guru", "SNDP Yogam, Kerala"],
  ["E.V. Ramasamy 'Periyar'", "Self-Respect Movement"], ["B.R. Ambedkar", "Mahad Satyagraha; Poona Pact; chief architect of the Constitution"],
  ["Henry Derozio", "Young Bengal movement"], ["Behramji Malabari", "Age of Consent Act 1891"])
+ h("Freedom fighters")
+ table(["Person", "Known for"],
  ["Dadabhai Naoroji", "Drain Theory; 'Grand Old Man of India'"], ["Surendranath Banerjee", "Indian Association; 'Rashtraguru'"],
  ["Gopal Krishna Gokhale", "Moderate leader; Servants of India Society; Gandhi's political guru"],
  ["Bal Gangadhar Tilak", "'Lokmanya'; <i>Kesari</i>; 'Swaraj is my birthright'"], ["Lala Lajpat Rai", "'Punjab Kesari'; died after the Simon protest lathi charge"],
  ["Bipin Chandra Pal", "Extremist leader; <i>Bande Mataram</i> paper"], ["Aurobindo Ghosh", "Alipore case; later a spiritual leader at Pondicherry"],
  ["Mahatma Gandhi", "Satyagraha; NCM, CDM, Quit India"], ["Jawaharlal Nehru", "Lahore 1929 president; first Prime Minister"],
  ["Vallabhbhai Patel", "Kheda, Bardoli; 'Iron Man'; integrated the princely states"], ["Subhas Chandra Bose", "'Netaji'; INA; Azad Hind Government"],
  ["Maulana Abul Kalam Azad", "<i>Al-Hilal</i>; youngest Congress president (1923); first Education Minister"],
  ["Rajendra Prasad", "Champaran; President of the Constituent Assembly; first President of India"],
  ["C.R. Das", "'Deshbandhu'; Swaraj Party"], ["Motilal Nehru", "Swaraj Party; Nehru Report"],
  ["Madan Mohan Malaviya", "'Mahamana'; founded BHU (1916)"], ["C. Rajagopalachari", "'Rajaji'; Vedaranyam salt march; last Governor-General"],
  ["Khan Abdul Ghaffar Khan", "'Frontier Gandhi'; Khudai Khidmatgar"], ["Bhagat Singh", "'Shaheed-e-Azam'; Assembly bomb; hanged 1931"],
  ["Chandrashekhar Azad", "HSRA leader; died at Alfred Park, 1931"], ["Ramprasad Bismil, Ashfaqulla Khan", "Kakori; hanged 1927"],
  ["Surya Sen", "'Masterda'; Chittagong armoury raid"], ["Khudiram Bose", "Muzaffarpur bomb; hanged at 18 (1908)"],
  ["Rash Behari Bose", "Delhi bomb 1912; Indian Independence League in Japan"], ["V.D. Savarkar", "Abhinav Bharat; book on 1857"],
  ["Udham Singh", "Shot Michael O'Dwyer in London (1940)"], ["Alluri Sitarama Raju", "Rampa rebellion"],
  ["Birsa Munda", "'Dharti Aba'; Ulgulan"], ["Muhammad Ali Jinnah", "Muslim League leader; 14 Points; Pakistan"],
  ["Rabindranath Tagore", "'Gurudev'; national anthem; gave up knighthood after Jallianwala"])
+ h("Women in history and the freedom struggle")
+ table(["Person", "Known for"],
  ["Velu Nachiyar", "Queen of Sivaganga; fought the British (1780)"], ["Rani Chennamma", "Kittur (Karnataka); fought the British (1824)"],
  ["Rani Lakshmibai", "Jhansi, 1857"], ["Begum Hazrat Mahal", "Lucknow, 1857"],
  ["Savitribai Phule", "First girls' school in Pune (1848) with Jyotiba Phule"], ["Pandita Ramabai", "Arya Mahila Samaj; Sharada Sadan for widows"],
  ["Annie Besant", "Home Rule League; first woman Congress president (1917)"], ["Bhikaji Cama", "Raised an Indian flag at Stuttgart (1907)"],
  ["Sarojini Naidu", "'Nightingale of India'; first Indian woman Congress president (1925); Dharasana"],
  ["Kasturba Gandhi", "Champaran and other satyagrahas; died in Aga Khan Palace jail (1944)"],
  ["Aruna Asaf Ali", "Hoisted the flag at Gowalia Tank, 1942"], ["Usha Mehta", "Secret Congress Radio, 1942"],
  ["Matangini Hazra", "Shot leading a Quit India march at Tamluk, 1942"], ["Kanaklata Barua", "Assam; killed carrying the flag, 1942"],
  ["Rani Gaidinliu", "Naga leader; title 'Rani' from Nehru"], ["Pritilata Waddedar", "Surya Sen's group, Chittagong"],
  ["Lakshmi Sahgal", "Commanded the INA's Rani of Jhansi Regiment"], ["Kamaladevi Chattopadhyay", "Salt satyagraha; revived handicrafts"])
+ h("Titles and nicknames")
+ table(["Title", "Person"],
  ["Bapu, Mahatma", "M.K. Gandhi"], ["Lokmanya", "Bal Gangadhar Tilak"], ["Netaji", "Subhas Chandra Bose"],
  ["Sardar, Iron Man of India", "Vallabhbhai Patel"], ["Deshbandhu", "C.R. Das"], ["Deenabandhu", "C.F. Andrews"],
  ["Gurudev", "Rabindranath Tagore"], ["Mahamana", "Madan Mohan Malaviya"], ["Punjab Kesari", "Lala Lajpat Rai"],
  ["Sher-e-Punjab", "Maharaja Ranjit Singh"], ["Frontier Gandhi, Badshah Khan", "Khan Abdul Ghaffar Khan"],
  ["Grand Old Man of India", "Dadabhai Naoroji"], ["Nightingale of India", "Sarojini Naidu"], ["Rajaji", "C. Rajagopalachari"],
  ["Loknayak", "Jayaprakash Narayan"], ["Andhra Kesari", "T. Prakasam"], ["Shaheed-e-Azam", "Bhagat Singh"],
  ["Masterda", "Surya Sen"], ["Dharti Aba", "Birsa Munda"], ["Tuti-e-Hind", "Amir Khusrau"], ["Napoleon of India", "Samudragupta"])
+ trap("<b>Punjab Kesari</b> = Lala Lajpat Rai, but <b>Sher-e-Punjab</b> = Ranjit Singh. <b>Deshbandhu</b> = C.R. Das, but <b>Deenabandhu</b> = C.F. Andrews. First woman Congress president = Annie Besant; first <b>Indian</b> woman = Sarojini Naidu.")
)),
]
