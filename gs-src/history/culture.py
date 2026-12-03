from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 8 — Art, Culture and Agriculture"
NAV = "Art, Culture &amp; Agriculture"

SECTIONS = [

S("architecture", "Temples, Caves and Stupas", (
plain("UPSC asks a lot of art and culture; SSC asks 'where is it' and 'who built it'. Learn three temple styles and the famous caves and stupas.")
+ h("Three temple styles")
+ table(["Style", "Region", "Look", "Examples"],
  ["<b>Nagara</b>", "North India", "Curved tower (<b>shikhara</b>) over the shrine; no big boundary wall", "<b>Khajuraho</b> (Chandelas; Kandariya Mahadeva), <b>Konark</b> Sun Temple (Eastern Ganga king Narasimhadeva I, 13th c.), Lingaraja (Bhubaneswar), Jagannath (Puri), Modhera Sun Temple and Dilwara (Solankis)"],
  ["<b>Dravida</b>", "South India", "Pyramid-like tower (<b>vimana</b>); tall gateways (<b>gopurams</b>); big walled courtyards", "Shore Temple, Kailasanatha (Pallavas), <b>Brihadeeswara</b> (Cholas), Meenakshi (Madurai)"],
  ["<b>Vesara</b>", "Deccan", "A mix of the two", "Chalukya temples (Aihole, Pattadakal), Hoysala temples at <b>Belur</b> and <b>Halebidu</b>"])
+ h("Rock-cut caves")
+ table(["Caves", "State", "Remember"],
  ["<b>Barabar</b>", "Bihar", "Oldest rock-cut caves; made by Ashoka for the Ajivikas (Lomas Rishi cave)"],
  ["<b>Ajanta</b>", "Maharashtra", "29 Buddhist caves; famous <b>paintings</b>; 2nd c. BCE – 6th c. CE; Vakataka patronage; UNESCO"],
  ["<b>Ellora</b>", "Maharashtra", "34 caves — <b>Buddhist, Hindu and Jain</b> side by side; <b>Kailasa temple</b> (cave 16, Rashtrakuta Krishna I); UNESCO"],
  ["<b>Elephanta</b>", "Maharashtra (island near Mumbai)", "Shiva caves; the three-faced <b>Maheshmurti</b>; UNESCO"],
  ["Udayagiri–Khandagiri", "Odisha", "Jain caves; <b>Hathigumpha inscription</b> of King <b>Kharavela</b>"],
  ["Udayagiri", "Madhya Pradesh", "Gupta caves; the great Varaha panel"],
  ["Karla, Bhaja, Kanheri", "Maharashtra", "Buddhist chaityas (prayer halls) and viharas (monasteries)"])
+ h("Stupas")
+ ul("<b>Sanchi</b> (MP) — begun by Ashoka; carved gateways (toranas) added later; UNESCO.",
     "<b>Bharhut</b> (MP) — Shunga period.", "<b>Amaravati</b> and <b>Nagarjunakonda</b> (Andhra) — Satavahana / Ikshvaku period.",
     "<b>Dhamek Stupa</b> at Sarnath — Gupta period.")
+ h("Indo-Islamic buildings")
+ table(["Building", "Built by"],
  ["Qutub Minar", "Begun by Qutbuddin Aibak, completed by Iltutmish"], ["Alai Darwaza", "Alauddin Khalji"],
  ["Tughlaqabad", "Ghiyasuddin Tughlaq"], ["Gol Gumbaz (Bijapur)", "Muhammad Adil Shah"], ["Charminar (Hyderabad)", "Muhammad Quli Qutb Shah"],
  ["Humayun's Tomb", "Humayun's widow (Bega Begum)"], ["Buland Darwaza, Fatehpur Sikri", "Akbar"], ["Itimad-ud-Daulah's tomb", "Nur Jahan (first big use of <i>pietra dura</i>)"],
  ["Taj Mahal, Red Fort, Jama Masjid", "Shah Jahan"], ["Bibi ka Maqbara (Aurangabad)", "Azam Shah, son of Aurangzeb"], ["Victoria Memorial (Kolkata)", "British (1921)"])
+ trap("Ellora has Buddhist, Hindu <b>and Jain</b> caves; Ajanta is <b>only Buddhist</b>. The Sun Temple at Konark is in Odisha; Modhera Sun Temple is in Gujarat.")
)),

S("arts", "Dance, Music, Painting and Literature", (
plain("Expect 'which state is this dance / painting from' and 'who is the father of…' questions.")
+ h("Classical dances")
+ table(["Dance", "State"],
  ["Bharatanatyam", "Tamil Nadu"], ["Kathak", "North India (UP)"], ["Kathakali", "Kerala"], ["Mohiniyattam", "Kerala"],
  ["Kuchipudi", "Andhra Pradesh"], ["Odissi", "Odisha"], ["Manipuri", "Manipur"], ["Sattriya", "Assam (recognised in 2000)"])
+ p("The Sangeet Natak Akademi lists these <b>8</b>; the Ministry of Culture also counts <b>Chhau</b> (Odisha, Jharkhand, West Bengal), making 9. The oldest text on dance and drama is Bharata's <b><i>Natya Shastra</i></b>.")
+ h("Music")
+ ul("<b>Purandara Dasa</b> — 'father of Carnatic music'. Carnatic trinity: <b>Tyagaraja, Muthuswami Dikshitar, Syama Sastri</b>.",
     "<b>Amir Khusrau</b> — qawwali; credited by tradition with the sitar and tabla. <b>Tansen</b> — Akbar's court. Dhrupad grew under <b>Raja Man Singh Tomar</b> of Gwalior.")
+ h("Paintings")
+ table(["Painting", "State"],
  ["Madhubani (Mithila)", "Bihar"], ["Warli", "Maharashtra"], ["Pattachitra", "Odisha"], ["Kalamkari", "Andhra Pradesh"],
  ["Gond", "Madhya Pradesh"], ["Tanjore", "Tamil Nadu"], ["Kalighat", "West Bengal"], ["Phad", "Rajasthan"],
  ["Kangra / Pahari", "Himachal Pradesh"], ["Kishangarh (<i>Bani Thani</i>, 'India's Mona Lisa')", "Rajasthan"])
+ p("Mughal painting began when Humayun brought <b>Mir Sayyid Ali</b> and <b>Abdus Samad</b> from Persia; Akbar's studio illustrated the <i>Hamzanama</i>; it peaked under <b>Jahangir</b> (Ustad Mansur painted birds and animals).")
+ h("Books and authors (all periods)")
+ table(["Book", "Author"],
  ["Arthashastra", "Kautilya"], ["Indica", "Megasthenes"], ["Ashtadhyayi", "Panini"], ["Mahabhashya", "Patanjali"],
  ["Buddhacharita", "Ashvaghosha"], ["Harshacharita, Kadambari", "Banabhatta"], ["Mudrarakshasa", "Vishakhadatta"],
  ["Rajatarangini", "Kalhana"], ["Gita Govinda", "Jayadeva"], ["Prithviraj Raso", "Chand Bardai"],
  ["Kitab-ul-Hind", "Al-Biruni"], ["Tarikh-i-Firoz Shahi", "Ziauddin Barani"], ["Rihla", "Ibn Battuta"],
  ["Padmavat", "Malik Muhammad Jayasi"], ["Baburnama", "Babur"], ["Humayun-nama", "Gulbadan Begum"],
  ["Akbarnama, Ain-i-Akbari", "Abul Fazl"], ["Padshahnama", "Abdul Hamid Lahori"],
  ["Anandamath", "Bankim Chandra Chatterjee"], ["Gitanjali (Nobel 1913)", "Rabindranath Tagore"],
  ["Poverty and Un-British Rule in India", "Dadabhai Naoroji"], ["Gita Rahasya", "Bal Gangadhar Tilak"],
  ["Hind Swaraj (1909)", "M.K. Gandhi"], ["Discovery of India", "Jawaharlal Nehru"], ["India Wins Freedom", "Maulana Abul Kalam Azad"],
  ["The Indian Struggle", "Subhas Chandra Bose"], ["Why I Am an Atheist", "Bhagat Singh"], ["Annihilation of Caste", "B.R. Ambedkar"],
  ["Gulamgiri", "Jyotiba Phule"], ["Satyarth Prakash", "Dayanand Saraswati"], ["Unhappy India", "Lala Lajpat Rai"])
)),

S("agri-history", "Agriculture in Indian History (for ICAR / ASRB)", (
plain("ICAR and ASRB papers often add an <b>agriculture flavour</b> to general awareness. These history facts link farming to the topics above — worth 10 minutes of extra revision.")
+ table(["Period", "Agriculture fact"],
  ["Neolithic", "<b>Mehrgarh</b>: earliest wheat and barley farming in the subcontinent. <b>Koldihwa</b> (UP): early evidence of rice"],
  ["Harappan", "First to grow <b>cotton</b>; ploughed field at <b>Kalibangan</b>; toy plough at <b>Banawali</b>; rice husk at <b>Lothal</b>; large granaries"],
  ["Later Vedic", "<b>Iron ploughshares</b> help clear and farm the Ganga plains"],
  ["Gupta", "Land grants; land measures <b>kulyavapa</b>, <b>dronavapa</b>"],
  ["Chola", "Irrigation tanks; Karikala's <b>Kallanai</b> (Grand Anicut) on the Kaveri"],
  ["Delhi Sultanate", "Alauddin: revenue fixed by <b>measuring</b> land. Muhammad bin Tughlaq: <b>Diwan-i-Amir-Kohi</b> (agriculture department). Firoz Shah: <b>canals</b> from the Yamuna and Sutlej"],
  ["Mughal", "Sher Shah's land survey; Todar Mal's <b>Zabti / Dahsala</b> (average produce of 10 years); <b>Ain-i-Akbari</b> lists crops and prices"],
  ["British", "Permanent Settlement, Ryotwari, Mahalwari; forced <b>indigo</b> (Indigo revolt 1859–60, Champaran 1917); commercialisation of crops; famines (Bengal 1770, 1943)"],
  ["Peasant struggles", "Kheda (1918), Bardoli (1928), Tebhaga (1946), Telangana (1946–51); All India Kisan Sabha (1936)"])
+ h("Institutions")
+ ul("<b>Imperial Agricultural Research Institute</b> at <b>Pusa, Bihar (1905)</b>; moved to New Delhi in 1936 — today's <b>IARI</b> ('Pusa Institute').",
     "<b>Royal Commission on Agriculture</b> (1926–28), chaired by <b>Lord Linlithgow</b>.",
     "Its report led to the <b>Imperial Council of Agricultural Research</b> on <b>16 July 1929</b> — today's <b>ICAR</b> (renamed after independence).",
     "<b>Grow More Food</b> campaign (1943) after the Bengal famine.",
     "After independence: <b>Green Revolution</b> in the late 1960s — high-yielding wheat from <b>Norman Borlaug</b>; <b>M.S. Swaminathan</b> called the father of India's Green Revolution.")
+ key("ICAR = 16 July 1929, on the Royal Commission on Agriculture's advice (Linlithgow). IARI began at Pusa (Bihar) in 1905.")
)),
]
