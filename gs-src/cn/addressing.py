from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 4 — Network Layer: IP Addressing"
NAV = "IP Addressing"

SUBNET_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The network 192.168.1.0/24 split into four /26 subnets of 64 addresses each: .0 to .63, .64 to .127, .128 to .191 and .192 to .255. Host 192.168.1.100 falls in the second subnet, network .64, broadcast .127.">
  <rect class="d-box" x="40" y="20" width="680" height="44" rx="6"/>
  <text class="d-label" x="380" y="47" text-anchor="middle">192.168.1.0/24 — one block of 256 addresses (mask 255.255.255.0)</text>
  <path class="d-line" d="M380 64V86"/><path class="d-arrow" d="M380 90l-4-8h8z"/>
  <text class="d-sub" x="390" y="82">borrow 2 host bits → 2² = 4 subnets of 2⁶ = 64 addresses (/26, mask 255.255.255.192)</text>
  <rect class="d-box" x="40" y="96" width="166" height="70" rx="6"/>
  <rect class="d-fill-accent" x="211" y="96" width="166" height="70" rx="6"/><rect class="d-box-accent" x="211" y="96" width="166" height="70" rx="6"/>
  <rect class="d-box" x="382" y="96" width="166" height="70" rx="6"/>
  <rect class="d-box" x="553" y="96" width="166" height="70" rx="6"/>
  <text class="d-label" x="123" y="118" text-anchor="middle">Subnet 0: .0/26</text>
  <text class="d-accent-text" x="294" y="118" text-anchor="middle">Subnet 1: .64/26</text>
  <text class="d-label" x="465" y="118" text-anchor="middle">Subnet 2: .128/26</text>
  <text class="d-label" x="636" y="118" text-anchor="middle">Subnet 3: .192/26</text>
  <text class="d-mono" x="123" y="140" text-anchor="middle">hosts .1 – .62</text>
  <text class="d-mono" x="294" y="140" text-anchor="middle">hosts .65 – .126</text>
  <text class="d-mono" x="465" y="140" text-anchor="middle">hosts .129 – .190</text>
  <text class="d-mono" x="636" y="140" text-anchor="middle">hosts .193 – .254</text>
  <text class="d-sub" x="123" y="158" text-anchor="middle">broadcast .63</text>
  <text class="d-sub" x="294" y="158" text-anchor="middle">broadcast .127</text>
  <text class="d-sub" x="465" y="158" text-anchor="middle">broadcast .191</text>
  <text class="d-sub" x="636" y="158" text-anchor="middle">broadcast .255</text>
  <path class="d-line-accent" d="M294 166V190"/><path class="d-arrow-accent" d="M294 186l-4 8h8z"/>
  <text class="d-accent-text" x="294" y="212" text-anchor="middle">192.168.1.100 lives here: 100 lies between 64 and 127</text>
</svg>
<figcaption>Subnetting a /24 into four /26 blocks. Each block starts at a multiple of the <b>block size</b> (64). The first address of a block is its network address, the last is its broadcast address, and everything in between can be given to hosts (62 per block).</figcaption>
</figure>
"""

IPV4_HDR_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 300" role="img" aria-label="IPv4 header, 32 bits wide. Row 1: version 4 bits, IHL 4 bits, DSCP 6 bits, ECN 2 bits, total length 16 bits. Row 2: identification 16 bits, flags 3 bits, fragment offset 13 bits. Row 3: TTL 8 bits, protocol 8 bits, header checksum 16 bits. Row 4: source address 32 bits. Row 5: destination address 32 bits. Row 6: options and padding, 0 to 40 bytes.">
  <text class="d-sub" x="60" y="18">bit 0</text><text class="d-sub" x="140" y="18">4</text><text class="d-sub" x="220" y="18">8</text>
  <text class="d-sub" x="380" y="18">16</text><text class="d-sub" x="440" y="18">19</text><text class="d-sub" x="680" y="18" text-anchor="end">31</text>
  <rect class="d-box" x="60" y="26" width="80" height="36"/><text class="d-label" x="100" y="49" text-anchor="middle">Version</text>
  <rect class="d-box" x="140" y="26" width="80" height="36"/><text class="d-label" x="180" y="49" text-anchor="middle">IHL</text>
  <rect class="d-box" x="220" y="26" width="120" height="36"/><text class="d-label" x="280" y="49" text-anchor="middle">DSCP (6)</text>
  <rect class="d-box" x="340" y="26" width="40" height="36"/><text class="d-sub" x="360" y="49" text-anchor="middle">ECN</text>
  <rect class="d-box" x="380" y="26" width="320" height="36"/><text class="d-label" x="540" y="49" text-anchor="middle">Total length (16) — header + data, max 65,535</text>
  <rect class="d-box" x="60" y="62" width="320" height="36"/><text class="d-label" x="220" y="85" text-anchor="middle">Identification (16)</text>
  <rect class="d-fill-accent" x="380" y="62" width="60" height="36"/><rect class="d-box-accent" x="380" y="62" width="60" height="36"/><text class="d-accent-text" x="410" y="85" text-anchor="middle">0 DF MF</text>
  <rect class="d-fill-accent" x="440" y="62" width="260" height="36"/><rect class="d-box-accent" x="440" y="62" width="260" height="36"/><text class="d-accent-text" x="570" y="85" text-anchor="middle">Fragment offset (13) × 8 bytes</text>
  <rect class="d-box" x="60" y="98" width="160" height="36"/><text class="d-label" x="140" y="121" text-anchor="middle">TTL (8)</text>
  <rect class="d-box" x="220" y="98" width="160" height="36"/><text class="d-label" x="300" y="121" text-anchor="middle">Protocol (8)</text>
  <rect class="d-box" x="380" y="98" width="320" height="36"/><text class="d-label" x="540" y="121" text-anchor="middle">Header checksum (16) — header only</text>
  <rect class="d-box" x="60" y="134" width="640" height="36"/><text class="d-label" x="380" y="157" text-anchor="middle">Source IP address (32)</text>
  <rect class="d-box" x="60" y="170" width="640" height="36"/><text class="d-label" x="380" y="193" text-anchor="middle">Destination IP address (32)</text>
  <rect class="d-dash" x="60" y="206" width="640" height="36"/><text class="d-sub" x="380" y="229" text-anchor="middle">Options + padding (0 – 40 bytes, only if IHL &gt; 5)</text>
  <path class="d-line" d="M716 26V206"/><text class="d-mono" x="724" y="120">20</text><text class="d-mono" x="724" y="136">bytes</text>
  <text class="d-sub" x="380" y="268" text-anchor="middle">Fixed part = 5 rows × 4 bytes = 20 bytes. With full options = 15 rows × 4 = 60 bytes.</text>
  <text class="d-sub" x="380" y="288" text-anchor="middle">The three fragmentation fields (accent) are the ones used in fragmentation numericals.</text>
</svg>
<figcaption>The IPv4 header, drawn 32 bits (4 bytes) per row. IHL counts rows of 4 bytes, so IHL = 5 means a 20-byte header and IHL = 15 means 60 bytes.</figcaption>
</figure>
"""

IPV6_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 170" role="img" aria-label="A typical IPv6 global unicast address: 48-bit global routing prefix given by the ISP, 16-bit subnet ID chosen by the site, 64-bit interface ID for the host. Example 2001:db8:abcd:12::1/64.">
  <rect class="d-box" x="40" y="40" width="255" height="44" rx="4"/>
  <rect class="d-fill-accent" x="295" y="40" width="85" height="44"/><rect class="d-box-accent" x="295" y="40" width="85" height="44"/>
  <rect class="d-box" x="380" y="40" width="340" height="44" rx="4"/>
  <text class="d-label" x="167" y="67" text-anchor="middle">Global routing prefix — 48 bits</text>
  <text class="d-accent-text" x="337" y="67" text-anchor="middle">Subnet 16</text>
  <text class="d-label" x="550" y="67" text-anchor="middle">Interface ID — 64 bits</text>
  <text class="d-mono" x="167" y="28" text-anchor="middle">2001:0db8:abcd</text>
  <text class="d-mono" x="337" y="28" text-anchor="middle">:0012</text>
  <text class="d-mono" x="550" y="28" text-anchor="middle">:0000:0000:0000:0001</text>
  <text class="d-sub" x="167" y="104" text-anchor="middle">given by the ISP / registry</text>
  <text class="d-sub" x="337" y="104" text-anchor="middle">site's own subnets</text>
  <text class="d-sub" x="550" y="104" text-anchor="middle">the host: manual, EUI-64 or random</text>
  <path class="d-line" d="M40 122H380"/><path class="d-line" d="M40 116V128"/><path class="d-line" d="M380 116V128"/>
  <text class="d-sub" x="210" y="146" text-anchor="middle">network prefix /64</text>
  <text class="d-mono" x="550" y="146" text-anchor="middle">written short: 2001:db8:abcd:12::1/64</text>
