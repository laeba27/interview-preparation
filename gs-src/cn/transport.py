import math

from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 6 — Transport Layer"
NAV = "Transport Layer"


def _arrow(x1, y1, x2, y2, accent=False):
    """A straight line with a triangular head at (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    bx, by = x2 - ux * 9, y2 - uy * 9
    px, py = -uy * 4, ux * 4
    line = "d-line-accent" if accent else "d-line"
    head = "d-arrow-accent" if accent else "d-arrow"
    return (f'  <path class="{line}" d="M{x1} {y1}L{bx:.1f} {by:.1f}"/>'
            f'<path class="{head}" d="M{x2} {y2}L{bx + px:.1f} {by + py:.1f}L{bx - px:.1f} {by - py:.1f}z"/>\n')


def _label(x1, y1, x2, y2, text, cls="d-mono"):
    """Text written along the middle of a line, just above it."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 6
    angle = math.degrees(math.atan((y2 - y1) / (x2 - x1)))
    return f'  <text class="{cls}" x="{mx:.0f}" y="{my:.0f}" text-anchor="middle" transform="rotate({angle:.1f} {mx:.0f} {my:.0f})">{text}</text>\n'


def _handshake_svg():
    cx, sx = 170, 550
    msgs = [  # (from client?, y start, text, accent)
        (True, 70, "SYN, seq = 8000", True),
        (False, 130, "SYN + ACK, seq = 15000, ack = 8001", True),
        (True, 190, "ACK, seq = 8001, ack = 15001", True),
        (True, 260, "data, seq = 8001 (bytes 8001–9000)", False),
        (False, 320, "ACK, ack = 9001", False),
    ]
    out = ['<figure class="diagram">\n<svg viewBox="0 0 720 400" role="img" aria-label="TCP three-way handshake. '
           'Client sends SYN with seq 8000. Server replies SYN plus ACK with seq 15000 and ack 8001. Client sends ACK with seq 8001 and ack 15001. '
           'Then the client sends 1000 bytes starting at seq 8001 and the server acknowledges with ack 9001.">\n',
           f'  <text class="d-label" x="{cx}" y="30" text-anchor="middle">Client (active open)</text>\n',
           f'  <text class="d-label" x="{sx}" y="30" text-anchor="middle">Server (passive open)</text>\n',
           f'  <path class="d-line" d="M{cx} 44V380"/><path class="d-line" d="M{sx} 44V380"/>\n']
    for from_client, y, text, acc in msgs:
        x1, x2 = (cx, sx) if from_client else (sx, cx)
        out.append(_arrow(x1, y, x2, y + 40, acc))
        out.append(_label(x1, y, x2, y + 40, text))
    for y, t in [(74, "SYN-SENT"), (196, "ESTABLISHED")]:
        out.append(f'  <text class="d-sub" x="{cx - 10}" y="{y}" text-anchor="end">{t}</text>\n')
    for y, t in [(64, "LISTEN"), (134, "SYN-RCVD"), (234, "ESTABLISHED")]:
        out.append(f'  <text class="d-sub" x="{sx + 10}" y="{y}">{t}</text>\n')
    out.append(f'  <text class="d-accent-text" x="{cx - 10}" y="140" text-anchor="end">handshake</text>\n')
    out.append(f'  <text class="d-sub" x="{cx - 10}" y="290" text-anchor="end">data transfer</text>\n')
    out.append(f'  <text class="d-sub" x="360" y="392" text-anchor="middle">time runs downwards</text>\n')
    out.append('</svg>\n<figcaption>The three-way handshake (accent) with client ISN 8000 and server ISN 15000, then one 1000-byte data segment. '
               'SYN and SYN + ACK each use up one sequence number, so the first data byte is 8001.</figcaption>\n</figure>\n')
    return "".join(out)


def _header_svg():
    x0, bw, y0, rh = 40, 18, 40, 34

    def box(bit, nbits, row, text, cls="d-label", accent=False):
        x, y, w = x0 + bit * bw, y0 + row * rh, nbits * bw
        r = f'  <rect class="d-box" x="{x}" y="{y}" width="{w}" height="{rh}"/>'
        if accent:
            r = f'  <rect class="d-fill-accent" x="{x}" y="{y}" width="{w}" height="{rh}"/>' + r.strip()
        return r + f'<text class="{cls}" x="{x + w / 2:.0f}" y="{y + 22}" text-anchor="middle">{text}</text>\n'

    out = ['<figure class="diagram">\n<svg viewBox="0 0 720 290" role="img" aria-label="TCP header layout, 32 bits per row. '
           'Row 1: source port and destination port, 16 bits each. Row 2: sequence number, 32 bits. Row 3: acknowledgement number, 32 bits. '
           'Row 4: header length 4 bits, reserved 4 bits, eight flag bits CWR ECE URG ACK PSH RST SYN FIN, window size 16 bits. '
           'Row 5: checksum and urgent pointer, 16 bits each. Row 6: options and padding, 0 to 40 bytes. The first five rows are the fixed 20 bytes.">\n',
           f'  <text class="d-sub" x="{x0 + 9}" y="32" text-anchor="middle">0</text>'
           f'<text class="d-sub" x="{x0 + 15 * bw + 9}" y="32" text-anchor="middle">15</text>'
           f'<text class="d-sub" x="{x0 + 16 * bw + 9}" y="32" text-anchor="middle">16</text>'
           f'<text class="d-sub" x="{x0 + 31 * bw + 9}" y="32" text-anchor="middle">31</text>\n',
           box(0, 16, 0, "Source port (16)"), box(16, 16, 0, "Destination port (16)"),
           box(0, 32, 1, "Sequence number (32)", accent=True),
           box(0, 32, 2, "Acknowledgement number (32)", accent=True),
           box(0, 4, 3, "HLEN"), box(4, 4, 3, "Rsvd", "d-sub")]
    for i, f in enumerate("CEUAPRSF"):
        out.append(box(8 + i, 1, 3, f, "d-mono"))
    out += [box(16, 16, 3, "Window size (16)"),
            box(0, 16, 4, "Checksum (16)"), box(16, 16, 4, "Urgent pointer (16)"),
            box(0, 32, 5, "Options and padding (0–40 bytes)", "d-sub"),
            '  <path class="d-line" d="M628 40V208"/><path class="d-line" d="M622 40H628M622 208H628"/>\n',
            '  <text class="d-label" x="636" y="120">20 bytes</text><text class="d-sub" x="636" y="136">fixed</text>\n',
            '  <path class="d-dash" d="M628 212V244"/><text class="d-sub" x="636" y="232">0–40 B</text>\n',
            '  <text class="d-sub" x="40" y="270">Flags: C = CWR, E = ECE, U = URG, A = ACK, P = PSH, R = RST, S = SYN, F = FIN</text>\n',
            '</svg>\n<figcaption>The TCP header, 32 bits (4 bytes) per row. HLEN counts 4-byte words, so 5 → 20 bytes and 15 → 60 bytes. '
            'Older books (Forouzan) show 6 reserved bits and 6 flags; RFC 3168 turned two reserved bits into the ECN flags CWR and ECE.</figcaption>\n</figure>\n']
    return "".join(out)


def _cwnd_svg():
    tahoe = [1, 2, 4, 8, 16, 17, 18, 19, 20, 1, 2, 4, 8, 10, 11, 12]
    reno = [20, 10, 11, 12, 13, 14, 15, 16]          # rounds 9..16

    def X(r):
        return 70 + (r - 1) * 38

    def Y(c):
        return 260 - c * 10

    out = ['<figure class="diagram">\n<svg viewBox="0 0 720 340" role="img" aria-label="Graph of congestion window against transmission round. '
           'Slow start doubles cwnd 1, 2, 4, 8, 16 in rounds 1 to 5, then congestion avoidance adds one per round up to 20 in round 9. '
           'After a timeout (Tahoe and Reno alike) cwnd drops to 1 and slow start runs again up to the new threshold 10, then grows linearly. '
           'After three duplicate ACKs, Reno drops cwnd only to 10 and continues linearly.">\n',
           '  <path class="d-line" d="M50 260H670M50 260V40"/>\n']
    for c in range(0, 21, 5):
        out.append(f'  <text class="d-sub" x="44" y="{Y(c) + 4}" text-anchor="end">{c}</text>\n')
    for r in range(1, 17):
        out.append(f'  <text class="d-sub" x="{X(r)}" y="276" text-anchor="middle">{r}</text>\n')
    out.append('  <text class="d-label" x="360" y="300" text-anchor="middle">transmission round (one RTT each)</text>\n')
    out.append('  <text class="d-label" x="56" y="30">cwnd (MSS)</text>\n')
    # ssthresh lines
    out.append(f'  <path class="d-dash" d="M{X(1)} {Y(16)}H{X(9)}"/><text class="d-sub" x="{X(1)}" y="{Y(16) - 6}">ssthresh = 16</text>\n')
    out.append(f'  <path class="d-dash" d="M{X(10)} {Y(10)}H{X(16)}"/><text class="d-sub" x="{X(16)}" y="{Y(10) + 16}" text-anchor="end">ssthresh = 10</text>\n')
    pts = " ".join(f"{X(i + 1)},{Y(c)}" for i, c in enumerate(tahoe))
    out.append(f'  <polyline class="d-line-accent" points="{pts}"/>\n')
    pts = " ".join(f"{X(9 + i)},{Y(c)}" for i, c in enumerate(reno))
    out.append(f'  <polyline class="d-line" points="{pts}"/>\n')
    out.append(f'  <text class="d-sub" x="{X(2)}" y="{Y(8)}">slow start</text>\n')
    out.append(f'  <text class="d-sub" x="{X(6) - 10}" y="{Y(20) - 10}">congestion avoidance</text>\n')
    out.append(f'  <text class="d-accent-text" x="{X(12) - 4}" y="248">timeout: cwnd drops to 1</text>\n')
    out.append(f'  <text class="d-sub" x="{X(11)}" y="92">Reno, 3 dup ACKs:</text><text class="d-sub" x="{X(11)}" y="106">cwnd → 10, then +1 per RTT</text>\n')
    out.append('  <path class="d-line-accent" d="M90 324H118"/><text class="d-sub" x="124" y="328">Tahoe / any timeout</text>\n')
    out.append('  <path class="d-line" d="M290 324H318"/><text class="d-sub" x="324" y="328">Reno after 3 dup ACKs</text>\n')
    out.append('  <path class="d-dash" d="M500 324H528"/><text class="d-sub" x="534" y="328">ssthresh</text>\n')
    out.append('</svg>\n<figcaption>cwnd round by round for the worked table in this section. The loss is noticed in round 9 (cwnd = 20). '
               'A timeout sends both Tahoe and Reno back to 1; three duplicate ACKs send Tahoe to 1 but Reno only to the new ssthresh (fast recovery).</figcaption>\n</figure>\n')
    return "".join(out)


HANDSHAKE_SVG = _handshake_svg()
HEADER_SVG = _header_svg()
CWND_SVG = _cwnd_svg()

