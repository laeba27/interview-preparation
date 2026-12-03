from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 5 — Routing"
NAV = "Routing"

GRAPH_SVG = """<figure class="diagram">
<svg viewBox="0 0 680 310" role="img" aria-label="Six routers A to F with link costs: A-B 2, A-C 5, A-D 1, B-C 3, B-D 2, C-D 3, C-E 1, C-F 5, D-E 1, E-F 2. Highlighted shortest-path tree from A: A-B, A-D, D-E, E-C, E-F.">
  <path class="d-line" d="M70 150L430 60"/>
  <path class="d-line" d="M230 60L430 60"/>
  <path class="d-line" d="M230 60L230 240"/>
  <path class="d-line" d="M430 60L230 240"/>
  <path class="d-line" d="M430 60L590 150"/>
  <path class="d-line-accent" d="M70 150L230 60"/>
  <path class="d-line-accent" d="M70 150L230 240"/>
  <path class="d-line-accent" d="M230 240L430 240"/>
  <path class="d-line-accent" d="M430 240L430 60"/>
  <path class="d-line-accent" d="M430 240L590 150"/>
  <text class="d-mono" x="136" y="96">2</text>
  <text class="d-mono" x="136" y="214">1</text>
  <text class="d-mono" x="300" y="82">5</text>
  <text class="d-mono" x="326" y="50">3</text>
  <text class="d-mono" x="212" y="172">2</text>
  <text class="d-mono" x="350" y="162">3</text>
  <text class="d-mono" x="440" y="176">1</text>
  <text class="d-mono" x="516" y="96">5</text>
  <text class="d-mono" x="326" y="262">1</text>
  <text class="d-mono" x="518" y="214">2</text>
  <circle class="d-fill-accent" cx="70" cy="150" r="20"/><circle class="d-box-accent" cx="70" cy="150" r="20"/>
  <circle class="d-box" cx="230" cy="60" r="20"/><circle class="d-box" cx="230" cy="240" r="20"/>
  <circle class="d-box" cx="430" cy="60" r="20"/><circle class="d-box" cx="430" cy="240" r="20"/>
  <circle class="d-box" cx="590" cy="150" r="20"/>
  <text class="d-accent-text" x="70" y="155" text-anchor="middle">A</text>
  <text class="d-label" x="230" y="65" text-anchor="middle">B</text>
  <text class="d-label" x="230" y="245" text-anchor="middle">D</text>
  <text class="d-label" x="430" y="65" text-anchor="middle">C</text>
  <text class="d-label" x="430" y="245" text-anchor="middle">E</text>
  <text class="d-label" x="590" y="155" text-anchor="middle">F</text>
  <text class="d-sub" x="20" y="286">accent = shortest-path tree from A</text>
  <text class="d-sub" x="20" y="304">A→B 2, A→D 1, A→E 2, A→C 3, A→F 4</text>
</svg>
<figcaption>The network used for the distance-vector example in this section and the Dijkstra example in section [[n-ls]]. Numbers are link costs. The accent links form the shortest-path tree from A: every route from A, except the one to B, leaves through D.</figcaption>
</figure>
"""

AS_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 240" role="img" aria-label="Three autonomous systems. AS 300 originates 10.0.0.0/8 and tells AS 200 over eBGP with AS_PATH 300. AS 200 carries it across with iBGP between its two border routers and an IGP inside, then tells AS 100 over eBGP with AS_PATH 200 300.">
  <rect class="d-box" x="20" y="30" width="200" height="140" rx="10"/>
  <rect class="d-box" x="280" y="30" width="200" height="140" rx="10"/>
  <rect class="d-box" x="540" y="30" width="200" height="140" rx="10"/>
  <text class="d-label" x="40" y="54">AS 100 (stub)</text>
  <text class="d-label" x="300" y="54">AS 200 (transit)</text>
  <text class="d-label" x="560" y="54">AS 300</text>
  <rect class="d-box" x="140" y="84" width="60" height="36" rx="5"/><text class="d-label" x="170" y="107" text-anchor="middle">R1</text>
  <rect class="d-box" x="300" y="84" width="60" height="36" rx="5"/><text class="d-label" x="330" y="107" text-anchor="middle">R2</text>
  <rect class="d-box" x="400" y="84" width="60" height="36" rx="5"/><text class="d-label" x="430" y="107" text-anchor="middle">R3</text>
  <rect class="d-box" x="560" y="84" width="60" height="36" rx="5"/><text class="d-label" x="590" y="107" text-anchor="middle">R4</text>
  <path class="d-line-accent" d="M200 102H300"/>
  <path class="d-line-accent" d="M460 102H560"/>
  <path class="d-dash" d="M360 102H400"/>
  <text class="d-accent-text" x="250" y="94" text-anchor="middle">eBGP</text>
  <text class="d-accent-text" x="510" y="94" text-anchor="middle">eBGP</text>
  <text class="d-sub" x="380" y="140" text-anchor="middle">iBGP (dashed) + IGP</text>
  <text class="d-sub" x="380" y="156" text-anchor="middle">(OSPF / IS-IS) inside</text>
  <text class="d-sub" x="650" y="140" text-anchor="middle">originates</text>
  <text class="d-mono" x="650" y="156" text-anchor="middle">10.0.0.0/8</text>
  <path class="d-line" d="M640 196H120"/><path class="d-arrow" d="M116 196l8-4v8z"/>
  <text class="d-mono" x="560" y="216" text-anchor="middle">AS_PATH: 300</text>
  <text class="d-mono" x="250" y="216" text-anchor="middle">AS_PATH: 200 300</text>
  <text class="d-sub" x="380" y="232" text-anchor="middle">each AS adds its own number in front as the route is passed on</text>
