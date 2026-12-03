from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 9 — Wireless, Mobile and Modern Networks"
NAV = "Wireless &amp; Modern"

GSM_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="GSM architecture: the mobile station talks over the Um air interface to the BTS; BTS connects over Abis to the BSC; together they form the base station subsystem. The BSC connects over the A interface to the MSC in the network switching subsystem, which uses the HLR, VLR, AuC and EIR databases, and reaches the fixed telephone network through the gateway MSC.">
  <rect class="d-box" x="10" y="95" width="90" height="50" rx="6"/><text class="d-label" x="55" y="117" text-anchor="middle">MS</text><text class="d-sub" x="55" y="134" text-anchor="middle">phone + SIM</text>
  <rect class="d-dash" x="140" y="62" width="250" height="110" rx="8"/><text class="d-sub" x="265" y="80" text-anchor="middle">BSS (radio side)</text>
  <rect class="d-box" x="155" y="95" width="80" height="50" rx="6"/><text class="d-label" x="195" y="117" text-anchor="middle">BTS</text><text class="d-sub" x="195" y="134" text-anchor="middle">tower radio</text>
  <rect class="d-box" x="295" y="95" width="80" height="50" rx="6"/><text class="d-label" x="335" y="117" text-anchor="middle">BSC</text><text class="d-sub" x="335" y="134" text-anchor="middle">controls BTSs</text>
  <rect class="d-dash" x="420" y="12" width="245" height="228" rx="8"/><text class="d-sub" x="476" y="34" text-anchor="middle">NSS (core)</text>
  <rect class="d-fill-accent" x="432" y="95" width="88" height="50" rx="6"/><rect class="d-box-accent" x="432" y="95" width="88" height="50" rx="6"/>
  <text class="d-label" x="476" y="117" text-anchor="middle">MSC</text><text class="d-sub" x="476" y="134" text-anchor="middle">switching</text>
  <rect class="d-box" x="565" y="24" width="88" height="34" rx="5"/><text class="d-label" x="609" y="46" text-anchor="middle">HLR</text>
  <rect class="d-box" x="565" y="70" width="88" height="34" rx="5"/><text class="d-label" x="609" y="92" text-anchor="middle">VLR</text>
  <rect class="d-box" x="565" y="116" width="88" height="34" rx="5"/><text class="d-label" x="609" y="138" text-anchor="middle">AuC</text>
  <rect class="d-box" x="565" y="162" width="88" height="34" rx="5"/><text class="d-label" x="609" y="184" text-anchor="middle">EIR</text>
  <rect class="d-box" x="432" y="196" width="88" height="32" rx="5"/><text class="d-label" x="476" y="217" text-anchor="middle">GMSC</text>
  <rect class="d-box" x="685" y="196" width="65" height="32" rx="5"/><text class="d-label" x="717" y="217" text-anchor="middle">PSTN</text>
  <path class="d-line" d="M100 120 L155 120"/><text class="d-mono" x="127" y="112" text-anchor="middle">Um</text>
  <path class="d-line" d="M235 120 L295 120"/><text class="d-mono" x="265" y="112" text-anchor="middle">Abis</text>
  <path class="d-line" d="M375 120 L432 120"/><text class="d-mono" x="404" y="112" text-anchor="middle">A</text>
  <path class="d-line" d="M520 110 L565 41"/><path class="d-line" d="M520 115 L565 87"/><path class="d-line" d="M520 125 L565 133"/><path class="d-line" d="M520 135 L565 179"/>
  <path class="d-line" d="M476 145 L476 196"/>
  <path class="d-line" d="M520 212 L685 212"/>
</svg>
<figcaption>GSM network. Radio side (BSS): BTS + BSC. Core (NSS): MSC with its databases — HLR (permanent subscriber record), VLR (visitors now in the area), AuC (authentication keys), EIR (handset IMEI list). Interfaces: <b>Um</b> (air), <b>Abis</b> (BTS–BSC), <b>A</b> (BSC–MSC).</figcaption>
</figure>
"""

SDN_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 260" role="img" aria-label="SDN architecture in three layers: applications at the top talk through the northbound API to the SDN controller (the control plane), which programs the flow tables of simple switches (the data plane) through the southbound API such as OpenFlow.">
  <rect class="d-box" x="60" y="12" width="600" height="50" rx="8"/>
  <text class="d-label" x="360" y="33" text-anchor="middle">Application layer</text>
  <text class="d-sub" x="360" y="51" text-anchor="middle">routing, firewall, load balancing, monitoring apps</text>
  <path class="d-line" d="M360 62 L360 98"/><polygon class="d-arrow" points="360,104 355,96 365,96"/>
  <text class="d-mono" x="372" y="86">northbound API (e.g. REST)</text>
  <rect class="d-fill-accent" x="60" y="104" width="600" height="50" rx="8"/><rect class="d-box-accent" x="60" y="104" width="600" height="50" rx="8"/>
  <text class="d-accent-text" x="360" y="125" text-anchor="middle">SDN controller = control plane (centralised)</text>
  <text class="d-sub" x="360" y="143" text-anchor="middle">global view of the network; e.g. OpenDaylight, ONOS, Ryu</text>
  <path class="d-line" d="M150 154 L150 192"/><polygon class="d-arrow" points="150,198 145,190 155,190"/>
  <path class="d-line" d="M360 154 L360 192"/><polygon class="d-arrow" points="360,198 355,190 365,190"/>
  <path class="d-line" d="M570 154 L570 192"/><polygon class="d-arrow" points="570,198 565,190 575,190"/>
  <text class="d-mono" x="372" y="180">southbound API (OpenFlow)</text>
  <rect class="d-box" x="60" y="198" width="180" height="50" rx="6"/><text class="d-label" x="150" y="220" text-anchor="middle">Switch</text><text class="d-sub" x="150" y="238" text-anchor="middle">flow table: match → action</text>
  <rect class="d-box" x="270" y="198" width="180" height="50" rx="6"/><text class="d-label" x="360" y="220" text-anchor="middle">Switch</text><text class="d-sub" x="360" y="238" text-anchor="middle">flow table: match → action</text>
  <rect class="d-box" x="480" y="198" width="180" height="50" rx="6"/><text class="d-label" x="570" y="220" text-anchor="middle">Switch</text><text class="d-sub" x="570" y="238" text-anchor="middle">flow table: match → action</text>
</svg>
<figcaption>Software-Defined Networking. The <b>control plane</b> (deciding where traffic goes) is taken out of every switch and placed in one central controller; switches keep only the <b>data plane</b> (forwarding packets by the rules they are given).</figcaption>
</figure>
"""

