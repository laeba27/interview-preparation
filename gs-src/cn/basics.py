from math import cos, sin, pi

from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 1 — Basics and Reference Models"
NAV = "Basics &amp; Models"


# ---------------------------------------------------------------- diagrams

def _osi_svg():
    rows = [
        ("7", "Application", "Data / message", "Specific (URL, e-mail)", "Gateway, L7 firewall"),
        ("6", "Presentation", "Data", "—", "—"),
        ("5", "Session", "Data", "—", "—"),
        ("4", "Transport", "Segment / datagram", "Port (16-bit)", "Gateway, L4 firewall"),
        ("3", "Network", "Packet (datagram)", "IP address (32-bit)", "Router, L3 switch"),
        ("2", "Data link", "Frame", "MAC (48-bit)", "Switch, bridge, NIC"),
        ("1", "Physical", "Bits", "—", "Hub, repeater, modem"),
    ]
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 400" role="img" aria-label="The seven OSI layers from Application at the top to Physical at the bottom, with the data unit, address and typical device of each layer, and how the four TCP/IP layers line up with them">',
           '  <text class="d-sub" x="20" y="26">OSI layer</text><text class="d-sub" x="200" y="26">Data unit (PDU)</text>',
           '  <text class="d-sub" x="360" y="26">Address</text><text class="d-sub" x="490" y="26">Typical device</text>',
           '  <text class="d-sub" x="694" y="26" text-anchor="middle">TCP/IP</text>']
    for i, (n, name, pdu, addr, dev) in enumerate(rows):
        y = 40 + i * 48
        out.append(f'  <rect class="d-box" x="14" y="{y}" width="170" height="42" rx="6"/>')
        out.append(f'  <text class="d-accent-text" x="30" y="{y + 26}">{n}</text><text class="d-label" x="50" y="{y + 26}">{name}</text>')
        out.append(f'  <text class="d-mono" x="200" y="{y + 26}">{pdu}</text>')
        out.append(f'  <text class="d-sub" x="360" y="{y + 26}">{addr}</text>')
        out.append(f'  <text class="d-sub" x="490" y="{y + 26}">{dev}</text>')
        if i < 6:
            out.append(f'  <path class="d-dash" d="M190 {y + 45}H630"/>')
    maps = [("Application", 40, 178), ("Transport", 184, 226), ("Internet", 232, 274), ("Network access", 280, 370)]
    for name, y1, y2 in maps:
        out.append(f'  <rect class="d-fill-accent" x="636" y="{y1}" width="116" height="{y2 - y1}" rx="6"/>'
                   f'<rect class="d-box-accent" x="636" y="{y1}" width="116" height="{y2 - y1}" rx="6"/>')
        out.append(f'  <text class="d-accent-text" x="694" y="{(y1 + y2) // 2 + 5}" text-anchor="middle">{name}</text>')
    out.append('  <text class="d-sub" x="20" y="392">Sender goes down the stack (adds headers); receiver goes up (removes them).</text>')
    out.append('</svg>')
    out.append('<figcaption>The OSI stack with what each layer calls its data, the address it uses and the device that works there. '
               'Accent boxes: the four-layer TCP/IP model (section [[n-tcpip]]). Mnemonic from layer 1 up: <b>P</b>lease <b>D</b>o <b>N</b>ot '
               '<b>T</b>hrow <b>S</b>ausage <b>P</b>izza <b>A</b>way.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


def _topo_svg():
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 230" role="img" aria-label="Four basic topologies drawn with five devices each: bus with one backbone cable and terminators, star with a central hub, ring with each device linked to two neighbours, and full mesh with ten links">']

    def node(x, y):
        return f'  <rect class="d-box" x="{x - 11:.0f}" y="{y - 9:.0f}" width="22" height="18" rx="3"/>'

    # bus
    out.append('  <text class="d-label" x="95" y="24" text-anchor="middle">Bus</text>')
    out.append('  <path class="d-line-accent" d="M20 110H170"/>')
    out.append('  <rect class="d-fill-accent" x="14" y="102" width="6" height="16"/><rect class="d-fill-accent" x="170" y="102" width="6" height="16"/>')
    for i, x in enumerate((40, 75, 110, 145, 95)):
        if i < 4:
            y = 70 if i % 2 == 0 else 150
            out.append(f'  <path class="d-line" d="M{x} 110V{y}"/>' + node(x, y))
    out.append('  <text class="d-sub" x="95" y="190" text-anchor="middle">1 backbone + n drop lines</text>')
    out.append('  <text class="d-sub" x="95" y="206" text-anchor="middle">terminator at each end</text>')
    # star
    cx, cy = 285, 110
    out.append('  <text class="d-label" x="285" y="24" text-anchor="middle">Star</text>')
    for k in range(5):
        a = -pi / 2 + k * 2 * pi / 5
        x, y = cx + 62 * cos(a), cy + 62 * sin(a)
        out.append(f'  <path class="d-line" d="M{cx} {cy}L{x:.0f} {y:.0f}"/>' + node(x, y))
    out.append(f'  <rect class="d-box" x="{cx - 20}" y="{cy - 12}" width="40" height="24" rx="4"/>')
    out.append(f'  <rect class="d-fill-accent" x="{cx - 20}" y="{cy - 12}" width="40" height="24" rx="4"/><rect class="d-box-accent" x="{cx - 20}" y="{cy - 12}" width="40" height="24" rx="4"/>')
    out.append(f'  <text class="d-sub" x="{cx}" y="{cy + 4}" text-anchor="middle">hub</text>')
    out.append('  <text class="d-sub" x="285" y="190" text-anchor="middle">n cables, hub has n ports</text>')
    out.append('  <text class="d-sub" x="285" y="206" text-anchor="middle">hub fails → all fail</text>')
    # ring
    cx = 475
    out.append('  <text class="d-label" x="475" y="24" text-anchor="middle">Ring</text>')
    out.append(f'  <circle class="d-line-accent" cx="{cx}" cy="{cy}" r="58"/>')
    for k in range(5):
        a = -pi / 2 + k * 2 * pi / 5
        out.append(node(cx + 58 * cos(a), cy + 58 * sin(a)))
    out.append('  <text class="d-sub" x="475" y="190" text-anchor="middle">n links, 2 ports per device</text>')
    out.append('  <text class="d-sub" x="475" y="206" text-anchor="middle">one break → ring down</text>')
    # mesh
    cx = 665
    out.append('  <text class="d-label" x="665" y="24" text-anchor="middle">Full mesh</text>')
    pts = [(cx + 60 * cos(-pi / 2 + k * 2 * pi / 5), cy + 60 * sin(-pi / 2 + k * 2 * pi / 5)) for k in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            out.append(f'  <path class="d-line" d="M{pts[i][0]:.0f} {pts[i][1]:.0f}L{pts[j][0]:.0f} {pts[j][1]:.0f}"/>')
    for x, y in pts:
        out.append(node(x, y))
    out.append('  <text class="d-sub" x="665" y="190" text-anchor="middle">n(n−1)/2 = 10 links for n = 5</text>')
    out.append('  <text class="d-sub" x="665" y="206" text-anchor="middle">n−1 = 4 ports per device</text>')
    out.append('</svg>')
    out.append('<figcaption>The four basic topologies with five devices each. Tree = a star of stars; hybrid = any mix.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


ENCAP_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 270" role="img" aria-label="Encapsulation: the application data gets a TCP header to become a segment, then an IP header to become a packet, then an Ethernet header and FCS trailer to become a frame, which is sent as bits">
  <text class="d-label" x="20" y="44">Application</text><text class="d-sub" x="20" y="60">message (data)</text>
  <rect class="d-box" x="430" y="30" width="210" height="34" rx="4"/><text class="d-label" x="535" y="52" text-anchor="middle">Data</text>
  <text class="d-label" x="20" y="96">Transport</text><text class="d-sub" x="20" y="112">segment</text>
  <rect class="d-fill-accent" x="370" y="82" width="60" height="34"/><rect class="d-box-accent" x="370" y="82" width="60" height="34"/>
  <text class="d-accent-text" x="400" y="104" text-anchor="middle">TCP H</text>
  <rect class="d-box" x="430" y="82" width="210" height="34"/><text class="d-label" x="535" y="104" text-anchor="middle">Data</text>
  <text class="d-label" x="20" y="148">Network</text><text class="d-sub" x="20" y="164">packet / datagram</text>
  <rect class="d-fill-accent" x="310" y="134" width="60" height="34"/><rect class="d-box-accent" x="310" y="134" width="60" height="34"/>
  <text class="d-accent-text" x="340" y="156" text-anchor="middle">IP H</text>
  <rect class="d-box" x="370" y="134" width="270" height="34"/><text class="d-sub" x="505" y="156" text-anchor="middle">TCP H + Data (payload)</text>
  <text class="d-label" x="20" y="200">Data link</text><text class="d-sub" x="20" y="216">frame</text>
  <rect class="d-fill-accent" x="250" y="186" width="60" height="34"/><rect class="d-box-accent" x="250" y="186" width="60" height="34"/>
  <text class="d-accent-text" x="280" y="208" text-anchor="middle">Eth H</text>
  <rect class="d-box" x="310" y="186" width="330" height="34"/><text class="d-sub" x="475" y="208" text-anchor="middle">IP H + TCP H + Data (payload)</text>
  <rect class="d-fill-accent" x="640" y="186" width="56" height="34"/><rect class="d-box-accent" x="640" y="186" width="56" height="34"/>
  <text class="d-accent-text" x="668" y="208" text-anchor="middle">FCS</text>
  <text class="d-label" x="20" y="252">Physical</text>
  <text class="d-mono" x="250" y="252">10110010 01101110 00101011 11010010 ...</text>
  <text class="d-sub" x="710" y="208">trailer</text>
</svg>
<figcaption>Going down, each layer treats everything it receives as its <b>payload</b> and adds its own header. Only the data link layer also adds a <b>trailer</b> (FCS, the error check). The receiver strips them off in reverse order (decapsulation).</figcaption>
</figure>
"""


SECTIONS = [

S("n-intro", "What a Network Is: Components, Characteristics and Data Flow", (
plain("A <b>computer network</b> is a set of devices (called <b>nodes</b>) joined by <b>links</b> so that they can share data and resources. A node can be a computer, phone, printer, router or switch. A link is the path between two nodes: a cable or a radio channel.",
      "<b>Data communication</b> is the exchange of data between two devices through some medium. It works only when both sides follow the same set of rules, called a <b>protocol</b>.",
      analogy="A network is like the postal system. Houses are the nodes, roads are the links, and the agreed format of an address on an envelope is the protocol. If you write the address in a format the post office does not understand, the letter never arrives.")
+ h("The five components of a data communication system (Forouzan)")
+ table(["Component", "Meaning", "Example"],
  ["<b>Message</b>", "The information to be sent", "Text, numbers, picture, sound, video"],
  ["<b>Sender</b>", "The device that sends the message", "Your laptop"],
  ["<b>Receiver</b>", "The device that receives it", "A web server"],
  ["<b>Transmission medium</b>", "The physical path the message travels on", "Twisted-pair cable, optical fibre, radio waves"],
  ["<b>Protocol</b>", "The set of rules both sides agree on", "TCP, IP, HTTP"])
+ h("Four characteristics of a good data communication system")
+ table(["Characteristic", "Meaning"],
  ["<b>Delivery</b>", "Data must reach the <b>correct</b> destination, and only the intended receiver"],
  ["<b>Accuracy</b>", "Data must arrive <b>without errors</b>; altered data that is not corrected is useless"],
  ["<b>Timeliness</b>", "Data must arrive <b>in time</b>. Late audio or video is useless; 'real-time' delivery means in the same order and without big delay"],
  ["<b>Jitter</b>", "The <b>variation</b> in packet arrival time. If video packets are sent every 30 ms but some arrive after 30 ms and others after 40 ms, the picture becomes uneven"])
+ h("Network criteria (how we judge a network)")
+ ul("<b>Performance</b>: measured by <b>throughput</b> (how much data per second) and <b>delay</b> (how long it takes). These two often pull against each other: pushing more data in can raise the delay (section [[n-perf]]).",
     "<b>Reliability</b>: how often failures happen, how long recovery takes, and how well the network survives a disaster.",
     "<b>Security</b>: protecting data from unauthorised access and damage, and having recovery plans.")
+ h("Data representation")
+ table(["Type of data", "How it is represented"],
  ["Text", "Bit patterns called codes: <b>ASCII</b> (7-bit, 128 characters), extended ASCII (8-bit), <b>Unicode</b> (32-bit space, covers all scripts including Devanagari; ASCII is its first 128 characters)"],
  ["Numbers", "Converted directly to binary"],
  ["Images", "A grid of <b>pixels</b>; each pixel is 1 bit (black/white), 8 bits (256 grey levels) or 24 bits (RGB, 8 bits each colour)"],
  ["Audio", "Continuous (analog) signal, converted to digital by sampling (section [[n-modulation]])"],
  ["Video", "A sequence of images (frames) shown quickly"])
+ h("Direction of data flow (transmission modes)")
+ table(["Mode", "Meaning", "Uses the channel", "Example"],
  ["<b>Simplex</b>", "One direction only, always", "Full capacity one way", "Keyboard → CPU, monitor, TV and radio broadcast, pager"],
  ["<b>Half-duplex</b>", "Both directions, but <b>one at a time</b>", "Each side uses full capacity in turn", "Walkie-talkie, CB radio, old hub-based Ethernet, Wi-Fi (one radio)"],
  ["<b>Full-duplex</b> (duplex)", "Both directions <b>at the same time</b>", "Capacity shared: two separate paths, or the channel split in two", "Telephone call, switched Ethernet, mobile phone call"])
+ h("Type of connection (line configuration)")
+ ul("<b>Point-to-point</b>: a dedicated link between exactly two devices. The whole capacity is reserved for them. Example: a TV remote and the TV; a leased line between two offices.",
     "<b>Multipoint</b> (multidrop): more than two devices share one link. The sharing can be <b>spatial</b> (several devices use the link at the same time) or <b>temporal</b> (they take turns, time-sharing). Example: old bus Ethernet, Wi-Fi.")
+ h("Words you will meet everywhere")
+ table(["Term", "Meaning"],
  ["<b>Host</b> / end system", "A device that runs applications: PC, server, phone. Hosts sit at the 'edge' of the network"],
  ["<b>Intermediate device</b>", "A device that only passes data on: switch, router"],
  ["<b>Link</b>", "Communication path between two adjacent nodes"],
  ["<b>Internetwork</b> (internet, small i)", "Two or more networks joined together, usually by routers"],
  ["<b>The Internet</b> (capital I)", "The worldwide public internetwork using TCP/IP"],
  ["<b>Protocol</b>", "Rules for communication: what is sent, how it is read, and when (section [[n-standards]])"],
  ["<b>Bandwidth</b>", "Capacity of a link: in Hz for a signal, in bits per second for a digital link (section [[n-perf]])"])
+ trap("Half-duplex means two-way <b>but not at the same time</b>. A <b>walkie-talkie</b> is the textbook half-duplex example and a <b>telephone</b> the full-duplex one. Television broadcast is simplex. Do not confuse 'duplex' (direction of flow) with 'point-to-point' (number of devices on the link).")
+ trap("<b>Jitter</b> is the <b>variation</b> in delay, not the delay itself. A network with a constant 200 ms delay has high delay but zero jitter.")
+ key("Five components: message, sender, receiver, medium, protocol. Four characteristics: <b>delivery, accuracy, timeliness, jitter</b>. Network criteria: performance (throughput, delay), reliability, security. "
      "Simplex = one way (keyboard, TV broadcast); half-duplex = both ways, one at a time (walkie-talkie); full-duplex = both ways together (telephone). "
      "Point-to-point = 2 devices, dedicated link; multipoint = many share one link. ASCII 7-bit (128 characters); Unicode covers all scripts. Jitter = variation in packet delay; it hurts audio and video most.", "Most likely to be asked")
)),

S("n-types", "Types of Networks: PAN to WAN; Internet, Intranet, Extranet; Client–Server vs P2P", (
plain("Networks are grouped mainly by <b>how large an area they cover</b>. A Bluetooth earphone and your phone form a tiny network; the Internet covers the whole planet. Size decides who owns the network, how fast it is and which technology it uses.",
      analogy="Think of transport: a bicycle within your house compound (PAN), the colony's internal road (LAN), the city bus network (MAN) and the national railway (WAN). Bigger area means more owners, more cost per kilometre and usually slower, costlier links.")
+ h("Networks by size")
+ table(["Type", "Full form", "Typical range", "Owner", "Technology / example"],
  ["<b>PAN</b>", "Personal Area Network", "About 10 m (one person)", "One person", "<b>Bluetooth</b> (802.15.1), Zigbee, USB; phone + smartwatch + earbuds. Wireless PAN = WPAN"],
  ["<b>LAN</b>", "Local Area Network", "A room, building or campus — up to a few km", "Privately owned", "<b>Ethernet</b> (802.3), <b>Wi-Fi</b> (802.11 = WLAN); high speed (100 Mbps–10 Gbps), low error rate"],
  ["<b>CAN</b>", "Campus Area Network", "Several buildings of one campus (1–5 km)", "One organisation", "University or factory campus; LANs joined by fibre"],
  ["<b>MAN</b>", "Metropolitan Area Network", "A city, about 5–50 km", "Company or government", "Cable TV network, city fibre ring, <b>WiMAX (802.16)</b>; old standard <b>IEEE 802.6 DQDB</b>"],
  ["<b>WAN</b>", "Wide Area Network", "Country, continent, world", "Many owners, often leased from telecom companies", "Leased lines, MPLS, satellite, the Internet (the largest WAN)"],
  ["<b>SAN</b>", "Storage Area Network", "Data centre", "One organisation", "Dedicated high-speed network linking servers to shared disks: <b>Fibre Channel</b>, iSCSI"],
  ["Others", "HAN (home), BAN (body area, medical sensors), GAN (global, e.g. satellite), VPN (virtual private network over the Internet; section [[n-tls]])", "", "", ""])
+ h("Two kinds of WAN")
+ ul("<b>Point-to-point WAN</b>: two devices joined by a long line, e.g. a leased line from a company's head office to its plant.",
     "<b>Switched WAN</b>: many endpoints joined through switches; data can take one of many paths. The telephone network and the Internet backbone are switched WANs (section [[n-switching]]).")
+ h("Internet, intranet and extranet")
+ table(["", "<b>Internet</b>", "<b>Intranet</b>", "<b>Extranet</b>"],
  ["Who can use it", "Anyone in the world", "Only the organisation's own employees", "Employees <b>plus</b> selected outsiders: partners, suppliers, dealers"],
  ["Technology", "TCP/IP, web, e-mail", "Same TCP/IP and web technology, inside the firm", "Part of the intranet opened over the Internet, usually through a <b>VPN</b> with login"],
  ["Example", "Google search", "RCF's internal HR portal", "Fertiliser dealers logging in to RCF's order-tracking portal"],
  ["Security", "Public", "Behind a firewall", "Controlled access: passwords, VPN, firewall"])
+ h("Client–server vs peer-to-peer")
+ table(["Feature", "<b>Client–server</b>", "<b>Peer-to-peer (P2P)</b>"],
  ["Roles", "Fixed: a powerful <b>server</b> serves many <b>clients</b>", "Every computer (peer) is both client and server"],
  ["Control", "Centralised: data, security and backup managed at the server", "Decentralised: each user manages their own machine"],
  ["Cost", "Higher (server hardware, software, administrator)", "Lower; no dedicated server"],
  ["Scalability", "Server can become a bottleneck; add more servers", "Grows naturally: each new peer also adds capacity"],
  ["Failure", "Server down → service down (single point of failure)", "No single point of failure"],
  ["Security", "Stronger, easier to manage", "Weaker, harder to manage"],
  ["Examples", "Web (HTTP), e-mail, banking, DNS, FTP", "BitTorrent, Skype (early), blockchain networks, Windows workgroup (up to about 10 PCs)"])
+ ul("A <b>hybrid</b> uses both: early Napster kept the file index on a central server but transferred files peer-to-peer.",
     "Application-layer details of both models are in section [[n-app]].")
+ trap("<b>The Internet is the largest WAN</b>, not a MAN. An <b>intranet</b> uses Internet technology but is <b>private</b>; an <b>extranet</b> lets <b>outside partners</b> into part of it. Bluetooth is a <b>PAN</b> technology; WiMAX is a <b>MAN</b> technology; IEEE <b>802.6</b> (DQDB) was the MAN standard.")
+ key("PAN ≈ 10 m (Bluetooth); LAN = building/campus, private, fast, low error (Ethernet 802.3, Wi-Fi 802.11); MAN = city (802.6 DQDB, WiMAX 802.16, cable TV); WAN = country/world, leased from carriers; Internet = largest WAN. "
      "SAN = storage network (Fibre Channel, iSCSI). Intranet = private, employees only; extranet = intranet + partners via VPN/login. "
      "Client–server: centralised, server = single point of failure, more secure (web, e-mail). P2P: every node both client and server, cheap, scales, less secure (BitTorrent).", "Most likely to be asked")
)),

S("n-topology", "Network Topologies and Their Numericals", (
plain("<b>Topology</b> is the <b>layout</b> of a network: how the devices are connected to each other. The <b>physical</b> topology is how the cables actually run; the <b>logical</b> topology is how data actually flows. (A Token Ring was wired as a physical star, but data went around a logical ring.)",
      analogy="Think of how houses in a colony connect to water. All houses on one main pipe is a bus; every house with its own pipe from a central tank is a star; a pipe that loops from house to house is a ring; a pipe from every house to every other house is a mesh.")
+ _topo_svg()
+ h("Comparison of the basic topologies (n devices)")
+ table(["Topology", "Links (cables)", "Ports (I/O) per device", "Advantages", "Disadvantages and how it fails"],
  ["<b>Mesh</b> (full)", "<b>n(n−1)/2</b> duplex links", "<b>n − 1</b>", "Dedicated links (no traffic sharing), very <b>robust</b> (one link down → others work), privacy and security, easy fault isolation", "<b>Most cabling and ports</b>, costly, hard to install. Used for WAN backbones and between core routers"],
  ["<b>Star</b>", "<b>n</b> (one per device to the hub)", "1 (hub needs n ports)", "Cheap, easy to install and add devices, one cable cut affects only one device, easy fault finding", "<b>Hub/switch is a single point of failure</b>: hub down → whole network down. Most common LAN layout today"],
  ["<b>Bus</b>", "1 backbone + n drop lines", "1", "Least cable, easy to install", "One break in the backbone stops the whole network; signal reflections (needs a <b>terminator</b> at each end); collisions; hard to add devices; limited length and devices"],
  ["<b>Ring</b>", "<b>n</b> (each device to two neighbours)", "2", "Easy to install, fault easy to locate, no collisions with token passing, equal access", "One break stops the ring (unless a <b>dual ring</b> like FDDI is used); data passes every device in one direction; adding a device disturbs the ring"],
  ["<b>Tree</b>", "n − 1 (it is a hierarchy with no loops)", "—", "Hierarchical, easy to expand, fault isolation by branch", "Failure of the root or a branch hub cuts off everything below it"],
  ["<b>Hybrid</b>", "Depends on mix", "—", "Flexible: best of several, e.g. star-bus, star-ring", "Complex design and management"])
+ ul("<b>Bus</b>: used by early Ethernet (<b>10Base5</b> thick coax, <b>10Base2</b> thin coax). The terminator (50 Ω for coax Ethernet) absorbs the signal so it does not bounce back.",
     "<b>Ring</b>: IEEE <b>802.5 Token Ring</b> and <b>FDDI</b> (dual counter-rotating rings; if one ring breaks, the other wraps around). Each device works as a <b>repeater</b>.",
     "<b>Star</b>: modern switched Ethernet and Wi-Fi (devices around an access point).",
     "<b>Partial mesh</b>: only important nodes are fully connected; common in WANs and the Internet backbone.",
     "<b>Tree</b> is also called <b>hierarchical</b> or <b>expanded star</b>. Total links in any tree of n nodes = n − 1.")
+ h("Formulas")
+ table(["Quantity", "Formula"],
  ["Full mesh, duplex links", "n(n − 1)/2"],
  ["Full mesh, <b>simplex</b> (one-way) links", "n(n − 1)"],
  ["Full mesh, I/O ports per device", "n − 1"],
  ["Full mesh, total ports in the network", "n(n − 1)"],
  ["Star", "n links; hub has n ports"],
  ["Ring", "n links; 2 ports per device"],
  ["Bus", "1 backbone + n drop lines (taps)"])
+ example("A company wants to join <b>8</b> computers in a fully connected mesh. "
          "Duplex links = 8 × 7 / 2 = <b>28</b>. Ports per computer = 8 − 1 = <b>7</b>. Total ports = 8 × 7 = <b>56</b>. "
          "If the same 8 were joined in a star: <b>8</b> cables and a hub with 8 ports. In a ring: <b>8</b> links. In a bus: 1 backbone + 8 drop lines.", "Numerical: mesh vs others")
+ example("A full mesh has <b>21</b> duplex links. How many devices? n(n − 1)/2 = 21 → n(n − 1) = 42 → n = <b>7</b> (7 × 6 = 42). "
          "Similarly 45 links → n = 10, and 66 links → n = 12.", "Numerical: reverse question")
+ example("Six devices are joined in a full mesh using <b>simplex</b> links (data in one direction per link). Links = n(n − 1) = 6 × 5 = <b>30</b>. (With duplex links it would be 15.)", "Numerical: simplex links")
+ h("Which failure kills what")
+ table(["Failure", "Effect"],
  ["One cable in a <b>star</b>", "Only that one device is cut off"],
  ["The central hub of a <b>star</b>", "Whole network down"],
  ["Backbone of a <b>bus</b>", "Whole network down (and reflections disturb even the pieces)"],
  ["One link of a single <b>ring</b>", "Whole ring down; a <b>dual ring</b> (FDDI) survives by wrapping"],
  ["One link of a <b>mesh</b>", "Only that pair's direct path lost; traffic can go via others"],
  ["A branch hub of a <b>tree</b>", "Every device below that hub cut off"])
+ trap("Mesh links use n(n−1)/<b>2</b> for <b>duplex</b> links; drop the /2 only when the question says <b>simplex</b>. Ports per device in a mesh are <b>n − 1</b>, not n. A star needs n cables, <b>not n − 1</b> (the hub is not one of the n devices).")
+ trap("A network can be a <b>physical star but a logical ring</b> (Token Ring with a MAU) or a <b>physical star but a logical bus</b> (Ethernet with a hub: every frame goes to every port). Read whether the question asks for physical or logical topology.")
+ key("Mesh: n(n−1)/2 links, n−1 ports each, most robust, most costly. Star: n links, hub = single point of failure, most common today. Bus: one backbone + terminators, one break kills all, least cable (10Base2/10Base5). "
      "Ring: n links, 2 ports each, one break kills ring (FDDI dual ring survives), each node acts as a repeater (802.5 Token Ring). Tree = hierarchical star, n − 1 links. Hybrid = mix. "
      "n = 8 mesh → 28 links; 21 links → 7 nodes; simplex mesh → n(n−1).", "Most likely to be asked")
)),

S("n-standards", "Protocols, Standards Bodies, RFCs and a Short History", (
plain("A <b>protocol</b> is a set of rules that controls data communication: <b>what</b> is sent, <b>how</b> it is to be read, and <b>when</b> it is sent. A <b>standard</b> is a protocol (or model) agreed by a recognised body or by wide use, so that equipment from different companies works together.",
      analogy="A protocol is like the rules of a phone conversation: you say 'Hello' first (syntax), you understand 'Hold on' means wait (semantics), and you do not both talk at once and do not talk faster than the other can listen (timing).")
+ h("Three key elements of a protocol")
+ table(["Element", "Deals with", "Example"],
  ["<b>Syntax</b>", "The <b>structure or format</b> of the data: which bits mean what and in what order", "In IPv4, the first 4 bits are the version, the next 4 the header length"],
  ["<b>Semantics</b>", "The <b>meaning</b> of each section of bits: what action to take", "Does this address mean the route or the final destination? What does flag SYN = 1 mean?"],
  ["<b>Timing</b>", "<b>When</b> data should be sent and <b>how fast</b>", "A sender at 100 Mbps and a receiver able to take only 1 Mbps: data will be lost without flow control"])
+ h("De facto and de jure standards")
+ ul("<b>De facto</b> ('by fact'): not approved by any body but adopted by wide use. Example: TCP/IP began this way; early Ethernet and Microsoft's formats.",
     "<b>De jure</b> ('by law'): formally approved by a recognised standards body. Example: the OSI model (ISO), IEEE 802.3.")
+ h("Standards bodies")
+ table(["Body", "Full form and facts", "Known for"],
  ["<b>ISO</b>", "International Organization for Standardization; founded <b>1947</b>, Geneva; members are national bodies (India: <b>BIS</b>)", "<b>OSI model</b> (ISO 7498, 1984), ISO 9001"],
  ["<b>ITU-T</b>", "International Telecommunication Union – Telecommunication Standardization Sector; formerly <b>CCITT</b> (renamed 1993); ITU founded 1865, a <b>UN agency</b>, Geneva", "<b>V-series</b> (modems, e.g. V.90), <b>X-series</b> (X.25, X.400 mail, X.500 directory, <b>X.509</b> certificates), G-series (G.711 PCM, G.992 ADSL, G.984 GPON), H.323, ISDN"],
  ["<b>IEEE</b>", "Institute of Electrical and Electronics Engineers (formed 1963); world's largest professional engineering body", "<b>IEEE 802</b> LAN/MAN standards (committee formed February 1980): 802.3 Ethernet, 802.11 Wi-Fi (section [[n-ethernet]])"],
  ["<b>IETF</b>", "Internet Engineering Task Force (1986); open volunteer working groups; publishes <b>RFCs</b>", "TCP, IP, HTTP, DNS, SMTP — almost all Internet protocols"],
  ["IAB, IRTF, ISOC", "Internet Architecture Board (oversees IETF), Internet Research Task Force (long-term research), Internet Society (<b>1992</b>, umbrella body)", ""],
  ["<b>IANA</b>", "Internet Assigned Numbers Authority (run for years by Jon Postel); now operated under <b>ICANN</b> (via PTI)", "Global pool of IP addresses, <b>port numbers</b>, protocol numbers, root zone of DNS"],
  ["<b>ICANN</b>", "Internet Corporation for Assigned Names and Numbers; <b>1998</b>, non-profit, California", "Domain names and top-level domains, accredits registrars, coordinates IP address blocks"],
  ["RIRs", "Regional Internet Registries: <b>APNIC</b> (Asia-Pacific, includes India), ARIN (North America), RIPE NCC (Europe), LACNIC, AFRINIC. In India, IRINN (run by NIXI) is the national registry", "Hand out IP address blocks and AS numbers"],
  ["<b>ANSI</b>", "American National Standards Institute (1918), US national body", "FDDI, SONET (with others), ASCII"],
  ["<b>EIA / TIA</b>", "Electronic Industries Alliance / Telecommunications Industry Association (USA)", "<b>RS-232</b> (EIA-232) serial interface, <b>TIA-568</b> cabling (Cat 5e, Cat 6, T568A/B wiring)"],
  ["<b>W3C</b>", "World Wide Web Consortium; founded <b>1994</b> by Tim Berners-Lee", "HTML, CSS, XML, web accessibility"],
  ["India", "<b>TEC</b> (Telecommunication Engineering Centre, under DoT) sets telecom standards; <b>TRAI</b> regulates telecom (1997); <b>BIS</b> is the national standards body; <b>NIXI</b> runs the .in registry and Internet exchanges", ""])
+ h("RFCs (Request for Comments)")
+ ul("Numbered documents in which Internet protocols are published. <b>RFC 1</b> was written by <b>Steve Crocker</b> on 7 April <b>1969</b>. Numbers are never reused; a changed protocol gets a new RFC that 'obsoletes' the old one.",
     "Path of a document: Internet-Draft (a working paper, expires in 6 months) → <b>Proposed Standard</b> → <b>Internet Standard</b> (the old middle step 'Draft Standard' was removed in 2011). Other RFC types: Informational, Experimental, Historic, Best Current Practice (BCP).",
     "Not every RFC is a standard; some are jokes published on 1 April (RFC 1149: IP over avian carriers, i.e. pigeons).")
+ table(["Protocol", "Classic RFC", "Current RFC (if replaced)"],
  ["IPv4", "791 (1981)", "—"], ["ICMP", "792", "—"], ["TCP", "793 (1981)", "<b>9293</b> (2022)"], ["UDP", "768 (1980)", "—"],
  ["ARP", "826", "—"], ["DNS", "1034, 1035", "—"], ["SMTP", "821", "5321"], ["Private IPv4 addresses", "<b>1918</b>", "—"],
  ["DHCP", "2131", "—"], ["HTTP/1.1", "2616", "9110–9112"], ["IPv6", "2460", "8200"], ["CIDR", "1519", "4632"], ["NAT", "1631", "3022"])
+ h("Timeline of the Internet")
+ table(["Year", "Event"],
  ["1961–64", "Leonard Kleinrock (queuing theory), Paul Baran (RAND) and Donald Davies (UK, coined '<b>packet</b>') develop packet switching"],
  ["<b>1969</b>", "<b>ARPANET</b> (US Department of Defense's ARPA) starts with <b>4 nodes</b>: UCLA, SRI, UC Santa Barbara, University of Utah. First message 'LO' (meant 'LOGIN') on 29 October 1969. Routers were called <b>IMPs</b> (Interface Message Processors)"],
  ["1971", "<b>Ray Tomlinson</b> sends the first network e-mail and picks the <b>@</b> sign"],
  ["1973", "<b>Ethernet</b> invented by <b>Robert Metcalfe</b> at Xerox PARC"],
  ["1974", "<b>Vint Cerf and Bob Kahn</b> publish the TCP design ('fathers of the Internet')"],
  ["<b>1 Jan 1983</b>", "ARPANET switches from NCP to <b>TCP/IP</b> ('flag day'); <b>DNS</b> designed by Paul Mockapetris (1983)"],
  ["1984", "OSI reference model published as ISO 7498"],
  ["1986", "NSFNET backbone (US); IETF formed"],
  ["<b>1989–91</b>", "<b>Tim Berners-Lee</b> at <b>CERN</b> proposes the <b>World Wide Web</b> (March 1989), writes the first web server, browser and HTML (1990), and makes it public (August 1991)"],
  ["1990", "ARPANET shut down"],
  ["1993", "<b>Mosaic</b>, the first popular graphical browser (Marc Andreessen, NCSA); CERN puts the Web in the public domain"],
  ["1995", "Commercial Internet; NSFNET retired"],
  ["1998", "ICANN formed; Google founded"])
+ h("India's Internet milestones")
+ table(["Year", "Event"],
  ["1976", "<b>NIC</b> (National Informatics Centre) set up; its satellite-based <b>NICNET</b> linked district headquarters from the late 1980s"],
  ["<b>1986</b>", "<b>ERNET</b> (Education and Research Network) started by the Department of Electronics with UNDP support — India's first network for academia"],
  ["<b>15 August 1995</b>", "<b>VSNL</b> (Videsh Sanchar Nigam Ltd) launches the first public Internet service in India"],
  ["1998", "Private ISPs allowed (Sify first)"],
  ["2000", "BSNL formed; IT Act 2000"],
  ["2003", "NIXI (National Internet Exchange of India) set up"],
  ["2010", "<b>NKN</b> (National Knowledge Network) approved, implemented by NIC — multi-gigabit backbone for universities and research labs"],
  ["2011 → 2015", "NOFN (National Optical Fibre Network) for gram panchayats, renamed <b>BharatNet</b>"],
  ["2022", "5G services launched (1 October 2022)"])
+ trap("<b>ARPANET</b> began in <b>1969</b>, but TCP/IP was adopted only on <b>1 January 1983</b>. The <b>Web</b> (1989–91, Berners-Lee, CERN) is not the <b>Internet</b> (1969 onwards); the Web is one application that runs on the Internet. <b>ITU-T</b> used to be called <b>CCITT</b>. IEEE 802 got its number from <b>February 1980</b>.")
+ trap("<b>IETF</b> writes Internet protocols (RFCs); <b>IANA</b> hands out numbers (IP blocks, ports, protocol numbers); <b>ICANN</b> manages domain names; <b>W3C</b> manages web standards (HTML, CSS); <b>IEEE</b> does LAN standards; <b>ISO</b> made the OSI model.")
+ key("Protocol elements: <b>syntax</b> (format), <b>semantics</b> (meaning), <b>timing</b> (when, how fast). De facto = by use; de jure = by law. ISO → OSI (1984); ITU-T (ex-CCITT, UN, Geneva) → V/X/G series, X.25, X.509; IEEE → 802; IETF → RFCs; IANA → numbers/ports; ICANN (1998) → domain names; W3C (1994) → HTML; EIA/TIA → RS-232, TIA-568 cabling. "
      "RFC 1 = 1969; TCP 793 → 9293; IP 791; UDP 768; private IPs 1918. ARPANET 1969 (4 nodes), e-mail 1971 (Tomlinson), Ethernet 1973 (Metcalfe), TCP/IP 1 Jan 1983, WWW 1989–91 (Berners-Lee, CERN), Mosaic 1993. "
      "India: ERNET 1986, VSNL public Internet <b>15 Aug 1995</b>, NKN 2010, BharatNet (ex-NOFN).", "Most likely to be asked")
)),

S("n-osi", "The OSI Reference Model in Depth", (
plain("The <b>OSI</b> (Open Systems Interconnection) model is a <b>7-layer framework</b> made by <b>ISO</b> (published 1984 as ISO 7498) to describe how any two systems can communicate. It is a <b>model</b>, not a protocol: it says <b>which job</b> each layer does, and real protocols are then placed into those layers.",
      "Each layer uses the services of the layer <b>below</b> it and gives services to the layer <b>above</b>. Each layer on one machine 'talks' to the <b>same layer</b> on the other machine (peer-to-peer process) by adding its own header.",
      analogy="Sending a letter through a company: the manager writes it (application), the secretary translates and seals it (presentation), the clerk logs it in the dispatch register (session), the dispatch section chooses courier and tracking (transport), the courier decides the city route (network), the local van moves it from hub to hub (data link), and the road carries the van (physical). Each person only deals with their counterpart at the other end.")
+ _osi_svg()
+ h("Layer by layer")
+ table(["Layer", "Main job (one line)", "Key functions", "PDU", "Protocols / standards", "Devices"],
  ["<b>7 Application</b>", "Gives network services to the <b>user</b> and applications", "Network virtual terminal, file transfer and access, mail, directory services, web", "Data (message)", "HTTP, FTP, SMTP, POP3, IMAP, DNS, DHCP, Telnet, SSH, SNMP, NFS", "Gateway, application firewall, proxy"],
  ["<b>6 Presentation</b>", "Makes data <b>understandable</b>: the 'translator'", "<b>Translation</b> (ASCII ↔ EBCDIC, byte order), <b>encryption / decryption</b>, <b>compression</b>", "Data", "JPEG, GIF, PNG, MPEG, MP3, ASCII, EBCDIC, MIME, XDR; SSL/TLS often placed here in exams", "Gateway"],
  ["<b>5 Session</b>", "Sets up, manages and ends <b>sessions</b> (dialogues)", "<b>Dialog control</b> (half or full duplex), <b>synchronisation</b> using <b>checkpoints</b> (resume a long transfer from the last checkpoint), token management", "Data", "NetBIOS, RPC, PPTP, SIP (sometimes), SQL sessions, ADSP", "Gateway"],
  ["<b>4 Transport</b>", "<b>Process-to-process</b> (end-to-end) delivery of the whole message", "<b>Port addressing</b>, <b>segmentation and reassembly</b>, connection control, <b>end-to-end flow control and error control</b>, multiplexing of many applications", "<b>Segment</b> (TCP), <b>user datagram</b> (UDP)", "TCP, UDP, SCTP", "Gateway, L4 firewall, load balancer"],
  ["<b>3 Network</b>", "<b>Source-to-destination</b> (host-to-host) delivery of packets across many networks", "<b>Logical (IP) addressing</b>, <b>routing</b>, forwarding, <b>fragmentation</b>, congestion control", "<b>Packet</b> (datagram)", "IPv4, IPv6, ICMP, IGMP, IPsec, ARP (often), routing protocols OSPF / RIP / BGP (by function)", "<b>Router</b>, layer-3 switch"],
  ["<b>2 Data link</b>", "<b>Node-to-node</b> (hop-to-hop) delivery of frames on one link", "<b>Framing</b>, <b>physical (MAC) addressing</b>, flow control and error control on the link (CRC), <b>access control</b> (who uses a shared medium)", "<b>Frame</b>", "Ethernet (802.3), Wi-Fi (802.11), PPP, HDLC, Frame Relay, ATM, token ring, STP, VLAN (802.1Q)", "<b>Switch, bridge</b>, NIC, access point"],
  ["<b>1 Physical</b>", "Moves raw <b>bits</b> over the medium", "Physical characteristics of interfaces and media, <b>representation of bits</b> (line coding), <b>data rate</b>, <b>bit synchronisation</b>, line configuration, <b>physical topology</b>, transmission mode (simplex/duplex)", "<b>Bits</b> (symbols)", "RS-232, V.35, DSL, 10Base-T, SONET, Bluetooth radio, USB physical, RJ-45", "<b>Hub, repeater</b>, modem, cables, connectors"])
+ h("Which layer is responsible for …? (the most-asked question type)")
+ table(["Job", "Layer"],
  ["Bit synchronisation, line coding, voltage levels, connectors, transmission mode, physical topology", "Physical (1)"],
  ["Framing, MAC address, <b>hop-to-hop</b> (node-to-node) delivery, error detection by CRC, medium access (CSMA/CD)", "Data link (2)"],
  ["Logical addressing (IP), <b>routing</b>, <b>host-to-host</b> / source-to-destination delivery, fragmentation", "Network (3)"],
  ["Port addressing, <b>process-to-process</b> / <b>end-to-end</b> delivery, segmentation, end-to-end reliability, retransmission", "Transport (4)"],
  ["Dialog control, synchronisation points (checkpoints), session establishment", "Session (5)"],
  ["Translation, encryption, compression, data format and syntax", "Presentation (6)"],
  ["User interface, services like e-mail, file transfer, directory", "Application (7)"])
+ h("Three groups of layers")
+ ul("<b>Network support layers</b> (1, 2, 3): move data from one device to another — the electrical specs, connections, addressing, timing.",
     "<b>User support layers</b> (5, 6, 7): let unrelated software systems work together.",
     "<b>Transport (4)</b> links the two groups and makes sure what the lower layers sent is what the upper layers can use.",
     "Layers 1–3 are present in every router along the path (they are <b>hop-by-hop</b>); layers 4–7 exist only in the two end hosts (<b>end-to-end</b>).")
+ h("Mnemonics")
+ table(["Direction", "Mnemonic", "Layers"],
  ["Layer 1 → 7 (bottom up)", "<b>P</b>lease <b>D</b>o <b>N</b>ot <b>T</b>hrow <b>S</b>ausage <b>P</b>izza <b>A</b>way", "Physical, Data link, Network, Transport, Session, Presentation, Application"],
  ["Layer 7 → 1 (top down)", "<b>A</b>ll <b>P</b>eople <b>S</b>eem <b>T</b>o <b>N</b>eed <b>D</b>ata <b>P</b>rocessing", "Application, Presentation, Session, Transport, Network, Data link, Physical"])
+ h("Interfaces, services and peer protocols")
+ ul("<b>Interface</b>: the boundary between two adjacent layers on the same machine. The point where a service is offered is a <b>SAP</b> (Service Access Point); a port number is a transport-layer SAP.",
     "<b>Peer-to-peer process</b>: layer n on one machine talks to layer n on the other using a <b>layer-n protocol</b>; only the physical layers are directly connected.",
     "Data handed down is called <b>SDU</b> (service data unit); the layer adds its header (protocol control information) to make its <b>PDU</b> (protocol data unit). The PDU of layer n becomes the SDU of layer n − 1 (section [[n-encap]]).",
     "Four service primitives: <b>request</b>, <b>indication</b>, <b>response</b>, <b>confirm</b>.")
+ h("Error and flow control at two layers")
+ ul("Data link layer: error and flow control on <b>each link</b> (hop-to-hop).",
     "Transport layer: error and flow control <b>end-to-end</b> (whole path). Why both? A router can drop or damage data <b>inside</b> itself, which no link check can see.")
+ h("Why OSI did not win")
+ ul("Bad timing: TCP/IP was already in wide use (1983) before OSI protocols were ready.",
     "Complex, and some layers (session, presentation) are almost empty while data link and network are overloaded.",
     "Early OSI implementations were slow and buggy. Today OSI is used as a <b>teaching and reference model</b>; real networks run TCP/IP.")
+ trap("<b>Encryption, compression and translation</b> → <b>presentation</b> layer, not application. <b>Dialog control and checkpoints</b> → <b>session</b>. <b>Routing</b> → <b>network</b>. <b>Framing and MAC</b> → <b>data link</b>. <b>Port numbers, segmentation, end-to-end</b> → <b>transport</b>. <b>Node-to-node</b> = data link, <b>host-to-host</b> = network, <b>process-to-process</b> = transport.")
+ trap("A <b>hub</b> and a <b>repeater</b> are layer 1; a <b>switch</b> and a <b>bridge</b> are layer 2; a <b>router</b> is layer 3; a <b>gateway</b> can work at all layers (usually said to be layer 4–7 or 'all seven'). A NIC works at layers 1 and 2 (the usual answer is 2, since it holds the MAC address). Full device table: section [[n-devices]].")
+ trap("Fragmentation happens at the <b>network</b> layer (IP); segmentation happens at the <b>transport</b> layer (TCP). The 'translator' of the OSI model is the presentation layer; the 'traffic cop' is often said to be the data link (medium access) or transport (flow control) — avoid that phrase and match the function instead.")
+ key("OSI by ISO, 7 layers, published 1984 (ISO 7498); a reference model, not a protocol. PDUs: application/presentation/session = data; transport = <b>segment</b>; network = <b>packet</b>; data link = <b>frame</b>; physical = <b>bits</b>. "
      "Addresses: MAC (L2, 48-bit), IP (L3), port (L4). Physical: bits, line coding, hub/repeater. Data link: framing, MAC, hop-to-hop error/flow control, switch/bridge. Network: routing, IP, fragmentation, host-to-host, router. "
      "Transport: process-to-process, ports, segmentation, end-to-end reliability. Session: dialog control, <b>checkpoints</b>. Presentation: <b>translation, encryption, compression</b> (JPEG, MPEG, ASCII). Application: user services. "
      "Layers 1–3 = network support (in every router); 5–7 = user support; 4 = link between them. Mnemonics: 'Please Do Not Throw Sausage Pizza Away' (1→7), 'All People Seem To Need Data Processing' (7→1).", "Most likely to be asked")
)),

S("n-tcpip", "The TCP/IP Model, OSI vs TCP/IP, and the Protocol-to-Layer Master Table", (
plain("The <b>TCP/IP model</b> (also called the <b>Internet model</b> or <b>DoD model</b>, after the US Department of Defense that funded it) is the model the real Internet uses. Its protocols came <b>first</b>; the model was written afterwards to describe them. It has <b>4 layers</b> in the original form (RFC 1122). Many textbooks (Forouzan, Kurose) teach a <b>5-layer</b> version that splits the bottom layer into data link and physical.",
      analogy="OSI is like a detailed government building code written before anyone built houses; TCP/IP is a house that was already built and lived in, and then someone wrote down how it was made. The house is what people actually use.")
+ h("The layers")
+ table(["TCP/IP 4-layer (RFC 1122)", "5-layer (Forouzan / Kurose)", "Matching OSI layers", "Main protocols"],
  ["<b>Application</b>", "Application", "7 + 6 + 5", "HTTP, HTTPS, FTP, SMTP, POP3, IMAP, DNS, DHCP, SNMP, Telnet, SSH, TFTP"],
  ["<b>Transport</b> (host-to-host)", "Transport", "4", "TCP, UDP, SCTP"],
  ["<b>Internet</b>", "Network", "3", "IP (v4, v6), ICMP, IGMP, ARP, IPsec"],
  ["<b>Network access</b> (link / host-to-network)", "Data link + Physical", "2 + 1", "Ethernet, Wi-Fi, PPP, ARP (some books), DSL, cables"])
+ ul("TCP/IP does <b>not</b> have separate session and presentation layers. Their jobs (encryption, compression, sessions) are done by the <b>application</b> itself when it needs them (for example, TLS inside HTTPS).",
     "The bottom layer is not really defined by TCP/IP: IP can run on top of <b>any</b> link technology (Ethernet, Wi-Fi, 4G, satellite). This is why the Internet grew so fast.",
     "Older books (Tanenbaum) call the bottom layer 'host-to-network'. Cisco uses 'network access'. Some books (e.g. Comer) list 5 layers as application, transport, internet, network interface, physical.")
+ h("OSI vs TCP/IP")
+ table(["Point", "OSI", "TCP/IP"],
  ["Developed by", "ISO (published 1984)", "US DoD / ARPA (1970s); adopted 1 January 1983"],
  ["Layers", "7", "4 (or 5 in teaching)"],
  ["Model vs protocols", "<b>Model came first</b>, protocols later (generic, protocol-independent)", "<b>Protocols came first</b>, model describes them"],
  ["Service, interface, protocol", "Clearly separated (a strong point of OSI)", "Not clearly separated"],
  ["Network layer", "Connection-oriented <b>and</b> connectionless", "<b>Connectionless only</b> (IP)"],
  ["Transport layer", "<b>Connection-oriented only</b>", "<b>Both</b>: TCP (connection-oriented) and UDP (connectionless)"],
  ["Session / presentation", "Separate layers", "Merged into application"],
  ["Use today", "Reference and teaching", "The real Internet"],
  ["Approach", "Vertical, strict layering", "Horizontal, looser layering (an application may skip layers, e.g. use IP directly)"])
+ trap("Connection modes are the classic Tanenbaum trap: <b>OSI network layer</b> supports both, <b>OSI transport</b> only connection-oriented. <b>TCP/IP network layer</b> (IP) is connectionless only, <b>TCP/IP transport</b> supports both. The two models are exact mirrors on this point.")
+ h("Protocol-to-layer master table")
+ table(["Protocol", "Layer (as exams expect)", "Runs over / notes"],
  ["HTTP, HTTPS, FTP, TFTP, SMTP, POP3, IMAP, Telnet, SSH, SNMP, NTP, LDAP, SIP", "Application", "TCP or UDP; ports in section [[n-ports]]"],
  ["<b>DNS</b>", "Application", "UDP 53 (TCP 53 for zone transfers, large replies)"],
  ["<b>DHCP</b>, BOOTP", "Application", "UDP 67 (server) / 68 (client)"],
  ["<b>RIP</b>", "Application by carrier (UDP 520); does a network-layer job (routing)", "Usually answered 'network layer' if asked by function, 'application' if asked by carrier"],
  ["<b>BGP</b>", "Application by carrier (<b>TCP 179</b>); routing job", "Same remark as RIP"],
  ["<b>OSPF</b>", "Network (runs directly over IP, <b>protocol number 89</b>)", "No TCP or UDP"],
  ["EIGRP", "Network (IP protocol 88)", "Cisco"],
  ["MIME", "Presentation (OSI) / application", "Extends e-mail to non-ASCII content"],
  ["JPEG, GIF, MPEG, MP3, ASCII, EBCDIC", "Presentation", "Formats and encodings"],
  ["<b>SSL / TLS</b>", "Between transport and application; OSI exams usually say <b>presentation</b> (some say session or transport)", "Runs over TCP"],
  ["NetBIOS, RPC, PPTP", "Session", "PPTP is also listed under data link (it carries PPP frames)"],
  ["<b>TCP, UDP, SCTP</b>", "Transport", "IP protocol numbers 6, 17, 132"],
  ["QUIC", "Transport (built in user space)", "Runs over UDP 443; HTTP/3"],
  ["<b>IP, ICMP, IGMP, IPsec</b>", "Network", "ICMP = protocol 1, IGMP = protocol 2 (carried inside IP but still a network-layer protocol)"],
  ["<b>ARP</b>, RARP", "Network (Forouzan) — sits on the L2/L3 boundary; some books say data link", "Carried directly in an Ethernet frame (EtherType 0x0806)"],
  ["NAT", "Network", "Rewrites IP addresses (and ports for PAT)"],
  ["MPLS", "'Layer 2.5'", "Label between L2 and L3 headers"],
  ["<b>Ethernet</b>, Wi-Fi (802.11), <b>PPP</b>, HDLC, SLIP, Frame Relay, ATM, Token Ring, FDDI", "Data link", "PPP/HDLC on serial links"],
  ["STP (802.1D), VLAN tagging (802.1Q), LLC (802.2), CSMA/CD, CSMA/CA", "Data link", ""],
  ["L2TP", "Data link (tunnels L2 frames); runs over UDP 1701", ""],
  ["<b>RS-232</b>, V.35, DSL, ISDN physical, SONET/SDH, 10Base-T, Bluetooth radio, USB, IEEE 1394", "Physical", "SONET is sometimes placed at L1/L2"])
+ trap("<b>ICMP</b> and <b>IGMP</b> are carried inside IP packets, yet they are <b>network-layer</b> protocols, not transport. <b>OSPF</b> runs directly over IP (protocol <b>89</b>), not over TCP or UDP. <b>RIP uses UDP 520</b> and <b>BGP uses TCP 179</b>. <b>DHCP</b> and <b>DNS</b> are application-layer protocols.")
+ key("TCP/IP = Internet = DoD model; RFC 1122 layers: <b>Application, Transport, Internet, Network access (Link)</b>; 5-layer teaching version splits link into data link + physical. Protocols came first, model later (OSI is the reverse). "
      "OSI network: both connection modes, OSI transport: connection-oriented only; TCP/IP network (IP): connectionless only, TCP/IP transport: both (TCP and UDP). TCP/IP has no session/presentation layers. "
      "OSPF over IP (89), RIP over UDP 520, BGP over TCP 179, DHCP UDP 67/68, DNS UDP/TCP 53. ICMP (1), IGMP (2) = network layer. ARP = network (Forouzan) / L2–L3 boundary. TLS ≈ presentation in OSI questions. MPLS = layer 2.5.", "Most likely to be asked")
)),

S("n-encap", "Encapsulation, Headers, PDUs and the Four Levels of Address", (
plain("<b>Encapsulation</b> means wrapping. When data goes <b>down</b> the stack at the sender, each layer adds its own <b>header</b> (control information) in front of what it received. The data link layer also adds a <b>trailer</b> at the end. At the receiver, each layer removes its own header and passes the rest <b>up</b>: this is <b>decapsulation</b>.",
      "A layer never reads or changes the headers of the layers above it. For the network layer, the TCP header plus the user's data is simply its <b>payload</b>.",
      analogy="Putting a letter in an envelope, then putting that envelope in a courier pouch, then the pouch in a truck container. Each handler only reads the label on their own wrapping. At the other end, the wrappings come off in reverse order.")
+ ENCAP_SVG
+ h("Names of the data unit at each layer")
+ table(["Layer", "PDU name", "What is added", "Typical size of what is added"],
  ["Application", "Message / data", "Application header (e.g. HTTP headers)", "Varies"],
  ["Transport", "<b>Segment</b> (TCP) / <b>user datagram</b> (UDP)", "TCP or UDP header (source and destination <b>ports</b>)", "TCP 20–60 bytes; UDP 8 bytes"],
  ["Network", "<b>Packet</b> / datagram", "IP header (source and destination <b>IP</b> addresses)", "IPv4 20–60 bytes; IPv6 40 bytes (fixed base)"],
  ["Data link", "<b>Frame</b>", "Header (source and destination <b>MAC</b>) <b>and trailer</b> (FCS / CRC)", "Ethernet: 14-byte header + 4-byte FCS = <b>18 bytes</b> (802.1Q tag adds 4)"],
  ["Physical", "<b>Bits</b>", "Nothing logical; Ethernet adds a preamble + SFD (8 bytes) and leaves an inter-frame gap (12 byte-times) on the wire", "—"])
+ h("The four levels of address (Forouzan)")
+ table(["Address", "Layer", "Size", "Example", "Changes on the way?"],
  ["<b>Physical</b> (link / MAC)", "Data link", "<b>48 bits</b> (6 bytes), written as 12 hex digits", "07:01:02:01:2C:4B", "<b>Yes — at every hop.</b> Each link uses the MAC addresses of its own two ends"],
  ["<b>Logical</b> (IP)", "Network", "IPv4 <b>32 bits</b>; IPv6 <b>128 bits</b>", "192.168.1.10", "<b>No</b> — same from source to destination (unless NAT rewrites it)"],
  ["<b>Port</b>", "Transport", "<b>16 bits</b> (0 to 65,535)", "80 for a web server", "No"],
  ["<b>Specific</b>", "Application", "Varies", "e-mail address, URL (www.rcfltd.com)", "No; turned into an IP address by DNS (section [[n-dns]])"])
+ example("A PC (IP A, MAC a) sends a packet to a server (IP D, MAC d) through one router R (MAC r1 on the PC side, r2 on the server side). "
          "<b>Link 1 (PC → R)</b>: frame source MAC a, destination MAC <b>r1</b>; IP source A, destination <b>D</b>. "
          "<b>Link 2 (R → server)</b>: frame source MAC <b>r2</b>, destination MAC <b>d</b>; IP still A → D. "
          "So the MAC pair changed, the IP pair did not, and the port numbers did not.", "Worked example: which address changes")
+ h("Header overhead numericals")
+ p("Useful data out of everything sent is called <b>efficiency</b> (or useful fraction). Overhead = 1 − efficiency.")
+ example("An application sends <b>100 bytes</b> of data using TCP (20-byte header), IPv4 (20-byte header) and Ethernet (18 bytes of header + trailer). "
          "Frame size = 100 + 20 + 20 + 18 = <b>158 bytes</b>. Efficiency = 100 / 158 = <b>63.3%</b>. So more than a third of the bandwidth carries headers.", "Numerical: small message")
+ example("A full-size Ethernet frame carries <b>1460 bytes</b> of TCP data. "
          "Frame = 1460 + 20 (TCP) + 20 (IP) + 14 (Ethernet header) + 4 (FCS) = <b>1518 bytes</b>. "
          "On the wire add 8 (preamble + SFD) + 12 (inter-frame gap) = <b>1538 byte-times</b>. "
          "Efficiency = 1460 / 1538 = <b>94.9%</b>. (1460 is the usual TCP MSS on Ethernet: 1500 MTU − 40.)", "Numerical: full frame")
+ example("A system has an <b>n-layer</b> stack. Applications create messages of <b>M bytes</b> and each layer adds an <b>h-byte</b> header. Fraction of bandwidth used by headers = <b>hn / (M + hn)</b>. "
          "With M = 1000, h = 20, n = 5: headers = 100 bytes; fraction = 100 / 1100 = <b>9.09%</b>.", "Numerical: Tanenbaum's formula")
+ example("An application sends <b>1 byte</b> over TCP/IP on Ethernet. IP payload = 1 + 20 (TCP) = 21; Ethernet payload = 21 + 20 (IP) = <b>41 bytes</b>. Ethernet's minimum payload is <b>46 bytes</b>, so <b>5 bytes of padding</b> are added; the frame is the minimum 64 bytes (section [[n-ethernet]]).", "Numerical: padding")
+ trap("Only the <b>data link</b> layer adds a <b>trailer</b> (the FCS/CRC). The <b>MAC</b> addresses change at every router; the <b>IP</b> addresses stay the same end to end (NAT is the exception). The PDU at transport is a <b>segment</b>, at network a <b>packet</b>, at data link a <b>frame</b>.")
+ key("Encapsulation = each layer adds a header going down; decapsulation = removed going up. Data link adds header <b>and trailer</b>. PDUs: message → segment/user datagram → packet → frame → bits. "
      "Header sizes: UDP 8, TCP 20–60, IPv4 20–60, IPv6 40, Ethernet 14 + 4 FCS (= 18), preamble 8, IFG 12. Addresses: physical/MAC 48 bits (L2, changes every hop), logical/IP 32 or 128 bits (L3, constant), port 16 bits (L4), specific (URL, e-mail). "
      "Header fraction = hn/(M + hn). 1460-byte TCP payload in Ethernet → 1518-byte frame, ≈95% efficient.", "Most likely to be asked")
)),

S("n-perf", "Performance: Bandwidth, Throughput, Latency, RTT, Bandwidth–Delay Product, Jitter", (
plain("Performance is measured with a few simple quantities. <b>Bandwidth</b> is the maximum the link can carry. <b>Throughput</b> is what you actually get. <b>Latency</b> (delay) is how long one bit or one message takes to get from sender to receiver. <b>Jitter</b> is how much that delay keeps changing.",
      analogy="A highway: bandwidth is the number of lanes and speed limit (how many cars per hour it could carry), throughput is how many cars actually pass per hour today, latency is how long one car takes from Pune to Mumbai, and jitter is how much that trip time varies from car to car.")
+ h("Bandwidth: two meanings")
+ ul("<b>In hertz (Hz)</b>: the range of frequencies a signal contains or a channel can pass. A telephone line passes about 300–3300 Hz, a bandwidth of 3000 Hz (section [[n-signals]]).",
     "<b>In bits per second (bps)</b>: the maximum data rate of a link, e.g. a '100 Mbps Ethernet'. The two are linked by Nyquist and Shannon (section [[n-capacity]]).",
     "In networking, k, M, G for <b>rates</b> are powers of 10 (1 Mbps = 10<sup>6</sup> bps). File sizes are sometimes powers of 2 (1 KB = 1024 bytes). Check which the question uses.")
+ h("Throughput")
+ p("<b>Throughput</b> = actual data delivered per second. It is always ≤ bandwidth. On a path of several links, end-to-end throughput = the rate of the <b>slowest (bottleneck) link</b>.")
+ example("A network with bandwidth 10 Mbps passes an average of 12,000 frames per minute, each carrying 10,000 bits. "
          "Throughput = 12,000 × 10,000 / 60 = <b>2 Mbps</b>, only one-fifth of the bandwidth.", "Numerical: throughput (Forouzan)")
+ example("A server sends a 32 Mbit file to a client. Server's access link R<sub>s</sub> = 2 Mbps, client's access link R<sub>c</sub> = 1 Mbps, the core is very fast. "
          "Throughput = min(2, 1) = 1 Mbps; time ≈ 32 × 10<sup>6</sup> / 10<sup>6</sup> = <b>32 s</b>.", "Numerical: bottleneck (Kurose)")
+ h("Latency: the four delays")
+ table(["Delay", "What it is", "Formula", "Depends on"],
  ["<b>Transmission delay</b> (T<sub>t</sub>)", "Time to <b>push all the bits</b> of a packet onto the link", "<b>L / R</b> (packet length ÷ bandwidth)", "Packet size and link rate; not distance"],
  ["<b>Propagation delay</b> (T<sub>p</sub>)", "Time for <b>one bit to travel</b> from one end of the link to the other", "<b>d / s</b> (distance ÷ propagation speed)", "Distance and medium; not packet size. s ≈ 3 × 10<sup>8</sup> m/s in air/vacuum, ≈ <b>2 × 10<sup>8</sup> m/s</b> in copper and fibre"],
  ["<b>Queuing delay</b>", "Time waiting in a router's buffer before being sent", "Varies with traffic", "Congestion"],
  ["<b>Processing delay</b>", "Time for a router to read the header, check errors and find the output port", "Usually microseconds", "Router speed"])
+ p("<b>Latency</b> = propagation time + transmission time + queuing time + processing delay.")
+ example("Send a 1500-byte frame over a 2000 km link at 10 Mbps, with s = 2 × 10<sup>8</sup> m/s. "
          "T<sub>t</sub> = 1500 × 8 / 10<sup>7</sup> = <b>1.2 ms</b>. T<sub>p</sub> = 2 × 10<sup>6</sup> / (2 × 10<sup>8</sup>) = <b>10 ms</b>. "
          "Total (no queuing or processing) = <b>11.2 ms</b>. Here propagation dominates.", "Numerical: basic latency")
+ example("A 2.5 KB (2500-byte) e-mail goes over a 1 Gbps link 12,000 km long, s = 2.4 × 10<sup>8</sup> m/s. "
          "T<sub>p</sub> = 12 × 10<sup>6</sup> / 2.4 × 10<sup>8</sup> = <b>50 ms</b>. T<sub>t</sub> = 20,000 / 10<sup>9</sup> = <b>0.020 ms</b>. "
          "Propagation dominates: for a short message on a fast link, the distance matters, not the bandwidth. "
          "For a 5 MB video on the same link, T<sub>t</sub> = 40 × 10<sup>6</sup> / 10<sup>9</sup> = <b>40 ms</b>, comparable to propagation.", "Numerical: which delay dominates (Forouzan)")
+ h("Round-trip time (RTT)")
+ ul("<b>RTT</b> = time for a small packet to go to the other end and the reply to come back. For a tiny packet with no queuing, RTT ≈ <b>2 × propagation delay</b>.",
     "Example: one-way propagation 10 ms → RTT = 20 ms. In general RTT = 2 T<sub>p</sub> (+ transmission of the packet and the reply, + queuing and processing).",
     "The ratio <b>a = T<sub>p</sub> / T<sub>t</sub></b> decides the efficiency of stop-and-wait (1/(1 + 2a)) and CSMA/CD (sections [[n-flow]], [[n-mac-num]]).")
+ h("Bandwidth–delay product (BDP)")
+ plain("<b>BDP = bandwidth × delay</b> (usually one-way propagation delay). It is the number of bits that can be 'in flight' on the link at once — the volume of the pipe. If the sender wants to keep the pipe full until the first acknowledgement returns, it must send <b>2 × BDP</b> bits (bandwidth × RTT) before waiting.",
        analogy="The link is a pipe: bandwidth is its cross-section, the delay is its length, and the BDP is how much water it holds.")
+ example("Link of 100 Mbps with one-way delay 5 ms. BDP = 10<sup>8</sup> × 5 × 10<sup>−3</sup> = <b>500,000 bits</b> (= 62,500 bytes). "
          "To keep it full while waiting for an ACK, the window must be about 2 × BDP = 1,000,000 bits (bandwidth × RTT). This is why TCP needs window scaling on fast long links (section [[n-tcp]]).", "Numerical: BDP")
+ h("Length of a bit")
+ p("Bit length (width of one bit on the wire) = propagation speed × bit duration = <b>s / R</b>.")
+ example("At 10 Mbps in copper (s = 2 × 10<sup>8</sup> m/s): bit length = 2 × 10<sup>8</sup> / 10<sup>7</sup> = <b>20 m</b>. At 1 Gbps: <b>0.2 m</b>. "
          "A 1 km link at 1 Gbps holds 1000 / 0.2 = <b>5000 bits</b> at once (same as BDP = 10<sup>9</sup> × 5 μs).", "Numerical: bit length")
+ h("Queuing and traffic intensity")
+ ul("If packets of L bits arrive at average rate a packets/s on a link of R bps, <b>traffic intensity = La / R</b>.",
     "La/R close to 0: little queuing. Close to 1: queuing delay grows very large. <b>Greater than 1</b>: the queue grows without limit (packets are dropped). Design rule: never let La/R exceed 1.",
     "Example: 500 packets/s of 1500 bytes on 10 Mbps → La/R = 500 × 12,000 / 10<sup>7</sup> = <b>0.6</b>.")
+ h("Jitter")
+ p("<b>Jitter</b> is variation in the delay of packets of the same stream. It matters for real-time audio and video; receivers use a <b>playout (jitter) buffer</b> to smooth it. Measured as the variation of delay, e.g. packets arriving 20 ms, 35 ms, 22 ms after being sent have jitter of up to 15 ms.")
+ trap("<b>Transmission delay depends on packet size and bandwidth, not distance.</b> <b>Propagation delay depends on distance and medium, not packet size or bandwidth.</b> Doubling the bandwidth halves T<sub>t</sub> but leaves T<sub>p</sub> unchanged. Throughput can never exceed bandwidth.")
+ key("T<sub>t</sub> = L/R; T<sub>p</sub> = d/s (s ≈ 2 × 10<sup>8</sup> m/s in cable/fibre, 3 × 10<sup>8</sup> in air); latency = T<sub>p</sub> + T<sub>t</sub> + queuing + processing; RTT ≈ 2T<sub>p</sub>. "
      "Throughput ≤ bandwidth; end-to-end throughput = bottleneck link. BDP = bandwidth × delay = bits in flight; window to fill the pipe = bandwidth × RTT. Bit length = s/R (20 m at 10 Mbps). "
      "Traffic intensity La/R must stay below 1. Jitter = variation in delay; fixed with a playout buffer. a = T<sub>p</sub>/T<sub>t</sub>.", "Most likely to be asked")
)),

S("n-delay", "Delay Numericals in Depth: Store-and-Forward, Packet vs Message Switching, Pipelining", (
plain("Routers and switches are <b>store-and-forward</b> devices: a router must receive the <b>whole</b> packet before it starts sending it on the next link. So every link adds one full transmission time. Splitting a big message into small packets lets the links work <b>at the same time</b> on different packets (pipelining), which cuts the total time a lot.",
      analogy="Moving 10 boxes up a 3-floor building with one person per staircase. If each person must wait for all 10 boxes before starting (message switching), the total is 3 × 10 trips. If each passes on a box as soon as it arrives (packet switching), the staircases work together and the total is only 10 + 2 trips.")
+ h("Formulas (no queuing, no processing, all links the same rate R)")
+ table(["Case", "Total time"],
  ["One packet of L bits over <b>k links</b> (k − 1 routers), store-and-forward", "k × (L/R) + k × T<sub>p</sub>"],
  ["One packet, k links, routers with cut-through (start forwarding at once)", "L/R + k × T<sub>p</sub>"],
  ["<b>n packets</b> of L bits each over k links (pipelined)", "<b>(n + k − 1) × (L/R) + k × T<sub>p</sub></b>"],
  ["Whole message of M bits sent as one (message switching), k links", "k × (M/R) + k × T<sub>p</sub>"],
  ["Circuit switching", "setup time + M/R + T<sub>p</sub> (end to end; no per-hop store-and-forward)"],
  ["Links with different rates R<sub>1</sub>, R<sub>2</sub>, … (one packet)", "Σ (L/R<sub>i</sub>) + Σ T<sub>p,i</sub>"])
+ note("Why n + k − 1? The first packet needs k transmission slots to reach the destination. After that, one more packet arrives every slot, so the remaining n − 1 packets need n − 1 more slots.")
+ example("A source S sends a file of <b>10<sup>6</sup> bits</b> to D over three links (S–R1, R1–R2, R2–D), each 100 km long, 1 Mbps, signal speed 10<sup>8</sup> m/s. The file is split into <b>1000 packets of 1000 bits</b>. Ignore headers, queuing and processing. "
          "<br>Per-packet transmission = 1000 / 10<sup>6</sup> = 1 ms. Propagation per link = 10<sup>5</sup> / 10<sup>8</sup> = 1 ms. "
          "<br>Total = (1000 + 3 − 1) × 1 ms + 3 × 1 ms = 1002 + 3 = <b>1005 ms</b>. "
          "<br>If the file were sent as one message: 3 × 1000 ms + 3 ms = <b>3003 ms</b>. Packetising made it about 3 times faster.", "Numerical: GATE 2014 type")
+ example("A message of <b>8 × 10<sup>6</sup> bits</b> crosses 3 links of <b>2 Mbps</b> (ignore propagation). "
          "<b>Message switching</b>: each link takes 8 × 10<sup>6</sup> / 2 × 10<sup>6</sup> = 4 s → total 3 × 4 = <b>12 s</b>. "
          "<b>Packet switching</b> with 800 packets of 10,000 bits: each packet takes 10,000 / 2 × 10<sup>6</sup> = 5 ms → (800 + 3 − 1) × 5 ms = 802 × 5 ms = <b>4.01 s</b>.", "Numerical: message vs packet switching (Kurose style)")
+ h("When headers are added to each packet")
+ example("A 10,000-byte message crosses <b>3 links of 1 Mbps</b>. Each packet has 1000 bytes of data + a <b>50-byte header</b>, so there are 10 packets of 1050 bytes. "
          "Per packet = 1050 × 8 / 10<sup>6</sup> = 8.4 ms. Total = (10 + 3 − 1) × 8.4 = <b>100.8 ms</b>. "
          "As one message with one 50-byte header: 10,050 × 8 / 10<sup>6</sup> = 80.4 ms per link × 3 = <b>241.2 ms</b>. Even with ten times the header bytes, packets win.", "Numerical: with headers")
+ h("Best packet size (the trade-off)")
+ plain("Small packets pipeline better, but each carries a header, so there are more header bits in total. For a message of X bits, p data bits and h header bits per packet, k links of b bps: total time T = (X/p + k − 1) × (p + h)/b. "
        "It is smallest at <b>p = √(hX / (k − 1))</b>.")
+ example("X = 8000 bits, h = 40 bits, k = 3 links, b = 1 bps (time units). p<sub>best</sub> = √(40 × 8000 / 2) = √160,000 = <b>400 bits</b>. "
          "T(400) = (20 + 2) × 440 = <b>9680</b> units. Check neighbours: T(200) = (40 + 2) × 240 = 10,080; T(800) = (10 + 2) × 840 = 10,080. Both are larger, so 400 is best.", "Numerical: optimal packet size")
+ h("End-to-end delay over N links with all four delays")
+ p("Kurose: d<sub>end-end</sub> = N × (d<sub>proc</sub> + d<sub>trans</sub> + d<sub>prop</sub>) for N links (N − 1 routers) with no queuing.")
+ example("1500-byte packet, 3 links of 10 Mbps, propagation 1 ms per link, processing ignored. Per link = 1.2 ms + 1 ms = 2.2 ms. Total = 3 × 2.2 = <b>6.6 ms</b>.", "Numerical: one packet, three hops")
+ h("Transmission vs propagation: which is bigger?")
+ example("1000-byte packet, 1 Gbps link, 1 km of cable. T<sub>t</sub> = 8000 / 10<sup>9</sup> = <b>8 μs</b>; T<sub>p</sub> = 1000 / 2 × 10<sup>8</sup> = <b>5 μs</b>. So a = T<sub>p</sub>/T<sub>t</sub> = 0.625. On a LAN, T<sub>t</sub> usually dominates; on a satellite link, T<sub>p</sub> dominates (a ≫ 1).", "Numerical: comparing delays")
+ h("File transfer time and utilisation")
+ example("Download a <b>5 MB</b> file over <b>2 Mbps</b>. Taking 1 MB = 10<sup>6</sup> bytes: 40 × 10<sup>6</sup> / 2 × 10<sup>6</sup> = <b>20 s</b>. Taking 1 MB = 2<sup>20</sup> bytes: 5 × 1,048,576 × 8 / 2 × 10<sup>6</sup> = <b>20.97 s</b>. Exams usually mean the first unless they say 'MiB' or 1024.", "Numerical: file transfer")
+ example("A host sends one 1000-bit packet every 1 ms on a 10 Mbps link. Each packet keeps the link busy 1000 / 10<sup>7</sup> = 0.1 ms. <b>Utilisation</b> = busy time / total time = 0.1 / 1 = <b>10%</b>.", "Numerical: link utilisation")
+ trap("For n packets over k links, the answer is (n + k − 1) transmission times, <b>not n × k</b>, because routers work in parallel. Propagation is added <b>once per link</b> (k × T<sub>p</sub>), not once per packet. Count <b>links</b>, not routers: 2 routers between source and destination = <b>3 links</b>.")
+ key("Store-and-forward: each link adds a full L/R. One packet over k links: k(L/R) + kT<sub>p</sub>. n packets over k links: <b>(n + k − 1)(L/R) + kT<sub>p</sub></b>. Message switching: k(M/R) + kT<sub>p</sub>. "
      "GATE 2014: 1000 packets × 1000 bits, 3 links of 1 Mbps, 1 ms propagation each → 1005 ms. Optimal packet data size p = √(hX/(k−1)). k links = (k − 1) routers. Utilisation = busy time / total time. Kurose: d = N(d<sub>proc</sub> + d<sub>trans</sub> + d<sub>prop</sub>).", "Most likely to be asked")
)),

S("n-switching", "Switching: Circuit, Message and Packet (Datagram and Virtual Circuit)", (
plain("<b>Switching</b> decides how data finds its way through a network of many nodes. In <b>circuit switching</b>, a dedicated path is reserved before talking starts (old telephone network). In <b>packet switching</b>, data is cut into packets that share the links with everyone else's packets (the Internet). <b>Message switching</b> stores and forwards whole messages (old telegraph); it is now obsolete.",
      analogy="Circuit switching is like booking a whole private train from Mumbai to Delhi: once booked, nobody else uses it, even if your coaches are empty. Packet switching is like sending parcels through a courier: each parcel shares trucks with others and may even take a different route, but nothing is reserved or wasted.")
+ h("Circuit switching")
+ ul("Three phases: <b>connection setup</b> (reserve a channel on every link), <b>data transfer</b>, <b>teardown</b> (release the resources).",
     "Resources (a frequency band in FDM or a time slot in TDM) are <b>reserved</b> for the whole call, even during silence. Data is not addressed or stored on the way; there is no store-and-forward.",
     "Takes place at the <b>physical layer</b> (Forouzan). Fixed, guaranteed bandwidth and constant delay — good for voice. Wasteful for bursty computer data.",
     "Example: PSTN telephone network, ISDN, old GSM voice calls.")
+ example("A file of <b>640,000 bits</b> is sent over a circuit-switched network. Every link is 1.536 Mbps with <b>TDM of 24 slots</b>; setting up the circuit takes <b>500 ms</b>. "
          "Each circuit gets 1.536 Mbps / 24 = 64 kbps. Transfer time = 640,000 / 64,000 = 10 s. Total = 10 + 0.5 = <b>10.5 s</b> (propagation ignored).", "Numerical: circuit switching (Kurose)")
+ h("Message switching")
+ ul("The whole message is stored at each node (on disk) and forwarded when the next link is free. No setup, no size limit.",
     "Large storage needed at every node and long delays; not suited to interactive traffic. Used by old telegraph and telex; e-mail relaying is similar in spirit.")
+ h("Packet switching: two approaches")
+ table(["Feature", "<b>Datagram</b> (connectionless)", "<b>Virtual circuit</b> (connection-oriented)"],
  ["Setup phase", "None", "Yes: setup, data transfer, teardown (like circuit switching)"],
  ["Path", "Each packet routed <b>independently</b>; may take different paths", "All packets follow the <b>same path</b>, fixed at setup"],
  ["Order of arrival", "May arrive <b>out of order</b>", "Arrive <b>in order</b>"],
  ["Address in each packet", "Full source and destination address", "Short <b>virtual circuit identifier (VCI)</b>, which has <b>local</b> meaning and is changed at every switch"],
  ["Table in each switch", "Routing (forwarding) table: destination → output port", "Switching table: (in port, in VCI) → (out port, out VCI)"],
  ["Resource reservation", "None", "Possible (bandwidth, buffers) → easier QoS and congestion control"],
  ["If a router fails", "Packets are routed around it", "All virtual circuits through it are lost"],
  ["Delay", "No setup delay; each packet may wait differently", "Setup delay, then less per-packet processing"],
  ["Layer (Forouzan)", "Network layer", "Usually data link layer"],
  ["Examples", "<b>Internet (IP)</b>, UDP traffic", "<b>X.25, Frame Relay (DLCI), ATM (VPI/VCI)</b>, MPLS labels (similar idea)"])
+ ul("Virtual circuits come in two kinds: <b>PVC</b> (permanent, set up by the administrator) and <b>SVC</b> (switched, set up on demand for each call).",
     "Datagram switching and VC switching are both forms of packet switching; the Internet's network layer is datagram. TCP gives a connection-oriented service <b>on top of</b> a datagram network — the connection exists only in the end hosts.")
+ h("Comparison of all three")
+ table(["Feature", "Circuit", "Message", "Packet"],
  ["Dedicated path", "Yes", "No", "No"],
  ["Setup needed", "Yes", "No", "No (datagram) / yes (VC)"],
  ["Store-and-forward", "No", "Yes (whole message)", "Yes (each packet)"],
  ["Bandwidth use", "Wasteful (reserved even when idle)", "Efficient", "Efficient (statistical multiplexing)"],
  ["Delay", "Setup delay, then constant and low", "High, variable", "Low, variable (queuing)"],
  ["Congestion", "At setup time (call blocked: 'busy')", "Any time", "Any time (packets queued or dropped)"],
  ["Charging", "By time and distance", "By message", "By volume (bytes)"],
  ["Best for", "Voice, continuous streams", "Telegrams (obsolete)", "Bursty data, the Internet"])
+ h("Why packet switching suits computer traffic")
+ example("A 1 Mbps link is shared by users who each send at 100 kbps when active but are active only <b>10%</b> of the time. "
          "<b>Circuit switching</b> reserves 100 kbps per user → only <b>10 users</b>. "
          "<b>Packet switching</b> with 35 users: the link overloads only if more than 10 are active at once. With a binomial count (n = 35, p = 0.1), P(more than 10 active) ≈ <b>0.0004</b>. So packet switching serves 3.5 times as many users with almost the same quality.", "Numerical: statistical multiplexing gain (Kurose)")
+ example("Circuit switching vs packet switching for one 10<sup>6</sup>-bit file at 1 Mbps, 10 ms end-to-end propagation. "
          "Circuit with 0.5 s setup: 0.5 + 1 + 0.01 = <b>1.51 s</b>. Packet switching over 3 links with 1000 packets of 1000 bits (and 10 ms total propagation): (1000 + 2) × 1 ms + 10 ms = <b>1.012 s</b>. "
          "With long setup times, packet switching wins; for a very long file, circuit switching's lack of per-hop delay helps.", "Numerical: circuit vs packet")
+ trap("A <b>VCI is local</b> to one link and is rewritten at every switch; it is not a global address. A virtual circuit is <b>not</b> a reserved physical circuit — the links are still shared (it is packet switching). The Internet's IP layer uses <b>datagram</b> switching even though TCP is connection-oriented.")
+ trap("Circuit switching: congestion shows up <b>once, at setup</b> (call blocked); packet switching: congestion can happen <b>at any time</b> during transfer. Message switching has <b>no setup</b> and no limit on message size; it needs large storage at each node.")
+ key("Circuit switching: 3 phases (setup, transfer, teardown), reserved resources (FDM/TDM), no store-and-forward, constant delay, physical layer, telephone network. Message switching: store-and-forward of whole messages, telegraph, obsolete. "
      "Packet switching: datagram (no setup, independent routes, out-of-order possible, full address in each packet, Internet/IP, network layer) vs virtual circuit (setup, same path, in-order, short local <b>VCI</b> changed per hop, X.25, Frame Relay DLCI, ATM VPI/VCI; PVC vs SVC). "
      "Circuit TDM numerical: 1.536 Mbps / 24 slots = 64 kbps per circuit. Packet switching serves more bursty users (10 vs 35 users example).", "Most likely to be asked")
)),

]
