from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 3 — Medieval India"
NAV = "Medieval India"

SECTIONS = [

S("early-medieval", "Arabs, Ghaznavids, Ghurids and the Rajputs (712–1206)", (
plain("From the 8th century, Rajput clans ruled much of north India in small, rival kingdoms. Turkish raiders from Afghanistan first came to <b>loot</b> (Mahmud of Ghazni), then to <b>rule</b> (Muhammad Ghori). Ghori's victory in 1192 opened the door to the Delhi Sultanate.")
+ table(["Year", "Event"],
  ["<b>712</b>", "<b>Muhammad bin Qasim</b> (Arab) conquers <b>Sindh</b>, defeating Raja Dahir."],
  ["1000–1027", "<b>Mahmud of Ghazni</b> — 17 raids. Looted the <b>Somnath</b> temple in <b>1025</b>. Scholar <b>Al-Biruni</b> came with him and wrote <i>Kitab-ul-Hind</i> (Tahqiq-i-Hind). Poet <b>Firdausi</b> (<i>Shahnama</i>) was at his court."],
  ["<b>1191</b>", "<b>First Battle of Tarain</b> — <b>Prithviraj Chauhan</b> defeats Muhammad Ghori."],
  ["<b>1192</b>", "<b>Second Battle of Tarain</b> — Ghori wins; Turkish rule begins in north India."],
  ["1194", "<b>Battle of Chandawar</b> — Ghori defeats <b>Jaichand</b> (Gahadavala) of Kannauj."],
  ["c. 1200", "<b>Bakhtiyar Khalji</b> sacks Nalanda and Vikramashila; conquers Bihar and Bengal."])
+ ul("Main Rajput clans: <b>Chauhans</b> (Ajmer, Delhi), Gahadavalas (Kannauj), Paramaras (Malwa — King <b>Bhoja</b>), <b>Chandelas</b> (Bundelkhand — Khajuraho temples), Solankis/Chalukyas (Gujarat).",
     "<i>Prithviraj Raso</i> by <b>Chand Bardai</b> tells Prithviraj's story. <i>Rajatarangini</i> by <b>Kalhana</b> (1148) is the history of Kashmir — the first real history book of India.",
     "<i>Gita Govinda</i> by <b>Jayadeva</b>, court poet of Lakshmana Sena of Bengal.")
+ trap("Prithviraj Chauhan <b>won</b> the first battle of Tarain (1191) and <b>lost</b> the second (1192). Mahmud of Ghazni raided; he did not set up rule in Delhi.")
)),

S("sultanate", "The Delhi Sultanate (1206–1526)", (
plain("Five dynasties ruled from Delhi for 320 years. A handy order to remember: <b>S-K-T-S-L</b> — <b>S</b>lave, <b>K</b>halji, <b>T</b>ughlaq, <b>S</b>ayyid, <b>L</b>odi.",
      analogy="Like five relay teams passing the same baton (Delhi). Each new team usually grabbed it by force.")
+ table(["Dynasty", "Years", "Founder"],
  ["Slave (Mamluk / Ilbari)", "1206–1290", "Qutbuddin Aibak"], ["Khalji", "1290–1320", "Jalaluddin Khalji"],
  ["Tughlaq", "1320–1414", "Ghiyasuddin Tughlaq"], ["Sayyid", "1414–1451", "Khizr Khan"], ["Lodi (first Afghans)", "1451–1526", "Bahlul Lodi"])
+ h("Key rulers")
+ table(["Ruler", "Remember for"],
  ["<b>Qutbuddin Aibak</b> (1206–10)", "Called <i>Lakh Bakhsh</i> (giver of lakhs). Began the <b>Qutub Minar</b>; built the Quwwat-ul-Islam mosque (Delhi) and Adhai Din ka Jhonpra (Ajmer). Died falling from his horse playing polo (chaugan) at Lahore."],
  ["<b>Iltutmish</b> (1211–36)", "Real founder; made <b>Delhi</b> the capital. Started the <b>iqta</b> system, the silver <b>tanka</b> and copper <b>jital</b>. Formed the <b>Chahalgani</b> ('the Forty' nobles). Completed the Qutub Minar. Recognised by the Abbasid Caliph (1229)."],
  ["<b>Razia Sultan</b> (1236–40)", "First and only woman to rule Delhi in this period."],
  ["<b>Balban</b> (1266–87)", "'Blood and iron' policy. Theory of kingship: Sultan as the <b>'shadow of God'</b> (zil-i-ilahi). Introduced <b>sijda</b> and <b>paibos</b> (bowing, kissing the feet). Broke the Chahalgani. Set up the military department <b>Diwan-i-Arz</b>."],
  ["<b>Alauddin Khalji</b> (1296–1316)", "<b>Market control</b> (fixed prices; Shahana-i-Mandi). Standing army paid in cash; <b>dagh</b> (branding horses) and <b>chehra</b> (descriptive roll of soldiers). Land revenue fixed at half the produce after measurement. Southern campaigns by <b>Malik Kafur</b>. Repelled Mongols. Built Alai Darwaza and Siri fort. <b>Amir Khusrau</b> at his court."],
  ["<b>Muhammad bin Tughlaq</b> (1325–51)", "Moved the capital from Delhi to <b>Daulatabad</b> (Devagiri), 1327. <b>Token currency</b> of copper/brass. Raised taxes in the Doab. Set up <b>Diwan-i-Amir-Kohi</b> (agriculture department). Moroccan traveller <b>Ibn Battuta</b> came (1333), served as qazi of Delhi, wrote the <i>Rihla</i>."],
  ["<b>Firoz Shah Tughlaq</b> (1351–88)", "Dug <b>canals</b>; founded Hisar, Firozabad, Jaunpur. Departments of charity (<b>Diwan-i-Khairat</b>) and slaves (Diwan-i-Bandagan). Brought two <b>Ashokan pillars</b> (Topra and Meerut) to Delhi. Wrote <i>Fatuhat-i-Firoz Shahi</i>."],
  ["Timur's invasion (1398)", "Sacked Delhi under Nasiruddin Mahmud Tughlaq; the Sultanate never fully recovered."],
  ["<b>Sikandar Lodi</b> (1489–1517)", "Founded <b>Agra</b> (1504); introduced the <i>gaz-i-Sikandari</i> (measuring yard)."],
  ["<b>Ibrahim Lodi</b> (1517–26)", "Killed by Babur at <b>Panipat, 1526</b> — end of the Sultanate."])
+ h("Words to know")
+ table(["Term", "Meaning"],
  ["Iqta", "Land revenue assignment given to an officer (iqtadar / muqti) instead of salary"],
  ["Kharaj", "Land tax"], ["Jizya", "Tax on non-Muslims"], ["Zakat", "Religious tax on Muslims"],
  ["Diwan-i-Wizarat", "Finance department"], ["Diwan-i-Insha", "Royal correspondence"], ["Diwan-i-Risalat", "Religious affairs / appeals"])
+ h("Writers of the period")
+ ul("<b>Amir Khusrau</b> — 'Tuti-e-Hind' (parrot of India); poet and musician; disciple of Nizamuddin Auliya.",
     "<b>Ziauddin Barani</b> — <i>Tarikh-i-Firoz Shahi</i>. <b>Minhaj-us-Siraj</b> — <i>Tabaqat-i-Nasiri</i>.")
+ trap("Token currency and the capital shift = Muhammad bin <b>Tughlaq</b>, not Alauddin <b>Khalji</b>. Market control = Alauddin Khalji. The Lodis were <b>Afghans</b>; the earlier dynasties were Turks.")
)),

S("vijayanagara", "Vijayanagara and the Bahmani Kingdom", (
plain("In the 14th century two big kingdoms rose in the Deccan: the Hindu <b>Vijayanagara</b> empire south of the Tungabhadra, and the <b>Bahmani</b> sultanate north of it. They fought for two centuries over the rich <b>Raichur doab</b> (between the Krishna and the Tungabhadra).")
+ h("Vijayanagara (1336–1646)")
+ ul("Founded in <b>1336</b> by brothers <b>Harihara I and Bukka</b> (Sangama dynasty), guided by sage <b>Vidyaranya</b>. Capital <b>Hampi</b> on the Tungabhadra (UNESCO site).",
     "Four dynasties: <b>Sangama → Saluva → Tuluva → Aravidu</b>.",
     "<b>Krishnadevaraya</b> (1509–29, Tuluva) — the greatest. Wrote <i>Amuktamalyada</i> in Telugu. Eight poets called the <b>Ashtadiggajas</b> (incl. <b>Allasani Peddana</b>, 'grandfather of Telugu poetry', and <b>Tenali Ramakrishna</b>). Built the Vitthala and Hazara Rama temples.",
     "<b>Battle of Talikota (1565)</b> — the Deccan sultanates (Bijapur, Ahmadnagar, Golconda, Bidar) defeated <b>Rama Raya</b>; Hampi was destroyed.",
     "<b>Nayankara</b> system: military chiefs (nayakas / amara-nayakas) held land in return for troops.")
+ table(["Foreign visitor", "From", "Came during"],
  ["Nicolo de Conti", "Italy", "Deva Raya I"], ["Abdur Razzaq", "Persia", "Deva Raya II"],
  ["Domingo Paes, Fernao Nuniz", "Portugal", "Krishnadevaraya / Achyuta Raya"])
+ h("Bahmani Sultanate (1347–1527)")
+ ul("Founded in <b>1347</b> by <b>Alauddin Hasan Bahman Shah</b> (Hasan Gangu). Capital Gulbarga, later <b>Bidar</b>.",
     "Minister <b>Mahmud Gawan</b> — built a great madrasa at Bidar.",
     "Russian traveller <b>Afanasy Nikitin</b> visited (1469–72).",
     "Broke into <b>five sultanates</b>: Bijapur (Adil Shahi — <b>Gol Gumbaz</b>), Ahmadnagar (Nizam Shahi), Golconda (Qutb Shahi — <b>Charminar</b>, 1591), Bidar (Barid Shahi), Berar (Imad Shahi).")
+ trap("Talikota (1565) is also called Rakshasa-Tangadi. It was Rama Raya who lost — Krishnadevaraya had died in 1529. Berar did not join the alliance.")
)),

S("bhakti-sufi", "Bhakti and Sufi Movements; the Sikh Gurus", (
plain("<b>Bhakti</b> means loving devotion to one god, without caste barriers or costly rituals. It began with Tamil saints (6th–9th c.) and spread north by the 15th–16th c. <b>Sufism</b> is the mystical, love-centred side of Islam. Both preached equality and used local languages, so ordinary people joined in.")
+ h("South Indian beginnings")
+ ul("<b>Alvars</b> (12, devotees of Vishnu; <b>Andal</b> the only woman) and <b>Nayanars</b> (63, devotees of Shiva).",
     "<b>Adi Shankaracharya</b> (8th c.) — <b>Advaita</b> (non-dualism); four mathas: Sringeri, Dwarka, Puri, Joshimath (Badrinath).",
     "<b>Ramanuja</b> — Vishishtadvaita. <b>Madhvacharya</b> — Dvaita. <b>Nimbarka</b> — Dvaitadvaita. <b>Vallabhacharya</b> — Shuddhadvaita (Pushti Marga).",
     "<b>Basavanna</b> (12th c., Karnataka) — Lingayat / Virashaiva movement; Anubhava Mantapa.")
+ h("North and east India")
+ table(["Saint", "Region", "Remember"],
  ["Ramananda", "Varanasi", "Took disciples from all castes, incl. Kabir and Ravidas"],
  ["<b>Kabir</b>", "Varanasi", "Nirguna bhakti (formless god); <i>dohas</i>; <i>Bijak</i>"],
  ["<b>Guru Nanak</b> (1469–1539)", "Punjab", "Founder of Sikhism; born at Talwandi (Nankana Sahib)"],
  ["<b>Chaitanya Mahaprabhu</b>", "Bengal", "Krishna bhakti through <i>kirtan</i>; Gaudiya Vaishnavism"],
  ["<b>Mirabai</b>", "Rajasthan (Mewar)", "Devotee of Krishna; guru Ravidas"],
  ["<b>Surdas</b>", "Agra region", "<i>Sursagar</i>; disciple of Vallabhacharya"],
  ["<b>Tulsidas</b>", "Varanasi", "<i>Ramcharitmanas</i> in Awadhi (Akbar's time)"],
  ["<b>Shankaradeva</b>", "Assam", "Ekasarana dharma; <i>namghar</i>; Sattriya dance"],
  ["Jnaneshwar, Namdev, Eknath, <b>Tukaram</b>, Ramdas", "Maharashtra", "Jnaneshwari (Marathi commentary on the Gita); Ramdas wrote <i>Dasbodh</i>"],
  ["Dadu Dayal", "Rajasthan", "Founded the Dadu Panth"])
+ h("Sufi orders (silsilas)")
+ table(["Order", "Key saints"],
  ["<b>Chishti</b> (most popular in India)", "<b>Moinuddin Chishti</b> (Ajmer), Qutbuddin Bakhtiyar Kaki (Delhi), <b>Baba Farid</b> (his verses are in the Guru Granth Sahib), <b>Nizamuddin Auliya</b> (Delhi), Salim Chishti (Fatehpur Sikri)"],
  ["Suhrawardi", "Bahauddin Zakariya (Multan)"],
  ["Naqshbandi (orthodox)", "Shaikh Ahmad Sirhindi — opposed Akbar's liberal ideas"],
  ["Qadiri", "Mian Mir (Lahore) — Dara Shikoh was a follower"])
+ p("Sufi words: <b>khanqah</b> (hospice), <b>sama</b> (music session), <b>pir</b> (master), <b>murid</b> (disciple), <b>dargah</b> (shrine at the tomb), <b>urs</b> (death anniversary).")
+ h("The ten Sikh Gurus")
+ table(["Guru", "Remember"],
  ["1. Nanak Dev", "Founder; Kartarpur"], ["2. Angad", "<b>Gurmukhi</b> script"], ["3. Amar Das", "Strengthened langar; manji system"],
  ["4. Ram Das", "Founded <b>Amritsar</b> (Ramdaspur)"], ["5. <b>Arjan Dev</b>", "Compiled the <b>Adi Granth</b> (1604); built Harmandir Sahib; executed by <b>Jahangir</b> (1606)"],
  ["6. Hargobind", "<b>Akal Takht</b>; made the Sikhs a fighting force"], ["7. Har Rai", ""], ["8. Har Krishan", "Youngest guru"],
  ["9. <b>Tegh Bahadur</b>", "Executed by <b>Aurangzeb</b> (1675)"], ["10. <b>Gobind Singh</b>", "Founded the <b>Khalsa</b> (1699, Anandpur Sahib); made the Guru Granth Sahib the eternal guru"])
+ trap("Guru Arjan Dev was executed by <b>Jahangir</b>; Guru Tegh Bahadur by <b>Aurangzeb</b>. Moinuddin Chishti's dargah is in <b>Ajmer</b>; Nizamuddin's is in Delhi.")
)),

S("mughals", "The Mughal Empire (1526–1857)", (
plain("The Mughals ruled from 1526, when <b>Babur</b> won at Panipat, to 1857, when the British exiled <b>Bahadur Shah Zafar</b>. The six 'Great Mughals' (Babur to Aurangzeb, 1526–1707) built a rich, centrally run empire; after 1707 it shrank fast.",
      "Order of the Great Mughals: <b>B-H-A-J-S-A</b> — Babur, Humayun, Akbar, Jahangir, Shah Jahan, Aurangzeb.")
+ table(["Ruler", "Key facts"],
  ["<b>Babur</b> (1526–30)", "<b>Panipat I</b> (1526) vs Ibrahim Lodi — used artillery and the <i>tulughma</i> tactic. <b>Khanwa</b> (1527) vs Rana Sanga; <b>Chanderi</b> (1528) vs Medini Rai; <b>Ghaghra</b> (1529) vs the Afghans. Memoir <i>Tuzuk-i-Baburi</i> (Baburnama) in Turkish."],
  ["<b>Humayun</b> (1530–40, 1555–56)", "Lost to Sher Shah at <b>Chausa</b> (1539) and <b>Kannauj/Bilgram</b> (1540); 15 years in exile; came back in 1555. Died falling from the stairs of his library. Sister <b>Gulbadan Begum</b> wrote <i>Humayun-nama</i>. <b>Humayun's Tomb</b> (built by his widow) — the first garden tomb in India."],
  ["<b>Sher Shah Suri</b> (1540–45)", "Silver <b>rupiya</b> and copper <b>dam</b>; rebuilt the <b>Grand Trunk Road</b> (Sonargaon to Peshawar) with sarais; land measured, <b>patta</b> and <b>qabuliyat</b> (title deed and agreement). Tomb at <b>Sasaram</b>. Died at Kalinjar."],
  ["<b>Akbar</b> (1556–1605)", "<b>Panipat II</b> (1556): Bairam Khan defeated <b>Hemu</b>. Abolished pilgrim tax (1563) and <b>jizya</b> (1564). <b>Haldighati</b> (1576) vs Maharana Pratap. <b>Ibadat Khana</b> (1575) at Fatehpur Sikri; <b>Mahzar</b> (1579); <b>Din-i-Ilahi</b> (1582); policy of <b>Sulh-i-kul</b> (peace with all). <b>Mansabdari</b> (ranks of <i>zat</i> and <i>sawar</i>). Raja Todar Mal's <b>Zabti / Dahsala</b> revenue system (1580). <b>Buland Darwaza</b> after conquering Gujarat."],
  ["<b>Jahangir</b> (1605–27)", "<b>Chain of justice</b>. Wife <b>Nur Jahan</b>. <b>Captain Hawkins</b> (1608) and <b>Sir Thomas Roe</b> (1615, from James I) came for English trade rights. Executed Guru Arjan Dev. Peak of Mughal painting (Ustad Mansur, Abul Hasan). Memoir <i>Tuzuk-i-Jahangiri</i>."],
  ["<b>Shah Jahan</b> (1628–58)", "'Golden age' of Mughal architecture: <b>Taj Mahal</b> (for Mumtaz Mahal; architect Ustad Ahmad Lahauri), <b>Red Fort</b> and <b>Jama Masjid</b> in Delhi (Shahjahanabad), Moti Masjid (Agra), the <b>Peacock Throne</b>. Imprisoned by Aurangzeb in Agra Fort."],
  ["<b>Aurangzeb</b> (1658–1707)", "Won the succession war (Samugarh, 1658, vs <b>Dara Shikoh</b>, who translated 50 Upanishads as <i>Sirr-i-Akbar</i>). Reimposed <b>jizya (1679)</b>. Executed Guru Tegh Bahadur. Conquered Bijapur (1686) and Golconda (1687). <b>Bibi ka Maqbara</b> (Aurangabad) was built by his son. Died at Ahmednagar in 1707."])
+ h("Akbar's Navaratnas (nine gems)")
+ p("<b>Abul Fazl</b> (<i>Akbarnama</i>, <i>Ain-i-Akbari</i>), <b>Faizi</b>, <b>Birbal</b>, <b>Raja Todar Mal</b> (revenue), <b>Raja Man Singh</b> (general), <b>Tansen</b> (music), <b>Abdul Rahim Khan-i-Khanan</b> (translated the Baburnama into Persian), Fakir Aziao-Din and Mulla Do-Piyaza (traditional list). The Mahabharata was translated into Persian as the <i>Razmnama</i>.")
+ h("Later Mughals and decline")
+ ul("<b>Farrukhsiyar's farman (1717)</b> let the East India Company trade duty-free in Bengal — often called the Company's 'Magna Carta'.",
     "The <b>Sayyid brothers</b> were king-makers (1713–20).",
     "<b>Nadir Shah</b> (Persia) defeated <b>Muhammad Shah 'Rangila'</b> at <b>Karnal (1739)</b>; took the Peacock Throne and the Koh-i-Noor.",
     "<b>Ahmad Shah Abdali</b> defeated the Marathas at <b>Panipat III (1761)</b>.",
     "<b>Shah Alam II</b> lost at <b>Buxar (1764)</b> and gave the Diwani of Bengal to the Company (1765).",
     "<b>Bahadur Shah Zafar</b> — last emperor; led the 1857 revolt in name; exiled to Rangoon.")
+ trap("Panipat II (1556) was fought by <b>Bairam Khan</b> for the young Akbar (crowned at 13, aged 14 at the battle), against <b>Hemu</b> (not Sher Shah, who died in 1545). Din-i-Ilahi was 1582, not 1579. Jizya was abolished by Akbar and brought back by Aurangzeb.")
)),

S("marathas", "The Marathas and Other Regional Powers", (
plain("As Mughal power weakened, regional powers rose: the <b>Marathas</b> in the Deccan, the <b>Sikhs</b> in Punjab, and independent nawabs in Bengal, Awadh and Hyderabad. The Marathas came closest to replacing the Mughals, until <b>Panipat III (1761)</b>.")
+ h("Shivaji (1630–80)")
+ ul("Born at <b>Shivneri</b>; parents Shahji Bhonsle and <b>Jijabai</b>. Tutor Dadaji Kondadev; spiritual guide Samarth <b>Ramdas</b>.",
     "Took Torna fort (1646). Killed Bijapur general <b>Afzal Khan</b> (1659). Surprise attack on <b>Shaista Khan</b> (1663). Sacked <b>Surat</b> (1664).",
     "<b>Treaty of Purandar (1665)</b> with Mughal general <b>Jai Singh</b>; escaped from Agra (1666).",
     "Crowned <b>Chhatrapati at Raigad, 1674</b>.",
     "Administration: council of eight ministers, the <b>Ashtapradhan</b> (Peshwa = prime minister). Taxes <b>chauth</b> (1/4) and <b>sardeshmukhi</b> (1/10) from neighbouring areas.")
+ h("After Shivaji: the Peshwas")
+ table(["Peshwa", "Remember"],
  ["Balaji Vishwanath (1713–20)", "First powerful Peshwa"],
  ["<b>Baji Rao I</b> (1720–40)", "Greatest general; won at Palkhed (1728); raided Delhi (1737)"],
  ["<b>Balaji Baji Rao (Nana Saheb)</b> (1740–61)", "Peak of Maratha power; <b>Panipat III (14 Jan 1761)</b> lost to Abdali; Sadashivrao Bhau commanded"],
  ["Madhav Rao I", "Revived Maratha power after Panipat"],
  ["Baji Rao II", "Signed the <b>Treaty of Bassein (1802)</b> — a subsidiary alliance with the British; last Peshwa (1818)"])
+ p("The <b>Maratha confederacy</b>: Peshwa (Pune), Bhonsle (Nagpur), Gaekwad (Baroda), Holkar (Indore), Sindhia (Gwalior).")
+ h("Other regional powers")
+ table(["State", "Remember"],
  ["Bengal", "Murshid Quli Khan → Alivardi Khan → <b>Siraj-ud-Daulah</b> (lost at Plassey, 1757)"],
  ["Awadh", "Saadat Khan; Safdar Jang; Shuja-ud-Daulah (lost at Buxar)"],
  ["Hyderabad", "<b>Nizam-ul-Mulk Asaf Jah</b> (1724)"],
  ["Mysore", "<b>Hyder Ali</b> and <b>Tipu Sultan</b> (4 wars with the British)"],
  ["Punjab", "<b>Maharaja Ranjit Singh</b> — took Lahore (1799); Treaty of Amritsar with the British (1809); Koh-i-Noor"],
  ["Travancore", "<b>Marthanda Varma</b> defeated the Dutch at <b>Colachel (1741)</b>"])
+ trap("Shivaji's coronation was at <b>Raigad</b> (1674); he was born at <b>Shivneri</b>. The Treaty of Purandar was with Jai Singh, not Aurangzeb in person.")
)),
]