SECTIONS = [

S("n-cellular", "Cellular Networks: Concepts, 1G to 6G, GSM, LTE, 5G and Mobile IP", (
plain("A <b>cellular network</b> divides an area into many small zones called <b>cells</b>, each served by a low-power base station (tower). Because each tower's signal is weak, the <b>same frequencies can be reused</b> in cells far enough apart, so a limited amount of spectrum can serve millions of phones. When you move from one cell to the next, the call is passed on — a <b>handoff</b> (handover).",
      analogy="Think of a large exam hall split into rooms, each with its own invigilator speaking softly. Rooms far apart can use the same seat numbers without confusion. When a student walks from one room to another, the next invigilator takes over — that is a handoff.")
+ h("Basic cellular concepts")
+ table(["Term", "Meaning"],
  ["<b>Cell</b>", "Area covered by one base station; drawn as a <b>hexagon</b> (covers the plane with no gaps and is close to a circle)"],
  ["<b>Cluster</b> (size N)", "A group of N neighbouring cells that together use the whole set of channels once; each cell gets 1/N of them"],
  ["<b>Frequency reuse</b>", "The same channel set is used again in the next cluster. Valid cluster sizes: <b>N = i² + ij + j²</b> → 1, 3, 4, 7, 9, 12, 13, 16, 19, 21 …"],
  ["<b>Co-channel interference</b>", "Interference between cells that use the same frequencies; reduced by keeping them farther apart (bigger N)"],
  ["<b>Reuse distance</b>", "D = R√(3N), where R = cell radius; <b>Q = D/R = √(3N)</b> (co-channel reuse ratio)"],
  ["<b>Cell splitting</b>", "Dividing a busy cell into smaller cells (more reuse, more capacity)"],
  ["<b>Sectoring</b>", "Directional antennas split a cell into 3 sectors (120°) or 6 (60°) to cut interference"],
  ["Macro / micro / pico / <b>femto</b> cells", "From kilometres down to a few metres; a femtocell is a small home base station connected over broadband"],
  ["<b>Handoff (handover)</b>", "Passing an active call to a new cell or channel"],
  ["<b>Roaming</b>", "Using another operator's or another area's network; the home network keeps your record"],
  ["Location area, paging", "The network tracks which group of cells you are in and 'pages' all of them to find you for an incoming call"])
+ example("A system has 33 MHz of spectrum. Each simplex channel is 25 kHz, so one duplex (two-way) channel needs 50 kHz.<br>"
          "Total duplex channels = 33 MHz / 50 kHz = <b>660</b>.<br>"
          "N = 4 → 660 / 4 = <b>165</b> channels per cell. N = 7 → 660 / 7 ≈ <b>94</b> per cell (94.3: some cells get 95, some 94). N = 12 → <b>55</b> per cell.<br>"
          "Reuse ratio for N = 7: Q = √(3 × 7) = √21 ≈ 4.58. If R = 2 km, co-channel cells are D ≈ 9.17 km apart. For N = 3: Q = 3; N = 4: Q ≈ 3.46; N = 12: Q = 6.<br>"
          "If a 7-cell cluster is repeated 20 times over the city, total capacity = 20 × 660 = <b>13,200</b> channels at once. Smaller N → more capacity but more interference.", "Numerical")
+ h("Handoff types")
+ table(["Type", "Meaning", "Used in"],
  ["<b>Hard handoff</b>", "<b>Break before make</b>: the old link is dropped, then the new one starts (a tiny gap)", "GSM (FDMA/TDMA), LTE"],
  ["<b>Soft handoff</b>", "<b>Make before break</b>: the phone talks to two or more base stations at once for a while", "CDMA (IS-95), UMTS/WCDMA"],
  ["Softer handoff", "Between two sectors of the same base station", "CDMA"],
  ["Horizontal vs vertical", "Same technology (cell to cell) vs between technologies (4G to Wi-Fi)", ""],
  ["Mobile-assisted handoff (MAHO)", "The phone measures nearby towers and reports; the network decides", "GSM"])
+ h("Mobile generations")
+ table(["Gen", "First launch (world)", "Main technology", "Access method", "Typical / target speed", "What it added", "India"],
  ["<b>1G</b>", "1979 (Japan, NTT); AMPS in US 1983", "<b>Analog</b> voice: AMPS, NMT, TACS", "<b>FDMA</b>", "≈ 2.4 kbps", "Mobile voice only; no security", "Not really used; India started with 2G"],
  ["<b>2G</b>", "1991 (Finland, GSM)", "<b>Digital</b>: GSM, IS-95 (cdmaOne)", "<b>TDMA</b> (GSM) / CDMA (IS-95)", "9.6–14.4 kbps", "Digital voice, <b>SMS</b>, encryption", "First mobile call <b>31 July 1995</b> (Kolkata–Delhi, Jyoti Basu to Sukh Ram)"],
  ["2.5G <b>GPRS</b>", "about 2000", "Packet data over GSM", "TDMA", "up to ≈ 114 kbps (171 theoretical)", "Always-on data, MMS, WAP", ""],
  ["2.75G <b>EDGE</b>", "about 2003", "8-PSK on GSM", "TDMA", "up to ≈ 384 kbps", "Faster data", ""],
  ["<b>3G</b>", "2001 (Japan, NTT DoCoMo)", "UMTS/<b>WCDMA</b>, CDMA2000, TD-SCDMA (ITU <b>IMT-2000</b>)", "<b>CDMA</b>", "384 kbps – 2 Mbps; HSPA 14.4 Mbps, HSPA+ 21–42 Mbps", "Mobile Internet, video calls", "<b>December 2008</b> (MTNL Delhi), BSNL 2009; private operators after the 2010 auction"],
  ["<b>4G</b>", "2009 (Stockholm/Oslo, LTE)", "<b>LTE</b>, LTE-Advanced, mobile WiMAX (ITU <b>IMT-Advanced</b>)", "<b>OFDMA</b> down, SC-FDMA up; MIMO", "Target 100 Mbps moving, 1 Gbps stationary", "<b>All-IP</b> network, VoLTE, HD video", "<b>April 2012</b> (Airtel, Kolkata); mass use after Reliance <b>Jio, September 2016</b>; BSNL's indigenous 4G stack in 2025"],
  ["<b>5G</b>", "April 2019 (South Korea, US)", "<b>5G NR</b>; massive MIMO, beamforming, mmWave (ITU <b>IMT-2020</b>)", "OFDMA (flexible numerology)", "Peak <b>20 Gbps</b> down / 10 Gbps up; latency <b>1 ms</b>", "eMBB, URLLC, mMTC, network slicing", "Launched <b>1 October 2022</b> (India Mobile Congress, New Delhi)"],
  ["<b>6G</b>", "Expected about 2030 (ITU <b>IMT-2030</b>)", "Terahertz bands, AI-native network, sensing + communication, satellites integrated", "Under research", "Targets around 1 Tbps peak, sub-millisecond latency", "Holographic and immersive services", "<b>Bharat 6G Vision</b> released March 2023; Bharat 6G Alliance (2023)"])
+ p("Memory line for access methods: <b>1G FDMA → 2G TDMA → 3G CDMA → 4G/5G OFDMA</b>. 1G was analog; everything from 2G is digital. 4G is the first <b>all-IP</b> generation (voice too, as VoLTE).")
+ h("GSM (Global System for Mobile communications)")
+ p("GSM is the 2G standard from <b>ETSI</b> (the name first meant 'Groupe Spécial Mobile', 1982). It uses <b>FDMA + TDMA</b>: the band is cut into <b>200 kHz carriers</b>, and each carrier is shared by <b>8 users</b> in time slots.")
+ GSM_SVG
+ table(["Part", "Full form", "Job"],
  ["<b>MS</b>", "Mobile Station", "Handset (ME, Mobile Equipment, identified by <b>IMEI</b>) + <b>SIM</b>"],
  ["<b>SIM</b>", "Subscriber Identity Module", "Smart card holding the <b>IMSI</b> and the secret key <b>Ki</b> (128-bit); runs the A3/A8 algorithms"],
  ["<b>BTS</b>", "Base Transceiver Station", "Radio equipment and antenna of one cell; talks to phones over the air"],
  ["<b>BSC</b>", "Base Station Controller", "Controls many BTSs: allocates channels, manages <b>handoffs</b> between its BTSs, power control"],
  ["BSS", "Base Station Subsystem", "BTS + BSC (the radio side)"],
  ["<b>MSC</b>", "Mobile Switching Centre", "The telephone exchange of the mobile network: call set-up, routing, handoffs between BSCs, billing records"],
  ["GMSC", "Gateway MSC", "Connects to other networks (PSTN, other operators)"],
  ["<b>HLR</b>", "Home Location Register", "<b>Permanent</b> database of the operator's own subscribers: IMSI, number, services, current VLR"],
  ["<b>VLR</b>", "Visitor Location Register", "<b>Temporary</b> copy of data for subscribers <b>currently in this MSC's area</b> (including roamers); usually built into the MSC"],
  ["<b>AuC</b>", "Authentication Centre", "Holds every subscriber's Ki; makes authentication triplets"],
  ["<b>EIR</b>", "Equipment Identity Register", "Lists of handset IMEIs: white (allowed), grey (watched), <b>black (stolen, blocked)</b>"],
  ["OSS / OMC", "Operation Support Subsystem", "Network management"])
+ table(["GSM fact", "Value"],
  ["GSM-900 bands", "Uplink <b>890–915 MHz</b>, downlink <b>935–960 MHz</b> (duplex spacing 45 MHz)"],
  ["GSM-1800 (DCS)", "1710–1785 / 1805–1880 MHz. India uses both 900 and 1800 MHz"],
  ["Carriers", "25 MHz / 200 kHz = 125 → <b>124</b> usable carriers in GSM-900"],
  ["Users per carrier", "<b>8</b> time slots → 124 × 8 = 992 full-rate channels"],
  ["TDMA frame", "<b>4.615 ms</b> (8 slots of about <b>577 µs</b>, each 156.25 bits)"],
  ["Gross bit rate per carrier", "<b>270.833 kbps</b>; modulation <b>GMSK</b>"],
  ["Speech codec", "Full rate 13 kbps"],
  ["Identities", "<b>IMSI</b> (15 digits: MCC 3 + MNC 2–3 + MSIN; India's MCC is 404/405); <b>IMEI</b> (15 digits, dial *#06#); <b>MSISDN</b> (your phone number); <b>TMSI</b> (temporary ID sent over the air instead of the IMSI for privacy)"],
  ["Security algorithms", "<b>A3</b> authentication (gives 32-bit SRES from 128-bit RAND + Ki), <b>A8</b> cipher-key generation (64-bit Kc), <b>A5</b> air encryption (A5/1; A5/2 weak; A5/3 = KASUMI)"],
  ["Weakness", "Only the <b>network authenticates the phone</b>, not the other way round → fake base stations ('IMSI catchers'). 3G/4G fixed this with <b>mutual authentication</b> (AKA)"])
+ ul("<b>GPRS</b> adds packet switching with two core nodes: <b>SGSN</b> (Serving GPRS Support Node: mobility and sessions) and <b>GGSN</b> (Gateway GPRS Support Node: the gateway to the Internet).",
     "<b>3G UMTS</b>: radio network UTRAN = <b>Node B</b> (base station) + <b>RNC</b> (Radio Network Controller); 5 MHz WCDMA carriers.")
+ h("LTE (4G)")
+ table(["Item", "Fact"],
  ["Radio network (E-UTRAN)", "Only <b>eNodeB</b> (evolved Node B) — no separate controller; eNodeBs talk to each other over the X2 interface"],
  ["Core (EPC, Evolved Packet Core)", "<b>MME</b> (Mobility Management Entity: signalling, tracking, authentication), <b>S-GW</b> (Serving Gateway: user data anchor), <b>P-GW</b> (PDN Gateway: link to the Internet, gives the phone its IP address), <b>HSS</b> (Home Subscriber Server, the successor of HLR/AuC), PCRF (policy and charging)"],
  ["All-IP", "No circuit-switched voice; voice is <b>VoLTE</b> (over IMS) or falls back to 2G/3G (CSFB)"],
  ["Air interface", "<b>OFDMA</b> downlink, <b>SC-FDMA</b> uplink (saves phone battery); <b>MIMO</b>; FDD and TDD versions"],
  ["Numbers", "10 ms frame, 1 ms subframe, 15 kHz subcarriers, resource block = 12 subcarriers (180 kHz); channel widths 1.4–20 MHz; LTE-Advanced adds <b>carrier aggregation</b> (up to 5 × 20 MHz)"],
  ["Standards", "3GPP Release 8 (LTE, 2008), Release 10 (LTE-Advanced, 'true 4G'), Release 15 (first 5G NR)"])
+ h("5G")
+ table(["Item", "Fact"],
  ["Three usage scenarios (ITU)", "<b>eMBB</b> — enhanced Mobile Broadband (high speed); <b>URLLC</b> — Ultra-Reliable Low-Latency Communications (remote surgery, factory robots, self-driving); <b>mMTC</b> — massive Machine-Type Communications (millions of IoT sensors)"],
  ["IMT-2020 targets", "Peak 20 Gbps down / 10 Gbps up; user rate 100 Mbps; latency <b>1 ms</b> (URLLC); <b>10<sup>6</sup> devices per km²</b>; mobility 500 km/h"],
  ["Frequency ranges", "<b>FR1</b> 'sub-6 GHz' (410 MHz – 7.125 GHz) and <b>FR2 mmWave</b> (about 24–52 GHz): huge bandwidth, very short range, blocked by walls → many <b>small cells</b>"],
  ["India's 5G bands", "Mainly <b>3.3–3.67 GHz</b> (n78, mid-band), <b>26 GHz</b> (mmWave) and 700 MHz; spectrum auctioned July–August 2022"],
  ["Key techniques", "<b>Massive MIMO</b> (dozens to hundreds of antennas), <b>beamforming</b>, flexible OFDM numerology, TDD, edge computing (MEC)"],
  ["<b>Network slicing</b>", "Several virtual, independent 'slices' on one physical network, each tuned for a use (a URLLC slice for a factory, an eMBB slice for phones) — built on SDN/NFV ([[n-modern]])"],
  ["Network", "Base station = <b>gNB</b> (gNodeB); 5G Core (5GC) is <b>service-based</b>: AMF (access and mobility), SMF (session), <b>UPF</b> (user-plane function), AUSF, UDM, PCF, NRF, NSSF (slice selection)"],
  ["NSA vs SA", "<b>Non-Standalone</b>: 5G radio + 4G core with a 4G anchor (first roll-outs); <b>Standalone</b>: 5G radio + 5G core (needed for slicing, URLLC)"])
+ h("Mobile IP — keeping one IP address while moving")
+ p("Normally your IP address belongs to the network you are in, so moving to another network would break TCP connections. <b>Mobile IP</b> (RFC 5944 for IPv4; Mobile IPv6 RFC 6275) lets a host keep its <b>home address</b> wherever it goes.")
+ table(["Term", "Meaning"],
  ["Home address", "The host's permanent IP address on its home network"],
  ["<b>Home agent (HA)</b>", "A router on the home network that keeps track of where the host is and forwards packets to it"],
  ["<b>Foreign agent (FA)</b>", "A router on the visited network that helps the visiting host (gives a care-of address, delivers tunnelled packets)"],
  ["<b>Care-of address (CoA)</b>", "The host's temporary address in the foreign network. <b>Foreign-agent CoA</b> = the FA's own address (shared by many visitors); <b>co-located CoA</b> = an address the host gets itself (e.g. by DHCP)"],
  ["Correspondent node", "Any host talking to the mobile host"])
+ ol("<b>Agent discovery</b>: agents send <b>agent advertisements</b> (extensions of ICMP router advertisements); a host may send an <b>agent solicitation</b>.",
     "<b>Registration</b>: the mobile host registers its CoA with the home agent (through the FA), using <b>UDP port 434</b>; registrations have a lifetime and must be renewed.",
     "<b>Data transfer</b>: the correspondent sends to the home address; the HA intercepts and <b>tunnels</b> the packet (IP-in-IP encapsulation) to the CoA; the FA unwraps and delivers. Replies go straight from the mobile host to the correspondent.")
+ ul("<b>Triangle routing</b>: correspondent → HA → mobile host, but mobile host → correspondent directly — inefficient when the host is far from home. <b>Double crossing</b> is the worst case (host and correspondent in the same foreign network). <b>Route optimisation</b> (binding updates) lets the correspondent send directly to the CoA.",
     "Mobile IPv6 needs <b>no foreign agent</b> (the host gets its own CoA by autoconfiguration) and has route optimisation built in.")
+ trap("A <b>hexagon</b> is used to model a cell. Valid cluster sizes come from N = i² + ij + j² (so 5, 6, 8, 10, 11 are <b>not</b> valid). <b>Bigger N = less interference but less capacity</b>. Hard handoff = break-before-make (GSM); soft = make-before-break (CDMA). <b>HLR is permanent</b>, <b>VLR is temporary</b>; <b>EIR</b> checks the handset (IMEI), <b>AuC</b> checks the subscriber (SIM key). <b>BSC</b> (not MSC) handles handoffs between BTSs under it. GSM carrier = <b>200 kHz</b>, 8 slots; 3G is CDMA-based; 4G uses <b>OFDMA</b> and is <b>all-IP</b>. LTE has <b>no RNC/BSC</b>. India's 5G launch: <b>1 October 2022</b>. In Mobile IP the <b>home agent</b> tunnels packets to the <b>care-of address</b>; registration uses UDP 434.")
+ key("Cell = hexagon; N = i² + ij + j² (1, 3, 4, 7, 9, 12, 13 …); D = R√(3N), Q = √(3N) (N = 7 → 4.58); channels per cell = total/N (660 channels, N = 7 → ≈ 94). Hard handoff (GSM, break-before-make) vs soft (CDMA, make-before-break). 1G analog FDMA (1979 Japan; AMPS); 2G GSM TDMA, SMS (1991 Finland; India 31 July 1995); GPRS 2.5G, EDGE 2.75G; 3G WCDMA/CDMA2000 IMT-2000 (India Dec 2008, MTNL); 4G LTE OFDMA, all-IP, IMT-Advanced (India April 2012 Airtel Kolkata; Jio Sept 2016); 5G NR IMT-2020, eMBB/URLLC/mMTC, 20 Gbps, 1 ms, 10<sup>6</sup>/km², mmWave, massive MIMO, slicing (India 1 Oct 2022); 6G ≈ 2030 IMT-2030, Bharat 6G Vision 2023. GSM: MS (ME + SIM), BTS, BSC (BSS), MSC, HLR (permanent), VLR (temporary), AuC (Ki), EIR (IMEI, stolen phones); Um/Abis/A; 200 kHz × 8 slots, 124 carriers, 4.615 ms frame, 270.833 kbps, GMSK; A3/A8/A5; IMSI/IMEI 15 digits. GPRS: SGSN, GGSN. UMTS: Node B + RNC. LTE: eNodeB, EPC (MME, S-GW, P-GW, HSS). 5G: gNB, AMF/SMF/UPF, NSA vs SA. Mobile IP: home agent, foreign agent, care-of address, UDP 434, IP-in-IP tunnel, triangle routing.", "Most likely to be asked")
)),

S("n-short", "Short-Range and Other Wireless: Bluetooth, Zigbee, NFC, RFID, LPWAN, WiMAX, Li-Fi and Satellite Internet", (
plain("Not every wireless link is Wi-Fi or mobile data. Small gadgets use <b>short-range, low-power</b> radios (Bluetooth, Zigbee, NFC, RFID); sensors spread over a whole city use <b>long-range, very-low-data-rate</b> radios (LoRa, NB-IoT); and remote places use <b>satellites</b>. Each trades off <b>range</b>, <b>speed</b> and <b>battery life</b>: you can usually have only two of the three.",
      analogy="Like ways of talking: NFC is whispering in someone's ear, Bluetooth is chatting across a table, Wi-Fi is speaking across a room, LoRa is a slow shout across a valley, and a satellite is a radio broadcast heard across the whole country.")
+ h("Bluetooth (IEEE 802.15.1)")
+ table(["Item", "Fact"],
  ["Origin", "<b>Ericsson</b>, 1994; Bluetooth SIG (Special Interest Group) formed 1998. Named after the Danish king <b>Harald 'Bluetooth' Gormsson</b>, who united tribes — as Bluetooth unites devices"],
  ["Type of network", "<b>WPAN</b> (Wireless Personal Area Network); IEEE standard <b>802.15.1</b> (the SIG now maintains the specification)"],
  ["Band", "<b>2.4 GHz ISM</b> band (2.402–2.480 GHz)"],
  ["Spread spectrum", "<b>FHSS</b>: Classic Bluetooth hops over <b>79 channels of 1 MHz</b> at <b>1600 hops per second</b> (one hop per 625 µs slot); adaptive hopping avoids busy Wi-Fi channels"],
  ["<b>Piconet</b>", "<b>1 master (primary) + up to 7 active slaves</b> (8 active devices; 3-bit active member address); up to <b>255 parked</b> slaves"],
  ["<b>Scatternet</b>", "Two or more piconets linked by a device that belongs to both (a slave in one can be a slave or the master in another)"],
  ["Access", "TDD: master sends in even slots, slaves answer in odd slots; slaves talk only to the master"],
  ["Links", "<b>SCO</b> (Synchronous Connection-Oriented, reserved slots for voice) and <b>ACL</b> (Asynchronous Connection-Less, for data)"],
  ["Stack", "Radio, baseband, LMP (Link Manager Protocol), <b>L2CAP</b> (Logical Link Control and Adaptation), RFCOMM (serial-port emulation), SDP (Service Discovery), OBEX; profiles: A2DP (audio), HFP (hands-free), HID (keyboard/mouse)"],
  ["Power classes / range", "Class 1: 100 mW ≈ 100 m; <b>Class 2: 2.5 mW ≈ 10 m</b> (most phones); Class 3: 1 mW ≈ 1 m"],
  ["Versions and speeds", "1.x: 1 Mbps (Basic Rate); <b>2.0 + EDR</b> (2004): 3 Mbps; 3.0 + HS (2009): up to 24 Mbps using a Wi-Fi link; <b>4.0</b> (2010): adds <b>Bluetooth Low Energy (BLE)</b>; <b>5.0</b> (2016): BLE at 2 Mbps, 4× range, 8× broadcast capacity; 5.x adds direction finding, LE Audio"],
  ["BLE", "Very low power (coin-cell batteries for years); <b>40 channels of 2 MHz</b> (3 for advertising); fitness bands, beacons, contact-tracing apps"],
  ["Attacks", "<b>Bluejacking</b> (sending unsolicited messages), <b>bluesnarfing</b> (stealing data), <b>bluebugging</b> (taking control)"])
+ example("Hops per second = 1 / slot time = 1 / 625 µs = <b>1600</b>. Classic channels = (2480 − 2402) MHz / 1 MHz + 1 = <b>79</b>. "
          "Maximum devices in a piconet that are active = 1 + 7 = <b>8</b>; two piconets sharing one bridge device form a scatternet.", "Numerical")
+ h("Zigbee (built on IEEE 802.15.4) and Z-Wave")
+ table(["Item", "Fact"],
  ["Purpose", "<b>Low-rate, low-power</b> WPAN for sensors and home/industrial automation; batteries last years"],
  ["Standard", "<b>IEEE 802.15.4</b> gives the physical and MAC layers; the Zigbee Alliance (now the Connectivity Standards Alliance, which also makes <b>Matter</b>) adds network and application layers"],
  ["Bands and data rates", "<b>2.4 GHz: 250 kbps</b> (16 channels); 868 MHz (Europe): 20 kbps; 915 MHz (Americas): 40 kbps"],
  ["Range", "10–100 m per hop; longer through <b>mesh</b> relaying"],
  ["Topologies", "Star, tree, <b>mesh</b>"],
  ["Device roles", "<b>Coordinator</b> (one per network; starts it), <b>router</b>, <b>end device</b> (can sleep). Full-function vs reduced-function devices"],
  ["Size", "16-bit short addresses → up to about 65,000 nodes"],
  ["Security", "AES-128"],
  ["Z-Wave", "Rival home-automation mesh in <b>sub-GHz</b> bands (868/908 MHz), up to 232 devices, ≈ 100 kbps"])
+ h("NFC and RFID")
+ table(["", "<b>RFID</b> (Radio-Frequency Identification)", "<b>NFC</b> (Near-Field Communication)"],
  ["What", "A reader reads tiny tags (chip + antenna) by radio, without line of sight", "A special kind of HF RFID for <b>two-way</b> exchange between phones, cards and readers"],
  ["Frequencies", "<b>LF 125–134 kHz</b> (≈ 10 cm; animal tags, access cards); <b>HF 13.56 MHz</b> (≈ 1 m; library books, smart cards); <b>UHF 860–960 MHz</b> (several metres; supply chain, toll tags); microwave 2.45 GHz", "<b>13.56 MHz</b> only"],
  ["Range", "Centimetres to metres (passive); up to ~100 m (active)", "<b>About 4 cm</b> (at most ≈ 10 cm) — short range is a security feature"],
  ["Speed", "Low", "<b>106, 212 or 424 kbps</b>"],
  ["Tag power", "<b>Passive</b> (no battery; powered by the reader's field), <b>active</b> (own battery, transmits by itself), semi-passive (battery for the chip only)", "One side may be passive (a card or tag)"],
  ["Modes", "Read only / read–write", "<b>Reader/writer</b>, <b>peer-to-peer</b>, <b>card emulation</b> (phone acts as a contactless card)"],
  ["Examples", "<b>FASTag</b> (passive UHF RFID for highway tolls in India), warehouse pallets, passports' chips, metro tokens", "Tap-to-pay (contactless RuPay/Visa cards, Google Pay tap), pairing headphones, smart posters"])
+ h("LPWAN — Low-Power Wide-Area Networks (for IoT)")
+ table(["Technology", "Spectrum", "Range", "Data rate", "Notes"],
  ["<b>LoRa / LoRaWAN</b>", "Licence-free sub-GHz ISM (<b>865–867 MHz in India</b>)", "2–5 km urban, 15+ km rural", "≈ 0.3–50 kbps", "LoRa = physical layer (<b>chirp spread spectrum</b>, by Semtech); LoRaWAN = MAC/network protocol from the LoRa Alliance; star-of-stars: devices → gateways → network server"],
  ["Sigfox", "Licence-free sub-GHz", "10–40 km", "≈ 100 bps", "Ultra-narrow-band; tiny messages (12-byte payload), limited messages per day"],
  ["<b>NB-IoT</b>", "<b>Licensed</b> cellular (3GPP Release 13)", "Several km; deep indoor", "Tens of kbps (≈ 200 kHz carrier)", "Runs on mobile operators' networks; smart meters"],
  ["LTE-M (Cat-M1)", "Licensed cellular", "Several km", "Up to ≈ 1 Mbps", "Supports mobility and even voice; wearables, trackers"])
+ h("WiMAX (IEEE 802.16)")
+ ul("<b>Worldwide Interoperability for Microwave Access</b>: a <b>wireless MAN</b> technology for 'last-mile' broadband, promoted by the WiMAX Forum.",
     "Versions: 802.16 (2001, 10–66 GHz, line of sight), <b>802.16d / 802.16-2004 (fixed WiMAX)</b>, <b>802.16e-2005 (mobile WiMAX)</b>, 802.16m (WiMAX 2, an IMT-Advanced 4G technology).",
     "Uses <b>OFDM/OFDMA</b> and a <b>connection-oriented MAC with QoS classes</b> (UGS for constant-rate voice, rtPS, nrtPS, best effort).",
     "Commonly quoted figures: range up to about 50 km in theory (a few km in practice), speeds up to about 70 Mbps shared.",
     "Lost out to LTE worldwide; in India BSNL used it for some rural broadband.")
+ h("Li-Fi (Light Fidelity)")
+ ul("Data sent by switching <b>LED lights</b> on and off faster than the eye can see (<b>visible light communication</b>, VLC). Term coined by <b>Prof. Harald Haas</b> (University of Edinburgh) in a 2011 TED talk.",
     "Very high speeds possible (gigabits per second in labs); visible light spectrum is huge (about 400–800 THz) and needs no licence.",
     "Light <b>does not pass through walls</b> → more secure and no interference with radio equipment (useful in hospitals, aircraft, chemical plants); but it needs light to be on and a fairly clear path.",
     "Standards: IEEE <b>802.15.7</b> (VLC) and IEEE <b>802.11bb</b> (2023, light communication within the Wi-Fi family).")
+ h("Satellite internet: VSAT and LEO constellations")
+ table(["", "<b>VSAT</b> on GEO satellites", "<b>LEO constellations</b>"],
  ["Full form / idea", "Very Small Aperture Terminal: a small dish (≈ 0.75–2.4 m, under 3 m) talking to a <b>geostationary</b> satellite", "Thousands of small satellites in Low Earth Orbit, moving fast across the sky"],
  ["Altitude", "≈ 35,786 km", "≈ 500–1,200 km (Starlink ≈ 550 km; OneWeb ≈ 1,200 km)"],
  ["Delay", "One-way (ground → satellite → ground) at least ≈ 240 ms; round trip ≈ 480 ms or more", "Round trip about 20–40 ms in practice"],
  ["Topology", "Usually <b>star</b>: remote VSATs ↔ a big <b>hub</b> station; mesh possible", "Phased-array user dish tracks satellites; handovers between satellites; inter-satellite laser links"],
  ["Bands", "C (4/6 GHz), <b>Ku</b> (12/14 GHz), <b>Ka</b> (20/30 GHz); uplink frequency higher than downlink", "Ku / Ka"],
  ["Uses", "Bank ATMs, stock-exchange trading terminals, lottery, NICNET, ships and oil rigs, remote villages, disaster relief", "Home and rural broadband, aircraft, ships, military"])
+ example("GEO: signal goes up 35,786 km and down 35,786 km. One-way delay ≥ (2 × 35,786 km) / (3 × 10<sup>5</sup> km/s) ≈ <b>0.239 s</b>; a request and its reply ≈ <b>0.477 s</b> (more if the user is not directly under the satellite). "
          "LEO at 550 km: (2 × 550) / (3 × 10<sup>5</sup>) ≈ <b>3.7 ms</b> one way, ≈ 7.3 ms round trip at best. This is why LEO feels like ground broadband and GEO feels sluggish for gaming and video calls.", "Numerical")
+ p("India: under the <b>Telecommunications Act, 2023</b>, satellite spectrum is assigned administratively rather than auctioned. By 2025 the Department of Telecommunications had granted satellite-broadband (GMPCS) licences to <b>Eutelsat OneWeb</b>, <b>Jio-SES</b> and <b>Starlink</b>; space-segment approvals come from <b>IN-SPACe</b>. Check the latest status of commercial launch before the exam.")
+ h("Comparison at a glance")
+ table(["Technology", "Standard", "Band", "Range", "Data rate"],
  ["NFC", "ISO/IEC 18092, 14443", "13.56 MHz", "≈ 4 cm", "106–424 kbps"],
  ["RFID (passive UHF)", "ISO 18000-6 / EPC Gen2", "860–960 MHz", "Up to ≈ 10 m", "Low"],
  ["Bluetooth Classic", "802.15.1", "2.4 GHz", "≈ 10 m (class 2)", "1–3 Mbps"],
  ["BLE", "Bluetooth 4.0+", "2.4 GHz", "10–100 m", "1–2 Mbps"],
  ["Zigbee", "802.15.4", "2.4 GHz / 868 / 915 MHz", "10–100 m (mesh)", "250 kbps max"],
  ["Infrared (IrDA)", "IrDA", "Infrared light", "≈ 1 m, line of sight", "Up to 4 Mbps (common)"],
  ["UWB", "802.15.4z", "3.1–10.6 GHz", "≈ 10 m", "Precise location (digital car keys, item trackers)"],
  ["Wi-Fi", "802.11 ([[n-wlan]])", "2.4 / 5 / 6 GHz", "≈ 50–100 m", "Up to multi-Gbps"],
  ["WiMAX", "802.16", "2–66 GHz", "km", "Tens of Mbps"],
  ["LoRaWAN", "LoRa Alliance", "Sub-GHz", "km", "0.3–50 kbps"],
  ["Li-Fi", "802.11bb / 802.15.7", "Visible light", "One room", "Gbps (lab)"])
+ trap("Bluetooth = <b>802.15.1</b>, Zigbee = <b>802.15.4</b>, WiMAX = <b>802.16</b>, Wi-Fi = 802.11 — do not mix them. A piconet has <b>8 active</b> devices (1 master + 7 slaves), not 8 slaves. Bluetooth uses <b>FHSS</b> (1600 hops/s, 79 channels). NFC works at <b>13.56 MHz</b> and only a few centimetres. <b>FASTag is RFID</b> (passive UHF), not NFC. Passive RFID tags have <b>no battery</b>. LoRa is the radio modulation; LoRaWAN is the network protocol. NB-IoT uses <b>licensed</b> spectrum; LoRa and Sigfox use licence-free bands. Li-Fi cannot pass through walls. GEO delay ≈ 240 ms one way; LEO is much lower.")
+ key("Bluetooth: Ericsson 1994, IEEE 802.15.1, 2.4 GHz, FHSS 79 × 1 MHz, 1600 hops/s, 625 µs slot; piconet = 1 master + 7 active (255 parked); scatternet = linked piconets; SCO (voice) / ACL (data); class 2 ≈ 10 m; BLE from 4.0 (40 × 2 MHz channels); 5.0 in 2016; bluejacking/bluesnarfing/bluebugging. Zigbee: 802.15.4, 250 kbps at 2.4 GHz, mesh, coordinator/router/end device, AES-128. NFC: 13.56 MHz, ≈ 4 cm, 106/212/424 kbps, reader / peer-to-peer / card-emulation modes. RFID: LF 125 kHz, HF 13.56 MHz, UHF 860–960 MHz; passive (no battery) vs active; FASTag = UHF RFID. LPWAN: LoRa (chirp spread spectrum, 865–867 MHz India), Sigfox, NB-IoT and LTE-M (licensed). WiMAX: 802.16, 16d fixed, 16e mobile, OFDMA, WMAN. Li-Fi: LED light, Harald Haas 2011, 802.11bb. VSAT: small dish (&lt; 3 m) + GEO, star via hub, C/Ku/Ka bands; GEO one-way ≈ 240 ms; LEO (Starlink ≈ 550 km) ≈ 20–40 ms RTT.", "Most likely to be asked")
)),

S("n-modern", "Modern Networking: SDN, NFV, Cloud, CDN, IoT, Edge, Data Centres and India's Networks", (
plain("Modern networks are run more and more by <b>software</b>. <b>SDN</b> takes the 'brain' out of every switch and puts it in one central controller; <b>NFV</b> turns hardware boxes (firewalls, routers, load balancers) into programs running on ordinary servers; the <b>cloud</b> rents out computers and networks on demand; <b>CDNs</b> keep copies of popular content close to users; and <b>IoT</b> connects billions of small sensors with light-weight protocols such as MQTT and CoAP.",
      analogy="Traditional networking is like every traffic signal in a city deciding on its own. SDN is a central traffic-control room that sees the whole city and sets every signal from one screen. NFV is replacing special-purpose signal hardware with apps running on standard computers.")
+ h("Software-Defined Networking (SDN)")
+ SDN_SVG
+ table(["Plane", "Job", "In SDN"],
  ["<b>Data plane</b> (forwarding plane)", "Moves each packet from an input port to an output port, using a table", "Stays in the switches"],
  ["<b>Control plane</b>", "Decides the paths (runs routing protocols, builds the tables)", "<b>Moved to a central controller</b>"],
  ["Management plane", "Configuration, monitoring", "Applications on top of the controller"])
+ ul("Key ideas: (1) <b>separation of control and data planes</b>; (2) <b>centralised (logically) control</b> with a global view; (3) the network is <b>programmable</b> through open interfaces; (4) forwarding based on <b>flows</b>, not just destination IP.",
     "<b>Southbound API</b>: controller ↔ switches — <b>OpenFlow</b> is the best-known (also NETCONF, P4). <b>Northbound API</b>: controller ↔ applications (usually REST). East–west interfaces connect controllers to each other.",
     "<b>OpenFlow</b> came out of <b>Stanford</b> (about 2008); the <b>Open Networking Foundation (ONF, 2011)</b> manages it. Switch–controller channel on TCP port <b>6653</b> (optionally TLS).",
     "An OpenFlow <b>flow-table entry</b> has match fields (in-port, MAC addresses, VLAN, IP addresses, protocol, TCP/UDP ports), priority, <b>counters</b>, <b>instructions/actions</b> (forward to port, drop, flood, modify header, send to controller) and timeouts. A packet that matches no entry (a <b>table miss</b>) is usually sent to the controller as a <b>Packet-In</b>; the controller replies with a <b>Flow-Mod</b> that installs a rule.",
     "Controllers: NOX/POX (first), Floodlight, <b>OpenDaylight</b>, <b>ONOS</b>, Ryu. Google's B4 inter-data-centre WAN was an early large SDN deployment.",
     "Pros: central view, faster changes, vendor neutrality, cheaper 'white-box' switches. Cons: the controller is a single point of failure and a juicy target (so controllers are clustered), extra latency for new flows.",
     "<b>SD-WAN</b> applies SDN ideas to branch-office WAN links: a central controller steers traffic across MPLS, broadband and 4G/5G links by policy.")
+ h("Network Functions Virtualisation (NFV)")
+ ul("Runs network functions — firewall, router, NAT, load balancer, IDS, the mobile core — as <b>software (VNFs, Virtual Network Functions)</b> on standard servers instead of dedicated hardware appliances.",
     "Started by a group of telecom operators through <b>ETSI</b> (white paper, 2012).",
     "Parts: <b>NFVI</b> (the servers, storage, network and hypervisor), <b>VNFs</b>, and <b>MANO</b> (Management and Orchestration: NFV Orchestrator, VNF Manager, Virtualised Infrastructure Manager such as OpenStack). Container versions are called CNFs.",
     "Benefits: lower cost, scale up/down in minutes, new services without new boxes. 5G cores and network slicing rely on NFV + SDN.")
+ table(["", "SDN", "NFV"],
  ["Main idea", "Separate the control plane from the data plane and centralise it", "Move network functions from hardware to software on ordinary servers"],
  ["Origin", "Universities (Stanford), ONF", "Telecom operators, ETSI"],
  ["Target", "Campus, data centre, WAN", "Service-provider networks"],
  ["Protocol", "OpenFlow", "None specific"],
  ["Relation", "Complementary to NFV: can be used alone or together", "Complementary to SDN: can be used alone or together"])
+ h("Cloud networking")
+ table(["NIST definition (SP 800-145)", "Items"],
  ["5 essential characteristics", "On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service (pay per use)"],
  ["3 service models", "<b>IaaS</b> (virtual machines, storage, networks — AWS EC2, Azure VMs), <b>PaaS</b> (platform to deploy code — Google App Engine, Heroku), <b>SaaS</b> (finished applications — Gmail, Microsoft 365). Also FaaS / serverless (AWS Lambda)"],
  ["4 deployment models", "Public, private, community, hybrid"])
+ ul("<b>VPC</b> (Virtual Private Cloud): your own logically isolated network inside a public cloud, with a private CIDR block (e.g. 10.0.0.0/16) split into <b>public</b> and <b>private subnets</b>, route tables, an <b>Internet gateway</b> (for public subnets) and a <b>NAT gateway</b> (lets private subnets reach out but not be reached).",
     "Cloud firewalls: <b>security groups</b> (attached to instances, <b>stateful</b>, allow rules only) and <b>network ACLs</b> (attached to subnets, <b>stateless</b>, allow and deny rules, evaluated in number order) — AWS terms.",
     "Connecting to the office: site-to-site IPsec VPN or a dedicated private line (AWS Direct Connect, Azure ExpressRoute). VPC peering joins two VPCs (not transitive); a transit gateway acts as a hub.",
     "India's government cloud is <b>MeghRaj</b> (GI Cloud, 2014, MeitY); NIC also runs National Cloud services.")
+ h("Load balancing")
+ table(["", "Layer-4 load balancer", "Layer-7 load balancer"],
  ["Decides using", "IP addresses and TCP/UDP ports", "HTTP content: URL path, host name, headers, cookies"],
  ["Speed", "Faster, simpler", "Slower, smarter"],
  ["Can do", "Spread connections", "Route /images to one pool and /api to another; TLS termination; sticky sessions by cookie"],
  ["Examples", "AWS Network Load Balancer, LVS", "AWS Application Load Balancer, NGINX, HAProxy"])
+ ul("Algorithms: <b>round robin</b>, weighted round robin, <b>least connections</b>, least response time, <b>IP hash</b> (same client → same server).",
     "<b>Health checks</b> take failed servers out of the pool. <b>Session persistence</b> (sticky sessions) keeps a user on one server. <b>GSLB</b> (global server load balancing) spreads users across data centres, usually through DNS. Simple <b>DNS round robin</b> returns different IP addresses in turn.")
+ h("Content Delivery Networks (CDN)")
+ ul("A CDN keeps <b>copies of content</b> (images, video, scripts, software updates) on <b>edge servers</b> in many <b>PoPs</b> (points of presence) close to users; the original copy stays on the <b>origin server</b>.",
     "Users are sent to a nearby edge server by <b>DNS redirection</b> (the site's name is a CNAME pointing to the CDN, whose DNS answers with a nearby server) or by <b>anycast</b> (the same IP address announced from every PoP; routing picks the nearest).",
     "<b>Pull</b> CDN fetches from the origin on the first request and caches it for its TTL; <b>push</b> CDN has content uploaded in advance.",
     "Benefits: lower latency, less load on the origin, survives traffic spikes, <b>absorbs DDoS attacks</b>, TLS at the edge. Examples: <b>Akamai</b> (1998, the first big CDN), Cloudflare, Amazon CloudFront; Netflix places its own cache boxes inside ISPs.")
+ h("Internet of Things (IoT) and its protocols")
+ p("The term 'Internet of Things' was coined by <b>Kevin Ashton</b> in <b>1999</b>. A simple model has three layers: <b>perception</b> (sensors, actuators, RFID tags), <b>network</b> (gateways and links: Wi-Fi, Zigbee, BLE, LoRaWAN, NB-IoT, 5G) and <b>application</b> (dashboards, analytics). Five-layer models add transport/processing and business layers. IoT devices have little memory, CPU and battery, so they need <b>light-weight</b> protocols.")
+ table(["", "<b>MQTT</b>", "<b>CoAP</b>"],
  ["Full form", "Message Queuing Telemetry Transport", "Constrained Application Protocol"],
  ["Pattern", "<b>Publish–subscribe</b> through a central <b>broker</b> (e.g. Mosquitto)", "<b>Request–response</b>, like a tiny HTTP (GET, POST, PUT, DELETE), RESTful"],
  ["Transport", "<b>TCP</b>, port <b>1883</b> (8883 with TLS)", "<b>UDP</b>, port <b>5683</b> (5684 with DTLS)"],
  ["Header", "2-byte fixed header", "4-byte fixed header"],
  ["Reliability", "<b>QoS 0</b> at most once, <b>QoS 1</b> at least once, <b>QoS 2</b> exactly once", "<b>Confirmable (CON)</b> messages are acknowledged (ACK); <b>Non-confirmable (NON)</b> are not; RST for reset"],
  ["Extras", "Topics like home/kitchen/temp with wildcards + and #; retained messages; 'last will and testament'; keep-alive", "'Observe' option to get updates; resource discovery at /.well-known/core; easy proxying to HTTP"],
  ["Origin / standard", "Andy Stanford-Clark (IBM) and Arlen Nipper, 1999; OASIS standard (v3.1.1, v5)", "IETF, <b>RFC 7252</b> (2014)"])
+ table(["Other IoT protocols", "Note"],
  ["<b>6LoWPAN</b>", "IPv6 over Low-power WPANs (802.15.4): compresses the 40-byte IPv6 header to fit tiny 127-byte frames"],
  ["RPL", "Routing protocol for low-power and lossy networks (IPv6)"],
  ["AMQP", "Advanced Message Queuing Protocol, TCP 5672; queues for enterprise messaging"],
  ["XMPP", "Extensible Messaging and Presence Protocol (Jabber), TCP 5222; chat and presence"],
  ["DDS", "Data Distribution Service; real-time publish–subscribe without a broker"],
  ["Thread / Matter", "IPv6 mesh over 802.15.4 / smart-home application standard"])
+ h("Edge, fog and cloud computing")
+ table(["", "Cloud computing", "Fog computing", "Edge computing"],
  ["Where processing happens", "Big remote data centres", "Intermediate nodes between devices and cloud (gateways, local servers)", "On or right next to the device that creates the data"],
  ["Latency", "Highest", "Medium", "<b>Lowest</b>"],
  ["Good for", "Heavy analytics, storage", "Local aggregation for many devices", "Real-time control: self-driving cars, factory robots, AR"],
  ["Note", "", "Term from <b>Cisco</b> (2012)", "<b>MEC</b> (Multi-access Edge Computing, ETSI) puts servers inside 5G operators' networks"])
+ h("Data-centre networks")
+ ul("<b>Three-tier design</b>: core → aggregation (distribution) → access switches. Built for <b>north–south</b> traffic (between users and servers).",
     "Today most traffic is <b>east–west</b> (server to server), so data centres use <b>spine–leaf</b> (a two-tier <b>Clos</b> network): every <b>leaf</b> switch (usually a <b>top-of-rack, ToR</b>, switch) connects to every <b>spine</b> switch. Any two servers in different racks are always leaf → spine → leaf apart, giving equal, predictable latency; traffic is spread over all paths with <b>ECMP</b> (equal-cost multi-path). Adding a spine adds bandwidth; adding a leaf adds ports.",
     "<b>Fat-tree</b> (built from identical k-port switches) supports <b>k³/4</b> servers: k = 4 → 16 servers; k = 48 → 27,648 servers.",
     "<b>VXLAN</b> (Virtual Extensible LAN) stretches layer-2 segments over a layer-3 network by wrapping Ethernet frames in <b>UDP (port 4789)</b>. Its <b>24-bit VNI</b> allows about <b>16 million</b> segments, against only 4,094 usable 802.1Q VLANs ([[n-vlan]]). The tunnel end points are VTEPs. The physical network is the <b>underlay</b>; the virtual one on top is the <b>overlay</b>.",
     "Storage networks: <b>SAN</b> (block storage over Fibre Channel, or <b>iSCSI</b> over TCP port 3260, or FCoE) vs <b>NAS</b> (file storage over NFS/SMB).",
     "Uptime Institute tiers (availability → yearly downtime): <b>Tier I</b> 99.671% (≈ 28.8 h), <b>Tier II</b> 99.741% (≈ 22 h), <b>Tier III</b> 99.982% (≈ 1.6 h; concurrently maintainable), <b>Tier IV</b> 99.995% (≈ 26 min; fault tolerant).")
+ example("Fat-tree with k-port switches: k pods, each with k/2 edge and k/2 aggregation switches, each edge switch serving k/2 hosts → hosts = k × (k/2) × (k/2) = k³/4; core switches = (k/2)² = k²/4. "
          "k = 4: 4³/4 = <b>16</b> hosts, 4 core switches, 20 switches in all (5k²/4). k = 48: 48³/4 = <b>27,648</b> hosts, 576 core switches.<br>"
          "VXLAN segments = 2<sup>24</sup> = <b>16,777,216</b>; VLAN IDs = 2<sup>12</sup> = 4,096, of which 0 and 4095 are reserved → <b>4,094</b> usable.<br>"
          "Tier III downtime: (1 − 0.99982) × 8,760 h = <b>1.58 h</b> per year.", "Numerical")
+ h("India's national networks")
+ table(["Network", "Facts"],
  ["<b>ERNET</b>", "<b>Education and Research Network</b>; began in <b>1986</b> as a Department of Electronics project with <b>UNDP</b> support — India's first network for academic institutions and an early Internet link; now ERNET India, an autonomous society under MeitY; manages the .ac.in, .edu.in and .res.in domains"],
  ["<b>NICNET</b>", "Network of the <b>National Informatics Centre</b> (NIC, set up <b>1976</b>); a satellite (VSAT) based network from the late 1980s linking central ministries, state capitals and <b>district</b> headquarters; NIC now runs government email, hosting and cloud"],
  ["<b>NKN</b>", "<b>National Knowledge Network</b>; approved by the Union Cabinet in <b>March 2010</b>; implemented by <b>NIC</b>; a multi-gigabit backbone linking universities, IITs, research labs, hospitals and libraries (well over 1,500 institutions), and connecting to global research networks"],
  ["<b>BharatNet</b>", "Began as the <b>National Optical Fibre Network (NOFN)</b>, approved <b>2011</b>, renamed BharatNet in <b>2015</b>; aim: broadband to all <b>≈ 2.5 lakh gram panchayats</b>; built by <b>Bharat Broadband Network Ltd (BBNL)</b>, merged into <b>BSNL</b> in 2022; funded by the Universal Service Obligation Fund, now <b>Digital Bharat Nidhi</b>; Phase I (≈ 1 lakh GPs) finished 2017; an amended BharatNet programme (ring topology) was approved in 2023"],
  ["SWAN", "<b>State Wide Area Networks</b> (under the National e-Governance Plan) linking state headquarters, districts and blocks"],
  ["<b>NIXI</b>", "<b>National Internet Exchange of India</b> (2003): keeps domestic traffic inside India through Internet exchange points; runs the <b>.in</b> registry and <b>IRINN</b> (allocates Indian IP addresses and AS numbers under APNIC)"],
  ["PM-WANI", "Public Wi-Fi framework (December 2020): small shops can become Public Data Offices"],
  ["Others", "<b>VSNL</b> launched public Internet in India on <b>15 August 1995</b>; <b>C-DOT</b> (1984) — government telecom R&amp;D (rural exchanges, now indigenous 4G/5G core); RailTel (RailWire) and PowerGrid run national fibre networks; Digital India programme launched 1 July 2015"])
+ trap("SDN <b>separates</b> the control plane from the data plane (the switches keep forwarding); NFV <b>virtualises</b> network functions on servers — they are different but complementary. OpenFlow is a <b>southbound</b> API. A table miss goes to the <b>controller</b>. MQTT runs over <b>TCP</b> (1883) with a <b>broker</b>; CoAP runs over <b>UDP</b> (5683). MQTT QoS 2 = exactly once. Edge has lower latency than fog, which is lower than cloud. VXLAN ID = <b>24 bits</b> (≈ 16 million) vs VLAN ID = 12 bits. In AWS, security groups are <b>stateful</b> and network ACLs are <b>stateless</b>. NKN is run by <b>NIC</b>; BharatNet targets <b>gram panchayats</b>; ERNET is for <b>education and research</b>.")
+ key("SDN: control plane centralised in a controller, data plane in switches; southbound OpenFlow (Stanford ≈ 2008, ONF 2011, TCP 6653), northbound REST; flow table = match + priority + counters + actions; table miss → Packet-In; controllers OpenDaylight, ONOS, Ryu; SD-WAN. NFV: ETSI 2012, VNF, NFVI, MANO; complements SDN; basis of 5G slicing. Cloud (NIST SP 800-145): 5 characteristics, IaaS/PaaS/SaaS, public/private/community/hybrid; VPC, public/private subnets, Internet gateway, NAT gateway, security group (stateful) vs NACL (stateless); MeghRaj. Load balancer L4 (IP/port) vs L7 (HTTP); round robin, least connections, IP hash. CDN: edge servers/PoPs, DNS redirection or anycast, Akamai 1998. IoT (Kevin Ashton 1999): MQTT (TCP 1883/8883, publish–subscribe, broker, QoS 0/1/2) vs CoAP (UDP 5683, RFC 7252, CON/NON, REST); 6LoWPAN; AMQP 5672. Edge &lt; fog &lt; cloud latency; MEC. Data centre: spine–leaf (Clos, ECMP, east–west), fat-tree k³/4, VXLAN 24-bit (UDP 4789), Tier I–IV. India: ERNET 1986 (UNDP), NIC 1976 / NICNET, NKN 2010 (NIC), BharatNet (NOFN 2011 → 2015, gram panchayats, BBNL → BSNL), NIXI 2003 (.in, IRINN), VSNL Internet 15 Aug 1995.", "Most likely to be asked")
)),

]
