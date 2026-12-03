import math

from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 7 — Application Layer"
NAV = "Application Layer"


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


def _label(x1, y1, x2, y2, text, below=False, cls="d-sub"):
    """Text written along the middle of a line, just above (or below) it."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + (15 if below else -6)
    angle = math.degrees(math.atan((y2 - y1) / (x2 - x1)))
    return f'  <text class="{cls}" x="{mx:.0f}" y="{my:.0f}" text-anchor="middle" transform="rotate({angle:.1f} {mx:.0f} {my:.0f})">{text}</text>\n'


def _box(x, y, w, hgt, title, sub=None, accent=False):
    out = ""
    if accent:
        out += f'  <rect class="d-fill-accent" x="{x}" y="{y}" width="{w}" height="{hgt}" rx="8"/>'
    out += f'  <rect class="{"d-box-accent" if accent else "d-box"}" x="{x}" y="{y}" width="{w}" height="{hgt}" rx="8"/>'
    ty = y + (20 if sub else hgt / 2 + 5)
    out += f'<text class="d-label" x="{x + w / 2:.0f}" y="{ty:.0f}" text-anchor="middle">{title}</text>'
    if sub:
        out += f'<text class="d-sub" x="{x + w / 2:.0f}" y="{y + 38}" text-anchor="middle">{sub}</text>'
    return out + "\n"


def _dns_svg():
    out = ['<figure class="diagram">\n<svg viewBox="0 0 720 300" role="img" aria-label="Resolving www.example.com. '
           '1: the PC sends a recursive query to its local DNS server. 2 and 3: the local server asks a root server and is referred to the .com TLD server. '
           '4 and 5: it asks the .com server and is referred to example.com\'s authoritative server. 6 and 7: it asks the authoritative server and gets the A record. '
           '8: it returns the answer to the PC and caches it.">\n',
           _box(10, 125, 125, 50, "Your PC", "stub resolver"),
           _box(225, 125, 155, 50, "Local DNS server", "ISP, 8.8.8.8, 1.1.1.1", accent=True),
           _box(545, 15, 165, 50, "Root server", "13 identities, a–m"),
           _box(545, 125, 165, 50, "TLD server", ".com"),
           _box(545, 235, 165, 50, "Authoritative server", "ns1.example.com")]
    # PC <-> local
    out += [_arrow(135, 140, 225, 140, True), _label(135, 140, 225, 140, "1 query", cls="d-accent-text"),
            _arrow(225, 162, 135, 162, True), _label(225, 162, 135, 162, "8 answer", below=True, cls="d-accent-text")]
    # local <-> root, TLD, authoritative: numbers only, explained in the key below
    pairs = [((380, 126, 545, 36), "2", (545, 56, 380, 140), "3"),
             ((380, 143, 545, 143), "4", (545, 160, 380, 160), "5"),
             ((380, 164, 545, 252), "6", (545, 270, 380, 178), "7")]
    for q, qn, r, rn in pairs:
        out += [_arrow(*q), _label(*q, qn, cls="d-label"), _arrow(*r), _label(*r, rn, below=True, cls="d-label")]
    for i, line in enumerate(["2, 4, 6: the same question (iterative)", "3: 'ask the .com TLD server'",
                              "5: 'ask ns1.example.com'", "7: answer — A 203.0.113.10", "1 and 8: recursive query and answer"]):
        out.append(f'  <text class="d-sub" x="10" y="{214 + i * 17}">{line}</text>\n')
    out.append('</svg>\n<figcaption>Looking up www.example.com with an empty cache: 8 messages. The PC asks once (recursive query); the local server does the legwork with iterative queries '
               'and gets referrals from the root and TLD servers before the authoritative server gives the answer. Next time, the answer comes straight from the local server\'s cache until its TTL expires.</figcaption>\n</figure>\n')
    return "".join(out)


def _email_svg():
    out = ['<figure class="diagram">\n<svg viewBox="0 0 760 230" role="img" aria-label="Email path. Alice\'s mail program pushes the message with SMTP on port 587 to her mail server. '
           'Her server pushes it with SMTP on port 25 to Bob\'s mail server, which stores it in Bob\'s mailbox. Bob\'s mail program pulls it with POP3 or IMAP.">\n',
           _box(10, 50, 130, 60, "Alice's MUA", "mail program"),
           _box(220, 50, 130, 60, "Alice's server", "MSA + MTA"),
           _box(430, 50, 130, 60, "Bob's server", "MTA + MDA, mailbox"),
           _box(620, 50, 130, 60, "Bob's MUA", "mail program"),
           _arrow(140, 80, 220, 80, True), _arrow(350, 80, 430, 80, True), _arrow(560, 80, 620, 80),
           '  <text class="d-accent-text" x="180" y="70" text-anchor="middle">SMTP</text><text class="d-sub" x="180" y="100" text-anchor="middle">587 / 465</text>\n',
           '  <text class="d-accent-text" x="390" y="70" text-anchor="middle">SMTP</text><text class="d-sub" x="390" y="100" text-anchor="middle">25</text>\n',
           '  <text class="d-label" x="590" y="70" text-anchor="middle">POP3</text><text class="d-label" x="590" y="100" text-anchor="middle">IMAP</text>\n',
           '  <path class="d-dash" d="M10 140H560"/><text class="d-accent-text" x="285" y="160" text-anchor="middle">push (sender starts the transfer)</text>\n',
           '  <path class="d-dash" d="M570 140H750"/><text class="d-label" x="660" y="160" text-anchor="middle">pull (receiver asks)</text>\n',
           '  <text class="d-sub" x="660" y="178" text-anchor="middle">POP3 110 / 995</text><text class="d-sub" x="660" y="194" text-anchor="middle">IMAP 143 / 993</text>\n',
           '  <text class="d-sub" x="10" y="210">Webmail: the browser talks HTTPS (443) to the mail server; the servers still use SMTP between themselves.</text>\n',
           '</svg>\n<figcaption>An email travels by SMTP <b>push</b> twice (client to its server, server to server) and is then <b>pulled</b> by the reader with POP3 or IMAP. '
           'SMTP cannot be used to fetch mail from a mailbox.</figcaption>\n</figure>\n']
    return "".join(out)


DNS_SVG = _dns_svg()
EMAIL_SVG = _email_svg()

SECTIONS = [

S("n-app", "Application Layer: Client–Server, P2P and the Socket API", (
plain("The <b>application layer</b> is where the programs we use live: the browser, email, file transfer, video calls. An <b>application-layer protocol</b> is the set of rules two such programs follow: what messages they send (request, reply), the format of each message, and what each field means.",
      "Applications do not deal with routing or bits on the wire. They hand data to the transport layer (TCP or UDP) through a <b>socket</b> and let the lower layers do the rest.",
      analogy="A restaurant. Customers (clients) come and order; the kitchen (server) is always open at a fixed address. In a potluck dinner (peer-to-peer), every guest both brings food and eats — there is no kitchen.")
+ h("Two ways to organise an application")
+ table(["Point", "Client–server", "Peer-to-peer (P2P)"],
  ["Roles", "Fixed: the <b>server</b> is always on, with a fixed IP address and well-known port; <b>clients</b> start the contact", "Every <b>peer</b> is both client and server"],
  ["Clients talk to each other?", "No, only to the server", "Yes, directly"],
  ["Scaling", "More clients need bigger servers or data centres", "<b>Self-scalable</b>: each new peer also adds upload capacity"],
  ["Cost and control", "Expensive servers, but easy to manage and secure", "Cheap, but hard to manage, secure and keep reliable (peers come and go)"],
  ["Examples", "Web (HTTP), email, FTP, DNS, online banking", "BitTorrent, early Skype, blockchain networks, IPFS"])
+ p("<b>Hybrid</b> systems mix both: a central server keeps an index or does login, and the data itself goes peer to peer (Napster's central index; many messaging and video-call apps).")
+ h("File distribution time: client–server vs P2P (Kurose)")
+ p("A server with upload rate u<sub>s</sub> must give a file of F bits to N peers. Peer i has upload rate u<sub>i</sub> and download rate d<sub>i</sub>; d<sub>min</sub> is the slowest download rate.")
+ table(["Model", "Minimum distribution time"],
  ["Client–server", "D<sub>cs</sub> = max( <b>N F / u<sub>s</sub></b> , F / d<sub>min</sub> ) — grows <b>linearly</b> with N"],
  ["P2P", "D<sub>P2P</sub> = max( F / u<sub>s</sub> , F / d<sub>min</sub> , <b>N F / (u<sub>s</sub> + Σ u<sub>i</sub>)</b> ) — grows very slowly with N"])
+ example("F = 1 GB = 8 Gbits, N = 100 peers, u<sub>s</sub> = 100 Mbps, every peer has u<sub>i</sub> = 10 Mbps and d<sub>i</sub> = 20 Mbps.<br>"
          "Client–server: N F / u<sub>s</sub> = 100 × 8 × 10<sup>9</sup> ÷ 10<sup>8</sup> = 8,000 s; F / d<sub>min</sub> = 8 × 10<sup>9</sup> ÷ 2 × 10<sup>7</sup> = 400 s. D<sub>cs</sub> = <b>8,000 s</b> (about 2.2 hours).<br>"
          "P2P: F / u<sub>s</sub> = 80 s; F / d<sub>min</sub> = 400 s; N F / (u<sub>s</sub> + N u<sub>i</sub>) = 8 × 10<sup>11</sup> ÷ (10<sup>8</sup> + 10<sup>9</sup>) = 727.3 s. D<sub>P2P</sub> = <b>727.3 s</b> (about 12 minutes) — 11 times faster.", "Numerical: distribution time")
+ h("BitTorrent in brief")
+ ul("The group of peers sharing one file is a <b>torrent</b> (swarm). The file is cut into <b>chunks</b> (typically 256 KB).",
     "A <b>tracker</b> keeps the list of peers in a torrent (newer clients also use a <b>DHT</b>, a distributed hash table based on Kademlia, instead).",
     "<b>Rarest first</b>: a peer asks first for the chunks that the fewest neighbours have, so rare chunks spread quickly.",
     "<b>Tit-for-tat</b>: a peer uploads to the 4 neighbours that send to it fastest (re-chosen every 10 s) plus one random '<b>optimistically unchoked</b>' peer (every 30 s), so newcomers get a chance.",
     "A peer with the whole file that stays to upload is a <b>seeder</b>; one still downloading is a <b>leecher</b>.")
+ h("What an application needs from the transport layer")
+ table(["Application", "Data loss allowed?", "Throughput", "Time-sensitive?", "Transport"],
  ["File transfer, email, web pages", "<b>No</b>", "Elastic (any)", "No", "TCP"],
  ["Real-time audio / video calls", "Some loss is fine", "Audio 5 kbps–1 Mbps, video 10 kbps–5 Mbps", "<b>Yes</b> (100s of ms)", "Usually UDP (RTP)"],
  ["Streaming stored video", "Some loss is fine", "As above", "Yes (a few seconds)", "TCP (HTTP-based)"],
  ["Interactive games", "Some loss is fine", "Few kbps and up", "<b>Yes</b> (100s of ms)", "UDP or TCP"],
  ["Text messaging", "<b>No</b>", "Elastic", "Yes and no", "TCP"])
+ p("Neither TCP nor UDP guarantees a throughput or a delay; applications cope by design. Security (encryption) is added on top of TCP with <b>TLS</b> (section [[n-tls]]).")
+ h("Processes and sockets")
+ ul("In every exchange the process that starts the contact is the <b>client</b>; the one that waits to be contacted is the <b>server</b> — even in P2P.",
     "A process is addressed by the <b>IP address of its host + port number</b> (section [[n-tl]]).",
     "A <b>socket</b> is the door between the application and the transport layer. The programmer controls everything above the socket and only a few settings (buffer sizes, MSS) below it.",
     "The <b>Berkeley sockets</b> API came with 4.2BSD Unix (1983); Windows has the same idea as <b>Winsock</b>.")
+ table(["Socket type", "Transport", "Use"],
  ["SOCK_STREAM", "TCP", "Reliable byte stream"],
  ["SOCK_DGRAM", "UDP", "Independent datagrams"],
  ["SOCK_RAW", "Directly over IP", "Tools such as ping and traceroute that build their own ICMP or IP packets"],
  ["SOCK_SEQPACKET", "SCTP (one option)", "Reliable messages"])
+ h("The sockets API calls")
+ table(["Call", "Used by", "What it does"],
  ["<b>socket()</b>", "Both", "Create a socket (choose family IPv4/IPv6 and type TCP/UDP); returns a descriptor"],
  ["<b>bind()</b>", "Server (client optional)", "Attach the socket to a local IP address and port, e.g. port 80"],
  ["<b>listen()</b>", "TCP server", "Mark the socket as passive (waiting for connections) and set the backlog queue length"],
  ["<b>accept()</b>", "TCP server", "<b>Block</b> until a client connects; returns a <b>new socket</b> for that connection. The listening socket stays open for others"],
  ["<b>connect()</b>", "TCP client", "Start the three-way handshake with the server's IP and port (the OS picks an ephemeral port)"],
  ["send() / recv() (write / read)", "TCP, both", "Send and receive bytes on a connected socket"],
  ["sendto() / recvfrom()", "UDP, both", "Send or receive one datagram, giving or learning the other side's address each time"],
  ["<b>close()</b>", "Both", "Release the socket; for TCP, starts the FIN exchange"])
+ table(["TCP server", "TCP client", "UDP server", "UDP client"],
  ["socket()", "socket()", "socket()", "socket()"],
  ["bind()", "—", "bind()", "—"],
  ["listen()", "—", "—", "—"],
  ["accept() (waits)", "connect() → handshake", "recvfrom() (waits)", "sendto()"],
  ["recv() / send()", "send() / recv()", "sendto() reply", "recvfrom()"],
  ["close()", "close()", "(stays open)", "close()"])
+ code("""# A tiny TCP echo server (Python)
import socket
srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   # TCP socket
srv.bind(("0.0.0.0", 5000))                               # local port 5000
srv.listen(5)                                             # backlog of 5
conn, addr = srv.accept()                                 # waits; new socket per client
data = conn.recv(1024)
conn.send(data)                                           # echo it back
conn.close()""")
+ h("Application-layer protocols at a glance")
+ table(["Protocol", "Job", "Transport and port", "Details"],
  ["HTTP / HTTPS", "Web pages and APIs", "TCP 80 / 443 (HTTP/3: UDP 443)", "Section [[n-http]]"],
  ["DNS", "Names to IP addresses", "UDP 53 (TCP 53 for zone transfers)", "Section [[n-dns]]"],
  ["SMTP, POP3, IMAP", "Sending and reading email", "TCP 25/587, 110, 143", "Section [[n-email]]"],
  ["FTP, TFTP, SSH, Telnet", "File transfer and remote login", "TCP 20/21, UDP 69, TCP 22, TCP 23", "Section [[n-ftp]]"],
  ["SNMP, NTP, LDAP, syslog", "Management, time, directory, logs", "UDP 161/162, UDP 123, TCP 389, UDP 514", "Section [[n-snmp]]"],
  ["DHCP", "Automatic IP configuration", "UDP 67/68", "Section [[n-arp]]"],
  ["SIP, RTP", "Voice and video calls", "5060/5061, dynamic UDP", "Section [[n-ports]]"])
+ trap("In P2P each peer is <b>both</b> client and server; 'client' simply means the side that starts a given exchange. "
       "<b>listen()</b> and <b>accept()</b> are only on the TCP <b>server</b>; <b>connect()</b> is on the client; UDP has no listen, accept or connect-handshake. accept() returns a <b>new</b> socket. "
       "DHCP and DNS are application-layer protocols even though they help the network layer.")
+ key("Client–server (always-on server, fixed address) vs <b>P2P</b> (peers are clients and servers; self-scalable) vs hybrid. D<sub>cs</sub> = max(NF/u<sub>s</sub>, F/d<sub>min</sub>); D<sub>P2P</sub> = max(F/u<sub>s</sub>, F/d<sub>min</sub>, NF/(u<sub>s</sub> + Σu<sub>i</sub>)). "
      "BitTorrent: torrent, chunks, tracker, <b>rarest first, tit-for-tat</b>. Process address = IP + port. Socket = interface between application and transport. "
      "Server calls <b>socket, bind, listen, accept</b>; client <b>socket, connect</b>; then send/recv, close. UDP: sendto/recvfrom. SOCK_STREAM = TCP, SOCK_DGRAM = UDP, SOCK_RAW = raw IP.", "Most likely to be asked")
)),

S("n-dns", "DNS — Domain Name System", (
plain("People remember names like <b>www.rcfltd.com</b>; computers need numbers like 203.0.113.10. <b>DNS</b> translates names into IP addresses (and back). It is a <b>distributed, hierarchical database</b> spread over millions of servers, plus the application-layer protocol used to query it.",
      "DNS was designed by <b>Paul Mockapetris</b> in 1983; the main standards are <b>RFC 1034 and RFC 1035</b> (1987). Before DNS, every computer used one central file, HOSTS.TXT, copied from SRI-NIC; the local <b>hosts file</b> (/etc/hosts, or C:\\Windows\\System32\\drivers\\etc\\hosts) still exists and is checked first.",
      analogy="DNS is the phone's contacts list for the whole Internet. You tap a name; the phone dials the number. No single person holds the whole list: each family keeps its own members, and a directory tells you which family to ask.")
+ h("What DNS provides")
+ ul("<b>Name to address</b> translation (A and AAAA records) — the main job.",
     "<b>Host aliasing</b>: a short or friendly name points to the real (canonical) name (CNAME).",
     "<b>Mail server aliasing</b>: which server accepts mail for a domain (MX).",
     "<b>Load distribution</b>: one name can have several IP addresses; the server rotates their order in each reply (round-robin DNS).",
     "<b>Reverse lookup</b>: IP address back to name (PTR).")
+ h("The name space")
+ ul("An <b>inverted tree</b>. The top is the <b>root</b>, with an empty label (written as a final dot).",
     "Each node has a <b>label</b> of up to <b>63 characters</b> (letters, digits, hyphen; not case-sensitive). The tree can be up to <b>127 levels</b> deep.",
     "A full name, read from the node up to the root, is a <b>domain name</b>; at most <b>255 bytes</b> (about 253 characters in text form).",
     "<b>FQDN</b> (Fully Qualified Domain Name) ends at the root: <b>www.example.com.</b> (the final dot). A <b>PQDN</b> (partially qualified) does not reach the root, e.g. 'mail', and the resolver adds a suffix.",
     "A <b>domain</b> is a subtree. A <b>zone</b> is the part a single server is responsible for (a domain minus the subdomains it has delegated).")
+ table(["Top-level domain type", "Examples", "Notes"],
  ["<b>gTLD</b> (generic)", ".com, .org, .net, .edu, .gov, .mil, .int, .info, .biz, .app", ".edu, .gov and .mil are for US bodies; ICANN has added more than a thousand new gTLDs since 2013"],
  ["<b>ccTLD</b> (country code, 2 letters, from ISO 3166)", "<b>.in</b> (India), .uk, .us, .jp, .cn", ".in is run by <b>NIXI</b> (National Internet Exchange of India) since 2005"],
  ["IDN ccTLD", "<b>.भारत</b> (India, in 22 Indian languages and scripts)", "Internationalised (non-Latin) names"],
  ["Infrastructure", "<b>.arpa</b>", "Used for reverse lookups (in-addr.arpa, ip6.arpa)"])
+ p("In India: <b>gov.in</b> names are given by <b>NIC</b> (National Informatics Centre); <b>ac.in / edu.in / res.in</b> by <b>ERNET India</b>; other .in names through NIXI-accredited registrars. Worldwide, <b>ICANN</b> (with its <b>IANA</b> function) manages the root zone and TLD assignments.")
+ h("Kinds of DNS server")
+ table(["Server", "Role"],
  ["<b>Root servers</b>", "Know the servers of every TLD. There are <b>13 root server identities</b>, named <b>a.root-servers.net to m.root-servers.net</b>, run by <b>12 organisations</b> (Verisign runs both A and J). Thanks to <b>anycast</b>, each identity has many copies: over 1,900 server instances worldwide, several of them in India"],
  ["<b>TLD servers</b>", "Know the authoritative servers for each domain under the TLD (Verisign for .com and .net; NIXI's operator for .in)"],
  ["<b>Authoritative servers</b>", "Hold the real records of a zone. A <b>primary</b> (master) server keeps the zone file; <b>secondary</b> (slave) servers copy it by <b>zone transfer</b> (AXFR full, IXFR incremental) over <b>TCP</b>"],
  ["<b>Local DNS server</b> (recursive resolver)", "Not part of the hierarchy. Your ISP's server, or public ones such as Google <b>8.8.8.8</b>, Cloudflare <b>1.1.1.1</b>, Quad9 9.9.9.9. Takes your question, does the search, <b>caches</b> answers"],
  ["Stub resolver", "The small DNS client inside your operating system"])
+ h("Recursive and iterative queries")
+ DNS_SVG
+ table(["Point", "Recursive query", "Iterative query"],
  ["Meaning", "'Give me the final answer' — the server asked must do all the work and reply with the answer or an error", "'Give me the answer or the best server to ask next' — the server replies with a <b>referral</b>"],
  ["Who does the work", "The server that was asked", "The client that asked"],
  ["Typical use", "PC → local DNS server", "Local DNS server → root, TLD, authoritative servers"],
  ["Load on root/TLD servers", "Would be heavy (so root servers do not offer recursion)", "Light"])
+ example("Resolving www.example.com with an empty cache, as in the figure: PC → local (1), local ↔ root (2, 3), local ↔ .com TLD (4, 5), local ↔ authoritative (6, 7), local → PC (8). "
          "Total = <b>8 messages</b>: 4 queries and 4 replies. Of these, <b>1 query is recursive</b> and <b>3 are iterative</b>. "
          "If the local server had the .com TLD server cached, steps 2 and 3 would be skipped (6 messages); if it had the final answer cached, only <b>2</b> messages (1 and 8) would be needed.", "Worked example: counting DNS messages")
+ h("Resource records")
+ p("Every DNS entry is a <b>resource record (RR)</b> with the fields <b>(Name, TTL, Class, Type, Value)</b>. Class is almost always <b>IN</b> (Internet).")
+ table(["Type (code)", "Name", "Value holds", "Example"],
  ["<b>A</b> (1)", "Address", "<b>IPv4</b> address of a host", "www.example.com. A 203.0.113.10"],
  ["<b>AAAA</b> (28)", "IPv6 address ('quad-A')", "<b>IPv6</b> address", "www.example.com. AAAA 2001:db8::10"],
  ["<b>CNAME</b> (5)", "Canonical name", "The real name an <b>alias</b> points to", "shop.example.com. CNAME example.myshopify.com."],
  ["<b>MX</b> (15)", "Mail exchanger", "<b>Mail server</b> name + a preference number; <b>lower number = tried first</b>", "example.com. MX 10 mail1.example.com."],
  ["<b>NS</b> (2)", "Name server", "Authoritative name server for the zone", "example.com. NS ns1.example.com."],
  ["<b>PTR</b> (12)", "Pointer", "Name for an IP address (<b>reverse</b> lookup)", "10.113.0.203.in-addr.arpa. PTR www.example.com."],
  ["<b>SOA</b> (6)", "Start of authority", "Primary server, admin email, <b>serial number</b>, refresh, retry, expire, minimum (negative-cache) TTL. One per zone, first record", "example.com. SOA ns1.example.com. admin.example.com. 2026120101 …"],
  ["<b>TXT</b> (16)", "Text", "Free text: <b>SPF, DKIM, DMARC</b> email policies, domain-ownership proofs", "example.com. TXT \"v=spf1 mx -all\""],
  ["<b>SRV</b> (33)", "Service", "Server for a service: priority, weight, <b>port</b>, target", "_sip._tcp.example.com. SRV 10 60 5060 sip.example.com."],
  ["CAA (257)", "Certification Authority Authorisation", "Which CAs may issue certificates for the domain", "example.com. CAA 0 issue \"letsencrypt.org\""],
  ["DNSKEY, RRSIG, DS, NSEC", "DNSSEC records", "Public keys, signatures, delegation signer, proof of non-existence", "—"],
  ["HINFO", "Host information", "CPU and OS type (rarely used now)", "—"])
+ h("DNS messages and transport")
+ ul("Query and reply use the <b>same format</b>: a <b>12-byte header</b> (16-bit identification, flags, and four counts), then Question, Answer, Authority and Additional sections.",
     "Important flags: <b>QR</b> (0 = query, 1 = response), <b>AA</b> (authoritative answer), <b>TC</b> (truncated), <b>RD</b> (recursion desired), <b>RA</b> (recursion available), RCODE (0 = no error, 3 = NXDOMAIN, name does not exist).",
     "DNS normally uses <b>UDP port 53</b>: one small question, one small answer, no handshake. Classic limit: <b>512 bytes</b> of DNS data per UDP message; <b>EDNS(0)</b> raises it (typically to 1,232–4,096 bytes).",
     "<b>TCP port 53</b> is used for <b>zone transfers</b> and when a reply is too big for UDP (the server sets TC = 1 and the client retries over TCP).",
     "Encrypted DNS: <b>DNS over TLS (DoT), TCP 853</b>; <b>DNS over HTTPS (DoH), TCP 443</b>.")
+ h("Caching and TTL")
+ ul("Every server caches answers for the record's <b>TTL</b> (time to live, in seconds). With TTL 3,600, an answer is reused for one hour and then thrown away.",
     "Local servers also cache the addresses of TLD servers, so root servers are rarely asked.",
     "<b>Negative caching</b>: 'this name does not exist' answers are cached too, for the SOA minimum TTL.",
     "Short TTL = changes spread quickly but more queries; long TTL = fewer queries but slow changes.",
     "Answers from a cache are <b>non-authoritative</b> (AA = 0).")
+ h("Reverse DNS")
+ example("To find the name for 203.0.113.25, reverse the four bytes and add in-addr.arpa: query the <b>PTR</b> record of <b>25.113.0.203.in-addr.arpa</b>. "
          "For IPv6, every hexadecimal digit (nibble) is reversed and separated by dots under <b>ip6.arpa</b>. Reverse lookups are used by mail servers (to check senders), logs and traceroute.", "Worked example: reverse lookup name")
+ p("<b>Dynamic DNS</b> (DDNS, RFC 2136) lets a DHCP server or host update records automatically when addresses change.")
+ h("DNS security")
+ table(["Threat", "What happens", "Defence"],
  ["<b>Cache poisoning</b> (DNS spoofing)", "An attacker sends a forged reply that reaches the resolver before the real one; the fake address is then cached and given to every user. The Kaminsky attack (2008) made this easy", "Random 16-bit query ID <b>and</b> random source port; <b>DNSSEC</b>"],
  ["<b>DNS amplification</b> (DDoS)", "Small queries with the victim's spoofed address go to <b>open resolvers</b>, which send large replies to the victim", "Close open resolvers, rate limiting, ingress filtering"],
  ["DNS hijacking", "Changing a domain's registration or a router's DNS setting to point users elsewhere", "Registrar lock, two-factor login, DNSSEC"],
  ["DNS tunnelling", "Hiding other traffic (data theft, malware control) inside DNS queries", "Monitoring unusual DNS traffic"],
  ["Typosquatting", "Registering look-alike names (gooogle.com)", "Brand monitoring, user awareness"])
+ ul("<b>DNSSEC</b> (DNS Security Extensions) adds <b>digital signatures</b> (RRSIG) to records, checked with public keys (DNSKEY) along a <b>chain of trust</b> from the root (root zone signed in 2010). It gives <b>origin authentication and integrity</b>, but <b>not confidentiality</b> — the queries are still readable. Confidentiality comes from DoT / DoH.",
     "Attacks in general: section [[n-attacks]].")
+ p("Tools: <b>nslookup</b> (Windows and Unix), <b>dig</b> and <b>host</b> (Unix) query DNS directly; <b>ipconfig /flushdns</b> clears the Windows cache (section [[n-snmp]]).")
+ trap("DNS uses <b>both</b> UDP and TCP on port 53 — UDP for ordinary queries, TCP for zone transfers and large replies. "
       "There are 13 root server <b>identities</b> (names a–m), not 13 machines. "
       "An MX record points to a <b>name</b>, not an IP address, and the <b>lowest</b> preference value wins. A CNAME cannot sit beside other records with the same name (so not at the zone apex). "
       "Reverse lookup uses <b>PTR</b> in <b>in-addr.arpa</b> with the bytes reversed. DNSSEC gives integrity and authentication, <b>not</b> encryption. .in is managed by NIXI, not NIC.")
+ key("DNS: distributed hierarchical database, RFC 1034/1035, <b>UDP 53</b> (TCP 53 for zone transfer and replies over 512 bytes); DoT 853, DoH 443. Label ≤ <b>63</b> chars, name ≤ <b>255</b> bytes, FQDN ends with a dot. "
      "Hierarchy: <b>root (13 identities a–m, 12 operators, anycast)</b> → TLD (gTLD, ccTLD; <b>.in by NIXI</b>) → authoritative (primary/secondary, AXFR/IXFR) ; local resolver caches by <b>TTL</b>. "
      "PC → local = <b>recursive</b>; local → others = <b>iterative</b> (referrals). Records: <b>A</b> (IPv4), <b>AAAA</b> (IPv6), <b>CNAME</b> (alias), <b>MX</b> (mail, lower preferred), <b>NS</b>, <b>PTR</b> (reverse, in-addr.arpa), <b>SOA</b> (serial, refresh…), TXT (SPF/DKIM/DMARC), SRV (port). "
      "12-byte header; QR, AA, TC, RD, RA flags. Cache poisoning → random ID + port, <b>DNSSEC</b> (integrity, not secrecy).", "Most likely to be asked")
)),

S("n-http", "HTTP, the Web and Web Caching", (
plain("The <b>World Wide Web</b> is a huge set of linked documents. A <b>web page</b> is a base <b>HTML</b> file plus the objects it refers to (images, style sheets, scripts), each with its own <b>URL</b>. The browser fetches them with <b>HTTP</b> (HyperText Transfer Protocol), a simple <b>request–response</b> protocol that normally runs on <b>TCP port 80</b>, or <b>443</b> for HTTPS.",
      "HTTP is <b>stateless</b>: the server remembers nothing about earlier requests. Cookies are added on top to remember users.",
      analogy="A waiter (HTTP) carries your order (request) to the kitchen and brings back the dish (response). The waiter does not remember you from last week — unless you show your loyalty card (cookie).")
+ h("The web: key facts")
+ table(["Fact", "Detail"],
  ["Inventor", "<b>Tim Berners-Lee</b> at <b>CERN</b> (Geneva): proposal March <b>1989</b>, first browser and server 1990, public in <b>1991</b>"],
  ["Three building blocks", "<b>HTML</b> (page format), <b>URL</b> (address), <b>HTTP</b> (transfer)"],
  ["Standards", "<b>W3C</b> (founded 1994) for HTML/CSS; <b>IETF</b> for HTTP"],
  ["First graphical browser to become popular", "Mosaic (1993); then Netscape Navigator (1994)"])
+ h("Parts of a URL")
+ p("Example: <b>https://user@www.example.com:8443/docs/page.html?id=7&amp;lang=en#intro</b>")
+ table(["Part", "In the example", "Meaning"],
  ["Scheme (protocol)", "https", "How to fetch: http, https, ftp, mailto, file"],
  ["User info (rare)", "user", "Login name (passwords in URLs are now forbidden by browsers)"],
  ["Host", "www.example.com", "Domain name or IP address of the server"],
  ["Port", "8443", "Optional; default 80 for http, 443 for https"],
  ["Path", "/docs/page.html", "Which resource on the server"],
  ["Query string", "?id=7&amp;lang=en", "Name=value parameters, joined by &amp;"],
  ["Fragment", "#intro", "A place <b>inside</b> the page; handled by the browser, <b>never sent</b> to the server"])
+ p("A <b>URI</b> (Uniform Resource Identifier) names a resource; a <b>URL</b> is a URI that also says where and how to get it; a <b>URN</b> is a name only (urn:isbn:978-0-13-359414-0).")
+ h("HTTP versions")
+ table(["Version", "Year", "Key points"],
  ["<b>HTTP/0.9</b>", "1991", "One line: GET only, HTML only, no headers, no status codes"],
  ["<b>HTTP/1.0</b>", "1996 (RFC 1945)", "Headers, status codes, POST and HEAD, any content type. <b>Non-persistent</b> by default (one TCP connection per object)"],
  ["<b>HTTP/1.1</b>", "1997 (RFC 2068), 1999 (RFC 2616), now RFC 9110/9112", "<b>Persistent connections by default</b>, <b>pipelining</b>, compulsory <b>Host</b> header (many websites on one IP address), chunked transfer, more methods (PUT, DELETE, OPTIONS, TRACE, CONNECT), better caching"],
  ["<b>HTTP/2</b>", "2015 (RFC 7540, now 9113)", "<b>Binary framing</b>, <b>multiplexing</b> many streams over one TCP connection, header compression (<b>HPACK</b>), stream priorities, server push. Based on Google's SPDY"],
  ["<b>HTTP/3</b>", "2022 (RFC 9114)", "Runs over <b>QUIC over UDP</b> (port 443), no TCP head-of-line blocking, faster set-up, header compression <b>QPACK</b> (section [[n-qos]])"])
+ h("Non-persistent vs persistent connections")
+ ul("<b>Non-persistent</b> (HTTP/1.0 default): a new TCP connection for <b>each object</b>. Each object costs <b>2 RTTs</b> (1 RTT for the TCP handshake, 1 RTT for request and response) plus its transmission time. Browsers soften this with several <b>parallel</b> connections.",
     "<b>Persistent</b> (HTTP/1.1 default): the connection stays open for many objects. After the first object, each object costs only <b>1 RTT</b>.",
     "<b>Persistent with pipelining</b>: the browser sends all the requests for the referenced objects back to back without waiting, so <b>all of them together take about 1 RTT</b>.",
     "RTT here means the round-trip time between the browser and the server; '2 RTT + transmission time' is the classic response time for one object over a new connection.")
+ example("A page has a base HTML file and <b>10</b> small images on the same server. Ignore transmission times. Count RTTs:<br>"
          "(a) <b>Non-persistent, one connection at a time</b>: base 2 RTT + 10 × 2 RTT = <b>22 RTT</b>.<br>"
          "(b) <b>Non-persistent with 5 parallel connections</b>: base 2 RTT, then images in 10 / 5 = 2 batches × 2 RTT = 4 RTT. Total <b>6 RTT</b>.<br>"
          "(c) <b>Persistent without pipelining</b>: base 2 RTT (handshake + request) + 10 × 1 RTT = <b>12 RTT</b>.<br>"
          "(d) <b>Persistent with pipelining</b>: base 2 RTT + 1 RTT for all 10 images = <b>3 RTT</b>.", "Numerical: RTT counts")
+ example("Now the name must first be looked up: the local cache is empty and the lookup visits 3 DNS servers with RTTs of 2, 15 and 20 ms. RTT to the web server RTT<sub>0</sub> = 50 ms. "
          "One small page: 2 + 15 + 20 + 2 × 50 = <b>137 ms</b>. "
          "With the 10 images as well: persistent with pipelining 37 + 3 × 50 = <b>187 ms</b>; persistent without pipelining 37 + 12 × 50 = <b>637 ms</b>; non-persistent serial 37 + 22 × 50 = <b>1,137 ms</b>.", "Numerical: adding the DNS lookup (Kurose type)")
+ example("RTT = 10 ms; a base page and 4 images, each taking 2 ms to transmit.<br>"
          "Non-persistent, serial: 5 × (2 × 10 + 2) = <b>110 ms</b>.<br>"
          "Persistent, no pipelining: base (2 × 10 + 2) = 22 ms, then 4 × (10 + 2) = 48 ms. Total <b>70 ms</b>.<br>"
          "Persistent, pipelined: 22 ms, then one RTT (10 ms) for the requests to reach the server and the first reply to start, plus 4 × 2 ms to transmit the images back to back. Total 22 + 10 + 8 = <b>40 ms</b>.", "Numerical: with transmission time")
+ h("Message format")
+ code("""GET /docs/page.html HTTP/1.1          <- request line: method, path, version
Host: www.example.com                  <- header lines
User-Agent: Mozilla/5.0
Accept-Language: en-IN
Connection: keep-alive
                                       <- blank line (CRLF) ends the headers