</svg>
<figcaption>A typical IPv6 global unicast address. A site that gets a /48 can make 2¹⁶ = 65,536 subnets of /64, and each /64 has 2⁶⁴ interface IDs.</figcaption>
</figure>
"""

SECTIONS = [

S("n-nl", "The Network Layer: Jobs, Routing vs Forwarding, Datagrams vs Virtual Circuits", (
plain("The <b>network layer</b> (OSI layer 3) moves a packet from the <b>source host</b> to the <b>destination host</b>, even when the two are on different networks with many <b>routers</b> in between. The data link layer only moves a frame across <b>one link</b>; the network layer joins many links into one end-to-end path.",
      "Its unit of data is the <b>packet</b> (in IP it is called a <b>datagram</b>). Its address is the <b>logical address</b> (the IP address). Its main device is the <b>router</b>.",
      analogy="The postal system. Your letter carries a full address (IP address). Each post office (router) looks only at the address, decides which next post office to send it to (forwarding), and uses a map of routes it has prepared beforehand (routing).")
+ h("Jobs of the network layer")
+ table(["Job", "What it means", "Where in TCP/IP"],
  ["<b>Logical addressing</b>", "Give every interface a worldwide address that shows which network it is on", "IPv4 / IPv6 address"],
  ["<b>Routing</b>", "Work out the best paths and fill the routing table", "RIP, OSPF, BGP (section [[n-routing]])"],
  ["<b>Forwarding</b>", "Move an arriving packet to the correct output port", "Longest-prefix-match lookup (section [[n-cidr]])"],
  ["<b>Fragmentation and reassembly</b>", "Cut a packet that is too big for the next link (MTU)", "IPv4 header fields (section [[n-frag]])"],
  ["<b>Error reporting</b>", "Tell the source when a packet is dropped", "ICMP (section [[n-arp]])"],
  ["Congestion control (partly)", "Drop or mark packets when routers are overloaded", "Mostly left to TCP; ECN bits in the IP header"],
  ["Internetworking", "Hide the differences between Ethernet, Wi-Fi, fibre and so on", "IP runs over every link type"])
+ h("Routing vs forwarding")
+ table(["", "Routing", "Forwarding"],
  ["Question it answers", "Which path should packets to network X take?", "This packet has arrived — which port does it leave by?"],
  ["Time scale", "Seconds to minutes (runs in the background)", "Nanoseconds to microseconds (for every packet)"],
  ["Done by", "Routing protocols / routing algorithm (software)", "Hardware lookup in the forwarding table"],
  ["Plane", "<b>Control plane</b>", "<b>Data plane</b>"],
  ["Output", "Routing table (RIB)", "Forwarding table (FIB)"],
  ["Analogy", "Planning the route on a map before the trip", "Turning left at one junction"])
+ p("In <b>SDN</b> (software-defined networking), the control plane is moved out of the routers into a central controller; the routers only forward.")
+ h("Two ways to run a packet network")
+ table(["", "Datagram network (connectionless)", "Virtual-circuit network (connection-oriented)"],
  ["Setup before data", "None", "Yes: a path is set up first, then data, then teardown"],
  ["Address in each packet", "Full destination address", "A short <b>VC number</b> (label) that changes at every hop"],
  ["Routing decision", "For <b>every packet</b> separately", "Once, at setup"],
  ["Path of packets", "May differ; packets can arrive <b>out of order</b>", "Same path; arrive <b>in order</b>"],
  ["Router keeps state per connection?", "No", "Yes (VC table in every switch on the path)"],
  ["Effect of a router failure", "Only packets in that router are lost; others go around", "All circuits through it are broken"],
  ["Quality of service", "Hard to guarantee", "Easy to reserve resources"],
  ["Examples", "<b>IP</b> (the Internet)", "<b>X.25, Frame Relay, ATM</b>, and MPLS in spirit"])
+ p("Packet switching and these two styles are compared with circuit switching in section [[n-switching]].")
+ h("IP: best-effort, connectionless, unreliable")
+ ul("<b>Connectionless</b>: no setup; each datagram is handled on its own.",
     "<b>Best-effort</b>: IP tries to deliver, but gives <b>no guarantee</b> of delivery, order, timing or no-duplicates.",
     "<b>Unreliable</b>: no acknowledgements and no retransmission at the IP level. The IPv4 checksum covers <b>only the header</b>, not the data.",
     "Reliability, if needed, is added above IP by <b>TCP</b> (section [[n-tcp]]). UDP adds none.",
     "Network-layer protocols in the TCP/IP suite: <b>IP</b> (IPv4, IPv6), <b>ICMP</b>, <b>IGMP</b>, <b>ARP</b> (Forouzan places ARP here; others call it a layer-2/3 helper), and the routing protocols.")
+ trap("Routing and forwarding are <b>not</b> the same thing. 'Moving a packet from input port to output port' is forwarding. 'Building the table using a protocol like OSPF' is routing.")
+ trap("IP is connectionless even when it carries TCP. TCP is connection-oriented at layer 4; IP below it still treats every datagram on its own.")
+ key("Network layer = host-to-host delivery; PDU = packet/datagram; address = IP (logical); device = router. Routing = control plane (build table, slow); forwarding = data plane (per packet, fast). Datagram: no setup, full address in every packet, out-of-order possible (IP). Virtual circuit: setup–data–teardown, VC number, in order (X.25, Frame Relay, ATM). IP is connectionless, best-effort and unreliable; its checksum covers only the header.", "Most likely to be asked")
)),

S("n-ipv4", "IPv4 Addresses, Classes and Special Addresses", (
plain("An <b>IPv4 address</b> is a <b>32-bit</b> number given to each network interface. We write it in <b>dotted decimal</b>: four numbers 0–255 (each is one byte, or <b>octet</b>) separated by dots, like 192.168.10.5. Total possible addresses: 2<sup>32</sup> = <b>4,294,967,296</b> (about 4.3 billion).",
      "Every address has two parts: a <b>network part</b> (prefix), which says which network, and a <b>host part</b> (suffix), which says which machine on that network. Routers look only at the network part.",
      analogy="Like a phone number with an area code: the area code (network part) gets the call to the right city; the rest (host part) picks the house.")
+ h("Binary ↔ dotted decimal")
+ p("Each octet is 8 bits with place values <b>128 64 32 16 8 4 2 1</b>. To convert a binary octet, add the place values of the 1s. To convert decimal to binary, take the biggest place value that fits, write 1, subtract, and carry on.")
+ example("Binary 10000001 00001011 00001011 11101111 → 128+1 = <b>129</b>; 8+2+1 = <b>11</b>; <b>11</b>; 128+64+32+8+4+2+1 = <b>239</b>. Answer: <b>129.11.11.239</b>. "
          "Decimal 192.168.10.5 → 192 = 128+64 = <b>11000000</b>; 168 = 128+32+8 = <b>10101000</b>; 10 = 8+2 = <b>00001010</b>; 5 = 4+1 = <b>00000101</b>.", "Worked example: conversion")
+ table(["Octet value", "Binary", "Why it matters"],
  ["128", "10000000", "Mask octet with 1 bit on (/25)"],
  ["192", "11000000", "/26"], ["224", "11100000", "/27"], ["240", "11110000", "/28"],
  ["248", "11111000", "/29"], ["252", "11111100", "/30"], ["254", "11111110", "/31"], ["255", "11111111", "Full octet"])
+ trap("An octet can never be more than <b>255</b>. Addresses like 192.168.1.256 or 300.1.1.1 are invalid. Leading zeros (192.168.001.010) are avoided because some software reads them as octal.")
+ h("Classful addressing (the original 1981 scheme, RFC 791)")
+ p("Before 1993, the <b>first few bits</b> fixed the class, and the class fixed where the network part ended. You can find the class from the <b>first octet</b> alone.")
+ table(["Class", "First bits", "First octet", "Network / host bits", "Default mask", "Number of networks", "Hosts per network", "Share of all addresses"],
  ["<b>A</b>", "0", "<b>0 – 127</b> (1–126 usable)", "8 / 24", "255.0.0.0 (/8)", "2<sup>7</sup> = 128 (<b>126</b> usable)", "2<sup>24</sup> − 2 = <b>16,777,214</b>", "50%"],
  ["<b>B</b>", "10", "<b>128 – 191</b>", "16 / 16", "255.255.0.0 (/16)", "2<sup>14</sup> = <b>16,384</b>", "2<sup>16</sup> − 2 = <b>65,534</b>", "25%"],
  ["<b>C</b>", "110", "<b>192 – 223</b>", "24 / 8", "255.255.255.0 (/24)", "2<sup>21</sup> = <b>2,097,152</b>", "2<sup>8</sup> − 2 = <b>254</b>", "12.5%"],
  ["<b>D</b>", "1110", "<b>224 – 239</b>", "— (multicast group)", "none", "—", "—", "6.25%"],
  ["<b>E</b>", "1111", "<b>240 – 255</b>", "— (reserved / experimental)", "none", "—", "—", "6.25%"])
+ ul("Why <b>−2</b> hosts: in every network the host part all 0s is the <b>network address</b> and all 1s is the <b>broadcast address</b>; neither can be given to a host.",
     "Why 126 class A networks: network 0 (0.x.x.x, 'this network') and network 127 (loopback) are reserved.",
     "Network bits that are free to vary: class A 8 − 1 = 7, class B 16 − 2 = 14, class C 24 − 3 = 21 (the fixed leading bits are not counted).",
     "<b>Problems with classes</b>: a class B (65,534 hosts) was far too big for most firms and a class C (254) too small, so most addresses were wasted and the routing tables grew. The fixes were <b>subnetting</b> (1985), <b>CIDR</b> (1993), <b>NAT</b> and private addresses (1994–96), and finally <b>IPv6</b>.")
+ example("Find the class: 10.5.6.7 → first octet 10 → <b>A</b>. 172.30.1.1 → 172 → <b>B</b>. 191.255.0.1 → <b>B</b>. 193.1.1.1 → <b>C</b>. 224.0.0.9 → <b>D</b> (multicast). 245.1.1.1 → <b>E</b>. "
          "From binary: 11000001 … starts 110 → <b>C</b>; 01111111 … starts 0 → <b>A</b> (127, loopback); 11110000 … starts 1111 → <b>E</b>.", "Worked example: find the class")
+ example("Network address and broadcast in classful terms: 132.6.17.85 is class B, so network = <b>132.6.0.0</b>, directed broadcast = <b>132.6.255.255</b>. "
          "201.180.56.5 is class C: network <b>201.180.56.0</b>, broadcast <b>201.180.56.255</b>. 73.22.17.25 is class A: network <b>73.0.0.0</b>, broadcast <b>73.255.255.255</b>.")
+ h("Special addresses")
+ table(["Address", "Name", "Meaning / use"],
  ["Host part all 0s (e.g. 192.168.1.0/24)", "<b>Network address</b>", "Names the network itself; used in routing tables; never given to a host"],
  ["Host part all 1s (e.g. 192.168.1.255/24)", "<b>Directed broadcast</b>", "Send to every host on <b>that</b> (possibly remote) network; routers normally block it today (Smurf attacks)"],
  ["<b>255.255.255.255</b>", "<b>Limited broadcast</b>", "Every host on <b>this</b> local network only; <b>never forwarded</b> by routers (used by DHCP Discover)"],
  ["<b>0.0.0.0</b>", "'This host' / unspecified", "Source address of a host that does not yet have an IP (DHCP Discover); as a route, 0.0.0.0/0 = <b>default route</b>"],
  ["<b>127.0.0.0/8</b> (usually 127.0.0.1)", "<b>Loopback</b>", "Packet never leaves the machine; tests the TCP/IP stack; 'localhost'"],
  ["<b>169.254.0.0/16</b>", "<b>APIPA</b> / link-local", "Self-assigned when DHCP fails (Windows: Automatic Private IP Addressing); not routed"],
  ["<b>10.0.0.0/8</b>", "Private (RFC 1918)", "1 class A block — 16,777,216 addresses"],
  ["<b>172.16.0.0/12</b> (172.16.0.0 – 172.31.255.255)", "Private (RFC 1918)", "16 class B blocks"],
  ["<b>192.168.0.0/16</b>", "Private (RFC 1918)", "256 class C blocks"],
  ["100.64.0.0/10", "Shared / carrier-grade NAT (RFC 6598)", "Used inside ISPs for CGNAT"],
  ["224.0.0.0/4", "Multicast (class D)", "Groups; see section [[n-multicast]]"],
  ["192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24", "Documentation (TEST-NET 1/2/3)", "Only for examples in books and manuals"],
  ["0.0.0.0/8", "'This network'", "Only valid as a source during start-up"])
+ ul("<b>Private addresses</b> can be used by anyone inside a home or company, but are <b>not routed on the public Internet</b>. To reach the Internet they must be translated by <b>NAT</b> (section [[n-nat]]).",
     "<b>Public addresses</b> are handed out by <b>IANA</b> → five <b>RIRs</b> (APNIC for Asia-Pacific including India, ARIN, RIPE NCC, LACNIC, AFRINIC) → national registries (in India, <b>IRINN</b>, run by NIXI) → ISPs. IANA ran out of free IPv4 blocks in February 2011.")
+ trap("<b>127.x.x.x</b> is not a usable class A network even though 127 is in the class A range; it is loopback. And <b>172.32.0.0</b> is <b>public</b>: the private 172 range ends at 172.31.255.255.")
+ trap("<b>255.255.255.255</b> = limited broadcast (stays on the local LAN). <b>Host bits all 1s</b> (e.g. 10.255.255.255) = directed broadcast (meant for one particular network, can in principle cross routers). An exam that asks 'which broadcast is never forwarded' wants the limited one.")
+ key("IPv4 = 32 bits, 4 octets, 2<sup>32</sup> ≈ 4.3 billion. Classes by first octet: A 0–127 (0), B 128–191 (10), C 192–223 (110), D 224–239 (1110, multicast), E 240–255 (1111, reserved). Hosts: A 16,777,214, B 65,534, C 254. Networks: A 126 usable (2<sup>7</sup>), B 16,384 (2<sup>14</sup>), C 2,097,152 (2<sup>21</sup>). Default masks /8, /16, /24. Private: 10/8, 172.16/12 (to 172.31), 192.168/16. Loopback 127/8; APIPA 169.254/16; 0.0.0.0 = this host / default route; 255.255.255.255 = limited broadcast (not forwarded); host bits all 1s = directed broadcast.", "Most likely to be asked")
)),

S("n-subnet", "Subnetting: Borrowing Bits and Finding Network, Broadcast and Host Range", (
plain("<b>Subnetting</b> means cutting one big network into several smaller networks (<b>subnets</b>) by <b>borrowing bits from the host part</b> and using them as extra network bits. The <b>subnet mask</b> shows where the network part ends: 1s over the network (and subnet) bits, 0s over the host bits. It is written either as dotted decimal (255.255.255.224) or as a <b>prefix length</b> (/27 = twenty-seven 1s).",
      "Why subnet: smaller broadcast domains (less broadcast traffic), better security (separate departments), better use of addresses, and easier management.",
      analogy="A large hostel floor split into wings. The building number stays the same (network part), the wing letter is new (borrowed subnet bits), and the room number gets shorter (fewer host bits).")
+ h("The four formulas")
+ table(["Quantity", "Formula", "Example: class C /24 cut to /27 (3 bits borrowed)"],
  ["Number of subnets", "<b>2<sup>s</sup></b> (s = bits borrowed)", "2<sup>3</sup> = <b>8</b>"],
  ["Addresses per subnet (block size)", "<b>2<sup>h</sup></b> (h = host bits left = 32 − prefix)", "2<sup>5</sup> = <b>32</b>"],
  ["Usable hosts per subnet", "<b>2<sup>h</sup> − 2</b>", "32 − 2 = <b>30</b>"],
  ["Block size (magic number)", "<b>256 − (mask value in the interesting octet)</b>", "256 − 224 = <b>32</b>"])
+ ul("The <b>interesting octet</b> is the octet where the mask is neither 255 nor 0. Subnets start at multiples of the block size in that octet.",
     "<b>Network address</b> = IP AND mask (bit by bit). <b>Broadcast</b> = next network address − 1. <b>First host</b> = network + 1. <b>Last host</b> = broadcast − 1.")
+ h("Method 1: AND in binary (always works)")
+ example("Host 192.168.10.77 with mask 255.255.255.224 (/27). Only the last octet matters (the mask is 255 in the first three). "
          "77 = <b>01001101</b>, 224 = <b>11100000</b>. AND → <b>01000000</b> = 64. "
          "Network = <b>192.168.10.64</b>. Host bits (last 5) all 1s → 01011111 = 95, so broadcast = <b>192.168.10.95</b>. "
          "Hosts: <b>192.168.10.65 – 192.168.10.94</b> (30 hosts).", "Worked example 1: ANDing")
+ h("Method 2: block size (fast, use in the exam)")
+ ol("Find the interesting octet and the block size = 256 − mask octet.",
     "List the multiples of the block size: 0, b, 2b, 3b, …",
     "The network address is the <b>largest multiple not bigger than</b> the IP's octet. The next multiple − 1 is the broadcast.",
     "Octets to the right of the interesting octet are 0 in the network address and 255 in the broadcast.")
+ example("Same host 192.168.10.77/27: block = 256 − 224 = 32. Multiples: 0, 32, <b>64</b>, 96 … 77 lies between 64 and 96. "
          "Network <b>.64</b>, broadcast <b>.95</b>, hosts <b>.65 – .94</b>. Same answer, in five seconds.", "Worked example 2: block size")
+ example("Host <b>172.16.45.200/20</b>. /20 = 255.255.<b>240</b>.0, so the interesting octet is the <b>third</b>. Block = 256 − 240 = <b>16</b>. Multiples: 0, 16, <b>32</b>, 48 … 45 lies between 32 and 48. "
          "Network = <b>172.16.32.0</b>. Broadcast = <b>172.16.47.255</b> (third octet 48 − 1 = 47, fourth octet all 1s = 255). "
          "First host <b>172.16.32.1</b>, last host <b>172.16.47.254</b>. Hosts = 2<sup>12</sup> − 2 = <b>4,094</b>.", "Worked example 3: third-octet subnet")
+ example("Host <b>10.25.130.5/13</b>. /13 = 255.<b>248</b>.0.0 (8 + 5 bits), interesting octet = <b>second</b>. Block = 256 − 248 = 8. Multiples: 0, 8, 16, <b>24</b>, 32. 25 lies between 24 and 32. "
          "Network <b>10.24.0.0</b>, broadcast <b>10.31.255.255</b>, hosts 10.24.0.1 – 10.31.255.254 (2<sup>19</sup> − 2 = 524,286).", "Worked example 4: second-octet subnet")
+ example("A host has IP 200.10.11.144 and mask 255.255.255.224. Which subnet is it on? Block 32: multiples 128, 160. 144 lies between them. "
          "<b>Network 200.10.11.128, broadcast 200.10.11.159</b>, hosts .129 – .158.", "Worked example 5: GATE-style 'which subnet'")
+ SUBNET_SVG
+ h("Designing subnets: how many bits to borrow")
+ example("Class C network <b>200.1.2.0</b> must be divided into <b>6 subnets</b>. Need 2<sup>s</sup> ≥ 6 → s = <b>3</b> (2<sup>2</sup> = 4 is too few). New prefix /27, mask <b>255.255.255.224</b>. "
          "That gives <b>8 subnets of 30 hosts</b>: 200.1.2.0, .32, .64, .96, .128, .160, .192, .224 (all /27). Two subnets are spare.", "Worked example 6: given number of subnets")
+ example("A class B network 172.20.0.0 needs subnets of at least <b>500 hosts</b> each. Need 2<sup>h</sup> − 2 ≥ 500 → h = <b>9</b> (2<sup>9</sup> − 2 = 510; h = 8 gives only 254). "
          "Prefix = 32 − 9 = <b>/23</b>, mask <b>255.255.254.0</b>. Bits borrowed = 23 − 16 = 7, so <b>128 subnets</b> of 510 hosts. Example subnet: 172.20.100.0/23 = hosts 172.20.100.1 – 172.20.101.254, broadcast 172.20.101.255.", "Worked example 7: given number of hosts")
+ example("Mask 255.255.255.240 on a class C network: borrowed bits = 4 → <b>16 subnets</b>; host bits = 4 → <b>14 hosts</b> each. "
          "Mask 255.255.255.192 on a <b>class B</b> network: the mask is /26, so borrowed bits = 26 − 16 = <b>10 → 1,024 subnets</b>, host bits 6 → <b>62 hosts</b>. "
          "(Count borrowed bits from the class's <b>default</b> mask, not from /24.)", "Worked example 8: count subnets and hosts from a mask")
+ example("Which is the 5th subnet of 192.168.1.0/24 cut into /28s (counting subnet zero as the 1st)? Block 16: subnets .0, .16, .32, .48, <b>.64</b>. Answer <b>192.168.1.64/28</b> (hosts .65 – .78, broadcast .79).", "Worked example 9: the k-th subnet")
+ h("Same subnet or not?")
+ p("Two hosts are on the same subnet only if <b>IP AND mask</b> gives the same network address for both. Hosts on the same subnet talk directly (ARP for each other); otherwise they must go through a router.")
+ example("(a) 192.168.1.100/26 and 192.168.1.130/26: block 64 → networks .64 and .128. <b>Different subnets.</b> "
          "(b) 192.168.1.100/26 and 192.168.1.120/26: both in .64 – .127. <b>Same.</b> "
          "(c) 10.10.15.1/21 and 10.10.16.1/21: /21 = 255.255.248.0, block 8 in the third octet; 15 → network 10.10.8.0, 16 → 10.10.16.0. <b>Different.</b> "
          "(d) 10.10.15.1/21 and 10.10.12.1/21: both in 10.10.8.0 – 10.10.15.255. <b>Same.</b> "
          "(e) 172.16.5.5/22 and 172.16.6.5/22: block 4 → both in 172.16.4.0 – 172.16.7.255. <b>Same.</b>", "Worked example 10: same subnet?")
+ example("Is 192.168.5.39/29 a usable host address? Block 8: subnet .32 – .39. .39 is the <b>broadcast</b> of that subnet, so <b>no</b>. "
          "Is 10.1.1.1/30 usable? Block 4: subnet 10.1.1.0 – .3; hosts .1 and .2. <b>Yes</b> (a typical point-to-point link). "
          "Is 192.168.10.128/25 a host? It is the <b>network address</b> of .128/25, so <b>no</b>.", "Worked example 11: valid host or not?")
+ h("Subnet zero and the all-ones subnet")
+ ul("Old rule (<b>RFC 950</b>, 1985): the first subnet (all subnet bits 0, 'subnet zero') and the last (all 1s) should not be used, so usable subnets = <b>2<sup>s</sup> − 2</b>.",
     "Modern rule (<b>RFC 1878</b>, and Cisco's default <i>ip subnet-zero</i> since IOS 12.0): all subnets are usable, so subnets = <b>2<sup>s</sup></b>.",
     "Hosts per subnet are <b>always</b> 2<sup>h</sup> − 2 (network and broadcast addresses never go to hosts), except /31 and /32.")
+ trap("If options include both 2<sup>s</sup> and 2<sup>s</sup> − 2 for subnets, use <b>2<sup>s</sup></b> unless the question mentions 'subnet zero not allowed' or is clearly following older books. Forouzan and modern Cisco material use 2<sup>s</sup>; some older Indian guides still use 2<sup>s</sup> − 2.", "Exam trap: 2^s or 2^s − 2")
+ trap("Do not count borrowed bits from /24 for a class A or B network. 255.255.255.0 on 10.0.0.0 (class A) borrows <b>16</b> bits → 65,536 subnets of 254 hosts.")
+ trap("The network address has the host part <b>all 0s</b> — it may still end in a non-zero octet (172.16.32.0 is fine, but so is 192.168.10.64). Do not assume network addresses end in .0.")
+ key("Subnets = 2<sup>s</sup> (borrowed bits, counted from the class's default mask); hosts = 2<sup>h</sup> − 2; block size = 256 − mask octet; network = largest multiple of the block ≤ the octet; broadcast = next block − 1; first host = network + 1; last = broadcast − 1. Mask values: 128 /25, 192 /26, 224 /27, 240 /28, 248 /29, 252 /30. Two hosts are on the same subnet only if IP AND mask match. 2<sup>s</sup> − 2 subnets is the old RFC 950 rule; 2<sup>s</sup> is current.", "Most likely to be asked")
)),

S("n-cidr", "CIDR, Supernetting and Longest Prefix Match", (
plain("<b>CIDR</b> (Classless Inter-Domain Routing, 1993, RFC 1519 → RFC 4632) throws away the fixed classes. Any prefix length from /0 to /32 is allowed, written as <b>a.b.c.d/n</b>, where <b>n</b> is the number of network bits. A block of /n contains <b>2<sup>32−n</sup></b> addresses.",
      "CIDR lets an ISP hand out exactly the size a customer needs, and lets routers <b>combine many small routes into one</b> (aggregation), which keeps the Internet's routing tables small.",
      analogy="Instead of selling land only as fixed plots of 1, 10 or 100 acres (classes), the registry sells any power-of-two size. And a courier can say 'all PIN codes starting 400' instead of listing each Mumbai PIN code.")
+ h("Rules for a valid CIDR block")
+ ol("The number of addresses is a <b>power of 2</b> (2<sup>32−n</sup>).",
     "The addresses are <b>contiguous</b> (no gaps).",
     "The <b>first address must be divisible by the block size</b> — in practice, the interesting octet of the first address is a multiple of the block size in that octet, and the octets to its right are 0.")
+ example("<b>192.168.4.0/22</b>: /22 → block of 4 in the third octet. 4 is a multiple of 4 → <b>valid</b>, covering 192.168.4.0 – 192.168.7.255 (1,024 addresses). "
          "<b>192.168.6.0/22</b>: 6 is not a multiple of 4 → <b>not a valid block start</b> (the /22 that contains it begins at 192.168.4.0). "
          "<b>200.1.1.64/26</b>: block 64; 64 is a multiple → valid. <b>200.1.1.96/26</b>: 96 is not a multiple of 64 → invalid. "
          "<b>10.0.8.0/21</b>: block 8 in the third octet → valid. <b>10.0.12.0/21</b>: 12 is not a multiple of 8 → invalid.", "Worked example 1: is this block valid?")
+ example("An address in a block is given as <b>205.16.37.39/28</b>. Find the first address, last address and number of addresses. "
          "/28 → 2<sup>4</sup> = <b>16 addresses</b>; mask 255.255.255.240; block 16. 39 lies between 32 and 48. "
          "<b>First address 205.16.37.32, last 205.16.37.47.</b> (Forouzan's classic example.)", "Worked example 2: first and last address")
+ example("A customer needs 16 addresses starting at 205.16.37.32. 16 = 2<sup>4</sup> → host bits 4 → prefix 32 − 4 = <b>/28</b>; 32 is a multiple of 16, so <b>205.16.37.32/28</b> is valid.")
+ h("Block allocation by an ISP (Forouzan-style)")
+ example("An ISP holds <b>190.100.0.0/16</b> (65,536 addresses) and must serve: "
          "Group 1 — 64 customers needing 256 addresses each; Group 2 — 128 customers needing 128 each; Group 3 — 128 customers needing 64 each. "
          "<b>Group 1</b>: 256 = 2<sup>8</sup> → /24 each. 64 × 256 = 16,384 addresses: <b>190.100.0.0 – 190.100.63.255</b> (1st customer 190.100.0.0/24, 64th 190.100.63.0/24). "
          "<b>Group 2</b>: 128 = 2<sup>7</sup> → /25 each. 128 × 128 = 16,384: <b>190.100.64.0 – 190.100.127.255</b> (1st 190.100.64.0/25, 2nd 190.100.64.128/25, 128th 190.100.127.128/25). "
          "<b>Group 3</b>: 64 = 2<sup>6</sup> → /26 each. 128 × 64 = 8,192: <b>190.100.128.0 – 190.100.159.255</b> (1st 190.100.128.0/26, 2nd 190.100.128.64/26, 128th 190.100.159.192/26). "
          "Used 40,960; <b>left 24,576</b> addresses (190.100.160.0 – 190.100.255.255).", "Worked example 3: ISP allocation")
+ h("Supernetting (route aggregation / summarisation)")
+ plain("<b>Supernetting</b> joins several smaller contiguous networks into one bigger block with a <b>shorter</b> prefix. It is the opposite of subnetting. Routers then advertise one summary route instead of many.")
+ ol("Write the octet where the networks differ in binary.",
     "Count the leading bits that are the <b>same</b> in all of them. Summary prefix = bits of the identical octets + those common bits.",
     "Check: the number of networks must be a power of 2, they must be contiguous, and the first must be a multiple of that count.")
+ example("Aggregate 200.1.0.0/24, 200.1.1.0/24, 200.1.2.0/24, 200.1.3.0/24. Third octets 0–3 in binary: 000000<b>00</b>, 000000<b>01</b>, 000000<b>10</b>, 000000<b>11</b>. The first 6 bits match → 16 + 6 = <b>/22</b>. "
          "<b>Summary: 200.1.0.0/22</b> (mask 255.255.252.0).", "Worked example 4: supernet of four /24s")
+ example("Aggregate 172.16.12.0/24 to 172.16.15.0/24: 12 = 00001100, 13 = 00001101, 14 = 00001110, 15 = 00001111. Common bits = 6 → <b>172.16.12.0/22</b>. "
          "Aggregate 192.168.16.0/24 to 192.168.23.0/24 (8 networks): 16 is a multiple of 8 → <b>192.168.16.0/21</b>.", "Worked example 5")
+ example("Can 192.168.1.0/24, .2.0/24, .3.0/24 and .4.0/24 be summarised as one /22? A /22 must start at a multiple of 4: 192.168.0.0/22 covers .0–.3 and 192.168.4.0/22 covers .4–.7. "
          "So <b>no single /22</b> covers exactly these four. The smallest single block that contains all four is <b>192.168.0.0/21</b>, but it also covers .0, .5, .6, .7 that are not ours. "
          "Exact aggregation needs three routes: 192.168.1.0/24, 192.168.2.0/23, 192.168.4.0/24.", "Worked example 6: when aggregation fails")
+ h("Longest prefix match (how a router forwards)")
+ plain("A destination address may match <b>several</b> entries in the forwarding table. The router always picks the entry with the <b>longest prefix</b> (the most specific one). The default route 0.0.0.0/0 matches everything but has length 0, so it is used only when nothing else matches.")
+ table(["Prefix", "Next hop"],
  ["135.46.56.0/22", "Interface 0"], ["135.46.60.0/22", "Interface 1"], ["192.53.40.0/23", "Router 1"], ["0.0.0.0/0 (default)", "Router 2"])
+ example("Using the table above (Tanenbaum's example). "
          "<b>135.46.63.10</b>: third octet 63; the /22 blocks are 56–59 and 60–63 → matches 135.46.60.0/22 → <b>Interface 1</b>. "
          "<b>135.46.57.14</b>: 57 lies in 56–59 → <b>Interface 0</b>. "
          "<b>135.46.52.2</b>: 52 is in neither /22 → <b>default, Router 2</b>. "
          "<b>192.53.40.7</b>: 192.53.40.0/23 covers third octet 40–41 → <b>Router 1</b>. "
          "<b>192.53.56.7</b>: 56 is outside 40–41 → <b>Router 2</b>.", "Worked example 7: longest prefix match")
+ example("Table: 10.0.0.0/8 → A; 10.1.0.0/16 → B; 10.1.1.0/24 → C; 0.0.0.0/0 → D. "
          "10.1.1.5 matches /8, /16 and /24 → longest is /24 → <b>C</b>. 10.1.2.5 matches /8 and /16 → <b>B</b>. 10.2.0.1 matches only /8 → <b>A</b>. 11.0.0.1 → only the default → <b>D</b>.", "Worked example 8: overlapping prefixes")
+ ul("Longest prefix match lets an ISP announce one big summary while a customer that moved keeps a more specific route that overrides it.",
     "Fast hardware does this with <b>tries</b> (binary prefix trees) or <b>TCAM</b> memory.")
+ trap("Do not pick the <b>first</b> matching row, or the one with the most hosts. Always the <b>longest</b> (largest /n) that matches. And a summary must be a real block: four networks starting at .1 cannot become one /22.")
+ key("CIDR (1993) = classless, a.b.c.d/n, block size 2<sup>32−n</sup>; valid block: power of 2, contiguous, first address divisible by the block size. Supernetting = combining contiguous networks into a shorter prefix (count common leading bits); e.g. four /24s from x.x.0.0 → /22. Forwarding uses <b>longest prefix match</b>; default route 0.0.0.0/0 is the last resort. Forouzan: 205.16.37.39/28 → first .32, last .47, 16 addresses.", "Most likely to be asked")
)),

S("n-vlsm", "VLSM Design, Wildcard Masks and the Quick Subnetting Table", (
plain("<b>VLSM</b> (Variable Length Subnet Masking) means using <b>different mask lengths for different subnets</b> carved from the same block, so each subnet is only as big as it needs to be. A 2-host router-to-router link gets a /30, a 100-host LAN gets a /25.",
      "VLSM needs a <b>classless</b> routing protocol that carries the mask in its updates: RIPv2, OSPF, IS-IS, EIGRP, BGP. RIPv1 and IGRP cannot do it.",
      analogy="Cutting cloth for a family: you cut the father's shirt first, then the children's from what is left, instead of cutting every piece the father's size.")
+ h("VLSM steps")
+ ol("List the needs and sort them <b>largest first</b>.",
     "For each, find the smallest h with 2<sup>h</sup> − 2 ≥ hosts needed; prefix = 32 − h.",
     "Give it the next free address that is a multiple of its block size. (Biggest-first guarantees this always lines up.)",
     "Move on to the next need from the address just after its broadcast.")
+ example("You have <b>192.168.10.0/24</b>. Needs: LAN A 100 hosts, LAN B 50, LAN C 25, LAN D 10, and two WAN links of 2 hosts each.", "VLSM design")
+ table(["Need", "Hosts needed", "Block (2<sup>h</sup>)", "Prefix / mask", "Network", "Usable hosts", "Broadcast"],
  ["LAN A", "100", "128", "/25 — 255.255.255.128", "192.168.10.0", ".1 – .126 (126)", ".127"],
  ["LAN B", "50", "64", "/26 — 255.255.255.192", "192.168.10.128", ".129 – .190 (62)", ".191"],
  ["LAN C", "25", "32", "/27 — 255.255.255.224", "192.168.10.192", ".193 – .222 (30)", ".223"],
  ["LAN D", "10", "16", "/28 — 255.255.255.240", "192.168.10.224", ".225 – .238 (14)", ".239"],
  ["WAN 1", "2", "4", "/30 — 255.255.255.252", "192.168.10.240", ".241 – .242 (2)", ".243"],
  ["WAN 2", "2", "4", "/30 — 255.255.255.252", "192.168.10.244", ".245 – .246 (2)", ".247"],
  ["Free", "", "8", "", "192.168.10.248 – .255", "", ""])
+ p("Without VLSM, every subnet would need the largest size (/25), and a /24 has only two /25s: the plan would be impossible. With VLSM it fits with 8 addresses to spare.")
+ example("Block <b>172.16.0.0/22</b> (1,024 addresses). Needs: HQ 500, Branch 1 200, Branch 2 100, Branch 3 50, one WAN link. "
          "HQ: 2<sup>9</sup> − 2 = 510 ≥ 500 → <b>/23, 172.16.0.0 – 172.16.1.255</b> (hosts .0.1 – .1.254). "
          "Branch 1: 254 ≥ 200 → <b>/24, 172.16.2.0</b> (broadcast 172.16.2.255). "
          "Branch 2: 126 ≥ 100 → <b>/25, 172.16.3.0</b> (broadcast .3.127). "
          "Branch 3: 62 ≥ 50 → <b>/26, 172.16.3.128</b> (broadcast .3.191). "
          "WAN: <b>/30, 172.16.3.192</b> (hosts .193, .194; broadcast .195). Next free: 172.16.3.196.", "VLSM design 2")
+ trap("Always allocate <b>largest first</b>. If you place a /30 at .0 and then try a /25, the /25 cannot start at .4 — it must start at .128, wasting space. And remember the −2: 30 hosts need a /27 (30 usable), but <b>31</b> hosts need a /26.")
+ h("Wildcard masks")
+ plain("A <b>wildcard mask</b> is the <b>inverse</b> of the subnet mask: 0 means 'this bit must match', 1 means 'ignore this bit'. Compute it as <b>255.255.255.255 − subnet mask</b>, octet by octet. Cisco uses wildcards in <b>ACLs</b> (access control lists) and in <b>OSPF network</b> statements.")
+ table(["Subnet mask", "Wildcard mask", "Meaning in an ACL"],
  ["255.255.255.255 (/32)", "0.0.0.0", "Exactly one host (keyword <i>host</i>)"],
  ["255.255.255.252 (/30)", "0.0.0.3", "4 addresses"],
  ["255.255.255.224 (/27)", "0.0.0.31", "32 addresses"],
  ["255.255.255.0 (/24)", "0.0.0.255", "A whole /24"],
  ["255.255.252.0 (/22)", "0.0.3.255", "1,024 addresses"],
  ["255.255.240.0 (/20)", "0.0.15.255", "4,096 addresses"],
  ["0.0.0.0 (/0)", "255.255.255.255", "Any address (keyword <i>any</i>)"])
+ code("access-list 10 permit 192.168.1.0 0.0.0.255     ! all of 192.168.1.0/24\nrouter ospf 1\n network 10.1.1.0 0.0.0.3 area 0                ! a /30 link in area 0")
+ h("Quick subnetting table: /24 to /32")
+ table(["Prefix", "Subnet mask", "Wildcard", "Block size (addresses)", "Usable hosts", "Subnets inside one /24"],
  ["/24", "255.255.255.0", "0.0.0.255", "256", "254", "1"],
  ["/25", "255.255.255.128", "0.0.0.127", "128", "126", "2"],
  ["/26", "255.255.255.192", "0.0.0.63", "64", "62", "4"],
  ["/27", "255.255.255.224", "0.0.0.31", "32", "30", "8"],
  ["/28", "255.255.255.240", "0.0.0.15", "16", "14", "16"],
  ["/29", "255.255.255.248", "0.0.0.7", "8", "6", "32"],
  ["/30", "255.255.255.252", "0.0.0.3", "4", "<b>2</b> (point-to-point links)", "64"],
  ["/31", "255.255.255.254", "0.0.0.1", "2", "2 — point-to-point only (RFC 3021), no network/broadcast", "128"],
  ["/32", "255.255.255.255", "0.0.0.0", "1", "1 — a single host route (loopbacks)", "256"])
+ h("/16 to /23 (block is in the third octet)")
+ table(["Prefix", "Subnet mask", "Block in 3rd octet", "Addresses", "Usable hosts"],
  ["/16", "255.255.0.0", "—", "65,536", "65,534"],
  ["/17", "255.255.128.0", "128", "32,768", "32,766"],
  ["/18", "255.255.192.0", "64", "16,384", "16,382"],
  ["/19", "255.255.224.0", "32", "8,192", "8,190"],
  ["/20", "255.255.240.0", "16", "4,096", "4,094"],
  ["/21", "255.255.248.0", "8", "2,048", "2,046"],
  ["/22", "255.255.252.0", "4", "1,024", "1,022"],
  ["/23", "255.255.254.0", "2", "512", "510"])
+ note("Same pattern repeats in the second octet for /8 to /15: /12 = 255.240.0.0 (block 16), /13 = 255.248.0.0 (block 8), and so on.")
+ key("VLSM = different masks inside one block; allocate largest first; needs classless protocols (RIPv2, OSPF, EIGRP, IS-IS, BGP — not RIPv1/IGRP). Hosts → prefix: 2 → /30, 6 → /29, 14 → /28, 30 → /27, 62 → /26, 126 → /25, 254 → /24, 510 → /23. Wildcard = 255.255.255.255 − mask (/24 → 0.0.0.255, /30 → 0.0.0.3); 0.0.0.0 = host, 255.255.255.255 = any. /30 for WAN links (2 hosts); /31 allowed on point-to-point (RFC 3021); /32 = host route.", "Most likely to be asked")
)),

S("n-ipheader", "The IPv4 Header, Field by Field", (
plain("Every IPv4 datagram starts with a <b>header</b> of <b>20 to 60 bytes</b>: a fixed 20-byte part plus up to 40 bytes of options. The header carries everything a router needs: where the packet goes, how long it may live, what is inside, and how to put fragments back together.",
      analogy="The header is the label on a parcel: to and from addresses, weight, a 'fragile' sticker, a 'part 2 of 3' note, and a 'return if not delivered in 10 days' stamp (TTL).")
+ IPV4_HDR_SVG
+ table(["Field", "Bits", "What it does / key values"],
  ["<b>Version</b>", "4", "4 for IPv4 (0100). (IPv6 = 6.)"],
  ["<b>IHL / HLEN</b> (header length)", "4", "Header length in <b>4-byte words</b>. Min <b>5</b> (20 bytes), max <b>15</b> (60 bytes). Header bytes = HLEN × 4"],
  ["<b>DSCP + ECN</b> (old name: Type of Service, TOS)", "6 + 2", "DSCP = priority class for QoS / DiffServ (e.g. EF = 46 for voice); ECN = congestion marking without dropping (see [[n-qos]])"],
  ["<b>Total length</b>", "16", "Header + data in <b>bytes</b>. Max 2<sup>16</sup> − 1 = <b>65,535</b>. Data = total length − HLEN × 4"],
  ["<b>Identification</b>", "16", "Same value in all fragments of one datagram"],
  ["<b>Flags</b>", "3", "Bit 0 reserved (0); <b>DF</b> = Don't Fragment; <b>MF</b> = More Fragments (1 on all fragments except the last)"],
  ["<b>Fragment offset</b>", "13", "Where this fragment's data sits in the original, in units of <b>8 bytes</b>"],
  ["<b>TTL</b> (time to live)", "8", "Decreased by 1 at every router; packet dropped at 0 and ICMP 'Time exceeded' sent back. Max 255. Typical start: Linux 64, Windows 128, Cisco 255"],
  ["<b>Protocol</b>", "8", "Which protocol is inside (table below)"],
  ["<b>Header checksum</b>", "16", "One's-complement checksum of the <b>header only</b>; recomputed at <b>every router</b> because TTL changes"],
  ["<b>Source address</b>", "32", "Sender's IP"],
  ["<b>Destination address</b>", "32", "Final receiver's IP (does not change hop to hop, except through NAT)"],
  ["<b>Options + padding</b>", "0 – 320", "Record route, strict / loose source route, timestamp, security; padded to a multiple of 4 bytes"])
+ h("Protocol field values")
+ table(["Value", "Protocol", "Value", "Protocol"],
  ["<b>1</b>", "<b>ICMP</b>", "<b>41</b>", "IPv6 inside IPv4 (6to4, 6in4 tunnels)"],
  ["<b>2</b>", "<b>IGMP</b>", "47", "GRE"],
  ["4", "IP-in-IP", "<b>50</b> / <b>51</b>", "IPsec <b>ESP</b> / <b>AH</b>"],
  ["<b>6</b>", "<b>TCP</b>", "58", "ICMPv6 (in IPv6)"],
  ["<b>17</b>", "<b>UDP</b>", "<b>88</b>", "<b>EIGRP</b>"],
  ["103", "PIM", "<b>89</b>", "<b>OSPF</b>"],
  ["112", "VRRP", "132", "SCTP"])
+ h("Header numericals")
+ example("The first byte of a header is <b>0x45</b> = 0100 0101 → version <b>4</b>, HLEN <b>5</b> → header = 5 × 4 = <b>20 bytes</b>, no options. "
          "If total length = 0x0028 = <b>40</b>, the data = 40 − 20 = <b>20 bytes</b>.", "Numerical 1")
+ example("HLEN = <b>8</b> → header = 8 × 4 = 32 bytes → options = 32 − 20 = <b>12 bytes</b>. "
          "A header arrives with first 8 bits <b>01000010</b>: version 4, HLEN 2 → 8 bytes, but the minimum is 20 bytes (HLEN 5) → <b>the packet is in error and is dropped</b> (Forouzan).", "Numerical 2")
+ example("Maximum data in one IPv4 datagram = 65,535 − 20 = <b>65,515 bytes</b> (with no options). With 40 bytes of options: 65,535 − 60 = 65,475.", "Numerical 3")
+ example("A packet leaves a Linux host with TTL 64 and crosses 4 routers. TTL on arrival = 64 − 4 = <b>60</b>. "
          "A packet with TTL 1 reaching a router is dropped there (TTL becomes 0) and the router sends ICMP Time Exceeded — this is how traceroute works (section [[n-arp]]).", "Numerical 4")
+ example("Header (hex words, checksum field set to 0): 4500 0073 0000 4000 4011 0000 c0a8 0001 c0a8 00c7. "
          "Sum of the ten words = 0x2479C. Fold the carry: 0x479C + 0x2 = <b>0x479E</b>. One's complement: <b>checksum = 0xB861</b>. "
          "Reading the header: HLEN 5, total length 0x73 = 115 bytes, flags 0x4000 = <b>DF set</b>, offset 0, TTL 0x40 = 64, protocol 0x11 = <b>17 (UDP)</b>, 192.168.0.1 → 192.168.0.199. "
          "Receiver check: adding all ten words including 0xB861 gives 0xFFFF → no error. (Checksum method: section [[n-errors]].)", "Numerical 5: header checksum")
+ trap("HLEN counts <b>4-byte words</b>, total length counts <b>bytes</b>, fragment offset counts <b>8-byte units</b>. Three different units in one header — the favourite trap.")
+ trap("The IPv4 checksum covers <b>only the header</b> (data is protected by TCP/UDP checksums). IPv6 has <b>no</b> header checksum at all.")
+ key("Header 20–60 bytes; HLEN × 4 = header bytes (min 5, max 15); total length max 65,535; fragment offset × 8; flags: reserved, DF, MF; TTL max 255, −1 per hop; protocol: 1 ICMP, 2 IGMP, 6 TCP, 17 UDP, 41 IPv6, 50 ESP, 51 AH, 88 EIGRP, 89 OSPF; header checksum recomputed at each hop; TOS byte now = DSCP (6) + ECN (2). Fields that change at every router: TTL and checksum (and fragmentation fields if it fragments).", "Most likely to be asked")
)),

S("n-frag", "Fragmentation: Worked Numericals, Reassembly and Path MTU Discovery", (
plain("Every link has an <b>MTU</b> (Maximum Transmission Unit): the largest IP packet its frame can carry. If a router must send a datagram bigger than the next link's MTU, an IPv4 router <b>cuts it into fragments</b>. Each fragment is a full IP datagram with its own header. Fragments are joined again (<b>reassembled</b>) only at the <b>final destination</b>, never at routers on the way.",
      analogy="Moving house with a small car: you split the furniture into car-sized loads, number each load ('starts at item 185, more to come') and rebuild everything only at the new house.")
+ h("Typical MTUs")
+ table(["Link", "MTU (bytes)"],
  ["<b>Ethernet</b>", "<b>1,500</b> (jumbo frames: 9,000)"],
  ["Wi-Fi 802.11", "2,304 (usually 1,500 in practice)"],
  ["FDDI", "4,352"], ["Token Ring (4 Mbps)", "4,464"],
  ["X.25", "576"], ["PPP (Forouzan's table)", "296 (real PPP links usually use 1,500)"],
  ["Minimum every IPv4 link must carry", "<b>68</b>; every host must accept a 576-byte datagram"],
  ["Minimum IPv6 link MTU", "<b>1,280</b>"])
+ h("The three fields used")
+ ul("<b>Identification</b>: copied unchanged into every fragment, so the receiver knows which pieces belong together (with source, destination and protocol).",
     "<b>MF</b> (More Fragments): 1 on every fragment except the last; 0 on the last. <b>DF</b> (Don't Fragment): if set and the packet is too big, the router drops it and sends ICMP 'Fragmentation needed and DF set' (type 3, code 4).",
     "<b>Fragment offset</b>: position of this fragment's first data byte in the original data, divided by 8. So the data in every fragment except the last must be a <b>multiple of 8 bytes</b>.")
+ h("Recipe")
+ ol("Data in the original = total length − header (usually 20).",
     "Max data per fragment = MTU − 20, then <b>round down to a multiple of 8</b>.",
     "Cut the data into pieces of that size; the last piece takes the rest.",
     "Offset of each fragment = (bytes of data before it) ÷ 8. MF = 1 for all but the last.",
     "Total length of each fragment = its data + 20.")
+ example("A datagram of <b>4,000 bytes</b> (20 header + 3,980 data) must cross a link with MTU <b>1,500</b>. "
          "Max data per fragment = 1,500 − 20 = 1,480 (already a multiple of 8). 3,980 = 1,480 + 1,480 + 1,020 → <b>3 fragments</b>.", "Numerical 1 (Kurose)")
+ table(["Fragment", "Data bytes", "Bytes of original", "Total length", "Offset", "MF"],
  ["1", "1,480", "0 – 1,479", "1,500", "0", "1"],
  ["2", "1,480", "1,480 – 2,959", "1,500", "1,480 / 8 = <b>185</b>", "1"],
  ["3", "1,020", "2,960 – 3,979", "1,040", "2,960 / 8 = <b>370</b>", "0"])
+ example("A datagram carries <b>3,000 bytes of data</b> (20-byte header); MTU = <b>1,000</b>. "
          "MTU − 20 = 980, but 980 is <b>not</b> a multiple of 8 → round down to <b>976</b> (122 × 8). "
          "3,000 = 976 + 976 + 976 + 72 → <b>4 fragments</b>. "
          "Offsets: 0, 976/8 = <b>122</b>, 1,952/8 = <b>244</b>, 2,928/8 = <b>366</b>. Total lengths: 996, 996, 996, <b>92</b>. MF: 1, 1, 1, 0. "
          "Extra header bytes sent because of fragmentation = 3 × 20 = 60.", "Numerical 2: the multiple-of-8 trap")
+ example("Fragment 1 of Numerical 1 (data 1,480, offset 0, MF = 1) now meets a link with MTU <b>576</b>. "
          "Max data = 576 − 20 = 556 → round down to <b>552</b>. 1,480 = 552 + 552 + 376 → 3 smaller fragments. "
          "Offsets are <b>still measured from the start of the original datagram</b>: 0, 552/8 = <b>69</b>, 1,104/8 = <b>138</b>. "
          "MF = 1 on <b>all three</b> — even the last piece, because the original fragment was not the end of the datagram. "
          "(If fragment 3 of Numerical 1, offset 370, MF = 0, met the same link: 1,020 = 552 + 468 → offsets 370 and 439, MF 1 then 0.)", "Numerical 3: fragmenting a fragment")
+ h("Reading a single fragment")
+ example("A fragment arrives with <b>HLEN 5, offset 100, total length 100, MF 1</b>. "
          "Header = 20 bytes, so data = 80 bytes. First data byte = 100 × 8 = <b>800</b>; last = 800 + 80 − 1 = <b>879</b>. "
          "MF = 1 and offset ≠ 0 → a <b>middle</b> fragment.", "Numerical 4 (Forouzan)")
+ table(["MF", "Offset", "Which fragment?"],
  ["0", "0", "Not fragmented at all (whole datagram)"],
  ["1", "0", "<b>First</b> fragment"],
  ["1", "≠ 0", "<b>Middle</b> fragment"],
  ["0", "≠ 0", "<b>Last</b> fragment — and offset × 8 + its data = the original data size"])
+ example("The last fragment has offset 200, total length 800, HLEN 5. Its data = 780 bytes, starting at byte 1,600. So the original datagram carried 1,600 + 780 = <b>2,380 bytes of data</b> (total length 2,400 with its 20-byte header).", "Numerical 5: size of the original")
+ h("Reassembly at the destination")
+ ul("The destination collects fragments with the same (source, destination, ID, protocol), sorts them by offset, and waits until the one with MF = 0 arrives and there are no gaps.",
     "A <b>reassembly timer</b> runs; if it expires, all fragments are discarded and ICMP Time Exceeded (code 1, 'fragment reassembly time exceeded') is sent.",
     "If <b>any</b> fragment is lost, the whole datagram is lost — IP does not resend one fragment. That is why fragmentation is avoided.",
     "Options: some options (with the 'copy' bit set) are copied into every fragment; others go only in the first.")
+ h("Path MTU Discovery (PMTUD)")
+ ul("The sender sets <b>DF = 1</b> and sends large packets.",
     "A router whose next link is too small drops the packet and replies with ICMP <b>type 3, code 4</b> ('Fragmentation needed and DF set'), including the next-hop MTU.",
     "The sender lowers its packet size and tries again, until it finds the smallest MTU on the path. TCP then uses an MSS that fits.",
     "<b>IPv6</b>: routers <b>never</b> fragment. Only the source may fragment (using a Fragment extension header), after learning the path MTU from ICMPv6 <b>'Packet Too Big'</b> (type 2).")
+ trap("Offsets are <b>always relative to the original datagram</b>, even after a fragment is fragmented again. And if the input piece had MF = 1, <b>every</b> piece made from it keeps MF = 1.")
+ trap("Data per fragment must be a multiple of 8 (except the last). MTU 1,000 gives 976 data bytes, not 980. Also, the 20-byte header is repeated in each fragment — divide the <b>data</b>, not the total length.")
+ key("Fragment only in IPv4 routers; reassemble only at the destination. Max data per fragment = (MTU − 20) rounded down to a multiple of 8. Offset = data before ÷ 8. MF = 1 except on the last; DF = 1 forbids fragmentation (ICMP type 3 code 4). 4,000-byte datagram over MTU 1,500 → 3 fragments: data 1,480/1,480/1,020, offsets 0/185/370. Ethernet MTU 1,500; IPv4 minimum 68 (hosts accept 576); IPv6 minimum 1,280; IPv6 routers never fragment (Packet Too Big).", "Most likely to be asked")
)),

S("n-ipv6", "IPv6: Addresses, Compression, Header, Autoconfiguration and Transition", (
plain("<b>IPv6</b> (RFC 2460 in 1998, now RFC 8200) is the next version of IP. Its address is <b>128 bits</b> long, giving 2<sup>128</sup> ≈ <b>3.4 × 10<sup>38</sup></b> addresses — enough that NAT is no longer needed. It also has a simpler fixed header, built-in autoconfiguration and no broadcast.",
      analogy="IPv4 is a city whose phone numbers have run out, so everyone shares an office switchboard (NAT). IPv6 gives every person, fridge and light bulb their own direct number, with numbers to spare for billions of other planets.")
+ h("Writing an IPv6 address")
+ ul("128 bits are written as <b>8 groups of 4 hexadecimal digits</b> (each group = 16 bits, called a <b>hextet</b>), separated by colons: 2001:0db8:0000:0000:0000:ff00:0042:8329.",
     "<b>Rule 1 — drop leading zeros</b> in any group: 0db8 → db8, 0042 → 42, 0000 → 0.",
     "<b>Rule 2 — double colon</b>: <b>one</b> run of consecutive all-zero groups may be replaced by <b>::</b>. It may be used <b>only once</b> in an address, otherwise you could not tell how many zeros each :: hides.",
     "Recommended style (RFC 5952): lower-case letters; use :: on the <b>longest</b> zero run (the first one if two runs tie); do not use :: for a single 0 group.",
     "Prefixes use CIDR style: 2001:db8:abcd::/48. A normal LAN subnet is a <b>/64</b>.")
+ example("2001:0db8:0000:0000:0000:ff00:0042:8329 → <b>2001:db8::ff00:42:8329</b>. "
          "FE80:0000:0000:0000:0202:B3FF:FE1E:8329 → <b>fe80::202:b3ff:fe1e:8329</b>. "
          "2001:0db8:85a3:0000:0000:8a2e:0370:7334 → <b>2001:db8:85a3::8a2e:370:7334</b>. "
          "2001:0db8:0000:abcd:0000:0000:0000:1234 → <b>2001:db8:0:abcd::1234</b> (the longer run gets ::, the single 0 stays). "
          "2001:0db8:0000:0000:0001:0000:0000:0001 → <b>2001:db8::1:0:0:1</b> (two runs of equal length: compress the first). "
          "0000:…:0001 → <b>::1</b> (loopback). All zeros → <b>::</b> (unspecified). 2001:0db8:0001:0000:0000:0000:0000:0000 → <b>2001:db8:1::</b>.", "Worked examples: compression")
+ example("Expand <b>2001:db8:a::1</b>. Written groups: 2001, db8, a, 1 = 4 groups, so :: hides 8 − 4 = <b>4 zero groups</b>. "
          "Answer: <b>2001:0db8:000a:0000:0000:0000:0000:0001</b>. "
          "Expand fe80::1 → fe80:0000:0000:0000:0000:0000:0000:0001 (:: hides 6 groups).", "Worked example: expansion")
+ example("<b>2001::25de::cade</b> — invalid (two ::). <b>2001:db8:0:0:0:0:0:0:1</b> — invalid (9 groups). <b>2001:db8::g1</b> — invalid ('g' is not hex). "
          "<b>2001:db8:0:1::1</b> — valid; it is 2001:0db8:0000:0001:0000:0000:0000:0001.", "Worked example: valid or invalid?")
+ IPV6_SVG
+ h("Address types")
+ table(["Type", "Prefix", "Notes"],
  ["<b>Global unicast</b>", "<b>2000::/3</b> (starts with 2 or 3)", "Public, routable on the Internet (like public IPv4)"],
  ["<b>Link-local</b>", "<b>FE80::/10</b>", "Automatic on every IPv6 interface; valid only on the local link; never routed; used by NDP and routing protocols"],
  ["<b>Unique local</b> (ULA)", "<b>FC00::/7</b> (in practice FD00::/8)", "Private addresses, like RFC 1918; replaced the old site-local FEC0::/10"],
  ["<b>Multicast</b>", "<b>FF00::/8</b>", "FF02::1 all nodes, FF02::2 all routers, FF02::5 OSPFv3, FF02::9 RIPng, FF02::A EIGRP, FF02::1:FF00:0/104 solicited-node"],
  ["<b>Anycast</b>", "Taken from unicast space", "Same address on several interfaces; packet goes to the <b>nearest</b> one"],
  ["Loopback", "<b>::1/128</b>", "Like 127.0.0.1"],
  ["Unspecified", "<b>::/128</b>", "Like 0.0.0.0"],
  ["IPv4-mapped", "::FFFF:0:0/96", "e.g. ::ffff:192.168.1.1, used by dual-stack software"],
  ["Documentation", "2001:DB8::/32", "For books only"],
  ["6to4", "2002::/16", "Transition tunnels"])
+ ul("<b>No broadcast</b> in IPv6. Its jobs are done by multicast (e.g. FF02::1 all nodes).",
     "One interface normally has <b>several</b> IPv6 addresses at once (link-local + one or more global).",
     "Three kinds of delivery: unicast, multicast, anycast.")
+ h("The IPv6 header: fixed 40 bytes")
+ table(["Field", "Bits", "Notes"],
  ["Version", "4", "6"],
  ["<b>Traffic class</b>", "8", "Like IPv4 DSCP + ECN (priority)"],
  ["<b>Flow label</b>", "20", "Marks packets of one flow for special handling (new in IPv6)"],
  ["<b>Payload length</b>", "16", "Length <b>after</b> the 40-byte header (extension headers + data); max 65,535 (more with a jumbogram option)"],
  ["<b>Next header</b>", "8", "Type of the next header: an extension header or TCP (6) / UDP (17) / ICMPv6 (58). Replaces IPv4's Protocol field"],
  ["<b>Hop limit</b>", "8", "Same job as TTL"],
  ["Source address", "128", ""],
  ["Destination address", "128", ""])
+ p("4 + 8 + 20 + 16 + 8 + 8 = 64 bits = 8 bytes, plus 2 × 16 bytes of addresses = <b>40 bytes</b>.")
+ ul("<b>Removed</b> from the IPv4 header: header length (the header is fixed), <b>header checksum</b> (layer 2 and TCP/UDP already check; saves work at every hop), identification/flags/offset (moved into a Fragment extension header), options (moved into extension headers).",
     "<b>Extension headers</b> (next-header values): Hop-by-Hop Options <b>0</b> (the only one every router examines), Routing <b>43</b>, Fragment <b>44</b>, ESP <b>50</b>, AH <b>51</b>, Destination Options <b>60</b>, No Next Header <b>59</b>. Recommended order: Hop-by-Hop, Destination Options, Routing, Fragment, AH, ESP, Destination Options, upper layer.",
     "<b>Fragmentation only at the source</b>, never at routers; routers send ICMPv6 'Packet Too Big'. Minimum link MTU <b>1,280</b> bytes.",
     "<b>IPsec</b> support was mandatory in the original IPv6 spec (now 'should').")
+ h("Interface IDs: EUI-64")
+ ol("Take the 48-bit MAC, e.g. 00:1A:2B:3C:4D:5E.",
     "Split it in half and insert <b>FF:FE</b> in the middle: 00:1A:2B:<b>FF:FE</b>:3C:4D:5E (now 64 bits).",
     "<b>Flip the 7th bit</b> (the universal/local bit) of the first byte: 00 = 0000 0000 → 0000 00<b>1</b>0 = <b>02</b>.",
     "Result: 021A:2BFF:FE3C:4D5E. Link-local address: <b>fe80::21a:2bff:fe3c:4d5e</b>.")
+ example("MAC 70:B3:D5:12:34:56. 0x70 = 0111 0000 → flip bit 7 → 0111 0010 = 0x72. Interface ID = <b>72b3:d5ff:fe12:3456</b>; link-local <b>fe80::72b3:d5ff:fe12:3456</b>.", "Worked example: EUI-64")
+ p("Because EUI-64 exposes the MAC (privacy problem), modern systems usually use <b>random</b> interface IDs (privacy extensions, RFC 8981).")
+ h("Autoconfiguration and Neighbour Discovery")
+ ul("<b>SLAAC</b> (Stateless Address Autoconfiguration): the host makes a link-local address, asks routers for the prefix (Router Solicitation), gets a Router Advertisement with the /64 prefix, and adds its own interface ID. No server needed.",
     "<b>DAD</b> (Duplicate Address Detection): before using an address, the host sends a Neighbour Solicitation for it; if nobody answers, it is free.",
     "<b>DHCPv6</b> (UDP 546 client / 547 server): 'stateful' alternative when the network wants central control.",
     "<b>NDP</b> (Neighbour Discovery Protocol) uses ICMPv6 and <b>replaces ARP</b>, router discovery and redirects: <b>RS 133, RA 134, NS 135, NA 136, Redirect 137</b>. NS goes to the <b>solicited-node multicast</b> address FF02::1:FFxx:xxxx (last 24 bits of the target), not to a broadcast.",
     "<b>ICMPv6</b> (next header 58) also carries errors (1 Destination Unreachable, 2 Packet Too Big, 3 Time Exceeded, 4 Parameter Problem), echo (128 request, 129 reply) and <b>MLD</b>, which replaces IGMP.")
+ h("Moving from IPv4 to IPv6")
+ table(["Method", "How it works", "Examples"],
  ["<b>Dual stack</b>", "Devices run IPv4 and IPv6 side by side; DNS decides which to use", "Most networks today"],
  ["<b>Tunnelling</b>", "IPv6 packets are put <b>inside IPv4</b> packets (protocol 41) to cross an IPv4-only network", "6in4, <b>6to4</b> (2002::/16 + the 32-bit IPv4 address), Teredo (over UDP, through NAT), ISATAP, 6rd"],
  ["<b>Translation</b>", "Header translation between the two versions", "<b>NAT64</b> with DNS64 (prefix 64:ff9b::/96), SIIT, NAT-PT (obsolete)"])
+ example("6to4 prefix for public IPv4 131.107.1.5: 131 = 83, 107 = 6b, 1 = 01, 5 = 05 → <b>2002:836b:0105::/48</b> (written 2002:836b:105::/48). "
          "NAT64: IPv4 192.0.2.33 appears to IPv6 hosts as <b>64:ff9b::c000:221</b> (c0.00.02.21 = 192.0.2.33).", "Worked example")
+ h("IPv4 vs IPv6")
+ table(["Feature", "IPv4", "IPv6"],
  ["Address size", "32 bits (dotted decimal)", "<b>128 bits</b> (hex, colon-separated)"],
  ["Number of addresses", "2<sup>32</sup> ≈ 4.3 × 10<sup>9</sup>", "2<sup>128</sup> ≈ 3.4 × 10<sup>38</sup>"],
  ["Header", "20 – 60 bytes, variable, 12+ fields", "<b>40 bytes fixed</b>, 8 fields"],
  ["Header checksum", "Yes", "<b>No</b>"],
  ["Fragmentation", "Sender and routers", "<b>Sender only</b>"],
  ["Options", "In the header", "Extension headers"],
  ["Broadcast", "Yes", "<b>No</b> (multicast instead)"],
  ["Address configuration", "Manual or DHCP", "SLAAC, DHCPv6 or manual"],
  ["IP → MAC", "ARP (broadcast)", "NDP (ICMPv6 multicast)"],
  ["Group management", "IGMP", "MLD"],
  ["IPsec", "Optional add-on", "Built in (originally mandatory)"],
  ["Flow label / QoS", "TOS/DSCP", "Traffic class + flow label"],
  ["Lifetime field", "TTL", "Hop limit"],
  ["Loopback", "127.0.0.1", "::1"],
  ["Private range", "10/8, 172.16/12, 192.168/16", "FC00::/7"],
  ["DNS record", "A", "<b>AAAA</b>"],
  ["Minimum MTU", "68 (576 accepted)", "1,280"])
+ example("A company gets 2001:db8:abcd::/48. Number of /64 subnets = 2<sup>64 − 48</sup> = 2<sup>16</sup> = <b>65,536</b>. Each /64 holds 2<sup>64</sup> ≈ 1.8 × 10<sup>19</sup> addresses.", "Numerical")
+ trap("<b>::</b> may appear only <b>once</b>. Leading zeros may be dropped, but <b>trailing zeros may not</b>: 0db8 → db8 is fine, but db80 cannot become db8.")
+ trap("IPv6 has <b>no broadcast</b>, <b>no header checksum</b> and <b>no fragmentation by routers</b>. Header is 40 bytes (not 20, not 60). Payload length does not include the 40-byte base header.")
+ key("128 bits; 8 hextets; drop leading zeros; :: once only for the longest zero run. Global 2000::/3; link-local FE80::/10; unique local FC00::/7; multicast FF00::/8; loopback ::1; unspecified ::; no broadcast; anycast = nearest. Header 40 bytes fixed: version, traffic class (8), flow label (20), payload length (16), next header (8), hop limit (8), src, dst. No checksum, no router fragmentation (Packet Too Big), min MTU 1,280. EUI-64: insert FFFE, flip 7th bit. NDP (ICMPv6 133–137) replaces ARP; MLD replaces IGMP; SLAAC; DHCPv6 546/547. Transition: dual stack, tunnelling (6to4 2002::/16, protocol 41), translation (NAT64). DNS record AAAA.", "Most likely to be asked")
)),

S("n-nat", "NAT: Static, Dynamic and PAT", (
plain("<b>NAT</b> (Network Address Translation, RFC 3022) lets many devices with <b>private</b> addresses share a few (often just one) <b>public</b> addresses. The NAT router rewrites the source address (and often port) of every outgoing packet, remembers the change in a <b>translation table</b>, and reverses it for the replies.",
      "NAT is the main reason IPv4 has lasted so long after the free addresses ran out.",
      analogy="A company reception with one public phone number. Callers inside dial out through the switchboard; the person you call sees only the main number. When they ring back, the receptionist checks her notebook to see which extension made the call and puts it through.")
+ h("Types of NAT")
+ table(["Type", "Mapping", "Use"],
  ["<b>Static NAT</b>", "One private ↔ one public address, permanent", "A server inside that must be reachable from outside"],
  ["<b>Dynamic NAT</b>", "Private addresses get a public one from a <b>pool</b>, first come first served", "When you have a few public addresses; if the pool is empty, new hosts must wait"],
  ["<b>PAT / NAPT</b> ('NAT overload')", "Many private ↔ <b>one</b> public address, told apart by <b>port numbers</b>", "Home routers, offices — the most common form"],
  ["Port forwarding (static PAT)", "Public IP:port → fixed inside IP:port", "Running a game or web server at home"],
  ["CGNAT (carrier-grade NAT)", "The ISP does NAT again for many customers; uses 100.64.0.0/10", "Mobile networks, many Indian broadband ISPs"])
+ h("Cisco terms")
+ table(["Term", "Meaning", "Example below"],
  ["Inside local", "Private address of the inside host", "192.168.1.10"],
  ["Inside global", "Public address that represents it outside", "203.0.113.5"],
  ["Outside global", "Real address of the outside host", "8.8.8.8"],
  ["Outside local", "How the outside host appears inside (usually the same)", "8.8.8.8"])
+ h("Worked PAT translation table")
+ example("Home router public IP <b>203.0.113.5</b>; inside hosts 192.168.1.10 and 192.168.1.20. "
          "(1) Host .10 sends from 192.168.1.10:<b>3345</b> to 8.8.8.8:53 (DNS). The router rewrites the source to 203.0.113.5:<b>5001</b> and records the pair. "
          "(2) Host .20 sends from 192.168.1.20:<b>3345</b> (same port by chance) to 93.184.216.34:443. The router uses 203.0.113.5:<b>5002</b>. "
          "(3) Host .10 opens a second connection from port 3346 to 93.184.216.34:443 → 203.0.113.5:<b>5003</b>. "
          "(4) A reply arrives for 203.0.113.5:5002 from 93.184.216.34:443. The table says 5002 → 192.168.1.20:3345, so the router rewrites the destination and delivers it to host .20.", "Worked example: NAPT")
+ table(["Inside local IP:port", "Inside global IP:port", "Outside IP:port", "Protocol"],
  ["192.168.1.10:3345", "203.0.113.5:5001", "8.8.8.8:53", "UDP"],
  ["192.168.1.20:3345", "203.0.113.5:5002", "93.184.216.34:443", "TCP"],
  ["192.168.1.10:3346", "203.0.113.5:5003", "93.184.216.34:443", "TCP"])
+ ul("Each public IP has 65,536 port numbers per protocol, so one address can in theory carry tens of thousands of connections at once.",
     "An unsolicited packet from outside finds no entry in the table and is <b>dropped</b> — this gives some accidental security (but NAT is not a firewall).",
     "NAT changes the IP header, so it recomputes the <b>IP checksum</b> and the <b>TCP/UDP checksum</b> (which covers a pseudo-header with the IP addresses).")
+ h("Pros and cons")
+ table(["Advantages", "Disadvantages"],
  ["Saves public IPv4 addresses", "Breaks the <b>end-to-end</b> principle: outside hosts cannot start connections to inside hosts"],
  ["Hides the inside network layout", "Problems for protocols that carry IP addresses inside their data (FTP active mode, SIP/VoIP) — need ALGs (application-level gateways)"],
  ["Change ISP without renumbering inside", "IPsec <b>AH</b> fails (it protects the IP addresses NAT changes); ESP needs NAT-T (UDP 4500)"],
  ["Some protection from unsolicited inbound traffic", "Extra processing and per-connection state; hard to trace users (logging needed for CGNAT)"],
  ["", "Peer-to-peer apps need tricks (STUN, TURN, hole punching)"])
+ trap("NAT works with <b>layer 3 and layer 4</b> information (IP addresses and ports) — PAT needs ports, so it only works directly for TCP, UDP and ICMP (using the query ID). NAT is not a security device by design; a firewall is (section [[n-firewall]]).")
+ trap("Static NAT is 1:1, dynamic NAT is many-to-<b>pool</b> (still 1:1 at any moment), PAT is many-to-<b>one</b> using ports. Only PAT lets a whole office share a single public IP.")
+ key("NAT (RFC 3022) maps private ↔ public addresses; static (1:1, for servers), dynamic (pool), PAT/NAPT/overload (many:1 by port numbers, most common). Translation table holds inside local IP:port ↔ inside global IP:port. Rewrites IP and TCP/UDP checksums. Breaks end-to-end connectivity, IPsec AH, active FTP and SIP without ALGs; CGNAT uses 100.64.0.0/10. IPv6 makes NAT unnecessary.", "Most likely to be asked")
)),

S("n-arp", "ARP, RARP, BOOTP, DHCP, ICMP and IGMP", (
plain("These are the network layer's <b>helper protocols</b>. <b>ARP</b> finds the MAC address that goes with an IP address. <b>DHCP</b> gives a new device its IP address and settings. <b>ICMP</b> reports errors and answers ping. <b>IGMP</b> lets hosts join multicast groups.",
      analogy="ARP is shouting in a classroom 'Who is roll number 42? Tell me your seat!' — only roll 42 answers. DHCP is the hostel warden handing a new student a room number for one term. ICMP is the post office's 'returned to sender: address unknown' slip.")
+ h("ARP — Address Resolution Protocol (RFC 826, 1982)")
+ ul("Job: <b>IP address → MAC address</b> (logical → physical) on the <b>same local network</b>.",
     "<b>ARP request</b> is <b>broadcast</b> (destination MAC FF:FF:FF:FF:FF:FF): 'Who has 192.168.1.20? Tell 192.168.1.10.'",
     "<b>ARP reply</b> is <b>unicast</b> straight back to the asker: '192.168.1.20 is at 00:1A:2B:3C:4D:5E.'",
     "The answer is stored in the <b>ARP cache</b> for a while (minutes on PCs; 4 hours by default on Cisco routers). See it with <b>arp -a</b>.",
     "ARP packets go directly inside Ethernet frames, <b>EtherType 0x0806</b> (IP is 0x0800). ARP packet = <b>28 bytes</b> for IPv4 over Ethernet: hardware type (1 = Ethernet), protocol type (0x0800), hardware length 6, protocol length 4, <b>operation (1 = request, 2 = reply)</b>, sender MAC, sender IP, target MAC (all 0s in a request), target IP.",
     "If the destination is on <b>another network</b>, the host ARPs for its <b>default gateway</b>'s MAC, not for the far host.")
+ table(["Case (Forouzan's four cases)", "Sender", "Whose IP does it ARP for?"],
  ["1", "Host → host on the same network", "The destination host"],
  ["2", "Host → host on another network", "The <b>default router</b> (gateway)"],
  ["3", "Router → router (next hop)", "The next-hop router (from the routing table)"],
  ["4", "Router → host on its own network", "The destination host"])
+ ul("<b>Gratuitous ARP</b>: a host announces its own IP–MAC pair without being asked (request for its own IP). Used to detect duplicate IPs and to update others' caches after a change (e.g. failover).",
     "<b>Proxy ARP</b>: a router answers ARP requests for hosts on another network with its own MAC, so hosts without a proper gateway setting still work.",
     "<b>ARP spoofing / poisoning</b>: an attacker sends fake replies to link the gateway's IP to its own MAC (man-in-the-middle) — ARP has no authentication. Defence: Dynamic ARP Inspection, static entries. See [[n-attacks]].",
     "Inverse ARP (InARP) finds the IP for a known DLCI in Frame Relay. In IPv6, ARP is replaced by <b>NDP</b> (section [[n-ipv6]]).")
+ h("RARP and BOOTP — the older ways to get an address")
+ table(["", "RARP (RFC 903)", "BOOTP (RFC 951)", "DHCP (RFC 2131)"],
  ["Gives", "MAC → IP only", "IP, mask, gateway, boot server and file name", "Everything BOOTP gives + DNS, lease time, many options"],
  ["Runs over", "Directly on Ethernet (EtherType 0x8035)", "<b>UDP 67/68</b>", "<b>UDP 67/68</b> (same ports; DHCP extends BOOTP)"],
  ["Assignment", "Static table", "Static table (admin types every MAC)", "<b>Dynamic</b> from a pool, with leases; also static reservations"],
  ["Crosses routers?", "No (needs a server on every network)", "Yes, with a relay agent", "Yes, with a relay agent"],
  ["Status", "Obsolete", "Obsolete", "In use everywhere"])
+ h("DHCP — Dynamic Host Configuration Protocol")
+ ul("Client–server, over <b>UDP</b>: <b>server port 67</b>, <b>client port 68</b>.",
     "Gives: IP address, subnet mask (option 1), default gateway (option 3), DNS servers (option 6), lease time (option 51), domain name and more.",
     "<b>DORA</b> — four messages:")
+ table(["Step", "Message", "From → To", "Notes"],
  ["1", "<b>Discover</b>", "Client 0.0.0.0:68 → <b>255.255.255.255</b>:67", "<b>Broadcast</b>: 'Is there a DHCP server?'"],
  ["2", "<b>Offer</b>", "Server → client", "Server offers an address (unicast or broadcast)"],
  ["3", "<b>Request</b>", "Client → 255.255.255.255", "<b>Broadcast</b>, so every server learns which offer was accepted"],
  ["4", "<b>Acknowledgement</b> (ACK)", "Server → client", "Confirms; the lease starts. (NAK = refused.)"])
+ ul("<b>Lease</b>: the address is rented for a time. At <b>T1 = 50%</b> of the lease the client asks its server to renew (unicast); at <b>T2 = 87.5%</b> it asks any server (broadcast, 'rebinding'). Other messages: Decline (address already in use), Release (give it back), Inform, NAK.",
     "<b>DHCP relay agent</b>: DHCP Discover is a broadcast, which routers do not forward. A router configured as a relay (Cisco: <i>ip helper-address</i>) passes it as unicast to a server on another network, adding its own address (giaddr) so the server picks the right pool.",
     "If no DHCP server answers, Windows gives itself an <b>APIPA</b> address 169.254.x.x.",
     "Attacks: DHCP <b>starvation</b> (grab every address) and <b>rogue DHCP server</b> (hand out a fake gateway). Defence: DHCP snooping on switches.")
+ example("A DHCP lease of <b>8 days</b>: renewal starts at T1 = 50% = <b>4 days</b>; rebinding at T2 = 87.5% = <b>7 days</b>; if neither works, the address is lost at 8 days.", "Numerical")
+ h("ICMP — Internet Control Message Protocol (RFC 792)")
+ ul("Reports <b>errors</b> and answers <b>queries</b> about the network. ICMP messages are carried <b>inside IP</b> (protocol number <b>1</b>), yet ICMP is counted as a <b>network-layer</b> protocol.",
     "ICMP only <b>reports</b> errors to the <b>source</b>; it does not fix them. An error message carries the original IP header + the <b>first 8 bytes</b> of its data (enough for the ports).",
     "<b>No ICMP error</b> is sent: about another ICMP error message; for any fragment except the first; for multicast or broadcast destinations; for special addresses such as 127.0.0.0 or 0.0.0.0.")
+ table(["Type", "Message", "Kind", "Notes"],
  ["<b>0</b>", "<b>Echo reply</b>", "Query", "Answer to ping"],
  ["<b>3</b>", "<b>Destination unreachable</b>", "Error", "Codes: 0 network, 1 host, 2 protocol, <b>3 port</b>, <b>4 fragmentation needed and DF set</b>, 13 administratively prohibited"],
  ["4", "Source quench", "Error", "'Slow down' — <b>deprecated</b> (RFC 6633)"],
  ["<b>5</b>", "<b>Redirect</b>", "Error", "'Use a better router for this destination'"],
  ["<b>8</b>", "<b>Echo request</b>", "Query", "Sent by ping"],
  ["9 / 10", "Router advertisement / solicitation", "Query", "Router discovery"],
  ["<b>11</b>", "<b>Time exceeded</b>", "Error", "Code 0: TTL reached 0 (used by traceroute); code 1: fragment reassembly timer expired"],
  ["12", "Parameter problem", "Error", "Bad header field"],
  ["13 / 14", "Timestamp request / reply", "Query", "Clock comparison and RTT"],
  ["17 / 18", "Address mask request / reply", "Query", "Obsolete"])
+ h("Ping and traceroute")
+ ul("<b>ping</b> sends ICMP <b>Echo Request (8)</b> and waits for <b>Echo Reply (0)</b>; it reports round-trip time, TTL and packet loss.",
     "<b>traceroute</b> (Linux/Unix) / <b>tracert</b> (Windows) sends packets with <b>TTL = 1, 2, 3, …</b>. Router number k gets the packet with TTL 1, drops it, and returns ICMP <b>Time Exceeded (11)</b>, revealing its address. Usually 3 probes per TTL.",
     "How it knows it has arrived: Linux traceroute sends <b>UDP</b> to an unlikely high port (from 33434), so the destination answers <b>Port Unreachable (type 3, code 3)</b>. Windows tracert sends <b>ICMP Echo Requests</b>, so the destination answers <b>Echo Reply</b>.")
+ example("A traceroute to a server shows 7 numbered lines, the last being the server. The path crosses <b>6 routers</b>, and the probe that reached the server had TTL 7. The trace used 7 × 3 = 21 probe packets.", "Numerical: traceroute")
+ h("IGMP — Internet Group Management Protocol")
+ ul("Hosts use IGMP to tell their <b>local multicast router</b> which multicast groups they want to receive. IP protocol <b>2</b>; packets have <b>TTL 1</b> (never leave the LAN).",
     "Versions: <b>IGMPv1</b> (query + report), <b>IGMPv2</b> (adds <b>Leave Group</b> and group-specific queries), <b>IGMPv3</b> (adds <b>source filtering</b> — 'only from this source', used by SSM).",
     "Messages: Membership Query (router → 224.0.0.1 all hosts), Membership Report (host joins), Leave Group (v2, to 224.0.0.2 all routers). v3 reports go to 224.0.0.22.",
     "<b>IGMP snooping</b>: a switch listens to IGMP so it sends multicast only to ports with members. IPv6 uses <b>MLD</b> instead. Multicast routing: section [[n-multicast]].")
+ trap("ARP <b>request</b> = broadcast, ARP <b>reply</b> = unicast. ARP maps IP → MAC; <b>RARP</b> maps MAC → IP. To reach a host on another network, a host ARPs for the <b>gateway</b>.")
+ trap("DHCP uses <b>UDP</b> (not TCP): server <b>67</b>, client <b>68</b>. Discover and Request are both <b>broadcasts</b>. ICMP and IGMP are carried inside IP (protocol 1 and 2) but belong to the network layer, not the transport layer.")
+ trap("Linux traceroute uses <b>UDP</b> probes; Windows tracert uses <b>ICMP echo</b>. Both depend on ICMP <b>Time Exceeded</b> from routers. Ping uses ICMP types 8 and 0 — it has no port number.")
+ key("ARP: IP → MAC, request broadcast, reply unicast, EtherType 0x0806, 28-byte packet, cache (arp -a), gratuitous ARP (own IP; duplicate check), proxy ARP (router answers). RARP: MAC → IP (obsolete) → BOOTP (UDP 67/68, static) → DHCP (dynamic leases). DHCP DORA = Discover (broadcast), Offer, Request (broadcast), ACK; UDP 67 server / 68 client; renew at 50%, rebind at 87.5%; relay agent = ip helper-address. ICMP (protocol 1): 0 echo reply, 3 dest unreachable (code 3 port, code 4 frag needed + DF), 5 redirect, 8 echo request, 11 time exceeded; no error about an error. Ping = echo; traceroute = TTL 1, 2, 3 … + Time Exceeded. IGMP (protocol 2, TTL 1): v2 adds Leave, v3 adds source filtering; IPv6 uses MLD and NDP.", "Most likely to be asked")
)),
]