</svg>
<figcaption>BGP between autonomous systems. eBGP runs between neighbouring ASes, iBGP between routers of the same AS, and an IGP such as OSPF carries routes inside each AS. A router that sees its own AS number in an AS_PATH rejects the route, which prevents loops.</figcaption>
</figure>
"""

SECTIONS = [

S("n-routing", "Routing Basics: Tables, Metrics, Administrative Distance and Kinds of Routing", (
plain("<b>Routing</b> is the job of finding a good path from one network to another and writing the result into each router's <b>routing table</b>. <b>Forwarding</b> then uses that table for every packet (section [[n-nl]]).",
      "A route can be typed in by hand (<b>static</b>) or learned automatically from other routers through a <b>routing protocol</b> (<b>dynamic</b>).",
      analogy="A routing table is the signboard at a highway junction: 'Pune — take exit 2; Nashik — exit 3; everything else — straight on' (the last one is the default route). Static routes are signboards painted once; dynamic routing is a traffic app that redraws them when a road closes.")
+ h("What a routing table entry holds")
+ table(["Destination", "Prefix", "Next hop (gateway)", "Interface", "Metric", "Flags", "Source"],
  ["192.168.1.0", "/24", "— (directly connected)", "eth0", "0", "U", "Connected"],
  ["10.0.0.0", "/8", "192.168.1.254", "eth0", "2", "UG", "RIP"],
  ["172.16.5.10", "/32", "192.168.1.253", "eth0", "1", "UGH", "Static (host route)"],
  ["0.0.0.0", "/0", "192.168.1.1", "eth0", "—", "UG", "Static (<b>default route</b>)"])
+ ul("Flags (Unix <i>route</i> / <i>netstat -r</i>): <b>U</b> = up, <b>G</b> = via a gateway (not directly connected), <b>H</b> = host route (/32), D = added by an ICMP redirect, M = modified by a redirect.",
     "<b>Default route</b> 0.0.0.0/0 (IPv6 ::/0) matches every address with the shortest possible prefix, so it is used only when nothing else matches. Cisco calls its next hop the <b>gateway of last resort</b>.",
     "A <b>host route</b> (/32) points at one machine; a <b>network route</b> at a whole prefix.")
+ h("What a router does with each packet")
+ ol("Check the header (version, checksum, TTL). If TTL becomes 0 after decrementing, drop it and send ICMP Time Exceeded.",
     "Look up the destination with <b>longest prefix match</b> (section [[n-cidr]]). No match and no default route → drop and send ICMP Destination Unreachable.",
     "Decrement TTL, recompute the header checksum, fragment if needed (IPv4).",
     "Find the next hop's MAC address with ARP, wrap the packet in a new frame and send it out of the chosen interface.")
+ h("Static vs dynamic routing")
+ table(["", "Static", "Dynamic"],
  ["How routes appear", "Typed in by the administrator", "Learned from routing protocols (RIP, OSPF, EIGRP, BGP)"],
  ["Reacts to failures", "No (until someone edits it)", "Yes, automatically"],
  ["Overhead", "None (no updates, no CPU)", "Bandwidth for updates, CPU, memory"],
  ["Security", "Better (nothing to spoof)", "Needs authentication"],
  ["Suits", "Small or stub networks, default routes, backup routes", "Medium and large networks"],
  ["Cisco example", "<i>ip route 10.0.0.0 255.0.0.0 192.168.1.254</i>", "<i>router ospf 1</i>"])
+ p("A <b>floating static route</b> is a static route given a <b>higher</b> administrative distance than the dynamic one, so it is used only as a backup when the dynamic route disappears.")
+ h("Metrics: how 'best' is measured")
+ table(["Metric", "Used by"],
  ["<b>Hop count</b> (number of routers)", "<b>RIP</b>"],
  ["<b>Cost</b> based on bandwidth (10<sup>8</sup> / bandwidth)", "<b>OSPF</b>"],
  ["<b>Composite</b>: bandwidth + delay (and optionally load, reliability)", "<b>EIGRP</b> (and old IGRP)"],
  ["Per-interface cost (default 10)", "IS-IS"],
  ["<b>Path attributes and policy</b> (AS_PATH length, LOCAL_PREF …)", "<b>BGP</b>"],
  ["Others in theory", "Delay, load, reliability, MTU, monetary cost"])
+ h("Administrative distance (AD): which source to believe")
+ p("If a router learns the <b>same prefix</b> from two different sources, it cannot compare a RIP hop count with an OSPF cost. It uses the <b>administrative distance</b> (Cisco's trust rating): <b>lower AD wins</b>.")
+ table(["Route source", "AD", "Route source", "AD"],
  ["<b>Directly connected</b>", "<b>0</b>", "<b>OSPF</b>", "<b>110</b>"],
  ["<b>Static</b>", "<b>1</b>", "IS-IS", "115"],
  ["EIGRP summary", "5", "<b>RIP</b>", "<b>120</b>"],
  ["<b>eBGP</b>", "<b>20</b>", "EIGRP external", "170"],
  ["<b>EIGRP internal</b>", "<b>90</b>", "<b>iBGP</b>", "<b>200</b>"],
  ["IGRP", "100", "Unknown / unusable", "<b>255</b> (never installed)"])
+ example("A router learns 10.1.0.0/16 from OSPF (cost 20), from RIP (2 hops) and from a static route. It installs the <b>static</b> route (AD 1). If the static route is removed, it picks <b>OSPF</b> (110 &lt; 120), even though RIP's 2 hops 'looks' shorter. "
          "Now suppose OSPF also knows 10.1.1.0/24. A packet to 10.1.1.5 follows the <b>/24 OSPF route</b> — the longest prefix is chosen first; AD only breaks ties between routes to the <b>same</b> prefix; metric breaks ties inside one protocol.", "Worked example: AD vs metric vs prefix")
+ h("Autonomous systems, IGP and EGP")
+ ul("An <b>autonomous system (AS)</b> is a group of networks and routers under <b>one administration</b> with one routing policy — an ISP, a large company or a university. Each has an <b>AS number</b> (ASN) from IANA → RIRs.",
     "ASNs were 16-bit (1 – 65,535; <b>64,512 – 65,534 private</b>); since 2007 they are 32-bit (about 4.29 billion).",
     "<b>IGP</b> (Interior Gateway Protocol) = routing <b>inside</b> one AS (intra-domain): <b>RIP, OSPF, IS-IS, EIGRP</b>.",
     "<b>EGP</b> (Exterior Gateway Protocol) = routing <b>between</b> ASes (inter-domain): today only <b>BGP</b>. ('EGP' was also the name of an old protocol, RFC 904, replaced by BGP.)",
     "Kinds of AS: <b>stub</b> (one connection to the outside), <b>multihomed</b> (several connections, carries no transit traffic), <b>transit</b> (carries traffic between other ASes, e.g. an ISP).")
+ h("Classifying routing algorithms")
+ table(["Basis", "Kinds", "Examples"],
  ["Adapts to changes?", "<b>Non-adaptive (static)</b>: routes computed in advance; <b>Adaptive (dynamic)</b>: routes change with topology and load", "Static: shortest-path computed offline, flooding. Adaptive: DV, LS"],
  ["Where computed", "<b>Centralised / global</b> (every router knows the whole map) vs <b>distributed / decentralised</b> (each knows only its neighbours)", "Global: link state. Decentralised: distance vector"],
  ["Scope", "<b>Intra-domain</b> vs <b>inter-domain</b>", "OSPF vs BGP"],
  ["Algorithm family", "<b>Distance vector</b>, <b>link state</b>, <b>path vector</b>", "RIP; OSPF, IS-IS; BGP"],
  ["Structure", "Flat vs <b>hierarchical</b>", "OSPF areas, IS-IS levels"])
+ h("Special techniques (Tanenbaum's list)")
+ ul("<b>Optimality principle</b>: if router J is on the best path from I to K, then the best path from J to K lies on the same route. So the best paths to one destination form a tree, the <b>sink tree</b>, with no loops.",
     "<b>Flooding</b>: send every incoming packet out on <b>every</b> line except the one it came in on. Always finds the shortest path (it tries all) and is very robust (used in military networks and for spreading link-state packets), but makes huge numbers of duplicates. Controls: a <b>hop counter</b> (start at the network diameter, drop at 0), <b>sequence numbers</b> so each router floods a packet only once, and <b>selective flooding</b> (only on lines going roughly the right way).",
     "<b>Hierarchical routing</b>: routers are grouped into <b>regions</b>; a router knows every router in its own region but keeps just <b>one entry per other region</b>. Tables shrink at the cost of slightly longer paths.",
     "<b>Source routing</b>: the sender lists the path in the packet (IPv4 option, IPv6 routing header).",
     "<b>Random walk</b>, <b>multipath</b> (equal-cost multipath, ECMP) and <b>hot-potato</b> (hand the packet to another AS as early as possible).")
+ example("720 routers. Flat: each router's table has <b>720</b> entries. Two levels — 24 regions of 30 routers: 30 local + 23 other regions = <b>53</b> entries. "
          "Three levels — 8 clusters × 9 regions × 10 routers: 10 local + 8 other regions in the cluster + 7 other clusters = <b>25</b> entries. "
          "(Kamoun and Kleinrock: the best number of levels for N routers is ln N, giving about e ln N entries — about 18 for 720.)", "Worked example: hierarchical routing (Tanenbaum)")
+ h("Unicast routing protocols at a glance")
+ table(["Protocol", "Type", "Algorithm", "Metric", "Runs over", "AD"],
  ["<b>RIP</b> v1/v2", "IGP, distance vector", "Bellman–Ford", "Hop count (max 15)", "<b>UDP 520</b>", "120"],
  ["<b>OSPF</b>", "IGP, link state", "Dijkstra (SPF)", "Cost = 10<sup>8</sup>/bandwidth", "<b>IP protocol 89</b>", "110"],
  ["<b>IS-IS</b>", "IGP, link state", "Dijkstra", "Cost (default 10 per link)", "<b>Directly on layer 2</b> (CLNS)", "115"],
  ["<b>EIGRP</b>", "IGP, advanced DV ('hybrid')", "DUAL", "Bandwidth + delay", "<b>IP protocol 88</b>", "90 / 170"],
  ["<b>BGP-4</b>", "EGP, path vector", "Best-path selection by attributes", "Policy / attributes", "<b>TCP 179</b>", "20 / 200"])
+ trap("Lower <b>AD</b> wins between protocols; lower <b>metric</b> wins inside one protocol; but <b>longest prefix</b> beats both. RIP (120) loses to OSPF (110), which loses to EIGRP (90), which loses to static (1).")
+ trap("BGP is the <b>only</b> EGP in use. RIP, OSPF, IS-IS and EIGRP are all IGPs. Flooding is a <b>non-adaptive</b> (static) algorithm even though it always finds the shortest path.")
+ key("Routing builds the table (control plane); forwarding uses it. Entry = destination, mask, next hop, interface, metric. Default route 0.0.0.0/0 = gateway of last resort. Static: manual, no overhead, no failover; dynamic: protocols. Metrics: RIP hops, OSPF cost 10<sup>8</sup>/BW, EIGRP bandwidth + delay, BGP policy. AD: connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, IS-IS 115, RIP 120, EIGRP external 170, iBGP 200, 255 unusable. AS = one administration; IGP inside (RIP, OSPF, IS-IS, EIGRP), EGP between (BGP). Non-adaptive: shortest path, flooding; adaptive: DV, LS. Hierarchical routing shrinks tables (720 routers → 53 or 25 entries).", "Most likely to be asked")
)),

S("n-dv", "Distance Vector Routing (Bellman–Ford) and RIP", (
plain("In <b>distance vector</b> routing, every router keeps a list (vector) of its <b>best known distance to every destination</b> and the <b>next hop</b> for it. Periodically each router sends its whole vector <b>only to its neighbours</b>. Each router then updates its own table using the neighbours' vectors. Nobody ever sees the whole map.",
      "Rule (Bellman–Ford equation): <b>D<sub>x</sub>(y) = min over neighbours v of { c(x, v) + D<sub>v</sub>(y) }</b> — my distance to y is the smallest of (cost to reach a neighbour + that neighbour's distance to y).",
      analogy="Asking for directions on a road trip. You don't have a map. Each village tells only its neighbouring villages: 'from me, Delhi is 200 km'. You add the distance to that village and choose the smallest total. Rumours spread village to village until everyone knows.")
+ GRAPH_SVG
+ h("Worked table update 1: router A over two exchanges")
+ p("Start: every router knows only its own links. A's table: A 0, B 2, C 5, D 1, E ∞, F ∞. A then receives the first vectors from its neighbours B (link cost 2), C (5) and D (1).")
+ table(["To", "Via B: 2 + D<sub>B</sub>", "Via C: 5 + D<sub>C</sub>", "Via D: 1 + D<sub>D</sub>", "A's new entry"],
  ["B", "2 + 0 = <b>2</b>", "5 + 3 = 8", "1 + 2 = 3", "<b>2, via B</b>"],
  ["C", "2 + 3 = 5", "5 + 0 = 5", "1 + 3 = <b>4</b>", "<b>4, via D</b> (better than the direct 5)"],
  ["D", "2 + 2 = 4", "5 + 3 = 8", "1 + 0 = <b>1</b>", "<b>1, via D</b>"],
  ["E", "2 + ∞", "5 + 1 = 6", "1 + 1 = <b>2</b>", "<b>2, via D</b>"],
  ["F", "2 + ∞", "5 + 5 = <b>10</b>", "1 + ∞", "<b>10, via C</b>"])
+ example("In the same round, D also updated itself: D to C = min(3, 1 + 1) = 2 via E; D to F = 1 + 2 = 3 via E. "
          "In the <b>second</b> exchange A hears D's new vector: C = 1 + 2 = <b>3 via D</b>, F = 1 + 3 = <b>4 via D</b>. "
          "Further exchanges change nothing: A's final table is <b>B 2 (B), C 3 (D), D 1 (D), E 2 (D), F 4 (D)</b> — exactly the answer Dijkstra gives in section [[n-ls]].", "After the second exchange")
+ h("Worked table update 2: Tanenbaum-style (router J)")
+ p("Router J has neighbours A, I, H, K with measured delays <b>JA = 8, JI = 10, JH = 12, JK = 6</b>. It has just received these vectors. J's old table is <b>not used</b> — the new table comes only from link cost + neighbour's vector.")
+ table(["To", "A says", "I says", "H says", "K says", "J's new delay", "Line"],
  ["A", "0", "24", "20", "21", "min(8, 34, 32, 27) = <b>8</b>", "A"],
  ["B", "12", "36", "31", "28", "min(20, 46, 43, 34) = <b>20</b>", "A"],
  ["C", "25", "18", "19", "36", "min(33, 28, 31, 42) = <b>28</b>", "I"],
  ["D", "40", "27", "8", "24", "min(48, 37, 20, 30) = <b>20</b>", "H"],
  ["E", "14", "7", "30", "22", "min(22, 17, 42, 28) = <b>17</b>", "I"],
  ["F", "23", "20", "19", "40", "min(31, 30, 31, 46) = <b>30</b>", "I"],
  ["G", "18", "31", "6", "31", "min(26, 41, 18, 37) = <b>18</b>", "H"],
  ["H", "17", "20", "0", "19", "min(25, 30, 12, 25) = <b>12</b>", "H"],
  ["I", "21", "0", "14", "22", "min(29, 10, 26, 28) = <b>10</b>", "I"],
  ["J", "—", "—", "—", "—", "<b>0</b>", "—"],
  ["K", "24", "22", "7", "0", "min(32, 32, 19, 6) = <b>6</b>", "K"],
  ["L", "29", "33", "9", "9", "min(37, 43, 21, 15) = <b>15</b>", "K"])
+ h("The count-to-infinity problem")
+ plain("Distance vector learns <b>good news fast</b> but <b>bad news slowly</b>. When a link fails, routers keep believing each other's out-of-date routes and the distance climbs by small steps towards 'infinity'.")
+ example("Five routers in a line: A – B – C – D – E, every link cost 1. Distances to A are B 1, C 2, D 3, E 4. Now <b>A goes down</b>. "
          "B no longer hears from A, but C says 'I can reach A in 2', so B sets 3 via C — not knowing that C's route goes through B itself. Then C sees B = 3 and sets 4, and so on:", "Worked example: counting to infinity")
+ table(["After exchange", "B", "C", "D", "E"],
  ["Before failure", "1", "2", "3", "4"],
  ["1", "3", "2", "3", "4"], ["2", "3", "4", "3", "4"], ["3", "5", "4", "5", "4"], ["4", "5", "6", "5", "6"],
  ["5", "7", "6", "7", "6"], ["6", "7", "8", "7", "8"], ["…", "…", "…", "…", "…"],
  ["14", "15", "16", "15", "16"], ["15", "16 (∞)", "16 (∞)", "16 (∞)", "16 (∞)"])
+ p("With RIP's 'infinity' of 16 it takes <b>15 exchanges</b> (about 15 × 30 s = 7.5 minutes) for everyone to agree that A is unreachable. The reverse — <b>A coming back up</b> — spreads in only <b>4 exchanges</b> (one hop per exchange: B learns 1, then C 2, D 3, E 4).")
+ h("Fixes")
+ table(["Fix", "Idea"],
  ["<b>Maximum metric</b> ('infinity')", "Define a small infinity (RIP: <b>16</b>) so the counting ends"],
  ["<b>Split horizon</b>", "Never advertise a route back out of the interface you learned it from. (C would not tell B about A.)"],
  ["<b>Split horizon with poison reverse</b>", "Do advertise it back, but with metric <b>∞</b> (16): 'don't route to A through me'"],
  ["<b>Route poisoning</b>", "When a route fails, advertise it at once with metric ∞ instead of just deleting it"],
  ["<b>Triggered updates</b>", "Send an update immediately when something changes, instead of waiting for the 30-s timer"],
  ["<b>Hold-down timer</b>", "After a route goes bad, ignore news of a <i>worse</i> route to it for a while (180 s in Cisco RIP)"])
+ p("Split horizon cures two-router loops but <b>not</b> loops of three or more routers. Only link-state routing or a protocol like EIGRP's DUAL removes the problem fully.")
+ h("RIP — Routing Information Protocol")
+ table(["Feature", "RIPv1 (RFC 1058)", "RIPv2 (RFC 2453)", "RIPng (RFC 2080)"],
  ["Addressing", "<b>Classful</b> (no mask sent)", "<b>Classless</b> (mask sent; VLSM, CIDR)", "IPv6"],
  ["Updates sent to", "Broadcast 255.255.255.255", "Multicast <b>224.0.0.9</b>", "Multicast FF02::9"],
  ["Transport", "<b>UDP 520</b>", "<b>UDP 520</b>", "<b>UDP 521</b>"],
  ["Authentication", "No", "Yes (plain text, MD5)", "Uses IPsec"],
  ["Next-hop field, route tags", "No", "Yes", "Yes"])
+ ul("Metric = <b>hop count</b>; maximum <b>15</b>; <b>16 = infinity</b> (unreachable). So RIP suits small networks only.",
     "<b>Update timer 30 s</b> (whole table every 30 s, with a little random jitter).",
     "Timers — Forouzan / RFC: <b>timeout (expiration) 180 s</b>, then <b>garbage-collection 120 s</b> before deletion. Cisco: update 30, invalid 180, hold-down 180, flush 240 s.",
     "Up to <b>25 routes</b> per RIP message (each route entry 20 bytes); AD <b>120</b>; supports equal-cost load balancing.",
     "RIP is an <b>application-layer</b> program (it runs over UDP) that serves the network layer.")
+ trap("RIP's maximum <b>reachable</b> distance is <b>15</b> hops; 16 means unreachable. RIPv1 is classful and broadcasts; RIPv2 is classless and multicasts to 224.0.0.9. Both use <b>UDP 520</b> (RIPng 521).")
+ trap("In a DV update, compute from <b>link cost + neighbour's vector</b> only; ignore the router's own old table. A neighbour's vector already includes that neighbour's own 0 for itself.")
+ key("DV = Bellman–Ford: D<sub>x</sub>(y) = min<sub>v</sub>{c(x,v) + D<sub>v</sub>(y)}; whole table sent to neighbours only, periodically; each router knows only next hop + distance ('routing by rumour'). Good news fast, bad news slow → <b>count-to-infinity</b>; fixes: max metric 16, split horizon, poison reverse, route poisoning, triggered updates, hold-down. RIP: hop count, max 15, 16 = ∞, updates every 30 s, timeout 180 s, garbage 120 s, UDP 520 (RIPng 521), RIPv2 multicast 224.0.0.9, AD 120, 25 routes per message.", "Most likely to be asked")
)),

S("n-ls", "Link State Routing (Dijkstra), OSPF and IS-IS", (
plain("In <b>link state</b> routing, every router learns the <b>complete map</b> of the network. Each router tells <b>everyone</b> (by flooding) about <b>its own links</b> and their costs. With the full map, each router runs <b>Dijkstra's shortest-path algorithm</b> on its own and builds its table.",
      "Compare: distance vector tells <b>neighbours</b> about <b>everything</b>; link state tells <b>everyone</b> about <b>neighbours</b>.",
      analogy="Instead of asking villagers for directions, every village posts a notice of its own roads to all other villages. Soon everyone has the whole district map and can plan the shortest trip themselves.")
+ h("Five steps of link state routing (Tanenbaum)")
+ ol("<b>Discover neighbours</b> — send HELLO packets on each link.",
     "<b>Measure the cost</b> of each link (set by the admin or from bandwidth / delay).",
     "<b>Build a link state packet (LSP / LSA)</b>: sender ID, <b>sequence number</b>, <b>age</b>, and the list of neighbours with costs.",
     "<b>Flood</b> the LSP reliably to every router. A router forwards a new LSP on all other links; it drops one whose sequence number it has already seen. The <b>age</b> field counts down so stale LSPs eventually die.",
     "<b>Compute</b> shortest paths with Dijkstra and fill the routing table.")
+ h("Dijkstra's algorithm")
+ ol("Put the source in the set <b>N'</b> (nodes whose shortest distance is final). Set D(v) = link cost for neighbours of the source and ∞ for the others.",
     "Pick the node w not in N' with the <b>smallest D(w)</b>; add it to N'.",
     "For every neighbour v of w not in N': D(v) = min( D(v), D(w) + c(w, v) ). Remember the predecessor when D(v) improves.",
     "Repeat until all nodes are in N'. Follow predecessors back to get each path; the first hop gives the forwarding entry.")
+ example("Source <b>A</b> in the six-router network drawn in section [[n-dv]] (A-B 2, A-C 5, A-D 1, B-C 3, B-D 2, C-D 3, C-E 1, C-F 5, D-E 1, E-F 2). Each cell is D(v), predecessor; the bold cell in each row is the smallest value, which becomes permanent in the next step.", "Worked example: Dijkstra table")
+ table(["Step", "N'", "B", "C", "D", "E", "F"],
  ["0", "A", "2, A", "5, A", "<b>1, A</b>", "∞", "∞"],
  ["1", "A D", "<b>2, A</b>", "4, D", "", "2, D", "∞"],
  ["2", "A D B", "", "4, D", "", "<b>2, D</b>", "∞"],
  ["3", "A D B E", "", "<b>3, E</b>", "", "", "4, E"],
  ["4", "A D B E C", "", "", "", "", "<b>4, E</b>"],
  ["5", "A D B E C F", "", "", "", "", ""])
+ ul("Step 1: D (cost 1) is closest. Through D: C = 1 + 3 = 4 (better than 5), E = 1 + 1 = 2, B = 1 + 2 = 3 (not better than 2).",
     "Step 2: B and E tie at 2; either may be taken first (here B). Nothing improves through B.",
     "Step 3: E (2). Through E: C = 2 + 1 = 3 (better than 4), F = 2 + 2 = 4.",
     "Steps 4–5: C (3), then F (4). Through C, F would be 3 + 5 = 8 — no improvement.",
     "<b>Result</b>: B 2 (A-B), C 3 (A-D-E-C), D 1 (A-D), E 2 (A-D-E), F 4 (A-D-E-F). <b>A's forwarding table</b>: to B → link to B; to C, D, E, F → link to D.")
+ ul("Running time: <b>O(n²)</b> with a simple array for n routers; <b>O((n + e) log n)</b> with a heap. Bellman–Ford is O(n·e).",
     "Dijkstra needs <b>non-negative</b> link costs; Bellman–Ford can handle negative costs and detect negative cycles.",
     "If link costs depend on <b>load</b>, routes can <b>oscillate</b> (all traffic moves to the cheap path, which then becomes expensive). Real protocols use fixed costs.")
+ h("Distance vector vs link state")
+ table(["", "Distance vector", "Link state"],
  ["Knowledge", "Only neighbours' vectors (no full map)", "<b>Full topology</b> of the area"],
  ["Sends", "Whole routing table", "Only its own links (LSA)"],
  ["Sent to", "<b>Neighbours</b> only", "<b>All routers</b> (flooding)"],
  ["When", "Periodically (RIP 30 s)", "When something changes (+ refresh every 30 min in OSPF)"],
  ["Algorithm", "Bellman–Ford", "Dijkstra (SPF)"],
  ["Convergence", "Slow; count-to-infinity", "<b>Fast</b>; no count-to-infinity"],
  ["CPU and memory", "Low", "Higher (map + SPF)"],
  ["Examples", "RIP, IGRP (EIGRP is an advanced DV)", "<b>OSPF, IS-IS</b>"])
+ h("OSPF — Open Shortest Path First")
+ table(["Fact", "Value"],
  ["Standard", "Open IETF standard; OSPFv2 for IPv4 (RFC 2328), <b>OSPFv3</b> for IPv6 (RFC 5340)"],
  ["Algorithm", "Link state, Dijkstra SPF"],
  ["Carried in", "<b>IP directly, protocol number 89</b> (not TCP or UDP)"],
  ["Multicast addresses", "<b>224.0.0.5</b> = all OSPF routers; <b>224.0.0.6</b> = DR and BDR (IPv6: FF02::5 and FF02::6)"],
  ["Timers", "<b>Hello 10 s, dead 40 s</b> on broadcast and point-to-point links (30 s / 120 s on NBMA); LSA refresh 30 min; max age 1 hour"],
  ["Metric", "<b>Cost = reference bandwidth / interface bandwidth</b>, reference = <b>10<sup>8</sup></b> (100 Mbps) by default"],
  ["Administrative distance", "<b>110</b>"],
  ["Other features", "Classless (VLSM, CIDR), authentication, equal-cost multipath, triggered (not periodic) updates, no hop limit, fast convergence"])
+ table(["Link", "Bandwidth", "OSPF cost (10<sup>8</sup>/BW)"],
  ["56 kbps", "56,000", "1,785"],
  ["64 kbps", "64,000", "1,562"],
  ["T1", "1.544 Mbps", "<b>64</b>"],
  ["E1", "2.048 Mbps", "48"],
  ["T3", "45 Mbps", "2"],
  ["Ethernet", "10 Mbps", "<b>10</b>"],
  ["Fast Ethernet", "100 Mbps", "<b>1</b>"],
  ["Gigabit Ethernet and faster", "1 Gbps +", "<b>1</b> (cost cannot go below 1 — change the reference bandwidth)"])
+ h("OSPF areas and router types")
+ ul("An AS can be split into <b>areas</b> so that LSAs are flooded only inside an area; this keeps maps small. Every area must connect to the <b>backbone, area 0</b>.",
     "Router types: <b>internal</b> (all interfaces in one area), <b>backbone</b> (at least one interface in area 0), <b>ABR</b> — Area Border Router (connects areas to area 0), <b>ASBR</b> — AS Boundary Router (brings in routes from outside OSPF, e.g. from BGP or static).",
     "Area types: standard, <b>stub</b> (no external routes; uses a default), <b>totally stubby</b> (also no inter-area routes; Cisco), <b>NSSA</b> (not-so-stubby: stub that may still import some external routes).")
+ table(["LSA type", "Name", "Made by", "Flooded"],
  ["1", "Router LSA", "Every router", "Within its area"],
  ["2", "Network LSA", "DR", "Within the area"],
  ["3", "Summary LSA", "ABR", "Into other areas"],
  ["4", "ASBR summary", "ABR", "Tells where the ASBR is"],
  ["5", "AS external", "ASBR", "Whole AS (not stub areas)"],
  ["7", "NSSA external", "ASBR in an NSSA", "Inside the NSSA only"])
+ table(["OSPF packet type", "Job"],
  ["1 <b>Hello</b>", "Find neighbours, keep them alive, elect DR/BDR"],
  ["2 Database Description (DBD)", "Summary of the link-state database"],
  ["3 Link State Request (LSR)", "Ask for missing LSAs"],
  ["4 Link State Update (LSU)", "Carries LSAs"],
  ["5 Link State Acknowledgement", "Confirms LSUs (flooding is reliable)"])
+ p("Neighbour states: <b>Down → Init → 2-Way → ExStart → Exchange → Loading → Full</b>.")
+ h("DR and BDR")
+ ul("On a broadcast LAN with many routers, if each formed an adjacency with every other there would be n(n − 1)/2 adjacencies and a flood of LSAs. Instead the routers elect a <b>Designated Router (DR)</b> and a <b>Backup DR (BDR)</b>; all others (DROthers) become fully adjacent only to these two.",
     "Election: highest <b>OSPF priority</b> (0 – 255, default <b>1</b>; priority <b>0</b> = never DR), then highest <b>router ID</b>. Router ID = manually set, else the highest loopback IP, else the highest active interface IP.",
     "The election is <b>not pre-emptive</b>: a better router joining later does not take over until the DR fails.")
+ example("5 routers on one Ethernet. Without a DR: 5 × 4 / 2 = <b>10</b> adjacencies. With DR and BDR: each of the 3 DROthers pairs with DR and BDR (6) + DR–BDR (1) = <b>7</b> = 2n − 3. For 10 routers: 45 vs 17.", "Numerical: adjacencies")
+ h("IS-IS in brief")
+ ul("<b>Intermediate System to Intermediate System</b> — a link-state protocol from ISO (ISO 10589), extended to carry IP ('Integrated IS-IS', RFC 1195). Also uses Dijkstra.",
     "Runs <b>directly over layer 2</b> (it is not carried in IP), which makes it hard to attack from outside.",
     "Two-level hierarchy: <b>Level 1</b> routers (inside an area), <b>Level 2</b> routers (backbone), <b>L1/L2</b> routers (both, like ABRs). Area borders lie <b>on links</b>, not inside routers.",
     "Default metric <b>10</b> per interface; AD <b>115</b>. Popular with large ISPs because it scales well and carries IPv4 and IPv6 in one instance.")
+ trap("OSPF runs <b>directly over IP (protocol 89)</b> — not TCP, not UDP. RIP uses UDP 520, BGP uses TCP 179, EIGRP uses IP protocol 88, IS-IS runs on layer 2.")
+ trap("224.0.0.5 = <b>all</b> OSPF routers; 224.0.0.6 = <b>DR/BDR</b> only. Default priority is <b>1</b>, and priority 0 means 'never DR' (not 'lowest'). OSPF cost of Fast Ethernet and Gigabit Ethernet are both 1 with the default reference.")
+ key("Link state: each router floods its own links (LSA with sequence number + age) to all routers, builds the full map, runs Dijkstra (O(n²)); fast convergence, no count-to-infinity, more CPU/memory. OSPF: open standard, IP protocol 89, 224.0.0.5 (all) / 224.0.0.6 (DR/BDR), hello 10 s / dead 40 s, cost = 10<sup>8</sup>/bandwidth (Ethernet 10, FastE 1, T1 64), AD 110, area 0 backbone, ABR/ASBR, LSA types 1–5 and 7, 5 packet types (Hello, DBD, LSR, LSU, LSAck), DR/BDR by highest priority then router ID (default priority 1, 0 = never). IS-IS: ISO link state over layer 2, L1/L2, AD 115.", "Most likely to be asked")
)),

S("n-bgp", "Path Vector Routing, BGP and EIGRP", (
plain("Between autonomous systems, the 'shortest' path is not what matters most — <b>business policy</b> is (who pays whom, whom you trust). <b>Path vector</b> routing handles this. Each route advertisement carries the <b>whole list of ASes</b> it has passed through (the <b>AS path</b>). A router can then reject a path that goes through an AS it does not like, and can spot loops at once (its own AS number in the list).",
      "<b>BGP</b> (Border Gateway Protocol, version 4, RFC 4271) is the path vector protocol that holds the Internet together.",
      analogy="Planning a lorry route across states with a list of every state it will pass through. A company may say 'never send our goods through state X', and if a proposed route lists your own state twice, you know it goes round in a circle.")
+ AS_SVG
+ h("BGP basics")
+ table(["Fact", "Value"],
  ["Type", "<b>EGP, path vector</b> (the only inter-domain protocol in use)"],
  ["Transport", "<b>TCP port 179</b> — reliable, so BGP sends only <b>incremental</b> updates after the first full exchange"],
  ["Peers", "BGP 'neighbours' or 'speakers' are configured by hand (not discovered)"],
  ["<b>eBGP</b>", "Between routers in <b>different</b> ASes; AD <b>20</b>; peers usually directly connected (TTL 1)"],
  ["<b>iBGP</b>", "Between routers in the <b>same</b> AS, to carry outside routes across it; AD <b>200</b>; needs a <b>full mesh</b> or <b>route reflectors</b> / confederations"],
  ["iBGP split-horizon rule", "A route learned from one iBGP peer is <b>not</b> passed to another iBGP peer (hence the full mesh)"],
  ["Timers", "Keepalive <b>60 s</b>, hold time <b>180 s</b> (Cisco defaults; RFC 4271 suggests hold 90 s, keepalive one-third of it)"],
  ["Loop prevention", "Reject any route whose AS_PATH already contains your own ASN"],
  ["Metric", "No single metric: chooses by <b>attributes and policy</b>"])
+ table(["Message", "Job"],
  ["<b>OPEN</b>", "Start a session: ASN, hold time, BGP identifier"],
  ["<b>UPDATE</b>", "Advertise new routes (with attributes) and withdraw old ones"],
  ["<b>KEEPALIVE</b>", "'I'm still here' (also confirms OPEN)"],
  ["<b>NOTIFICATION</b>", "Report an error, then close the session"],
  ["ROUTE-REFRESH (later addition)", "Ask a peer to resend its routes"])
+ p("Session states (finite-state machine): <b>Idle → Connect → Active → OpenSent → OpenConfirm → Established</b>. 'Active' means the router is actively trying to open a TCP connection — it does not mean the session is up.")
+ h("Path attributes")
+ table(["Category", "Attributes"],
  ["Well-known mandatory (in every UPDATE)", "<b>AS_PATH</b> (list of ASes), <b>NEXT_HOP</b>, <b>ORIGIN</b> (IGP, EGP or incomplete)"],
  ["Well-known discretionary", "<b>LOCAL_PREF</b> (preference inside the AS — higher wins), ATOMIC_AGGREGATE"],
  ["Optional transitive", "AGGREGATOR, COMMUNITY"],
  ["Optional non-transitive", "<b>MED</b> (Multi-Exit Discriminator — tells a neighbour AS which entry to use; lower wins)"])
+ h("Best-path selection (simplified order)")
+ ol("Highest <b>weight</b> (Cisco-only, local to the router).",
     "Highest <b>LOCAL_PREF</b>.",
     "Routes the router itself originated.",
     "<b>Shortest AS_PATH</b>.",
     "Lowest ORIGIN (IGP &lt; EGP &lt; incomplete).",
     "Lowest <b>MED</b>.",
     "<b>eBGP</b> over iBGP.",
     "Lowest IGP cost to the NEXT_HOP (<b>hot-potato routing</b>).",
     "Tie-breakers: oldest route, lowest router ID.")
+ example("AS 100 learns 10.0.0.0/8 from two providers: path '200 300' and path '400 500 300'. With equal LOCAL_PREF it picks the <b>shorter AS_PATH</b>, '200 300'. "
          "If the admin sets LOCAL_PREF 200 on routes from AS 400 (default 100), it picks '400 500 300' — <b>policy beats path length</b>. "
          "A route arriving at AS 200 with AS_PATH '300 200 300' is <b>rejected</b>: AS 200 is already in the path (a loop).", "Worked example: BGP choice")
+ ul("ASN ranges: 16-bit private 64,512 – 65,534; 32-bit ASNs since RFC 4893 (2007).",
     "Risks: <b>BGP hijacking</b> (an AS wrongly announces someone else's prefix, often more specific, so longest-prefix match attracts the traffic). Defence: RPKI (route origin validation), prefix filters.")
+ h("EIGRP — Enhanced Interior Gateway Routing Protocol")
+ table(["Fact", "Value"],
  ["Origin", "Cisco proprietary (1993); published as informational RFC 7868 (2016)"],
  ["Type", "<b>Advanced distance vector</b>, often called a <b>hybrid</b> (DV with some link-state features)"],
  ["Algorithm", "<b>DUAL</b> (Diffusing Update Algorithm) — loop-free at every instant, keeps a ready backup path"],
  ["Carried in", "<b>IP protocol 88</b>; multicast <b>224.0.0.10</b> (FF02::A); its own RTP (Reliable Transport Protocol)"],
  ["Timers", "Hello <b>5 s</b>, hold <b>15 s</b> (60 s / 180 s on slow NBMA links)"],
  ["Metric", "Composite: by default <b>bandwidth + delay</b> (K1 = K3 = 1); load and reliability optional"],
  ["AD", "<b>90</b> internal, <b>170</b> external, 5 summary"],
  ["Updates", "Partial and bounded: only changes, only to routers that need them; no periodic full tables"],
  ["Other", "Classless; supports <b>unequal-cost</b> load balancing (<i>variance</i>); max hop count 100 by default (up to 255)"])
+ ul("<b>Feasible distance (FD)</b>: the best total metric from this router to the destination.",
     "<b>Reported (advertised) distance (RD)</b>: the neighbour's own metric to the destination.",
     "<b>Successor</b>: the neighbour on the best path (the route in the routing table).",
     "<b>Feasible successor</b>: a backup neighbour whose <b>RD &lt; current FD</b> (the <b>feasibility condition</b>). It is guaranteed loop-free and is used instantly if the successor fails; if there is none, the router sends queries (goes 'active').")
+ example("Router R reaches network N via three neighbours. Via B: link 10 + B's RD 10 = <b>20</b>. Via C: link 15 + RD 15 = 30. Via D: link 5 + RD 25 = 30. "
          "Successor = <b>B</b>, FD = 20. C's RD 15 &lt; 20 → <b>C is a feasible successor</b>. D's RD 25 is not &lt; 20 → D is <b>not</b> a feasible successor, even though its total (30) equals C's.", "Worked example: feasible successor")
+ h("Comparison of the main routing protocols")
+ table(["", "RIPv2", "OSPF", "IS-IS", "EIGRP", "BGP-4"],
  ["Class", "DV", "Link state", "Link state", "Advanced DV (hybrid)", "Path vector"],
  ["Interior / exterior", "IGP", "IGP", "IGP", "IGP", "<b>EGP</b>"],
  ["Algorithm", "Bellman–Ford", "Dijkstra", "Dijkstra", "DUAL", "Best-path rules"],
  ["Metric", "Hops (max 15)", "Cost", "Cost", "BW + delay", "Attributes"],
  ["Transport", "UDP 520", "IP 89", "Layer 2", "IP 88", "TCP 179"],
  ["Updates", "Periodic 30 s", "Triggered + 30 min refresh", "Triggered", "Triggered, partial", "Incremental"],
  ["Multicast", "224.0.0.9", "224.0.0.5 / .6", "—", "224.0.0.10", "— (unicast TCP)"],
  ["AD", "120", "110", "115", "90", "20 / 200"],
  ["Standard", "Open", "Open", "ISO / open", "Cisco (RFC 7868)", "Open"])
+ trap("BGP runs over <b>TCP 179</b> (an application-layer program serving routing). eBGP AD = <b>20</b>, iBGP AD = <b>200</b>. BGP's 'Active' state means it is <b>not yet</b> connected.")
+ trap("Feasibility condition compares the neighbour's <b>reported distance</b> with your <b>feasible distance</b> — not the two totals. EIGRP is IP protocol <b>88</b>; OSPF is <b>89</b>.")
+ key("Path vector = advertise the full AS path; loop if own ASN appears; policy-based. BGP-4: TCP 179, eBGP (between ASes, AD 20) vs iBGP (inside, AD 200, full mesh or route reflectors), messages OPEN/UPDATE/KEEPALIVE/NOTIFICATION, keepalive 60 s / hold 180 s (Cisco), states Idle–Connect–Active–OpenSent–OpenConfirm–Established; attributes AS_PATH, NEXT_HOP, ORIGIN (mandatory), LOCAL_PREF (higher wins), MED (lower wins); selection: weight, LOCAL_PREF, shortest AS_PATH, origin, MED, eBGP over iBGP. EIGRP: Cisco hybrid / advanced DV, DUAL, IP 88, 224.0.0.10, hello 5 s / hold 15 s, metric bandwidth + delay, AD 90/170, successor and feasible successor (RD &lt; FD), unequal-cost load balancing.", "Most likely to be asked")
)),

S("n-multicast", "Unicast, Multicast, Broadcast, Anycast and Multicast Routing", (
plain("There are four ways to address a packet: to <b>one</b> receiver (unicast), to <b>a group</b> of interested receivers (multicast), to <b>everyone</b> on the network (broadcast), or to the <b>nearest one of a group</b> of identical servers (anycast).",
      "Multicast saves bandwidth: the sender sends <b>one</b> copy, and routers copy it only where the paths to group members split.",
      analogy="Unicast is a phone call. Broadcast is the school loudspeaker. Multicast is a WhatsApp group: only members get the message, and the server copies it for them. Anycast is calling a national helpline number that connects you to the nearest office.")
+ table(["Type", "Delivered to", "IPv4", "IPv6"],
  ["<b>Unicast</b>", "One host", "Class A/B/C addresses", "Global, link-local, unique local"],
  ["<b>Multicast</b>", "All members of a group", "<b>Class D, 224.0.0.0/4</b> (224 – 239)", "FF00::/8"],
  ["<b>Broadcast</b>", "All hosts on a network", "255.255.255.255 (limited), host bits all 1s (directed)", "<b>None</b>"],
  ["<b>Anycast</b>", "The <b>nearest</b> of several hosts with the same address", "Done with BGP (same prefix announced from many places)", "Built in (from unicast space)"])
+ ul("Anycast examples: the <b>DNS root servers</b> (13 names, more than a thousand anycast sites), public DNS 8.8.8.8 and 1.1.1.1, CDNs.",
     "Sending to n receivers by unicast needs <b>n copies</b> from the sender; by multicast, <b>one</b>.")
+ h("Multicast addresses")
+ table(["Range", "Use"],
  ["<b>224.0.0.0 – 224.0.0.255</b>", "<b>Local network control</b> — TTL 1, never forwarded by routers"],
  ["224.0.0.1", "All hosts (all systems on this subnet)"],
  ["224.0.0.2", "All routers"],
  ["224.0.0.5 / 224.0.0.6", "OSPF all routers / OSPF DR and BDR"],
  ["224.0.0.9", "RIPv2"],
  ["224.0.0.10", "EIGRP"],
  ["224.0.0.13", "PIM"],
  ["224.0.0.18", "VRRP"],
  ["224.0.0.22", "IGMPv3"],
  ["224.0.0.251", "mDNS (Bonjour)"],
  ["224.0.1.0/24", "Internetwork control (224.0.1.1 = NTP)"],
  ["232.0.0.0/8", "Source-specific multicast (SSM)"],
  ["233.0.0.0/8", "GLOP (addresses derived from an AS number)"],
  ["<b>239.0.0.0/8</b>", "<b>Administratively scoped</b> — the 'private' multicast range for use inside an organisation"])
+ h("Multicast IP → Ethernet MAC")
+ ul("IPv4 multicast MAC = <b>01:00:5E</b> + a 0 bit + the <b>low 23 bits</b> of the group address.",
     "A class D address has 28 variable bits, but only 23 fit, so <b>5 bits are lost</b> → 2<sup>5</sup> = <b>32</b> IP groups share each multicast MAC. Hosts filter the extra ones in software.",
     "IPv6 multicast MAC = <b>33:33</b> + the low 32 bits of the IPv6 group address.")
+ example("224.10.20.30 → low 23 bits: second octet 10 with its top bit cleared = 0x0A, then 20 = 0x14, 30 = 0x1E → <b>01:00:5E:0A:14:1E</b>. "
          "239.138.20.30: 138 = 1000 1010; clear the top bit → 000 1010 = 0x0A → also <b>01:00:5E:0A:14:1E</b>. So does 225.10.20.30 — three of the 32 groups that share one MAC. "
          "224.0.0.5 (OSPF) → 01:00:5E:00:00:05. 239.255.255.250 (SSDP) → 01:00:5E:7F:FF:FA.", "Worked example: multicast MAC")
+ h("IGMP — joining a group")
+ ul("Hosts tell their local router which groups they want with <b>IGMP</b> (IP protocol 2, TTL 1) — details in section [[n-arp]]. v1: query + report; v2 adds <b>Leave</b>; v3 adds <b>source filtering</b> (needed for SSM). IPv6 uses <b>MLD</b>.",
     "Routers only need to know <b>whether</b> at least one member of a group is on each interface, not who.",
     "<b>IGMP snooping</b> lets layer-2 switches send multicast only to ports with members (otherwise they flood it like a broadcast).")
+ h("Multicast trees")
+ table(["", "Source-based tree", "Group-shared tree"],
  ["Tree", "One shortest-path tree <b>per (source, group)</b> pair — written (S, G)", "One tree <b>per group</b>, rooted at a central router (core / <b>rendezvous point</b>) — written (*, G)"],
  ["Paths", "Shortest from each source", "Possibly longer (via the RP)"],
  ["State in routers", "More (one tree per source)", "Less"],
  ["Protocols", "DVMRP, MOSPF, PIM-DM", "CBT, PIM-SM"])
+ h("Reverse Path Forwarding (RPF)")
+ ul("Problem: if routers simply flood multicast, packets loop. <b>RPF check</b>: a router accepts a multicast packet only if it arrived on the interface the router itself would use to send <b>unicast</b> traffic <b>back to the source</b> (the shortest path to the source). Other copies are dropped. This builds a loop-free tree automatically.",
     "<b>RPB</b> (reverse path broadcasting): RPF + each network gets only one copy (a designated parent router).",
     "<b>RPM</b> (reverse path multicasting): RPB + <b>prune</b> branches with no group members and <b>graft</b> them back when a member joins.")
+ h("Multicast routing protocols")
+ table(["Protocol", "Based on", "Tree", "Notes"],
  ["<b>DVMRP</b>", "Distance vector (RIP-like)", "Source-based", "Flood and prune with RPF; first protocol of the MBone"],
  ["<b>MOSPF</b>", "OSPF (adds group-membership LSAs)", "Source-based", "Each router computes the tree with Dijkstra; now obsolete"],
  ["<b>PIM-DM</b> (dense mode)", "Any unicast table (protocol independent)", "Source-based", "Flood and prune; good when members are <b>everywhere</b> (e.g. a LAN campus)"],
  ["<b>PIM-SM</b> (sparse mode)", "Any unicast table", "Shared tree via a <b>rendezvous point</b>, may switch to a shortest-path tree", "Explicit joins; good when members are <b>few and spread out</b> (the Internet); most used"],
  ["CBT", "—", "Shared (core-based)", "Core-based trees"])
+ p("PIM = <b>Protocol Independent Multicast</b>: it uses whatever unicast routing table already exists (from OSPF, EIGRP, static…). PIM messages use IP protocol 103 and the group 224.0.0.13.")
+ trap("Multicast is <b>class D</b> (224 – 239), not class E. 224.0.0.x is link-local and never routed. 239.x.x.x is the private (administratively scoped) multicast range. IPv6 has <b>no broadcast</b> — it uses multicast FF02::1 instead.")
+ trap("Dense mode = <b>flood and prune</b> (push); sparse mode = <b>explicit join</b> to a rendezvous point (pull). DVMRP and MOSPF are source-based-tree protocols; CBT and PIM-SM use shared trees.")
+ key("Unicast 1, multicast group, broadcast all, anycast nearest. Class D 224.0.0.0/4 (224–239); 224.0.0.0/24 local (TTL 1): .1 all hosts, .2 all routers, .5/.6 OSPF, .9 RIPv2, .10 EIGRP, .13 PIM, .22 IGMPv3; 239/8 private multicast; 232/8 SSM. Multicast MAC 01:00:5E + low 23 bits (32 groups per MAC); IPv6 33:33. IGMP (v2 Leave, v3 source filter), MLD in IPv6, IGMP snooping. Source tree (S,G) vs shared tree (*,G) with RP/core. RPF: accept only from the interface on the shortest path back to the source; RPB, RPM (prune/graft). DVMRP (DV), MOSPF (OSPF), PIM-DM (flood-prune), PIM-SM (RP, explicit join), CBT.", "Most likely to be asked")
)),

S("n-route-num", "Routing Numericals: Worked Set", (
plain("This section collects the routing numericals that appear in IT-officer and GATE-style papers, each worked step by step: distance-vector updates, Dijkstra and Bellman–Ford tables, longest prefix match, hop and TTL counts, protocol metrics and table sizes. The methods are explained in sections [[n-dv]], [[n-ls]], [[n-cidr]] and [[n-bgp]].",
      analogy="Like a set of solved sums at the end of a maths chapter: same few methods, different numbers.")
+ h("1. Distance vector: new table after one exchange")
+ example("Router R has neighbours P (link cost 3), Q (1) and S (4). It receives these vectors: "
          "P: N1 = 2, N2 = 7, N3 = 1. Q: N1 = 5, N2 = 4, N3 = 6. S: N1 = 0, N2 = 2, N3 = 3. "
          "N1: min(3 + 2, 1 + 5, 4 + 0) = min(5, 6, 4) = <b>4 via S</b>. "
          "N2: min(3 + 7, 1 + 4, 4 + 2) = min(10, 5, 6) = <b>5 via Q</b>. "
          "N3: min(3 + 1, 1 + 6, 4 + 3) = min(4, 7, 7) = <b>4 via P</b>. "
          "Now the R–Q link fails: N2 = min(10, 6) = <b>6 via S</b>; N1 and N3 do not change.", "Numerical 1")
+ h("2. Dijkstra and Bellman–Ford on the same graph")
+ example("Links: P-Q 4, P-R 1, R-Q 2, Q-S 1, R-S 5, S-T 3, R-T 8. Find shortest paths from <b>P</b>. Cells are D(v), predecessor; bold = made permanent next.", "Numerical 2: Dijkstra")
+ table(["Step", "N'", "Q", "R", "S", "T"],
  ["0", "P", "4, P", "<b>1, P</b>", "∞", "∞"],
  ["1", "P R", "<b>3, R</b>", "", "6, R", "9, R"],
  ["2", "P R Q", "", "", "<b>4, Q</b>", "9, R"],
  ["3", "P R Q S", "", "", "", "<b>7, S</b>"],
  ["4", "P R Q S T", "", "", "", ""])
+ p("Paths: R = 1 (P-R); Q = 3 (P-R-Q); S = 4 (P-R-Q-S); T = 7 (P-R-Q-S-T). Every route from P leaves on the link to R. Order in which nodes are made permanent: <b>P, R, Q, S, T</b>.")
+ table(["Bellman–Ford iteration (all edges relaxed once, using the previous row)", "Q", "R", "S", "T"],
  ["Start", "∞", "∞", "∞", "∞"],
  ["1", "4", "1", "∞", "∞"],
  ["2", "3", "1", "5", "9"],
  ["3", "3", "1", "4", "8"],
  ["4 (= n − 1)", "3", "1", "4", "<b>7</b>"])
+ p("Bellman–Ford needs at most <b>n − 1</b> rounds (here 4) because a shortest path has at most n − 1 links. In round k it has found every shortest path that uses at most k links — this is exactly how distance vector converges, one hop per exchange.")
+ h("3. Longest prefix match with binary")
+ example("Forwarding table (Kurose-style): 200.23.16.0/21 → link 0; 200.23.24.0/24 → link 1; 200.23.24.0/21 → link 2; otherwise → link 3. "
          "The /21 entries cover third octets 16–23 (00010xxx) and 24–31 (00011xxx); the /24 covers only 24. "
          "200.23.<b>22</b>.161: 22 = 00010110 → matches the first /21 only → <b>link 0</b>. "
          "200.23.<b>24</b>.170: matches the /24 and the second /21 → longest is /24 → <b>link 1</b>. "
          "200.23.<b>25</b>.1: 25 = 00011001 → second /21 only → <b>link 2</b>. "
          "200.23.<b>32</b>.1: 32 = 00100000 → no match → <b>link 3</b>.", "Numerical 3")
+ h("4. Hops, TTL and networks crossed")
+ example("A packet goes from host X to host Y through 5 routers. "
          "Number of <b>networks (links) crossed</b> = routers + 1 = <b>6</b>. TTL is decremented <b>5</b> times (only routers decrement it), and the header checksum is recomputed 5 times. "
          "If X sent it with TTL 64, Y receives TTL <b>59</b>. The minimum starting TTL that still reaches Y is <b>6</b> (the 5th router passes it on with TTL 1). "
          "traceroute from X shows 6 lines (5 routers + Y).", "Numerical 4")
+ h("5. Count to infinity")
+ example("Line A – B – C – D – E (cost 1 each), RIP with infinity 16; A fails. From the table in section [[n-dv]]: the distances of B, C, D, E climb by 2 every two exchanges and all reach 16 after <b>15 exchanges</b>. At 30 s per periodic update that is about <b>7.5 minutes</b>. With split horizon on this simple line, B learns at once that A is unreachable (C never advertises A back to B), and the bad news then spreads one hop per exchange (4 exchanges).", "Numerical 5")
+ h("6. Choosing paths: RIP vs OSPF")
+ example("Path 1: 3 links — Fast Ethernet (cost 1), T1 (64), Ethernet 10 Mbps (10) → OSPF cost <b>75</b>, 3 hops. "
          "Path 2: 4 links, all 10 Mbps Ethernet → OSPF cost 4 × 10 = <b>40</b>, 4 hops. "
          "<b>OSPF chooses path 2</b> (40 &lt; 75). <b>RIP chooses path 1</b> (3 hops &lt; 4), even though it crosses a slow T1 link — a classic weakness of hop count.", "Numerical 6")
+ h("7. EIGRP metric")
+ example("Metric (default K values) = 256 × ( 10<sup>7</sup> / smallest bandwidth in kbps + total delay in tens of microseconds ). "
          "Path: Fast Ethernet (100,000 kbps, delay 100 µs) then a T1 (1,544 kbps, delay 20,000 µs). "
          "Bandwidth term = 10<sup>7</sup> / 1,544 = 6,476 (integer part). Delay term = (100 + 20,000) / 10 = 2,010. "
          "Metric = 256 × (6,476 + 2,010) = 256 × 8,486 = <b>2,172,416</b>.", "Numerical 7")
+ h("8. Table sizes and adjacencies")
+ example("1,600 routers. Flat routing: <b>1,600</b> entries each. Two levels — 40 regions × 40 routers: 40 + 39 = <b>79</b> entries. "
          "Three levels — 16 clusters × 10 regions × 10 routers: 10 + 9 + 15 = <b>34</b> entries. "
          "OSPF on a LAN with 6 routers: without DR 6 × 5 / 2 = <b>15</b> adjacencies; with DR and BDR 2 × 6 − 3 = <b>9</b>.", "Numerical 8")
+ h("9. Quick recalls used in numericals")
+ table(["Item", "Value"],
  ["RIP maximum hops / infinity", "15 / 16"],
  ["RIP update / timeout / garbage collection", "30 s / 180 s / 120 s"],
  ["OSPF cost: 10 Mbps, 100 Mbps, T1", "10, 1, 64"],
  ["OSPF hello / dead", "10 s / 40 s"],
  ["EIGRP hello / hold", "5 s / 15 s"],
  ["BGP keepalive / hold (Cisco)", "60 s / 180 s"],
  ["Dijkstra complexity", "O(n²) array, O((n + e) log n) heap"],
  ["Bellman–Ford rounds", "n − 1"],
  ["Adjacencies on a LAN", "n(n − 1)/2 without DR; 2n − 3 with DR + BDR"],
  ["Multicast groups per MAC", "32"])
+ trap("In DV questions, add the <b>link cost to the neighbour</b> to each value in that neighbour's vector; do not add the neighbour's distance to you. And when a link fails, remove that neighbour's column entirely before taking the minimum.")
+ trap("Routers crossed = hops = TTL decrements. Networks crossed = routers + 1. Do not count the source and destination hosts as hops.")
+ key("DV: new D(y) = min over neighbours of (link cost + neighbour's D(y)); old table ignored. Dijkstra: add the closest unfinished node each step, relax its neighbours, record predecessor; first hop gives the forwarding entry. Bellman–Ford needs n − 1 rounds. LPM: choose the longest matching prefix, default only if nothing else matches. k routers on a path → k TTL decrements, k + 1 networks. OSPF picks lowest total cost (10<sup>8</sup>/BW); RIP picks fewest hops. EIGRP metric = 256 × (10<sup>7</sup>/min BW kbps + Σ delay/10 µs). Count-to-infinity with RIP's 16 takes about 15 exchanges on a 5-router line.", "Most likely to be asked")
)),
]