(body: empty for GET; form data for POST)

HTTP/1.1 200 OK                        <- status line: version, code, phrase
Date: Wed, 02 Dec 2026 10:00:00 GMT
Content-Type: text/html; charset=UTF-8
Content-Length: 5120
Last-Modified: Mon, 30 Nov 2026 08:00:00 GMT

<html> ... </html>                     <- body""")
+ p("In HTTP/1.x these messages are plain <b>ASCII text</b> with lines ending in CRLF; HTTP/2 and HTTP/3 send the same information in binary frames.")
+ h("Methods")
+ table(["Method", "What it does", "Safe?", "Idempotent?", "Has body?"],
  ["<b>GET</b>", "Fetch a resource (data in the URL query string)", "Yes", "Yes", "No"],
  ["<b>HEAD</b>", "Like GET but returns <b>headers only</b> (check size, date, existence)", "Yes", "Yes", "No"],
  ["<b>POST</b>", "Send data to be processed (forms, uploads, new record)", "No", "<b>No</b>", "Yes"],
  ["<b>PUT</b>", "Create or <b>replace</b> the resource at this URL", "No", "<b>Yes</b>", "Yes"],
  ["<b>DELETE</b>", "Delete the resource", "No", "<b>Yes</b>", "Optional"],
  ["<b>PATCH</b>", "<b>Partially</b> modify a resource (RFC 5789)", "No", "Not guaranteed", "Yes"],
  ["<b>OPTIONS</b>", "Ask which methods the server allows (used in CORS pre-flight)", "Yes", "Yes", "Optional"],
  ["<b>TRACE</b>", "Echo the request back (debugging; usually disabled)", "Yes", "Yes", "No"],
  ["<b>CONNECT</b>", "Open a tunnel through a proxy (for HTTPS through a proxy)", "No", "No", "No"])
+ ul("<b>Safe</b> = does not change anything on the server (read-only).",
     "<b>Idempotent</b> = doing it twice has the same effect as doing it once (PUT the same data twice → same result; POST twice → two orders).",
     "GET puts data in the URL (visible, bookmarkable, length-limited); POST puts it in the body. Neither is encrypted without HTTPS.")
+ h("Status codes")
+ table(["Class", "Meaning", "Key codes"],
  ["<b>1xx</b>", "Informational", "<b>100 Continue</b>; <b>101 Switching Protocols</b> (e.g. to WebSocket)"],
  ["<b>2xx</b>", "Success", "<b>200 OK</b>; <b>201 Created</b>; 202 Accepted; <b>204 No Content</b>; 206 Partial Content (range requests, resumed downloads)"],
  ["<b>3xx</b>", "Redirection", "<b>301 Moved Permanently</b>; <b>302 Found</b> (temporary); 303 See Other; <b>304 Not Modified</b> (cached copy is still good); 307 Temporary Redirect; 308 Permanent Redirect (307/308 keep the method)"],
  ["<b>4xx</b>", "<b>Client</b> error", "<b>400 Bad Request</b>; <b>401 Unauthorized</b> (not logged in); <b>403 Forbidden</b> (logged in but not allowed); <b>404 Not Found</b>; 405 Method Not Allowed; 408 Request Timeout; 409 Conflict; 410 Gone; 413 Content Too Large; 415 Unsupported Media Type; <b>429 Too Many Requests</b>"],
  ["<b>5xx</b>", "<b>Server</b> error", "<b>500 Internal Server Error</b>; 501 Not Implemented; <b>502 Bad Gateway</b>; <b>503 Service Unavailable</b> (overloaded or under maintenance); <b>504 Gateway Timeout</b>; 505 HTTP Version Not Supported"])
+ h("Common headers")
+ table(["Header", "Sent in", "Purpose"],
  ["<b>Host</b>", "Request", "Server name; <b>compulsory in HTTP/1.1</b> (virtual hosting)"],
  ["User-Agent", "Request", "Browser and operating system"],
  ["Accept, Accept-Language, Accept-Encoding", "Request", "Formats, languages and compression the client can handle"],
  ["<b>Cookie</b> / <b>Set-Cookie</b>", "Request / Response", "Send stored cookie / ask the browser to store one"],
  ["Authorization / WWW-Authenticate", "Request / Response", "Credentials / ask for credentials (with 401)"],
  ["Referer", "Request", "Page that linked here (the misspelling is official)"],
  ["<b>If-Modified-Since</b>, If-None-Match", "Request", "Conditional GET: send only if changed"],
  ["Connection", "Both", "keep-alive or close"],
  ["<b>Content-Type</b>, Content-Length, Content-Encoding", "Both", "MIME type, size in bytes, compression (gzip, br)"],
  ["<b>Last-Modified</b>, <b>ETag</b>", "Response", "Version information for caches"],
  ["<b>Cache-Control</b>, Expires", "Both", "Caching rules: max-age, no-cache (revalidate first), no-store (never store), private, public"],
  ["Location", "Response", "Where to go, with 3xx (and 201)"],
  ["Server, Date", "Response", "Server software, time of response"])
+ h("Cookies and sessions")
+ ul("A cookie system has <b>four parts</b> (Kurose): (1) a <b>Set-Cookie</b> header in the response, (2) a <b>Cookie</b> header in later requests, (3) a cookie file kept by the <b>browser</b>, (4) a <b>back-end database</b> at the website.",
     "Flow: first visit → server creates an ID (say 1678) and replies 'Set-Cookie: id=1678' → browser stores it → every later request to that site carries 'Cookie: id=1678' → the site looks up 1678 in its database (cart, login, preferences).",
     "Uses: login sessions, shopping carts, preferences, recommendations, tracking. <b>Session cookies</b> vanish when the browser closes; <b>persistent cookies</b> have Expires / Max-Age. <b>Third-party cookies</b> come from a different domain (ads) and are used for cross-site tracking.",
     "Attributes: Domain, Path, Expires / Max-Age, <b>Secure</b> (only over HTTPS), <b>HttpOnly</b> (JavaScript cannot read it — protects against XSS theft), <b>SameSite</b> (limits cross-site sending — protects against CSRF).",
     "A <b>session</b> keeps the data on the server and gives the browser only a session ID (usually in a cookie). Other ways to keep state: hidden form fields, URL rewriting, tokens (JWT).")
+ h("Web caching (proxy servers) and conditional GET")
+ ul("A <b>web cache</b> or <b>proxy server</b> keeps copies of recently fetched objects. The browser sends requests to the proxy; if it has a fresh copy (a <b>hit</b>) it answers at once, otherwise it fetches from the origin server, keeps a copy and passes it on.",
     "Benefits: faster responses, <b>less traffic on the institution's access link</b>, less load on origin servers. A proxy is both a server (to the browser) and a client (to the origin).",
     "<b>Conditional GET</b>: to check whether its copy is still current, the cache sends GET with <b>If-Modified-Since</b> (or If-None-Match with the ETag). If unchanged, the server replies <b>304 Not Modified</b> with no body; otherwise 200 with the new object.",
     "<b>CDNs</b> (content delivery networks) take the same idea worldwide (section [[n-modern]]).")
+ example("An institution's access link is 15 Mbps. Users make 15 requests per second for objects of 1 Mbit on average, and the Internet side adds 2 s delay.<br>"
          "Without a cache: link traffic = 15 × 1 Mbit = 15 Mbps, utilisation = 15 / 15 = <b>1.0</b> — queues explode and delays become huge.<br>"
          "With a cache that has a <b>hit rate of 0.4</b>: only 60% of requests use the link, so utilisation = <b>0.6</b> and queueing delay is small (about 10 ms). "
          "Average delay ≈ 0.4 × 0.01 s (from the cache) + 0.6 × 2.01 s (from the Internet) = <b>1.21 s</b>. A cheap cache beats buying a faster link.", "Numerical: benefit of a web cache (Kurose)")
+ h("HTTPS and related ideas")
+ ul("<b>HTTPS</b> = HTTP inside <b>TLS</b>, TCP port <b>443</b> (HTTP/3: UDP 443). It gives encryption, integrity and server authentication by <b>certificate</b> (section [[n-tls]]).",
     "<b>HSTS</b> (HTTP Strict Transport Security) tells the browser to use only HTTPS for a site.",
     "<b>REST</b> APIs use HTTP methods on resources (GET /orders/7, DELETE /orders/7), usually with JSON bodies.",
     "<b>WebSocket</b> (ws://, wss://) starts as HTTP and upgrades with <b>101 Switching Protocols</b> into a two-way, always-open channel (chat, live scores).")
+ trap("HTTP is <b>stateless</b> even though it runs on TCP, which keeps connection state. HTTP/1.0 = non-persistent, HTTP/1.1 = <b>persistent</b> by default, HTTP/3 = over <b>UDP</b> (QUIC). "
       "<b>401</b> = not authenticated, <b>403</b> = authenticated but forbidden. <b>304</b> is the answer to a conditional GET, not an error. 4xx = client's fault, 5xx = server's fault. "
       "POST is <b>not idempotent</b>; PUT and DELETE are. The URL fragment (#…) is never sent to the server. Non-persistent costs 2 RTT per object; persistent with pipelining costs about 1 RTT for all referenced objects together.")
+ key("Web: Tim Berners-Lee, CERN, 1989–91; HTML + URL + HTTP. HTTP: request–response, <b>stateless</b>, TCP <b>80</b>, HTTPS <b>443</b>. Versions: 1.0 non-persistent; <b>1.1 persistent, pipelining, Host header</b>; 2 binary, multiplexing, HPACK; <b>3 over QUIC/UDP</b>. "
      "RTT counts: non-persistent <b>2 RTT per object</b>; persistent 1 RTT per extra object; pipelined ≈ 1 RTT for all. Methods: GET, HEAD (headers only), POST (not idempotent), PUT, DELETE, PATCH, OPTIONS, TRACE, CONNECT; safe = GET/HEAD/OPTIONS/TRACE. "
      "Status: <b>200, 201, 204, 301, 302, 304, 400, 401, 403, 404, 500, 502, 503, 504</b>. Cookies: Set-Cookie / Cookie, browser file, back-end database. Proxy cache + <b>conditional GET (If-Modified-Since → 304)</b>.", "Most likely to be asked")
)),

S("n-email", "Email: SMTP, POP3, IMAP and MIME", (
plain("Email has three main parts: <b>user agents</b> (the mail programs we read and write in), <b>mail servers</b> (which hold mailboxes and pass mail on) and the <b>protocols</b> between them. <b>SMTP</b> sends mail; <b>POP3</b> or <b>IMAP</b> (or a web page over HTTPS) is used to read it.",
      analogy="Posting a letter. You drop it in the local post office (your mail server); post offices pass it between themselves (SMTP); it waits in the receiver's post-office box (mailbox) until the receiver comes to collect it (POP3 / IMAP).")
+ h("The components")
+ table(["Part", "Full form", "Job", "Examples"],
  ["<b>MUA</b>", "Mail User Agent", "Program to write, send and read mail", "Outlook, Thunderbird, Apple Mail, Gmail app"],
  ["MSA", "Mail Submission Agent", "Accepts mail from the user's MUA (port 587), checks login", "Part of the outgoing server"],
  ["<b>MTA</b>", "Mail Transfer Agent", "Relays mail between servers using SMTP", "Postfix, Sendmail, Exim, Microsoft Exchange"],
  ["<b>MDA</b>", "Mail Delivery Agent", "Puts the arrived mail into the right user's <b>mailbox</b>", "Procmail, Dovecot (LDA)"],
  ["Mailbox / message queue", "—", "Mailbox holds a user's received mail; the queue holds outgoing mail waiting to be sent", "—"])
+ EMAIL_SVG
+ ol("Alice writes a mail in her MUA and sends it with SMTP to her own mail server (submission, port 587).",
     "Her server puts it in its outgoing queue, looks up the <b>MX record</b> of Bob's domain in DNS (section [[n-dns]]), opens a TCP connection to Bob's server on <b>port 25</b> and pushes the mail with SMTP.",
     "Bob's server's MDA stores it in Bob's mailbox.",
     "Later Bob's MUA <b>pulls</b> it with POP3 or IMAP (or Bob reads it in a browser — webmail over HTTPS).")
+ p("Mail normally goes <b>directly</b> from the sender's server to the receiver's server, without intermediate mail servers. If the receiving server is down, the sender's server keeps the mail in its queue and retries (typically every 30 minutes, for several days) before returning it as undeliverable.")
+ h("SMTP — Simple Mail Transfer Protocol")
+ table(["Fact", "Detail"],
  ["Standard", "RFC 821 (1982), now <b>RFC 5321</b>; message format RFC 822 → <b>RFC 5322</b>"],
  ["Transport and ports", "<b>TCP 25</b> server-to-server relay; <b>587</b> message submission from clients (with STARTTLS and login); <b>465</b> SMTPS (SMTP over implicit TLS)"],
  ["Type", "<b>Push</b> protocol — the sender starts the transfer. It <b>cannot</b> be used to fetch mail"],
  ["Data", "Originally <b>7-bit ASCII</b> only, for headers and body; binary data needs MIME encoding"],
  ["Connections", "<b>Persistent</b>: many messages can be sent over one TCP connection"],
  ["End of message", "A line with only a full stop: <b>CRLF . CRLF</b>"],
  ["ESMTP", "Extended SMTP: the client greets with <b>EHLO</b> instead of HELO and can use extensions (STARTTLS, AUTH, SIZE, 8BITMIME)"])
+ code("""S: 220 mail.example.org ESMTP ready
C: EHLO mail.example.com
S: 250 mail.example.org Hello
C: MAIL FROM:<alice@example.com>
S: 250 OK
C: RCPT TO:<bob@example.org>
S: 250 OK
C: DATA
S: 354 End data with <CRLF>.<CRLF>
C: From: Alice <alice@example.com>
C: To: Bob <bob@example.org>
C: Subject: Meeting
C:
C: See you at 10.
C: .
S: 250 OK: queued
C: QUIT
S: 221 Bye""")
+ table(["SMTP command", "Meaning", "Reply code", "Meaning"],
  ["HELO / <b>EHLO</b>", "Greeting, name the client", "<b>220</b>", "Service ready"],
  ["<b>MAIL FROM</b>", "Sender (envelope)", "<b>250</b>", "Requested action OK"],
  ["<b>RCPT TO</b>", "One recipient (repeat for each)", "<b>354</b>", "Start mail input (after DATA)"],
  ["<b>DATA</b>", "The message follows", "<b>221</b>", "Closing connection"],
  ["<b>QUIT</b>", "End the session", "421", "Service not available"],
  ["RSET, NOOP, VRFY, EXPN", "Reset, no-op, verify a user, expand a list", "450 / <b>550</b>", "Mailbox busy / mailbox unavailable (user unknown)"])
+ p("The <b>envelope</b> (MAIL FROM, RCPT TO) is what servers use for delivery; the <b>headers</b> (From:, To:, Cc:, Subject:, Date:, Message-ID:, Received:) are part of the message text that the user sees. <b>Bcc</b> recipients appear in the envelope (RCPT TO) but not in the headers, so other recipients cannot see them. Each server adds a <b>Received:</b> line, which shows the path the mail took.")
+ h("Mail access protocols: POP3 and IMAP")
+ table(["Point", "POP3 (Post Office Protocol v3)", "IMAP (Internet Message Access Protocol)"],
  ["Standard", "RFC 1939", "IMAP4rev1 RFC 3501; IMAP4rev2 RFC 9051 (2021)"],
  ["Ports", "<b>110</b>; POP3S <b>995</b>", "<b>143</b>; IMAPS <b>993</b>"],
  ["Where mail lives", "<b>Downloaded</b> to one device; by default deleted from the server (<b>download-and-delete</b>), or download-and-keep", "<b>Stays on the server</b>; the client shows a synchronised view"],
  ["Folders", "No folders on the server", "<b>Folders on the server</b>; move, search and flag there"],
  ["Several devices", "Poor (mail ends up on one device)", "<b>Good</b> (phone, laptop and web see the same mailbox)"],
  ["Partial download", "No — whole messages", "Yes — headers only, or one part of a message"],
  ["State", "No state carried across sessions", "Keeps state (folders, read/unread flags)"],
  ["Phases / commands", "<b>Authorisation</b> (USER, PASS), <b>transaction</b> (LIST, RETR, DELE, STAT), <b>update</b> (QUIT); replies +OK / −ERR", "LOGIN, SELECT, FETCH, STORE, SEARCH, COPY, LOGOUT"],
  ["Complexity", "Simple", "More complex"])
+ p("<b>Webmail</b> (Gmail, Outlook.com, Rediffmail in a browser) uses <b>HTTP/HTTPS</b> between the browser and the mail server, both to send and to read; the mail servers still use SMTP between themselves.")
+ h("MIME — Multipurpose Internet Mail Extensions")
+ p("SMTP and RFC 822 allow only 7-bit ASCII text. <b>MIME</b> (RFC 2045–2049) lets email carry other languages, HTML, images, audio, video and attachments by adding headers that describe the content and an <b>encoding</b> that turns binary data into ASCII. MIME does not replace SMTP; it works <b>on top of</b> it. The same MIME types are used by HTTP (Content-Type).")
+ table(["MIME header", "Meaning"],
  ["MIME-Version", "1.0"],
  ["<b>Content-Type</b>", "type/subtype: <b>text/plain</b>, text/html, image/jpeg, image/png, audio/mpeg, video/mp4, application/pdf, application/octet-stream (any binary), <b>multipart/mixed</b> (text + attachments), multipart/alternative (same text as plain and HTML)"],
  ["<b>Content-Transfer-Encoding</b>", "7bit, 8bit, binary, <b>base64</b>, <b>quoted-printable</b>"],
  ["Content-ID, Content-Description, Content-Disposition", "Identifier, description, attachment file name"])
+ table(["Encoding", "How", "Size", "Best for"],
  ["<b>Base64</b>", "Every <b>3 bytes (24 bits)</b> become <b>4 characters</b> of 6 bits each from A–Z, a–z, 0–9, +, /; '=' pads the end", "<b>4/3 of the original</b> (+33%)", "Binary files: images, PDFs"],
  ["<b>Quoted-printable</b>", "Normal ASCII characters stay as they are; others become =XX (hex), e.g. é → =C3=A9 in UTF-8", "Small increase if text is mostly ASCII", "Text with a few non-ASCII characters"])
+ example("Encode 'Man' in base64. ASCII: M = 77 = 01001101, a = 97 = 01100001, n = 110 = 01101110. "
          "Join the 24 bits and cut into four 6-bit groups: 010011 | 010110 | 000101 | 101110 = 19, 22, 5, 46 → <b>T, W, F, u</b>. So 'Man' → <b>'TWFu'</b>. "
          "A 1,200-byte attachment becomes 1,200 ÷ 3 × 4 = <b>1,600</b> characters (plus line breaks).", "Numerical: base64")
+ h("Email security: SPF, DKIM, DMARC")
+ table(["Method", "What it checks", "Where it lives"],
  ["<b>SPF</b> (Sender Policy Framework)", "Is the <b>sending server's IP address</b> allowed to send mail for this domain?", "DNS <b>TXT</b> record, e.g. v=spf1 ip4:203.0.113.0/24 -all"],
  ["<b>DKIM</b> (DomainKeys Identified Mail)", "The sending domain adds a <b>digital signature</b> to the headers and body; the receiver checks it with the <b>public key</b> published in DNS — proves the mail was not altered", "Signature in a DKIM-Signature header; key in DNS TXT"],
  ["<b>DMARC</b> (Domain-based Message Authentication, Reporting and Conformance)", "Tells receivers what to do if SPF / DKIM fail and the From: domain does not match: <b>p=none, quarantine or reject</b>; asks for reports", "DNS TXT at _dmarc.example.com"])
+ ul("<b>STARTTLS</b> upgrades an SMTP, POP3 or IMAP connection to TLS; ports 465, 993 and 995 use TLS from the start (implicit TLS).",
     "End-to-end encryption and signing of the message itself: <b>PGP</b> and <b>S/MIME</b> (section [[n-tls]]).",
     "<b>Open relay</b>: a server that forwards mail for anyone — abused by spammers, so servers now relay only for their own users.")
+ table(["Protocol", "Plain / STARTTLS port", "Implicit TLS port", "Direction"],
  ["SMTP (relay)", "25", "—", "Server → server (push)"],
  ["SMTP submission", "<b>587</b>", "<b>465</b>", "Client → own server (push)"],
  ["POP3", "<b>110</b>", "<b>995</b>", "Server → client (pull)"],
  ["IMAP", "<b>143</b>", "<b>993</b>", "Server ↔ client (pull, sync)"],
  ["Webmail (HTTP)", "80", "443", "Browser ↔ server"])
+ trap("SMTP is only for <b>sending</b> (push); reading uses POP3 / IMAP / HTTP (pull). Between two mail servers it is <b>always SMTP</b>, even when users use webmail. "
       "POP3 = <b>110</b>, IMAP = <b>143</b>; secure: POP3S <b>995</b>, IMAPS <b>993</b>, SMTPS 465, submission 587. "
       "SMTP originally carries only <b>7-bit ASCII</b>; MIME is how attachments get through. Base64 makes data <b>33% bigger</b> (3 bytes → 4 characters). "
       "SPF checks the sending <b>IP</b>, DKIM checks a <b>signature</b>, DMARC sets the <b>policy</b>; all three are DNS TXT records.")
+ key("MUA (client), MSA, <b>MTA</b> (relay), <b>MDA</b> (into mailbox). <b>SMTP</b>: RFC 5321, TCP <b>25</b> (relay), <b>587</b> (submission), 465 (SMTPS); push, persistent, 7-bit ASCII, ends with CRLF.CRLF; commands HELO/EHLO, MAIL FROM, RCPT TO, DATA, QUIT; replies 220, 250, 354, 221, 550. "
      "Mail is routed by the <b>MX</b> record. <b>POP3</b> 110/995: download (and delete), no server folders. <b>IMAP</b> 143/993: mail stays on server, folders, multi-device sync, partial fetch. Webmail = HTTP(S). "
      "<b>MIME</b>: Content-Type (multipart/mixed, text/html, image/jpeg), Content-Transfer-Encoding (<b>base64</b> 4/3, quoted-printable). <b>SPF</b> (allowed IPs), <b>DKIM</b> (signature), <b>DMARC</b> (policy) in DNS TXT.", "Most likely to be asked")
)),

S("n-ftp", "File Transfer and Remote Access: FTP, TFTP, SFTP, Telnet, SSH, NFS, SMB, RDP", (
plain("These protocols move files between computers or let you work on a distant computer as if you were sitting at it. Older ones (FTP, Telnet) send everything, even passwords, as <b>plain text</b>; their modern replacements (SFTP, SSH) <b>encrypt</b> everything.",
      analogy="FTP is like ordering goods by phone: one phone line stays open for instructions (control connection), and a separate truck is sent for each delivery (data connection).")
+ h("FTP — File Transfer Protocol")
+ table(["Fact", "Detail"],
  ["Standard", "RFC 959 (1985); first version 1971"],
  ["Transport", "<b>TCP</b>, with <b>two connections</b>"],
  ["<b>Control connection</b>", "Server port <b>21</b>. Commands and replies. Stays open for the <b>whole session</b> (persistent)"],
  ["<b>Data connection</b>", "Server port <b>20</b> in active mode. Opened <b>for each file or directory listing</b> and closed after it (non-persistent)"],
  ["Control information", "Sent <b>out-of-band</b> (on a separate connection from the data); HTTP sends it in-band"],
  ["State", "<b>Stateful</b>: the server remembers the user and current directory for the session"],
  ["Security", "None: user name and password travel as plain text. <b>Anonymous FTP</b>: log in as 'anonymous' with your email as password, for public files"])
+ table(["Point", "Active mode (PORT)", "Passive mode (PASV)"],
  ["Who opens the data connection", "The <b>server</b>, from its port <b>20</b>, to a port the client named", "The <b>client</b>, to a random high port the server named"],
  ["Command", "Client sends PORT a1,a2,a3,a4,p1,p2", "Client sends PASV; server replies 227 with its address and port"],
  ["Firewalls / NAT", "Problem: the client's firewall blocks the incoming connection", "<b>Firewall-friendly</b>: both connections go outwards from the client; browsers use it"])
+ example("A client sends <b>PORT 192,168,1,2,195,80</b>. The first four numbers are its IP address 192.168.1.2. The port is p1 × 256 + p2 = 195 × 256 + 80 = 49,920 + 80 = <b>50,000</b>. "
          "In active mode the server now connects from its port 20 to 192.168.1.2:50000.", "Numerical: decoding the PORT command")
+ table(["FTP choice", "Options"],
  ["Data type (representation)", "<b>ASCII</b> (default, text, line endings converted), <b>EBCDIC</b>, <b>Image</b> (binary — no changes; use for programs, images, ZIP)"],
  ["File structure", "<b>File</b> (default, a stream of bytes), <b>record</b>, <b>page</b>"],
  ["Transmission mode", "<b>Stream</b> (default; end of file = closing the data connection), <b>block</b>, <b>compressed</b>"])
+ table(["Command", "Meaning", "Reply", "Meaning"],
  ["USER, PASS", "Log in", "<b>220</b>", "Service ready"],
  ["CWD, PWD, CDUP", "Change / print working directory", "<b>331</b>", "User name OK, need password"],
  ["<b>LIST</b>, NLST", "Directory listing (over the data connection)", "<b>230</b>", "User logged in"],
  ["<b>RETR</b>", "Download a file (get)", "150", "Opening data connection"],
  ["<b>STOR</b>", "Upload a file (put)", "<b>226</b>", "Transfer complete, closing data connection"],
  ["DELE, MKD, RMD, RNFR/RNTO", "Delete, make directory, remove directory, rename", "425", "Cannot open data connection"],
  ["TYPE A / TYPE I", "ASCII / binary (image)", "<b>530</b>", "Not logged in"],
  ["PORT, PASV, QUIT", "Active, passive, end", "221", "Goodbye"])
+ h("TFTP — Trivial File Transfer Protocol")
+ ul("<b>UDP port 69</b> (RFC 1350). Tiny and simple, so it fits in boot ROMs.",
     "<b>No login, no directory listing</b>, no encryption — only read a file or write a file.",
     "Sends data in <b>512-byte blocks</b>, each one acknowledged before the next (<b>stop-and-wait</b>); does its own timeouts and retransmission over UDP. A block shorter than 512 bytes marks the <b>end of the file</b>.",
     "Five message types (opcodes): <b>RRQ</b> (read request, 1), <b>WRQ</b> (write request, 2), <b>DATA</b> (3), <b>ACK</b> (4), <b>ERROR</b> (5).",
     "Uses: <b>booting diskless machines</b> and <b>PXE</b> network boot, loading router and switch firmware, backing up configurations, VoIP phone configuration.")
+ example("A 2,000-byte file: 2,000 = 3 × 512 + 464, so <b>4 DATA blocks</b> (512, 512, 512, 464); the 464-byte block tells the receiver the file has ended. "
          "A file of exactly 1,024 bytes needs 2 full blocks <b>plus a third, empty block of 0 bytes</b> to mark the end: <b>3 blocks</b>.", "Numerical: TFTP blocks")
+ h("Secure file transfer")
+ table(["Protocol", "What it is", "Port"],
  ["<b>SFTP</b>", "SSH File Transfer Protocol — a <b>different protocol</b> that runs inside an SSH connection; one connection", "TCP <b>22</b>"],
  ["<b>FTPS</b>", "Ordinary FTP <b>plus TLS</b> (FTP over SSL); still two connections", "Explicit: 21 (AUTH TLS); implicit: <b>990</b> control, 989 data"],
  ["<b>SCP</b>", "Secure copy over SSH (simple copy, no listing)", "TCP 22"],
  ["rsync", "Copies only the changed parts of files (often over SSH)", "873 (or 22)"])
+ h("Remote login: Telnet and SSH")
+ table(["Point", "Telnet", "SSH (Secure Shell)"],
  ["Port", "TCP <b>23</b>", "TCP <b>22</b>"],
  ["Security", "<b>None</b> — everything, including the password, in plain text", "Encryption, integrity, server and user authentication"],
  ["Standard / origin", "RFC 854 (1983); one of the oldest Internet protocols", "Tatu Ylönen, 1995; <b>SSH-2</b> in RFC 4251–4254 (2006)"],
  ["Ideas", "<b>NVT</b> (Network Virtual Terminal) — a common character set; control commands start with <b>IAC</b> (byte 255); options negotiated with WILL, WON'T, DO, DON'T", "Three layers: <b>transport</b> (server authentication, encryption, integrity, compression), <b>user authentication</b> (password or public key), <b>connection</b> (many channels over one connection)"],
  ["Extras", "Still used to test whether a port is open (telnet host 25)", "<b>Port forwarding</b> (tunnelling), SFTP and SCP, X11 forwarding, key-based login without passwords"])
+ p("Older Unix remote commands — <b>rlogin</b> (513), <b>rsh</b> (514), rexec (512) — were also unencrypted and have been replaced by SSH.")
+ h("File sharing and remote desktop")
+ table(["Protocol", "Port", "Key facts"],
  ["<b>NFS</b> (Network File System)", "TCP/UDP <b>2049</b> (portmapper/rpcbind 111)", "Sun Microsystems, 1984; Unix/Linux file sharing — a remote directory is <b>mounted</b> as if local. Built on <b>RPC</b> and <b>XDR</b>. NFSv3 is stateless (UDP or TCP); NFSv4 is stateful, TCP only, single port 2049"],
  ["<b>SMB</b> (Server Message Block) / CIFS", "TCP <b>445</b> (old NetBIOS: 137, 138, 139)", "Windows file and printer sharing; <b>Samba</b> lets Linux speak it. The <b>WannaCry</b> ransomware (2017) spread through SMBv1 (EternalBlue)"],
  ["<b>RDP</b> (Remote Desktop Protocol)", "TCP/UDP <b>3389</b>", "Microsoft; sends screen updates and keyboard/mouse input — a full graphical desktop"],
  ["VNC (Virtual Network Computing)", "TCP <b>5900</b>", "Platform-independent remote desktop using the RFB protocol"])
+ trap("FTP port <b>21 = control</b>, <b>20 = data</b> (active mode only). The control connection is persistent; the data connection is opened for every file. In <b>passive</b> mode the <b>client</b> opens the data connection and port 20 is not used. "
       "<b>TFTP runs on UDP 69</b> with no authentication; FTP runs on TCP. <b>SFTP ≠ FTPS</b>: SFTP is SSH-based on port 22; FTPS is FTP + TLS. "
       "Telnet (23) is plaintext; SSH (22) is encrypted. SMB is 445, NFS 2049, RDP 3389.")
+ key("<b>FTP</b>: TCP, <b>21 control</b> (persistent, out-of-band), <b>20 data</b> (per file); active (server connects from 20) vs <b>passive</b> (client connects; firewall-friendly); types ASCII/EBCDIC/image; modes stream/block/compressed; stateful; plaintext; anonymous FTP. "
      "<b>TFTP</b>: <b>UDP 69</b>, no login/listing, 512-byte blocks, stop-and-wait, opcodes RRQ, WRQ, DATA, ACK, ERROR; used for PXE boot and router firmware. "
      "SFTP (SSH, 22) vs FTPS (FTP + TLS, 990/989) vs SCP (22). <b>Telnet 23</b> (NVT, IAC, plaintext) vs <b>SSH 22</b> (transport, user-auth, connection layers; port forwarding). NFS 2049 (RPC, Sun), SMB 445 (Windows, Samba), RDP 3389, VNC 5900.", "Most likely to be asked")
)),

S("n-snmp", "Network Management (SNMP), NTP, LDAP, Syslog and Network Commands", (
plain("Large networks have hundreds of routers, switches and servers. <b>Network management</b> means watching all of them from one place, finding faults, changing settings and keeping records. <b>SNMP</b> is the standard protocol for this. A few more helper protocols keep clocks in step (NTP), store user directories (LDAP) and collect logs (syslog). Finally, a handful of <b>commands</b> help any administrator test a network.",
      analogy="A school principal (the SNMP manager) asks each class monitor (agent) for attendance figures from the class register (MIB). If something serious happens, the monitor runs to the principal without being asked (a trap).")
+ h("Functions of network management: FCAPS (ISO model)")
+ table(["Area", "What it covers"],
  ["<b>F</b>ault management", "Detect, isolate and fix problems (a link is down)"],
  ["<b>C</b>onfiguration management", "Know and change device settings and versions"],
  ["<b>A</b>ccounting management", "Record who uses what, for billing and quotas"],
  ["<b>P</b>erformance management", "Measure throughput, delay, utilisation, errors"],
  ["<b>S</b>ecurity management", "Control access, keys, logs, intrusion alerts"])
+ h("SNMP — Simple Network Management Protocol")
+ table(["Component", "Role"],
  ["<b>Manager</b> (NMS — Network Management Station)", "Runs the SNMP client; asks agents for values, sets values, receives traps"],
  ["<b>Agent</b>", "Runs on each managed device (router, switch, printer, server); answers the manager and sends traps"],
  ["<b>MIB</b> (Management Information Base)", "The collection of objects an agent can report (interfaces, traffic counters, CPU load). Each object has an <b>OID</b> (object identifier) in a global tree"],
  ["<b>SMI</b> (Structure of Management Information)", "The rules for naming objects and their data types; uses <b>ASN.1</b> to define them and <b>BER</b> (type–length–value) to encode them on the wire"])
+ ul("Transport: <b>UDP</b>. The agent listens on port <b>161</b> (requests from the manager); the manager listens on port <b>162</b> (traps from agents).",
     "<b>Polling</b>: the manager asks regularly. <b>Trap</b>: the agent reports an event at once without being asked (interface down, reboot).",
     "OID tree: iso(1).org(3).dod(6).internet(1).mgmt(2).<b>mib-2(1)</b> = <b>1.3.6.1.2.1</b>; private vendor MIBs live under 1.3.6.1.4.1 (enterprises).",
     "<b>RMON</b> (Remote Monitoring) MIBs let a probe collect traffic statistics for a whole LAN segment.")
+ table(["PDU (message)", "Direction", "Version"],
  ["<b>GetRequest</b>", "Manager → agent: read one or more values", "v1"],
  ["<b>GetNextRequest</b>", "Manager → agent: read the next object (walk a table)", "v1"],
  ["<b>GetBulkRequest</b>", "Manager → agent: read a large block at once", "<b>v2</b>"],
  ["<b>SetRequest</b>", "Manager → agent: change a value", "v1"],
  ["Response (GetResponse)", "Agent → manager: the answer", "v1"],
  ["<b>Trap</b>", "Agent → manager: unasked event report, <b>not acknowledged</b>", "v1 (v2 form)"],
  ["<b>InformRequest</b>", "Event report that <b>is acknowledged</b> (also manager ↔ manager)", "<b>v2</b>"],
  ["Report", "Errors between SNMP engines", "v3"])
+ table(["Version", "Security", "Notes"],
  ["<b>SNMPv1</b> (1988–90, RFC 1157)", "<b>Community string</b> sent in plain text ('public' for read, 'private' for write)", "Five PDUs"],
  ["<b>SNMPv2c</b>", "Still community strings", "Adds <b>GetBulk</b> and <b>Inform</b>, 64-bit counters"],
  ["<b>SNMPv3</b> (2002)", "<b>User-based Security Model (USM)</b>: authentication (HMAC), privacy (encryption, DES/AES), and the View-based Access Control Model (VACM)", "The secure, recommended version"])
+ h("NTP — Network Time Protocol")
+ ul("Keeps computer clocks in step; created by <b>David Mills</b> (1985); NTPv4 is RFC 5905. Runs on <b>UDP port 123</b>.",
     "Hierarchy of <b>strata</b>: <b>stratum 0</b> = reference clocks (atomic clocks, GPS); <b>stratum 1</b> = servers directly connected to them; stratum 2 synchronises from stratum 1, and so on up to <b>15</b>. <b>Stratum 16 = unsynchronised</b>.",
     "Accuracy: a few milliseconds over the Internet, under a millisecond on a LAN. It measures the round-trip delay and corrects for it. <b>SNTP</b> is a simpler version for small devices; <b>PTP</b> (IEEE 1588) gives sub-microsecond accuracy for telecom and industrial networks.",
     "Accurate time matters for logs, certificates, Kerberos tickets (which fail if clocks differ by more than 5 minutes) and financial records. In India, <b>NPL</b> (National Physical Laboratory, New Delhi) maintains Indian Standard Time.")
+ h("LDAP — Lightweight Directory Access Protocol")
+ ul("A protocol to read and search a <b>directory</b> — a database of users, groups, computers and printers that is read far more often than it is written. Port <b>389</b> (TCP, also UDP); <b>LDAPS</b> (over TLS) <b>636</b>.",
     "A lightweight version of the X.500 Directory Access Protocol (DAP). Entries form a tree (the DIT, Directory Information Tree).",
     "Each entry has a <b>Distinguished Name (DN)</b>, e.g. <b>cn=Asha Rao, ou=IT, o=RCF, c=IN</b> or dc=rcf, dc=local (cn = common name, ou = organisational unit, o = organisation, dc = domain component, c = country).",
     "<b>Microsoft Active Directory</b> uses LDAP for lookups and <b>Kerberos</b> (port 88) for logins; its Global Catalog uses ports 3268/3269. OpenLDAP is a common open-source server.")
+ h("Syslog")
+ ul("A standard way for devices to send log messages to a central log server. <b>UDP port 514</b> (BSD syslog RFC 3164; current standard RFC 5424); syslog over TLS uses TCP 6514.",
     "Central log servers feed <b>SIEM</b> (Security Information and Event Management) systems that look for attacks.")
+ table(["Severity", "Name", "Severity", "Name"],
  ["<b>0</b>", "<b>Emergency</b> (system unusable)", "4", "Warning"],
  ["1", "Alert (act at once)", "5", "Notice"],
  ["2", "Critical", "6", "Informational"],
  ["3", "Error", "<b>7</b>", "<b>Debug</b>"])
+ h("Network commands")
+ table(["Command", "What it does", "Notes"],
  ["<b>ping</b>", "Tests whether a host can be reached and measures RTT and loss", "Sends <b>ICMP Echo Request (type 8)</b>, expects <b>Echo Reply (type 0)</b>. 'ping 127.0.0.1' tests your own TCP/IP stack. Windows sends 4 pings by default; Linux runs until stopped (-c to set a count)"],
  ["<b>traceroute</b> (Unix) / <b>tracert</b> (Windows)", "Lists every router on the path and the delay to each", "Sends probes with <b>TTL = 1, 2, 3 …</b>; each router that drops a probe because TTL reached 0 sends back <b>ICMP Time Exceeded (type 11)</b>. Unix traceroute sends <b>UDP</b> probes to high ports (from 33434) and the destination answers 'port unreachable' (type 3, code 3); Windows tracert sends <b>ICMP Echo</b> and the destination answers with Echo Reply. 3 probes per hop by default"],
  ["<b>pathping</b> (Windows)", "traceroute + ping statistics for each hop", "Shows where packet loss happens"],
  ["tracepath / mtr", "Linux path tools; tracepath also finds the path MTU", "—"],
  ["<b>ipconfig</b> (Windows)", "Shows IP settings", "<b>/all</b> (full details including MAC and DHCP), <b>/release</b>, <b>/renew</b> (DHCP), <b>/flushdns</b>, /displaydns"],
  ["<b>ifconfig</b> / <b>ip addr</b> (Unix, Linux)", "Shows and sets interface settings", "ifconfig is old; the <b>ip</b> command (ip addr, ip route, ip link) replaces it on Linux"],
  ["<b>netstat</b>", "Shows open connections, listening ports, routing table, statistics", "-a all, -n numeric, -r routing table, -s per-protocol stats, -o / -b process (Windows). <b>ss</b> is the modern Linux tool"],
  ["<b>nslookup</b>, <b>dig</b>, host", "Query DNS servers", "dig is the more detailed Unix tool (section [[n-dns]])"],
  ["<b>arp -a</b>", "Shows the ARP cache (IP ↔ MAC table)", "Section [[n-arp]]"],
  ["<b>route print</b> / route / ip route", "Shows or changes the routing table", "netstat -r gives the same table"],
  ["hostname, getmac, nbtstat", "Computer name; MAC addresses (Windows); NetBIOS information", "—"],
  ["whois", "Who owns a domain or IP block", "Queries registries (port 43)"],
  ["<b>nmap</b>", "<b>Port scanner</b>: finds live hosts, open ports, services and operating systems", "-sS SYN ('half-open') scan, -sU UDP scan, -O OS detection"],
  ["<b>Wireshark</b>", "Graphical <b>packet analyser</b> (sniffer): captures and decodes every packet", "Earlier name Ethereal; uses libpcap / Npcap. <b>tcpdump</b> is the command-line equivalent"],
  ["curl, wget", "Fetch URLs from the command line", "Test web servers and APIs"],
  ["telnet host port / nc (netcat)", "Check whether a TCP port answers", "—"],
  ["iperf", "Measures throughput between two hosts", "—"])
+ example("A destination is 8 routers (hops) away, counting the destination itself. Unix traceroute sends 3 probes for each TTL value from 1 to 8: <b>8 × 3 = 24 probes</b>. "
          "The 7 routers before the destination each send back 3 ICMP Time Exceeded messages (21); the destination sends 3 'port unreachable' replies.", "Numerical: traceroute probes")
+ p("Default starting TTL values seen in ping replies: <b>Linux/Unix 64</b>, <b>Windows 128</b>, Cisco routers 255. A reply with TTL 116 has most likely come from a Windows host 12 hops away (128 − 116).")
+ trap("SNMP agent port <b>161</b>, traps go to the manager on <b>162</b>, both <b>UDP</b>. A <b>trap</b> is not acknowledged; an <b>Inform</b> (v2) is. Only <b>SNMPv3</b> has real security; v1 and v2c use plain-text community strings. MIB = the database of objects; SMI = the rules for it. "
       "NTP is <b>UDP 123</b>; stratum 16 means not synchronised. LDAP 389, LDAPS 636, syslog UDP 514 (0 = most severe, 7 = debug). "
       "traceroute works through <b>TTL expiry</b> and ICMP Time Exceeded (type 11); Windows tracert uses ICMP, Unix traceroute uses UDP. ping uses ICMP Echo (8/0), not TCP or UDP.")
+ key("FCAPS: fault, configuration, accounting, performance, security. <b>SNMP</b>: manager, agent, <b>MIB</b> (objects, OIDs, mib-2 = 1.3.6.1.2.1), <b>SMI</b> (ASN.1, BER); <b>UDP 161</b> (agent), <b>162</b> (traps). PDUs Get, GetNext, <b>GetBulk (v2)</b>, Set, Response, Trap, <b>Inform (v2)</b>. v1/v2c community strings; <b>v3 USM</b> authentication + encryption. "
      "<b>NTP UDP 123</b>, strata 0–15 (16 = unsynchronised). <b>LDAP 389 / LDAPS 636</b> (DN: cn, ou, o, dc; Active Directory). <b>Syslog UDP 514</b>, severities 0 Emergency … 7 Debug. "
      "Commands: ping (ICMP 8/0), traceroute/tracert (TTL + ICMP type 11), pathping, ipconfig /all /release /renew /flushdns, ifconfig / ip, netstat, nslookup / dig, arp -a, route print, nmap (port scan), Wireshark / tcpdump (packet capture).", "Most likely to be asked")
)),

S("n-ports", "Master Tables: Ports, Protocol Layers, VoIP and Streaming", (
plain("Port-number questions are the easiest marks in a networking paper — if you have learnt the table. This section collects every port you are likely to meet, which transport each uses, which layer each protocol belongs to, and the protocols behind internet telephony (VoIP) and video streaming.",
      analogy="A large office has one phone number (the IP address) and an extension for every department (the port): dial 25 for the post room (SMTP), 53 for enquiries (DNS), 443 for the secure counter (HTTPS).")
+ h("Port master table")
+ table(["Port", "Protocol", "Full form / use", "Transport"],
  ["<b>20</b>", "FTP data", "File Transfer Protocol — data (active mode)", "TCP"],
  ["<b>21</b>", "FTP control", "File Transfer Protocol — commands", "TCP"],
  ["<b>22</b>", "SSH, SFTP, SCP", "Secure Shell, secure file transfer and copy", "TCP"],
  ["<b>23</b>", "Telnet", "Unencrypted remote login", "TCP"],
  ["<b>25</b>", "SMTP", "Simple Mail Transfer Protocol — server-to-server relay", "TCP"],
  ["49", "TACACS+", "Terminal Access Controller Access-Control System Plus (Cisco AAA)", "TCP"],
  ["<b>53</b>", "DNS", "Domain Name System", "<b>UDP and TCP</b>"],
  ["<b>67</b>", "DHCP server / BOOTP", "Dynamic Host Configuration Protocol — server side", "UDP"],
  ["<b>68</b>", "DHCP client / BOOTP", "DHCP — client side", "UDP"],
  ["<b>69</b>", "TFTP", "Trivial File Transfer Protocol", "UDP"],
  ["79", "Finger", "User information lookup (historic)", "TCP"],
  ["<b>80</b>", "HTTP", "HyperText Transfer Protocol", "TCP"],
  ["<b>88</b>", "Kerberos", "Network authentication", "TCP and UDP"],
  ["<b>110</b>", "POP3", "Post Office Protocol version 3", "TCP"],
  ["111", "RPC portmapper (rpcbind)", "Finds ports of RPC services such as NFS", "TCP and UDP"],
  ["119", "NNTP", "Network News Transfer Protocol (Usenet)", "TCP"],
  ["<b>123</b>", "NTP", "Network Time Protocol", "UDP"],
  ["135", "MS-RPC", "Microsoft RPC endpoint mapper", "TCP and UDP"],
  ["137–139", "NetBIOS", "Name (137 UDP), datagram (138 UDP), session (139 TCP) — old Windows sharing", "UDP / TCP"],
  ["<b>143</b>", "IMAP", "Internet Message Access Protocol", "TCP"],
  ["<b>161</b>", "SNMP", "Simple Network Management Protocol — queries to agents", "UDP"],
  ["<b>162</b>", "SNMP trap", "Traps to the manager", "UDP"],
  ["<b>179</b>", "BGP", "Border Gateway Protocol", "TCP"],
  ["194", "IRC", "Internet Relay Chat (6667 in practice)", "TCP"],
  ["<b>389</b>", "LDAP", "Lightweight Directory Access Protocol", "TCP and UDP"],
  ["<b>443</b>", "HTTPS", "HTTP over TLS (HTTP/3 and QUIC use UDP 443)", "TCP (and UDP)"],
  ["<b>445</b>", "SMB", "Server Message Block — Windows file sharing (direct)", "TCP"],
  ["<b>465</b>", "SMTPS", "SMTP over implicit TLS (submission)", "TCP"],
  ["<b>500</b>", "IKE / ISAKMP", "Internet Key Exchange for IPsec VPNs", "UDP"],
  ["<b>514</b>", "Syslog (UDP); rsh (TCP)", "System logging; remote shell", "UDP / TCP"],
  ["515", "LPD", "Line Printer Daemon", "TCP"],
  ["<b>520</b>", "RIP", "Routing Information Protocol (RIPng: 521)", "UDP"],
  ["546 / 547", "DHCPv6", "Client / server", "UDP"],
  ["554", "RTSP", "Real Time Streaming Protocol", "TCP and UDP"],
  ["<b>587</b>", "SMTP submission", "Mail from client to its own server (STARTTLS)", "TCP"],
  ["631", "IPP", "Internet Printing Protocol (CUPS)", "TCP"],
  ["<b>636</b>", "LDAPS", "LDAP over TLS", "TCP"],
  ["853", "DoT", "DNS over TLS", "TCP"],
  ["<b>989 / 990</b>", "FTPS", "FTP over TLS — data / control (implicit)", "TCP"],
  ["<b>993</b>", "IMAPS", "IMAP over TLS", "TCP"],
  ["<b>995</b>", "POP3S", "POP3 over TLS", "TCP"],
  ["1194", "OpenVPN", "Open-source SSL VPN", "UDP (or TCP)"],
  ["1433", "MS SQL Server", "Microsoft database", "TCP"],
  ["1521", "Oracle", "Oracle database listener", "TCP"],
  ["<b>1701</b>", "L2TP", "Layer 2 Tunnelling Protocol", "UDP"],
  ["<b>1723</b>", "PPTP", "Point-to-Point Tunnelling Protocol", "TCP (+ GRE, protocol 47)"],
  ["<b>1812 / 1813</b>", "RADIUS", "Authentication / accounting (old ports 1645 / 1646)", "UDP"],
  ["1883 / 8883", "MQTT", "IoT messaging / over TLS", "TCP"],
  ["<b>2049</b>", "NFS", "Network File System", "TCP and UDP"],
  ["3268", "Global Catalog", "Active Directory searches over LDAP", "TCP"],
  ["<b>3306</b>", "MySQL", "MySQL / MariaDB database", "TCP"],
  ["<b>3389</b>", "RDP", "Remote Desktop Protocol", "TCP and UDP"],
  ["3478", "STUN / TURN", "NAT traversal for WebRTC and VoIP", "UDP and TCP"],
  ["4500", "IPsec NAT-T", "IPsec through NAT", "UDP"],
  ["<b>5060</b>", "SIP", "Session Initiation Protocol (VoIP signalling)", "UDP and TCP"],
  ["<b>5061</b>", "SIPS", "SIP over TLS", "TCP"],
  ["5432", "PostgreSQL", "PostgreSQL database", "TCP"],
  ["5683", "CoAP", "Constrained Application Protocol (IoT)", "UDP"],
  ["5900", "VNC", "Virtual Network Computing (remote desktop)", "TCP"],
  ["6379", "Redis", "In-memory database", "TCP"],
  ["<b>8080</b>", "HTTP-alt", "Alternative HTTP / web proxy", "TCP"],
  ["27017", "MongoDB", "Document database", "TCP"])
+ h("Ways to remember")
+ ul("<b>Secure twins</b>: HTTP 80 → HTTPS <b>443</b>; IMAP 143 → <b>993</b>; POP3 110 → <b>995</b>; LDAP 389 → <b>636</b>; SMTP 25 → 465 / 587; FTP 21 → FTPS 990; Telnet 23 → SSH 22; SIP 5060 → 5061; DNS 53 → DoT 853.",
     "<b>Counting up</b>: 20, 21, 22, 23, 25 — FTP data, FTP control, SSH, Telnet, SMTP. <b>67/68</b> DHCP server/client, then <b>69</b> TFTP.",
     "<b>161/162</b>: SNMP, the second for traps. <b>1812/1813</b>: RADIUS authentication/accounting.",
     "<b>UDP-only family</b>: DHCP, TFTP, NTP, SNMP, RIP, syslog — small, simple, often broadcast. <b>Both UDP and TCP</b>: DNS, Kerberos, LDAP, NFS, SIP, RDP.",
     "Routing protocols differ: <b>RIP</b> uses UDP 520, <b>BGP</b> uses TCP 179, but <b>OSPF</b> (IP protocol 89) and <b>EIGRP</b> (88) have no port at all — they sit directly on IP.")
+ h("Port numbers vs IP protocol numbers")
+ table(["IP protocol number", "Protocol", "IP protocol number", "Protocol"],
  ["<b>1</b>", "ICMP", "<b>47</b>", "GRE"],
  ["<b>2</b>", "IGMP", "<b>50</b>", "ESP (IPsec)"],
  ["<b>6</b>", "TCP", "<b>51</b>", "AH (IPsec)"],
  ["<b>17</b>", "UDP", "58", "ICMPv6"],
  ["41", "IPv6 encapsulated in IPv4", "<b>88</b>", "EIGRP"],
  ["46", "RSVP", "<b>89</b>", "OSPF"],
  ["<b>132</b>", "SCTP", "112", "VRRP"])
+ p("The protocol number is in the <b>IP header</b> (section [[n-ipheader]]) and tells IP which protocol is inside; the port is in the <b>TCP/UDP header</b> and tells TCP/UDP which application is inside.")
+ h("Which layer? (TCP/IP model, with the OSI layer)")
+ table(["Protocol", "TCP/IP layer", "OSI layer", "Note"],
  ["HTTP, HTTPS, FTP, TFTP, SMTP, POP3, IMAP, DNS, DHCP, SNMP, Telnet, SSH, NTP, LDAP, SIP, RTSP, BGP", "Application", "Application (7)", "BGP is an application-layer protocol (runs on TCP) used for routing"],
  ["<b>TLS / SSL</b>", "Between application and transport", "Presentation (6) / session (5) in most books", "Exam answers differ; 'presentation layer' (encryption) is the usual choice"],
  ["MIME, JPEG, ASCII, encryption, compression", "Application", "Presentation (6)", "Data formats and translation"],
  ["NetBIOS, RPC, PPTP, SOCKS, SQL sessions", "Application", "Session (5)", "Dialogue control and sessions"],
  ["<b>TCP, UDP, SCTP</b>, QUIC", "Transport", "Transport (4)", "QUIC runs over UDP"],
  ["<b>IP, ICMP, IGMP, IPsec, OSPF, EIGRP, RIP routing decisions</b>", "Internet", "Network (3)", "ICMP and IGMP are carried inside IP but counted as network layer; RIP messages ride on UDP but RIP is often listed as network layer"],
  ["<b>ARP</b>", "Link (or 'between' internet and link)", "Network layer in most exam keys (Forouzan); it works on the layer 2–3 boundary", "Cisco texts and some books put it at layer 2 — if both options appear, pick network layer"],
  ["Ethernet, PPP, HDLC, Wi-Fi MAC, STP, VLAN 802.1Q, Frame Relay, ATM", "Link", "Data link (2)", "Section [[n-ethernet]]"],
  ["MPLS", "Between link and internet", "'Layer 2.5'", "Section [[n-hdlc]]"],
  ["Cables, hubs, repeaters, RS-232, DSL physical signalling, Bluetooth radio", "Link (physical part)", "Physical (1)", "—"])
+ h("VoIP: SIP, RTP and H.323")
+ table(["Protocol", "Role", "Key facts"],
  ["<b>SIP</b> (Session Initiation Protocol)", "<b>Signalling</b>: set up, change and end calls", "IETF, RFC 3261; text-based like HTTP; <b>5060</b> (UDP/TCP), <b>5061</b> (TLS). Addresses like sip:asha@rcf.example. Methods <b>INVITE</b>, <b>ACK</b>, <b>BYE</b>, CANCEL, <b>REGISTER</b>, OPTIONS. Elements: user agents, proxy server, <b>registrar</b>, redirect server. Replies use HTTP-style codes (180 Ringing, 200 OK)"],
  ["<b>SDP</b> (Session Description Protocol)", "Describes the media inside SIP messages", "Codec, IP address and port for the audio/video"],
  ["<b>RTP</b> (Real-time Transport Protocol)", "Carries the <b>voice and video</b> itself", "RFC 3550; over <b>UDP</b>, usually an <b>even</b> port; 12-byte header with <b>sequence number</b> (detect loss/reorder), <b>timestamp</b> (playout timing, jitter), <b>SSRC</b> (source ID), payload type. Does <b>not</b> guarantee delivery or QoS"],
  ["<b>RTCP</b> (RTP Control Protocol)", "Quality feedback: loss, jitter, delay; lip-sync", "Next <b>odd</b> port after RTP; limited to about 5% of the session bandwidth"],
  ["SRTP", "Secure RTP", "Encryption and authentication of media"],
  ["<b>H.323</b>", "Complete <b>ITU-T</b> suite for packet voice/video", "Older, binary. Parts: <b>terminal, gateway</b> (to the phone network), <b>gatekeeper</b> (address translation, admission control), <b>MCU</b> (multipoint conferences). Signalling H.225 (Q.931 call set-up on TCP <b>1720</b>; RAS on UDP 1719), H.245 media control, codecs G.711, G.729"],
  ["MGCP / H.248 (Megaco)", "Media gateway control", "A central call agent controls simple gateways"])
+ table(["Point", "SIP", "H.323"],
  ["Made by", "IETF", "ITU-T"],
  ["Format", "Text (like HTTP)", "Binary (ASN.1)"],
  ["Complexity", "Simple, modular", "Large suite of protocols"],
  ["Today", "Dominant (VoIP phones, 4G VoLTE uses SIP/IMS)", "Older video-conferencing systems"])
+ table(["Codec", "Bit rate", "Note"],
  ["<b>G.711</b> (PCM, μ-law / A-law)", "<b>64 kbps</b>", "Telephone quality; 8,000 samples/s × 8 bits"],
  ["<b>G.729</b>", "<b>8 kbps</b>", "Compressed; common on WAN links"],
  ["G.722", "64 kbps", "Wideband ('HD voice')"],
  ["Opus", "6–510 kbps", "Modern, adaptive; used by WebRTC, WhatsApp"])
+ example("G.711 voice with 20 ms of speech per packet. Payload = 64,000 × 0.02 ÷ 8 = <b>160 bytes</b>. Headers: RTP 12 + UDP 8 + IPv4 20 = 40 bytes, so each packet is 200 bytes. "
          "Packets per second = 1 ÷ 0.02 = 50. Bandwidth at the IP layer = 200 × 8 × 50 = <b>80 kbps</b> per direction (not 64). "
          "With G.729: payload 8,000 × 0.02 ÷ 8 = 20 bytes, packet 60 bytes, 60 × 8 × 50 = <b>24 kbps</b> — the headers are now two-thirds of the traffic.", "Numerical: VoIP bandwidth")
+ p("Voice quality targets: one-way delay under <b>150 ms</b> (ITU-T G.114), jitter under about 30 ms, loss under 1%. A <b>jitter buffer</b> at the receiver delays playout slightly to smooth out variation (section [[n-qos]]).")
+ h("Streaming protocols")
+ table(["Protocol", "What it does", "Transport / port"],
  ["<b>RTSP</b> (Real Time Streaming Protocol)", "'VCR remote control' for media servers: SETUP, PLAY, PAUSE, TEARDOWN; the media itself goes by RTP. Used by IP (CCTV) cameras", "TCP/UDP <b>554</b>"],
  ["<b>RTMP</b> (Real-Time Messaging Protocol)", "Adobe Flash-era protocol; still used to send live video from the broadcaster to platforms (ingest)", "TCP <b>1935</b>"],
  ["<b>HLS</b> (HTTP Live Streaming)", "Apple; video cut into short segments listed in an <b>.m3u8</b> playlist; fetched over ordinary HTTP", "TCP 80/443"],
  ["<b>MPEG-DASH</b>", "International standard like HLS; manifest file (MPD)", "TCP 80/443"],
  ["<b>WebRTC</b>", "Real-time audio/video and data <b>between browsers</b>: SRTP for media, SCTP for data, ICE/STUN/TURN for NAT traversal", "UDP (mainly)"])
+ ul("Most video today (YouTube, Netflix, Hotstar) is <b>stored video streamed over HTTP</b> with <b>adaptive bitrate</b>: the player measures throughput and asks for higher- or lower-quality segments as conditions change. It is delivered from <b>CDN</b> servers close to the viewer (section [[n-modern]]).",
     "Live, interactive media (calls, video meetings) uses RTP over UDP (or WebRTC), where low delay matters more than perfect delivery.")
+ trap("Common swaps: POP3 <b>110</b> vs IMAP <b>143</b>; SNMP <b>161</b> vs trap <b>162</b>; DHCP server <b>67</b> vs client <b>68</b>; FTP data <b>20</b> vs control <b>21</b>; SSH 22 vs Telnet 23; LDAP 389 vs LDAPS 636; RDP 3389 vs MySQL 3306. "
       "DNS is UDP <b>and</b> TCP 53; TFTP is UDP, FTP is TCP. OSPF and EIGRP have <b>protocol numbers</b> (89, 88), not ports. SIP is signalling; <b>RTP</b> carries the voice. RTP runs over UDP and gives no QoS guarantee. "
       "A G.711 call needs about <b>80 kbps</b> on the wire, not 64.")
+ key("Ports: FTP <b>20/21</b>, SSH <b>22</b>, Telnet <b>23</b>, SMTP <b>25</b> (587, 465), DNS <b>53</b>, DHCP <b>67/68</b>, TFTP <b>69</b>, HTTP <b>80</b>, Kerberos 88, POP3 <b>110</b>, NTP <b>123</b>, IMAP <b>143</b>, SNMP <b>161/162</b>, BGP <b>179</b>, LDAP <b>389</b>, HTTPS <b>443</b>, SMB <b>445</b>, IKE 500, syslog <b>514</b>, RIP <b>520</b>, LDAPS 636, IMAPS <b>993</b>, POP3S <b>995</b>, L2TP 1701, PPTP 1723, RADIUS <b>1812/1813</b>, NFS 2049, MySQL 3306, RDP <b>3389</b>, SIP <b>5060/5061</b>, HTTP-alt 8080. "
      "Protocol numbers: ICMP 1, IGMP 2, TCP 6, UDP 17, GRE 47, ESP 50, AH 51, EIGRP 88, OSPF 89, SCTP 132. VoIP: <b>SIP</b> (IETF, text, signalling) + <b>RTP/RTCP</b> (media over UDP, even/odd ports); <b>H.323</b> (ITU-T: terminal, gateway, gatekeeper, MCU). "
      "G.711 = 64 kbps (≈ 80 kbps with headers), G.729 = 8 kbps. Streaming: RTSP 554, RTMP 1935, HLS/DASH over HTTP, WebRTC.", "Most likely to be asked")
)),

]
