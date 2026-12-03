from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 8 — Network Security"
NAV = "Network Security"

SYM_ASYM_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 262" role="img" aria-label="Top row: symmetric encryption. Plaintext goes into Encrypt with key K, becomes ciphertext, goes into Decrypt with the same key K and comes out as plaintext. Bottom row: asymmetric encryption. The sender encrypts with the receiver's public key; only the receiver's private key can decrypt.">
  <text class="d-accent-text" x="20" y="20">Symmetric: one shared secret key</text>
  <rect class="d-box" x="20" y="34" width="100" height="40" rx="6"/><text class="d-label" x="70" y="59" text-anchor="middle">Plaintext</text>
  <rect class="d-fill-accent" x="170" y="34" width="110" height="40" rx="6"/><rect class="d-box-accent" x="170" y="34" width="110" height="40" rx="6"/><text class="d-label" x="225" y="59" text-anchor="middle">Encrypt</text>
  <rect class="d-box" x="330" y="34" width="120" height="40" rx="6"/><text class="d-mono" x="390" y="59" text-anchor="middle">Ciphertext</text>
  <rect class="d-fill-accent" x="500" y="34" width="110" height="40" rx="6"/><rect class="d-box-accent" x="500" y="34" width="110" height="40" rx="6"/><text class="d-label" x="555" y="59" text-anchor="middle">Decrypt</text>
  <rect class="d-box" x="650" y="34" width="100" height="40" rx="6"/><text class="d-label" x="700" y="59" text-anchor="middle">Plaintext</text>
  <path class="d-line" d="M120 54 L162 54"/><polygon class="d-arrow" points="170,54 162,49 162,59"/>
  <path class="d-line" d="M280 54 L322 54"/><polygon class="d-arrow" points="330,54 322,49 322,59"/>
  <path class="d-line" d="M450 54 L492 54"/><polygon class="d-arrow" points="500,54 492,49 492,59"/>
  <path class="d-line" d="M610 54 L642 54"/><polygon class="d-arrow" points="650,54 642,49 642,59"/>
  <text class="d-mono" x="225" y="96" text-anchor="middle">key K</text>
  <text class="d-mono" x="555" y="96" text-anchor="middle">same key K</text>
  <path class="d-dash" d="M260 92 L510 92"/>
  <text class="d-sub" x="390" y="112" text-anchor="middle">K must reach the receiver secretly beforehand (key-distribution problem)</text>
  <text class="d-accent-text" x="20" y="148">Asymmetric (public key): the receiver's key pair</text>
  <rect class="d-box" x="20" y="162" width="100" height="40" rx="6"/><text class="d-label" x="70" y="187" text-anchor="middle">Plaintext</text>
  <rect class="d-fill-accent" x="170" y="162" width="110" height="40" rx="6"/><rect class="d-box-accent" x="170" y="162" width="110" height="40" rx="6"/><text class="d-label" x="225" y="187" text-anchor="middle">Encrypt</text>
  <rect class="d-box" x="330" y="162" width="120" height="40" rx="6"/><text class="d-mono" x="390" y="187" text-anchor="middle">Ciphertext</text>
  <rect class="d-fill-accent" x="500" y="162" width="110" height="40" rx="6"/><rect class="d-box-accent" x="500" y="162" width="110" height="40" rx="6"/><text class="d-label" x="555" y="187" text-anchor="middle">Decrypt</text>
  <rect class="d-box" x="650" y="162" width="100" height="40" rx="6"/><text class="d-label" x="700" y="187" text-anchor="middle">Plaintext</text>
  <path class="d-line" d="M120 182 L162 182"/><polygon class="d-arrow" points="170,182 162,177 162,187"/>
  <path class="d-line" d="M280 182 L322 182"/><polygon class="d-arrow" points="330,182 322,177 322,187"/>
  <path class="d-line" d="M450 182 L492 182"/><polygon class="d-arrow" points="500,182 492,177 492,187"/>
  <path class="d-line" d="M610 182 L642 182"/><polygon class="d-arrow" points="650,182 642,177 642,187"/>
  <text class="d-mono" x="225" y="224" text-anchor="middle">Bob's PUBLIC key</text>
  <text class="d-mono" x="555" y="224" text-anchor="middle">Bob's PRIVATE key</text>
  <text class="d-sub" x="390" y="250" text-anchor="middle">the public key can be published; the private key never leaves Bob</text>
</svg>
<figcaption>Symmetric encryption uses one key at both ends (fast, but the key must be shared secretly). Asymmetric encryption uses a key pair: what one key locks, only the other key unlocks. Real systems (TLS, PGP) use both: asymmetric to agree a key, symmetric to carry the data.</figcaption>
</figure>
"""

IPSEC_SVG = """<figure class="diagram">
<svg viewBox="0 0 740 350" role="img" aria-label="IPsec packet layouts. Original packet: IP header, TCP header, data. AH transport mode: IP header, AH, TCP, data. ESP transport mode: IP header, ESP header, TCP, data, ESP trailer, ESP authentication, with TCP to trailer encrypted. ESP tunnel mode: new IP header, ESP header, original IP header, TCP, data, ESP trailer, ESP authentication, with the whole original packet encrypted.">
  <text class="d-label" x="20" y="20">Original IP packet</text>
  <rect class="d-box" x="20" y="28" width="110" height="34"/><text class="d-mono" x="75" y="50" text-anchor="middle">IP header</text>
  <rect class="d-box" x="130" y="28" width="110" height="34"/><text class="d-mono" x="185" y="50" text-anchor="middle">TCP/UDP</text>
  <rect class="d-box" x="240" y="28" width="200" height="34"/><text class="d-mono" x="340" y="50" text-anchor="middle">Data</text>

  <text class="d-label" x="20" y="105">AH, transport mode (protocol 51)</text>
  <rect class="d-box" x="20" y="113" width="110" height="34"/><text class="d-mono" x="75" y="135" text-anchor="middle">IP header</text>
  <rect class="d-fill-accent" x="130" y="113" width="70" height="34"/><rect class="d-box-accent" x="130" y="113" width="70" height="34"/><text class="d-accent-text" x="165" y="135" text-anchor="middle">AH</text>
  <rect class="d-box" x="200" y="113" width="110" height="34"/><text class="d-mono" x="255" y="135" text-anchor="middle">TCP/UDP</text>
  <rect class="d-box" x="310" y="113" width="200" height="34"/><text class="d-mono" x="410" y="135" text-anchor="middle">Data</text>
  <text class="d-sub" x="520" y="128">whole packet authenticated</text>
  <text class="d-sub" x="520" y="143">(not encrypted)</text>

  <text class="d-label" x="20" y="190">ESP, transport mode (protocol 50)</text>
  <rect class="d-box" x="20" y="198" width="110" height="34"/><text class="d-mono" x="75" y="220" text-anchor="middle">IP header</text>
  <rect class="d-fill-accent" x="130" y="198" width="80" height="34"/><rect class="d-box-accent" x="130" y="198" width="80" height="34"/><text class="d-accent-text" x="170" y="220" text-anchor="middle">ESP hdr</text>
  <rect class="d-box" x="210" y="198" width="110" height="34"/><text class="d-mono" x="265" y="220" text-anchor="middle">TCP/UDP</text>
  <rect class="d-box" x="320" y="198" width="200" height="34"/><text class="d-mono" x="420" y="220" text-anchor="middle">Data</text>
  <rect class="d-fill-accent" x="520" y="198" width="90" height="34"/><rect class="d-box-accent" x="520" y="198" width="90" height="34"/><text class="d-accent-text" x="565" y="220" text-anchor="middle">ESP trailer</text>
  <rect class="d-fill-accent" x="610" y="198" width="80" height="34"/><rect class="d-box-accent" x="610" y="198" width="80" height="34"/><text class="d-accent-text" x="650" y="220" text-anchor="middle">ESP auth</text>
  <path class="d-line-accent" d="M210 240 L210 246 L610 246 L610 240"/>
  <text class="d-accent-text" x="410" y="262" text-anchor="middle">encrypted (original IP header stays visible)</text>

  <text class="d-label" x="20" y="295">ESP, tunnel mode (VPN gateways)</text>
  <rect class="d-fill-accent" x="20" y="303" width="100" height="34"/><rect class="d-box-accent" x="20" y="303" width="100" height="34"/><text class="d-accent-text" x="70" y="325" text-anchor="middle">New IP hdr</text>
  <rect class="d-fill-accent" x="120" y="303" width="70" height="34"/><rect class="d-box-accent" x="120" y="303" width="70" height="34"/><text class="d-accent-text" x="155" y="325" text-anchor="middle">ESP hdr</text>
  <rect class="d-box" x="190" y="303" width="90" height="34"/><text class="d-mono" x="235" y="325" text-anchor="middle">IP header</text>
  <rect class="d-box" x="280" y="303" width="90" height="34"/><text class="d-mono" x="325" y="325" text-anchor="middle">TCP/UDP</text>
  <rect class="d-box" x="370" y="303" width="160" height="34"/><text class="d-mono" x="450" y="325" text-anchor="middle">Data</text>
  <rect class="d-fill-accent" x="530" y="303" width="90" height="34"/><rect class="d-box-accent" x="530" y="303" width="90" height="34"/><text class="d-accent-text" x="575" y="325" text-anchor="middle">ESP trailer</text>
  <rect class="d-fill-accent" x="620" y="303" width="80" height="34"/><rect class="d-box-accent" x="620" y="303" width="80" height="34"/><text class="d-accent-text" x="660" y="325" text-anchor="middle">ESP auth</text>
  <path class="d-line-accent" d="M190 345 L190 349 L620 349 L620 345"/>
</svg>
<figcaption>Transport mode protects only the <b>payload</b> (host to host). Tunnel mode wraps the <b>whole original packet</b>, including its IP header, inside a new packet (gateway to gateway; the usual site-to-site VPN). In tunnel mode the bracket marks the encrypted part: the entire original packet plus the ESP trailer.</figcaption>
</figure>
"""

DMZ_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="Screened subnet: the Internet connects to firewall 1; behind it is the DMZ with the web server, mail server and public DNS; firewall 2 separates the DMZ from the internal LAN.">
  <rect class="d-box" x="10" y="90" width="100" height="50" rx="24"/><text class="d-label" x="60" y="120" text-anchor="middle">Internet</text>
  <rect class="d-fill-accent" x="150" y="85" width="100" height="60" rx="6"/><rect class="d-box-accent" x="150" y="85" width="100" height="60" rx="6"/>
  <text class="d-label" x="200" y="111" text-anchor="middle">Firewall 1</text><text class="d-sub" x="200" y="129" text-anchor="middle">outer</text>
  <rect class="d-box" x="290" y="15" width="200" height="200" rx="8"/>
  <text class="d-accent-text" x="390" y="36" text-anchor="middle">DMZ (screened subnet)</text>
  <rect class="d-box" x="315" y="50" width="150" height="38" rx="5"/><text class="d-label" x="390" y="73" text-anchor="middle">Web server</text>
  <rect class="d-box" x="315" y="100" width="150" height="38" rx="5"/><text class="d-label" x="390" y="123" text-anchor="middle">Mail server</text>
  <rect class="d-box" x="315" y="150" width="150" height="38" rx="5"/><text class="d-label" x="390" y="173" text-anchor="middle">Public DNS</text>
  <text class="d-sub" x="390" y="206" text-anchor="middle">reachable from outside</text>
  <rect class="d-fill-accent" x="530" y="85" width="100" height="60" rx="6"/><rect class="d-box-accent" x="530" y="85" width="100" height="60" rx="6"/>
  <text class="d-label" x="580" y="111" text-anchor="middle">Firewall 2</text><text class="d-sub" x="580" y="129" text-anchor="middle">inner</text>
  <rect class="d-box" x="665" y="85" width="85" height="60" rx="6"/><text class="d-label" x="707" y="111" text-anchor="middle">Internal</text><text class="d-label" x="707" y="129" text-anchor="middle">LAN</text>
  <path class="d-line" d="M110 115 L142 115"/><polygon class="d-arrow" points="150,115 142,110 142,120"/>
  <path class="d-line" d="M250 115 L282 115"/><polygon class="d-arrow" points="290,115 282,110 282,120"/>
  <path class="d-line" d="M490 115 L522 115"/><polygon class="d-arrow" points="530,115 522,110 522,120"/>
  <path class="d-line" d="M630 115 L657 115"/><polygon class="d-arrow" points="665,115 657,110 657,120"/>
</svg>
<figcaption>A screened subnet. Firewall 1 lets the outside world reach only the public servers in the DMZ (e.g. TCP 80/443 to the web server, 25 to the mail server, 53 to DNS). Firewall 2 lets almost nothing from the DMZ into the internal LAN. If a DMZ server is hacked, the attacker still faces a second wall. A cheaper design uses one "three-legged" firewall with three interfaces (outside, DMZ, inside).</figcaption>
</figure>
"""

