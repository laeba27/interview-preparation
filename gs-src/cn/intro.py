from h import S, plain, key, trap, note, h, p, ul, ol, table, example

PART = "Part 0 — How Networks Are Asked"
NAV = "Start Here"

SECTIONS = [

S("n-map", "Computer Networks in the RCF MT (IT) Paper", (
plain("In the RCF Management Trainee (IT) test, the <b>50 IT questions carry 2 marks each</b> — two-thirds of the paper — and computer networks "
      "is one of the biggest IT subjects in it, along with DBMS, operating systems and programming. Most networking questions are "
      "<b>short facts</b>: which layer, which port, which device, how many bytes, what a full form means. The rest are a handful of "
      "<b>fixed numerical types</b> — subnetting, CRC, Hamming code, sliding-window efficiency, CSMA/CD frame size, Nyquist/Shannon, TCP "
      "congestion window, RSA. Learn the facts once, then practise each numerical type until you can do it in under two minutes.",
      analogy="Networking is like the postal system. Each layer is one department: one writes the address, one sorts by city, one carries "
              "the bag, one drives the truck. Almost every question asks which department does which job.")
+ table(["Paper detail", "What it means for networks"],
  ["50 IT questions × 2 marks, negative marking", "A wrong answer costs marks — skip a numerical unless you know the method"],
  ["90 minutes for 100 questions", "About 55 minutes for the IT part: ~1 minute per question on average"],
  ["Level", "Like IBPS SO IT / PSU IT papers, sometimes easy GATE-style numericals"])
+ h("Question types that come back again and again")
+ p("Section numbers are links. The first is the main section; the others hold harder cases.")
+ table(["Type", "Sections", "Time"],
  ["Which layer / PDU / device / protocol belongs where", "[[n-osi]], [[n-tcpip]], [[n-devices]]", "15–30 s"],
  ["Topology cable counts; network types", "[[n-topology]], [[n-types]]", "30 s"],
  ["Delay, throughput, bandwidth–delay product", "[[n-perf]], [[n-delay]], [[n-switching]]", "1–2 min"],
  ["Nyquist and Shannon capacity; dB", "[[n-capacity]], [[n-impair]]", "1 min"],
  ["Line coding, modulation, PCM bit rate, multiplexing", "[[n-encoding]], [[n-modulation]], [[n-mux]]", "1 min"],
  ["Cables, connectors, fibre, satellites, DSL/ISDN", "[[n-media]], [[n-wireless-media]]", "20 s"],
  ["Bit/byte stuffing, checksum, CRC, Hamming code", "[[n-framing]], [[n-errors]], [[n-crc]], [[n-hamming]]", "1–2 min"],
  ["Stop-and-wait / Go-Back-N / Selective Repeat efficiency and window", "[[n-flow]], [[n-flow-num]]", "1–2 min"],
  ["ALOHA throughput, CSMA/CD minimum frame size", "[[n-mac]], [[n-mac-num]]", "1–2 min"],
  ["Ethernet frame, MAC address, switches, VLAN, STP, Wi-Fi standards", "[[n-ethernet]], [[n-switch]], [[n-vlan]], [[n-wlan]]", "20–40 s"],
  ["Collision and broadcast domains", "[[n-devices]]", "1 min"],
  ["IP classes, special and private addresses", "[[n-ipv4]]", "20 s"],
  ["<b>Subnetting, CIDR, VLSM, longest prefix match</b> (most asked numerical)", "[[n-subnet]], [[n-cidr]], [[n-vlsm]]", "1–2 min"],
  ["IPv4 header and fragmentation", "[[n-ipheader]], [[n-frag]]", "1–2 min"],
  ["IPv6, NAT, ARP, DHCP, ICMP", "[[n-ipv6]], [[n-nat]], [[n-arp]]", "20–40 s"],
  ["Routing protocols; distance vector and Dijkstra tables", "[[n-routing]]–[[n-bgp]], [[n-route-num]]", "1–2 min"],
  ["TCP vs UDP; headers; handshake sequence numbers", "[[n-udp]], [[n-tcp]], [[n-tcpconn]]", "30 s – 1 min"],
  ["Congestion window, token bucket, TCP throughput", "[[n-congestion]], [[n-tcp-num]]", "1–2 min"],
  ["<b>Port numbers</b>, DNS records, HTTP codes, email protocols", "[[n-ports]], [[n-dns]], [[n-http]], [[n-email]]", "15 s"],
  ["Ciphers, RSA, Diffie–Hellman, hashes, key counts", "[[n-crypto]]–[[n-hash]]", "1–2 min"],
  ["TLS, IPsec, VPN, firewalls, IDS, attacks", "[[n-tls]], [[n-firewall]], [[n-attacks]]", "20–40 s"],
  ["Cellular generations, GSM, Bluetooth, SDN, IoT", "[[n-cellular]], [[n-short]], [[n-modern]]", "20 s"])
+ h("How each section is built")
+ ul("<b>In plain words</b> explains the idea with an everyday comparison; tables hold the facts.",
     "<b>Worked example</b> and <b>Numerical</b> boxes show every step. The numbers were checked with a script.",
     "<b>Exam trap</b> boxes hold the answers people usually get wrong.",
     "Every section ends with <b>Most likely to be asked</b>. In the last two days, read only those boxes plus the revision part: "
     "[[n-formulas]], [[n-ports]], [[n-facts]], [[n-traps]].")
+ h("Study order (12 days, about 2–3 hours a day)")
+ table(["Day", "Topics", "Sections"],
  ["1", "Basics, OSI and TCP/IP, encapsulation", "[[n-intro]]–[[n-encap]]"],
  ["2", "Delays, switching; signals, capacity", "[[n-perf]]–[[n-capacity]]"],
  ["3", "Encoding, modulation, multiplexing, media", "[[n-encoding]]–[[n-wireless-media]]"],
  ["4", "Framing, error detection, CRC, Hamming", "[[n-dll]]–[[n-hamming]]"],
  ["5", "Flow control numericals; HDLC/PPP; MAC protocols", "[[n-flow]]–[[n-mac-num]]"],
  ["6", "Ethernet, switches, VLAN, Wi-Fi, devices", "[[n-ethernet]]–[[n-devices]]"],
  ["7", "IPv4, subnetting, CIDR, VLSM (practise a lot)", "[[n-nl]]–[[n-vlsm]]"],
  ["8", "IP header, fragmentation, IPv6, NAT, ARP/DHCP/ICMP", "[[n-ipheader]]–[[n-arp]]"],
  ["9", "Routing", "[[n-routing]]–[[n-route-num]]"],
  ["10", "Transport layer", "[[n-tl]]–[[n-qos]]"],
  ["11", "Application layer and ports", "[[n-app]]–[[n-ports]]"],
  ["12", "Security; wireless and modern; revision", "[[n-sec]]–[[n-traps]]"])
+ note("If the test is only a few days away, do days 1, 4, 7, 10 and 11 first (layers, error detection, subnetting, TCP/UDP, ports), then the revision part.")
+ key("Facts take 20 seconds, so do them first. A numerical takes 1–2 minutes; attempt it only if you know the method, because of negative marking. "
      "The three highest-value topics: layers and devices, subnetting, and port numbers.", "Exam strategy")
)),
]