SECTIONS = [

S("n-tl", "Transport Layer: Process-to-Process Delivery, Ports and Sockets", (
plain("The network layer (IP) brings a packet to the right <b>computer</b>. But a computer runs many programs at once: a browser, WhatsApp, an email client. The <b>transport layer</b> brings the data to the right <b>program (process)</b> inside that computer. This is called <b>process-to-process</b> (or end-to-end) delivery.",
      "It does this with a 16-bit <b>port number</b>. Every program that uses the network is given a port. The pair <b>IP address + port number</b> is called a <b>socket address</b>.",
      analogy="IP address = the address of an apartment building. Port number = the flat number inside it. The postman (IP) brings the letter to the building; the watchman (transport layer) carries it to the right flat.")
+ h("Three levels of delivery")
+ table(["Layer", "Delivery", "Address used", "Example"],
  ["Data link", "Node to node (one hop)", "MAC address (48 bits)", "Laptop → home Wi-Fi router"],
  ["Network", "Host to host (source computer to destination computer)", "IP address (32 / 128 bits)", "Laptop → Google's server"],
  ["<b>Transport</b>", "<b>Process to process</b>", "<b>Port number (16 bits)</b>", "Chrome tab → Google's web-server program on port 443"])
+ h("Jobs of the transport layer")
+ ul("<b>Process-to-process delivery</b> using port numbers.",
     "<b>Multiplexing</b> (at the sender: many processes share one IP layer) and <b>demultiplexing</b> (at the receiver: hand each segment to the right process).",
     "<b>Segmentation and reassembly</b>: cut the application's data into pieces (segments) and join them back in order.",
     "<b>Connection control</b>: connectionless (UDP) or connection-oriented (TCP).",
     "<b>Flow control</b> (do not flood the receiver), <b>error control</b> (detect and resend lost or damaged data) and <b>congestion control</b> (do not flood the network) — TCP only.",
     "It works <b>end to end</b>: only the two end hosts run the transport layer. Routers in between look only up to the network layer.")
+ table(["Protocol", "PDU name", "IP protocol number", "In one line"],
  ["<b>UDP</b> (User Datagram Protocol)", "User datagram", "<b>17</b>", "Fast, connectionless, unreliable, 8-byte header (section [[n-udp]])"],
  ["<b>TCP</b> (Transmission Control Protocol)", "<b>Segment</b>", "<b>6</b>", "Reliable, connection-oriented byte stream, 20–60-byte header (section [[n-tcp]])"],
  ["<b>SCTP</b> (Stream Control Transmission Protocol)", "Packet made of chunks", "<b>132</b>", "Reliable, message-oriented, multi-stream, multi-homed (section [[n-qos]])"],
  ["DCCP (Datagram Congestion Control Protocol)", "Packet", "33", "Unreliable like UDP but with congestion control (rarely asked)"],
  ["<b>QUIC</b>", "Packet (inside UDP)", "— (uses UDP 443)", "Reliable, encrypted, multiplexed; carries HTTP/3 (section [[n-qos]])"])
+ h("Port numbers")
+ p("A port number is <b>16 bits</b>, so there are 2<sup>16</sup> = <b>65,536</b> ports, numbered <b>0 to 65,535</b>, separately for TCP and for UDP (TCP port 53 and UDP port 53 are different ports). Port 0 is reserved and never used on the wire. IANA (Internet Assigned Numbers Authority) divides them into three ranges:")
+ table(["Range", "Name", "Who uses it"],
  ["<b>0 – 1023</b>", "<b>Well-known</b> (system) ports", "Assigned and controlled by IANA for standard servers: HTTP 80, HTTPS 443, DNS 53, SMTP 25. On Unix, only the administrator (root) can open them"],
  ["<b>1024 – 49,151</b>", "<b>Registered</b> (user) ports", "Not controlled, but registered with IANA to avoid clashes: MySQL 3306, RDP 3389, SIP 5060, HTTP-alt 8080"],
  ["<b>49,152 – 65,535</b>", "<b>Dynamic / private / ephemeral</b> ports", "Never assigned. The operating system picks one for a client for a short time"])
+ note("Operating systems do not all follow the IANA ephemeral range: Windows (Vista onwards) uses 49152–65535, but Linux by default uses 32768–60999, and old BSD systems used 1024–5000. For the exam, quote the IANA ranges above.")
+ ul("A <b>server</b> listens on a <b>well-known</b> (or registered) port so that clients know where to find it.",
     "A <b>client</b> uses an <b>ephemeral</b> port chosen by its operating system; it only needs to be unique on that client machine.",
     "When the reply comes back, the source and destination ports are simply <b>swapped</b>.")
+ h("Sockets and connections")
+ table(["Term", "Meaning", "Example"],
  ["<b>Socket address</b>", "IP address + port", "142.250.183.4 : 443"],
  ["<b>Socket</b>", "The software end-point a program opens to send and receive (see the sockets API in section [[n-app]])", "Created by socket()"],
  ["<b>TCP connection</b>", "Identified by a <b>4-tuple</b>: source IP, source port, destination IP, destination port (a 5-tuple if the protocol is added)", "(10.0.0.5, 52100, 142.250.183.4, 443)"],
  ["<b>UDP socket</b>", "Identified by the <b>2-tuple</b> destination IP + destination port only", "(10.0.0.9, 53)"])
+ h("Multiplexing and demultiplexing")
+ ul("<b>UDP demultiplexing</b> looks only at the <b>destination IP and destination port</b>. So datagrams from two different clients to the same UDP port go into the <b>same socket</b>; the server tells them apart from the source address in each datagram.",
     "<b>TCP demultiplexing</b> looks at <b>all four values</b>. A web server listening on port 80 creates a <b>new socket for every connection</b>, so thousands of clients can use port 80 at the same time without mixing.")
+ example("A web server 203.0.113.10 listens on TCP port 80. Three connections are open:<br>"
          "(198.51.100.7, 50001 → 203.0.113.10, 80), (198.51.100.7, 50002 → 203.0.113.10, 80) and (192.0.2.44, 50001 → 203.0.113.10, 80).<br>"
          "All three have the same destination (203.0.113.10, 80), but each 4-tuple is different, so the server has <b>3 connection sockets</b> (plus 1 listening socket). "
          "The first two come from the same PC (two browser tabs) and differ only in source port; the first and third use the same source port but come from different PCs. "
          "If the same traffic were UDP to port 80, all of it would go to <b>one</b> socket.", "Worked example: demultiplexing")
+ h("Connectionless vs connection-oriented service")
+ table(["Point", "Connectionless (UDP)", "Connection-oriented (TCP)"],
  ["Set-up before data", "None — just send", "Three-way handshake first (section [[n-tcpconn]])"],
  ["Each packet", "Independent; may arrive out of order or not at all", "Part of one numbered byte stream, delivered in order"],
  ["Reliability", "No acknowledgements, no resending", "Acknowledgements, timers, resending"],
  ["Flow / congestion control", "None", "Yes (sections [[n-tcpflow]], [[n-congestion]])"],
  ["State kept at the ends", "None", "Buffers, sequence numbers, timers for every connection"],
  ["Speed and overhead", "Low delay, 8-byte header", "Extra delay for set-up, 20–60-byte header"],
  ["Like", "Sending postcards", "A telephone call"])
+ trap("Port numbers belong to the <b>transport</b> layer, not the network layer; protocol numbers (6, 17) are in the <b>IP</b> header and tell IP which transport protocol to hand the data to. "
       "Ports identify <b>processes</b>, IP addresses identify <b>hosts</b>, MAC addresses identify <b>interfaces on a link</b>. While a packet travels, the MAC addresses change at every hop, but the IP addresses and ports stay the same (unless NAT changes them, section [[n-nat]]). "
       "Registered ports end at <b>49,151</b>, not 49,152.")
+ key("Transport layer = <b>process-to-process</b> (end-to-end) delivery. Port = <b>16 bits</b>, 0–65,535. Well-known <b>0–1023</b>, registered <b>1024–49,151</b>, dynamic/ephemeral <b>49,152–65,535</b> (IANA). Socket address = IP + port. "
      "TCP connection = 4-tuple; UDP demultiplexes on destination IP + port only. TCP PDU = <b>segment</b>, UDP PDU = <b>user datagram</b>. IP protocol numbers: TCP <b>6</b>, UDP <b>17</b>, SCTP <b>132</b>. "
      "Server uses a well-known port, client an ephemeral port. Transport layer runs only in end hosts, not in routers.", "Most likely to be asked")
)),

S("n-udp", "UDP — User Datagram Protocol", (
plain("<b>UDP</b> is the simplest transport protocol. It adds just port numbers, a length and a checksum to the application's data and hands it to IP. There is <b>no connection set-up, no acknowledgement, no resending, no ordering, no flow or congestion control</b>. What it offers is <b>speed and low overhead</b>.",
      "It is defined in <b>RFC 768</b> (1980, only three pages) and has IP protocol number <b>17</b>.",
      analogy="UDP is like dropping a postcard in the post box: quick and cheap, but you get no receipt, and if two postcards arrive in the wrong order or one is lost, nobody tells you.")
+ h("Properties")
+ table(["Property", "UDP"],
  ["Connection", "<b>Connectionless</b> — no handshake, no teardown"],
  ["Reliability", "<b>Unreliable</b> (best effort) — lost datagrams are not resent"],
  ["Ordering", "Not guaranteed"],
  ["Error detection", "<b>Yes</b>, a checksum (optional in IPv4, mandatory in IPv6). A damaged datagram is silently <b>discarded</b>; it is not corrected or resent"],
  ["Flow / congestion control", "None — the sender can send as fast as it likes"],
  ["Data unit", "<b>Message-oriented</b>: each send() makes exactly one datagram, and message boundaries are kept (TCP is a byte stream with no boundaries)"],
  ["Header", "<b>8 bytes</b> fixed (TCP: 20–60)"],
  ["Casting", "Unicast, <b>multicast and broadcast</b> (TCP is unicast only)"],
  ["State", "None kept at sender or receiver, so a server can handle many more clients"])
+ h("UDP header (8 bytes = four 16-bit fields)")
+ table(["Field", "Bits", "Meaning"],
  ["Source port", "16", "Port of the sending process. <b>Optional</b>: 0 if no reply is needed"],
  ["Destination port", "16", "Port of the receiving process"],
  ["<b>Length</b>", "16", "Length of the <b>whole user datagram = header + data</b>, in bytes. Minimum <b>8</b> (header only)"],
  ["Checksum", "16", "Covers the pseudo-header + UDP header + data. All zeros = 'no checksum computed' (allowed in IPv4 only)"])
+ ul("Data in a UDP datagram = Length − 8.",
     "Largest UDP data over IPv4 = 65,535 (largest IP datagram) − 20 (IP header) − 8 (UDP header) = <b>65,507 bytes</b>.",
     "If the computed checksum happens to be 0, it is sent as all 1s (0xFFFF), because all 0s means 'not used'.")
+ example("A UDP header in hex is <b>CB84 000D 001C 001C</b>. Find the ports, total length, data length, and the direction.<br>"
          "Source port = 0xCB84 = <b>52,100</b>. Destination port = 0x000D = <b>13</b>. Length = 0x001C = <b>28 bytes</b>. Checksum = 0x001C.<br>"
          "Data length = 28 − 8 = <b>20 bytes</b>. The destination port 13 is well-known (the Daytime service) and the source port 52,100 is ephemeral, so this packet goes <b>from a client to a server</b>.", "Numerical: reading a UDP header")
+ h("The pseudo-header (used only for the checksum)")
+ p("Before computing the checksum, the sender puts a 12-byte <b>pseudo-header</b> (IPv4) in front of the UDP header. It is <b>never sent</b>; the receiver rebuilds it from the IP header and checks the result. It makes sure the datagram reached the <b>right host</b> and the <b>right protocol</b>, not just that the bits are intact.")
+ table(["Pseudo-header field (IPv4)", "Bits"],
  ["Source IP address", "32"], ["Destination IP address", "32"], ["All zeros (padding)", "8"],
  ["Protocol (= 17 for UDP, 6 for TCP)", "8"], ["UDP length (same value as in the header)", "16"],
  ["<b>Total</b>", "<b>96 bits = 12 bytes</b>"])
+ p("The checksum itself is the 16-bit <b>one's-complement</b> of the one's-complement sum of all 16-bit words (pseudo-header + header + data, padded with a zero byte if the length is odd) — the same Internet checksum worked in section [[n-errors]]. TCP uses exactly the same method with protocol = 6.")
+ h("Where UDP is used")
+ table(["Application", "Port", "Why UDP"],
  ["<b>DNS</b> queries", "53", "One short question, one short answer; a handshake would double the time"],
  ["<b>DHCP</b> / BOOTP", "67 (server), 68 (client)", "Client has no IP address yet; must <b>broadcast</b>"],
  ["<b>TFTP</b>", "69", "Very small program for booting diskless machines; does its own simple ACKs"],
  ["<b>SNMP</b>", "161, 162 (traps)", "Small polling messages; must work even when the network is struggling"],
  ["<b>RIP</b>", "520", "Periodic routing updates; the next update replaces a lost one"],
  ["<b>NTP</b>", "123", "Time stamps; a late packet is useless anyway"],
  ["Syslog", "514", "Log messages, fire-and-forget"],
  ["<b>VoIP / video calls (RTP)</b>, online games, live streaming", "dynamic", "Delay matters more than an occasional lost packet; a resent voice packet would arrive too late"],
  ["<b>QUIC / HTTP/3</b>", "443", "Builds its own reliability on top of UDP (section [[n-qos]])"],
  ["Multicast and broadcast applications", "—", "TCP cannot multicast"])
+ ul("A UDP-based application that needs reliability (TFTP, QUIC) must add acknowledgements and timers <b>itself</b>.",
     "Each UDP port has a queue at the receiver. If a datagram arrives for a port that no process has opened, the host drops it and sends back an <b>ICMP 'port unreachable'</b> message (type 3, code 3).")
+ trap("'UDP has no error checking' is <b>false</b>: it has a checksum. What it lacks is <b>error recovery</b> (no ACK, no resend). "
       "The UDP <b>length field includes the 8-byte header</b>. "
       "The UDP and TCP checksums cover header <b>and data</b> (plus the pseudo-header); the IPv4 header checksum covers only the IP <b>header</b>. "
       "UDP checksum is optional in IPv4 but <b>mandatory in IPv6</b> (IPv6 has no header checksum of its own).")
+ key("UDP: RFC 768, IP protocol <b>17</b>, <b>8-byte header</b> (source port, destination port, length, checksum — 16 bits each). Connectionless, unreliable, message-oriented, no flow/congestion control, supports broadcast and multicast. "
      "Length = header + data (min 8). Max data over IPv4 = <b>65,507</b> bytes. Checksum uses a 12-byte <b>pseudo-header</b> (source IP, destination IP, zero, protocol, length) that is not transmitted; optional in IPv4, mandatory in IPv6. "
      "Used by DNS 53, DHCP 67/68, TFTP 69, NTP 123, SNMP 161/162, RIP 520, syslog 514, RTP/VoIP, QUIC 443.", "Most likely to be asked")
)),

S("n-tcp", "TCP — Features, Header and Sequence Numbers", (
plain("<b>TCP</b> gives applications a <b>reliable, in-order stream of bytes</b> over the unreliable IP network. It sets up a connection first, numbers every byte, waits for acknowledgements, resends what is lost, slows down when the receiver or the network is overloaded, and closes the connection politely at the end.",
      "It was defined in <b>RFC 793</b> (1981), now replaced by <b>RFC 9293</b> (2022), and has IP protocol number <b>6</b>. Web (HTTP/1.1, HTTP/2), email (SMTP, IMAP, POP3), FTP, SSH and most databases run on TCP.",
      analogy="TCP is like a phone call with a careful friend: you first say hello and wait for a reply, then you speak, they say 'got it' after each part, and if they say 'pardon?' you repeat. At the end, both say goodbye.")
+ h("Features of TCP")
+ table(["Feature", "Meaning"],
  ["<b>Connection-oriented</b>", "Three-way handshake before data, a closing exchange after (section [[n-tcpconn]])"],
  ["<b>Reliable</b>", "Checksum, acknowledgements, retransmission timers: nothing is lost, duplicated or out of order for the application"],
  ["<b>Byte-stream</b> service", "TCP sees data as a stream of bytes, not messages. Two writes of 100 bytes may arrive as one read of 200 bytes"],
  ["<b>Full-duplex</b>", "Both sides send at the same time, each with its own sequence numbers"],
  ["<b>Point-to-point</b>", "Exactly two end points; <b>no broadcast or multicast</b>"],
  ["<b>Flow control</b>", "Receiver advertises a window (rwnd) so the sender cannot overflow its buffer (section [[n-tcpflow]])"],
  ["<b>Congestion control</b>", "Sender keeps a congestion window (cwnd) to avoid overloading the network (section [[n-congestion]])"],
  ["<b>Piggybacking</b>", "An acknowledgement can ride on a data segment going the other way"],
  ["Buffers", "A sending buffer and a receiving buffer at each end, because the application and the network work at different speeds"])
+ h("Byte numbering: sequence and acknowledgement numbers")
+ ul("TCP numbers <b>every byte</b>, not every segment. The first number is a random <b>Initial Sequence Number (ISN)</b> chosen at connection set-up (between 0 and 2<sup>32</sup> − 1), separately in each direction.",
     "The <b>sequence number</b> of a segment = the number of the <b>first data byte</b> in it.",
     "The <b>acknowledgement number</b> = the number of the <b>next byte the receiver expects</b>. It is <b>cumulative</b>: ack = 5001 means 'I have every byte up to 5000'.",
     "Next sequence number = this sequence number + number of data bytes (+ 1 if the segment carries SYN or FIN).")
+ example("A host sends a 5,000-byte file. The first byte is numbered <b>10,001</b>, and the file is sent in 5 segments of 1,000 bytes each.<br>"
          "Segment 1: seq = <b>10,001</b> (bytes 10,001–11,000). Segment 2: seq = <b>11,001</b>. Segment 3: seq = <b>12,001</b>. Segment 4: seq = <b>13,001</b>. Segment 5: seq = <b>14,001</b> (bytes 14,001–15,000).<br>"
          "After receiving everything, the receiver sends ack = <b>15,001</b>. If segment 3 were lost but 4 and 5 arrived, the receiver could only send ack = 12,001 (cumulative).", "Numerical: sequence numbers")
+ h("The TCP header")
+ HEADER_SVG
+ table(["Field", "Bits", "Meaning"],
  ["Source port, destination port", "16 + 16", "Identify the two processes"],
  ["<b>Sequence number</b>", "32", "Number of the first data byte in this segment (the ISN itself if SYN is set)"],
  ["<b>Acknowledgement number</b>", "32", "Next byte expected from the other side; valid only when the <b>ACK</b> flag is 1"],
  ["<b>HLEN</b> (data offset)", "4", "Header length in <b>4-byte words</b>: 5 to 15, i.e. <b>20 to 60 bytes</b>"],
  ["Reserved", "4 (6 in older books)", "Must be zero"],
  ["<b>Flags</b> (control bits)", "6 (+2 ECN)", "URG, ACK, PSH, RST, SYN, FIN; plus CWR and ECE for congestion notification"],
  ["<b>Window size</b>", "16", "Receive window (rwnd) in <b>bytes</b>: how much more the sender of this segment can accept. Max 65,535 without scaling"],
  ["<b>Checksum</b>", "16", "<b>Mandatory</b> (unlike UDP in IPv4); pseudo-header + header + data, protocol = 6"],
  ["<b>Urgent pointer</b>", "16", "Valid only if URG = 1. Added to the sequence number, it gives the last byte of urgent data"],
  ["Options + padding", "0–320", "<b>0–40 bytes</b>; padding makes the header a multiple of 4 bytes"])
+ h("The control flags")
+ table(["Flag", "Name", "Meaning when set to 1"],
  ["<b>URG</b>", "Urgent", "The urgent-pointer field is valid (e.g. Ctrl+C in Telnet)"],
  ["<b>ACK</b>", "Acknowledgement", "The acknowledgement number is valid. Set in <b>every</b> segment after the first SYN"],
  ["<b>PSH</b>", "Push", "Deliver the data to the application at once; do not wait to fill the buffer"],
  ["<b>RST</b>", "Reset", "Abort the connection immediately (error, or a segment for a port with no listener)"],
  ["<b>SYN</b>", "Synchronise", "Open a connection and synchronise sequence numbers"],
  ["<b>FIN</b>", "Finish", "The sender has no more data; close its direction"],
  ["CWR / ECE", "Congestion Window Reduced / ECN-Echo", "Explicit Congestion Notification (section [[n-congestion]])"])
+ h("Options")
+ table(["Option (kind)", "Size", "Sent in", "Purpose"],
  ["End of option list (0)", "1 byte", "any", "Marks the end of options"],
  ["No-operation, NOP (1)", "1 byte", "any", "Filler to align the next option on a 4-byte boundary"],
  ["<b>MSS</b> — Maximum Segment Size (2)", "4 bytes", "<b>SYN only</b>", "Largest <b>data</b> part (not counting headers) this side will accept. Default <b>536</b> bytes if not sent (IPv4); typical on Ethernet <b>1460</b>"],
  ["<b>Window scale</b> (3)", "3 bytes", "<b>SYN only</b>", "Shift count S (0 to <b>14</b>): real window = window field × 2<sup>S</sup>. Needed on fast, long links"],
  ["<b>SACK-permitted</b> (4) / <b>SACK</b> (5)", "2 / variable", "SYN / later", "Selective acknowledgement: report blocks received after a gap, so only the missing bytes are resent"],
  ["<b>Timestamps</b> (8)", "10 bytes", "any", "Measure RTT accurately; <b>PAWS</b> (Protection Against Wrapped Sequence numbers) on fast links"])
+ example("MSS on Ethernet: the Ethernet MTU is 1,500 bytes. Subtract the IPv4 header (20) and the TCP header (20): MSS = 1,500 − 20 − 20 = <b>1,460 bytes</b>. "
          "With IPv6 (40-byte header): 1,500 − 40 − 20 = <b>1,440</b>. The default 536 comes from the minimum IPv4 datagram every host must accept (576) − 40.<br>"
          "Largest data in one TCP segment carried in one IPv4 datagram = 65,535 − 20 − 20 = <b>65,495 bytes</b>.", "Numerical: MSS")
+ example("A TCP header in hex: <b>0532 0017 00000001 00000000 5002 07FF 0000 0000</b>.<br>"
          "Source port 0x0532 = <b>1,330</b>; destination port 0x0017 = <b>23</b> (Telnet). Sequence number = <b>1</b>; acknowledgement number = 0. "
          "Next byte 0x50: the first 4 bits are 5, so HLEN = 5 × 4 = <b>20 bytes</b> (no options). Flags byte 0x02 = 0000 0010 = only <b>SYN</b> set. "
          "Window 0x07FF = <b>2,047 bytes</b>. Checksum 0, urgent pointer 0.<br>"
          "So this is the <b>first segment of a handshake</b> (a SYN), sent by a client from an ephemeral port to a Telnet server.", "Numerical: reading a TCP header")
+ h("Sequence-number wrap-around")
+ p("Sequence numbers are 32 bits, so they run from 0 to 2<sup>32</sup> − 1 (about 4.29 billion bytes) and then start again from 0. On a fast link they come round again quickly. If an old, delayed segment with the same number is still wandering in the network (it can live up to the <b>Maximum Segment Lifetime, MSL</b>, 2 minutes in RFC 793), it could be mistaken for new data.")
+ p("<b>Wrap-around time = 2<sup>32</sup> bytes ÷ (rate in bytes per second) = 2<sup>32</sup> × 8 ÷ rate in bits per second.</b>")
+ table(["Link speed", "Time to use up 2<sup>32</sup> sequence numbers"],
  ["T1, 1.5 Mbps", "22,906 s ≈ 6.4 hours"],
  ["10 Mbps", "3,436 s ≈ 57 minutes"],
  ["100 Mbps", "343.6 s ≈ 5.7 minutes"],
  ["<b>1 Gbps</b>", "<b>34.4 s</b> — less than the 120 s MSL"],
  ["10 Gbps", "3.4 s"],
  ["100 Gbps", "0.34 s"])
+ example("A long-lived TCP session runs at 1 Gbps (10<sup>9</sup> bits per second) and starts with sequence number 1234. What is the minimum time before 1234 can be used again? "
          "2<sup>32</sup> bytes × 8 = 34,359,738,368 bits. Time = 34,359,738,368 ÷ 10<sup>9</sup> = <b>34.36 s ≈ 34 seconds</b>. "
          "Since this is shorter than the MSL of 120 s, the 32-bit sequence number alone is not safe; TCP uses the <b>timestamp option (PAWS)</b> to tell old segments from new ones.", "Numerical: wrap-around time (asked in GATE 2018)")
+ h("Window scaling")
+ p("The window field is 16 bits, so without scaling the largest window is <b>65,535 bytes</b>. TCP can have at most one window of unacknowledged data in flight per round trip, so <b>throughput ≤ window ÷ RTT</b>. To fill a fast, long link, the window must be at least the <b>bandwidth–delay product (BDP)</b> (section [[n-perf]]). The <b>window scale</b> option (RFC 7323) multiplies the window by 2<sup>S</sup>, S ≤ 14, so the largest window = 65,535 × 2<sup>14</sup> = <b>1,073,725,440 bytes ≈ 2<sup>30</sup> bytes (1 GiB)</b>.")
+ example("Link: 1 Gbps, RTT 100 ms.<br>"
          "1. Without scaling: throughput ≤ 65,535 × 8 ÷ 0.1 = <b>5.24 Mbps</b> — about 0.5% of the link.<br>"
          "2. BDP = 10<sup>9</sup> × 0.1 = 10<sup>8</sup> bits = <b>12,500,000 bytes</b>. This is the window needed for full speed.<br>"
          "3. Scale factor: we need 65,535 × 2<sup>S</sup> ≥ 12,500,000, i.e. 2<sup>S</sup> ≥ 190.7. 2<sup>7</sup> = 128 is too small, 2<sup>8</sup> = 256 works. So <b>S = 8</b>, giving a maximum window of 65,535 × 256 = 16,776,960 bytes.", "Numerical: window needed and scale factor")
+ example("The bandwidth of a TCP connection is 1,048,560 bits per second. (a) Above what RTT is the window-scale option needed? (b) What is the largest window with scaling?<br>"
          "(a) The plain window is enough while 65,535 bytes covers one RTT of data: RTT = 65,535 × 8 ÷ 1,048,560 = 524,280 ÷ 1,048,560 = <b>0.5 s = 500 ms</b>. Beyond 500 ms, scaling is needed.<br>"
          "(b) 65,535 × 2<sup>14</sup> ≈ <b>2<sup>30</sup> bytes</b>.", "Numerical: when is scaling needed? (GATE 2015)")
+ trap("Sequence numbers count <b>bytes</b>, not segments. HLEN counts <b>4-byte words</b> (HLEN = 8 means 32 bytes). The window field counts <b>bytes</b>. "
       "The acknowledgement number is the <b>next</b> byte expected, not the last byte received. "
       "MSS is the <b>data</b> size only and is announced only in SYN segments. The largest scale shift is <b>14</b>, not 16. "
       "TCP header minimum is <b>20 bytes</b>, maximum <b>60</b>; options up to 40.")
+ key("TCP: RFC 793 (now 9293), IP protocol <b>6</b>; connection-oriented, reliable, <b>byte-stream</b>, full-duplex, point-to-point (no multicast), flow + error + congestion control. "
      "Header <b>20–60 bytes</b>; seq and ack numbers <b>32 bits</b>; HLEN 4 bits × 4; window 16 bits (max 65,535 bytes); checksum mandatory; urgent pointer valid with URG. "
      "Six classic flags <b>URG ACK PSH RST SYN FIN</b> (+ CWR, ECE). Options: MSS (default 536, Ethernet 1460), window scale (shift ≤ 14, max ≈ 2<sup>30</sup> B), SACK, timestamps (PAWS). "
      "Seq number = first byte of the segment; ack = next byte expected (cumulative). Wrap-around time = 2<sup>32</sup> × 8 / rate (34 s at 1 Gbps). Throughput ≤ window / RTT.", "Most likely to be asked")
)),

S("n-tcpconn", "TCP Connection Management: Handshake, Close and States", (
plain("Before sending data, both TCP ends must agree to talk and tell each other their starting sequence numbers. This takes <b>three segments</b>: the <b>three-way handshake</b>. At the end, each direction is closed separately, usually with <b>four segments</b>.",
      "The side that opens first (normally the client) does an <b>active open</b>; the server, which was waiting, does a <b>passive open</b>.",
      analogy="Starting a phone call: 'Hello, can you hear me?' (SYN) — 'Yes, I can hear you; can you hear me?' (SYN + ACK) — 'Yes!' (ACK). Only then does the real talk start.")
+ h("The three-way handshake")
+ ol("<b>SYN</b>: the client sends a segment with SYN = 1 and its random ISN, say seq = x. It carries no data but <b>uses up one sequence number</b>. Client state: SYN-SENT.",
     "<b>SYN + ACK</b>: the server replies with SYN = 1, ACK = 1, its own ISN seq = y, and ack = x + 1. It also uses one sequence number. Server state: SYN-RCVD.",
     "<b>ACK</b>: the client sends ACK = 1, seq = x + 1, ack = y + 1. A pure ACK uses <b>no</b> sequence number (it may even carry data). Both sides are now ESTABLISHED.")
+ HANDSHAKE_SVG
+ h("Which segments use up a sequence number?")
+ table(["Segment", "Consumes a sequence number?", "Reason"],
  ["SYN (or SYN + ACK)", "<b>Yes, one</b>", "So that it can be acknowledged"],
  ["FIN (or FIN + ACK)", "<b>Yes, one</b> (even with no data)", "So that it can be acknowledged"],
  ["Pure ACK (no data)", "<b>No</b>", "ACKs are never acknowledged"],
  ["Data segment with n bytes", "n", "One per byte"],
  ["RST", "No", "Ends the connection at once"])
+ example("Client ISN = 8,000, server ISN = 15,000. The client sends 2,000 bytes in two 1,000-byte segments; the server replies with 2,000 bytes; then the client closes. Fill in every seq and ack.<br>"
          "1. Client → SYN: seq = <b>8,000</b>.<br>"
          "2. Server → SYN + ACK: seq = <b>15,000</b>, ack = <b>8,001</b>.<br>"
          "3. Client → ACK: seq = <b>8,001</b>, ack = <b>15,001</b> (no data, so the next data byte is still 8,001).<br>"
          "4. Client → data: seq = <b>8,001</b> (bytes 8,001–9,000), ack = 15,001.<br>"
          "5. Client → data: seq = <b>9,001</b> (bytes 9,001–10,000), ack = 15,001.<br>"
          "6. Server → data + ACK: seq = <b>15,001</b> (bytes 15,001–17,000), ack = <b>10,001</b>.<br>"
          "7. Client → ACK: seq = 10,001, ack = <b>17,001</b>.<br>"
          "8. Client → FIN: seq = <b>10,001</b>, ack = 17,001 (FIN uses number 10,001).<br>"
          "9. Server → FIN + ACK: seq = <b>17,001</b>, ack = <b>10,002</b>.<br>"
          "10. Client → ACK: seq = <b>10,002</b>, ack = <b>17,002</b>.", "Numerical: sequence and acknowledgement numbers through a whole connection")
+ h("Why three segments and a random ISN?")
+ ul("Each side must tell its ISN <b>and</b> hear that the other side received it. With only two segments, the server's ISN would never be confirmed, and an <b>old duplicate SYN</b> delayed in the network could open a false connection.",
     "The ISN is chosen randomly (RFC 6528: a clock plus a secret hash). RFC 793 suggested a clock that ticks every <b>4 µs</b>. A random ISN keeps segments of an old connection from fitting into a new one and makes it hard for an attacker to guess numbers and inject data.",
     "<b>Simultaneous open</b>: if both sides send SYN at the same time, each goes SYN-SENT → SYN-RCVD → ESTABLISHED, and <b>four</b> segments are exchanged. Only one connection is created.")
+ h("Closing the connection")
+ ul("<b>Four-way close</b> (most common): A sends <b>FIN</b> → B sends <b>ACK</b> → (B may keep sending data) → B sends <b>FIN</b> → A sends <b>ACK</b>.",
     "<b>Three-way close</b>: if B has nothing more to send, it combines its ACK and FIN into one <b>FIN + ACK</b>, so FIN, FIN + ACK, ACK.",
     "<b>Half-close</b>: after A's FIN is acknowledged, A can no longer send but can still <b>receive</b>. Example: a client sends all the numbers to be sorted, closes its sending side, and then waits for the sorted list.",
     "<b>Abort with RST</b>: either side can send RST to drop the connection at once; buffered data is thrown away. A host also answers a SYN to a closed port with RST.")
+ h("TIME-WAIT and 2MSL")
+ p("The side that closes <b>first</b> (the <b>active closer</b>, usually the client) sends the last ACK and then waits in the <b>TIME-WAIT</b> state for <b>2 × MSL</b> before it fully closes. MSL (Maximum Segment Lifetime) is <b>2 minutes</b> in RFC 793, so 2MSL = 4 minutes; real systems use less (Linux keeps TIME-WAIT for 60 s; many stacks use an MSL of 30 s to 1 min).")
+ ol("<b>The last ACK may be lost.</b> Then the other side resends its FIN, and the closer must still be around to ACK it again.",
     "<b>Old duplicate segments must die.</b> Waiting 2MSL makes sure no delayed segment of this connection can turn up inside a new connection that uses the same four values (the same 4-tuple).")
+ h("The 11 TCP states")
+ table(["State", "Meaning", "Who passes through it"],
  ["<b>CLOSED</b>", "No connection", "Both, at start and end"],
  ["<b>LISTEN</b>", "Waiting for a SYN (after a passive open)", "Server"],
  ["<b>SYN-SENT</b>", "SYN sent, waiting for SYN + ACK", "Client"],
  ["<b>SYN-RCVD</b>", "SYN received and SYN + ACK sent, waiting for the final ACK (a <b>half-open</b> connection)", "Server"],
  ["<b>ESTABLISHED</b>", "Connection open; data flows", "Both"],
  ["<b>FIN-WAIT-1</b>", "Own FIN sent, waiting for its ACK", "Active closer"],
  ["<b>FIN-WAIT-2</b>", "Own FIN acknowledged, waiting for the other side's FIN (half-closed)", "Active closer"],
  ["<b>CLOSE-WAIT</b>", "FIN received and ACKed; waiting for own application to close", "Passive closer"],
  ["<b>LAST-ACK</b>", "Own FIN sent after CLOSE-WAIT; waiting for the last ACK", "Passive closer"],
  ["<b>CLOSING</b>", "Both sent FIN at the same time (simultaneous close); waiting for ACK", "Both, rarely"],
  ["<b>TIME-WAIT</b>", "Waiting 2MSL after the final ACK", "Active closer"])
+ table(["Typical path", "States in order"],
  ["Client (active open, active close)", "CLOSED → SYN-SENT → ESTABLISHED → FIN-WAIT-1 → FIN-WAIT-2 → <b>TIME-WAIT</b> → CLOSED"],
  ["Server (passive open, passive close)", "CLOSED → LISTEN → SYN-RCVD → ESTABLISHED → <b>CLOSE-WAIT</b> → LAST-ACK → CLOSED"])
+ h("SYN flooding and SYN cookies")
+ ul("<b>SYN flood</b> (a denial-of-service attack): the attacker sends huge numbers of SYNs, usually from <b>spoofed</b> (fake) source addresses. The server replies with SYN + ACK, keeps a record of each half-open connection in SYN-RCVD, and waits for ACKs that never come. Its backlog queue fills up and real clients are refused. (More attacks in section [[n-attacks]].)",
     "<b>SYN cookies</b>: the server keeps <b>no state</b> after the SYN. It encodes the connection details (addresses, ports, MSS, a time counter) into its own ISN with a secret hash. Only when a real ACK comes back with ack = cookie + 1 does it rebuild the details and create the connection.",
     "Other defences: a larger backlog queue, a shorter SYN-RCVD timeout, recycling the oldest half-open entry, firewalls and SYN proxies, rate limiting. SCTP avoids the problem by design with its four-way cookie handshake (section [[n-qos]]).")
+ trap("The <b>SYN and FIN each use one sequence number</b>, a pure ACK uses none — so after SYN with seq x, the first data byte is x + 1. "
       "TIME-WAIT is entered by the side that closes <b>first</b> (active closer), not by the server in general; CLOSE-WAIT is on the <b>passive</b> closer. "
       "TIME-WAIT lasts <b>2MSL</b>, not MSL. A half-open connection (SYN-RCVD) is what a SYN flood exhausts. "
       "Connection set-up takes 3 segments, normal close takes <b>4</b> (3 if FIN and ACK are combined). TCP has <b>11</b> states.")
+ key("Three-way handshake: <b>SYN (seq = x) → SYN + ACK (seq = y, ack = x + 1) → ACK (seq = x + 1, ack = y + 1)</b>. SYN and FIN consume one sequence number each; pure ACK none. "
      "Client: active open; server: passive open (LISTEN). Close: FIN, ACK, FIN, ACK (four-way) or FIN, FIN + ACK, ACK; <b>half-close</b> allowed; RST aborts. "
      "<b>TIME-WAIT = 2MSL</b> on the active closer (MSL 2 min per RFC 793), to re-ACK a lost FIN and let old duplicates expire. 11 states: CLOSED, LISTEN, SYN-SENT, SYN-RCVD, ESTABLISHED, FIN-WAIT-1/2, CLOSE-WAIT, LAST-ACK, CLOSING, TIME-WAIT. "
      "SYN flood fills the half-open (SYN-RCVD) queue; defence <b>SYN cookies</b> (state encoded in the server's ISN).", "Most likely to be asked")
)),

S("n-tcpflow", "TCP Flow Control, Error Control and Timers", (
plain("<b>Flow control</b> stops a fast sender from drowning a slow receiver. The receiver tells the sender, in every segment, how much free buffer space it has: the <b>receive window (rwnd)</b>. The sender never has more unacknowledged bytes in flight than that.",
      "<b>Error control</b> makes sure every byte arrives correctly: a checksum to detect damage, acknowledgements to confirm arrival, and timers and duplicate ACKs to trigger resending. Four <b>timers</b> keep the connection healthy.",
      analogy="You are pouring tea into your friend's cup. The friend keeps saying 'room for three more spoons… two… stop!'. That running count is rwnd. If your friend says nothing for too long, you ask 'did you get that?' — that is the retransmission timer.")
+ h("The receive window")
+ ul("<b>rwnd = receive buffer size − (last byte received − last byte read by the application)</b> = the free space in the buffer.",
     "Sender rule: <b>last byte sent − last byte acknowledged ≤ rwnd</b>. With congestion control the sender's real limit is <b>window = min(rwnd, cwnd)</b> (section [[n-congestion]]).",
     "The window <b>opens</b> (right edge moves right) when the application reads data, and <b>closes</b> (left edge moves right) when ACKs arrive. <b>Shrinking</b> it (moving the right edge left) is strongly discouraged.",
     "If rwnd = 0 the sender must stop. It starts the <b>persist timer</b> and sends small <b>window probes</b> (1 byte) so that a lost 'window open again' message cannot cause a deadlock.")
+ example("Receiver buffer = 4,000 bytes. 3,000 bytes have arrived and the application has read 1,000 of them. rwnd = 4,000 − (3,000 − 1,000) = <b>2,000 bytes</b>.<br>"
          "Sender view: it has sent bytes 201–1,000. An ACK arrives with ack = 601 and rwnd = 1,000. The sender may now have bytes 601 to 601 + 1,000 − 1 = <b>1,600</b> outstanding. Bytes up to 1,000 are already sent, so it can send <b>600 more bytes</b> (1,001–1,600).", "Numerical: receive window")
+ h("Silly window syndrome")
+ p("If data is sent in tiny pieces, most of each packet is header. Sending 1 byte needs a 20-byte TCP header and a 20-byte IP header: 41 bytes on the wire for 1 useful byte, an efficiency of 1/41 ≈ <b>2.4%</b>. This waste is the <b>silly window syndrome</b>. It can start at either end:")
+ table(["Cause", "Fix", "How the fix works"],
  ["<b>Sending</b> application produces data very slowly (1 byte at a time, e.g. typing in Telnet)", "<b>Nagle's algorithm</b> (sender side)", "Send the first piece at once. After that, keep collecting data until either an ACK arrives or a full MSS is ready, then send. Turned off (TCP_NODELAY) for interactive games and SSH"],
  ["<b>Receiving</b> application reads very slowly, so the receiver keeps advertising tiny windows", "<b>Clark's solution</b> (receiver side)", "Advertise a window of 0 until there is room for a full MSS or half the buffer is free"],
  ["Same", "<b>Delayed acknowledgement</b> (receiver side)", "Hold back the ACK for a while (at most 500 ms; typically 200 ms, and at least every second full segment), so the window has grown when the ACK goes"])
+ h("Error control")
+ ul("<b>Checksum</b> in every segment; a damaged segment is simply discarded (and later resent).",
     "<b>Cumulative acknowledgements</b>: ack = n means 'all bytes before n received'. TCP has <b>no negative acknowledgement (NAK)</b>.",
     "<b>Selective acknowledgement (SACK)</b> option: reports blocks received beyond a gap.",
     "Out-of-order segments are <b>kept</b> (buffered) by the receiver, not thrown away; only the missing piece is resent. So TCP is a mix: cumulative ACKs like Go-Back-N, but buffering and single retransmission like Selective Repeat (section [[n-flow]]).",
     "Duplicate segments are recognised by their sequence numbers and discarded.")
+ h("When does the receiver send an ACK? (RFC 5681 / Forouzan's rules)")
+ table(["Event at receiver", "Action"],
  ["In-order segment arrives, earlier data all ACKed", "<b>Delay</b> the ACK up to 500 ms waiting for another segment"],
  ["In-order segment arrives while one ACK is already delayed", "Send one <b>cumulative ACK at once</b> (ACK every 2 segments)"],
  ["<b>Out-of-order</b> segment (a gap is detected)", "Send a <b>duplicate ACK</b> at once, repeating the next expected byte"],
  ["A segment fills the gap", "ACK at once"],
  ["Duplicate segment", "ACK at once (the ACK may have been lost)"])
+ h("Fast retransmit")
+ p("Waiting for a timeout is slow. If the sender receives <b>three duplicate ACKs</b> (that is, four ACKs with the same number), it assumes the segment starting at that number is lost and resends it <b>at once</b>, without waiting for the timer. This is <b>fast retransmit</b>.")
+ example("The sender sends segments 1 to 6 (1,000 bytes each, segment k starts at byte 1,000(k − 1) + 1). Segment 3 (bytes 2,001–3,000) is lost.<br>"
          "Segment 1 → ACK 1,001. Segment 2 → ACK 2,001. Segment 4 → ACK 2,001 (duplicate 1). Segment 5 → ACK 2,001 (duplicate 2). Segment 6 → ACK 2,001 (duplicate 3).<br>"
          "On the <b>third duplicate</b>, the sender resends segment 3 immediately. The receiver already holds 4, 5 and 6, so its next ACK is <b>6,001</b>, acknowledging everything at once.", "Worked example: fast retransmit")
+ h("The four TCP timers")
+ table(["Timer", "Purpose", "Typical value"],
  ["<b>Retransmission</b> (RTO)", "Resend a segment if its ACK does not arrive in time", "Calculated from RTT (below); RFC 6298 initial RTO = 1 s (older RFC 2988: 3 s); doubles after every timeout"],
  ["<b>Persist</b>", "After a zero window, send window probes so that a lost window update cannot deadlock both sides", "Starts at RTO; backs off to about 60 s"],
  ["<b>Keepalive</b>", "Check whether an idle peer is still alive (crashed client)", "Commonly 2 hours idle, then 10 probes 75 s apart"],
  ["<b>TIME-WAIT</b>", "Hold the closed connection for 2MSL (section [[n-tcpconn]])", "2 × MSL (RFC: 4 min; Linux 60 s)"])
+ p("Some books add the <b>delayed-ACK timer</b> (≤ 500 ms) as a fifth.")
+ h("Estimating the RTT and setting the timeout")
+ p("The retransmission timeout must be a little longer than the round-trip time (RTT), but the RTT keeps changing. TCP measures a <b>sample RTT</b> (the time from sending a segment to receiving its ACK) and smooths it.")
+ table(["Method", "Formulas", "Typical constants"],
  ["<b>Original</b> (RFC 793)", "SRTT = α × SRTT + (1 − α) × sample<br>RTO = β × SRTT", "α = 0.8 to 0.9 (Kurose uses 0.875), β = 2"],
  ["<b>Jacobson / Karels</b> (RFC 6298, used today)", "First sample R: SRTT = R, RTTVAR = R / 2<br>Later: RTTVAR = (1 − β) × RTTVAR + β × |SRTT − R|<br>SRTT = (1 − α) × SRTT + α × R<br><b>RTO = SRTT + 4 × RTTVAR</b>", "α = 1/8, β = 1/4 (here α and β weight the <b>new</b> sample)"])
+ example("α = 0.9, initial estimate SRTT = 30 ms, samples 26, 32 and 24 ms. Use SRTT = 0.9 × SRTT + 0.1 × sample.<br>"
          "After 26: 0.9 × 30 + 0.1 × 26 = 27 + 2.6 = <b>29.6 ms</b>.<br>"
          "After 32: 0.9 × 29.6 + 3.2 = 26.64 + 3.2 = <b>29.84 ms</b>.<br>"
          "After 24: 0.9 × 29.84 + 2.4 = 26.856 + 2.4 = <b>29.256 ms</b>.<br>"
          "RTO = 2 × 29.256 = <b>58.512 ms</b>.", "Numerical: original (EWMA) RTT estimate")
+ example("Jacobson's method, samples 100 ms, then 120 ms, then 80 ms.<br>"
          "Sample 1 (100): SRTT = <b>100</b>, RTTVAR = 100 / 2 = <b>50</b>, RTO = 100 + 4 × 50 = <b>300 ms</b>.<br>"
          "Sample 2 (120): RTTVAR = 0.75 × 50 + 0.25 × |100 − 120| = 37.5 + 5 = <b>42.5</b>; SRTT = 0.875 × 100 + 0.125 × 120 = 87.5 + 15 = <b>102.5</b>; RTO = 102.5 + 4 × 42.5 = <b>272.5 ms</b>.<br>"
          "Sample 3 (80): RTTVAR = 0.75 × 42.5 + 0.25 × |102.5 − 80| = 31.875 + 5.625 = <b>37.5</b>; SRTT = 0.875 × 102.5 + 0.125 × 80 = 89.6875 + 10 = <b>99.6875</b>; RTO = 99.6875 + 150 = <b>249.6875 ms ≈ 249.7 ms</b>.", "Numerical: Jacobson's RTT and RTO")
+ note("Order of updates: RFC 6298 updates RTTVAR first, using the <b>old</b> SRTT (as above). Forouzan updates SRTT first and uses the <b>new</b> SRTT in |SRTT − R|; for sample 2 that gives RTTVAR = 0.75 × 50 + 0.25 × |102.5 − 120| = 41.875 and RTO = 102.5 + 167.5 = 270 ms. "
       "Follow whatever order the question states; if it says nothing, use the RFC order. RFC 6298 also rounds any RTO below 1 s up to 1 s; exam questions ignore this.")
+ h("Karn's algorithm")
+ ul("<b>Problem</b>: when a segment is resent and then an ACK arrives, TCP cannot tell whether the ACK is for the first copy or the second, so the sample RTT is ambiguous.",
     "<b>Rule 1</b>: do <b>not</b> use RTT samples from retransmitted segments. Update SRTT only from segments that were sent once.",
     "<b>Rule 2 (exponential back-off)</b>: every time the timer expires, <b>double</b> the RTO, and keep the doubled value until a non-retransmitted segment is acknowledged.")
+ example("RTO is 300 ms. A segment times out: RTO becomes <b>600 ms</b> and the segment is resent. It times out again: RTO = <b>1,200 ms</b>. The ACK then arrives — its RTT is <b>ignored</b> (Karn). "
          "The next new segment is sent with RTO still 1,200 ms; when its ACK arrives normally, that sample is used and RTO is computed again from the formula.", "Worked example: Karn's algorithm")
+ trap("rwnd is set by the <b>receiver</b> (flow control); cwnd by the <b>sender</b> (congestion control). Nagle's algorithm is on the <b>sender</b>; Clark's solution and delayed ACK are on the <b>receiver</b>. "
       "Fast retransmit needs <b>three duplicate ACKs</b> (the fourth identical ACK), not three ACKs in total. TCP has <b>no NAK</b>. "
       "Karn's algorithm <b>ignores</b> RTT samples of retransmitted segments and <b>doubles</b> RTO on timeout. Jacobson: RTO = SRTT + <b>4</b> × deviation, α = 1/8, β = 1/4. Keepalive (2 h) is not the persist timer (zero window).")
+ key("Flow control: <b>rwnd</b> = buffer − (received − read), advertised in the window field; sender window = <b>min(rwnd, cwnd)</b>; zero window → <b>persist timer</b> + window probes. "
      "Silly window syndrome: <b>Nagle</b> (sender), <b>Clark</b> + <b>delayed ACK</b> (receiver, ≤ 500 ms). Error control: checksum, cumulative ACK, SACK option, no NAK; out-of-order segments buffered; "
      "<b>fast retransmit on 3 duplicate ACKs</b>. Timers: retransmission, persist, keepalive (2 h), TIME-WAIT (2MSL). "
      "Jacobson: SRTT = 7/8 SRTT + 1/8 R, RTTVAR = 3/4 RTTVAR + 1/4 |SRTT − R|, <b>RTO = SRTT + 4 RTTVAR</b>; original RTO = 2 × SRTT. <b>Karn</b>: no samples from retransmissions; double RTO on each timeout.", "Most likely to be asked")
)),

S("n-congestion", "Congestion Control: Leaky Bucket, Token Bucket, Slow Start, Tahoe and Reno", (
plain("<b>Congestion</b> happens when more traffic is sent into the network than routers and links can carry. Router queues fill, packets wait longer, and then packets are dropped. Senders resend the lost packets, which adds even more load. In the worst case useful throughput falls almost to zero (<b>congestion collapse</b>, seen on the Internet in 1986).",
      "<b>Flow control</b> protects the <b>receiver</b>; <b>congestion control</b> protects the <b>network</b>. TCP does congestion control at the sender with a second window, the <b>congestion window (cwnd)</b>.",
      analogy="A highway at rush hour. If cars keep entering, everyone crawls. Traffic lights on the on-ramp (traffic shaping) let cars in at a steady rate; drivers who see brake lights ahead slow down on their own (TCP backing off).")
+ h("Effect of load")
+ ul("As the offered load approaches the network's capacity, <b>delay rises sharply</b> (queues grow) and <b>throughput levels off</b>.",
     "Beyond capacity, throughput <b>falls</b>: bandwidth is wasted on packets that are dropped later or resent without need.",
     "Two ways to handle it: <b>prevent</b> it (open loop) or <b>detect and remove</b> it (closed loop).")
+ table(["Open-loop (prevention) policies", "Closed-loop (removal) methods"],
  ["<b>Retransmission policy</b>: sensible timers so that resends do not add to congestion", "<b>Backpressure</b>: a congested router stops accepting from its upstream neighbour, and the pressure spreads hop by hop back to the source (only in virtual-circuit networks)"],
  ["<b>Window policy</b>: Selective Repeat is better than Go-Back-N (fewer needless resends)", "<b>Choke packet</b>: the congested router sends a warning packet <b>directly to the source</b> (old ICMP Source Quench, now deprecated)"],
  ["<b>Acknowledgement policy</b>: fewer ACKs (delayed, cumulative) mean less load", "<b>Implicit signalling</b>: the source guesses congestion from lost packets or rising delay — this is what TCP does"],
  ["<b>Discard policy</b>: drop less important packets first (e.g. in audio)", "<b>Explicit signalling</b>: routers mark packets (ECN; Frame Relay FECN/BECN) — backward (to the source) or forward (to the receiver)"],
  ["<b>Admission policy</b>: refuse a new flow (virtual circuit) if the network cannot carry it", ""])
+ h("Traffic shaping: leaky bucket")
+ p("A <b>leaky bucket</b> is a queue with a hole at the bottom. Packets may pour in in bursts, but they leave at a <b>fixed, constant rate</b>. If the bucket (queue) is full, arriving packets are <b>dropped</b>. It turns bursty traffic into smooth traffic.")
+ example("A host sends at 12 Mbps for 2 s, sends nothing for 5 s, then sends at 2 Mbps for 3 s. Total data = 12 × 2 + 0 × 5 + 2 × 3 = 24 + 0 + 6 = 30 Mbits in 10 s. "
          "A leaky bucket (big enough to hold the burst) sends it out at an even <b>30 ÷ 10 = 3 Mbps</b> for the whole 10 seconds.", "Numerical: leaky bucket (Forouzan)")
+ h("Traffic shaping: token bucket")
+ ul("Tokens drop into a bucket at a steady rate <b>r</b>; the bucket holds at most <b>C</b> (capacity) tokens. Each token allows one byte (or one packet) to be sent.",
     "If the host is idle, tokens pile up (up to C), so later it may send a <b>burst</b> at the full line speed <b>M</b> until the tokens run out. Then it can only send at rate r.",
     "Data that can be sent in time t ≤ <b>C + r t</b>.",
     "<b>Maximum burst time</b>: while bursting, tokens are used at M and added at r, so the bucket empties after <b>S = C ÷ (M − r)</b>. Data sent in the burst = M × S.",
     "A token bucket followed by a leaky bucket gives bursts that are limited <b>and</b> smoothed to a peak rate.")
+ example("Bucket capacity C = 250 KB, token rate r = 2 MB/s, maximum output rate M = 25 MB/s. Maximum burst time S = C ÷ (M − r) = 250 KB ÷ 23 MB/s = 250,000 ÷ 23,000,000 = <b>0.01087 s ≈ 10.9 ms (about 11 ms)</b>.", "Numerical: maximum burst time (Tanenbaum)")
+ example("A token bucket has capacity 1 megabyte, maximum output rate 20 megabytes per second, and tokens arrive at 10 megabytes per second. The bucket is full at the start. What is the minimum time to send 12 megabytes?<br>"
          "Burst: S = 1 ÷ (20 − 10) = <b>0.1 s</b>, during which 20 × 0.1 = <b>2 MB</b> are sent.<br>"
          "Remaining 12 − 2 = 10 MB go at the token rate: 10 ÷ 10 = <b>1 s</b>.<br>"
          "Total = 0.1 + 1 = <b>1.1 seconds</b>.", "Numerical: token bucket (GATE 2016)")
+ table(["Point", "Leaky bucket", "Token bucket"],
  ["Output rate", "Always constant", "Can burst up to M, average r"],
  ["Idle host", "Saves nothing", "Saves tokens (up to C) for a later burst"],
  ["When full", "Drops <b>packets</b>", "Drops <b>tokens</b> (packets wait or are dropped by policy)"],
  ["Flexibility", "Rigid", "More flexible; used more often"])
+ h("TCP congestion control: the two windows")
+ ul("<b>cwnd</b> (congestion window): kept by the <b>sender</b>, its estimate of what the network can carry. <b>Actual window = min(rwnd, cwnd)</b>.",
     "<b>ssthresh</b> (slow-start threshold): the cwnd value at which TCP switches from fast (exponential) to slow (linear) growth.",
     "Units: textbooks count cwnd in <b>MSS</b> (segments). Initial cwnd = <b>1 MSS</b> in textbooks; real stacks start with 2–4 MSS (RFC 3390) or <b>10 MSS</b> (RFC 6928). Initial ssthresh is 'arbitrarily high' (RFC 5681); questions give a value such as 16 MSS or 64 KB.")
+ table(["Phase", "Rule", "Growth"],
  ["<b>Slow start</b> (cwnd &lt; ssthresh)", "cwnd += 1 MSS for <b>every ACK</b>", "<b>Exponential</b>: doubles every RTT (1, 2, 4, 8 …). 'Slow' only because it starts from 1"],
  ["<b>Congestion avoidance</b> (cwnd ≥ ssthresh)", "cwnd += 1 MSS per RTT (MSS × MSS / cwnd per ACK)", "<b>Linear</b> (additive increase)"],
  ["<b>Timeout</b> (strong sign of congestion)", "ssthresh = cwnd / 2; <b>cwnd = 1 MSS</b>; slow start again", "Back to the bottom"],
  ["<b>3 duplicate ACKs</b> — TCP <b>Tahoe</b> (1988)", "Same as timeout: ssthresh = cwnd / 2, cwnd = 1", "Back to the bottom"],
  ["<b>3 duplicate ACKs</b> — TCP <b>Reno</b> (1990)", "<b>Fast retransmit + fast recovery</b>: ssthresh = cwnd / 2, cwnd = ssthresh (+ 3 MSS for the three segments that left), then congestion avoidance", "Halves — <b>multiplicative decrease</b>"])
+ note("Most exam questions use the simple rules: in slow start, cwnd doubles each RTT but <b>never jumps past ssthresh</b> (from 8 with ssthresh 10, the next value is 10, not 16); after 3 duplicate ACKs in Reno, cwnd = new ssthresh. Kurose and the RFC add 3 MSS during fast recovery (cwnd = ssthresh + 3) and 'deflate' it back to ssthresh when the new ACK arrives — the linear growth after that is the same.")
+ CWND_SVG
+ p("<b>Worked numerical.</b> Initial cwnd = 1 MSS, ssthresh = 16 MSS. A loss is detected in round 9. Give cwnd in each round (a) if the loss is a <b>timeout</b> (any TCP) or 3 duplicate ACKs in <b>Tahoe</b>, (b) if it is <b>3 duplicate ACKs in Reno</b>.")
+ table(["Round", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16"],
                  ["Timeout / Tahoe", "1", "2", "4", "8", "16", "17", "18", "19", "<b>20</b>", "1", "2", "4", "8", "10", "11", "12"],
                  ["Reno, 3 dup ACKs", "1", "2", "4", "8", "16", "17", "18", "19", "<b>20</b>", "10", "11", "12", "13", "14", "15", "16"],
                  ["ssthresh", "16", "16", "16", "16", "16", "16", "16", "16", "16", "10", "10", "10", "10", "10", "10", "10"])
+ example("Rounds 1–5: slow start doubles up to ssthresh 16. Rounds 6–9: congestion avoidance, +1 per round. In round 9 (cwnd = 20) the loss is found: new ssthresh = 20 / 2 = <b>10</b>.<br>"
          "(a) cwnd = 1 and slow start runs again: 1, 2, 4, 8, then <b>10</b> (capped at ssthresh, not 16), then 11, 12.<br>"
          "(b) Reno skips slow start: cwnd = 10, then 11, 12, … one per round.", "Numerical: cwnd round by round")
+ example("The congestion window is 32 KB when a timeout occurs. RTT = 100 ms and MSS = 2 KB. How long until the window is back to 32 KB?<br>"
          "New ssthresh = 32 / 2 = <b>16 KB</b>; cwnd = 1 MSS = <b>2 KB</b>.<br>"
          "Slow start: 2 → 4 → 8 → 16 KB: <b>3 RTTs</b>.<br>"
          "Congestion avoidance (+1 MSS = +2 KB per RTT): 16 → 18 → 20 → … → 32 KB: (32 − 16) / 2 = <b>8 RTTs</b>.<br>"
          "Total = 3 + 8 = <b>11 RTTs = 1,100 ms</b>.", "Numerical: time to recover after a timeout (GATE 2014)")
+ h("AIMD and its sawtooth")
+ ul("TCP Reno's behaviour in congestion avoidance is <b>AIMD</b>: <b>Additive Increase</b> (+1 MSS per RTT) and <b>Multiplicative Decrease</b> (halve on loss). The graph of cwnd looks like a <b>sawtooth</b>.",
     "AIMD is <b>fair</b>: two TCP flows sharing a bottleneck link move towards equal shares, because both add the same amount but the larger one loses more when halving.",
     "If loss always occurs at window W, cwnd swings between W/2 and W, so <b>average throughput ≈ 0.75 × W / RTT</b>.")
+ table(["Version", "On timeout", "On 3 duplicate ACKs", "Note"],
  ["<b>Tahoe</b> (1988)", "cwnd = 1, slow start", "cwnd = 1, slow start (fast retransmit only)", "Slow start, congestion avoidance, fast retransmit"],
  ["<b>Reno</b> (1990)", "cwnd = 1, slow start", "cwnd = cwnd / 2, <b>fast recovery</b>", "Adds fast recovery"],
  ["<b>NewReno</b>", "Same", "Stays in fast recovery until <b>all</b> lost segments in the window are repaired", "Better with several losses in one window"],
  ["<b>CUBIC</b>", "—", "—", "Default in Linux, Windows and macOS today; window grows as a cubic function of time"],
  ["<b>BBR</b> (Google, 2016)", "—", "—", "Models bottleneck bandwidth and RTT instead of reacting to loss"])
+ h("Help from routers: drop-tail, RED and ECN")
+ ul("<b>Drop-tail</b>: the simplest router queue — drop arriving packets only when the queue is full. Many flows lose packets at the same moment and all slow down together (<b>global synchronisation</b>).",
     "<b>RED (Random Early Detection)</b>: the router tracks the <b>average</b> queue length. Below a minimum threshold: no drops. Between the minimum and maximum thresholds: drop (or mark) packets with a probability that rises with the queue. Above the maximum: drop all. Flows slow down early and at different times.",
     "<b>ECN (Explicit Congestion Notification, RFC 3168)</b>: instead of dropping, the router sets the <b>CE (Congestion Experienced)</b> code in the 2 ECN bits of the IP header. The receiver echoes it with the TCP <b>ECE</b> flag; the sender reduces cwnd as if a loss had happened and replies with <b>CWR</b>. No packet is lost.",
     "<b>Choke packets</b>: the router tells the source directly (ICMP Source Quench, now deprecated, RFC 6633).")
+ trap("Slow start is <b>exponential</b>, not slow; congestion avoidance is <b>linear</b>. On a <b>timeout</b>, Reno also goes back to cwnd = 1 — only the <b>3-duplicate-ACK</b> case differs between Tahoe and Reno. "
       "ssthresh becomes <b>half of cwnd at the moment of loss</b>, not half of the old ssthresh. In slow start cwnd does not overshoot ssthresh. "
       "The token bucket allows <b>bursts</b>; the leaky bucket gives a <b>constant</b> rate. Burst time is C / (M − r), not C / M. Flow control ≠ congestion control.")
+ key("Open loop (prevention: retransmission, window, ACK, discard, admission policies) vs closed loop (backpressure, choke packet, implicit, explicit signalling). "
      "<b>Leaky bucket</b>: constant output, drops overflow. <b>Token bucket</b>: tokens at rate r, capacity C, bursts allowed; <b>max burst S = C / (M − r)</b>; data in time t ≤ C + rt. "
      "TCP: window = min(rwnd, cwnd). <b>Slow start</b>: +1 MSS per ACK, doubles per RTT until ssthresh. <b>Congestion avoidance</b>: +1 MSS per RTT. "
      "<b>Timeout</b>: ssthresh = cwnd/2, cwnd = 1. <b>3 dup ACKs</b>: Tahoe → cwnd = 1; <b>Reno → cwnd = ssthresh (+3), fast recovery</b>. AIMD sawtooth, fair; average ≈ 0.75 W/RTT. "
      "RED drops early by probability; ECN marks CE in IP, TCP flags ECE/CWR. Linux default today: CUBIC.", "Most likely to be asked")
)),

S("n-tcp-num", "TCP Numericals: Throughput, Windows and Transfer Time", (
plain("Almost every TCP numerical uses one idea: <b>TCP can send at most one window of data per round-trip time</b>. So throughput = window ÷ RTT, and to keep a link fully busy the window must cover the whole 'pipe' — the bandwidth–delay product. Slow-start questions just count how many RTTs it takes for the window to grow.",
      analogy="A conveyor belt between two buildings. The belt is as long as the round trip, and you may only put a fixed number of boxes (the window) on it before the first one comes back empty. More boxes or a shorter belt means more boxes delivered per minute.")
+ h("Formula sheet")
+ table(["What", "Formula"],
  ["Maximum throughput", "<b>window ÷ RTT</b> (and never more than the link bandwidth)"],
  ["Window for full use of a link", "<b>bandwidth × RTT</b> (the BDP), in bytes = bits ÷ 8"],
  ["Link utilisation", "window ÷ (bandwidth × RTT), capped at 1 (100%)"],
  ["Window-scale shift needed", "smallest S with 65,535 × 2<sup>S</sup> ≥ BDP (S ≤ 14)"],
  ["Sequence wrap-around time", "2<sup>32</sup> × 8 ÷ rate (bits per second)"],
  ["Sequence bits needed for lifetime T", "smallest n with 2<sup>n</sup> ≥ rate (bytes per second) × T"],
  ["RTTs for slow start to reach W (from 1)", "log<sub>2</sub> W; data sent in k RTTs = 2<sup>k</sup> − 1 segments"],
  ["Average throughput of AIMD", "0.75 × W ÷ RTT (W = window at which loss occurs)"],
  ["Throughput from loss rate L (Mathis)", "≈ 1.22 × MSS ÷ (RTT × √L)"],
  ["Efficiency of a segment", "data ÷ (data + headers); TCP/IPv4 headers = 40 bytes, UDP/IPv4 = 28"])
+ example("Window 64 KB (65,535 bytes), RTT 50 ms. Maximum throughput = 65,535 × 8 ÷ 0.05 = 10,485,600 bps ≈ <b>10.49 Mbps</b>. "
          "On a 1 Gbps link that is only 10.49 / 1,000 ≈ <b>1.05%</b> utilisation — which is why window scaling exists.", "Numerical 1: throughput limited by the window")
+ example("A 10 Mbps link, RTT 80 ms, window 65,535 bytes. Throughput = 65,535 × 8 ÷ 0.08 = 6,553,500 bps ≈ <b>6.55 Mbps</b>. Utilisation = 6.55 / 10 = <b>65.5%</b>. "
          "BDP = 10 × 10<sup>6</sup> × 0.08 = 800,000 bits = 100,000 bytes, which is larger than 65,535, so the window is the bottleneck.", "Numerical 2: utilisation")
+ example("A 10 Gbps link with RTT 20 ms. BDP = 10<sup>10</sup> × 0.02 = 2 × 10<sup>8</sup> bits = <b>25,000,000 bytes</b>. 25,000,000 ÷ 65,535 = 381.5, so we need 2<sup>S</sup> ≥ 381.5: 2<sup>8</sup> = 256 is too small, 2<sup>9</sup> = 512 works. "
          "<b>S = 9</b>; maximum window = 65,535 × 512 = 33,553,920 bytes. (Another case with 1 Gbps and RTT 100 ms is worked in section [[n-tcp]].)", "Numerical 3: window scale for a given BDP")
+ example("A link runs at 1 Gbps and segments may live for 120 s. How many bits must the sequence number have so that it does not wrap within the lifetime? "
          "Bytes sent in 120 s = 10<sup>9</sup> × 120 ÷ 8 = 1.5 × 10<sup>10</sup>. log<sub>2</sub>(1.5 × 10<sup>10</sup>) = 33.8, so <b>34 bits</b> are needed — TCP's 32 bits are not enough (hence PAWS timestamps). "
          "With 32 bits the wrap-around time is only 34.36 s.", "Numerical 4: sequence-number bits")
+ example("A file needs 31 segments. cwnd starts at 1 MSS, ssthresh is very large, no losses, RTT = 20 ms, transmission time ignored.<br>"
          "RTT 1: 1 segment (total 1). RTT 2: 2 (total 3). RTT 3: 4 (total 7). RTT 4: 8 (total 15). RTT 5: 16 (total <b>31</b>). So <b>5 RTTs</b> of data. "
          "Add 1 RTT for the handshake: <b>6 RTTs = 120 ms</b>.<br>"
          "Same idea, 40 segments, ssthresh = 8: cwnd per RTT = 1, 2, 4, 8 (total 15), then linear 9 (24), 10 (34), 11 (45 ≥ 40). <b>7 RTTs</b> of data.", "Numerical 5: transfer time with slow start")
+ example("ssthresh starts at 32 MSS, cwnd = 1. A timeout happens in round 8; three duplicate ACKs (TCP Reno) arrive in round 15. Find cwnd in round 17.<br>"
          "Rounds 1–6: 1, 2, 4, 8, 16, 32. Rounds 7–8: 33, <b>34</b>. Timeout in round 8 → ssthresh = 34 / 2 = <b>17</b>, cwnd = 1.<br>"
          "Rounds 9–15: 1, 2, 4, 8, 16, <b>17</b> (capped), <b>18</b>. 3 dup ACKs in round 15 → ssthresh = 18 / 2 = <b>9</b>, cwnd = 9.<br>"
          "Round 16: 9. Round 17: <b>10 MSS</b>. (With Tahoe, round 16 would be 1 and round 17 would be 2.)", "Numerical 6: cwnd after a timeout and a triple duplicate ACK")
+ example("A TCP Reno flow always loses a packet when cwnd reaches 40 segments of 1,500 bytes; RTT = 100 ms. Average throughput ≈ 0.75 × 40 × 1,500 × 8 ÷ 0.1 = <b>3.6 Mbps</b> (the window swings between 20 and 40).", "Numerical 7: average AIMD throughput")
+ example("To get 10 Gbps with MSS 1,500 bytes and RTT 100 ms, the window must hold 10<sup>10</sup> × 0.1 ÷ (1,500 × 8) ≈ <b>83,333 segments</b>. "
          "Using throughput = 1.22 × MSS ÷ (RTT × √L): √L = 1.22 × 12,000 ÷ (0.1 × 10<sup>10</sup>), so L ≈ <b>2.1 × 10<sup>−10</sup></b> — about one loss in 5 billion segments, which is unrealistic. This is why new TCP versions (CUBIC, BBR) were designed for fast links.", "Numerical 8: loss rate needed on a fast link (Kurose)")
+ example("1,000 bytes of application data. TCP/IPv4: 1,000 ÷ (1,000 + 20 + 20) = <b>96.2%</b>. UDP/IPv4: 1,000 ÷ (1,000 + 8 + 20) = <b>97.3%</b>.", "Numerical 9: header efficiency")
+ trap("Convert bytes to bits (× 8) before dividing by a bit rate. RTT is the <b>round trip</b> (2 × one-way delay) — if a question gives one-way propagation delay, double it. "
       "A window of '64 KB' in TCP questions usually means 65,535 bytes; follow the question's own value if it gives 65,536 or 64,000. "
       "Count the handshake RTT only if the question asks for total time from connection set-up. In slow start, the number of segments sent in k RTTs is 2<sup>k</sup> − 1, not 2<sup>k</sup>.")
+ key("Throughput = <b>window / RTT</b> (≤ bandwidth). Full utilisation needs window ≥ <b>BDP = bandwidth × RTT</b>. 65,535-byte window over RTT 100 ms ≈ 5.24 Mbps. "
      "Scale shift: smallest S with 65,535 × 2<sup>S</sup> ≥ BDP (≤ 14). Wrap-around = 2<sup>32</sup> × 8 / rate (≈ 34 s at 1 Gbps). Slow start: 1, 2, 4 … segments per RTT, 2<sup>k</sup> − 1 sent after k RTTs; reaching W takes log<sub>2</sub> W RTTs. "
      "After loss: ssthresh = cwnd/2; timeout → 1; Reno 3 dup ACKs → ssthresh. AIMD average ≈ 0.75 W/RTT. Header efficiency TCP 40 bytes, UDP 28 bytes of overhead on IPv4.", "Most likely to be asked")
)),

S("n-qos", "Quality of Service, SCTP and QUIC", (
plain("<b>Quality of Service (QoS)</b> means giving different kinds of traffic the treatment they need: a phone call needs low delay and steady timing, a file download needs every byte but can wait. The Internet by itself is <b>best effort</b> — it treats all packets the same — so QoS needs extra techniques.",
      "This section also covers two newer transport protocols: <b>SCTP</b>, a message-based reliable protocol used in telephone networks, and <b>QUIC</b>, the UDP-based protocol under HTTP/3.",
      analogy="An airport: business-class passengers have a separate queue (DiffServ class), an ambulance gets a green corridor booked in advance (IntServ reservation), and everyone else waits in the normal line (best effort).")
+ h("Flow characteristics (the four QoS parameters)")
+ table(["Parameter", "Meaning", "Who cares most"],
  ["<b>Reliability</b>", "No loss or corruption", "Email, file transfer, web, remote login: high. Audio, video: low (a few lost packets are fine)"],
  ["<b>Delay</b> (latency)", "Time from source to destination", "Phone calls, video calls, games: very sensitive. Email, file transfer: not sensitive"],
  ["<b>Jitter</b>", "<b>Variation</b> in delay between packets", "Audio and video: very sensitive (a playout buffer hides some)"],
  ["<b>Bandwidth</b>", "Bits per second needed", "Video: high. Email, remote login: low"])
+ p("For good VoIP quality, ITU-T G.114 recommends a <b>one-way delay below 150 ms</b>; jitter under about 30 ms and loss under 1% are common targets.")
+ h("Techniques to improve QoS")
+ table(["Technique", "Idea"],
  ["<b>Scheduling</b>", "<b>FIFO</b> (first in, first out — no QoS); <b>priority queuing</b> (high-priority queue always served first; low priority may <b>starve</b>); <b>weighted fair queuing</b> (queues served in turn, in proportion to their weights)"],
  ["<b>Traffic shaping</b>", "Leaky bucket and token bucket control the rate and burst size a source sends (section [[n-congestion]])"],
  ["<b>Admission control</b>", "A router or switch accepts a new flow only if it has the resources"],
  ["<b>Resource reservation</b>", "Bandwidth and buffers are booked in advance for a flow (IntServ / RSVP)"])
+ table(["Point", "Traffic shaping", "Traffic policing"],
  ["What it does", "<b>Delays</b> (buffers) excess packets so the output fits the agreed rate", "<b>Drops or re-marks</b> excess packets immediately"],
  ["Output", "Smooth", "Bursty (just clipped)"],
  ["Where", "Usually at the sender or the network edge going out", "Usually at the ISP's ingress, checking what customers send"],
  ["Extra delay", "Yes (queueing)", "No"],
  ["Like", "A dam releasing water slowly", "A traffic police officer fining speeders"])
+ h("IntServ and DiffServ")
+ table(["Point", "IntServ (Integrated Services)", "DiffServ (Differentiated Services)"],
  ["Basis", "<b>Per flow</b>: each flow reserves resources", "<b>Per class</b>: packets are marked into a few classes"],
  ["Signalling", "<b>RSVP</b> (Resource Reservation Protocol, IP protocol 46): sender sends <b>PATH</b>, the <b>receiver</b> replies with <b>RESV</b> (receiver-initiated); reservations are <b>soft state</b> and must be refreshed", "None; the marking is in each packet"],
  ["Marking", "—", "<b>DSCP</b>: the first <b>6 bits</b> of the old IPv4 ToS byte (IPv6 Traffic Class); the last 2 bits are ECN. 64 code points"],
  ["Service types", "<b>Guaranteed</b> service (hard delay bound) and <b>controlled-load</b> service (like a lightly loaded network)", "Per-Hop Behaviours: <b>Default</b> (best effort, DSCP 0), <b>EF</b> — Expedited Forwarding (DSCP <b>46</b>, voice), <b>AF</b> — Assured Forwarding (4 classes × 3 drop levels, AF11–AF43), Class Selector CS0–CS7"],
  ["Router state", "Every router keeps state for every flow", "Core routers keep no per-flow state"],
  ["Scalability", "<b>Poor</b> — not used across the Internet", "<b>Good</b> — widely used in ISP and enterprise networks"])
+ h("SCTP — Stream Control Transmission Protocol")
+ p("SCTP (RFC 2960 in 2000, now <b>RFC 9260</b>; IP protocol <b>132</b>) was designed by the IETF SIGTRAN group to carry <b>telephone signalling</b> (SS7) over IP. It combines the best of UDP and TCP: <b>message-oriented like UDP, reliable and congestion-controlled like TCP</b>.")
+ table(["Feature", "Meaning"],
  ["<b>Message-oriented</b>", "Keeps message boundaries (TCP does not)"],
  ["<b>Multi-streaming</b>", "One association carries several independent streams. A lost message blocks only its own stream — no <b>head-of-line blocking</b> of the others"],
  ["<b>Multi-homing</b>", "Each end can have <b>several IP addresses</b>; if the primary path fails, traffic moves to another (fault tolerance)"],
  ["Connection name", "An <b>association</b>"],
  ["<b>Four-way handshake</b>", "<b>INIT → INIT-ACK</b> (carries a signed <b>state cookie</b>) <b>→ COOKIE-ECHO → COOKIE-ACK</b>. The server keeps no state until COOKIE-ECHO, so SYN-flood-style attacks fail"],
  ["Close", "Three-way: SHUTDOWN → SHUTDOWN-ACK → SHUTDOWN-COMPLETE. <b>No half-close</b>"],
  ["Packet", "12-byte common header (ports, 32-bit <b>verification tag</b>, checksum) followed by <b>chunks</b> (control and DATA chunks)"],
  ["Numbering", "<b>TSN</b> (Transmission Sequence Number) per DATA chunk for reliability; <b>stream identifier</b> and <b>stream sequence number</b> for order inside a stream"],
  ["Checksum", "32-bit <b>CRC-32c</b> (stronger than TCP's 16-bit checksum)"],
  ["Used in", "Telephone signalling over IP, the 4G/5G mobile core (S1-AP, NGAP), WebRTC data channels (SCTP over DTLS)"])
+ h("QUIC")
+ ul("Designed at <b>Google</b> (2012), standardised by the IETF as <b>RFC 9000 (May 2021)</b>. Name originally 'Quick UDP Internet Connections'; now just QUIC.",
     "Runs on top of <b>UDP</b> (usually port <b>443</b>), in the application's user space rather than the operating-system kernel, so it can be updated quickly.",
     "Gives reliable, ordered, congestion-controlled <b>streams</b>, like TCP, but each stream is independent: one lost packet does not stall the others (no transport-level head-of-line blocking).",
     "Encryption is built in with <b>TLS 1.3</b>: connection set-up and security handshake together take <b>1 RTT</b>, and a returning client can send data in <b>0 RTT</b> (TCP + TLS 1.2 needs 3 RTTs before data).",
     "Uses a <b>connection ID</b> instead of the 4-tuple, so a call or download survives a change of IP address (Wi-Fi to mobile data).",
     "<b>HTTP/3</b> (RFC 9114, 2022) runs over QUIC (section [[n-http]]).")
+ h("TCP vs UDP vs SCTP vs QUIC")
+ table(["Feature", "UDP", "TCP", "SCTP", "QUIC"],
  ["Runs over", "IP (17)", "IP (6)", "IP (132)", "UDP (443)"],
  ["Connection", "None", "Connection (3-way)", "Association (4-way, cookie)", "Connection (1-RTT, 0-RTT resume)"],
  ["Reliable / ordered", "No / no", "Yes / yes", "Yes / per stream (unordered option)", "Yes / per stream"],
  ["Unit", "Message", "Byte stream", "Message (chunks)", "Streams of bytes"],
  ["Multiple streams", "—", "No (one stream)", "<b>Yes</b>", "<b>Yes</b>"],
  ["Multi-homing", "No", "No", "<b>Yes</b>", "Connection migration"],
  ["Flow / congestion control", "No / no", "Yes / yes", "Yes / yes", "Yes / yes"],
  ["Header", "8 bytes", "20–60 bytes", "12-byte common header + chunks", "Variable, mostly encrypted"],
  ["Checksum", "16-bit, optional (IPv4)", "16-bit", "CRC-32c", "AEAD encryption tag"],
  ["Built-in security", "No", "No (add TLS)", "No (add DTLS)", "<b>Yes</b> (TLS 1.3)"],
  ["Half-close", "—", "Yes", "No", "Per stream"],
  ["Typical use", "DNS, VoIP, games, streaming", "Web, email, file transfer", "Telecom signalling, 4G/5G core", "HTTP/3, YouTube, Google services"])
+ trap("The four QoS parameters are <b>reliability, delay, jitter and bandwidth</b>; jitter is the <b>variation</b> of delay, not delay itself. "
       "RSVP reservations are made by the <b>receiver</b> (RESV), not the sender. DiffServ uses the 6-bit <b>DSCP</b>; EF = 46 is for voice. IntServ is per-flow (does not scale); DiffServ is per-class. "
       "SCTP's handshake has <b>four</b> messages and no half-close; its protocol number is <b>132</b>. QUIC runs over <b>UDP</b>, not TCP, and HTTP/3 uses it.")
+ key("QoS parameters: <b>reliability, delay, jitter, bandwidth</b>. Techniques: scheduling (FIFO, priority, WFQ), shaping (leaky/token bucket), admission control, reservation. Shaping <b>delays</b> excess; policing <b>drops/re-marks</b>. "
      "<b>IntServ</b>: per-flow, <b>RSVP</b> (PATH from sender, RESV from receiver, soft state), guaranteed and controlled-load; poor scalability. <b>DiffServ</b>: per-class, 6-bit <b>DSCP</b>, PHBs Default, <b>EF (46)</b>, AF; scalable. "
      "<b>SCTP</b>: IP protocol 132, RFC 9260, message-oriented, reliable, <b>multi-streaming, multi-homing</b>, 4-way handshake INIT / INIT-ACK / COOKIE-ECHO / COOKIE-ACK, CRC-32c, no half-close. "
      "<b>QUIC</b>: RFC 9000 (2021), over <b>UDP 443</b>, TLS 1.3 built in, 1-RTT / 0-RTT, independent streams, connection IDs; carries <b>HTTP/3</b>.", "Most likely to be asked")
)),

]