SECTIONS = [

S("n-sec", "Security Goals, Services and Kinds of Attack", (
plain("<b>Network security</b> means keeping data <b>secret</b> from people who should not read it, <b>unchanged</b> on its way, and <b>available</b> when it is needed, and being sure <b>who</b> is on the other end. Every security tool (encryption, hashing, firewalls, passwords) serves one or more of these goals.",
      "A <b>vulnerability</b> is a weakness (an unpatched bug, a weak password). A <b>threat</b> is something that could use it (a hacker, a worm). An <b>exploit</b> is the actual code or trick that uses it. <b>Risk</b> is the chance and cost of harm: risk ≈ threat × vulnerability × impact. A <b>countermeasure</b> (control) reduces risk.",
      analogy="A bank locker: only you can open it (confidentiality), nobody can swap the jewellery inside (integrity), the bank is open when you need it (availability), and the clerk checks your ID before letting you in (authentication).")
+ h("The CIA triad")
+ table(["Goal", "Meaning", "Attack that breaks it", "Tools that protect it"],
  ["<b>Confidentiality</b>", "Only authorised people can read the data", "Interception, eavesdropping, sniffing, traffic analysis", "Encryption, access control"],
  ["<b>Integrity</b>", "Data is not changed (accidentally or on purpose) without being noticed", "Modification, tampering, MITM", "Hash, MAC/HMAC, digital signature"],
  ["<b>Availability</b>", "Systems and data are usable when needed", "Interruption, DoS/DDoS, ransomware", "Redundancy, backups, load balancing, DDoS protection"])
+ ul("The opposite of CIA is sometimes called <b>DAD</b>: Disclosure, Alteration, Destruction (Denial).",
     "Extra goals added to CIA: <b>authentication</b> (proving identity), <b>authorisation</b> (what you may do), <b>accounting / auditing</b> (recording what you did) — together <b>AAA</b> — and <b>non-repudiation</b> (the sender cannot later deny sending; given by a <b>digital signature</b>).",
     "The <b>Parkerian hexad</b> adds possession (control), authenticity and utility to CIA (six elements).")
+ h("Authentication factors")
+ table(["Factor", "Examples"],
  ["Something you <b>know</b>", "Password, PIN, security question"],
  ["Something you <b>have</b>", "OTP on a phone, smart card, hardware token, SIM"],
  ["Something you <b>are</b>", "Fingerprint, iris, face (biometrics; Aadhaar uses fingerprint and iris)"],
  ["Somewhere you are / something you do", "Location, typing rhythm (sometimes counted as extra factors)"])
+ p("<b>Two-factor / multi-factor authentication (2FA/MFA)</b> needs factors of <b>different kinds</b>. A password plus a PIN is still one factor (both are 'know'); a card plus a PIN at an ATM is two factors.")
+ h("Four classic threats to a message (Stallings)")
+ table(["Threat", "What happens", "Goal attacked"],
  ["<b>Interruption</b>", "The message never arrives (cable cut, DoS)", "Availability"],
  ["<b>Interception</b>", "Someone secretly reads it", "Confidentiality"],
  ["<b>Modification</b>", "Someone changes it on the way", "Integrity"],
  ["<b>Fabrication</b>", "Someone creates a fake message in another's name", "Authenticity"])
+ h("Passive versus active attacks")
+ table(["", "Passive attack", "Active attack"],
  ["What the attacker does", "Only <b>watches or listens</b>; nothing is changed", "<b>Changes</b>, injects, replays or blocks data"],
  ["Types (X.800)", "<b>Release of message contents</b> (reading it); <b>traffic analysis</b> (studying who talks to whom, how often, how much — works even on encrypted traffic)", "<b>Masquerade</b> (pretending to be someone), <b>replay</b> (re-sending a captured message), <b>modification</b> of messages, <b>denial of service</b>"],
  ["Detection", "Very hard (nothing changes)", "Easier to detect"],
  ["Main defence", "<b>Prevent</b> it (encryption, padding)", "<b>Detect and recover</b> (it is hard to prevent fully)"],
  ["Example", "Sniffing Wi-Fi traffic with Wireshark", "ARP spoofing, SYN flood, session hijacking"])
+ h("X.800: the OSI security architecture (ITU-T, 1991)")
+ p("X.800 defines <b>security attacks</b> (above), <b>security services</b> (what protection is offered) and <b>security mechanisms</b> (how it is done).")
+ table(["X.800 service", "Sub-types / meaning"],
  ["<b>Authentication</b>", "<b>Peer-entity</b> authentication (for a connection) and <b>data-origin</b> authentication (for connectionless data)"],
  ["<b>Access control</b>", "Stop unauthorised use of a resource"],
  ["<b>Data confidentiality</b>", "Connection, connectionless, selective-field, and <b>traffic-flow</b> confidentiality"],
  ["<b>Data integrity</b>", "With or without recovery; connection, connectionless, selective-field"],
  ["<b>Non-repudiation</b>", "Proof of <b>origin</b> (sender cannot deny) and proof of <b>destination / delivery</b> (receiver cannot deny)"],
  ["Availability", "Added as a service property in X.800 / RFC 4949"])
+ table(["Specific mechanisms (used inside one layer)", "Pervasive mechanisms (not tied to one layer)"],
  ["Encipherment, digital signature, access control, data integrity, authentication exchange, <b>traffic padding</b>, routing control, <b>notarisation</b> (a trusted third party)", "Trusted functionality, security label, event detection, security audit trail, security recovery"])
+ h("Security principles worth knowing")
+ ul("<b>Least privilege</b>: give each user or program only the rights it needs.",
     "<b>Defence in depth</b>: several layers of protection (firewall + IDS + antivirus + encryption), so one failure is not fatal.",
     "<b>Separation of duties</b>: no single person controls a whole critical task.",
     "<b>Fail-safe defaults</b>: deny unless explicitly allowed (the 'implicit deny' at the end of a firewall ACL).",
     "<b>Zero trust</b>: 'never trust, always verify' — no device is trusted just because it is inside the office network.",
     "<b>Kerckhoffs's principle</b>: a cipher must stay secure even if everything except the <b>key</b> is public. 'Security through obscurity' is weak.")
+ h("Access-control models")
+ table(["Model", "Who decides", "Example"],
  ["<b>DAC</b> — Discretionary", "The <b>owner</b> of the file", "Windows/Unix file permissions"],
  ["<b>MAC</b> — Mandatory", "The <b>system</b>, using security labels (Top Secret, Secret …)", "Military systems, SELinux"],
  ["<b>RBAC</b> — Role-based", "Rights attached to <b>roles</b>; users get roles", "'Clerk', 'Manager' in a bank application"],
  ["<b>ABAC</b> — Attribute-based", "Rules on attributes (time, place, department)", "'Allow only from office IPs, 9 am–6 pm'"])
+ ul("<b>Bell–LaPadula</b> (confidentiality): <b>no read up, no write down</b>.",
     "<b>Biba</b> (integrity): <b>no read down, no write up</b> — the mirror image.")
+ h("Where each security protocol works")
+ table(["Layer", "Security protocols / tools"],
  ["Application", "PGP, S/MIME (email), HTTPS, SSH, DNSSEC, Kerberos"],
  ["Transport", "<b>SSL/TLS</b>, DTLS (TLS for UDP)"],
  ["Network", "<b>IPsec</b> (AH, ESP), packet-filter firewalls"],
  ["Data link", "802.1X, WPA2/WPA3, MACsec (802.1AE), PPP PAP/CHAP, port security"],
  ["Physical", "Locks, guards, shielded cables, fibre (hard to tap)"])
+ h("Indian cyber law and agencies (often asked in PSU papers)")
+ table(["Item", "Fact"],
  ["<b>Information Technology Act, 2000</b>", "In force <b>17 October 2000</b>; gives legal recognition to electronic records and <b>digital signatures</b>; amended in <b>2008</b> (added electronic signatures, Sections 66A–66F, 70B)"],
  ["Section 43 / 66", "43: damage to a computer (civil compensation); 66: computer-related offences (hacking)"],
  ["Sections 66C, 66D, 66F", "66C identity theft; 66D cheating by personation (phishing); <b>66F cyber terrorism</b> (up to life imprisonment)"],
  ["Section 66A", "Offensive messages; <b>struck down by the Supreme Court in 2015</b> (Shreya Singhal case)"],
  ["<b>CERT-In</b>", "Indian Computer Emergency Response Team, set up <b>2004</b>, under MeitY; Section <b>70B</b>; national nodal agency for cyber incidents (2022 rule: report incidents within <b>6 hours</b>)"],
  ["<b>NCIIPC</b>", "National Critical Information Infrastructure Protection Centre, Section <b>70A</b>, under NTRO"],
  ["<b>CCA</b>", "Controller of Certifying Authorities, Section 17; licenses CAs (see [[n-asym]])"],
  ["Data protection", "<b>Digital Personal Data Protection Act, 2023</b>"],
  ["Policy", "National Cyber Security Policy <b>2013</b>"])
+ trap("<b>Traffic analysis is passive</b> even though the attacker learns something — nothing is changed. <b>Replay is active</b> even though the attacker sends an unchanged copy. <b>Encryption gives confidentiality, not non-repudiation</b>: non-repudiation needs a <b>digital signature</b>. Password + PIN is <b>not</b> two-factor. Passive attacks are <b>prevented</b>; active attacks are mostly <b>detected</b>.")
+ key("CIA = Confidentiality (encryption), Integrity (hash/MAC/signature), Availability (redundancy; attacked by DoS). AAA = authentication, authorisation, accounting. Non-repudiation → digital signature. Passive = release of message contents + traffic analysis (hard to detect, prevent with encryption); active = masquerade, replay, modification, DoS. X.800 (ITU-T) five services: authentication (peer-entity, data-origin), access control, confidentiality, integrity, non-repudiation (origin, destination). Interruption→availability, interception→confidentiality, modification→integrity, fabrication→authenticity. Three factors: know/have/are. Bell–LaPadula no read up/no write down; Biba the reverse. IT Act 2000 (17 Oct 2000, amended 2008); CERT-In 2004 (Sec 70B); NCIIPC Sec 70A; 66A struck down 2015; DPDP Act 2023.", "Most likely to be asked")
)),

S("n-crypto", "Cryptography Basics and Classical Ciphers", (
plain("<b>Cryptography</b> is the art of scrambling a message so that only the intended reader can unscramble it. The readable message is the <b>plaintext</b>; the scrambled form is the <b>ciphertext</b>; turning one into the other is <b>encryption</b>; going back is <b>decryption</b>. The method is the <b>cipher</b> (algorithm) and the secret that controls it is the <b>key</b>.",
      "<b>Cryptanalysis</b> is breaking ciphers without the key. <b>Cryptology</b> = cryptography + cryptanalysis. <b>Steganography</b> is different: it <b>hides the fact</b> that a message exists (e.g. inside the pixels of a photo) instead of scrambling it.",
      analogy="A cipher is a lock design and the key is your own key. Everyone may know how the lock is built (Kerckhoffs's principle); what keeps your house safe is that only you hold the key.")
+ h("Key terms")
+ table(["Term", "Meaning"],
  ["<b>Substitution</b> cipher", "Each letter is <b>replaced</b> by another (Caesar, Vigenère, Playfair). Letters change; positions stay"],
  ["<b>Transposition</b> cipher", "Letters are <b>rearranged</b> (rail fence, columnar). Letters stay the same; positions change, so letter frequencies are unchanged"],
  ["<b>Product</b> cipher", "Several rounds of substitution + transposition (DES, AES)"],
  ["Monoalphabetic", "One fixed substitution alphabet for the whole message"],
  ["Polyalphabetic", "The substitution changes from letter to letter (Vigenère); hides letter frequencies better"],
  ["Key space", "Number of possible keys; a brute-force attack tries them all"],
  ["<b>Unconditionally secure</b>", "Cannot be broken even with unlimited computing power — only the <b>one-time pad</b>"],
  ["<b>Computationally secure</b>", "Breaking it costs more (time or money) than the information is worth — all practical ciphers"])
+ h("Types of cryptanalytic attack (by what the attacker has)")
+ table(["Attack", "Attacker knows", "Strength"],
  ["Ciphertext-only", "Only ciphertext", "Weakest position for the attacker (hardest attack)"],
  ["Known-plaintext", "Some plaintext–ciphertext pairs", ""],
  ["Chosen-plaintext", "Can get chosen plaintexts encrypted", "Typical against public-key systems (anyone can encrypt)"],
  ["Chosen-ciphertext", "Can get chosen ciphertexts decrypted", ""],
  ["Brute force", "Tries every key", "Average effort = half the key space"])
+ h("1. Caesar (shift) cipher")
+ p("Replace each letter by the one <b>k</b> places later, wrapping Z round to A. Number the letters A = 0 … Z = 25. Encryption C = (P + k) mod 26; decryption P = (C − k) mod 26. Julius Caesar used k = 3. <b>ROT13</b> is a Caesar shift of 13 (encrypting twice gives back the original).")
+ example("Encrypt HELLO with k = 3. H(7)+3 = 10 = K; E(4)+3 = 7 = H; L(11)+3 = 14 = O; L → O; O(14)+3 = 17 = R. Ciphertext <b>KHOOR</b>. "
          "Longer: MEET ME AFTER THE TOGA PARTY → <b>PHHW PH DIWHU WKH WRJD SDUWB</b>. "
          "Decrypt KHOOR with k = 3: subtract 3 from each letter → HELLO. Wrap-around: X(23)+3 = 26 mod 26 = 0 = A. "
          "Only <b>25</b> useful keys (k = 1 … 25), so brute force is trivial.", "Worked example")
+ h("2. Monoalphabetic (general substitution) cipher")
+ p("Any rearrangement of the alphabet can be the key, e.g. A→Q, B→W, C→E … The key space is <b>26! ≈ 4 × 10<sup>26</sup> ≈ 2<sup>88</sup></b>, far too many to try, yet it is easily broken by <b>frequency analysis</b>: in English E is the most common letter (then T, A, O, I, N), and the most common ciphertext letter probably stands for E. Every monoalphabetic cipher keeps the letter frequencies of the plaintext.")
+ h("3. Vigenère cipher (polyalphabetic)")
+ p("Write a keyword repeatedly over the plaintext and add each key letter to the plaintext letter below it: C<sub>i</sub> = (P<sub>i</sub> + K<sub>i</sub>) mod 26; decryption P<sub>i</sub> = (C<sub>i</sub> − K<sub>i</sub>) mod 26. The same plaintext letter can become different ciphertext letters, which flattens the frequencies. It is broken by finding the key length (Kasiski test, index of coincidence) and then solving each position as a Caesar cipher. If the key is as long as the message and is the message itself shifted (or earlier plaintext), it is an <b>autokey</b> cipher.")
+ example("Plaintext ATTACKATDAWN, key LEMON.<br>"
          "Key repeated: L E M O N L E M O N L E.<br>"
          "A(0)+L(11) = 11 = L; T(19)+E(4) = 23 = X; T(19)+M(12) = 31 mod 26 = 5 = F; A(0)+O(14) = 14 = O; C(2)+N(13) = 15 = P; K(10)+L(11) = 21 = V; and so on.<br>"
          "Ciphertext: <b>LXFOPVEFRNHR</b>. The four A's became L, O, E and N — the same plaintext letter gives different ciphertext letters. "
          "Decryption subtracts the key letters and gives back ATTACKATDAWN.", "Worked example")
+ h("4. Playfair cipher (digraph substitution)")
+ p("Uses a <b>5 × 5</b> letter square built from a keyword (I and J share one cell). Encrypt <b>two letters at a time</b>. Rules: (1) split the plaintext into pairs; if a pair has two equal letters, put a filler <b>X</b> between them; if one letter is left at the end, add X. (2) Same <b>row</b> → take the letter to the <b>right</b> of each (wrapping). (3) Same <b>column</b> → take the letter <b>below</b> each (wrapping). (4) Otherwise they form a <b>rectangle</b> → take the letter in the <b>same row, other corner</b>. Invented by Charles Wheatstone (1854), named after Lord Playfair.")
+ table(["col 1", "col 2", "col 3", "col 4", "col 5"],
  ["M", "O", "N", "A", "R"],
  ["C", "H", "Y", "B", "D"],
  ["E", "F", "G", "I/J", "K"],
  ["L", "P", "Q", "S", "T"],
  ["U", "V", "W", "X", "Z"])
+ example("Key MONARCHY (square above: the keyword letters first, then the rest of the alphabet without repeats). Plaintext INSTRUMENTS.<br>"
          "Pairs: IN ST RU ME NT SX (an X is added to complete the last pair).<br>"
          "IN: rectangle (I is in row 3, N in row 1) → I takes row 3 under N's column = G, N takes row 1 under I's column = A → <b>GA</b>. ST: same row (row 4) → letters to the right: S→T, T→L (wrap) → <b>TL</b>. "
          "RU: rectangle → <b>MZ</b>. ME: same column (column 1) → letters below: M→C, E→L → <b>CL</b>. NT: rectangle → <b>RQ</b>. SX: same column (column 4) → S→X, X→A (wrap to top) → <b>XA</b>.<br>"
          "Ciphertext: <b>GATLMZCLRQXA</b>. Another: BALLOON → BA LX LO ON (an X split the double L) → <b>IB SU PM NA</b>.", "Worked example")
+ h("5. Rail fence cipher (transposition)")
+ p("Write the message in a zig-zag over <b>n</b> rails (rows), then read row by row.")
+ example("MEETMEAFTERTHEPARTY with 2 rails: row 1 takes letters 1, 3, 5 … = MEMATRHPRY; row 2 takes letters 2, 4, 6 … = ETEFETEAT. Ciphertext <b>MEMATRHPRYETEFETEAT</b>.<br>"
          "WEAREDISCOVEREDFLEEATONCE with 3 rails (down–up zig-zag): row 1 WECRLTE, row 2 ERDSOEEFEAOC, row 3 AIVDEN → <b>WECRLTEERDSOEEFEAOCAIVDEN</b>.<br>"
          "HELLOWORLD with 3 rails: row 1 HOL, row 2 ELWRD, row 3 LO → <b>HOLELWRDLO</b>.", "Worked example")
+ h("6. Columnar transposition")
+ p("Write the plaintext in rows under a numeric (or word) key, then read the <b>columns</b> in the order given by the key. Pad the last row with fillers. Doing it twice (double transposition) is much stronger.")
+ example("Key 4 3 1 2 5 6 7, plaintext 'attack postponed until two am' padded with xyz:<br>"
          "Rows: ATTACKP / OSTPONE / DUNTILT / WOAMXYZ.<br>"
          "Read column 3 first (key 1): TTNA; then column 4 (key 2): APTM; column 2 (key 3): TSUO; column 1 (key 4): AODW; then columns 5, 6, 7: COIX, KNLY, PETZ.<br>"
          "Ciphertext: <b>TTNAAPTMTSUOAODWCOIXKNLYPETZ</b>.", "Worked example")
+ h("7. One-time pad (Vernam cipher)")
+ p("XOR the message with a <b>truly random key as long as the message</b>, used <b>only once</b>. This is the only <b>unconditionally (perfectly) secure</b> cipher (Shannon proved it). Problems: the key is as long as the data and must be delivered secretly; reusing it breaks it. Example: P = 10110, K = 01101 → C = P ⊕ K = <b>11011</b>; C ⊕ K = 10110 gives P back. Gilbert Vernam (1917) built the XOR machine; Mauborgne added the 'random, once only' rule.")
+ table(["Other classical ciphers", "Idea"],
  ["Atbash", "A↔Z, B↔Y … (reverse alphabet)"],
  ["Affine", "C = (aP + b) mod 26, with gcd(a, 26) = 1 → 12 × 26 = 312 keys"],
  ["<b>Hill</b> cipher", "Multiplies blocks of letters by a key <b>matrix</b> mod 26 (Lester Hill, 1929); broken by known-plaintext"],
  ["Autokey", "Vigenère whose key continues with the plaintext itself"],
  ["Enigma", "German WWII rotor machine (polyalphabetic); broken at Bletchley Park (Turing)"])
+ h("Symmetric versus asymmetric cryptography")
+ SYM_ASYM_SVG
+ table(["", "Symmetric (secret-key, conventional)", "Asymmetric (public-key)"],
  ["Keys", "<b>One</b> shared secret key", "<b>Two</b>: public key + private key per user"],
  ["Speed", "<b>Fast</b> (hundreds to thousands of times faster)", "Slow"],
  ["Key length for 128-bit security", "128 bits", "RSA 3072 bits; ECC 256 bits"],
  ["Main problem", "<b>Key distribution</b>; n(n−1)/2 keys for n users", "Slow; needs certificates to trust public keys"],
  ["Gives", "Confidentiality (and integrity with a MAC)", "Confidentiality, key exchange, <b>digital signatures (non-repudiation)</b>"],
  ["Based on", "Substitution and permutation (rounds)", "Hard maths problems: factoring (RSA), discrete log (DH, ElGamal), elliptic curves (ECC)"],
  ["Examples", "DES, 3DES, AES, Blowfish, IDEA, RC4, ChaCha20", "RSA, Diffie–Hellman, ElGamal, ECC, DSA"],
  ["Typical use", "Bulk data encryption", "Exchanging the symmetric key; signing"])
+ p("In practice both are combined (<b>hybrid encryption</b>): a random symmetric <b>session key</b> encrypts the data, and public-key cryptography protects or agrees that session key. TLS, PGP and S/MIME all work this way.")
+ h("Block cipher versus stream cipher")
+ table(["", "Block cipher", "Stream cipher"],
  ["Works on", "Fixed blocks (DES 64 bits, AES 128 bits)", "One bit or byte at a time"],
  ["How", "Rounds of substitution and permutation", "XORs the data with a pseudo-random <b>keystream</b>"],
  ["Padding", "Needed if the last block is short (in ECB/CBC)", "Not needed"],
  ["Examples", "DES, 3DES, AES, Blowfish, IDEA, RC5, RC6", "<b>RC4</b>, ChaCha20, A5/1 (GSM), Salsa20; any block cipher in CFB/OFB/CTR mode"],
  ["Error propagation", "Can spread within a block (or to the next, in CBC)", "One wrong bit → one wrong bit"])
+ p("Claude Shannon's two design ideas: <b>confusion</b> — make the link between key and ciphertext as complex as possible (done by <b>substitution</b>, S-boxes); <b>diffusion</b> — spread the effect of each plaintext bit over many ciphertext bits (done by <b>permutation</b>/mixing). The <b>avalanche effect</b>: changing one input bit should change about half the output bits.")
+ h("Block-cipher modes of operation")
+ table(["Mode", "How it works", "IV?", "Parallel?", "Effect of a bit error in ciphertext", "Notes"],
  ["<b>ECB</b> — Electronic Codebook", "Each block encrypted on its own: C<sub>i</sub> = E(P<sub>i</sub>)", "No", "Enc and dec", "Only that block garbled", "<b>Same plaintext block → same ciphertext block</b>: leaks patterns (the famous 'ECB penguin'). Use only for tiny data such as one key"],
  ["<b>CBC</b> — Cipher Block Chaining", "C<sub>i</sub> = E(P<sub>i</sub> ⊕ C<sub>i−1</sub>), C<sub>0</sub> = IV", "Yes", "Dec only", "That block garbled + one bit flipped in the next", "Most common classic mode; needs padding"],
  ["<b>CFB</b> — Cipher Feedback", "Encrypt the previous ciphertext, XOR with plaintext (s bits at a time)", "Yes", "Dec only", "Garbles a few following blocks, then self-synchronises", "Turns block cipher into a self-synchronising stream cipher"],
  ["<b>OFB</b> — Output Feedback", "Keystream = repeatedly encrypt the IV; XOR with plaintext", "Yes (never reuse)", "Keystream can be precomputed", "Only that bit", "Synchronous stream cipher; good for noisy channels (satellite)"],
  ["<b>CTR</b> — Counter", "Keystream = E(nonce ‖ counter); XOR with plaintext", "Nonce", "<b>Enc and dec</b>", "Only that bit", "Fast, random access, no padding; basis of <b>GCM</b>"])
+ ul("<b>Padding</b> is needed only in ECB and CBC. CFB, OFB and CTR use only the <b>encryption</b> function of the block cipher, even when decrypting.",
     "<b>Authenticated encryption</b> (AEAD) modes give secrecy + integrity together: <b>GCM</b> (Galois/Counter Mode, used in TLS 1.3, WPA3) and <b>CCM</b> (Counter with CBC-MAC, used in WPA2's CCMP).",
     "XTS mode is used for disk encryption (BitLocker, FileVault).")
+ trap("Transposition <b>keeps</b> letter frequencies; substitution changes the letters. A huge key space (26! for monoalphabetic) does <b>not</b> make a cipher strong — frequency analysis breaks it. The one-time pad is the only <b>perfectly</b> secure cipher, and only if the key is random, as long as the message and never reused. ECB is the mode that shows patterns; CTR is the mode that is fully parallel. Steganography <b>hides</b> a message; cryptography <b>scrambles</b> it. Playfair encrypts <b>pairs</b> of letters in a 5 × 5 grid (I/J together).")
+ key("Plaintext → (encrypt, key) → ciphertext. Substitution (Caesar, mono, Vigenère, Playfair, Hill) vs transposition (rail fence, columnar). Caesar C = (P + k) mod 26, k = 3 classic, 25 keys; ROT13 = shift 13. Mono key space 26! ≈ 2<sup>88</sup>, broken by frequency analysis. Vigenère = polyalphabetic, C<sub>i</sub> = P<sub>i</sub> + K<sub>i</sub>; ATTACKATDAWN + LEMON = LXFOPVEFRNHR. Playfair 5 × 5, digraphs, filler X. One-time pad = only unconditionally secure. Kerckhoffs: only the key is secret. Symmetric = 1 shared key, fast (AES, DES, RC4); asymmetric = public/private pair, slow (RSA, DH, ECC); hybrid in TLS/PGP. Block (AES 128-bit block) vs stream (RC4, ChaCha20, A5/1). Modes: ECB (no IV, leaks patterns), CBC (IV, chaining, dec parallel), CFB, OFB, CTR (parallel, no padding); GCM/CCM = authenticated. Confusion = substitution, diffusion = permutation (Shannon).", "Most likely to be asked")
)),

S("n-symm", "Symmetric Ciphers: DES, 3DES, AES and Others", (
plain("A <b>symmetric</b> cipher uses the <b>same secret key</b> to lock and unlock. Modern symmetric ciphers are <b>block ciphers</b>: they chop data into fixed-size blocks and pass each block through many <b>rounds</b>; each round mixes in a <b>round key</b> (a sub-key made from the main key) and does some substitution (S-boxes) and shuffling.",
      analogy="A symmetric key is like a house key cut in two copies: you and your friend each hold one. It works perfectly, but first you must hand the copy over safely — and if 100 friends each need a private copy with each other, that is a lot of keys.")
+ h("The Feistel structure (used by DES, Blowfish, Twofish …)")
+ ul("Split the block into a left half L and a right half R.",
     "Each round: L<sub>i</sub> = R<sub>i−1</sub>; R<sub>i</sub> = L<sub>i−1</sub> ⊕ F(R<sub>i−1</sub>, K<sub>i</sub>). Only half the block is changed per round; the halves swap.",
     "Big advantage: <b>decryption uses the same circuit</b> with the round keys in <b>reverse order</b>, and the round function F need not be reversible.",
     "AES is <b>not</b> a Feistel cipher: it is a <b>substitution–permutation network (SPN)</b> that changes the whole block every round.")
+ h("DES — Data Encryption Standard")
+ table(["Item", "Value"],
  ["Origin", "IBM's <b>Lucifer</b> (Horst Feistel), modified with the NSA; adopted by the US NBS (now NIST) in <b>1977</b> as FIPS 46"],
  ["Block size", "<b>64 bits</b>"],
  ["Key", "<b>64 bits</b> given, of which <b>8 are parity bits</b> → <b>56-bit effective key</b>"],
  ["Rounds", "<b>16</b> Feistel rounds"],
  ["Round key", "<b>48 bits</b> each, 16 of them (made by shifting the two 28-bit key halves 1 or 2 places and selecting 48 bits)"],
  ["Round function F", "<b>Expansion</b> 32 → 48 bits, XOR with the round key, <b>8 S-boxes</b> (each 6 bits in → 4 bits out, so 48 → 32), then a straight permutation (P-box)"],
  ["Other steps", "Initial permutation (IP) before round 1, final permutation (IP<sup>−1</sup>) after round 16; a 32-bit swap after the last round"],
  ["Only non-linear part", "The <b>S-boxes</b> (DES security rests on them)"],
  ["Weak keys", "4 weak keys (encrypting twice gives back the plaintext) and 12 semi-weak keys (6 pairs)"],
  ["Broken", "56 bits is too short: the EFF 'Deep Crack' machine found a key in <b>56 hours (1998)</b>; with distributed.net in about 22 hours (1999)"])
+ h("Double DES and the meet-in-the-middle attack")
+ p("2DES encrypts twice with two keys: C = E<sub>K2</sub>(E<sub>K1</sub>(P)). The key is 112 bits, but the <b>meet-in-the-middle attack</b> breaks it with about <b>2<sup>57</sup></b> operations (not 2<sup>112</sup>): encrypt P with all 2<sup>56</sup> values of K1 and store the results; decrypt C with all 2<sup>56</sup> values of K2 and look for a match in the middle. 2 × 2<sup>56</sup> = 2<sup>57</sup> work (plus a large table). So 2DES is barely stronger than DES and was never used.")
+ h("Triple DES (3DES, TDEA)")
+ ul("<b>EDE</b> form: C = E<sub>K3</sub>(D<sub>K2</sub>(E<sub>K1</sub>(P))). The middle step is a <b>decryption</b> so that setting K1 = K2 = K3 gives ordinary single DES (backward compatible).",
     "<b>Two-key 3DES</b> (K1 = K3): 112-bit key. <b>Three-key 3DES</b>: 168-bit key, but meet-in-the-middle cuts its effective strength to about <b>112 bits</b>.",
     "48 DES rounds in total, so it is <b>three times slower</b> than DES; block is still 64 bits (a problem for very large data — the 'Sweet32' birthday attack).",
     "Used in banking (ATM PIN blocks) and PGP for years; NIST has now <b>retired</b> it (not allowed for new encryption after 2023).")
+ h("AES — Advanced Encryption Standard")
+ table(["Item", "Value"],
  ["Origin", "<b>Rijndael</b>, by Belgians <b>Joan Daemen and Vincent Rijmen</b>; chosen by NIST in <b>October 2000</b> from 5 finalists (MARS, RC6, Rijndael, Serpent, Twofish); published as <b>FIPS 197 in 2001</b>"],
  ["Block size", "<b>128 bits</b> always (16 bytes, arranged as a 4 × 4 byte 'state' matrix)"],
  ["Key size → rounds", "<b>128 → 10</b>, <b>192 → 12</b>, <b>256 → 14</b>"],
  ["Round keys", "Rounds + 1: 11, 13 or 15 round keys of 128 bits (key expansion makes 44, 52 or 60 words of 32 bits)"],
  ["Structure", "Substitution–permutation network (<b>not Feistel</b>); works on bytes in the field GF(2<sup>8</sup>)"],
  ["Each round", "<b>SubBytes</b> (S-box, the non-linear step) → <b>ShiftRows</b> → <b>MixColumns</b> → <b>AddRoundKey</b> (XOR with the round key)"],
  ["Special cases", "An extra AddRoundKey <b>before</b> round 1; the <b>last round has no MixColumns</b>"],
  ["Use today", "Everywhere: TLS, Wi-Fi (WPA2/WPA3), disk encryption, VPNs; CPUs have AES-NI instructions"])
+ h("Other symmetric ciphers")
+ table(["Cipher", "Type", "Block", "Key", "Rounds", "Notes"],
  ["<b>Blowfish</b>", "Block, Feistel", "64", "32–448 bits", "16", "Bruce Schneier, 1993; free; key-dependent S-boxes; used in <b>bcrypt</b>"],
  ["<b>Twofish</b>", "Block, Feistel", "128", "128/192/256", "16", "Schneier et al.; AES finalist"],
  ["<b>IDEA</b>", "Block", "64", "<b>128</b>", "8.5", "Lai and Massey, 1991; mixes XOR, addition mod 2<sup>16</sup>, multiplication mod 2<sup>16</sup>+1; used in early <b>PGP</b>"],
  ["<b>RC4</b>", "<b>Stream</b>", "—", "40–2048 bits (variable)", "—", "Ron Rivest, 1987; used in <b>WEP</b>, WPA-TKIP, old SSL; now broken and <b>banned in TLS</b> (2015)"],
  ["<b>RC5</b>", "Block", "32/64/128 (variable)", "0–2040 bits", "0–255 (variable)", "Rivest, 1994; data-dependent rotations; fully parameterised"],
  ["<b>RC6</b>", "Block", "128", "128/192/256", "20", "From RC5; AES finalist"],
  ["CAST-128", "Block, Feistel", "64", "40–128", "12 or 16", "Used in PGP"],
  ["Serpent", "Block, SPN", "128", "128/192/256", "32", "AES runner-up, very conservative"],
  ["<b>ChaCha20</b>", "<b>Stream</b>", "—", "256", "20", "D. J. Bernstein; with Poly1305 in TLS 1.3, WireGuard; fast on phones"],
  ["Skipjack", "Block", "64", "80", "32", "NSA, Clipper chip (1993)"],
  ["A5/1, A5/3 (KASUMI)", "Stream / block", "", "64 / 128", "", "GSM and 3G air-interface encryption"])
+ p("Memory aid for 'which ciphers are <b>stream</b>': <b>RC4</b>, <b>ChaCha20/Salsa20</b>, <b>A5/1</b> (and any block cipher in CFB/OFB/CTR mode). RC5 and RC6 are <b>block</b> ciphers despite the 'RC' name.")
+ h("The key-distribution problem and key counts")
+ ul("With symmetric keys, <b>every pair</b> of users needs its own secret key: <b>n(n − 1)/2</b> keys for n users.",
     "With public-key cryptography each user needs only <b>one key pair</b>: <b>n</b> pairs = <b>2n</b> keys in total (n public + n private).",
     "With a <b>Key Distribution Centre (KDC)</b>, each user shares one <b>master key</b> with the KDC (n master keys), and the KDC hands out fresh <b>session keys</b> when two users want to talk (Kerberos works this way, see [[n-tls]]).")
+ example("A company has 100 employees who must all be able to talk privately in pairs.<br>"
          "Symmetric: 100 × 99 / 2 = <b>4,950</b> secret keys.<br>"
          "Asymmetric: 100 key pairs = <b>200</b> keys (100 public, 100 private).<br>"
          "For 10 users: 45 symmetric keys vs 20 asymmetric keys. For 1,000 users: 4,99,500 vs 2,000.<br>"
          "Adding the 101st user means 100 new symmetric keys (one per existing user), but only one new key pair.", "Numerical")
+ example("Brute force on DES: 2<sup>56</sup> ≈ 7.2 × 10<sup>16</sup> keys. At 10<sup>9</sup> keys per second: 7.2 × 10<sup>16</sup> / 10<sup>9</sup> = 7.2 × 10<sup>7</sup> s ≈ 834 days ≈ <b>2.3 years</b> worst case, <b>about 1.1 years on average</b> (half the key space). "
          "AES-128: 2<sup>128</sup> ≈ 3.4 × 10<sup>38</sup> keys → about 1.1 × 10<sup>22</sup> years at the same speed. Each extra key bit <b>doubles</b> the work. "
          "Average number of tries for a k-bit key = 2<sup>k−1</sup>.", "Numerical")
+ example("A password of 8 characters chosen from 62 symbols (a–z, A–Z, 0–9): 62<sup>8</sup> ≈ 2.18 × 10<sup>14</sup> possibilities (about 2.5 days at 10<sup>9</sup> guesses per second). "
          "A 4-digit PIN: 10<sup>4</sup> = 10,000. Six characters from a–z and 0–9: 36<sup>6</sup> ≈ 2.18 × 10<sup>9</sup>. Rule: space = (alphabet size)<sup>length</sup>.", "Numerical")
+ trap("DES key is <b>56</b> bits effective (64 with parity) and block is <b>64</b>; AES block is <b>always 128</b> — only the key (128/192/256) and rounds (10/12/14) change. 2DES gives only about <b>57</b> bits of strength (meet-in-the-middle), not 112. 3DES-EDE uses <b>decrypt</b> in the middle. AES is <b>not</b> Feistel. RC4 is a <b>stream</b> cipher; RC5/RC6 are <b>block</b>. IDEA has a <b>128</b>-bit key with a 64-bit block. Symmetric keys for n users = n(n−1)/2; asymmetric = 2n keys (n pairs) — read whether the question asks for 'keys' or 'key pairs'.")
+ key("DES: 1977, 64-bit block, 56-bit key (+8 parity), 16 Feistel rounds, 48-bit round keys, 8 S-boxes 6→4, expansion 32→48, broken 1998. 2DES: meet-in-the-middle ≈ 2<sup>57</sup>. 3DES: EDE, 2-key 112 bits / 3-key 168 nominal (112 effective), 48 rounds. AES (Rijndael, Daemen–Rijmen, FIPS 197, 2001): block 128; key 128/192/256 → rounds 10/12/14; SubBytes, ShiftRows, MixColumns, AddRoundKey; last round no MixColumns; SPN, not Feistel. Blowfish 64/32–448 (Schneier), Twofish 128, IDEA 64/128 (PGP), RC4 stream (WEP), RC5 variable, RC6 128 (AES finalist), ChaCha20 stream (TLS 1.3). Feistel decryption = same structure, keys reversed. Keys: symmetric n(n−1)/2 (100 users → 4,950), asymmetric 2n (200). Brute force average 2<sup>k−1</sup> tries.", "Most likely to be asked")
)),

S("n-asym", "Public-Key Cryptography: RSA, Diffie–Hellman, Signatures and PKI", (
plain("In <b>public-key (asymmetric)</b> cryptography each person has <b>two keys</b> that work as a pair. The <b>public key</b> is given to everyone; the <b>private key</b> is kept secret. What one key locks, only the other can unlock. It is built on maths problems that are easy one way and very hard the other way (multiplying two big primes is easy; factoring the product is hard).",
      analogy="An open padlock with your name on it. You hand out hundreds of copies of the open padlock (public key). Anyone can snap one shut on a box addressed to you, but only you have the key that opens it (private key).")
+ h("History")
+ ul("<b>1976</b>: Whitfield <b>Diffie and Martin Hellman</b>, 'New Directions in Cryptography' — public-key idea and the DH key exchange.",
     "<b>1977</b>: <b>Rivest, Shamir and Adleman</b> (MIT) — RSA, the first practical public-key encryption and signature system.",
     "1985: ElGamal; 1985: elliptic-curve cryptography (Koblitz and Miller, independently). (British GCHQ — Ellis, Cocks, Williamson — had found similar ideas secretly in the early 1970s.)")
+ h("Which key is used for what")
+ table(["Goal", "Sender uses", "Receiver uses", "Why"],
  ["<b>Confidentiality</b> (secret message to Bob)", "<b>Bob's public key</b> to encrypt", "<b>Bob's private key</b> to decrypt", "Only Bob holds the private key"],
  ["<b>Digital signature</b> (prove Alice wrote it)", "<b>Alice's private key</b> to sign", "<b>Alice's public key</b> to verify", "Only Alice could have made it; anyone can check"],
  ["Both", "Sign with own private key, then encrypt with receiver's public key", "Decrypt with own private key, verify with sender's public key", ""])
+ h("RSA step by step")
+ ol("Choose two large primes <b>p</b> and <b>q</b> (secret).",
     "Compute <b>n = p × q</b> (public; the 'modulus'; its size is the 'key size', e.g. 2048 bits).",
     "Compute <b>φ(n) = (p − 1)(q − 1)</b> (Euler's totient; secret).",
     "Choose the public exponent <b>e</b> with 1 &lt; e &lt; φ(n) and <b>gcd(e, φ(n)) = 1</b> (common choice in practice: 65537).",
     "Find <b>d</b> with <b>e × d ≡ 1 (mod φ(n))</b>, i.e. d is the modular inverse of e (use the extended Euclidean algorithm).",
     "Public key = <b>(e, n)</b>; private key = <b>(d, n)</b>.",
     "Encrypt a message number M (0 ≤ M &lt; n): <b>C = M<sup>e</sup> mod n</b>. Decrypt: <b>M = C<sup>d</sup> mod n</b>.")
+ example("p = 17, q = 11. n = 17 × 11 = <b>187</b>. φ(n) = 16 × 10 = <b>160</b>.<br>"
          "Choose e = 7: gcd(7, 160) = 1 ✓.<br>"
          "<b>Find d by the extended Euclidean algorithm</b>: 160 = 22 × 7 + 6; 7 = 1 × 6 + 1. Work back: 1 = 7 − 6 = 7 − (160 − 22 × 7) = 23 × 7 − 1 × 160. So 7 × 23 ≡ 1 (mod 160) and <b>d = 23</b>. Check: 7 × 23 = 161 = 160 + 1 ✓.<br>"
          "Public key (7, 187); private key (23, 187).<br>"
          "<b>Encrypt M = 88</b>: C = 88<sup>7</sup> mod 187. Repeated squaring: 88<sup>2</sup> = 7744 mod 187 = 77; 88<sup>4</sup> = 77<sup>2</sup> = 5929 mod 187 = 132; 88<sup>7</sup> = 88<sup>4</sup> × 88<sup>2</sup> × 88<sup>1</sup> = 132 × 77 × 88 → 132 × 77 = 10164 mod 187 = 66; 66 × 88 = 5808 mod 187 = <b>11</b>. So <b>C = 11</b>.<br>"
          "<b>Decrypt</b>: M = 11<sup>23</sup> mod 187. 11<sup>1</sup> = 11; 11<sup>2</sup> = 121; 11<sup>4</sup> = 121<sup>2</sup> mod 187 = 55; 11<sup>8</sup> = 55<sup>2</sup> mod 187 = 33; 11<sup>16</sup> = 33<sup>2</sup> mod 187 = 154. "
          "23 = 16 + 4 + 2 + 1, so 11<sup>23</sup> = 154 × 55 × 121 × 11: 154 × 55 mod 187 = 55; 55 × 121 mod 187 = 110; 110 × 11 mod 187 = <b>88</b> ✓. We get the original message back.", "Worked example (Stallings)")
+ example("p = 3, q = 11, e = 7. n = 33, φ = 2 × 10 = 20. d: 7 × d ≡ 1 (mod 20) → 7 × 3 = 21 ≡ 1, so <b>d = 3</b>. "
          "Encrypt M = 5: 5<sup>7</sup> = 78125; 78125 mod 33 = <b>14</b>. Decrypt: 14<sup>3</sup> = 2744; 2744 mod 33 = <b>5</b> ✓.<br>"
          "More 'find d' questions: p = 7, q = 11, e = 13 → φ = 60, d = <b>37</b> (13 × 37 = 481 = 8 × 60 + 1). "
          "p = 5, q = 11, e = 3 → φ = 40, d = <b>27</b> (81 = 2 × 40 + 1); M = 4 gives C = 64 mod 55 = 9. "
          "p = 5, q = 7, e = 5 → φ = 24, d = <b>5</b> (25 = 24 + 1): here d happens to equal e — a valid but insecure choice.", "Numerical (quick MCQ versions)")
+ example("Signing with RSA uses the keys the other way round. With the same keys (e = 7, d = 23, n = 187), Alice signs M = 10: S = M<sup>d</sup> mod n = 10<sup>23</sup> mod 187 = <b>175</b>. "
          "Anyone verifies with the public key: S<sup>e</sup> mod n = 175<sup>7</sup> mod 187 = <b>10</b> = M ✓. In practice Alice signs the <b>hash</b> of the message, not the message itself.", "Worked example")
+ ul("RSA's security rests on the difficulty of <b>factoring</b> n. If n is factored, φ(n) and then d follow at once.",
     "Recommended key size today: at least <b>2048 bits</b> (3072 for long-term use). 512-bit and 768-bit RSA moduli have been factored.",
     "RSA is roughly a thousand times slower than AES, so it encrypts only short things — a session key or a hash.",
     "Plain ('textbook') RSA is deterministic; real use adds random padding (<b>OAEP</b> for encryption, <b>PSS</b> for signatures; PKCS #1).")
+ h("Diffie–Hellman key exchange")
+ p("DH lets two people who have never met <b>agree on a shared secret key over a public channel</b>. It does <b>not</b> encrypt messages itself and does <b>not</b> authenticate anyone. Its security rests on the <b>discrete logarithm problem</b> (given g<sup>a</sup> mod p, finding a is hard).")
+ ol("Publicly agree on a prime <b>p</b> and a generator (primitive root) <b>g</b>.",
     "Alice picks a secret a and sends <b>A = g<sup>a</sup> mod p</b>. Bob picks a secret b and sends <b>B = g<sup>b</sup> mod p</b>.",
     "Alice computes <b>K = B<sup>a</sup> mod p</b>; Bob computes <b>K = A<sup>b</sup> mod p</b>. Both get g<sup>ab</sup> mod p.")
+ example("p = 23, g = 5. Alice's secret a = 6, Bob's secret b = 15.<br>"
          "A = 5<sup>6</sup> mod 23 = 15625 mod 23 = <b>8</b>. B = 5<sup>15</sup> mod 23 = <b>19</b>.<br>"
          "Alice: K = 19<sup>6</sup> mod 23 = <b>2</b>. Bob: K = 8<sup>15</sup> mod 23 = <b>2</b>. Shared key = 2. An eavesdropper sees 23, 5, 8 and 19 but not 6 or 15.<br>"
          "Textbook version (Stallings): q = 353, α = 3, X<sub>A</sub> = 97, X<sub>B</sub> = 233 → Y<sub>A</sub> = 40, Y<sub>B</sub> = 248, shared K = <b>160</b>.", "Worked example")
+ example("<b>Man-in-the-middle on plain DH</b>: Darth sits between them with his own secret c = 3 and sends C = 5<sup>3</sup> mod 23 = 10 to both sides instead of the real values. "
          "Alice computes 10<sup>6</sup> mod 23 = 6 (and Darth computes 8<sup>3</sup> mod 23 = 6 — same key); Bob computes 10<sup>15</sup> mod 23 = 5 (and Darth computes 19<sup>3</sup> mod 23 = 5). "
          "Darth now shares one key with each of them and can read and change everything. Fix: <b>authenticate</b> the DH values with signatures or certificates (as TLS, IKE and SSH do).", "Worked example")
+ ul("<b>Ephemeral DH</b> (DHE, ECDHE): a fresh DH key for every session gives <b>forward secrecy</b> — stealing the server's long-term private key later does not reveal old sessions. TLS 1.3 allows only ephemeral (EC)DH.",
     "DH 'groups' (fixed p and g sizes) are numbered in IPsec/IKE, e.g. group 14 = 2048-bit.")
+ h("ElGamal")
+ p("Encryption scheme (Taher ElGamal, 1985) built on DH. Public key (p, g, y = g<sup>x</sup> mod p), private key x. To encrypt M, pick a random k: c<sub>1</sub> = g<sup>k</sup> mod p, c<sub>2</sub> = M × y<sup>k</sup> mod p. Decrypt: s = c<sub>1</sub><sup>x</sup> mod p, M = c<sub>2</sub> × s<sup>−1</sup> mod p. It is <b>randomised</b> (the same message encrypts differently each time) and the ciphertext is <b>twice</b> as long as the message. The DSA signature is a variant of ElGamal signatures.")
+ example("p = 23, g = 5, private x = 6 → public y = 5<sup>6</sup> mod 23 = 8. Encrypt M = 10 with k = 3: c<sub>1</sub> = 5<sup>3</sup> mod 23 = 10; y<sup>k</sup> = 8<sup>3</sup> mod 23 = 6; c<sub>2</sub> = 10 × 6 mod 23 = <b>14</b>. Ciphertext (10, 14).<br>"
          "Decrypt: s = 10<sup>6</sup> mod 23 = 6; s<sup>−1</sup> mod 23 = 4 (6 × 4 = 24 ≡ 1); M = 14 × 4 mod 23 = 56 mod 23 = <b>10</b> ✓.", "Worked example")
+ h("Elliptic-curve cryptography (ECC)")
+ p("ECC does DH, ElGamal-style encryption and signatures using points on an elliptic curve. Its hard problem (the elliptic-curve discrete log) is much harder per bit, so <b>keys are far smaller</b> for the same strength — ideal for phones, smart cards and IoT. Used in ECDHE (TLS), ECDSA (Bitcoin, TLS certificates), Ed25519 (SSH).")
+ table(["Security level (bits)", "Symmetric", "RSA / DH modulus", "ECC key"],
  ["80", "2-key 3DES", "1024", "160"],
  ["112", "3-key 3DES", "2048", "224"],
  ["128", "AES-128", "3072", "256"],
  ["192", "AES-192", "7680", "384"],
  ["256", "AES-256", "15360", "512"])
+ p("(Values from NIST SP 800-57.)")
+ h("Digital signatures")
+ ol("The sender computes the <b>hash</b> of the message (e.g. SHA-256).",
     "The sender encrypts the hash with her <b>private key</b> — this is the signature — and sends message + signature.",
     "The receiver hashes the received message, decrypts the signature with the sender's <b>public key</b>, and compares the two hashes. Equal → genuine and unchanged.")
+ ul("A signature gives <b>authentication</b>, <b>integrity</b> and <b>non-repudiation</b>. It does <b>not</b> give confidentiality (anyone with the public key can read the signed hash; the message itself travels in clear unless also encrypted).",
     "Signature algorithms: <b>RSA</b>, <b>DSA</b> (Digital Signature Algorithm, part of NIST's <b>DSS</b>, FIPS 186, 1994; signature only, cannot encrypt), <b>ECDSA</b>, EdDSA (Ed25519).",
     "Why sign the hash? It is short and fixed-size, so signing is fast whatever the message length.")
+ h("Digital certificates, CAs and PKI")
+ p("A public key alone does not prove who owns it (that is exactly how the DH man-in-the-middle works). A <b>digital certificate</b> is a small document, <b>signed by a Certifying Authority (CA)</b>, that binds a name (person, website) to a public key. The standard format is <b>X.509</b> (ITU-T; version 3 is used today).")
+ table(["X.509 v3 field", "Meaning"],
  ["Version", "v1, v2 or v3"],
  ["Serial number", "Unique per CA; used in revocation lists"],
  ["Signature algorithm", "e.g. sha256WithRSAEncryption"],
  ["Issuer", "The CA's name"],
  ["Validity", "Not-before and not-after dates"],
  ["Subject", "Owner's name (e.g. CN = www.example.com)"],
  ["Subject public key info", "The owner's <b>public key</b> and its algorithm"],
  ["Extensions (v3)", "Key usage, subject alternative names (SAN), basic constraints (is it a CA?), CRL distribution points"],
  ["CA's signature", "The CA's signature over all the above"])
+ table(["PKI part", "Role"],
  ["<b>Certifying Authority (CA)</b>", "Issues and signs certificates; must be trusted"],
  ["Registration Authority (RA)", "Checks the applicant's identity for the CA"],
  ["<b>Root CA</b>", "Top of the chain; its certificate is <b>self-signed</b> and pre-installed in browsers/OS ('trust store')"],
  ["Intermediate CA", "Signed by the root; signs end-user certificates (chain of trust: root → intermediate → website)"],
  ["<b>CRL</b> (Certificate Revocation List)", "Periodically published list of revoked certificate serial numbers"],
  ["<b>OCSP</b> (Online Certificate Status Protocol)", "Real-time check of one certificate's status; OCSP stapling lets the server attach the answer"],
  ["CSR (PKCS #10)", "Certificate Signing Request a user sends to a CA"],
  ["Repository", "Directory (often LDAP) holding certificates and CRLs"])
+ ul("Certificate types for websites: DV (domain validated), OV (organisation validated), EV (extended validation); wildcard (*.example.com).",
     "PGP uses a <b>web of trust</b> (users sign each other's keys) instead of a CA hierarchy.",
     "File formats: .cer/.crt/.pem (certificate), .pfx/.p12 (PKCS #12: certificate + private key), .p7b (PKCS #7 chain).")
+ h("India: Controller of Certifying Authorities (CCA)")
+ table(["Item", "Fact"],
  ["Law", "<b>IT Act, 2000</b>: Section 3 recognises <b>digital signatures</b> (asymmetric crypto + hash); Section 3A (added 2008) allows other <b>electronic signatures</b> such as Aadhaar eSign"],
  ["<b>CCA</b>", "Appointed under <b>Section 17</b> of the IT Act; under <b>MeitY</b>; licenses and audits CAs"],
  ["<b>RCAI</b>", "<b>Root Certifying Authority of India</b>, run by the CCA; it signs the licensed CAs' certificates, so every Indian DSC chains up to it"],
  ["Licensed CAs (examples)", "eMudhra, (n)Code Solutions, Sify, IDRBT (for banks), NIC (for government), Capricorn and others"],
  ["DSC", "Digital Signature Certificate, usually on a USB crypto token; used for e-filing income tax, MCA company filings, GST, e-tenders. Class 3 is the standard class today (Class 2 was discontinued in 2021); DGFT DSC for foreign-trade filings"],
  ["eSign", "Online electronic signature based on <b>Aadhaar</b> e-KYC (OTP/biometric), offered by eSign Service Providers"])
+ trap("To send a <b>secret</b> message, encrypt with the <b>receiver's public</b> key. To <b>sign</b>, use the <b>sender's private</b> key. A digital signature gives integrity, authentication and non-repudiation but <b>not confidentiality</b>. Diffie–Hellman is a <b>key-exchange</b> method, not an encryption or signature method, and plain DH is open to <b>man-in-the-middle</b>. RSA's hard problem is <b>factoring</b>; DH/ElGamal/DSA rely on <b>discrete logarithms</b>. In RSA, φ(n) = (p−1)(q−1), not pq − 1. DSA can only sign, not encrypt. A root CA certificate is <b>self-signed</b>.")
+ key("RSA (1977): n = pq, φ = (p−1)(q−1), gcd(e, φ) = 1, ed ≡ 1 mod φ, C = M<sup>e</sup> mod n, M = C<sup>d</sup> mod n; p = 17, q = 11, e = 7 → n 187, φ 160, d 23, M 88 → C 11; p = 3, q = 11, e = 7 → d = 3. Security = factoring; use ≥ 2048 bits. DH (1976): A = g<sup>a</sup> mod p, K = B<sup>a</sup> mod p; p = 23, g = 5, a = 6, b = 15 → A 8, B 19, K 2; key exchange only; MITM unless authenticated; discrete log; DHE/ECDHE = forward secrecy. ElGamal: randomised, ciphertext doubles. ECC: 256-bit ≈ RSA 3072 ≈ AES-128. Signature = hash signed with sender's private key; verify with public key; gives integrity + authentication + non-repudiation. DSA/DSS (FIPS 186) signs only. X.509 v3 certificate signed by a CA; CRL / OCSP for revocation; root CA self-signed. India: CCA under Sec 17 IT Act 2000, RCAI is the root, Sec 3 digital signature, Sec 3A e-signature, Aadhaar eSign.", "Most likely to be asked")
)),

S("n-hash", "Hash Functions, MACs and Password Storage", (
plain("A <b>cryptographic hash function</b> takes a message of <b>any length</b> and produces a short <b>fixed-length</b> 'fingerprint' (digest). The same input always gives the same digest; changing a single bit changes about half the digest bits; and you cannot go backwards from the digest to the message. A hash has <b>no key</b>.",
      analogy="A hash is like a person's fingerprint: small, unique enough to identify them, easy to take, and you cannot rebuild the person from it.")
+ h("Properties a cryptographic hash must have")
+ table(["Property", "Meaning", "Brute-force effort for an n-bit hash"],
  ["Fixed output, fast to compute", "Any input → n bits", ""],
  ["<b>Pre-image resistance</b> (one-way)", "Given a digest h, you cannot find any M with H(M) = h", "2<sup>n</sup>"],
  ["<b>Second pre-image resistance</b> (weak collision resistance)", "Given M1, you cannot find a different M2 with the same hash", "2<sup>n</sup>"],
  ["<b>Collision resistance</b> (strong collision resistance)", "You cannot find <b>any</b> two different messages with the same hash", "<b>2<sup>n/2</sup></b> (birthday attack)"],
  ["Avalanche effect", "One input bit flipped → about half the output bits flip", ""])
+ h("Common hash functions")
+ table(["Algorithm", "Digest size", "Hex characters", "Block size", "Rounds / steps", "Status"],
  ["MD4", "128", "32", "512", "48", "Broken (Rivest, 1990)"],
  ["<b>MD5</b>", "<b>128</b>", "32", "512", "64 (4 rounds × 16)", "Rivest, 1992 (RFC 1321); <b>collisions found 2004</b>; still used as a non-security checksum"],
  ["<b>SHA-1</b>", "<b>160</b>", "40", "512", "80", "NSA/NIST 1995; first public collision 'SHAttered' (Google + CWI) in <b>2017</b>; deprecated"],
  ["<b>SHA-224 / SHA-256</b>", "224 / <b>256</b>", "56 / 64", "512", "64", "SHA-2 family (2001); widely used (TLS, Bitcoin, Aadhaar, certificates)"],
  ["<b>SHA-384 / SHA-512</b>", "384 / <b>512</b>", "96 / 128", "<b>1024</b>", "80", "SHA-2 family, 64-bit words"],
  ["<b>SHA-3</b> (Keccak)", "224/256/384/512 (+ SHAKE128/256 any length)", "", "Varies (sponge 'rate')", "24", "Bertoni, Daemen, Peeters, Van Assche; chosen 2012, <b>FIPS 202 (2015)</b>; <b>sponge</b> construction, not Merkle–Damgård"],
  ["RIPEMD-160", "160", "40", "512", "80 (two parallel lines)", "European; used in Bitcoin addresses"],
  ["Whirlpool", "512", "128", "512", "10", "Based on AES-like design"],
  ["BLAKE2 / BLAKE3", "Up to 512 / 256", "", "", "", "Fast modern hashes"])
+ ul("MD5, SHA-1 and SHA-2 use the <b>Merkle–Damgård</b> construction: pad the message (a '1' bit, then 0s, then the 64-bit message length — 128-bit length for SHA-384/512) to a multiple of the block size and process block by block. This design allows a <b>length-extension attack</b>, which is why we use HMAC rather than H(key ‖ message).",
     "Quick size memory: MD5 = 128, SHA-1 = 160, SHA-256 = 256, SHA-512 = 512. Each hex character = 4 bits, so a 128-bit MD5 digest is 32 hex characters.",
     "A <b>checksum or CRC</b> (see [[n-crc]]) also detects changes, but only <b>accidental</b> ones: an attacker can easily make a new message with the same CRC. Cryptographic hashes resist deliberate forgery.")
+ h("The birthday paradox and the birthday attack")
+ p("In a room of only <b>23</b> people, the chance that two share a birthday is already about <b>50%</b> (50.7%). The reason: we compare every <b>pair</b>, and 23 people make 23 × 22 / 2 = 253 pairs. In general, among N equally likely values, a repeat becomes likely (50%) after about <b>1.18 √N</b> tries.")
+ p("For an n-bit hash there are N = 2<sup>n</sup> digests, so after about √(2<sup>n</sup>) = <b>2<sup>n/2</sup></b> random messages an attacker expects two with the same hash. That is why a hash must be <b>twice as long</b> as the symmetric security level wanted (SHA-256 → 128-bit security).")
+ example("Probability that at least two of k people share a birthday: P = 1 − (365 × 364 × … × (365 − k + 1)) / 365<sup>k</sup>.<br>"
          "k = 23 → <b>0.507</b>; k = 50 → 0.970; k = 70 → 0.999. 1.18 × √365 ≈ 22.5, so about 23 people.<br>"
          "MD5 (128 bits): collision after about 2<sup>64</sup> ≈ 1.8 × 10<sup>19</sup> hashes by brute force (real cryptanalysis is far quicker — seconds today).<br>"
          "SHA-1 (160 bits): about 2<sup>80</sup>. SHA-256: about 2<sup>128</sup>. A 64-bit hash: only 2<sup>32</sup> ≈ 4.3 billion — easy.<br>"
          "Pre-image attack on an n-bit hash: about 2<sup>n</sup> tries (2<sup>128</sup> for MD5).", "Numerical")
+ h("Message Authentication Code (MAC) and HMAC")
+ p("A <b>MAC</b> is a short tag computed from the message <b>and a shared secret key</b>. The receiver, who has the same key, recomputes the tag and compares. A MAC gives <b>integrity + authentication of the sender</b>, but <b>not non-repudiation</b> (both sides know the key, so either could have made the tag).")
+ p("<b>HMAC</b> (RFC 2104, 1997) builds a MAC from any hash function: <b>HMAC(K, M) = H( (K ⊕ opad) ‖ H( (K ⊕ ipad) ‖ M ) )</b>, where the key is padded to the hash block size (64 bytes for SHA-256), <b>ipad</b> = byte 0x36 repeated and <b>opad</b> = byte 0x5C repeated. It hashes twice (inner and outer). The output length equals the hash length (HMAC-SHA256 → 256 bits). Other MACs: <b>CBC-MAC / CMAC</b> (from a block cipher), <b>GMAC</b>/<b>Poly1305</b> (inside AEAD modes).")
+ table(["", "Hash", "MAC / HMAC", "Digital signature"],
  ["Key", "None", "<b>Shared secret</b> key", "<b>Private</b> key signs, public key verifies"],
  ["Integrity", "Only if the hash itself is protected", "Yes", "Yes"],
  ["Authentication", "No", "Yes", "Yes"],
  ["<b>Non-repudiation</b>", "No", "<b>No</b>", "<b>Yes</b>"],
  ["Speed", "Fastest", "Fast", "Slowest"],
  ["Example", "SHA-256 of a download", "HMAC-SHA256 in TLS 1.2, IPsec, JWT", "RSA/ECDSA in certificates"])
+ h("Storing passwords safely")
+ ul("Never store passwords in plain text, and never just encrypt them (whoever has the key can read them all). Store a <b>hash</b>.",
     "A plain hash is still weak: the same password gives the same hash, and attackers use <b>precomputed tables</b>. A <b>rainbow table</b> is a compact precomputed table (time–memory trade-off) of hashes of likely passwords.",
     "<b>Salt</b>: a random value (e.g. 16 bytes), different for every user, stored next to the hash: stored = H(salt ‖ password). Two users with the same password then get different hashes, and precomputed/rainbow tables become useless (one table would be needed per salt value). Salt is <b>not secret</b>.",
     "<b>Pepper</b>: an extra secret value kept outside the database (e.g. in the application or a hardware module).",
     "<b>Slow</b> password-hashing functions make each guess expensive: <b>bcrypt</b> (based on Blowfish), <b>PBKDF2</b> (many HMAC iterations), <b>scrypt</b> (memory-hard), <b>Argon2</b> (winner of the Password Hashing Competition, 2015).",
     "Linux keeps salted hashes in <b>/etc/shadow</b> (not /etc/passwd). Windows NTLM hashes are <b>unsalted</b> (MD4-based), which is why pass-the-hash and table attacks work on them.")
+ example("Two users both choose the password 'india123'. Without salt, both rows in the database show the same SHA-256 digest, and one rainbow-table lookup cracks both. "
          "With salts 'x7Kq' and 'P2mz', the stored values are SHA-256('x7Kq' + 'india123') and SHA-256('P2mz' + 'india123') — completely different. "
          "With a 32-bit random salt, an attacker would need 2<sup>32</sup> (about 4.3 billion) separate precomputed tables.", "Worked example")
+ trap("Hashing is <b>not</b> encryption: there is no key and no way to 'decrypt' a hash. MD5 = <b>128</b> bits (32 hex), SHA-1 = <b>160</b> bits (40 hex), SHA-256 = 256, SHA-512 = 512 with a <b>1024-bit block</b>. Collision resistance costs only <b>2<sup>n/2</sup></b> (birthday), not 2<sup>n</sup>. A MAC needs a shared key and gives <b>no non-repudiation</b>; only a digital signature does. A salt is stored in the open; it defeats rainbow tables, not a slow brute-force guess of one weak password. SHA-3 is <b>not</b> a SHA-2 variant: it is Keccak, a sponge design.")
+ key("Hash: any length → fixed length, one-way, keyless. MD5 128 (broken 2004), SHA-1 160 (broken 2017, 80 steps), SHA-256 256 (64 rounds, 512-bit block), SHA-512 512 (80 rounds, 1024-bit block), SHA-3 = Keccak, sponge, FIPS 202 (2015), RIPEMD-160. Properties: pre-image (2<sup>n</sup>), second pre-image (2<sup>n</sup>), collision (2<sup>n/2</sup>, birthday). Birthday: 23 people → 50.7%; 1.18√N. MAC = keyed hash (integrity + authentication, no non-repudiation); HMAC = H((K⊕opad) ‖ H((K⊕ipad) ‖ M)), ipad 0x36, opad 0x5C, RFC 2104. Signatures add non-repudiation. Passwords: salt (random, public, per user) defeats rainbow tables; slow hashes bcrypt, PBKDF2, scrypt, Argon2; Linux /etc/shadow.", "Most likely to be asked")
)),

S("n-tls", "Security Protocols: TLS, IPsec, VPNs, SSH, Email Security, Kerberos and AAA", (
plain("Security protocols put the building blocks (ciphers, hashes, signatures, key exchange) together into a ready-made 'secure pipe'. <b>TLS</b> secures one application connection (HTTPS); <b>IPsec</b> secures IP packets themselves; a <b>VPN</b> uses one of them to build a private tunnel across the public Internet; <b>Kerberos</b> and <b>RADIUS</b> handle logging in.",
      analogy="TLS is a sealed envelope for one letter; IPsec is an armoured van that carries every letter between two offices; a VPN is a private road through a public city; Kerberos is a ticket counter that checks your ID once and then gives you tickets for every ride.")
+ h("SSL / TLS — where it sits and its versions")
+ ul("<b>SSL</b> (Secure Sockets Layer) was made by <b>Netscape</b>; renamed <b>TLS</b> (Transport Layer Security) when the IETF took it over.",
     "It runs <b>above TCP and below the application</b> (often drawn between the transport and application layers; in OSI terms it does the job of the presentation/session layers). <b>DTLS</b> is the version for UDP.",
     "Gives <b>confidentiality</b> (symmetric encryption), <b>integrity</b> (MAC or AEAD) and <b>server authentication</b> (certificate); client authentication is optional.")
+ table(["Version", "Year", "Status"],
  ["SSL 2.0", "1995", "Broken; prohibited (RFC 6176)"],
  ["SSL 3.0", "1996", "Broken by <b>POODLE</b> (2014); prohibited (RFC 7568)"],
  ["TLS 1.0", "1999 (RFC 2246)", "Deprecated (RFC 8996, 2021)"],
  ["TLS 1.1", "2006", "Deprecated (2021)"],
  ["<b>TLS 1.2</b>", "<b>2008</b> (RFC 5246)", "Still widely used"],
  ["<b>TLS 1.3</b>", "<b>2018</b> (RFC 8446)", "Current; faster and simpler"])
+ table(["TLS sub-protocol", "Job"],
  ["<b>Record protocol</b>", "Bottom layer: splits data into records (max 2<sup>14</sup> = 16,384 bytes), (optionally compresses), adds MAC, encrypts. Content types: 20 change_cipher_spec, 21 alert, 22 handshake, 23 application data"],
  ["<b>Handshake protocol</b>", "Agrees version and cipher suite, authenticates the server, sets up keys"],
  ["Change Cipher Spec", "One-byte message: 'switch to the new keys now' (removed in TLS 1.3 except for compatibility)"],
  ["Alert protocol", "Warnings and fatal errors (bad certificate, close_notify …)"])
+ h("TLS 1.2 handshake (2 round trips)")
+ ol("<b>ClientHello</b>: highest version, a random number, session ID, list of <b>cipher suites</b>.",
     "<b>ServerHello</b> (chosen version and suite, server random), <b>Certificate</b> (server's X.509 certificate), <b>ServerKeyExchange</b> (DH values, if (EC)DHE), <b>ServerHelloDone</b>.",
     "<b>ClientKeyExchange</b>: either a 48-byte <b>pre-master secret</b> encrypted with the server's RSA public key, or the client's DH value. Both sides derive the <b>master secret</b> (48 bytes) from the pre-master secret and the two randoms, and from it the session keys.",
     "Client sends <b>ChangeCipherSpec</b> + <b>Finished</b> (a hash of all handshake messages, encrypted); server replies ChangeCipherSpec + Finished. Encrypted application data follows.")
+ h("TLS 1.2 versus TLS 1.3")
+ table(["", "TLS 1.2", "TLS 1.3"],
  ["Full handshake", "2 RTT", "<b>1 RTT</b> (client sends its key share in the ClientHello)"],
  ["Resumption", "1 RTT (session IDs / tickets)", "<b>0-RTT</b> possible (early data; can be replayed, so only for safe requests)"],
  ["Key exchange", "RSA key transport or (EC)DHE", "<b>Only ephemeral (EC)DHE</b> (or PSK) → forward secrecy always"],
  ["Ciphers", "Many, including CBC modes, RC4 (later banned), 3DES", "Only <b>AEAD</b>: AES-GCM, AES-CCM, ChaCha20-Poly1305 (5 suites)"],
  ["Removed", "", "Static RSA and DH, RC4, 3DES, MD5, SHA-1 signatures, CBC, compression, renegotiation"],
  ["Handshake encryption", "Certificate sent in clear", "Everything after ServerHello is <b>encrypted</b> (certificate hidden)"])
+ ul("<b>HTTPS</b> = HTTP over TLS on <b>TCP port 443</b>. The padlock in the browser means a valid TLS certificate, not that the site is honest.",
     "<b>HSTS</b> (HTTP Strict Transport Security) tells the browser to always use HTTPS for a site, stopping SSL-stripping attacks.",
     "<b>STARTTLS</b> upgrades a plain connection (SMTP 587, IMAP 143) to TLS; 'implicit TLS' uses separate ports (SMTPS 465, IMAPS 993, POP3S 995, LDAPS 636, FTPS 990).",
     "Famous TLS-related bugs: <b>Heartbleed</b> (2014, a bug in the OpenSSL library's heartbeat extension that leaked server memory — a software bug, not a protocol flaw), POODLE (SSL 3.0), BEAST, CRIME.")
+ h("IPsec — security at the network layer")
+ p("IPsec (RFC 4301) protects <b>every IP packet</b> between two hosts or two gateways, so applications need no changes. It was mandatory to implement in early IPv6 standards and optional in IPv4.")
+ table(["", "<b>AH</b> — Authentication Header", "<b>ESP</b> — Encapsulating Security Payload"],
  ["IP protocol number", "<b>51</b>", "<b>50</b>"],
  ["Confidentiality (encryption)", "<b>No</b>", "<b>Yes</b>"],
  ["Integrity + origin authentication", "Yes — covers the payload <b>and</b> most of the outer IP header", "Yes (optional) — covers ESP header + payload, not the outer IP header"],
  ["Anti-replay", "Yes (32-bit sequence number)", "Yes"],
  ["Works through NAT?", "<b>No</b> (NAT changes the IP header that AH protects)", "Yes, with NAT-Traversal (UDP 4500)"],
  ["Use today", "Rare", "Almost all IPsec VPNs"])
+ IPSEC_SVG
+ table(["", "<b>Transport mode</b>", "<b>Tunnel mode</b>"],
  ["What is protected", "Only the <b>payload</b> (TCP/UDP segment)", "The <b>whole original IP packet</b>"],
  ["IP header", "Original header kept", "A <b>new outer IP header</b> is added (gateway addresses)"],
  ["Typical use", "Host-to-host (end-to-end)", "<b>Gateway-to-gateway (site-to-site VPN)</b>, remote access"],
  ["Overhead", "Smaller", "Larger (extra 20-byte IP header)"],
  ["Hides real addresses?", "No", "Yes — inner addresses are encrypted"])
+ ul("<b>Security Association (SA)</b>: a one-way agreement (algorithms, keys, lifetime) between two peers. It is <b>simplex</b>, so two-way traffic needs <b>two SAs</b> (and AH + ESP together need separate SAs). An SA is identified by the <b>SPI</b> (32-bit Security Parameter Index) + destination IP + protocol (AH/ESP).",
     "SAs live in the <b>SAD</b> (SA Database); rules about which traffic to protect live in the <b>SPD</b> (Security Policy Database).",
     "<b>IKE</b> (Internet Key Exchange) sets up SAs automatically using Diffie–Hellman, on <b>UDP 500</b> (UDP 4500 with NAT-T). IKEv1 has Phase 1 (main mode, 6 messages, or aggressive mode, 3 messages) to build a secure channel (ISAKMP SA) and Phase 2 (quick mode) to build the IPsec SAs. <b>IKEv2</b> (2005) needs just 4 messages.",
     "ISAKMP is the framework; Oakley is the key-determination protocol that IKE is based on.")
+ h("VPNs — Virtual Private Networks")
+ p("A VPN builds an encrypted <b>tunnel</b> over a public network so that remote sites or users behave as if they were on the private office network. <b>Site-to-site</b> VPN links whole office networks through gateways (usually IPsec tunnel mode). <b>Remote-access</b> VPN links one user's device to the office (IPsec client or SSL VPN). <b>Split tunnelling</b> sends only office traffic through the tunnel and the rest straight to the Internet.")
+ table(["VPN protocol", "Layer", "Port / protocol", "Notes"],
  ["<b>PPTP</b>", "2", "TCP 1723 + GRE (IP protocol 47)", "Microsoft; MPPE encryption, MS-CHAPv2; <b>insecure</b>, obsolete"],
  ["<b>L2TP</b>", "2", "UDP 1701", "Cisco L2F + PPTP merged; <b>no encryption by itself</b>, so used as L2TP/IPsec"],
  ["<b>IPsec</b>", "3", "ESP 50, AH 51, IKE UDP 500/4500", "Standard for site-to-site"],
  ["<b>SSL/TLS VPN</b>", "4–7", "TCP 443", "Works through almost any firewall; 'clientless' via a web browser"],
  ["OpenVPN", "TLS-based", "UDP/TCP 1194", "Open source"],
  ["WireGuard", "3", "UDP 51820", "Modern, small code base, in the Linux kernel since 2020"],
  ["SSTP", "TLS-based", "TCP 443", "Microsoft"],
  ["GRE", "3", "IP protocol 47", "Tunnel only, <b>no encryption</b>"],
  ["MPLS VPN", "'2.5'", "—", "Provider-built private paths; separation, but no encryption by itself"])
+ h("SSH — Secure Shell")
+ ul("Replaces Telnet, rlogin and rsh with an <b>encrypted</b> remote login; runs on <b>TCP port 22</b>. Created by Tatu Ylönen (1995); SSH-2 is the current version (SSH-1 is insecure).",
     "Three parts: the <b>transport layer protocol</b> (server authentication by host key, key exchange with DH, encryption, integrity), the <b>user authentication protocol</b> (password or public key), and the <b>connection protocol</b> (many channels over one connection).",
     "Also carries <b>SFTP</b> and <b>SCP</b> file transfer and <b>port forwarding</b> (tunnelling other traffic).",
     "First connection: the client is asked to trust the server's host-key fingerprint ('trust on first use').")
+ h("Email security: PGP and S/MIME")
+ table(["", "<b>PGP</b> (Pretty Good Privacy)", "<b>S/MIME</b>"],
  ["Creator / standard", "Phil Zimmermann, <b>1991</b>; OpenPGP (RFC 4880)", "RSA Security; IETF standard; built on MIME"],
  ["Trust model", "<b>Web of trust</b> (users vouch for each other's keys)", "<b>X.509 certificates</b> from CAs (hierarchical)"],
  ["Services", "Authentication (signature), confidentiality, <b>compression (ZIP)</b>, email compatibility (<b>radix-64</b>), segmentation", "Signing and encryption of MIME bodies"],
  ["Order of operations", "<b>Sign → compress → encrypt → radix-64</b>", ""],
  ["Algorithms", "Session key with IDEA / CAST-128 / 3DES / AES; key wrapped with RSA or ElGamal; signatures RSA/DSA + SHA", "AES/3DES; RSA; SHA"])
+ p("SPF, DKIM and DMARC (anti-spoofing for email domains) are covered under email in [[n-email]].")
+ h("Kerberos — single sign-on with tickets")
+ p("Kerberos (MIT Project Athena; v4 late 1980s, <b>v5</b> RFC 4120) authenticates users to network services <b>without sending the password over the network</b>, using <b>only symmetric cryptography</b> and a trusted third party, the <b>KDC</b> (Key Distribution Centre). The KDC has two parts: the <b>Authentication Server (AS)</b> and the <b>Ticket-Granting Server (TGS)</b>. It runs on port <b>88</b> (UDP/TCP) and is the default login system of Windows Active Directory. Named after the three-headed dog of Greek myth (client, server, KDC).")
+ table(["Step", "Message", "What is sent"],
  ["1", "Client → <b>AS</b>", "User ID, TGS ID, timestamp (AS-REQ)"],
  ["2", "AS → Client", "<b>TGT</b> (Ticket-Granting Ticket, encrypted with the TGS's key) + a session key for the TGS, encrypted with a key derived from the <b>user's password</b>. Only the real user can open it"],
  ["3", "Client → <b>TGS</b>", "TGT + an <b>authenticator</b> (name + timestamp, encrypted with the session key) + the service wanted"],
  ["4", "TGS → Client", "A <b>service ticket</b> (encrypted with the service's key) + a client–service session key"],
  ["5", "Client → Service server", "Service ticket + new authenticator"],
  ["6", "Server → Client (optional)", "Timestamp + 1, encrypted — proves the server is genuine (<b>mutual authentication</b>)"])
+ ul("The TGT lets the user get many service tickets <b>without typing the password again</b> (single sign-on); typical lifetime about 10 hours.",
     "<b>Timestamps</b> in authenticators stop replay, so clocks must be synchronised (default tolerance <b>5 minutes</b>).",
     "Weakness: the KDC is a single point of failure and a prime target; offline password-guessing on captured AS replies is possible.",
     "A 'realm' is one Kerberos administrative domain.")
+ h("AAA servers and port-based access control")
+ table(["", "<b>RADIUS</b>", "<b>TACACS+</b>", "Diameter"],
  ["Transport / port", "<b>UDP 1812</b> (auth), <b>1813</b> (accounting); old 1645/1646", "<b>TCP 49</b>", "TCP/SCTP 3868"],
  ["Encryption", "Only the <b>password</b> field", "<b>Entire body</b>", "TLS/IPsec"],
  ["AAA", "Authentication and authorisation <b>combined</b>", "All three <b>separated</b>", "Separate"],
  ["Origin / use", "Open standard (RFC 2865); network access, Wi-Fi, VPN, ISPs", "Cisco; <b>device administration</b> (router/switch logins, per-command authorisation)", "Successor of RADIUS; 4G/LTE and IMS core"])
+ ul("<b>IEEE 802.1X</b>: port-based network access control for wired and Wi-Fi LANs. Three roles: <b>supplicant</b> (the user's device), <b>authenticator</b> (switch or access point) and <b>authentication server</b> (usually RADIUS). Until login succeeds, the port passes only authentication traffic.",
     "<b>EAP</b> (Extensible Authentication Protocol) carries the login; over a LAN it is <b>EAPOL</b>. Methods: <b>EAP-TLS</b> (certificates on both sides; strongest), <b>PEAP</b> (server certificate + password inside a TLS tunnel), EAP-TTLS, EAP-FAST; EAP-MD5 and LEAP are weak.",
     "PPP-era authentication (see [[n-hdlc]]): <b>PAP</b> sends the password in clear (2-way); <b>CHAP</b> uses a 3-way challenge–response with MD5 and can re-challenge periodically.")
+ trap("TLS 1.3 needs <b>1 RTT</b> (TLS 1.2 needs 2) and has <b>no RSA key transport</b>. HTTPS is port <b>443</b>. <b>AH = 51, ESP = 50</b> (IP protocol numbers, not ports); only <b>ESP encrypts</b>; AH does not work through NAT. <b>Tunnel</b> mode adds a new IP header (site-to-site VPN); <b>transport</b> mode keeps the original (host-to-host). An SA is <b>one-way</b>. IKE uses <b>UDP 500</b>. L2TP alone does <b>not</b> encrypt; GRE does not encrypt. Kerberos uses <b>symmetric</b> keys only and needs synchronised clocks. RADIUS = UDP and encrypts only the password; TACACS+ = TCP 49 and encrypts everything. PGP compresses <b>before</b> encrypting (compressing ciphertext would achieve nothing).")
+ key("SSL by Netscape; TLS 1.0 1999, 1.2 2008, 1.3 2018 (1-RTT, 0-RTT resumption, only (EC)DHE + AEAD, forward secrecy); SSL 3.0 killed by POODLE; Heartbleed = OpenSSL bug 2014. TLS sub-protocols: record, handshake, change cipher spec, alert; record ≤ 2<sup>14</sup> bytes; HTTPS 443. IPsec: AH (51, integrity only, breaks with NAT) vs ESP (50, encryption + integrity); transport (payload, host-to-host) vs tunnel (whole packet + new IP header, VPN gateways); SA one-way, SPI 32 bits; IKE UDP 500/4500. VPN: PPTP TCP 1723 + GRE 47 (insecure), L2TP UDP 1701 (+IPsec), SSL VPN 443, OpenVPN 1194, WireGuard 51820. SSH TCP 22 (transport, user-auth, connection protocols). PGP (Zimmermann 1991, web of trust, sign→compress→encrypt→radix-64) vs S/MIME (X.509). Kerberos: KDC = AS + TGS, TGT, tickets, timestamps, port 88, symmetric only, 5-minute clock skew. RADIUS UDP 1812/1813 (password only encrypted) vs TACACS+ TCP 49 (all encrypted, AAA separated). 802.1X: supplicant, authenticator, authentication server; EAP/EAPOL; EAP-TLS strongest.", "Most likely to be asked")
)),

S("n-firewall", "Firewalls, DMZ, ACLs, IDS and IPS", (
plain("A <b>firewall</b> is a device or program that sits between networks and <b>allows or blocks traffic according to rules</b>. An <b>IDS</b> (Intrusion Detection System) watches traffic and <b>raises an alarm</b> when it sees an attack; an <b>IPS</b> (Intrusion Prevention System) sits in the path and <b>blocks</b> the attack itself.",
      analogy="A firewall is the security guard at the gate checking passes against a list. An IDS is a CCTV camera that alerts the control room; an IPS is a guard who can also tackle the intruder. A DMZ is the visitors' lobby: outsiders may enter it, but not the offices behind it.")
+ h("Types of firewall")
+ table(["Type", "Works at", "Looks at", "Strengths", "Weaknesses"],
  ["<b>Packet-filtering</b> (stateless)", "Network + transport (L3–L4)", "Each packet alone: source/destination IP, ports, protocol, TCP flags, interface", "Fast, cheap, transparent (often a router ACL)", "No memory of connections; cannot see content; fooled by spoofing and fragments"],
  ["<b>Stateful inspection</b>", "L3–L4 + a <b>state (connection) table</b>", "Whether a packet belongs to an allowed, established connection", "Return traffic allowed automatically; blocks stray packets (e.g. ACK without a SYN)", "Still little view of application content"],
  ["<b>Circuit-level gateway</b>", "<b>Session layer (L5)</b>", "Validates the TCP handshake/session, then relays without checking content (e.g. <b>SOCKS</b>, port 1080)", "Hides internal hosts", "No content inspection"],
  ["<b>Application-level gateway (proxy firewall)</b>", "<b>Application layer (L7)</b>", "Full content of each protocol it understands (HTTP, FTP, SMTP); a separate proxy per application", "Most thorough; can filter commands and URLs; hides internal addresses", "Slowest; needs a proxy for every protocol"],
  ["<b>Next-generation firewall (NGFW)</b>", "L3–L7", "Deep packet inspection, application identity (not just port), user identity, built-in IPS, TLS inspection, threat feeds", "One box does it all", "Costly; complex"],
  ["<b>Web Application Firewall (WAF)</b>", "L7, HTTP/HTTPS only", "Web requests, against SQL injection, XSS and other OWASP Top 10 attacks", "Protects web apps", "Only for web traffic"],
  ["Host-based / personal firewall", "On one computer", "That host's traffic (Windows Defender Firewall, iptables/nftables, ufw)", "Protects even inside the LAN", "Must be managed on every host"])
+ p("Books number the 'generations' differently; the usual order is: 1st generation <b>packet filter</b>, 2nd <b>stateful</b> (some books put circuit-level here), 3rd <b>application layer</b>, then NGFW.")
+ h("Firewall architectures")
+ table(["Architecture", "Description"],
  ["<b>Bastion host</b>", "A specially hardened computer exposed to the Internet (runs proxies or public services)"],
  ["Screening router", "A single packet-filtering router between the LAN and the Internet"],
  ["Dual-homed host", "A host with two network cards (inside and outside) and routing turned off; all traffic goes through its proxies"],
  ["Screened host", "Screening router + bastion host on the inside network; outside traffic may reach only the bastion"],
  ["<b>Screened subnet (DMZ)</b>", "Two firewalls (or routers) with a separate network between them for public servers; the most secure classic design"],
  ["Three-legged firewall", "One firewall with three interfaces: outside, DMZ, inside"])
+ DMZ_SVG
+ ul("The <b>DMZ</b> (demilitarised zone, perimeter network) holds servers that must be reached from the Internet: web, mail, public DNS, FTP, VPN gateway.",
     "Rule of thumb: Internet → DMZ allowed only to specific services; DMZ → inside mostly <b>denied</b>; inside → DMZ and Internet allowed as needed.",
     "A <b>proxy server</b> acts for clients (forward proxy, e.g. office web proxy with caching and filtering) or for servers (<b>reverse proxy</b>, in front of web servers for load balancing, TLS offload and protection).")
+ h("Access control lists (ACLs) — how rules are applied")
+ ol("Rules are checked <b>top to bottom</b>.",
     "The <b>first matching rule</b> decides (permit or deny); later rules are not checked.",
     "If nothing matches, the <b>implicit 'deny all'</b> at the end drops the packet.",
     "So put <b>specific rules first</b> and general rules later.")
+ table(["#", "Action", "Protocol", "Source", "Destination", "Dest. port"],
  ["1", "permit", "TCP", "any", "203.0.113.10 (web server)", "443"],
  ["2", "permit", "TCP", "any", "203.0.113.20 (mail server)", "25"],
  ["3", "deny", "TCP", "any", "any", "23 (Telnet)"],
  ["4", "permit", "TCP", "10.0.0.0/8 (inside)", "any", "80"],
  ["(implicit)", "deny", "IP", "any", "any", "any"])
+ example("Packet A: TCP from 198.51.100.7 to 203.0.113.10 port 443 → matches rule 1 → <b>permitted</b>.<br>"
          "Packet B: TCP from 10.1.2.3 to 8.8.8.8 port 80 → rules 1–3 do not match; rule 4 matches → <b>permitted</b>.<br>"
          "Packet C: TCP from 10.1.2.3 to 203.0.113.10 port 23 → rule 3 matches first → <b>denied</b>.<br>"
          "Packet D: UDP from outside to 203.0.113.30 port 53 → nothing matches → <b>implicit deny</b>.<br>"
          "If someone moved a 'deny ip any any' line to the top, <b>every</b> packet would be dropped, because the first match wins.", "Worked example")
+ ul("Cisco numbering: <b>standard</b> ACLs 1–99 (and 1300–1999) filter on <b>source address only</b> → place them <b>close to the destination</b>. <b>Extended</b> ACLs 100–199 (and 2000–2699) filter on source, destination, protocol and port → place them <b>close to the source</b>.",
     "Cisco ACLs use <b>wildcard masks</b> (inverse of a subnet mask): 0.0.0.255 matches any last octet. 'host 10.1.1.1' = 10.1.1.1 0.0.0.0; 'any' = 0.0.0.0 255.255.255.255.",
     "One ACL per interface, per direction (in/out), per protocol.")
+ h("IDS versus IPS")
+ table(["", "IDS", "IPS"],
  ["Position", "<b>Out of band</b>: gets a copy of traffic (SPAN/mirror port or tap)", "<b>Inline</b>: traffic passes through it"],
  ["Action", "Detects and <b>alerts</b> (passive)", "Detects and <b>blocks</b> (active): drops packets, resets connections"],
  ["Effect if it fails", "Network unaffected", "Can cut the link (unless fail-open)"],
  ["Risk of a false positive", "An unnecessary alarm", "Blocks genuine users"])
+ table(["Classification", "Types"],
  ["By location", "<b>NIDS</b> (network-based: watches a network segment) vs <b>HIDS</b> (host-based: watches logs, files, system calls on one computer; e.g. OSSEC, Tripwire file-integrity checker)"],
  ["By method", "<b>Signature-based</b> (misuse detection: matches known attack patterns; accurate but misses new 'zero-day' attacks) vs <b>anomaly-based</b> (learns normal behaviour and flags deviations; can catch new attacks but gives more false positives) vs stateful protocol analysis"],
  ["Tools", "<b>Snort</b> (Martin Roesch, 1998; open-source NIDS/IPS), Suricata, Zeek (formerly Bro)"])
+ table(["Outcome", "Meaning", "Note"],
  ["True positive", "Attack, alarm raised", "Correct"],
  ["<b>False positive</b>", "No attack, alarm raised", "Type I error; annoying"],
  ["<b>False negative</b>", "Attack, <b>no</b> alarm", "Type II error; the <b>most dangerous</b>"],
  ["True negative", "No attack, no alarm", "Correct"])
+ h("Other defensive tools")
+ table(["Tool", "What it is"],
  ["<b>Honeypot</b>", "A decoy system that looks valuable but holds nothing real; attracts and records attackers. Low-interaction (emulated services) vs high-interaction (real OS). A network of honeypots = <b>honeynet</b>; a fake record = honeytoken"],
  ["Tarpit", "Deliberately slows down connections to waste a scanner's or spammer's time"],
  ["<b>UTM</b> (Unified Threat Management)", "One appliance with firewall + IPS + antivirus + VPN + web/content filter + anti-spam (for small offices)"],
  ["<b>SIEM</b>", "Security Information and Event Management: collects and correlates logs from all devices (Splunk, QRadar); used in a <b>SOC</b> (Security Operations Centre)"],
  ["NAC", "Network Access Control: checks a device's health and identity before letting it join (often with 802.1X)"],
  ["DLP", "Data Loss Prevention: stops sensitive data leaving (email, USB)"],
  ["EDR / XDR", "Endpoint (and extended) detection and response: next-generation antivirus with monitoring"],
  ["Antivirus", "Signature + heuristic/behaviour detection of malware on hosts"])
+ trap("A plain packet filter works at <b>L3/L4</b> and is <b>stateless</b>; an application proxy works at <b>L7</b>; a circuit-level gateway at <b>L5</b> (SOCKS). ACLs: <b>first match wins</b> and there is an <b>implicit deny</b> at the end. Standard ACL → near the <b>destination</b>; extended ACL → near the <b>source</b>. An <b>IDS only alerts</b> (out of band); an <b>IPS blocks</b> (inline). Signature-based detection <b>cannot</b> catch zero-day attacks; anomaly-based gives more false positives. A <b>false negative</b> is worse than a false positive. A DMZ holds <b>public</b> servers, not the internal database.")
+ key("Firewall types: packet filter (L3–L4, stateless, ACLs), stateful (state table), circuit-level (L5, SOCKS 1080), application proxy (L7, slowest, most thorough), NGFW (DPI, app + user aware, IPS), WAF (HTTP, SQLi/XSS). Architectures: screening router, dual-homed host, screened host, screened subnet/DMZ (two firewalls, most secure), three-legged; bastion host = hardened exposed host. DMZ = web/mail/DNS servers. ACL: top-down, first match, implicit deny; Cisco standard 1–99 (source only, near destination), extended 100–199 (near source), wildcard masks. IDS = out-of-band, alerts; IPS = inline, blocks. NIDS vs HIDS; signature (known attacks) vs anomaly (new attacks, more false positives). False negative = missed attack (worst). Snort. Honeypot = decoy; UTM = all-in-one; SIEM = log correlation in a SOC.", "Most likely to be asked")
)),

S("n-attacks", "Network Attacks, Malware and Wi-Fi Security", (
plain("An <b>attack</b> is any attempt to break confidentiality, integrity or availability. Network attacks either <b>flood</b> a target so it cannot serve real users (DoS), <b>pretend</b> to be someone else (spoofing), <b>sit in the middle</b> of a conversation (MITM), <b>trick people</b> (social engineering), or <b>run harmful code</b> on a machine (malware).",
      analogy="A DoS attack is a crowd blocking a shop's door so real customers cannot get in. Spoofing is a fake police uniform. A man-in-the-middle is a dishonest postman who opens, reads and reseals your letters. Phishing is a con man phoning you 'from the bank'.")
+ h("Denial-of-Service (DoS) and Distributed DoS (DDoS)")
+ p("A <b>DoS</b> attack makes a service unavailable. A <b>DDoS</b> attack does it from thousands of machines at once — usually a <b>botnet</b> of infected computers ('zombies' or 'bots') controlled by a <b>command-and-control (C&amp;C)</b> server. The <b>Mirai</b> botnet (2016) used hacked IoT cameras and routers with default passwords.")
+ table(["Attack", "Protocol / layer", "How it works", "Defence"],
  ["<b>SYN flood</b>", "TCP (L4)", "Sends many SYNs (often from spoofed addresses) and never completes the handshake; the server's table of <b>half-open</b> connections fills up (see [[n-tcpconn]])", "<b>SYN cookies</b>, larger backlog, shorter timeout, rate limits"],
  ["<b>Smurf</b>", "ICMP (L3)", "Sends ICMP echo requests to a network's <b>directed broadcast</b> address with the <b>victim's address as source</b>; every host replies to the victim (amplification)", "Disable directed broadcasts on routers (default since 1999), ingress filtering"],
  ["Fraggle", "UDP", "Like Smurf but with UDP echo (port 7) / chargen (19)", "Same; disable those services"],
  ["<b>Ping of death</b>", "ICMP / IP fragmentation", "Sends fragments that reassemble into a packet <b>larger than 65,535 bytes</b>, crashing old systems", "Patched OS; check reassembled size"],
  ["<b>Teardrop</b>", "IP fragmentation", "Sends fragments with <b>overlapping, bad offsets</b>; buggy reassembly code crashes", "Patched OS"],
  ["Land attack", "TCP", "SYN packet with <b>source IP and port = destination IP and port</b>; the victim replies to itself", "Patched OS, anti-spoofing filters"],
  ["Ping (ICMP) flood / UDP flood", "L3 / L4", "Sheer volume of packets uses up bandwidth or CPU", "Rate limiting, filtering upstream"],
  ["HTTP flood", "L7", "Many legitimate-looking web requests", "WAF, CAPTCHAs, CDN"],
  ["<b>Slowloris</b>", "L7 (HTTP)", "Opens many connections and sends headers <b>very slowly</b>, keeping all server slots busy with little bandwidth", "Timeouts, connection limits, reverse proxy"],
  ["<b>Amplification / reflection</b>", "UDP services", "Small request with the <b>victim's spoofed source</b> to a public server that sends a <b>much bigger reply</b> to the victim. Rough amplification factors: DNS up to about 50×, NTP 'monlist' about 550×, memcached (UDP 11211) up to tens of thousands ×", "Close open resolvers, disable monlist, block UDP 11211, <b>BCP 38</b> ingress filtering"])
+ p("Amplification factor = size of the reply ÷ size of the request. E.g. a 60-byte DNS query that triggers a 3,000-byte answer gives a factor of 50: 1 Mbps of spoofed queries becomes 50 Mbps at the victim. Large DDoS attacks are absorbed by <b>scrubbing centres</b>, <b>CDNs</b> and <b>anycast</b> networks.")
+ h("Spoofing and interception attacks")
+ table(["Attack", "What is faked or abused", "Result", "Defence"],
  ["<b>IP spoofing</b>", "Source IP address in the packet", "Hides the attacker; used in DoS and reflection", "Ingress/egress filtering (BCP 38, RFC 2827)"],
  ["<b>ARP spoofing / ARP poisoning</b>", "Fake ARP replies linking the attacker's MAC to the gateway's IP (ARP has no authentication; see [[n-arp]])", "All LAN traffic flows through the attacker → <b>MITM</b>", "<b>Dynamic ARP Inspection</b>, static ARP entries, encryption"],
  ["<b>DNS spoofing / cache poisoning</b>", "Forged DNS answers stored in a resolver's cache (Kaminsky attack, 2008)", "Users sent to a fake site (pharming)", "<b>DNSSEC</b>, random source ports and query IDs (see [[n-dns]])"],
  ["<b>MAC spoofing</b>", "Changing a NIC's MAC address", "Bypass MAC filters, impersonate a device", "802.1X, port security"],
  ["<b>MAC flooding</b>", "Thousands of fake source MACs", "Switch's CAM table overflows; it floods frames like a <b>hub</b>, so the attacker can sniff", "<b>Port security</b> (limit MACs per port)"],
  ["Rogue DHCP / DHCP starvation", "Fake DHCP server; or using up all addresses with fake requests", "Victims get the attacker as their gateway or DNS", "<b>DHCP snooping</b>"],
  ["VLAN hopping", "Switch spoofing (pretending to be a trunk) or double 802.1Q tagging", "Reach another VLAN", "Disable auto-trunking (DTP), unused native VLAN"],
  ["Email spoofing", "Forged 'From' address", "Phishing", "SPF, DKIM, DMARC"],
  ["Rogue access point / <b>evil twin</b>", "A fake Wi-Fi AP with the same SSID as a real one", "Users connect through the attacker", "802.1X/EAP-TLS, WIPS, user care"])
+ table(["Attack", "Meaning", "Defence"],
  ["<b>Man-in-the-middle (MITM)</b>", "The attacker secretly relays (and may change) messages between two parties who think they talk directly (via ARP spoofing, evil twin, DNS spoofing, SSL stripping)", "Authenticated encryption: TLS with certificate checks, HSTS, signed DH"],
  ["<b>Session hijacking</b>", "Taking over an existing session: stealing a session cookie (sidejacking), predicting TCP sequence numbers", "HTTPS everywhere, Secure/HttpOnly cookies, random sequence numbers"],
  ["<b>Replay attack</b>", "Capturing a valid message (e.g. a login) and sending it again later", "<b>Timestamps, nonces, sequence numbers</b> (Kerberos, IPsec anti-replay)"],
  ["<b>Sniffing / eavesdropping</b>", "Capturing traffic with the NIC in <b>promiscuous mode</b> (Wireshark, tcpdump); a passive attack", "Encryption; switches (not hubs) limit what one port sees"],
  ["Port scanning", "Finding open ports and services (<b>nmap</b>): TCP connect scan, SYN 'half-open' scan, FIN/Xmas/Null scans, UDP scan", "Firewall, IDS alerts"],
  ["Reconnaissance / footprinting", "Gathering information (whois, DNS, social media) before an attack", "Limit public information"])
+ h("Social engineering — attacking people")
+ table(["Attack", "Meaning"],
  ["<b>Phishing</b>", "Fake emails or websites that trick users into giving passwords, card numbers or OTPs"],
  ["<b>Spear phishing</b>", "Phishing aimed at a <b>specific</b> person or organisation, using personal details"],
  ["<b>Whaling</b>", "Spear phishing aimed at senior executives ('big fish')"],
  ["<b>Vishing</b>", "<b>Voice</b> phishing — phone calls ('I am calling from your bank')"],
  ["<b>Smishing</b>", "<b>SMS</b> phishing — text messages with fake links"],
  ["<b>Pharming</b>", "Redirecting users to a fake site even when they type the correct address (DNS poisoning or a changed hosts file)"],
  ["Pretexting", "Inventing a story to obtain information"],
  ["Baiting", "Leaving an infected USB stick for someone to plug in"],
  ["Tailgating / piggybacking", "Following an authorised person through a secure door"],
  ["Shoulder surfing / dumpster diving", "Watching someone type a PIN / searching thrown-away papers"],
  ["Quid pro quo", "Offering a favour ('free IT help') in exchange for access"])
+ h("Malware types")
+ table(["Malware", "Key feature"],
  ["<b>Virus</b>", "Attaches itself to a <b>host file or program</b>; spreads when the user runs that file (needs human action). Kinds: file infector, <b>boot-sector</b>, <b>macro</b> (in documents), polymorphic (changes its code each time), metamorphic (rewrites itself fully), stealth"],
  ["<b>Worm</b>", "<b>Self-replicating</b> across networks <b>without a host file or user action</b>, using vulnerabilities. Morris worm (1988, first big Internet worm), Code Red (2001), SQL Slammer (2003), Conficker (2008)"],
  ["<b>Trojan horse</b>", "Looks useful but hides a harmful function; does <b>not</b> replicate itself"],
  ["<b>Ransomware</b>", "Encrypts the victim's files and demands payment (often crypto-currency). <b>WannaCry</b> (May 2017) spread as a worm using the <b>EternalBlue</b> SMBv1 exploit (TCP 445)"],
  ["<b>Spyware</b>", "Secretly collects user information"],
  ["<b>Keylogger</b>", "Records keystrokes (passwords)"],
  ["Adware", "Shows unwanted advertisements"],
  ["<b>Rootkit</b>", "Hides itself and other malware deep in the OS (kernel), giving hidden administrator ('root') control; bootkit infects the boot process"],
  ["<b>Backdoor</b>", "A secret way into a system that bypasses normal login"],
  ["<b>Logic bomb</b> / time bomb", "Code that triggers when a condition (or a date) is met"],
  ["<b>Bot / botnet</b>", "Infected machines ('zombies') remote-controlled as a group for DDoS, spam"],
  ["RAT", "Remote Access Trojan — full remote control"],
  ["Fileless malware", "Lives only in memory / uses built-in tools (PowerShell); hard for antivirus"],
  ["Cryptojacking", "Secretly uses the victim's computer to mine crypto-currency"],
  ["Scareware / rogue antivirus", "Fake warnings that push the user to pay or install malware"])
+ ul("History one-liners: <b>Creeper</b> (1971) — first self-replicating program; <b>Reaper</b> — first 'antivirus' to delete it; <b>Elk Cloner</b> (1982) — first virus in the wild (Apple II); <b>Brain</b> (1986) — first IBM-PC virus, written in Lahore; <b>ILOVEYOU</b> (2000) — email worm; <b>Stuxnet</b> (2010) — attacked Iranian nuclear centrifuges through Siemens PLCs, using several zero-days; <b>NotPetya</b> (2017); <b>Mirai</b> (2016).",
     "India: the AIIMS New Delhi ransomware attack (November 2022) took hospital servers down for days.")
+ h("Web-application attacks")
+ table(["Attack", "How it works", "Defence"],
  ["<b>SQL injection</b>", "User input is pasted into an SQL query. Typing <code>' OR '1'='1' --</code> in a login box turns the WHERE condition always true and logs in without a password", "<b>Parameterised queries / prepared statements</b>, input validation, least-privilege DB account, WAF"],
  ["<b>Cross-site scripting (XSS)</b>", "Attacker's JavaScript runs in other users' browsers on a trusted site. <b>Stored</b> (saved in the site, e.g. a comment), <b>reflected</b> (in a crafted link), <b>DOM-based</b>", "Output encoding/escaping, Content Security Policy, HttpOnly cookies"],
  ["<b>Cross-site request forgery (CSRF)</b>", "A malicious page makes the victim's browser send a request to a site where the victim is logged in (e.g. transfer money), using the victim's cookies", "<b>Anti-CSRF tokens</b>, SameSite cookies, re-authentication"],
  ["Clickjacking", "Invisible frame tricks the user into clicking a hidden button", "X-Frame-Options / CSP frame-ancestors"],
  ["Directory (path) traversal", "<code>../../etc/passwd</code> to read files outside the web folder", "Validate paths"],
  ["Command injection", "Input passed to an OS shell", "Avoid shell calls, validate input"],
  ["<b>Buffer overflow</b>", "Writing past the end of a buffer to overwrite memory (e.g. return address) and run attacker code", "Bounds checking, stack canaries, DEP/NX, ASLR"])
+ p("In the <b>OWASP Top 10</b> (2021 list) the number one web risk is <b>Broken Access Control</b>; Injection (including SQL injection and XSS) is third.")
+ h("Password attacks and other terms")
+ table(["Term", "Meaning"],
  ["<b>Brute-force</b>", "Try every possible password"],
  ["<b>Dictionary</b>", "Try words from a list of common passwords"],
  ["Hybrid", "Dictionary words with changes (india → India@123)"],
  ["Rainbow table", "Precomputed hash chains to reverse unsalted hashes (beaten by salt, [[n-hash]])"],
  ["Credential stuffing", "Using username/password pairs leaked from one site on other sites"],
  ["Password spraying", "One common password tried against many accounts (avoids lockouts)"],
  ["<b>Zero-day</b>", "Attack on a flaw the vendor does not yet know about or has not patched ('zero days' to fix it)"],
  ["<b>APT</b> (Advanced Persistent Threat)", "A long, stealthy, well-funded (often state-backed) campaign against a chosen target"],
  ["Supply-chain attack", "Compromising a trusted supplier's software update (SolarWinds, 2020)"],
  ["Watering-hole attack", "Infecting a website the target group often visits"],
  ["Drive-by download", "Malware installed just by visiting a page"],
  ["Typosquatting", "Registering misspelt domains (gooogle.com)"],
  ["Insider threat", "Attack by an employee or contractor with legitimate access"])
+ h("Wi-Fi security: WEP, WPA, WPA2, WPA3")
+ table(["", "<b>WEP</b>", "<b>WPA</b>", "<b>WPA2</b>", "<b>WPA3</b>"],
  ["Year", "1997 (original 802.11)", "2003 (stop-gap)", "2004 (<b>IEEE 802.11i</b>)", "2018"],
  ["Cipher", "<b>RC4</b>", "RC4 with <b>TKIP</b>", "<b>AES-CCMP</b> (AES in CCM mode)", "AES-CCMP / <b>GCMP-256</b> (enterprise 192-bit mode)"],
  ["Key / IV", "40- or 104-bit key + <b>24-bit IV</b> (sent in clear, repeats quickly)", "Per-packet keys, 48-bit IV", "128-bit AES", "128/192-bit"],
  ["Integrity", "<b>CRC-32</b> ICV (not cryptographic)", "Michael MIC", "CBC-MAC (inside CCMP)", "GMAC / CCMP"],
  ["Personal-mode handshake", "Shared key", "PSK + 4-way handshake", "PSK + 4-way handshake", "<b>SAE</b> ('Dragonfly'): resists offline dictionary attacks, gives forward secrecy"],
  ["Status", "<b>Broken</b> — cracked in minutes (weak IVs, FMS attack 2001)", "Broken (TKIP weaknesses)", "Secure with a strong passphrase; KRACK (2017) bug patched", "Current; <b>OWE</b> ('Enhanced Open') encrypts open café networks"])
+ ul("<b>Personal</b> mode (PSK) uses one shared passphrase; <b>Enterprise</b> mode uses <b>802.1X + RADIUS</b> with a separate login per user (see [[n-tls]]).",
     "<b>WPS</b> (Wi-Fi Protected Setup) PIN is a serious weakness: the 8-digit PIN's last digit is a checksum and the two halves are checked separately.",
     "Other Wi-Fi attacks: evil twin, rogue AP, <b>deauthentication</b> flood (forged management frames kick users off; fixed by 802.11w protected management frames, mandatory in WPA3), war-driving (searching for open networks while driving), MAC filtering bypass, hidden-SSID discovery.",
     "Wi-Fi standards themselves (802.11 a/b/g/n/ac/ax/be) are in [[n-wlan]].")
+ example("WPS PIN: 8 digits, but the last is a checksum, leaving 7. The router confirms the <b>first 4 digits</b> separately (10<sup>4</sup> = 10,000 possibilities) and then the <b>next 3</b> (10<sup>3</sup> = 1,000). "
          "Worst case = 10,000 + 1,000 = <b>11,000</b> guesses instead of 10<sup>7</sup> = 1,00,00,000. That is why WPS should be switched off.", "Numerical")
+ trap("A <b>virus needs a host file and user action</b>; a <b>worm spreads on its own</b> over the network; a <b>Trojan does not replicate</b>. Smurf uses <b>ICMP</b> + broadcast; Fraggle uses <b>UDP</b>. Ping of death = <b>oversized</b> packet (&gt; 65,535 bytes); teardrop = <b>overlapping fragments</b>; land = source equals destination. SYN flood is beaten by <b>SYN cookies</b>. MAC flooding makes a switch act like a <b>hub</b> (fix: port security). ARP spoofing leads to <b>MITM</b>. Vishing = voice, smishing = SMS, pharming = DNS redirection. SQL injection is stopped by <b>prepared statements</b>; CSRF by <b>tokens</b>; XSS by <b>output encoding</b>. WEP uses <b>RC4</b> with a <b>24-bit IV</b>; WPA = TKIP; <b>WPA2 = AES-CCMP</b> (802.11i); WPA3 = <b>SAE</b>. Replay is stopped by timestamps/nonces, not by encryption alone.")
+ key("DoS/DDoS (botnet, C&amp;C, Mirai 2016). SYN flood (half-open; SYN cookies); Smurf (ICMP echo to broadcast, spoofed victim source); Fraggle (UDP 7/19); ping of death (&gt; 65,535 bytes); teardrop (overlapping fragment offsets); land (src = dst); Slowloris (slow HTTP headers); amplification (DNS, NTP monlist, memcached; factor = reply/request; BCP 38). Spoofing: IP, ARP (→ MITM; Dynamic ARP Inspection), DNS cache poisoning (DNSSEC), MAC flooding (switch → hub; port security), rogue DHCP (DHCP snooping), evil twin. Replay → timestamps/nonces; sniffing = promiscuous mode, passive. Phishing / spear / whaling / vishing (voice) / smishing (SMS) / pharming (DNS). Virus (host + user), worm (self-spreading; Morris 1988, WannaCry 2017 via SMB 445), Trojan (no replication), rootkit, logic bomb, keylogger, ransomware, botnet. SQLi (' OR '1'='1; prepared statements), XSS (stored/reflected/DOM), CSRF (tokens). Zero-day = unpatched unknown flaw; APT = long stealthy campaign. WEP (RC4, 24-bit IV, CRC-32, broken) → WPA (TKIP) → WPA2 (802.11i, AES-CCMP) → WPA3 (SAE, GCMP-256, OWE). WPS PIN = 11,000 tries.", "Most likely to be asked")
)),
]
