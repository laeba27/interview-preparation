from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 3 — Data Link Layer"
NAV = "Data Link Layer"

SLIDING_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 215" role="img" aria-label="Go-Back-N sender window with 3-bit sequence numbers. Frames 0 and 1 are sent and acknowledged. The window of 7 frames covers 2, 3, 4, 5, 6, 7 and 0. Frames 2, 3 and 4 are sent but not yet acknowledged; 5, 6, 7 and 0 may be sent now; frames 1, 2 and 3 of the next cycle must wait. The window slides right as acknowledgements arrive.">
  <text class="d-label" x="360" y="22" text-anchor="middle">Go-Back-N sender window (3-bit sequence numbers, window = 7)</text>
  <text class="d-accent-text" x="304" y="44" text-anchor="middle">sender window (7 frames)</text>
  <rect class="d-box-accent" x="118" y="50" width="372" height="60" rx="8"/>
  <rect class="d-box" x="20" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="44" y="85" text-anchor="middle">0</text>
  <rect class="d-box" x="72" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="96" y="85" text-anchor="middle">1</text>
  <rect class="d-fill-accent" x="124" y="60" width="48" height="40" rx="5"/><rect class="d-box" x="124" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="148" y="85" text-anchor="middle">2</text>
  <rect class="d-fill-accent" x="176" y="60" width="48" height="40" rx="5"/><rect class="d-box" x="176" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="200" y="85" text-anchor="middle">3</text>
  <rect class="d-fill-accent" x="228" y="60" width="48" height="40" rx="5"/><rect class="d-box" x="228" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="252" y="85" text-anchor="middle">4</text>
  <rect class="d-box" x="280" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="304" y="85" text-anchor="middle">5</text>
  <rect class="d-box" x="332" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="356" y="85" text-anchor="middle">6</text>
  <rect class="d-box" x="384" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="408" y="85" text-anchor="middle">7</text>
  <rect class="d-box" x="436" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="460" y="85" text-anchor="middle">0</text>
  <rect class="d-box" x="488" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="512" y="85" text-anchor="middle">1</text>
  <rect class="d-box" x="540" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="564" y="85" text-anchor="middle">2</text>
  <rect class="d-box" x="592" y="60" width="48" height="40" rx="5"/><text class="d-mono" x="616" y="85" text-anchor="middle">3</text>
  <path class="d-line" d="M20 122V128H120V122"/><text class="d-sub" x="70" y="145" text-anchor="middle">sent and ACKed</text>
  <path class="d-line-accent" d="M124 122V128H276V122"/><text class="d-accent-text" x="200" y="145" text-anchor="middle">sent, no ACK yet</text>
  <path class="d-line" d="M280 122V128H484V122"/><text class="d-sub" x="382" y="145" text-anchor="middle">may send now</text>
  <path class="d-line" d="M488 122V128H640V122"/><text class="d-sub" x="564" y="145" text-anchor="middle">outside window: wait</text>
  <path class="d-line" d="M250 180H446"/><path class="d-arrow" d="M452 180l-9-4.5v9z"/>
  <text class="d-sub" x="350" y="203" text-anchor="middle">each ACK slides the window to the right</text>
</svg>
<figcaption>Sliding window at the sender. Sequence numbers repeat every 2<sup>k</sup> (here 8). With k = 3 bits the Go-Back-N window can be at most 2<sup>3</sup> − 1 = 7; Selective Repeat allows only 2<sup>3−1</sup> = 4.</figcaption>
</figure>
"""

CSMACD_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 340" role="img" aria-label="CSMA/CD worst case. Station A starts sending at time 0. Its first bit reaches the far end at time Tp. Station B starts just before that, so the frames collide near B. The noise travels back and reaches A at about 2Tp. A detects the collision only if it is still transmitting, so the transmission time must be at least 2Tp.">
  <text class="d-label" x="150" y="30" text-anchor="middle">Station A</text>
  <text class="d-label" x="590" y="30" text-anchor="middle">Station B (far end)</text>
  <path class="d-line" d="M150 45V325"/><path class="d-line" d="M590 45V325"/>
  <rect class="d-fill-accent" x="142" y="60" width="16" height="240"/><rect class="d-box-accent" x="142" y="60" width="16" height="240"/>
  <path class="d-dash" d="M60 60H660"/><path class="d-dash" d="M60 180H660"/><path class="d-dash" d="M60 300H660"/>
  <text class="d-mono" x="20" y="64">t = 0</text>
  <text class="d-mono" x="20" y="184">t = Tp</text>
  <text class="d-mono" x="20" y="304">t = 2Tp</text>
  <path class="d-line-accent" d="M158 62L584 176"/><path class="d-arrow-accent" d="M589 178l-10 1 3-8z"/>
  <text class="d-accent-text" x="300" y="80">A's first bit travels to B</text>
  <path class="d-line" d="M586 182L162 296"/><path class="d-arrow" d="M157 298l7-7 3 8z"/>
  <text class="d-sub" x="340" y="268">B's signal (and the collision noise) comes back</text>
  <text class="d-accent-text" x="598" y="170">B starts here</text>
  <text class="d-accent-text" x="598" y="198">collision</text>
  <text class="d-sub" x="170" y="322">A must still be sending here, so Tt ≥ 2Tp</text>
</svg>
<figcaption>Why Ethernet has a minimum frame size. In the worst case, A learns about a collision only after a full round trip (2 × propagation delay). If A had already finished sending, it would wrongly think the frame went through. So frame length L ≥ 2 × Tp × B.</figcaption>
</figure>
"""

ETH_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 205" role="img" aria-label="Ethernet frame: preamble 7 bytes and start frame delimiter 1 byte added by the physical layer, then destination MAC 6 bytes, source MAC 6 bytes, type or length 2 bytes, data and padding 46 to 1500 bytes, and frame check sequence 4 bytes. The frame from destination to FCS is 64 to 1518 bytes. The MAC header is 14 bytes.">
  <path class="d-line" d="M30 62V54H180V62"/><text class="d-sub" x="105" y="44" text-anchor="middle">added by the physical layer</text>
  <rect class="d-box" x="30" y="66" width="100" height="50" rx="4"/><text class="d-label" x="80" y="88" text-anchor="middle">Preamble</text><text class="d-sub" x="80" y="106" text-anchor="middle">7 bytes</text>
  <rect class="d-box" x="130" y="66" width="50" height="50" rx="4"/><text class="d-label" x="155" y="88" text-anchor="middle">SFD</text><text class="d-sub" x="155" y="106" text-anchor="middle">1</text>
  <rect class="d-box" x="180" y="66" width="90" height="50" rx="4"/><text class="d-label" x="225" y="88" text-anchor="middle">Dest. MAC</text><text class="d-sub" x="225" y="106" text-anchor="middle">6 bytes</text>
  <rect class="d-box" x="270" y="66" width="90" height="50" rx="4"/><text class="d-label" x="315" y="88" text-anchor="middle">Source MAC</text><text class="d-sub" x="315" y="106" text-anchor="middle">6 bytes</text>
  <rect class="d-box" x="360" y="66" width="90" height="50" rx="4"/><text class="d-label" x="405" y="88" text-anchor="middle">Type/Length</text><text class="d-sub" x="405" y="106" text-anchor="middle">2 bytes</text>
  <rect class="d-fill-accent" x="450" y="66" width="170" height="50" rx="4"/><rect class="d-box-accent" x="450" y="66" width="170" height="50" rx="4"/><text class="d-accent-text" x="535" y="88" text-anchor="middle">Data + padding</text><text class="d-sub" x="535" y="106" text-anchor="middle">46 to 1500 bytes</text>
  <rect class="d-box" x="620" y="66" width="70" height="50" rx="4"/><text class="d-label" x="655" y="88" text-anchor="middle">FCS</text><text class="d-sub" x="655" y="106" text-anchor="middle">4 (CRC-32)</text>
  <path class="d-line-accent" d="M180 124V132H690V124"/><text class="d-accent-text" x="435" y="150" text-anchor="middle">frame = 64 to 1518 bytes (1522 with an 802.1Q VLAN tag)</text>
  <path class="d-line" d="M180 164V172H450V164"/><text class="d-sub" x="315" y="192" text-anchor="middle">MAC header = 14 bytes</text>
  <text class="d-sub" x="655" y="192" text-anchor="middle">trailer 4</text>
</svg>
<figcaption>Ethernet II (DIX) / IEEE 802.3 frame. Header + trailer = 18 bytes, so the smallest frame (64 bytes) carries 46 bytes of data and the largest (1518 bytes) carries 1500 bytes (the Ethernet MTU).</figcaption>
</figure>
"""

SECTIONS = [

S("n-dll", "The Data Link Layer: Functions, Sublayers and Services", (
plain("The <b>data link layer</b> (DLL) is <b>layer 2</b> of the OSI model (see [[n-osi]]). It takes a packet from the network layer, wraps it into a <b>frame</b> (adds a header and a trailer) and carries it across <b>one link</b> — from one machine to the <b>next</b> machine on the path. This is called <b>node-to-node</b> or <b>hop-to-hop</b> delivery.",
      "The physical layer below it only moves raw bits and does not care if they are wrong. The data link layer makes that raw bit pipe usable: it marks where frames start and end, adds the hardware (MAC) addresses, checks for errors and, when many machines share one cable or radio channel, decides who may send.",
      analogy="A courier parcel going from Delhi to Chennai passes through several hubs. The address on the parcel (the IP address) never changes. But for each leg — Delhi to Nagpur, Nagpur to Hyderabad, Hyderabad to Chennai — a different van carries it, with a different 'from hub / to hub' slip. The data link layer is that van and its slip: it only worries about the next hop.")
+ h("Functions of the data link layer")
+ table(["Function", "What it means", "Details in"],
  ["<b>Framing</b>", "Divides the bit stream into frames and marks where each frame begins and ends", "[[n-framing]]"],
  ["<b>Physical (MAC) addressing</b>", "Puts the 48-bit MAC address of the sender and of the next-hop receiver in the header", "[[n-ethernet]]"],
  ["<b>Error control</b>", "Detects damaged frames (parity, checksum, CRC) and, on some links, gets them resent (ARQ)", "[[n-errors]], [[n-crc]], [[n-flow]]"],
  ["<b>Flow control</b>", "Stops a fast sender from flooding a slow receiver", "[[n-flow]]"],
  ["<b>Access control</b> (medium access)", "On a shared link, decides which station may transmit now (ALOHA, CSMA/CD, CSMA/CA, token)", "[[n-mac]]"],
  ["Link management", "On connection-oriented links: set up, maintain and release the link (HDLC, PPP)", "[[n-hdlc]]"])
+ h("Quick facts about layer 2")
+ table(["Item", "Layer 2 answer"],
  ["Data unit (PDU)", "<b>Frame</b>"],
  ["Address used", "<b>MAC address</b> (physical / hardware address), 48 bits, written as 12 hex digits"],
  ["Delivery", "<b>Node-to-node</b> (hop-to-hop). Network layer = host-to-host (source to destination); transport layer = process-to-process"],
  ["Devices", "<b>Bridge, switch</b>, network interface card (NIC), wireless access point"],
  ["Protocols and standards", "Ethernet (802.3), Wi-Fi MAC (802.11), PPP, HDLC, SLIP, Frame Relay, ATM, 802.1Q VLAN tagging, STP, LLC (802.2)"],
  ["Error method used most", "<b>CRC</b> (CRC-32 in Ethernet and Wi-Fi), placed in the <b>trailer</b> as the FCS"],
  ["Header and trailer", "Layer 2 is the only layer that normally adds a <b>trailer</b> as well as a header"])
+ example("A PC sends a packet to a web server through two routers: PC → R1 → R2 → Server. "
          "There are <b>3 links</b>, so the packet travels in <b>3 different frames</b>. "
          "Frame 1: source MAC = PC, destination MAC = R1. Frame 2: source MAC = R1, destination MAC = R2. Frame 3: source MAC = R2, destination MAC = Server. "
          "In all three, the <b>IP addresses stay the same</b> (PC's IP → Server's IP). <b>MAC addresses change at every router; IP addresses do not</b> (unless NAT is used).", "Worked example: what changes hop by hop")
+ h("Two kinds of links")
+ ul("<b>Point-to-point link</b>: only two devices on the link (a leased line, a PPP dial-up or DSL link, a full-duplex switch-to-PC cable). No need to decide who sends. Protocols: PPP, HDLC.",
     "<b>Broadcast (multipoint, shared) link</b>: many stations share one medium (old bus Ethernet, a hub, Wi-Fi radio). Every frame is heard by all, so we need a <b>medium access control</b> method to avoid or resolve collisions.")
+ h("The two sublayers: LLC and MAC")
+ p("IEEE split layer 2 of LANs into two sublayers. The upper one is the same for all IEEE LANs; the lower one is different for each LAN type.")
+ table(["", "LLC — Logical Link Control (upper)", "MAC — Media Access Control (lower)"],
  ["Standard", "<b>IEEE 802.2</b> (common to all 802 LANs)", "Different per LAN: 802.3 Ethernet, 802.11 Wi-Fi, 802.5 Token Ring …"],
  ["Talks to", "The network layer above", "The physical layer below"],
  ["Jobs", "Identifies the network-layer protocol (multiplexing, using DSAP/SSAP fields); optional flow and error control", "Framing for the medium, MAC addressing, <b>channel access</b> (CSMA/CD, CSMA/CA, token), building the FCS"],
  ["Header", "DSAP 1 byte + SSAP 1 byte + Control 1 or 2 bytes (3–4 bytes). SNAP extension adds 5 bytes (3-byte OUI + 2-byte type)", "Addresses, type/length, FCS (for example the Ethernet header and trailer)"],
  ["Hardware or software", "Mostly software (driver)", "Mostly hardware (on the NIC)"])
+ note("Forouzan describes layer 2 as two parts as well: <b>data link control</b> (DLC: framing, flow and error control — for any link) and <b>media access control</b> (only for shared links). Modern Ethernet (Ethernet II framing) usually skips the LLC header and uses the 2-byte EtherType field instead; Wi-Fi carries an LLC/SNAP header inside its frames.")
+ h("Services the data link layer can offer (Tanenbaum)")
+ table(["Service", "How it works", "Used where", "802.2 LLC"],
  ["<b>Unacknowledged connectionless</b>", "Send frames with no connection and no ACK. Lost frames are not recovered at layer 2 (upper layers do it)", "Low error-rate links: <b>Ethernet</b>; real-time voice and video", "Type 1"],
  ["<b>Acknowledged connectionless</b>", "No connection, but <b>each frame is acknowledged</b>; resend if no ACK arrives in time", "Unreliable channels: <b>wireless (802.11 Wi-Fi)</b>", "Type 3"],
  ["<b>Acknowledged connection-oriented</b>", "Set up a connection first; frames are numbered; each frame arrives <b>exactly once and in order</b>. Three phases: establish, transfer, release", "Long, unreliable links: satellite, long-distance circuits; <b>HDLC</b>", "Type 2"])
+ p("'Unacknowledged connection-oriented' is not offered — if you go to the trouble of setting up a connection, you also want acknowledgements.")
+ trap("Both the data link layer and the transport layer do <b>flow control and error control</b>. The difference: layer 2 does it <b>for one link</b> (node-to-node); TCP does it <b>end to end</b> (process-to-process, see [[n-tcpflow]]). Ethernet only <b>detects</b> errors and silently drops bad frames — it does not resend them; Wi-Fi does resend.")
+ trap("Node-to-node (hop-to-hop) delivery = <b>data link</b>. Host-to-host (source-to-destination) delivery = <b>network</b>. Process-to-process (port-to-port) = <b>transport</b>. Bit-by-bit delivery = <b>physical</b>.", "Exam trap: who delivers what")
+ key("Layer 2; PDU = <b>frame</b>; address = <b>MAC</b> (48-bit); node-to-node (hop-to-hop) delivery; functions = framing, physical addressing, flow control, error control, access control; devices = <b>bridge, switch</b>, NIC, AP; two sublayers <b>LLC (802.2, upper)</b> and <b>MAC (lower)</b>; MAC sublayer handles channel access and MAC addresses; layer 2 adds a header <b>and a trailer</b> (FCS with CRC); MAC addresses change at every hop, IP addresses do not; services: unacknowledged connectionless (Ethernet), acknowledged connectionless (Wi-Fi), acknowledged connection-oriented (HDLC, satellite).", "Most likely to be asked")
)),

S("n-framing", "Framing: Character Count, Byte Stuffing and Bit Stuffing", (
plain("<b>Framing</b> means cutting the continuous stream of bits into separate <b>frames</b>, so the receiver knows exactly where each frame starts and ends. Without this, one error could make the receiver lose its place for ever, and there would be nowhere to put addresses and a checksum.",
      "The hard part: the special pattern that marks a frame boundary might also appear <b>inside the data</b>. Stuffing solves this — the sender adds a little extra to the data so the marker can never appear by accident, and the receiver removes it again.",
      analogy="In a WhatsApp chat, each message is one bubble; you never wonder where one message ends. Framing gives the receiver those 'bubbles'. Stuffing is like a lawyer's letter that writes 'quote … unquote': if the text itself contains the word 'unquote', the writer marks it specially so that it is not mistaken for the real end.")
+ h("Fixed-size vs variable-size frames")
+ ul("<b>Fixed-size framing</b>: every frame has the same length, so the size itself is the boundary and no delimiter is needed. Example: <b>ATM cells</b> (always 53 bytes, see [[n-hdlc]]).",
     "<b>Variable-size framing</b>: needed by most LANs and WANs. The boundary must be marked: by a <b>count</b>, by a special <b>flag byte</b> (character-oriented) or a special <b>flag bit pattern</b> (bit-oriented).")
+ h("The four classic framing methods (Tanenbaum)")
+ table(["Method", "How it marks the boundary", "Problem / remedy", "Used in"],
  ["<b>Character (byte) count</b>", "A field in the header says how many bytes are in the frame (the count includes itself)", "If the count is damaged, the receiver loses sync and cannot find the next frame", "Rarely alone (old DECnet DDCMP used count + CRC)"],
  ["<b>Flag bytes with byte stuffing</b>", "A special FLAG byte at the start and end; an ESC byte is stuffed before any FLAG or ESC in the data", "Overhead up to 100% in the worst case; tied to 8-bit bytes", "<b>PPP</b>, old BISYNC, SLIP"],
  ["<b>Flag bits with bit stuffing</b>", "The flag 01111110 marks both ends; a 0 is stuffed after every five 1s in the data", "Overhead at most 1 bit in 5 (20%); works for any number of bits", "<b>HDLC</b>, SDLC, LAPB, LAPD, USB"],
  ["<b>Physical-layer coding violations</b>", "Uses signal patterns that never occur in data (for example unused 4B/5B codes)", "Needs a line code with spare symbols", "100Base-TX (4B/5B 'J K' starts, 'T R' ends a stream); 802.5 Token Ring (Manchester violations)"])
+ note("Ethernet itself uses a <b>preamble</b> (7 bytes of 10101010) and a <b>start frame delimiter</b> (10101011) to mark the start, and the end of the signal plus a 96-bit idle gap to mark the end. It needs no stuffing.")
+ h("1. Character count")
+ example("Byte stream: <code>5 1 2 3 4 | 5 6 7 8 9 | 8 0 1 2 3 4 5 6 | 8 7 8 9 0 1 2 3</code>. The counts are 5, 5, 8 and 8, so there are four frames (each count includes the count byte itself, so a count of 5 means 1 count byte + 4 data bytes). "
          "Now suppose the second count 5 is damaged into 7. The receiver reads <code>7 6 7 8 9 8 0</code> as frame 2, then takes the next byte <code>1</code> as a count, then <code>2</code>, and so on. <b>Every later frame is misread</b> — one error destroys synchronisation. That is why a count is never used alone.", "Worked example: character count")
+ h("2. Byte stuffing (character-oriented framing)")
+ ol("Each frame starts and ends with a special <b>FLAG</b> byte.",
     "If the data contains a byte equal to FLAG, the sender puts an <b>ESC</b> (escape) byte in front of it.",
     "If the data contains a byte equal to ESC, the sender puts another ESC in front of it too.",
     "The receiver removes each ESC and keeps the byte after it as ordinary data. A FLAG with no ESC in front is a real boundary.")
+ example("Data (5 bytes): <code>A FLAG B ESC C</code>. "
          "Sent frame: <code>FLAG | A ESC FLAG B ESC ESC C | FLAG</code>. Two ESC bytes were stuffed, so the data part grows from 5 to 7 bytes and the frame is 9 bytes. "
          "Second case: data <code>A ESC FLAG B</code> → <code>A ESC ESC ESC FLAG B</code> (each special byte gets its own ESC; 4 bytes become 6).", "Worked example: generic byte stuffing")
+ example("PPP uses FLAG = <code>0x7E</code> and ESC = <code>0x7D</code>. A stuffed byte is sent as <code>0x7D</code> followed by the original byte <b>XOR 0x20</b>: 0x7E → <code>7D 5E</code>, 0x7D → <code>7D 5D</code>. "
          "Data <code>41 7E 42 7D 43</code> is sent as <code>7E | 41 7D 5E 42 7D 5D 43 | 7E</code>. The receiver sees 7D, drops it and XORs the next byte with 0x20 to get back 7E or 7D.", "Worked example: PPP byte stuffing")
+ h("3. Bit stuffing (bit-oriented framing)")
+ ol("Every frame starts and ends with the <b>flag 01111110</b> (0x7E: a 0, six 1s, a 0).",
     "<b>Sender</b>: whenever it has sent <b>five 1s in a row</b> of data, it inserts (stuffs) a <b>0</b> — whatever the next bit is.",
     "<b>Receiver</b>: after five 1s in a row, it looks at the next bit. If it is 0, it deletes it (that was a stuffed bit). If it is 1 and the bit after is 0, this is a <b>flag</b> (end of frame). Seven or more 1s in a row mean <b>abort</b> or error.",
     "So six 1s in a row can appear <b>only</b> in a flag, never in stuffed data.")
+ example("Data <code>01111110</code> (looks exactly like a flag) → after five 1s insert 0 → <code>011111<b>0</b>10</code>. 8 bits become 9; the flag pattern is gone.", "Worked example: bit stuffing 1")
+ example("Data <code>0110111111111100</code>. Count the 1s: after <code>011</code> and a 0, the run <code>11111</code> gets a 0, then the next run <code>11111</code> gets a 0, then <code>00</code>. "
          "Result: <code>011011111<b>0</b>11111<b>0</b>00</code> = <code>011011111011111000</code>. <b>2 bits stuffed</b> (16 → 18 bits).", "Worked example: bit stuffing 2")
+ example("Data <code>011011111111111111110010</code> (Tanenbaum's example). Stuffed: <code>011011111<b>0</b>11111<b>0</b>11111<b>0</b>10010</code> = <code>011011111011111011111010010</code>. <b>3 bits stuffed</b> (24 → 27 bits).", "Worked example: bit stuffing 3")
+ example("Data <code>0001111111001111101000</code> (Forouzan's example). The second run is exactly five 1s followed by a 0 — a 0 is <b>still</b> stuffed: <code>00011111<b>0</b>1100 11111<b>0</b>01000</code> → <code>000111110110011111001000</code> (22 → 24 bits).", "Worked example: stuff even when a 0 follows")
+ example("Receiver gets the frame body <code>0111110111110110</code>. After each run of five 1s, delete the 0 that follows: <code>0 11111 <s>0</s> 11111 <s>0</s> 110</code> → original data <code>01111111111110</code> (16 → 14 bits).", "Worked example: de-stuffing")
+ example("Data = 32 ones in a row. A 0 is stuffed after the 5th, 10th, 15th, 20th, 25th and 30th one: ⌊32 / 5⌋ = <b>6 stuffed bits</b>. With the two 8-bit flags the frame is 32 + 6 + 16 = <b>54 bits</b>. Worst-case bit-stuffing overhead = 1 bit per 5 data bits = <b>20%</b>.", "Worked example: counting stuffed bits")
+ table(["", "Byte stuffing", "Bit stuffing"],
  ["Unit", "Whole bytes (8-bit characters)", "Single bits"],
  ["Flag", "A flag byte (PPP: 0x7E)", "01111110 (0x7E)"],
  ["Rule", "Put ESC before FLAG or ESC in the data", "Put 0 after five consecutive 1s"],
  ["Worst-case overhead", "100% (every byte is special)", "20% (all 1s)"],
  ["Protocols", "PPP (on asynchronous links), SLIP, BISYNC", "HDLC, SDLC, PPP on synchronous links, USB"])
+ trap("Bit stuffing inserts the 0 after <b>five</b> 1s, not six — and it does so <b>even if the next data bit is already 0</b>. The flag has <b>six</b> 1s. Byte-oriented = PPP; bit-oriented = HDLC. In byte stuffing, ESC itself must also be escaped.")
+ key("Framing = marking frame boundaries. Fixed size (ATM 53-byte cell) needs no delimiter. Methods: character count (one error loses sync), flag + <b>byte stuffing</b> (PPP: flag 0x7E, escape 0x7D, stuffed byte XOR 0x20), flag + <b>bit stuffing</b> (HDLC flag <b>01111110</b>; insert 0 after every <b>five</b> consecutive 1s; receiver deletes it), physical coding violations (4B/5B J/K). Six 1s appear only in a flag; seven or more = abort. Worst-case overhead: bit stuffing 20%, byte stuffing 100%. Count stuffed bits by counting runs of five 1s.", "Most likely to be asked")
)),

S("n-errors", "Error Detection: Parity, Checksum and Hamming Distance", (
plain("Noise can flip bits on their way. <b>Error detection</b> means the receiver can tell that something went wrong; <b>error correction</b> means it can also work out the right bits. Both work by adding <b>redundant bits</b> — extra bits computed from the data.",
      "When an error is detected, the receiver can ask for the frame again (<b>ARQ</b>, automatic repeat request) or fix it itself (<b>FEC</b>, forward error correction). Asking again is cheaper on good links; FEC is used where resending is slow or impossible (satellite, deep space, live TV, memory chips).",
      analogy="Your bank account number has a check digit at the end. If you mistype one digit, the check digit no longer matches and the form rejects it — that is detection. Correction is like a spell-checker that not only underlines the word but also knows what you meant.")
+ h("Types of errors")
+ table(["Type", "Meaning", "Where common"],
  ["<b>Single-bit error</b>", "Only 1 bit of the data unit is changed", "Rare in serial transmission (noise usually lasts longer than one bit); more likely in parallel transmission"],
  ["<b>Burst error</b>", "2 or more bits changed. <b>Burst length</b> = from the first corrupted bit to the last corrupted bit, counting the good bits in between", "Most common in serial transmission"])
+ example("Sent <code>0100010001000011</code>, received <code>0101110101100011</code>. The bits differ at positions 4, 5, 8 and 11 (counting from 1 on the left). Burst length = 11 − 4 + 1 = <b>8</b>, even though only 4 bits are wrong.", "Worked example: burst length")
+ example("A noise spike lasts 1/100 s. At 1 kbps it damages 1000 × 0.01 = <b>10 bits</b>. At 1 Mbps the same spike damages 10<sup>6</sup> × 0.01 = <b>10,000 bits</b>. Faster links suffer longer bursts.", "Worked example: bits hit by a burst")
+ h("Block codes: the words you must know")
+ table(["Term", "Meaning"],
  ["Dataword (k bits)", "The original data block"],
  ["Codeword (n bits)", "Data + redundant bits; n = k + r. Only 2<sup>k</sup> of the 2<sup>n</sup> possible n-bit patterns are valid"],
  ["Code rate", "k / n (for Hamming (7,4): 4/7 ≈ 0.57)"],
  ["Linear block code", "The XOR of any two valid codewords is also a valid codeword. Its d<sub>min</sub> = the smallest number of 1s in any non-zero codeword"],
  ["Cyclic code", "A linear code where any rotation of a codeword is also a codeword. CRC is a cyclic code"])
+ h("Parity check")
+ ul("<b>Simple (one-dimensional) parity</b>: add 1 bit so that the total number of 1s is <b>even</b> (even parity) or <b>odd</b> (odd parity).",
     "It detects <b>every odd number</b> of bit errors (1, 3, 5 …) but <b>misses every even number</b> (2, 4 …). d<sub>min</sub> = 2. It cannot correct.",
     "Used in old serial links (7 data bits + 1 parity bit in ASCII) and memory.")
+ example("Data <code>1011001</code> has four 1s. Even parity bit = <b>0</b> → <code>10110010</code>. Odd parity bit = <b>1</b> → <code>10110011</code>. "
          "If two bits flip (say to <code>11110000</code>, still an even count), even parity is still satisfied: the error is <b>not detected</b>.", "Worked example: simple parity")
+ h("Two-dimensional parity")
+ p("Arrange the data as a table. Add a parity bit for each <b>row</b> and for each <b>column</b> (even parity below).")
+ table(["Data row", "Row parity"],
  ["1 1 0 0 1 1 1", "1"],
  ["1 0 1 1 1 0 1", "1"],
  ["0 1 1 1 0 0 1", "0"],
  ["0 1 0 1 0 0 1", "1"],
  ["<b>0 1 0 1 0 1 0</b> (column parity)", "<b>1</b>"])
+ ul("<b>One</b> flipped bit: exactly one row check and one column check fail; their crossing point is the bad bit, so it can be <b>corrected</b>.",
     "Detects <b>all 1-, 2- and 3-bit errors</b> (d<sub>min</sub> = 4).",
     "Misses some <b>4-bit</b> errors: if the four bits at the corners of a rectangle flip, every row and column still has even parity.")
+ h("Internet checksum (one's-complement sum)")
+ ol("Split the data into <b>16-bit words</b> (set the checksum field to 0 while computing).",
     "Add all the words. If the sum has a carry beyond 16 bits, <b>wrap it around</b>: add the carry back to the lowest bits (this is one's-complement addition).",
     "<b>Checksum = one's complement</b> of the sum (flip every bit; in hex, subtract each digit from F).",
     "Receiver adds all words <b>including the checksum</b>, wraps the carries and complements. Result <b>0</b> (sum all 1s) → accept; anything else → error.")
+ example("Forouzan's small version with 4-bit numbers: data 7, 11, 12, 0, 6. Sum = 36. In 4 bits, 36 = <code>10 0100</code>: wrap the carry: 0100 + 10 = 0110 = 6. Checksum = 15 − 6 = <b>9</b>. Send 7, 11, 12, 0, 6, 9. "
          "Receiver: 7 + 11 + 12 + 0 + 6 + 9 = 45 = <code>10 1101</code> → 1101 + 10 = 1111 = 15 → complement = <b>0</b>: no error detected.", "Worked example: checksum with small numbers")
+ example("Three 16-bit words (Kurose): <code>0110011001100000</code>, <code>0101010101010101</code>, <code>1000111100001100</code>.<br>"
          "Word 1 + word 2 = <code>1011101110110101</code> (no carry).<br>"
          "Add word 3: <code>1 0100101011000001</code> — a carry out. Wrap it: <code>0100101011000001</code> + 1 = <code>0100101011000010</code>.<br>"
          "Checksum = complement = <b><code>1011010100111101</code></b>.", "Worked example: 16-bit Internet checksum")
+ example("An IPv4 header in hex, checksum field set to 0000: <code>4500 0073 0000 4000 4011 0000 C0A8 0001 C0A8 00C7</code>. "
          "Sum = <code>2479C</code>. Wrap the carry 2: <code>479C</code> + 2 = <code>479E</code>. Checksum = FFFF − 479E = <b><code>B861</code></b>. "
          "Receiver check: adding all ten words including B861 gives <code>2FFFD</code> → FFFD + 2 = <code>FFFF</code> → complement 0000: correct.", "Worked example: checksum of a real IP header")
+ ul("Used in <b>IPv4 header, ICMP, IGMP, UDP and TCP</b> (layer 3 and 4, in software; see [[n-ipheader]] and [[n-udp]]). Ethernet and Wi-Fi use CRC instead. IPv6 has <b>no</b> header checksum.",
     "Weakness: it cannot detect <b>swapped words</b> (addition does not care about order) or errors that cancel out (one word +1, another −1). Fletcher and Adler checksums weigh positions to fix this.")
+ h("Hamming distance and d<sub>min</sub>")
+ p("The <b>Hamming distance</b> d(x, y) between two words of equal length = the number of positions where they differ = the number of 1s in x XOR y. The <b>minimum Hamming distance</b> d<sub>min</sub> of a code = the smallest distance between any two valid codewords. It decides how strong the code is.")
+ table(["To guarantee …", "Need d<sub>min</sub> ≥", "Example"],
  ["Detect up to <b>s</b> errors", "<b>s + 1</b>", "Detect 2 errors → d<sub>min</sub> = 3"],
  ["Correct up to <b>t</b> errors", "<b>2t + 1</b>", "Correct 2 errors → d<sub>min</sub> = 5"],
  ["Correct t and also detect s (s &gt; t) at the same time", "t + s + 1", "Correct 1 and detect 2 (SECDED) → d<sub>min</sub> = 4"])
+ table(["d<sub>min</sub>", "Can detect", "Can correct"],
  ["2 (simple parity)", "1", "0"], ["3 (Hamming code)", "2", "1"], ["4 (2-D parity, SECDED)", "3", "1"],
  ["5", "4", "2"], ["7", "6", "3"])
+ example("d(<code>10101</code>, <code>11110</code>): XOR = <code>01011</code>, three 1s → distance <b>3</b>. "
          "Code {<code>00000</code>, <code>01011</code>, <code>10101</code>, <code>11110</code>}: the six pairwise distances are 3, 3, 4, 4, 3, 3, so <b>d<sub>min</sub> = 3</b> — it detects up to 2 errors or corrects 1. "
          "(It is linear: 01011 XOR 10101 = 11110, and the smallest non-zero weight is 3.) The repetition code {000, 111} also has d<sub>min</sub> = 3.", "Worked example: d<sub>min</sub>")
+ trap("d<sub>min</sub> = s + 1 is for <b>detection</b>, 2t + 1 is for <b>correction</b>. A code with d<sub>min</sub> = 4 can correct only 1 error (not 2) — ⌊(4 − 1) / 2⌋ = 1. Simple parity detects only an <b>odd</b> number of errors. Burst length counts from the first to the last bad bit, including the good bits in between.")
+ key("Single-bit vs burst errors (burst length = first to last bad bit). Detection vs correction; ARQ (resend) vs FEC (fix at receiver). Simple parity: d<sub>min</sub> 2, detects all odd-count errors, misses even. 2-D parity: d<sub>min</sub> 4, detects up to 3, corrects 1, misses rectangle 4-bit errors. Internet checksum: 16-bit words, one's-complement sum with wrap-around carry, then complement; receiver gets 0 if fine; used in IP/TCP/UDP/ICMP, not Ethernet; misses swapped words. Hamming distance = 1s in XOR. Detect s → d<sub>min</sub> = s + 1; correct t → 2t + 1. Code rate k/n.", "Most likely to be asked")
)),

S("n-crc", "Cyclic Redundancy Check (CRC)", (
plain("<b>CRC</b> is the error-detection method used by almost every layer-2 protocol (Ethernet, Wi-Fi, HDLC, PPP). The sender treats the data as one long binary number, divides it by an agreed <b>generator</b> (divisor) using <b>modulo-2 division</b>, and sends the <b>remainder</b> along with the data. The receiver divides everything it received by the same generator: a remainder of <b>zero</b> means 'no error found'.",
      "Modulo-2 arithmetic has <b>no carries and no borrows</b>: adding and subtracting are both just <b>XOR</b> (0 ⊕ 0 = 0, 0 ⊕ 1 = 1, 1 ⊕ 0 = 1, 1 ⊕ 1 = 0). That makes CRC very cheap in hardware — a few shift registers and XOR gates.",
      analogy="A shopkeeper packs biscuits in boxes of 13. If you count the packets in a full delivery and the count is not a multiple of 13, you know at once something went missing. CRC makes the sent frame an exact 'multiple' of the generator, so anything that is not a multiple shows an error.")
+ h("Polynomial notation")
+ ul("A bit string is written as a polynomial: each 1 bit gives a power of x. <code>10011</code> = 1·x<sup>4</sup> + 0·x<sup>3</sup> + 0·x<sup>2</sup> + 1·x + 1 = <b>x<sup>4</sup> + x + 1</b>.",
     "Going back: x<sup>3</sup> + x + 1 → <code>1011</code>; x<sup>5</sup> + x<sup>2</sup> + 1 → <code>100101</code>; x<sup>8</sup> + x<sup>2</sup> + x + 1 → <code>100000111</code>.",
     "If the generator has degree <b>r</b> (r + 1 bits), the CRC (remainder) has <b>r bits</b>, and the sender appends <b>r zeros</b> before dividing.")
+ h("Steps at the sender")
+ ol("Find r = degree of the generator G(x) = (number of bits in G) − 1.",
     "Append <b>r zeros</b> to the data.",
     "Divide this by G using modulo-2 (XOR) division. At each step, if the leading bit is 1, XOR with G; if it is 0, XOR with zeros (just move on).",
     "The last r bits left are the <b>remainder = CRC</b>.",
     "Transmit <b>data + CRC</b> (the appended zeros are replaced by the remainder). This codeword is exactly divisible by G.")
+ h("Worked example 1: data 1001, generator 1011 (x<sup>3</sup> + x + 1)")
+ p("r = 3, so append three zeros: <code>1001000</code>. Write the running value after each XOR (a quick way to do the long division):")
+ code("""
Data + 3 zeros  1001000
XOR divisor     1011
                0010000
XOR divisor       1011
                0000110      remainder = last 3 bits = 110
""")
+ example("Remainder = <b>110</b>. Codeword sent = <b>1001 110</b> = <code>1001110</code>. (The quotient, 1010, is thrown away.) This is Forouzan's textbook example.", "Result")
+ h("Worked example 2: data 1101011111, generator 10011 (x<sup>4</sup> + x + 1)")
+ code("""
Data + 4 zeros  11010111110000
XOR divisor     10011
                01001111110000
XOR divisor      10011
                00000011110000
XOR divisor           10011
                00000001101000
XOR divisor            10011
                00000000100100
XOR divisor             10011
                00000000000010    remainder = 0010
""")
+ example("Remainder = <b>0010</b> (4 bits, because r = 4 — keep the leading zeros). Transmitted frame = <code>1101011111 0010</code> = <b><code>11010111110010</code></b> (Tanenbaum's example). "
          "Older editions of Tanenbaum use data <code>1101011011</code> with the same generator: remainder <b>1110</b>, frame <code>11010110111110</code>.", "Result")
+ h("Worked example 3: data 100100, generator 1101 (x<sup>3</sup> + x<sup>2</sup> + 1)")
+ code("""
Data + 3 zeros  100100000
XOR divisor     1101
                010000000
XOR divisor      1101
                001010000
XOR divisor       1101
                000111000
XOR divisor        1101
                000001100
XOR divisor          1101
                000000001    remainder = 001
""")
+ example("Remainder = <b>001</b>; codeword = <b><code>100100001</code></b>.", "Result")
+ h("Checking at the receiver")
+ code("""
No error:                          One bit flipped (4th bit):
Received     1001110               Received     1000110
XOR divisor  1011                  XOR divisor  1011
             0010110                            0011110
XOR divisor    1011                XOR divisor    1011
             0000000  -> 000 OK                 0001000
                                   XOR divisor     1011
                                                0000011  -> 011, not zero
""")
+ example("Divide the <b>whole received codeword</b> (no zeros appended) by G. <code>1001110</code> ÷ 1011 leaves <b>000</b> → accept. <code>1000110</code> ÷ 1011 leaves <b>011</b> ≠ 0 → <b>error detected</b>, frame discarded. "
          "A zero remainder does not <i>prove</i> the frame is correct — an error pattern that is itself a multiple of G slips through — but such errors are very rare.", "Worked example 4: receiver check")
+ h("What CRC detects")
+ p("Let the received frame be T(x) + E(x), where E(x) has a 1 wherever a bit flipped. The error goes <b>undetected only if G(x) divides E(x)</b>. From this:")
+ table(["Error type", "Detected when …"],
  ["All <b>single-bit</b> errors", "G has at least two terms (the x<sup>r</sup> and the 1 term)"],
  ["All <b>double-bit</b> errors (two isolated bits)", "G does not divide x<sup>t</sup> + 1 for any t up to the frame length"],
  ["All <b>odd numbers</b> of errors", "G has <b>(x + 1)</b> as a factor — true exactly when G has an <b>even number of terms</b>"],
  ["All <b>burst errors of length ≤ r</b>", "Always (G has degree r and a constant term 1)"],
  ["Bursts of length r + 1", "Detected with probability 1 − (1/2)<sup>r−1</sup>"],
  ["Bursts longer than r + 1", "Detected with probability 1 − (1/2)<sup>r</sup>"])
+ h("Standard generator polynomials")
+ table(["Name", "Polynomial", "Bits of CRC", "Used in"],
  ["CRC-8", "x<sup>8</sup> + x<sup>2</sup> + x + 1", "8", "<b>ATM cell header</b> (HEC)"],
  ["CRC-12", "x<sup>12</sup> + x<sup>11</sup> + x<sup>3</sup> + x<sup>2</sup> + x + 1", "12", "6-bit character streams (old)"],
  ["CRC-16 (IBM/ANSI)", "x<sup>16</sup> + x<sup>15</sup> + x<sup>2</sup> + 1", "16", "BISYNC, USB data, Modbus"],
  ["<b>CRC-CCITT</b> (CRC-16-CCITT)", "x<sup>16</sup> + x<sup>12</sup> + x<sup>5</sup> + 1", "16", "<b>HDLC, PPP</b> (default FCS), X.25, Bluetooth"],
  ["<b>CRC-32</b>", "x<sup>32</sup> + x<sup>26</sup> + x<sup>23</sup> + x<sup>22</sup> + x<sup>16</sup> + x<sup>12</sup> + x<sup>11</sup> + x<sup>10</sup> + x<sup>8</sup> + x<sup>7</sup> + x<sup>5</sup> + x<sup>4</sup> + x<sup>2</sup> + x + 1", "32", "<b>Ethernet, Wi-Fi</b>, ATM AAL5, ZIP, PNG"])
+ ul("CRC-16 and CRC-CCITT both have an even number of terms (4), so both contain (x + 1) and catch every odd number of errors.",
     "CRC-32 catches every burst of up to 32 bits.",
     "CRC protects against <b>accidental</b> errors only. It is <b>not</b> a security check: anyone can change data and recompute a valid CRC. Use a MAC or hash for integrity against attackers (see [[n-tls]]).")
+ table(["", "Checksum", "CRC"],
  ["Maths", "One's-complement addition", "Modulo-2 polynomial division"],
  ["Strength", "Weaker (misses swapped words)", "Much stronger, catches all short bursts"],
  ["Done by", "Software (easy to compute)", "Hardware (shift registers + XOR)"],
  ["Layer", "IP, TCP, UDP, ICMP (layers 3–4)", "Ethernet, Wi-Fi, HDLC, PPP (layer 2)"])
+ trap("Append <b>r</b> zeros where r = <b>degree</b> of G = (bits of G) − 1 — not the number of bits in G. Keep leading zeros in the remainder (it must be exactly r bits). The receiver divides the received codeword <b>without</b> adding zeros. In mod-2 division, 'subtract' is XOR: no borrows.")
+ key("CRC = modulo-2 (XOR) division by a generator G of degree r; append r zeros; remainder (r bits) = CRC = FCS; send data + remainder; receiver divides and expects remainder 0. 10011 = x<sup>4</sup> + x + 1. Detects all single-bit errors, all odd-count errors if (x + 1) is a factor (even number of terms), all bursts ≤ r bits. Ethernet/Wi-Fi use <b>CRC-32</b>; HDLC/PPP use <b>CRC-CCITT</b> (x<sup>16</sup> + x<sup>12</sup> + x<sup>5</sup> + 1); ATM header uses <b>CRC-8</b>. CRC is a cyclic code, done in hardware, not cryptographically secure. Classic answers: 1001 ÷ 1011 → 110; 1101011111 ÷ 10011 → 0010.", "Most likely to be asked")
)),

S("n-hamming", "Hamming Code: Single-Error Correction", (
plain("A <b>Hamming code</b> (Richard Hamming, Bell Labs, 1950) adds a few <b>parity bits</b> at positions 1, 2, 4, 8, 16 … (the powers of 2). Each parity bit checks a different group of positions. If one bit is flipped, the receiver re-checks the groups; the pattern of failed checks spells out, in binary, the <b>position of the bad bit</b>, which it simply flips back.",
      "So a Hamming code can <b>correct any single-bit error</b> (and detect two-bit errors). Its d<sub>min</sub> is 3.",
      analogy="Think of the game 'guess my number from 1 to 7' with three yes/no questions: 'is it odd?', 'is it 2, 3, 6 or 7?', 'is it 4 or more?'. The three answers spell the number in binary. The three Hamming parity checks ask exactly these questions about where the error is.")
+ h("How many parity bits? 2<sup>r</sup> ≥ m + r + 1")
+ p("With m data bits and r parity bits, the r check results must be able to name every one of the m + r positions <b>plus</b> 'no error'. So 2<sup>r</sup> ≥ m + r + 1. Take the <b>smallest</b> r that works.")
+ table(["Data bits m", "Parity bits r", "Check", "Total n", "Code name"],
  ["1", "2", "4 ≥ 1 + 2 + 1 = 4", "3", "(3,1)"],
  ["4", "3", "8 ≥ 4 + 3 + 1 = 8", "7", "<b>(7,4)</b>"],
  ["5 – 7", "4", "16 ≥ 7 + 4 + 1 = 12", "9 – 11", ""],
  ["8", "4", "16 ≥ 8 + 4 + 1 = 13", "12", "(12,8)"],
  ["11", "4", "16 ≥ 11 + 4 + 1 = 16", "15", "<b>(15,11)</b>"],
  ["12", "5", "r = 4 fails (16 &lt; 12 + 4 + 1 = 17); r = 5: 32 ≥ 18", "17", ""],
  ["16", "5", "32 ≥ 16 + 5 + 1 = 22", "21", ""],
  ["26", "5", "32 ≥ 26 + 5 + 1 = 32", "31", "(31,26)"],
  ["32", "6", "64 ≥ 32 + 6 + 1 = 39", "38", ""],
  ["57", "6", "64 ≥ 57 + 6 + 1 = 64", "63", "(63,57)"],
  ["64", "7", "128 ≥ 64 + 7 + 1 = 72", "71", ""],
  ["120", "7", "128 ≥ 120 + 7 + 1 = 128", "127", "(127,120)"])
+ p("The 'perfect' Hamming codes have n = 2<sup>r</sup> − 1 and m = 2<sup>r</sup> − 1 − r: (7,4), (15,11), (31,26), (63,57), (127,120).")
+ h("Which positions does each parity bit check?")
+ p("Number the bits 1, 2, 3 … from the <b>left</b> (as Tanenbaum does). Parity bit P<sub>k</sub> sits at position k (k = 1, 2, 4, 8 …) and checks every position whose binary number has that bit set. Use <b>even parity</b> unless told otherwise.")
+ table(["Parity bit", "Checks positions", "Rule in words"],
  ["P1", "1, 3, 5, 7, 9, 11, 13, 15 …", "Check 1, skip 1"],
  ["P2", "2, 3, 6, 7, 10, 11, 14, 15 …", "Check 2, skip 2"],
  ["P4", "4, 5, 6, 7, 12, 13, 14, 15 …", "Check 4, skip 4"],
  ["P8", "8 – 15, 24 – 31 …", "Check 8, skip 8"])
+ h("Encoding: Hamming (7,4) for data 1011")
+ ol("Positions 1, 2, 4 are parity; data goes in 3, 5, 6, 7 in order: D3 = 1, D5 = 0, D6 = 1, D7 = 1.",
     "P1 = D3 ⊕ D5 ⊕ D7 = 1 ⊕ 0 ⊕ 1 = <b>0</b>.",
     "P2 = D3 ⊕ D6 ⊕ D7 = 1 ⊕ 1 ⊕ 1 = <b>1</b>.",
     "P4 = D5 ⊕ D6 ⊕ D7 = 0 ⊕ 1 ⊕ 1 = <b>0</b>.",
     "Codeword (positions 1 to 7) = P1 P2 D3 P4 D5 D6 D7 = <b>0 1 1 0 0 1 1</b> = <code>0110011</code>.")
+ example("Received <code>0110111</code>. Recompute each check over its group (even parity — the count of 1s should be even):<br>"
          "C1 over positions 1, 3, 5, 7 = 0, 1, 1, 1 → three 1s → <b>1</b> (fails).<br>"
          "C2 over positions 2, 3, 6, 7 = 1, 1, 1, 1 → four 1s → <b>0</b> (passes).<br>"
          "C4 over positions 4, 5, 6, 7 = 0, 1, 1, 1 → three 1s → <b>1</b> (fails).<br>"
          "Syndrome C4 C2 C1 = <b>101 = 5</b>. Bit 5 is wrong: flip it → <code>0110011</code>. Data = bits 3, 5, 6, 7 = <b>1011</b>.", "Worked example: correcting a single error")
+ example("XOR together the <b>position numbers</b> of every bit that is 1. For <code>0110111</code> the 1s are at 2, 3, 5, 6, 7: 2 ⊕ 3 = 1, 1 ⊕ 5 = 4, 4 ⊕ 6 = 2, 2 ⊕ 7 = <b>5</b>. Non-zero → error at position 5. For a correct codeword (<code>0110011</code>: 2 ⊕ 3 ⊕ 6 ⊕ 7) the result is 0.", "Shortcut: syndrome by XOR of positions")
+ h("Encoding 7 data bits: 1001101 → 11-bit codeword")
+ p("m = 7 → r = 4 (16 ≥ 12), n = 11. Parity at 1, 2, 4, 8; data at 3, 5, 6, 7, 9, 10, 11 = 1, 0, 0, 1, 1, 0, 1.")
+ table(["Parity", "Data positions checked", "Data bits", "1s", "Parity bit"],
  ["P1", "3, 5, 7, 9, 11", "1, 0, 1, 1, 1", "4", "<b>0</b>"],
  ["P2", "3, 6, 7, 10, 11", "1, 0, 1, 0, 1", "3", "<b>1</b>"],
  ["P4", "5, 6, 7", "0, 0, 1", "1", "<b>1</b>"],
  ["P8", "9, 10, 11", "1, 0, 1", "2", "<b>0</b>"])
+ example("Codeword (positions 1 → 11) = <b><code>01110010101</code></b>. If bit 10 flips, the receiver gets <code>01110010111</code>: C1 = 0, C2 = 1, C4 = 0, C8 = 1 → syndrome <b>1010 = 10</b> → flip bit 10 back.", "Result and check")
+ trap("Books number the positions differently. Forouzan and many Indian books number from the <b>right</b> (position 1 = rightmost bit). With that convention the same data 1001101 gives <code>10011100101</code>, not <code>01110010101</code>. Both are correct; the method is the same. In an exam, follow the numbering the question uses, and check whether it says even or odd parity.", "Exam trap: left-to-right or right-to-left")
+ h("SECDED: single-error correction, double-error detection")
+ p("A plain Hamming code (d<sub>min</sub> = 3) will <b>mis-correct</b> a two-bit error: it 'fixes' a third, innocent bit. Adding one <b>overall parity bit</b> over the whole codeword raises d<sub>min</sub> to 4, so the code can correct 1 error <b>and</b> detect 2. Example: (7,4) becomes (8,4): <code>0110011</code> + overall even parity 0 = <code>01100110</code>.")
+ table(["Hamming syndrome", "Overall parity", "Meaning"],
  ["0", "OK", "No error"],
  ["≠ 0", "Fails", "Single error → correct the bit the syndrome names"],
  ["≠ 0", "OK", "<b>Double error</b> → detect only, ask for resend"],
  ["0", "Fails", "The overall parity bit itself is wrong"])
+ ul("ECC memory in servers uses SECDED: <b>64 data bits + 8 check bits = 72 bits</b> (7 Hamming bits for 64 data bits + 1 overall bit).",
     "Hamming codes correct only scattered single errors. For <b>burst</b> errors, send several codewords <b>interleaved</b> (column by column): a burst then hits at most one bit of each codeword, and each one corrects its own bit.")
+ key("Parity bits at positions 1, 2, 4, 8 … (powers of 2); need smallest r with <b>2<sup>r</sup> ≥ m + r + 1</b> (m = 4 → 3, m = 7 or 8 → 4, m = 16 → 5, m = 32 → 6, m = 64 → 7); (7,4) code: rate 4/7, d<sub>min</sub> = 3 → corrects 1 or detects 2. P1 checks 1, 3, 5, 7 …; P2 checks 2, 3, 6, 7 …; P4 checks 4–7, 12–15 …. Syndrome (C4 C2 C1 in binary) = position of the bad bit; 0 = no error. 1011 → <code>0110011</code> (even parity, numbered from the left). SECDED adds one overall parity bit, d<sub>min</sub> 4, used in ECC RAM (72, 64). Hamming code is an FEC code.", "Most likely to be asked")
)),

S("n-flow", "Flow and Error Control: Stop-and-Wait, Go-Back-N, Selective Repeat", (
plain("<b>Flow control</b> makes sure a fast sender does not drown a slow receiver: the sender may send only as much as the receiver has said it can take. <b>Error control</b> makes sure lost or damaged frames are noticed and sent again. At layer 2 both are done together by <b>ARQ</b> protocols (Automatic Repeat reQuest): the receiver sends <b>acknowledgements (ACKs)</b>, the sender keeps a <b>timer</b>, and anything not acknowledged in time is resent.",
      "There are three standard ARQ protocols: <b>Stop-and-Wait</b> (one frame at a time), <b>Go-Back-N</b> (many frames, resend from the lost one onwards) and <b>Selective Repeat</b> (many frames, resend only the lost ones). The last two are <b>sliding window</b> protocols.",
      analogy="Dictating a phone number to a friend: you say one digit and wait for 'OK' (stop-and-wait); or you say four digits at a time, and if the friend missed the second one you repeat from the second digit (go-back-N); or you repeat only the one digit they missed (selective repeat).")
+ h("Terms and symbols")
+ table(["Symbol", "Meaning", "Formula"],
  ["T<sub>t</sub>", "Transmission time: time to push all bits of a frame onto the link", "L / B (frame length ÷ bandwidth)"],
  ["T<sub>p</sub>", "Propagation time: time for one bit to travel the link", "d / v (distance ÷ signal speed, about 2 × 10<sup>8</sup> m/s in cable)"],
  ["RTT", "Round-trip time", "2 × T<sub>p</sub> (plus T<sub>t</sub> of the ACK and processing, usually ignored)"],
  ["<b>a</b>", "Ratio of propagation to transmission time", "<b>a = T<sub>p</sub> / T<sub>t</sub></b>"],
  ["W (or N)", "Window size: frames the sender may have 'in flight' without an ACK", ""],
  ["k", "Bits in the sequence-number field; numbers run 0 to 2<sup>k</sup> − 1 and then repeat", ""])
+ p("Delays are explained in [[n-perf]]. Small a (short LAN) means a frame is still being sent when its first bit arrives; large a (satellite) means the link is mostly empty while the sender waits.")
+ h("1. Stop-and-Wait ARQ")
+ ul("Send <b>one</b> frame, start a timer, then wait for its ACK before sending the next.",
     "If the timer expires (frame lost, frame damaged and dropped, or ACK lost), <b>resend</b> the frame. The timeout must be longer than one RTT.",
     "Frames are numbered <b>0, 1, 0, 1 …</b> (a 1-bit sequence number) so the receiver can spot a <b>duplicate</b> when an ACK was lost and the sender resent the same frame.",
     "The ACK carries the number of the <b>next frame expected</b> (Forouzan's convention): after frame 0 arrives, the receiver sends ACK 1.",
     "Sender window = receiver window = <b>1</b>.",
     "Efficiency (link utilisation) <b>η = T<sub>t</sub> / (T<sub>t</sub> + 2T<sub>p</sub>) = 1 / (1 + 2a)</b>. Fine on short links, terrible on long ones.")
+ h("Sliding window: the idea")
+ p("Instead of waiting after each frame, the sender may send up to <b>W</b> frames before it needs an ACK. As ACKs arrive, the window <b>slides</b> forward. If W is large enough to keep sending until the first ACK comes back, the link is never idle.")
+ SLIDING_SVG
+ h("2. Go-Back-N ARQ (GBN)")
+ ul("Sender window up to <b>2<sup>k</sup> − 1</b>; receiver window = <b>1</b> (the receiver accepts only the next in-order frame).",
     "The receiver <b>discards out-of-order frames</b> — no buffering — and sends <b>cumulative ACKs</b> (ACK n means 'everything before n has arrived').",
     "When a frame is lost, its timer expires and the sender <b>goes back</b>: it resends that frame and <b>every frame sent after it</b>.",
     "Simple receiver, but wastes bandwidth on a noisy link (many good frames are resent).",
     "Why not 2<sup>k</sup>? With k = 2 (numbers 0–3) and W = 4: the sender sends 0, 1, 2, 3 and all four ACKs are lost. It resends 0 — but the receiver now expects a <i>new</i> frame 0 and wrongly accepts the old one as new. With W = 3 the receiver expects 3 and correctly rejects the old 0.")
+ h("3. Selective Repeat ARQ (SR)")
+ ul("Sender window = receiver window ≤ <b>2<sup>k−1</sup></b> (half the sequence space).",
     "The receiver <b>buffers out-of-order frames</b> and acknowledges each frame <b>individually</b>; it may send a <b>NAK</b> for a missing frame to ask for it at once.",
     "Only the <b>lost or damaged frames</b> are resent; each frame has its own timer.",
     "Best use of bandwidth, but a more complex receiver with buffers and re-ordering.",
     "Why only half? With k = 2 and W = 3: the sender sends 0, 1, 2, all arrive, all ACKs are lost. The receiver's window has moved to 3, 0, 1. The sender resends the old 0, which falls inside the new window and is wrongly accepted as new. With W = 2 the windows {0, 1} and {2, 3} never overlap.")
+ h("Comparison")
+ table(["", "Stop-and-Wait", "Go-Back-N", "Selective Repeat"],
  ["Sender window", "1", "≤ 2<sup>k</sup> − 1", "≤ 2<sup>k−1</sup>"],
  ["Receiver window", "1", "1", "Same as sender (≤ 2<sup>k−1</sup>)"],
  ["Sequence numbers needed for window W", "2 (1 bit)", "W + 1", "2W"],
  ["ACKs", "One per frame", "<b>Cumulative</b>", "<b>Individual</b> (plus NAK)"],
  ["Out-of-order frames", "—", "Discarded", "Buffered"],
  ["On a loss, resend", "That frame", "<b>That frame and all after it</b>", "<b>Only that frame</b>"],
  ["Timers", "1", "1 (oldest unacknowledged frame)", "One per frame"],
  ["Efficiency (no errors)", "1 / (1 + 2a)", "W / (1 + 2a), at most 1", "W / (1 + 2a), at most 1"],
  ["Used in", "Simple links; 802.11 Wi-Fi (per frame)", "HDLC with REJ; similar idea in TCP", "HDLC with SREJ; TCP with SACK"])
+ h("Efficiency and throughput formulas")
+ table(["Quantity", "Formula"],
  ["Efficiency, stop-and-wait", "η = 1 / (1 + 2a)"],
  ["Efficiency, window W", "η = W / (1 + 2a) if W &lt; 1 + 2a; otherwise η = 1 (100%)"],
  ["Window for full utilisation", "W ≥ 1 + 2a  (the sender keeps sending until the first ACK returns)"],
  ["Throughput (useful rate)", "η × B  =  W × L / (T<sub>t</sub> + 2T<sub>p</sub>), capped at B"],
  ["Sequence bits for window W", "GBN: k = ⌈log<sub>2</sub>(W + 1)⌉;  SR: k = ⌈log<sub>2</sub>(2W)⌉ = 1 + ⌈log<sub>2</sub>W⌉"],
  ["Including ACK time and processing", "η = T<sub>t</sub> / (T<sub>t</sub> + 2T<sub>p</sub> + T<sub>ack</sub> + T<sub>proc</sub> + T<sub>queue</sub>)"],
  ["Average transmissions per frame (frame error probability p)", "1 / (1 − p)"])
+ h("With errors (Stallings' formulas, p = probability a frame is lost or damaged)")
+ table(["Protocol", "W ≥ 1 + 2a", "W &lt; 1 + 2a"],
  ["Stop-and-Wait", "—", "(1 − p) / (1 + 2a)"],
  ["Selective Repeat", "1 − p", "W(1 − p) / (1 + 2a)"],
  ["Go-Back-N", "(1 − p) / (1 + 2ap)", "W(1 − p) / [(1 + 2a)(1 − p + Wp)]"])
+ h("Piggybacking, NAK and ACK numbering")
+ ul("<b>Piggybacking</b>: in two-way traffic, the ACK for received frames rides inside the next <b>data frame</b> going back, instead of being sent as a separate small frame. Saves bandwidth. HDLC carries it in the N(R) field; TCP in its acknowledgement number.",
     "If no data is ready to go back, the receiver waits a short time and then sends a separate ACK, so the sender's timer does not run out.",
     "<b>NAK</b> (negative acknowledgement): the receiver tells the sender 'frame n is missing or bad' straight away, so the sender need not wait for a timeout. HDLC's REJ (go back) and SREJ (selective) are NAKs.",
     "<b>Cumulative ACK</b> n = 'all frames up to n − 1 received' (GBN, TCP). <b>Individual ACK</b> n = 'frame n received' (SR).")
+ trap("Window limits: GBN <b>2<sup>k</sup> − 1</b>, SR <b>2<sup>k−1</sup></b>; for k = 3 these are 7 and 4, for k = 4 they are 15 and 8. Do not mix them up. Stop-and-wait needs only a <b>1-bit</b> sequence number. When a question just says 'sliding window' without naming GBN or SR, most answer keys take 2<sup>k</sup> ≥ W; check whether 2<sup>k</sup> − 1 or 2<sup>k−1</sup> changes the answer.")
+ trap("Forouzan computes utilisation as frame bits ÷ (bandwidth × RTT), the bandwidth-delay product, with RTT including everything: 1 Mbps, RTT 20 ms, 1000-bit frames → 1000 / 20,000 = <b>5%</b>. The formula 1 / (1 + 2a) with 2T<sub>p</sub> = 20 ms gives 1 / 21 = <b>4.76%</b>. If a question gives T<sub>p</sub>, use 1 / (1 + 2a); if it gives only a round-trip time and frame size, the bandwidth-delay method is what the setter usually means.", "Exam trap: two ways to count the cycle")
+ key("ARQ = ACK + timer + resend. Stop-and-wait: window 1, sequence numbers 0/1 (1 bit), η = 1/(1 + 2a), a = T<sub>p</sub>/T<sub>t</sub>. Go-Back-N: sender window ≤ <b>2<sup>k</sup> − 1</b>, receiver window 1, cumulative ACK, discards out-of-order frames, resends the lost frame and all after it. Selective Repeat: windows ≤ <b>2<sup>k−1</sup></b>, individual ACKs and NAKs, buffers out-of-order frames, resends only lost frames, timer per frame. Sliding window η = W/(1 + 2a), 100% when W ≥ 1 + 2a. Throughput = η × B. Piggybacking = ACK inside a data frame. Sequence numbers for window W: GBN W + 1, SR 2W.", "Most likely to be asked")
)),

S("n-flow-num", "Flow-Control Numericals: Utilisation, Window Size and Sequence Bits", (
plain("Almost every flow-control numerical uses the same four steps: (1) find T<sub>t</sub> = L / B, (2) find T<sub>p</sub> = d / v, (3) find a = T<sub>p</sub> / T<sub>t</sub> and 1 + 2a, (4) apply η = W / (1 + 2a). Watch the units: convert bytes to bits (× 8), km to m, ms to s.",
      analogy="A pipe from a water tank to a far garden: stop-and-wait is sending one bucket and waiting for it to come back empty; the window is the number of buckets you are allowed to have on the road at once. To keep the road full, you need enough buckets to cover the whole round trip.")
+ example("Frame L = 1000 bits, B = 1 Mbps, link 2000 km, v = 2 × 10<sup>8</sup> m/s, stop-and-wait.<br>"
          "T<sub>t</sub> = 1000 / 10<sup>6</sup> = 1 ms. T<sub>p</sub> = 2 × 10<sup>6</sup> / 2 × 10<sup>8</sup> = 10 ms. a = 10.<br>"
          "η = 1 / (1 + 20) = 1/21 = <b>4.76%</b>. Throughput = 0.0476 × 1 Mbps ≈ <b>47.6 kbps</b>.", "Numerical 1: stop-and-wait utilisation")
+ example("A 4 kbps link has T<sub>p</sub> = 20 ms. For what frame sizes does stop-and-wait give at least 50% efficiency?<br>"
          "η = T<sub>t</sub> / (T<sub>t</sub> + 2T<sub>p</sub>) ≥ 1/2 → T<sub>t</sub> ≥ 2T<sub>p</sub> = 40 ms.<br>"
          "L = T<sub>t</sub> × B = 0.04 × 4000 = <b>160 bits</b> or more.", "Numerical 2: frame size for 50% efficiency (GATE-style)")
+ example("Satellite link: B = 1 Mbps, L = 1000 bits, T<sub>p</sub> = 270 ms (geostationary, one way).<br>"
          "T<sub>t</sub> = 1 ms, a = 270, 1 + 2a = 541.<br>"
          "Stop-and-wait: η = 1/541 = <b>0.18%</b> (throughput only about 1.85 kbps).<br>"
          "Window for 100%: W ≥ <b>541</b> frames.<br>"
          "GBN bits: need 2<sup>k</sup> − 1 ≥ 541. 2<sup>9</sup> − 1 = 511 is too small, 2<sup>10</sup> − 1 = 1023 works → <b>k = 10</b>.<br>"
          "SR bits: need 2<sup>k−1</sup> ≥ 541 → 2<sup>k−1</sup> = 1024 → <b>k = 11</b>.", "Numerical 3: satellite link, window and sequence bits")
+ example("T<sub>t</sub> = 1 ms, T<sub>p</sub> = 5 ms → a = 5, 1 + 2a = 11.<br>"
          "GBN with W = 7: η = 7/11 = <b>63.6%</b>.<br>"
          "GBN with W = 15 (4-bit numbers): 15 &gt; 11 → η = <b>100%</b>.<br>"
          "SR with 3-bit numbers: W = 2<sup>2</sup> = 4 → η = 4/11 = <b>36.4%</b>.", "Numerical 4: sliding-window efficiency")
+ example("Frames of 1000 bits on a 1 Mbps link, T<sub>p</sub> = 25 ms. Minimum sequence-number bits for full utilisation?<br>"
          "T<sub>t</sub> = 1 ms, 1 + 2a = 1 + 50 = 51 → W = 51.<br>"
          "2<sup>k</sup> ≥ 51 → <b>k = 6</b> (64). The same with GBN (2<sup>6</sup> − 1 = 63 ≥ 51). With SR, 2<sup>k−1</sup> ≥ 51 → k = 7.<br>"
          "Wording variant: if the question asks how many frames can be <b>in transit on the link</b> at one moment, that is T<sub>p</sub> / T<sub>t</sub> = 25 frames → 2<sup>5</sup> = 32 ≥ 25 → <b>5 bits</b>. Read the wording carefully.", "Numerical 5: sequence bits (GATE-style)")
+ example("B = 10 Mbps, frames of 1000 bytes, RTT (2T<sub>p</sub>) = 100 ms, window W = 10.<br>"
          "L = 8000 bits, T<sub>t</sub> = 0.8 ms. One cycle = T<sub>t</sub> + RTT = 100.8 ms. W × T<sub>t</sub> = 8 ms &lt; 100.8 ms, so the window runs out.<br>"
          "Throughput = W × L / cycle = 80,000 / 0.1008 ≈ <b>794 kbps</b>; η = 8 / 100.8 ≈ <b>7.9%</b>.", "Numerical 6: throughput with a small window")
+ example("Same link (10 Mbps, 8000-bit frames) but RTT = 40 ms. What window gives 5 Mbps?<br>"
          "Cycle = 0.8 + 40 = 40.8 ms. Need W × 8000 / 0.0408 ≥ 5 × 10<sup>6</sup> → W ≥ 25.5 → <b>W = 26</b>.", "Numerical 7: window for a target throughput")
+ example("T<sub>t</sub> = 1 ms, ACK transmission time 0.1 ms, T<sub>p</sub> = 0.5 ms, stop-and-wait.<br>"
          "η = T<sub>t</sub> / (T<sub>t</sub> + T<sub>ack</sub> + 2T<sub>p</sub>) = 1 / (1 + 0.1 + 1) = 1/2.1 = <b>47.6%</b>.", "Numerical 8: counting the ACK time")
+ example("Frame error probability p = 0.2 → average transmissions per frame = 1 / (1 − 0.2) = <b>1.25</b>.<br>"
          "With a = 2 and p = 0.1 (Stallings): stop-and-wait η = 0.9 / 5 = <b>18%</b>; SR with W = 3: 3 × 0.9 / 5 = <b>54%</b>; GBN with W ≥ 5: 0.9 / (1 + 0.4) = <b>64.3%</b>; SR with W ≥ 5: 1 − p = <b>90%</b>.", "Numerical 9: effect of errors")
+ example("Station A sends <b>9 packets</b> using Go-Back-N with <b>window 3</b>. Every <b>5th packet</b> A transmits is lost; no ACK is lost. How many transmissions?<br>"
          "Rule: after a lost frame, the sender still sends the rest of its window, then times out and goes back to the lost frame.<br>"
          "Transmissions: 1, 2, 3, 4, <b>5✗</b>, 6, 7 | back to 5: 5, 6, <b>7✗</b>, 8, 9 | back to 7: 7, 8, <b>9✗</b> | back to 9: 9.<br>"
          "Count = 7 + 5 + 3 + 1 = <b>16 transmissions</b>. (With 10 packets the same rule gives 18.)", "Numerical 10: GBN retransmission count (GATE 2006)")
+ example("Same loss pattern (every 5th transmission lost), 10 packets, but Selective Repeat: only lost frames are resent, so each loss costs exactly one extra transmission.<br>"
          "Need T − ⌊T/5⌋ = 10. T = 11 gives 11 − 2 = 9 (not enough); T = 12 gives 12 − 2 = 10. <b>12 transmissions</b>.", "Numerical 11: SR retransmission count")
+ example("Window 8 with SR needs 2 × 8 = 16 sequence numbers → <b>4 bits</b>. Window 8 with GBN needs 8 + 1 = 9 numbers → also <b>4 bits</b>. "
          "With 5-bit numbers: GBN window up to <b>31</b>, SR up to <b>16</b>. With 1-bit numbers: only stop-and-wait (GBN would give 1, SR 1).", "Numerical 12: sequence numbers from window size")
+ example("1 Gbps link, RTT = 20 ms, frames of 1500 bytes (12,000 bits). T<sub>t</sub> = 12 µs.<br>"
          "W = (T<sub>t</sub> + RTT) / T<sub>t</sub> = 20.012 ms / 0.012 ms ≈ 1667.7 → <b>1668 frames</b> must be in flight. GBN needs 2<sup>k</sup> − 1 ≥ 1668 → <b>k = 11</b> bits.<br>"
          "This is why long fast links need big windows (the same reason TCP has a window-scale option, see [[n-tcp]]).", "Numerical 13: a fast long-distance link")
+ trap("Convert units first: 1 KB in these questions usually means 1000 bytes (8000 bits) unless 1024 is stated; 1 Mbps = 10<sup>6</sup> bps (not 2<sup>20</sup>). Use <b>one-way</b> T<sub>p</sub> in a = T<sub>p</sub>/T<sub>t</sub> — if the question gives RTT, halve it. Efficiency can never exceed 100%: if W &gt; 1 + 2a, the answer is 1.")
+ key("Recipe: T<sub>t</sub> = L/B, T<sub>p</sub> = d/v, a = T<sub>p</sub>/T<sub>t</sub>, η = W/(1 + 2a) (W = 1 for stop-and-wait), throughput = η × B. Full utilisation needs W = 1 + 2a. Bits: GBN smallest k with 2<sup>k</sup> − 1 ≥ W; SR smallest k with 2<sup>k−1</sup> ≥ W. Classic answers: 4 kbps + 20 ms → 160-bit frames for 50%; 1 Mbps, 1000-bit frames, 25 ms → W = 51, 6 bits; GBN window 3, 9 packets, every 5th lost → 16 transmissions. Average transmissions with error probability p = 1/(1 − p).", "Most likely to be asked")
)),

S("n-hdlc", "HDLC, PPP, SLIP and WAN Links: X.25, Frame Relay, ATM, MPLS", (
plain("<b>HDLC</b> and <b>PPP</b> are the two classic data link protocols for <b>point-to-point</b> links such as leased lines and dial-up or DSL connections. HDLC is <b>bit-oriented</b> (bit stuffing); PPP is <b>byte-oriented</b> (byte stuffing) and is the one the Internet actually uses for such links.",
      "Older and carrier WAN services — X.25, Frame Relay, ATM and today MPLS — also work mostly at layer 2: they set up <b>virtual circuits</b> and forward frames, cells or labelled packets along them.",
      analogy="HDLC and PPP are like the format of a registered letter between two offices that only write to each other. X.25, Frame Relay, ATM and MPLS are like the courier company's own routes: once a route (virtual circuit) is booked, every parcel just carries a short route number instead of the full address.")
+ h("HDLC (High-level Data Link Control)")
+ ul("Standardised by <b>ISO</b> (ISO 13239); based on IBM's <b>SDLC</b>. Bit-oriented; uses <b>bit stuffing</b> (see [[n-framing]]).",
     "Relatives built from it: <b>LAPB</b> (X.25), <b>LAPD</b> (ISDN D channel), <b>LAPF</b> (Frame Relay), LAPM (modems). Cisco routers use their own 'Cisco HDLC' (with a protocol-type field) by default on serial links.",
     "Uses sliding-window ARQ: Go-Back-N with REJ, or Selective Repeat with SREJ; ACKs are <b>piggybacked</b> in the N(R) field.")
+ table(["Field", "Size", "Contents"],
  ["Flag", "8 bits", "<b>01111110</b> (0x7E) — start of frame"],
  ["Address", "8 bits (extendable)", "Address of the secondary station; all 1s = broadcast"],
  ["Control", "8 bits (16 in extended mode)", "Frame type, sequence numbers N(S) and N(R), Poll/Final bit"],
  ["Information", "Variable", "User data (I-frames) or management data (some U-frames)"],
  ["FCS", "16 or 32 bits", "CRC-CCITT (16-bit) or CRC-32"],
  ["Flag", "8 bits", "01111110 — end of frame (may also start the next frame)"])
+ table(["Frame type", "Control starts with", "Carries", "Examples"],
  ["<b>I-frame</b> (information)", "0", "User data + N(S) (its own number) + N(R) (piggybacked ACK) + P/F", "—"],
  ["<b>S-frame</b> (supervisory)", "10", "Only flow/error control, no data; N(R)", "<b>RR</b> (receive ready = ACK), <b>RNR</b> (receive not ready = stop), <b>REJ</b> (reject = go back N), <b>SREJ</b> (selective reject)"],
  ["<b>U-frame</b> (unnumbered)", "11", "Link management: set mode, connect, disconnect", "SNRM, SARM, <b>SABM</b>, SABME (set modes), <b>UA</b> (unnumbered ACK), <b>DISC</b>, FRMR (frame reject), UI"])
+ ul("Normal control field: 3-bit sequence numbers (modulo 8) → GBN window up to 7. Extended (16-bit control): 7-bit numbers (modulo 128) → window up to 127.",
     "<b>P/F bit</b>: called Poll when sent by the primary (asking for a reply), Final when sent by the secondary (last frame of its reply).")
+ h("HDLC stations, configurations and transfer modes")
+ table(["Mode", "Stations", "Who can start sending", "Typical use"],
  ["<b>NRM</b> — Normal Response Mode", "One primary, one or more secondaries (unbalanced)", "Only the primary; a secondary sends only when polled", "Multipoint lines, polling terminals"],
  ["<b>ARM</b> — Asynchronous Response Mode", "Primary and secondary (unbalanced)", "A secondary may send without being polled; the primary still controls the line", "Rarely used"],
  ["<b>ABM</b> — Asynchronous Balanced Mode", "Two <b>combined</b> stations (each both primary and secondary)", "Either side, any time", "<b>Point-to-point</b>; most common (LAPB)"])
+ h("PPP (Point-to-Point Protocol)")
+ ul("Defined in <b>RFC 1661</b> (1994). Used for dial-up, DSL (as <b>PPPoE</b>), leased lines and some mobile links. <b>Byte-oriented</b>: flag 0x7E, escape 0x7D (byte stuffing).",
     "Provides: framing, error <b>detection</b> (FCS), link setup and option negotiation (<b>LCP</b>), authentication (<b>PAP / CHAP</b>), network-layer configuration (<b>NCP</b>, e.g. IPCP gives the user an IP address), support for many network protocols.",
     "Does <b>not</b> provide: flow control, error correction or retransmission (bad frames are just dropped), sequence numbering (by default), or addressing for multipoint links.")
+ table(["Field", "Size (bytes)", "Value"],
  ["Flag", "1", "0x7E"],
  ["Address", "1", "0xFF (broadcast — there are only two ends)"],
  ["Control", "1", "0x03 (like an HDLC unnumbered frame)"],
  ["Protocol", "2 (or 1 if compressed)", "What is inside: <b>0x0021 IPv4</b>, 0x0057 IPv6, <b>0xC021 LCP</b>, <b>0xC023 PAP</b>, <b>0xC223 CHAP</b>, <b>0x8021 IPCP</b>"],
  ["Payload", "0 – 1500 by default (MRU, negotiable)", "The packet"],
  ["FCS", "2 (or 4)", "CRC-16-CCITT (CRC-32 if negotiated)"],
  ["Flag", "1", "0x7E"])
+ p("PPP <b>phases</b>: <b>Dead</b> → <b>Establish</b> (LCP negotiates options: maximum size, authentication method, compression) → <b>Authenticate</b> (optional: PAP or CHAP) → <b>Network</b> (NCP, e.g. IPCP) → <b>Open</b> (data flows) → <b>Terminate</b> (LCP closes) → Dead.")
+ table(["", "PAP", "CHAP"],
  ["Full form", "Password Authentication Protocol", "Challenge Handshake Authentication Protocol"],
  ["Handshake", "<b>Two-way</b>: user sends name + password; server says ACK or NAK", "<b>Three-way</b>: server sends a random <b>challenge</b>; client replies with a <b>hash</b> (MD5) of the challenge + shared secret; server says success or failure"],
  ["Password on the line", "Sent in <b>plain text</b>", "<b>Never sent</b> — only the hash"],
  ["Repeats", "Once at the start", "Can re-challenge at any time during the session"],
  ["Security", "Weak (replay and sniffing possible)", "Stronger (challenge changes each time)"])
+ ul("<b>PPPoE</b> (PPP over Ethernet, RFC 2516) adds 8 bytes, so the usual MTU on DSL/fibre broadband becomes <b>1492</b> bytes.",
     "<b>Multilink PPP</b> (MLPPP) bundles several links into one logical link.")
+ h("SLIP (Serial Line Internet Protocol)")
+ ul("RFC 1055 (1988); the simple predecessor of PPP. Frames end with <b>END = 0xC0</b>; escape byte <b>ESC = 0xDB</b>.",
     "Carries <b>only IP</b> (no protocol field), has <b>no error detection</b>, <b>no authentication</b>, no address negotiation (both ends must be configured by hand). CSLIP adds TCP/IP header compression.",
     "Replaced by PPP for all these reasons.")
+ h("WAN technologies")
+ table(["", "X.25", "Frame Relay", "ATM", "MPLS"],
  ["Period", "1976 (ITU-T); 1970s–90s", "Early 1990s", "Late 1980s–2000s (B-ISDN)", "Late 1990s (RFC 3031, 2001) – today"],
  ["Unit", "Packet (default 128 bytes)", "Variable frame", "<b>Fixed 53-byte cell</b>", "Packet with a 4-byte label"],
  ["Layers", "1, 2 (LAPB), 3 (packet layer)", "1 and 2 only", "Physical, ATM, AAL", "Between 2 and 3: '<b>layer 2.5</b>'"],
  ["Circuit identifier", "Logical channel number (12 bits)", "<b>DLCI</b> (10 bits in the default 2-byte header)", "<b>VPI / VCI</b>", "<b>Label</b> (20 bits)"],
  ["Error control", "At <b>every hop</b> (slow but reliable over noisy copper)", "Detect and drop only; end systems recover", "HEC protects only the header", "Left to upper layers"],
  ["Speed", "Up to 64 kbps (later 2 Mbps)", "56 kbps to 2 Mbps (up to 45 Mbps)", "155 Mbps (OC-3), 622 Mbps (OC-12)", "Any (runs over Ethernet, SONET …)"],
  ["Remember", "PAD connects terminals; X.121 addresses", "CIR; FECN / BECN congestion bits; DE (discard eligible) bit; PVCs; LMI", "Small fixed cells → low, predictable delay for voice", "Fast label switching, VPNs, traffic engineering"])
+ h("ATM details")
+ ul("Cell = <b>53 bytes = 5-byte header + 48-byte payload</b> (48 was a compromise between 32 and 64 bytes). Header overhead = 5/53 ≈ <b>9.4%</b>.",
     "Connection-oriented: <b>virtual paths</b> (VPI) contain <b>virtual circuits</b> (VCI). Uses asynchronous TDM: cells are sent only when there is data.",
     "UNI header: GFC 4 bits, VPI 8, VCI 16, PT 3, CLP 1 (cell loss priority), <b>HEC 8</b> (CRC-8 over the header; can correct 1-bit header errors). In the NNI header the GFC bits are added to VPI (12 bits).",
     "<b>AAL</b> (ATM Adaptation Layer) cuts upper-layer data into 48-byte pieces: <b>AAL1</b> constant bit rate (voice, circuit emulation), <b>AAL2</b> variable bit rate real-time (compressed voice/video), <b>AAL3/4</b> data (4 bytes of overhead per cell), <b>AAL5</b> data with an 8-byte trailer per packet (used for IP over ATM; also called SEAL).",
     "Service categories: CBR, VBR-rt, VBR-nrt, ABR, UBR.")
+ example("A 1500-byte IP packet sent with AAL5: add the 8-byte trailer → 1508 bytes. Cells needed = ⌈1508 / 48⌉ = <b>32</b> (the last one padded). Bytes on the wire = 32 × 53 = <b>1696</b>. Efficiency = 1500 / 1696 = <b>88.4%</b>. "
          "A 100-byte packet: 108 → ⌈108/48⌉ = 3 cells = 159 bytes → efficiency 62.9%.", "Worked example: ATM cell tax")
+ h("MPLS (Multiprotocol Label Switching)")
+ ul("The first router (<b>LER</b>, label edge router) classifies a packet into a <b>FEC</b> (forwarding equivalence class) and <b>pushes</b> a label. Core routers (<b>LSRs</b>) just <b>swap</b> labels by table lookup — no long IP lookup. The last router <b>pops</b> the label. The path is an <b>LSP</b> (label switched path).",
     "Label header = <b>32 bits</b>: Label <b>20</b> bits, Traffic Class 3 bits (old name EXP), <b>S</b> (bottom of stack) 1 bit, <b>TTL 8</b> bits. Labels can be stacked (used for VPNs).",
     "Inserted between the layer-2 header and the IP header → called <b>layer 2.5</b>. EtherType 0x8847.",
     "Labels are distributed by LDP or RSVP-TE. Uses: MPLS VPNs for companies, traffic engineering, fast reroute, QoS. MPLS has replaced Frame Relay and ATM in carrier networks.")
+ trap("HDLC = <b>bit</b>-oriented (bit stuffing); PPP = <b>byte</b>-oriented (byte stuffing, escape 0x7D). PAP sends the password in clear (2-way); CHAP uses a challenge and hash (3-way). ATM cell = 53 bytes with a <b>5</b>-byte header — not 48. Frame Relay identifies circuits by <b>DLCI</b>; ATM by <b>VPI/VCI</b>; MPLS by a <b>20-bit label</b>. MPLS is 'layer 2.5'.")
+ key("HDLC: ISO, bit-oriented, flag 01111110, frames I (starts 0), S (10: RR, RNR, REJ, SREJ) and U (11: SABM, UA, DISC); modes NRM, ARM, <b>ABM</b> (balanced, point-to-point); 3-bit or 7-bit sequence numbers; FCS CRC-16/32. PPP: RFC 1661, byte-oriented, fields 7E | FF | 03 | protocol | data | FCS | 7E; LCP sets up the link, NCP (IPCP) the network layer; <b>PAP</b> 2-way clear-text, <b>CHAP</b> 3-way challenge + MD5 hash; no flow control or retransmission; PPPoE MTU 1492. SLIP: IP only, no error detection, no authentication. X.25: hop-by-hop error control, LAPB. Frame Relay: DLCI, CIR, FECN/BECN, DE. ATM: 53-byte cell, 5-byte header, 48-byte payload, VPI/VCI, AAL1/2/3-4/5, HEC = CRC-8. MPLS: 32-bit shim, 20-bit label, layer 2.5, LER/LSR/LSP.", "Most likely to be asked")
)),

S("n-mac", "Multiple Access: ALOHA, CSMA, CSMA/CD, CSMA/CA, Token Passing", (
plain("When many stations share <b>one channel</b> (a shared cable, a hub, a radio frequency), two of them may send at the same moment. Their signals mix and both frames are destroyed — a <b>collision</b>. The <b>MAC sublayer</b> decides who may send when. These rules are called <b>multiple-access protocols</b>.",
      "There are three families: <b>random access</b> (anyone sends when it wants and collisions are handled), <b>controlled access</b> (stations take turns by permission), and <b>channelisation</b> (the channel is split by frequency, time or code).",
      analogy="A classroom discussion. ALOHA: anyone speaks whenever they like. CSMA: first listen, speak only if nobody is talking. CSMA/CD: if two start together, both stop at once and try again after a random pause. CSMA/CA: announce 'I need two minutes' before speaking. Token passing: only the person holding the talking stick may speak. Channelisation: split the class into groups in different rooms.")
+ table(["Family", "Protocols", "Collisions?"],
  ["<b>Random access</b> (contention)", "Pure ALOHA, slotted ALOHA, CSMA, <b>CSMA/CD</b>, <b>CSMA/CA</b>", "Yes, possible"],
  ["<b>Controlled access</b>", "Reservation, <b>polling</b>, <b>token passing</b>", "No"],
  ["<b>Channelisation</b>", "<b>FDMA, TDMA, CDMA</b> (also OFDMA)", "No"])
+ h("Pure ALOHA")
+ ul("Built at the <b>University of Hawaii</b> (Norman Abramson, ALOHAnet, 1970–71) to link islands by radio. The first random-access protocol.",
     "Rule: <b>send whenever you have a frame</b>. Wait for an ACK. If none arrives within a timeout (about 2 × the maximum propagation time), assume a collision, wait a random <b>back-off</b> time and resend.",
     "<b>Vulnerable time = 2 × T<sub>fr</sub></b> (T<sub>fr</sub> = frame transmission time): any other frame that starts within one frame time before or after ours overlaps with it.",
     "Throughput <b>S = G × e<sup>−2G</sup></b>, where G = average number of frames offered (new + retries) per frame time. Maximum <b>S = 1/(2e) ≈ 0.184 (18.4%) at G = 0.5</b>.")
+ h("Slotted ALOHA")
+ ul("Proposed by Roberts (1972). Time is divided into <b>slots</b> one frame long; a station may send <b>only at the start of a slot</b>. Needs clock synchronisation.",
     "A collision can happen only if two stations pick the same slot: <b>vulnerable time = T<sub>fr</sub></b> (half that of pure ALOHA).",
     "Throughput <b>S = G × e<sup>−G</sup></b>. Maximum <b>S = 1/e ≈ 0.368 (36.8%) at G = 1</b> — double pure ALOHA.",
     "At G = 1 (the best load): 36.8% of slots succeed, 36.8% are empty (e<sup>−1</sup>), and 26.4% have collisions.")
+ table(["", "Pure ALOHA", "Slotted ALOHA"],
  ["Send", "Any time", "Only at a slot boundary"],
  ["Vulnerable time", "<b>2 T<sub>fr</sub></b>", "<b>T<sub>fr</sub></b>"],
  ["Throughput S", "G e<sup>−2G</sup>", "G e<sup>−G</sup>"],
  ["Best load G", "0.5", "1"],
  ["Maximum throughput", "<b>18.4%</b> (1/2e)", "<b>36.8%</b> (1/e)"],
  ["Probability a frame succeeds", "e<sup>−2G</sup>", "e<sup>−G</sup>"],
  ["With N stations, each sending with probability p", "Np(1 − p)<sup>2(N−1)</sup>", "Np(1 − p)<sup>N−1</sup>"])
+ h("CSMA (Carrier Sense Multiple Access)")
+ ul("<b>Listen before talk</b>: sense the channel and send only if it is idle. This removes most collisions.",
     "Collisions still happen because of <b>propagation delay</b>: a station far away may not yet hear a frame that has already started. <b>Vulnerable time = T<sub>p</sub></b> (one-way propagation time).")
+ table(["Persistence method", "Channel idle", "Channel busy", "Result"],
  ["<b>1-persistent</b>", "Send at once (probability 1)", "Keep listening; send the instant it becomes idle", "Fast, but <b>most collisions</b> (everyone waiting jumps in together). Used by <b>Ethernet</b>"],
  ["<b>Non-persistent</b>", "Send at once", "Do not keep listening; wait a <b>random</b> time, then sense again", "Fewer collisions, but the channel is often left idle (lower efficiency, longer delay)"],
  ["<b>p-persistent</b>", "Send with probability p; with probability 1 − p wait for the next slot and repeat", "Wait until idle, then apply the rule", "Balance of the two; used on <b>slotted</b> channels"])
+ h("CSMA/CD (Collision Detection) — classic Ethernet")
+ ol("Sense the channel; when idle, send (1-persistent).",
     "<b>While sending, keep listening.</b> If the signal on the wire differs from what you send, a collision has happened.",
     "On a collision, <b>stop at once</b> and send a short <b>jam signal</b> (32 bits in IEEE 802.3; some books say 48) so every station knows.",
     "Wait a random back-off time (<b>binary exponential back-off</b>) and go back to step 1.",
     "After <b>16</b> failed attempts, give up and report an error.")
+ CSMACD_SVG
+ ul("<b>Minimum frame size</b>: a station must still be transmitting when news of a collision comes back, so <b>T<sub>t</sub> ≥ 2 T<sub>p</sub></b>, i.e. <b>L<sub>min</sub> = 2 × T<sub>p</sub> × B</b>. For 10 Mbps Ethernet the <b>slot time</b> is 512 bit times = <b>51.2 µs</b>, giving the <b>64-byte</b> minimum frame.",
     "<b>Binary exponential back-off</b>: after the n-th collision, pick a random integer K from 0 to 2<sup>m</sup> − 1 where m = min(n, 10), and wait K × slot time (51.2 µs at 10 Mbps).",
     "Efficiency (Stallings and most Indian texts): <b>η = 1 / (1 + 6.44a)</b>, a = T<sub>p</sub> / T<sub>t</sub>. It is high when frames are long compared with the cable delay.",
     "CSMA/CD works only on <b>half-duplex shared</b> links (bus or hub). <b>Full-duplex switched Ethernet has no collisions, so CSMA/CD is switched off.</b>")
+ h("CSMA/CA (Collision Avoidance) — Wi-Fi")
+ p("A radio cannot listen for collisions while it transmits (its own strong signal drowns everything else), and some stations cannot hear each other at all (the hidden terminal problem, see [[n-wlan]]). So wireless LANs try to <b>avoid</b> collisions instead of detecting them.")
+ ol("Sense the channel. When it has been idle for a <b>DIFS</b> (DCF inter-frame space), start a random <b>back-off</b> counter chosen from the <b>contention window</b>.",
     "Count down only while the channel stays idle; <b>freeze</b> the counter when it becomes busy and resume later.",
     "When the counter reaches 0, send the whole frame.",
     "The receiver waits a <b>SIFS</b> (short inter-frame space) and sends an <b>ACK</b>. No ACK → assume a collision, <b>double</b> the contention window and try again.",
     "Optional <b>RTS/CTS</b>: before a long frame, the sender sends a short <b>Request To Send</b>; the receiver replies <b>Clear To Send</b>. Everyone who hears either one stays quiet.",
     "Each frame (and RTS/CTS) carries a <b>duration</b> field. Other stations set their <b>NAV</b> (Network Allocation Vector) timer from it and treat the channel as busy until it runs out — this is <b>virtual carrier sensing</b>.")
+ table(["Inter-frame space", "Length (order)", "Used before"],
  ["<b>SIFS</b> (short)", "Shortest (10 µs in 802.11b, 16 µs in 802.11a)", "ACK, CTS, next fragment — highest priority"],
  ["PIFS (PCF)", "SIFS + 1 slot", "Access point starting a contention-free (polling) period"],
  ["<b>DIFS</b> (DCF)", "SIFS + 2 slots (50 µs in 802.11b, 34 µs in 802.11a)", "Ordinary data frames"],
  ["EIFS (extended)", "Longest", "After a frame received with errors"])
+ table(["", "CSMA/CD", "CSMA/CA"],
  ["Idea", "Detect collisions and recover", "Avoid collisions before they happen"],
  ["Medium", "Wired (half-duplex Ethernet)", "Wireless (802.11 Wi-Fi)"],
  ["Acknowledgement", "None at layer 2", "<b>ACK</b> for every unicast frame"],
  ["Back-off", "After a collision", "Before every transmission (and after a failure)"],
  ["Extra tools", "Jam signal, minimum frame size", "IFS, contention window, RTS/CTS, NAV"])
+ h("Controlled access")
+ table(["Method", "How it works", "Notes"],
  ["<b>Reservation</b>", "Time is split into intervals. A short reservation frame with one mini-slot per station comes first; a station books the next data slot by setting its bit", "No collisions in data slots"],
  ["<b>Polling</b>", "A <b>primary</b> station controls the link. <b>Poll</b>: primary asks each secondary 'anything to send?'. <b>Select</b>: primary tells a secondary 'get ready, data coming'", "Single point of failure (the primary); polling overhead. Used in HDLC NRM, Bluetooth"],
  ["<b>Token passing</b>", "A special frame, the <b>token</b>, circulates. Only the holder may send, for at most the <b>token holding time</b>, then passes it on", "<b>Token Ring (IEEE 802.5</b>, 4/16 Mbps), <b>Token Bus (802.4)</b>, <b>FDDI</b> (100 Mbps dual fibre ring). Needs a monitor to regenerate a lost token. No collisions, guaranteed maximum wait"])
+ h("Channelisation")
+ table(["Method", "Shares the channel by", "Example"],
  ["<b>FDMA</b>", "<b>Frequency</b>: each user gets its own frequency band all the time", "1G analog phones (AMPS), FM radio"],
  ["<b>TDMA</b>", "<b>Time</b>: each user gets its own time slot in turn on the same frequency", "GSM (TDMA on top of FDMA carriers)"],
  ["<b>CDMA</b>", "<b>Code</b>: everyone sends at the same time on the same band, each with a different chip code", "IS-95, 3G (WCDMA, CDMA2000); see [[n-spread]]"],
  ["OFDMA", "Many narrow sub-carriers handed out to different users", "4G LTE, 5G, Wi-Fi 6"])
+ p("Multiplexing of a single sender's streams is covered in [[n-mux]]; cellular generations in [[n-cellular]].")
+ trap("Pure ALOHA maximum = <b>18.4%</b> at <b>G = 0.5</b>; slotted = <b>36.8%</b> at <b>G = 1</b> — the G values are a favourite trap. Vulnerable time: pure ALOHA 2T<sub>fr</sub>, slotted T<sub>fr</sub>, CSMA T<sub>p</sub>. Ethernet uses <b>1-persistent</b> CSMA/CD; Wi-Fi uses CSMA/<b>CA</b> (collision detection is not practical in radio). SIFS is the <b>shortest</b> IFS. Token Ring is IEEE <b>802.5</b>; Token Bus is 802.4.")
+ key("Random access (ALOHA, CSMA, CSMA/CD, CSMA/CA), controlled (reservation, polling, token passing), channelisation (FDMA, TDMA, CDMA). Pure ALOHA S = Ge<sup>−2G</sup>, max 1/(2e) = 18.4% at G = 0.5, vulnerable 2T<sub>fr</sub>; slotted S = Ge<sup>−G</sup>, max 1/e = 36.8% at G = 1, vulnerable T<sub>fr</sub>. CSMA vulnerable time = T<sub>p</sub>; 1-persistent (Ethernet), non-persistent, p-persistent (slotted). CSMA/CD: L<sub>min</sub> = 2 T<sub>p</sub> B, 64 bytes / 51.2 µs slot at 10 Mbps, jam signal, binary exponential back-off K ∈ [0, 2<sup>min(n,10)</sup> − 1], 16 attempts, efficiency 1/(1 + 6.44a), not used in full duplex. CSMA/CA: IFS (SIFS &lt; PIFS &lt; DIFS &lt; EIFS), contention window, ACK, RTS/CTS, NAV = virtual carrier sense. Token Ring 802.5, FDDI 100 Mbps dual ring.", "Most likely to be asked")
)),

S("n-mac-num", "Multiple-Access Numericals: ALOHA and CSMA/CD", (
plain("ALOHA questions give a frame size, a bit rate and an offered load, and ask for throughput. CSMA/CD questions use one rule, <b>L ≥ 2 × T<sub>p</sub> × B</b>, rearranged to find the minimum frame, the maximum distance or the highest bit rate.",
      analogy="CSMA/CD's rule is like shouting across a valley: you must keep shouting at least until an echo could come back, or you will not know whether someone shouted over you.")
+ h("ALOHA numericals")
+ example("200 kbps channel, 200-bit frames, pure ALOHA. T<sub>fr</sub> = 200 / 200,000 = 1 ms. Vulnerable time = 2 × 1 = <b>2 ms</b> (slotted ALOHA: 1 ms). "
          "So a frame survives only if no other station starts sending in a 2 ms window.", "Numerical 1: vulnerable time")
+ example("Same channel (T<sub>fr</sub> = 1 ms, so 1000 frame-times per second). All stations together offer:<br>"
          "(a) 1000 frames/s → G = 1. Pure: S = e<sup>−2</sup> = 0.135 → <b>135 frames/s</b> succeed. Slotted: S = e<sup>−1</sup> = 0.368 → <b>368 frames/s</b>.<br>"
          "(b) 500 frames/s → G = 0.5. Pure: S = 0.5 e<sup>−1</sup> = 0.184 → <b>184 frames/s</b> (the maximum). Slotted: S = 0.5 e<sup>−0.5</sup> = 0.303 → <b>303 frames/s</b>.<br>"
          "(c) 250 frames/s → G = 0.25. Pure: S = 0.25 e<sup>−0.5</sup> = 0.152 → <b>152 frames/s</b>. Slotted: S = 0.25 e<sup>−0.25</sup> = 0.195 → <b>195 frames/s</b>.<br>"
          "Check: successful frames/s = offered frames/s × probability of success: 500 × e<sup>−1</sup> = 184, 250 × e<sup>−0.5</sup> = 152.", "Numerical 2: throughput at different loads (Forouzan's example)")
+ trap("Forouzan's book prints 135, <b>92</b> and <b>38</b> frames for the pure-ALOHA case (and 368, 151, 49 for slotted), by multiplying the offered rate by S. But S already counts successful frames per frame-time, so this multiplies by G twice; it gives the right number only when G = 1. The logical answer is S × (frame-times per second): 135, 184, 152. If an exam copies the book's options, recognise where 92 and 38 come from.", "Exam trap: a known textbook slip")
+ example("Many stations share a <b>56 kbps</b> pure-ALOHA channel; each sends a 1000-bit frame on average every 100 s (10 bps each). Maximum useful rate = 0.184 × 56,000 ≈ <b>10,300 bps</b>. Maximum stations N = 10,300 / 10 ≈ <b>1030</b>. "
          "With slotted ALOHA: 0.368 × 56,000 ≈ 20,600 bps → about 2060 stations.", "Numerical 3: how many stations? (Tanenbaum)")
+ example("Slotted ALOHA, N = 4 stations, each sends in a slot with probability p = 0.25. P(a given station succeeds) = p(1 − p)<sup>N−1</sup> = 0.25 × 0.75<sup>3</sup> = <b>0.105</b>. "
          "P(some station succeeds in a slot) = Np(1 − p)<sup>N−1</sup> = 4 × 0.105 = <b>0.422</b>. This is highest when p = 1/N, and tends to 1/e = 0.368 as N grows.", "Numerical 4: N stations with probability p")
+ example("Measurements on a slotted ALOHA channel show <b>10% of slots idle</b>. Idle fraction = e<sup>−G</sup> = 0.1 → G = ln 10 = <b>2.30</b>. Throughput S = G e<sup>−G</sup> = 2.30 × 0.1 = <b>0.23</b>. Collisions = 1 − 0.10 − 0.23 = <b>67%</b> of slots. G &gt; 1, so the channel is <b>overloaded</b>.", "Numerical 5: load from idle slots (Tanenbaum)")
+ h("CSMA/CD numericals")
+ table(["Find", "Formula"],
  ["Minimum frame size", "L<sub>min</sub> = 2 × T<sub>p</sub> × B = 2 × (d / v) × B"],
  ["Maximum distance", "d<sub>max</sub> = (L / B) × v / 2"],
  ["Maximum bit rate", "B<sub>max</sub> = L × v / (2d)"],
  ["Efficiency", "η = 1 / (1 + 6.44a), a = T<sub>p</sub> / T<sub>t</sub>"])
+ example("Classic 10 Mbps Ethernet: worst-case round trip allowed (slot time) = 51.2 µs. L<sub>min</sub> = 51.2 × 10<sup>−6</sup> × 10 × 10<sup>6</sup> = <b>512 bits = 64 bytes</b>.", "Numerical 6: where 64 bytes comes from")
+ example("CSMA/CD network at <b>1 Gbps</b> over a <b>1 km</b> cable with no repeaters; signal speed 2 × 10<sup>8</sup> m/s. T<sub>p</sub> = 1000 / 2 × 10<sup>8</sup> = 5 µs. "
          "L<sub>min</sub> = 2 × 5 × 10<sup>−6</sup> × 10<sup>9</sup> = <b>10,000 bits</b> (1250 bytes).", "Numerical 7: minimum frame (GATE 2005)")
+ example("100 Mbps, 2 km, v = 2 × 10<sup>8</sup> m/s: T<sub>p</sub> = 10 µs, L<sub>min</sub> = 2 × 10 × 10<sup>−6</sup> × 10<sup>8</sup> = <b>2000 bits = 250 bytes</b>.", "Numerical 8: another minimum frame")
+ example("100 Mbps Ethernet keeps the 512-bit minimum frame. T<sub>t</sub> = 512 / 10<sup>8</sup> = 5.12 µs, so T<sub>p</sub> ≤ 2.56 µs and d<sub>max</sub> = 2.56 × 10<sup>−6</sup> × 2 × 10<sup>8</sup> = <b>512 m</b>. "
          "At 10 Mbps the same calculation gives 5120 m, but the standard allows only <b>2500 m</b> because repeater delays and the jam signal use up part of the budget. "
          "At 1 Gbps a 512-bit frame would allow only 51.2 m, so half-duplex Gigabit Ethernet raised the slot to <b>4096 bits (512 bytes)</b> with <b>carrier extension</b> (409.6 m in theory, about 200 m in the standard). "
          "Rule: <b>if the bit rate goes up 10 times and the frame size stays the same, the maximum distance falls 10 times.</b>", "Numerical 9: maximum distance")
+ example("10 Mbps, cable 2500 m, v = 2 × 10<sup>8</sup> m/s, frames of 1000 bytes. T<sub>p</sub> = 12.5 µs, T<sub>t</sub> = 8000 / 10<sup>7</sup> = 800 µs, a = 12.5 / 800 = 0.0156. "
          "η = 1 / (1 + 6.44 × 0.0156) = 1 / 1.1006 = <b>90.9%</b>. "
          "(Kurose's version 1 / (1 + 5a) gives 92.8%; Tanenbaum's form works out to 1 / (1 + 2e·a) = 1 / (1 + 5.44a) = 92.2%. Use 6.44 unless the question gives another formula.)", "Numerical 10: CSMA/CD efficiency")
+ example("After the <b>3rd</b> collision, K is chosen from 0 to 2<sup>3</sup> − 1 = 7; the longest wait is 7 × 51.2 = <b>358.4 µs</b>. After the 10th and later collisions, K runs 0 to <b>1023</b> (the range stops growing), longest wait 1023 × 51.2 µs ≈ 52.4 ms. After 16 attempts the frame is dropped. "
          "Two stations that collided pick the same K again with probability 1/2 after the first collision, 1/4 after the second, 1/2<sup>n</sup> after the n-th.", "Numerical 11: binary exponential back-off")
+ example("Stations A and B both have frames; they collide. Each picks K from {0, 1}. A gets through first only if K<sub>A</sub> = 0 and K<sub>B</sub> = 1: probability <b>1/4</b>. "
          "Suppose A wins. A's <b>next</b> frame now collides with B's retry. For A it is the 1st collision of this frame (K<sub>A</sub> from {0, 1}); for B it is the 2nd (K<sub>B</sub> from {0, 1, 2, 3}). "
          "A wins if K<sub>A</sub> &lt; K<sub>B</sub>: if K<sub>A</sub> = 0, B must pick 1, 2 or 3 (3 of 4); if K<sub>A</sub> = 1, B must pick 2 or 3 (2 of 4). P = (3 + 2) / 8 = <b>5/8 = 0.625</b>.", "Numerical 12: back-off race (GATE 2004)")
+ h("Token ring numerical")
+ example("A ring of 2 km circumference, 50 stations, each station delays the signal by 1 bit, 10 Mbps, v = 2 × 10<sup>8</sup> m/s. "
          "Propagation around the ring = 2000 / 2 × 10<sup>8</sup> = 10 µs. Station delays = 50 × (1 / 10<sup>7</sup>) = 5 µs. <b>Ring latency = 15 µs = 150 bits</b> 'held' on the ring at once.", "Numerical 13: ring latency")
+ trap("In CSMA/CD use the <b>one-way</b> propagation delay T<sub>p</sub> in L = 2 T<sub>p</sub> B — the 2 is already there. Signal speed is often given as 200,000 km/s = 2 × 10<sup>8</sup> m/s. Answers in bits and bytes differ by 8 — check which one the options use.")
+ key("ALOHA: T<sub>fr</sub> = L/B; G = offered frames per frame-time; pure S = Ge<sup>−2G</sup> (max 0.184 at G = 0.5), slotted S = Ge<sup>−G</sup> (max 0.368 at G = 1); idle slots = e<sup>−G</sup>; N stations: Np(1 − p)<sup>N−1</sup>. 56 kbps pure ALOHA carries at most about 10.3 kbps. CSMA/CD: L<sub>min</sub> = 2T<sub>p</sub>B (10 Mbps → 512 bits; 1 Gbps + 1 km → 10,000 bits); d<sub>max</sub> = vL/(2B) (100 Mbps + 512 bits → 512 m); faster link → shorter distance or longer minimum frame; efficiency 1/(1 + 6.44a); back-off after n collisions K ∈ [0, 2<sup>min(n,10)</sup> − 1] × 51.2 µs; GATE 2004 back-off answer 0.625.", "Most likely to be asked")
)),

S("n-ethernet", "Ethernet (IEEE 802.3): Frame, MAC Address, Generations, IEEE 802 Family", (
plain("<b>Ethernet</b> is the wired LAN technology used almost everywhere. It was invented by <b>Robert Metcalfe</b> and David Boggs at <b>Xerox PARC in 1973</b>; DEC, Intel and Xerox published the 'DIX' or <b>Ethernet II</b> standard in 1980; and IEEE standardised it as <b>IEEE 802.3</b> in 1983. It has grown from 10 Mbps on thick coaxial cable to 400 and 800 Gbps on fibre, while keeping the <b>same frame format</b>.",
      "Old Ethernet was a shared bus or hub using CSMA/CD (see [[n-mac]]). Modern Ethernet is <b>switched and full-duplex</b>: each device has its own cable to a switch port, so there are no collisions at all.",
      analogy="An Ethernet frame is like a standard courier envelope: the 'to' and 'from' boxes are always in the same place, there is a box saying what is inside (IP, ARP …), the contents must be between a minimum and a maximum size, and a seal at the end (the CRC) shows if it was tampered with by noise.")
+ ETH_SVG
+ h("Frame fields")
+ table(["Field", "Size", "Purpose"],
  ["<b>Preamble</b>", "7 bytes", "Alternating 10101010 … to let the receiver lock its clock. Added by the physical layer; not counted in the frame size"],
  ["<b>SFD</b> (start frame delimiter)", "1 byte", "<b>10101011</b> — the final '11' says 'the frame starts now'"],
  ["<b>Destination MAC</b>", "6 bytes", "Next-hop receiver. Placed <b>first</b> so a switch can start deciding the output port early"],
  ["<b>Source MAC</b>", "6 bytes", "Sender (always a unicast address)"],
  ["<b>Type / Length</b>", "2 bytes", "Value ≥ <b>1536 (0x0600)</b> = <b>EtherType</b> (Ethernet II): what protocol is inside. Value ≤ <b>1500</b> = length of data (IEEE 802.3 frame with an LLC header)"],
  ["<b>Data + padding</b>", "46 – 1500 bytes", "The packet. If shorter than 46 bytes, <b>padding</b> is added to reach 46"],
  ["<b>FCS</b>", "4 bytes", "<b>CRC-32</b> over destination address to end of data. Bad FCS → frame silently dropped"])
+ table(["Size fact", "Value"],
  ["Minimum frame (dest. MAC to FCS)", "<b>64 bytes</b> (512 bits)"],
  ["Maximum frame", "<b>1518 bytes</b> (<b>1522</b> with an 802.1Q VLAN tag)"],
  ["Data field (MTU)", "<b>46 to 1500 bytes</b>; Ethernet MTU = 1500"],
  ["Header + trailer", "14 + 4 = <b>18 bytes</b>"],
  ["Preamble + SFD", "8 bytes (on the wire, not part of the frame)"],
  ["Inter-frame gap", "96 bit times = 12 bytes (9.6 µs at 10 Mbps, 0.96 µs at 100 Mbps, 96 ns at 1 Gbps)"],
  ["Jumbo frames", "Up to about 9000 bytes of data (not part of the base standard)"],
  ["Runt / giant", "Runt = shorter than 64 bytes (usually a collision fragment); giant = longer than 1518 bytes"])
+ table(["EtherType", "Protocol inside"],
  ["<b>0x0800</b>", "IPv4"], ["<b>0x0806</b>", "ARP"], ["0x8035", "RARP"], ["<b>0x86DD</b>", "IPv6"],
  ["<b>0x8100</b>", "802.1Q VLAN tag follows"], ["0x88A8", "802.1ad Q-in-Q outer tag"], ["0x8847", "MPLS (unicast)"],
  ["0x8863 / 0x8864", "PPPoE discovery / session"], ["0x888E", "EAPOL (802.1X)"], ["0x88CC", "LLDP"])
+ example("An IP packet of 30 bytes needs a frame. Data must be at least 46 bytes, so <b>46 − 30 = 16 bytes of padding</b> are added. Frame = 6 + 6 + 2 + 46 + 4 = <b>64 bytes</b>. The receiver uses the IP header's own length field to throw the padding away.", "Worked example: padding")
+ example("Maximum frame: 1500 data bytes. On the wire each frame also needs 8 bytes of preamble/SFD and a 12-byte gap: 1500 + 18 + 8 + 12 = 1538 byte-times. Efficiency = 1500 / 1538 = <b>97.5%</b>. "
          "Minimum frame: 46 / (46 + 18 + 8 + 12) = 46 / 84 = <b>54.8%</b>.", "Worked example: Ethernet efficiency")
+ example("Smallest frames at 10 Mbps: each takes 84 bytes = 672 bits on the wire. Frames per second = 10<sup>7</sup> / 672 = <b>14,881</b>. At 100 Mbps: 148,810; at 1 Gbps: 1,488,095 frames/s. A 64-byte frame takes 512 / 10<sup>7</sup> = 51.2 µs to send at 10 Mbps — exactly one slot time.", "Worked example: frame rate")
+ h("MAC address")
+ ul("<b>48 bits</b> = 6 bytes, written as 12 hex digits: <code>00:1A:2B:3C:4D:5E</code>, <code>00-1A-2B-3C-4D-5E</code> or Cisco style <code>001A.2B3C.4D5E</code>. Also called physical, hardware, burned-in or Ethernet address. Total possible: 2<sup>48</sup> ≈ 281 trillion.",
     "First <b>24 bits = OUI</b> (Organisationally Unique Identifier), assigned to the maker by <b>IEEE</b>. Last 24 bits = chosen by the maker for each NIC.",
     "<b>I/G bit</b> = the least significant bit of the <b>first byte</b>: <b>0 = unicast</b> (individual), <b>1 = multicast</b> (group).",
     "<b>U/L bit</b> = the second-lowest bit of the first byte: 0 = globally unique (from the OUI), 1 = locally administered (set by software — phones use random MACs this way for privacy).",
     "<b>Broadcast</b> = all 48 bits 1: <code>FF:FF:FF:FF:FF:FF</code>. IPv4 multicast maps to <code>01:00:5E:…</code>; IPv6 multicast to <code>33:33:…</code>; STP BPDUs go to <code>01:80:C2:00:00:00</code>.",
     "Order on the wire: bytes left to right, but within each byte the <b>least significant bit first</b>. So the I/G bit is the very first address bit sent.",
     "IPv6 can build its interface ID from the MAC (EUI-64) — see [[n-ipv6]]. ARP maps IP addresses to MAC addresses — see [[n-arp]].")
+ example("Look at the <b>first byte</b> only. <code>4A</code>:30:10:21:10:1A → 4A = 0100 101<b>0</b> → last bit 0 → <b>unicast</b> (its U/L bit is 1, so it is locally administered). "
          "<code>47</code>:20:1B:2E:08:EE → 47 = 0100 011<b>1</b> → <b>multicast</b>. <code>FF:FF:FF:FF:FF:FF</code> → <b>broadcast</b>. "
          "Quick rule: first byte <b>even</b> = unicast, <b>odd</b> = multicast.", "Worked example: unicast, multicast or broadcast?")
+ example("<code>47:20:1B:2E:08:EE</code> goes on the wire byte by byte, each byte reversed: 47 = 01000111 → <code>11100010</code>; 20 → <code>00000100</code>; 1B → <code>11011000</code>; 2E → <code>01110100</code>; 08 → <code>00010000</code>; EE → <code>01110111</code>.", "Worked example: bit order on the wire (Forouzan)")
+ h("Ethernet generations")
+ table(["Name", "IEEE", "Year", "Medium and maximum length", "Line coding"],
  ["10Base5 (thick Ethernet)", "802.3", "1983", "Thick coax (RG-8), <b>500 m</b>, bus, vampire taps", "Manchester"],
  ["10Base2 (thin Ethernet)", "802.3a", "1985", "Thin coax (RG-58), <b>185 m</b>, BNC T-connectors", "Manchester"],
  ["<b>10Base-T</b>", "802.3i", "1990", "UTP Cat 3, <b>100 m</b>, star with a hub", "Manchester"],
  ["10Base-F", "802.3j", "1993", "Fibre, 2000 m", "Manchester"],
  ["<b>100Base-TX</b> (Fast Ethernet)", "<b>802.3u</b>", "1995", "UTP Cat 5, 2 pairs, 100 m", "4B/5B + MLT-3"],
  ["100Base-FX", "802.3u", "1995", "Multimode fibre, 2 km (full duplex)", "4B/5B + NRZ-I"],
  ["100Base-T4", "802.3u", "1995", "Cat 3, 4 pairs, 100 m", "8B/6T"],
  ["1000Base-SX / LX / CX (Gigabit)", "<b>802.3z</b>", "1998", "SX: multimode fibre 220–550 m; LX: single-mode 5 km; CX: copper 25 m", "8B/10B"],
  ["<b>1000Base-T</b>", "<b>802.3ab</b>", "1999", "UTP Cat 5e, all 4 pairs, 100 m", "4D-PAM5"],
  ["10GBase-SR / LR / ER", "<b>802.3ae</b>", "2002", "Fibre: SR 300 m (multimode), LR 10 km, ER 40 km; full duplex only", "64B/66B"],
  ["10GBase-T", "802.3an", "2006", "Cat 6a, 100 m (Cat 6: 55 m)", "PAM-16"],
  ["40 and 100 Gigabit", "802.3ba", "2010", "Fibre and short copper", "64B/66B"],
  ["2.5G / 5GBase-T", "802.3bz", "2016", "Cat 5e / Cat 6, 100 m", ""],
  ["25 Gigabit", "802.3by", "2016", "Data-centre server links", ""],
  ["200 and 400 Gigabit", "802.3bs", "2017", "Fibre", "PAM4"],
  ["800 Gigabit", "802.3df", "2024", "Fibre", "PAM4"])
+ p("In names like <b>10Base-T</b>: <b>10</b> = speed in Mbps, <b>Base</b> = baseband signalling, the last part = medium (T twisted pair, F fibre) or segment length in hundreds of metres (5 = 500 m, 2 ≈ 185 m). Cables and connectors are in [[n-media]]; line codes in [[n-encoding]].")
+ h("Full-duplex switched Ethernet and other 802.3 features")
+ ul("Each station has a <b>dedicated link to a switch port</b> and sends and receives at the same time (802.3x, 1997). There are <b>no collisions</b>, so <b>CSMA/CD is not used</b>, and cable length is limited only by the signal, not by the slot time. 10 Gigabit and faster Ethernet is full-duplex only.",
     "<b>Flow control</b>: a busy receiver sends a <b>PAUSE frame</b> (802.3x) asking the sender to stop for a while.",
     "<b>Auto-negotiation</b>: the two ends agree on speed and duplex. A duplex mismatch causes late collisions and poor speed.",
     "<b>Link aggregation</b> (802.3ad, now 802.1AX, LACP) bundles several links into one logical link.",
     "<b>Power over Ethernet</b>: 802.3af (15.4 W), 802.3at PoE+ (30 W), 802.3bt (60 W and 90–100 W) — powers phones, cameras and access points through the data cable.")
+ h("The IEEE 802 family")
+ table(["Standard", "Covers"],
  ["<b>802.1</b>", "Bridging and management: <b>802.1D</b> (MAC bridges, <b>Spanning Tree</b>), 802.1w (RSTP), 802.1s (MSTP), <b>802.1Q</b> (<b>VLAN tagging</b>), 802.1p (priority, now inside 802.1Q), <b>802.1X</b> (port-based network access control / authentication), 802.1AE (MACsec), 802.1ad (Q-in-Q), 802.1AX (link aggregation), 802.1AB (LLDP)"],
  ["<b>802.2</b>", "Logical Link Control (LLC)"],
  ["<b>802.3</b>", "<b>Ethernet</b> (CSMA/CD)"],
  ["802.4", "Token Bus"],
  ["<b>802.5</b>", "<b>Token Ring</b>"],
  ["802.6", "Metropolitan Area Network (DQDB)"],
  ["802.10", "LAN security (SILS)"],
  ["<b>802.11</b>", "<b>Wireless LAN (Wi-Fi)</b>"],
  ["802.12", "100VG-AnyLAN (demand priority)"],
  ["802.14", "Cable modems"],
  ["<b>802.15</b>", "Wireless PAN: <b>802.15.1 Bluetooth</b>, 802.15.3 high-rate WPAN, <b>802.15.4 low-rate WPAN (base of Zigbee</b>, 6LoWPAN), 802.15.6 body area networks, 802.15.7 visible-light communication"],
  ["<b>802.16</b>", "Broadband wireless MAN — <b>WiMAX</b>"],
  ["802.17", "Resilient Packet Ring"],
  ["802.20", "Mobile Broadband Wireless Access"],
  ["802.21", "Media-independent handover"],
  ["802.22", "Wireless Regional Area Network (TV white spaces)"])
+ p("Bluetooth, Zigbee and WiMAX are covered in [[n-short]].")
+ trap("Minimum frame 64 bytes and maximum 1518 bytes <b>exclude</b> the 8-byte preamble/SFD. Minimum <b>data</b> is 46 bytes, not 64. The FCS is CRC-<b>32</b> (4 bytes). Type ≥ 1536 means EtherType, ≤ 1500 means length. Multicast/unicast is decided by the <b>lowest bit of the first byte</b>, not the highest. Fast Ethernet = 802.3<b>u</b>; Gigabit = 802.3<b>z</b> (fibre) and 802.3<b>ab</b> (copper); 10 GbE = 802.3<b>ae</b>.")
+ key("Ethernet: Metcalfe, Xerox PARC 1973; IEEE <b>802.3</b>. Frame: preamble 7 + SFD 1 (10101011) | dest 6 | source 6 | type/length 2 | data <b>46–1500</b> | FCS 4 (CRC-32). Frame <b>64–1518 bytes</b> (1522 with VLAN tag), header + trailer 18, MTU 1500, inter-frame gap 96 bit times. EtherType 0x0800 IPv4, 0x0806 ARP, 0x86DD IPv6, 0x8100 VLAN. MAC address 48 bits, OUI 24 bits from IEEE, I/G bit (first byte odd = multicast), U/L bit, broadcast FF:FF:FF:FF:FF:FF. 10Base5 500 m, 10Base2 185 m, 10Base-T 100 m; 802.3u Fast Ethernet (4B/5B), 802.3z/ab Gigabit, 802.3ae 10G, 802.3ba 40/100G, 802.3bs 400G. Full duplex = no collisions, no CSMA/CD. 802.1Q VLAN, 802.1D STP, 802.1X port authentication, 802.11 Wi-Fi, 802.15.1 Bluetooth, 802.15.4 Zigbee, 802.16 WiMAX, 802.5 Token Ring.", "Most likely to be asked")
)),

S("n-switch", "Bridges and Switches: Learning, Switching Methods, Spanning Tree", (
plain("A <b>bridge</b> joins LAN segments and forwards a frame <b>only</b> towards the segment where the destination lives. A <b>switch</b> is a fast bridge with many ports, built in hardware. Both work at <b>layer 2</b> and read <b>MAC addresses</b>. They build their address table by themselves, just by watching the <b>source</b> address of every frame — no configuration needed (a 'transparent' bridge).",
      "If switches are connected in a loop (for backup), frames can circle for ever. The <b>Spanning Tree Protocol (STP)</b> switches off just enough ports to remove every loop, and switches them back on if a link fails.",
      analogy="A new receptionist does not know who sits where. Each time someone walks in from a corridor, she notes 'Ravi comes from corridor 2'. Later, a letter for Ravi goes only to corridor 2. A letter for someone she has never seen is sent down every corridor. That is MAC learning and flooding.")
+ h("Bridge vs switch")
+ table(["", "Bridge", "Switch"],
  ["Ports", "Few (often 2–4)", "Many (8 to 48+)"],
  ["Forwarding", "Software", "Hardware (ASICs) — much faster"],
  ["Duplex", "Half", "Full duplex per port"],
  ["Collision domains", "One per port", "One per port"],
  ["Broadcast domains", "One", "One (unless VLANs are used: one per VLAN)"],
  ["Extras", "—", "VLANs, QoS, port security, link aggregation, PoE"])
+ h("What a learning switch does with each frame")
+ table(["Step", "Rule"],
  ["<b>Learning</b>", "Read the <b>source</b> MAC; record 'this MAC is on the port the frame came in on' (with a timestamp)"],
  ["<b>Filtering</b>", "If the destination is on the <b>same</b> port the frame came from, drop it"],
  ["<b>Forwarding</b>", "If the destination is in the table on another port, send it <b>only</b> out of that port"],
  ["<b>Flooding</b>", "If the destination is <b>unknown</b>, or is a <b>broadcast</b> (or multicast without snooping), send it out of <b>every port except the one it came in on</b>"],
  ["<b>Ageing</b>", "Entries not refreshed for a while (default <b>300 seconds</b>) are deleted, so moved hosts are re-learned"])
+ p("The MAC address table is also called the <b>CAM table</b> (content-addressable memory) or forwarding table.")
+ example("A 4-port switch starts with an <b>empty</b> table. Hosts: A on port 1, B on port 2, C on port 3, D on port 4.<br>"
          "1. <b>A → D</b>: learn A = port 1. D unknown → <b>flood</b> to ports 2, 3, 4. Table: {A:1}.<br>"
          "2. <b>D → A</b>: learn D = port 4. A is known → forward <b>only to port 1</b>. Table: {A:1, D:4}.<br>"
          "3. <b>B → A</b>: learn B = port 2. Forward to port 1. Table: {A:1, D:4, B:2}.<br>"
          "4. <b>C → broadcast (FF:FF:FF:FF:FF:FF)</b>: learn C = port 3. Broadcast → flood to ports 1, 2, 4. Table: {A:1, D:4, B:2, C:3}.<br>"
          "5. <b>A → B</b>: B is known → forward only to port 2. Nothing new learned (A is already in the table; its timer is refreshed).<br>"
          "Notice: a switch learns from <b>source</b> addresses only, and a broadcast is <b>always</b> flooded even when the table is full.", "Worked example: MAC table step by step")
+ h("Types of bridges")
+ ul("<b>Transparent bridge</b> (IEEE 802.1D): invisible to hosts; learns by itself; uses STP. The normal Ethernet bridge or switch.",
     "<b>Source-routing bridge</b> (Token Ring, 802.5): the <b>sender</b> puts the whole route in the frame; bridges just follow it.",
     "<b>Translational bridge</b>: joins different LAN types (for example Ethernet and Token Ring) by changing frame formats.",
     "<b>Remote bridge</b>: joins distant LANs over a WAN link.")
+ h("Switching methods")
+ table(["Method", "Starts forwarding after reading …", "Error checking", "Latency"],
  ["<b>Store-and-forward</b>", "The <b>whole frame</b>", "Checks the FCS; drops bad frames and runts", "Highest; equals the frame's transmission time; grows with frame size"],
  ["<b>Cut-through</b> (fast-forward)", "Only the <b>destination MAC</b> (first 6 bytes after the preamble)", "None — bad frames are passed on", "Lowest; fixed"],
  ["<b>Fragment-free</b> (modified cut-through)", "The first <b>64 bytes</b>", "Filters collision fragments (runts), since collisions happen within the first 64 bytes", "In between"])
+ example("A 1500-byte frame at 100 Mbps. <b>Store-and-forward</b> waits for all 12,000 bits: 12,000 / 10<sup>8</sup> = <b>120 µs</b> per switch (360 µs through three switches). "
          "<b>Cut-through</b> waits for 6 bytes = 48 bits: <b>0.48 µs</b>. <b>Fragment-free</b> waits for 64 bytes = 512 bits: <b>5.12 µs</b>. (Store-and-forward delay over several hops is worked in [[n-delay]].)", "Worked example: switching latency")
+ h("Why loops are dangerous")
+ ul("<b>Broadcast storm</b>: a broadcast is flooded round the loop for ever (Ethernet has no TTL), multiplying until the network collapses.",
     "<b>MAC table instability</b>: the same source MAC appears on different ports in turn, so the table keeps changing.",
     "<b>Duplicate frames</b>: the destination receives several copies.")
+ h("Spanning Tree Protocol (STP, IEEE 802.1D)")
+ p("Invented by <b>Radia Perlman</b> (DEC, 1985). Switches exchange <b>BPDUs</b> (bridge protocol data units) every 2 seconds and build a loop-free tree:")
+ ol("<b>Elect the root bridge</b>: the switch with the <b>lowest bridge ID</b>. Bridge ID = <b>priority</b> (2 bytes, default <b>32768</b>, set in steps of 4096) + <b>MAC address</b> (6 bytes) = 8 bytes. Equal priority → lowest MAC wins.",
     "<b>Every non-root switch picks one root port</b>: the port with the <b>lowest total path cost</b> to the root. Ties: lowest neighbour bridge ID, then lowest port ID.",
     "<b>Every link (segment) picks one designated port</b>: the port on the switch with the lowest cost to the root. All ports of the root bridge are designated.",
     "Every other port is <b>blocked</b> (it still listens to BPDUs, but forwards no data).")
+ table(["Link speed", "STP path cost (802.1D-1998)"],
  ["10 Mbps", "100"], ["100 Mbps", "19"], ["1 Gbps", "4"], ["10 Gbps", "2"])
+ example("Three switches, all with priority 32768. MACs: S1 = …:0A, S2 = …:05, S3 = …:0F. Lowest MAC → <b>S2 is root</b>. "
          "If the administrator sets S3's priority to 4096, then <b>S3 becomes root</b> (priority is compared before the MAC).", "Worked example: electing the root bridge")
+ example("Triangle: S1 is the root. Links: S1–S2 at 1 Gbps (cost 4), S2–S3 at 1 Gbps (cost 4), S1–S3 at 100 Mbps (cost 19).<br>"
          "S2's root port: direct to S1 costs 4 (via S3 would be 4 + 19 = 23) → <b>port towards S1</b>.<br>"
          "S3's root port: direct to S1 costs 19; via S2 costs 4 + 4 = 8 → <b>port towards S2</b>.<br>"
          "Designated ports: on S1–S2 and S1–S3, the root's ports. On S2–S3, S2 (cost 4) beats S3 (cost 8) → S2's port.<br>"
          "S3's port facing S1 is neither root nor designated → <b>blocked</b>. Data flows S1 – S2 – S3; the slow direct link is kept as a backup.", "Worked example: which port is blocked?")
+ table(["STP port state", "Forwards data?", "Learns MACs?", "Typical time"],
  ["Disabled", "No", "No", "Shut down by the administrator"],
  ["<b>Blocking</b>", "No", "No (receives BPDUs)", "Up to 20 s (max age)"],
  ["<b>Listening</b>", "No", "No", "15 s (forward delay)"],
  ["<b>Learning</b>", "No", "<b>Yes</b>", "15 s (forward delay)"],
  ["<b>Forwarding</b>", "<b>Yes</b>", "Yes", "—"])
+ ul("Timers: hello <b>2 s</b>, max age <b>20 s</b>, forward delay <b>15 s</b>. Classic STP takes <b>30 to 50 seconds</b> to recover from a failure.",
     "<b>RSTP</b> (Rapid STP, <b>802.1w</b>, now part of 802.1D-2004): states reduced to <b>discarding, learning, forwarding</b>; port roles <b>root, designated, alternate</b> (backup path to the root), <b>backup</b> (spare to the same segment); converges in a few seconds or less using a proposal/agreement handshake.",
     "<b>MSTP</b> (802.1s, now in 802.1Q) runs a separate tree for groups of VLANs. Cisco's PVST+ runs one tree per VLAN.",
     "<b>PortFast</b> / edge ports: ports to end hosts skip listening and learning.")
+ h("Layer-3 switch")
+ p("A <b>layer-3 (multilayer) switch</b> is a switch that can also <b>route</b> IP packets between VLANs in hardware, at switching speed. It has many Ethernet ports and switch virtual interfaces (SVIs), but usually fewer WAN features than a router. It is the usual way to do inter-VLAN routing in a campus (see [[n-vlan]]).")
+ trap("A switch learns from the <b>source</b> address and forwards using the <b>destination</b> address. Unknown unicast and broadcast frames are <b>flooded</b>. Root bridge = <b>lowest</b> bridge ID (priority first, then MAC) — not highest. In STP the <b>learning</b> state learns MAC addresses but still does not forward. Store-and-forward is the only method that checks the CRC; cut-through reads just the destination MAC.")
+ key("Bridge/switch = layer 2, reads MAC; transparent bridge (802.1D) learns from source MACs; actions learn, filter, forward, flood (unknown or broadcast), ageing 300 s; CAM table. Switch = multiport bridge in hardware; each port a separate collision domain, one broadcast domain. Switching methods: store-and-forward (whole frame, checks FCS), cut-through (destination MAC only, fastest), fragment-free (first 64 bytes). Loops → broadcast storms → <b>STP (802.1D, Radia Perlman)</b>: root = lowest bridge ID (priority 32768 default + MAC), root port per switch, designated port per segment, others blocked; states blocking → listening → learning → forwarding; hello 2 s, max age 20 s, forward delay 15 s, 30–50 s convergence; costs 100/19/4/2. <b>RSTP 802.1w</b> (discarding/learning/forwarding; alternate and backup roles), MSTP 802.1s. Layer-3 switch routes between VLANs in hardware.", "Most likely to be asked")
)),

S("n-vlan", "VLANs and IEEE 802.1Q Tagging", (
plain("A <b>VLAN</b> (virtual LAN) splits one physical switch — or a group of switches — into several <b>separate logical LANs</b>. Hosts in different VLANs cannot see each other's frames, even when plugged into the same switch. Each VLAN is its own <b>broadcast domain</b> and normally its own IP subnet (see [[n-subnet]]).",
      "To carry several VLANs over one cable between switches, frames are marked with a small <b>tag</b> saying which VLAN they belong to. The standard tag is <b>IEEE 802.1Q</b>.",
      analogy="One office building shared by three companies. They use the same lifts and corridors (the physical switches), but each company has its own intercom system (broadcast domain) and cannot hear the others' announcements. A visitor badge with the company name is the VLAN tag.")
+ h("Why use VLANs")
+ ul("<b>Smaller broadcast domains</b>: broadcasts (ARP, DHCP) stay inside one VLAN, so less traffic reaches every host.",
     "<b>Security</b>: sensitive departments (accounts, HR) are separated; traffic between VLANs must pass a router or firewall where it can be filtered.",
     "<b>Flexibility</b>: group users by department or function, not by which floor or switch they sit on. Moving a user means changing a port's VLAN, not re-cabling.",
     "<b>Cost</b>: fewer physical switches.")
+ table(["VLAN membership type", "Host's VLAN decided by"],
  ["<b>Port-based (static)</b> — most common", "The switch port it is plugged into (set by the administrator)"],
  ["MAC-based (dynamic)", "Its MAC address, looked up in a table or server"],
  ["Protocol-based", "The protocol type of its traffic"],
  ["Voice VLAN", "A separate VLAN for IP phones on the same port as a PC"])
+ h("The 802.1Q tag (4 bytes)")
+ p("The tag is <b>inserted between the source MAC address and the EtherType</b> field. The FCS is recalculated.")
+ table(["Field", "Bits", "Meaning"],
  ["<b>TPID</b> (Tag Protocol Identifier)", "16", "Always <b>0x8100</b> — tells the receiver 'a VLAN tag follows'"],
  ["<b>PCP</b> (Priority Code Point)", "<b>3</b>", "Priority 0–7 for QoS (the old 802.1p)"],
  ["<b>DEI</b> (Drop Eligible Indicator; formerly CFI)", "1", "Frame may be dropped first under congestion"],
  ["<b>VID</b> (VLAN Identifier)", "<b>12</b>", "VLAN number 0–4095. <b>0</b> = priority tag only, <b>4095</b> reserved → <b>1 to 4094 usable</b>"])
+ ul("Tag = 32 bits = <b>4 bytes</b>; the PCP + DEI + VID part (16 bits) is the <b>TCI</b> (Tag Control Information).",
     "Maximum tagged frame = 1518 + 4 = <b>1522 bytes</b>. Minimum frame stays 64 bytes, so the minimum data becomes 42 bytes.",
     "<b>Q-in-Q</b> (802.1ad, outer TPID 0x88A8) stacks two tags so a service provider can carry customers' VLANs.",
     "<b>ISL</b> (Inter-Switch Link) was Cisco's proprietary alternative: it <b>wraps</b> the whole frame in a 26-byte header + 4-byte CRC (30 bytes) instead of inserting a tag. Now obsolete.")
+ example("VLAN 100 with priority 5 and DEI 0. VID = 100 = <code>0000 0110 0100</code> (12 bits). TCI = PCP <code>101</code> | DEI <code>0</code> | VID <code>000001100100</code> = <code>1010 0000 0110 0100</code> = <b>0xA064</b>. On the wire the tag reads <code>81 00 A0 64</code>.", "Worked example: building a tag")
+ example("12-bit VID → 2<sup>12</sup> = 4096 values; minus 0 and 4095 = <b>4094 usable VLANs</b>. Priority field 3 bits → <b>8</b> priority levels. A 1500-byte packet in a tagged frame: 6 + 6 + 4 + 2 + 1500 + 4 = <b>1522 bytes</b>.", "Worked example: the numbers")
+ h("Access ports and trunk ports")
+ table(["", "Access port", "Trunk port"],
  ["Connects to", "An end device (PC, printer, phone)", "Another switch, a router or a server with many VLANs"],
  ["VLANs carried", "<b>One</b>", "<b>Many</b>"],
  ["Frames", "<b>Untagged</b> — the switch adds the tag internally and removes it on the way out", "<b>Tagged</b> with 802.1Q (except the native VLAN)"],
  ["Host awareness", "The host does not know it is in a VLAN", "Both ends must agree on trunking"])
+ ul("<b>Native VLAN</b>: the one VLAN whose frames cross a trunk <b>untagged</b>. On Cisco switches it is VLAN 1 by default. Both ends must use the same native VLAN.",
     "<b>Default VLAN</b>: every port starts in <b>VLAN 1</b>. Good practice is to move user ports and the native VLAN away from VLAN 1, because an attacker can use double tagging to 'hop' into another VLAN through the native VLAN.",
     "Cisco ranges: normal 1–1005 (1002–1005 reserved for old FDDI/Token Ring), extended 1006–4094. Cisco VTP shares VLAN lists between switches; DTP negotiates trunking.")
+ example("PC-A (VLAN 10) on Switch 1 sends to PC-B (VLAN 10) on Switch 2; the switches are joined by a trunk.<br>"
          "PC-A sends an ordinary untagged frame to its access port. Switch 1 knows the port is in VLAN 10 and sends the frame out of the trunk <b>tagged VID 10</b>. Switch 2 reads the tag, looks up PC-B in its VLAN 10 table, <b>removes the tag</b> and delivers an untagged frame to PC-B's access port. "
          "A PC in VLAN 20 on either switch never receives this frame, nor PC-A's broadcasts.", "Worked example: a frame across a trunk")
+ h("Inter-VLAN routing")
+ p("Hosts in different VLANs are in different subnets, so they need a <b>layer-3 device</b> to talk.")
+ table(["Method", "How", "Comment"],
  ["Router with one interface per VLAN", "Each VLAN has its own access-port cable into its own router interface", "Simple but uses many router ports (legacy)"],
  ["<b>Router-on-a-stick</b>", "<b>One trunk</b> to the router; the router has a <b>sub-interface</b> per VLAN (with 802.1Q encapsulation), each the default gateway of its VLAN", "Cheap; the single link can become a bottleneck"],
  ["<b>Layer-3 switch</b>", "A switch virtual interface (SVI) per VLAN; routing done in switch hardware", "Fastest; the usual campus design"])
+ trap("A VLAN is a separate <b>broadcast</b> domain (each switch port is still its own collision domain). The tag is <b>4 bytes</b> with a <b>12-bit</b> VLAN ID (not 16) and a 3-bit priority. TPID = 0x8100. Access ports carry one VLAN untagged; trunk ports carry many VLANs tagged, except the <b>native</b> VLAN, which is untagged. Two VLANs cannot talk without a router or layer-3 switch.")
+ key("VLAN = logical LAN = separate <b>broadcast domain</b> = usually one subnet. IEEE <b>802.1Q</b> tag: <b>4 bytes</b> inserted after the source MAC: TPID 0x8100 (16 bits) + PCP 3 bits (priority, 802.1p) + DEI 1 bit + <b>VID 12 bits</b> (4096 values, 1–4094 usable). Tagged frame max <b>1522</b> bytes. Access port = one VLAN, untagged; trunk port = many VLANs, tagged; native VLAN untagged on a trunk (VLAN 1 by default); default VLAN 1. ISL = Cisco proprietary (30 bytes). Q-in-Q = 802.1ad. Inter-VLAN routing: router-on-a-stick (sub-interfaces on one trunk) or a layer-3 switch (SVIs).", "Most likely to be asked")
)),

S("n-wlan", "Wireless LAN: IEEE 802.11 (Wi-Fi)", (
plain("<b>Wi-Fi</b> is the trade name (from the Wi-Fi Alliance) for wireless LANs built on <b>IEEE 802.11</b>. Stations send frames by radio, usually through an <b>access point (AP)</b> that is wired to the rest of the network. 802.11 defines the physical layer and the MAC sublayer; above that, Wi-Fi carries the same IP packets as Ethernet.",
      "Radio brings problems a cable does not have: stations cannot hear a collision while they are sending, some stations cannot hear each other at all (hidden terminals), signals fade, and anyone nearby can listen. So 802.11 uses <b>CSMA/CA</b> with acknowledgements, an optional RTS/CTS handshake, and encryption (WPA2/WPA3).",
      analogy="A hall where people talk through a moderator (the access point). Before speaking you wait for silence and then a random few seconds; for a long speech you first ask the moderator, who announces 'quiet please, X is speaking for one minute' — so even people at the far end who cannot hear X stay quiet.")
+ h("Architecture")
+ table(["Term", "Meaning"],
  ["<b>Station (STA)</b>", "Any device with a Wi-Fi interface"],
  ["<b>Access point (AP)</b>", "Connects wireless stations to each other and to the wired network (a layer-2 bridge)"],
  ["<b>BSS</b> (Basic Service Set)", "One AP and its stations: the basic building block (<b>infrastructure mode</b>). Identified by the <b>BSSID</b> = the AP's MAC address"],
  ["<b>IBSS</b> (Independent BSS)", "Stations talking directly with <b>no AP</b> — an <b>ad hoc</b> network"],
  ["<b>ESS</b> (Extended Service Set)", "Two or more BSSs joined by a distribution system, appearing as one network (same SSID) — for example campus Wi-Fi"],
  ["<b>DS</b> (Distribution System)", "The backbone joining APs in an ESS, usually wired Ethernet"],
  ["<b>SSID</b>", "The network name, up to <b>32 bytes</b>, sent in beacons (can be hidden, which is not real security)"])
+ ul("Station mobility: <b>no transition</b> (stays in one BSS), <b>BSS transition</b> (moves between APs of one ESS — roaming; 802.11r makes it fast), <b>ESS transition</b> (moves to another ESS; connections break unless Mobile IP is used).",
     "<b>Joining a network</b>: (1) <b>scanning</b> — passive (listen for <b>beacon</b> frames, sent about every 100 time units = 102.4 ms) or active (send a probe request, get a probe response); (2) <b>authentication</b> (open system; WPA3 uses SAE); (3) <b>association</b> (association request/response; the AP gives an association ID); then WPA2/WPA3 key handshake. Roaming uses <b>reassociation</b>.",
     "Power saving: a sleeping station's frames are buffered at the AP; beacons carry a TIM (traffic indication map) saying who has waiting data; the station wakes and sends a PS-Poll.")
+ h("MAC: DCF and PCF")
+ table(["", "DCF (Distributed Coordination Function)", "PCF (Point Coordination Function)"],
  ["Method", "<b>CSMA/CA</b> with random back-off, ACKs, optional RTS/CTS (see [[n-mac]])", "The AP <b>polls</b> stations in turn — contention-free"],
  ["Required?", "<b>Mandatory</b>, used everywhere", "Optional, only in infrastructure mode, rarely implemented"],
  ["Timing", "Waits DIFS", "Waits PIFS (shorter than DIFS, so PCF gets priority)"],
  ["Good for", "Ordinary data", "Time-sensitive traffic"])
+ p("802.11e (2005) added QoS (HCF/EDCA, marketed as WMM): voice and video get shorter waiting times than background traffic. On a noisy channel, 802.11 may also <b>fragment</b> a long frame so that one error costs only a small resend.")
+ h("Hidden and exposed terminals")
+ table(["Problem", "Set-up", "What goes wrong", "Fix"],
  ["<b>Hidden terminal</b>", "A and C are both in range of B, but <b>not of each other</b> (A — B — C)", "A is sending to B. C senses the channel, hears nothing, and also sends to B. The frames <b>collide at B</b>; neither A nor C knows", "<b>RTS/CTS</b>: B's CTS is heard by C, which then stays quiet (NAV)"],
  ["<b>Exposed terminal</b>", "B is sending to A. C is near B but wants to send to D, on the side away from A", "C hears B, thinks the channel is busy and <b>waits for no reason</b> — its frame to D would not have disturbed A", "RTS/CTS helps only partly; wasted capacity remains"])
+ h("802.11 frame")
+ table(["Field", "Bytes", "Notes"],
  ["Frame Control", "2", "Protocol version, <b>type</b> (management / control / data), subtype, <b>To DS</b>, <b>From DS</b>, More Fragments, Retry, Power Management, More Data, Protected Frame, Order"],
  ["Duration / ID", "2", "How long the medium will be busy — other stations set their <b>NAV</b> from it"],
  ["Address 1", "6", "Receiver (next hop on the air)"],
  ["Address 2", "6", "Transmitter (previous hop on the air)"],
  ["Address 3", "6", "Depends on To DS / From DS"],
  ["Sequence Control", "2", "Fragment number + sequence number (to drop duplicates)"],
  ["Address 4", "6", "Only when both To DS and From DS are 1 (wireless distribution / mesh)"],
  ["(QoS / HT control)", "2 / 4", "In 802.11e / 802.11n and later"],
  ["Frame body", "0 – 2312", "Data (with an LLC/SNAP header)"],
  ["FCS", "4", "CRC-32"])
+ table(["To DS", "From DS", "Address 1", "Address 2", "Address 3", "Address 4", "Case"],
  ["0", "0", "Destination", "Source", "BSSID", "—", "Ad hoc (IBSS), or management/control frames"],
  ["0", "1", "Destination", "BSSID (sending AP)", "Source", "—", "AP → station (frame coming <b>from</b> the DS)"],
  ["1", "0", "BSSID (receiving AP)", "Source", "Destination", "—", "Station → AP (frame going <b>to</b> the DS)"],
  ["1", "1", "Receiving AP", "Transmitting AP", "Destination", "Source", "AP → AP over a wireless DS (WDS, mesh)"])
+ example("Station A (in BSS 1) sends to station B (in BSS 2) through AP1 and AP2 joined by wired Ethernet.<br>"
          "<b>A → AP1</b> (To DS = 1, From DS = 0): Address 1 = AP1, Address 2 = A, Address 3 = B.<br>"
          "<b>AP1 → AP2</b>: an ordinary Ethernet frame (source A, destination B) on the wire.<br>"
          "<b>AP2 → B</b> (To DS = 0, From DS = 1): Address 1 = B, Address 2 = AP2, Address 3 = A.<br>"
          "If AP1 and AP2 were linked by radio instead (To DS = From DS = 1): Address 1 = AP2, Address 2 = AP1, Address 3 = B, Address 4 = A.", "Worked example: filling in the four addresses")
+ table(["Frame type", "Examples"],
  ["<b>Management</b>", "Beacon, probe request/response, authentication, deauthentication, association/reassociation request and response, disassociation"],
  ["<b>Control</b>", "<b>RTS, CTS, ACK</b>, PS-Poll, Block ACK"],
  ["<b>Data</b>", "User data (also null frames used for power saving)"])
+ h("802.11 standards")
+ table(["Standard", "Wi-Fi name", "Year", "Band", "Maximum rate", "Key technology"],
  ["802.11", "—", "1997", "2.4 GHz (and infrared)", "1–2 Mbps", "FHSS or DSSS"],
  ["<b>802.11b</b>", "(Wi-Fi 1, unofficial)", "1999", "<b>2.4 GHz</b>", "<b>11 Mbps</b>", "DSSS / CCK"],
  ["<b>802.11a</b>", "(Wi-Fi 2, unofficial)", "1999", "<b>5 GHz</b>", "<b>54 Mbps</b>", "OFDM"],
  ["<b>802.11g</b>", "(Wi-Fi 3, unofficial)", "2003", "2.4 GHz", "54 Mbps", "OFDM"],
  ["<b>802.11n</b>", "<b>Wi-Fi 4</b>", "2009", "2.4 and 5 GHz", "<b>600 Mbps</b>", "<b>MIMO</b> (up to 4 streams), 40 MHz channels"],
  ["<b>802.11ac</b>", "<b>Wi-Fi 5</b>", "2013 (Wave 2: 2016)", "<b>5 GHz only</b>", "about <b>6.9 Gbps</b>", "80/160 MHz, 256-QAM, downlink MU-MIMO"],
  ["<b>802.11ax</b>", "<b>Wi-Fi 6 / 6E</b>", "2019 (Wi-Fi 6E with 6 GHz: 2020–21)", "2.4, 5 (6E adds <b>6 GHz</b>)", "about <b>9.6 Gbps</b>", "<b>OFDMA</b>, uplink + downlink MU-MIMO, 1024-QAM, target wake time"],
  ["<b>802.11be</b>", "<b>Wi-Fi 7</b>", "2024", "2.4, 5 and 6 GHz", "about <b>46 Gbps</b>", "320 MHz channels, 4096-QAM, <b>multi-link operation (MLO)</b>"])
+ table(["Other 802.11 amendment", "Purpose"],
  ["802.11e", "Quality of service (WMM)"], ["<b>802.11i</b>", "Security: <b>WPA2</b>, AES-CCMP (2004)"],
  ["802.11r", "Fast roaming between APs"], ["802.11s", "Mesh networking"],
  ["802.11p", "Vehicle-to-vehicle (WAVE), 5.9 GHz"], ["802.11ad / ay", "WiGig, <b>60 GHz</b>, multi-gigabit, a few metres"],
  ["802.11ah", "Wi-Fi HaLow: below 1 GHz, long range, IoT"], ["802.11af", "TV white spaces"],
  ["802.11k / v", "Radio measurement / network management (help roaming)"], ["802.11bn", "Wi-Fi 8, in development"])
+ ul("The Wi-Fi Alliance introduced the names Wi-Fi 4, 5 and 6 in <b>2018</b>; 'Wi-Fi 1–3' are only informal labels.",
     "<b>2.4 GHz</b>: channels 5 MHz apart but about 20–22 MHz wide, so only <b>channels 1, 6 and 11</b> do not overlap (India and Europe allow 1–13; channel 14 only in Japan). Longer range, more interference (microwave ovens, Bluetooth).",
     "<b>5 GHz</b>: many non-overlapping 20 MHz channels that can be bonded to 40/80/160 MHz; faster, shorter range. <b>6 GHz</b> (Wi-Fi 6E and 7) gives even more clean spectrum.",
     "Wi-Fi security: WEP (RC4, broken) → WPA (TKIP, 2003) → <b>WPA2</b> (AES-CCMP, 802.11i) → <b>WPA3</b> (2018, SAE handshake). Details in [[n-attacks]]; 802.1X enterprise authentication in [[n-tls]].")
+ trap("Wi-Fi uses CSMA/<b>CA</b>, not CSMA/CD. 802.11<b>b</b> = 2.4 GHz 11 Mbps; 802.11<b>a</b> = 5 GHz 54 Mbps (a came out with b, despite the letter); 802.11<b>g</b> = 2.4 GHz 54 Mbps; <b>ac</b> = 5 GHz only. Wi-Fi 4 = n, 5 = ac, 6 = ax, 7 = be. Ad hoc = IBSS (no AP). An 802.11 frame has up to <b>four</b> address fields; the fourth is used only when both To DS and From DS are 1. RTS/CTS solves the <b>hidden</b> terminal problem, not the exposed one.")
+ key("IEEE <b>802.11</b> = Wi-Fi; MAC = <b>CSMA/CA</b> (DCF, mandatory) and PCF (polling, optional); BSS = AP + stations (BSSID = AP MAC), IBSS = ad hoc, ESS = many BSSs joined by a DS, SSID ≤ 32 bytes; joining = scan (beacons / probes) → authenticate → associate. Hidden terminal → collisions at the receiver, fixed by RTS/CTS + NAV; exposed terminal → needless waiting. Frame: frame control, duration, <b>4 address fields</b>, sequence control, body up to 2312 bytes, FCS CRC-32; To DS/From DS decide address meanings. Frame types management (beacon, association), control (RTS, CTS, ACK), data. Standards: b 2.4 GHz 11 Mbps; a 5 GHz 54; g 2.4 GHz 54; n (Wi-Fi 4) MIMO 600 Mbps; ac (Wi-Fi 5) 5 GHz ~6.9 Gbps; ax (Wi-Fi 6/6E) OFDMA ~9.6 Gbps; be (Wi-Fi 7) 320 MHz, MLO ~46 Gbps. Non-overlapping 2.4 GHz channels 1, 6, 11. 802.11i = WPA2.", "Most likely to be asked")
)),

S("n-devices", "Network Devices and Collision / Broadcast Domains", (
plain("Network devices differ in <b>how much of a frame or packet they read</b>. A repeater or hub only regenerates signals (layer 1). A bridge or switch reads MAC addresses (layer 2). A router reads IP addresses (layer 3). Gateways, firewalls and load balancers can look at higher layers. The higher the layer, the more the device can decide — and the more it divides the network.",
      "A <b>collision domain</b> is a part of the network where two frames sent at the same time would collide. A <b>broadcast domain</b> is the set of hosts that receive each other's broadcasts. Layer-1 devices split neither, layer-2 devices split collision domains, layer-3 devices split both.",
      analogy="A hub is a loudspeaker that repeats every word into every room. A switch is a receptionist who carries each letter only to the right room. A router is the post office between two towns: local announcements in one town (broadcasts) never reach the other.")
+ h("Devices master table")
+ table(["Device", "OSI layer", "Reads / works on", "Splits collision domains?", "Splits broadcast domains?", "Remember"],
  ["<b>Repeater</b>", "1 (physical)", "Signals / bits", "No", "No", "Regenerates the signal to extend a cable. 2 ports. <b>5-4-3 rule</b> for 10 Mbps coax Ethernet: at most 5 segments, 4 repeaters, 3 populated segments"],
  ["<b>Hub</b>", "1", "Bits", "<b>No — one collision domain for all ports</b>", "No", "'Multiport repeater'. Sends every frame out of every port; half duplex; shares bandwidth"],
  ["Modem", "1", "Converts digital ↔ analog signals", "—", "—", "MOdulator-DEModulator (see [[n-wireless-media]] for DSL and cable)"],
  ["Media converter / transceiver", "1", "Signals", "No", "No", "For example copper ↔ fibre"],
  ["<b>NIC</b>", "1 and 2", "Frames; holds the <b>MAC address</b>", "—", "—", "Network interface card / adapter in each host"],
  ["<b>Bridge</b>", "2 (data link)", "<b>MAC addresses</b>", "<b>Yes</b> — each port", "No", "Few ports, software; filters by MAC; STP"],
  ["<b>Switch</b>", "2", "MAC addresses", "<b>Yes</b> — each port", "No (yes per <b>VLAN</b>)", "'Multiport bridge'; hardware; full duplex; dedicated bandwidth per port"],
  ["<b>Access point</b>", "2", "MAC addresses (802.11 ↔ 802.3)", "One shared wireless medium per AP/channel", "No", "Bridges wireless stations into the wired LAN"],
  ["<b>Router</b>", "3 (network)", "<b>IP addresses</b>; routing table", "<b>Yes</b> — each interface", "<b>Yes</b> — each interface", "Joins different networks; blocks broadcasts; chooses paths (see [[n-routing]])"],
  ["<b>Layer-3 switch</b>", "2 and 3", "MAC and IP", "Yes — each port", "Yes — each VLAN", "Routes between VLANs at switch speed"],
  ["<b>Brouter</b>", "2 and 3", "Routes routable protocols, bridges the rest", "Yes", "Yes for routed traffic", "Bridge + router in one"],
  ["<b>Gateway</b>", "<b>Up to 7</b> (all layers; usually 4–7)", "Whole messages; <b>converts between different protocols</b>", "Yes", "Yes", "For example an email or VoIP gateway. In everyday speech the 'default gateway' is just the router"],
  ["<b>Firewall</b>", "3–4 (up to 7 for proxy / next-gen)", "IP, ports, connection state, content", "Yes", "Yes", "Filters traffic by rules (see [[n-firewall]])"],
  ["<b>Load balancer</b>", "4 or 7", "Ports / HTTP data", "—", "—", "Spreads requests over several servers"],
  ["Proxy server", "7", "Application requests", "—", "—", "Fetches on behalf of clients; caching, filtering"])
+ h("Rules for counting domains")
+ ul("<b>Hub or repeater</b>: everything connected to it (including the device on the other end of its uplink, if that is a switch or router port) is <b>one</b> collision domain.",
     "<b>Switch or bridge</b>: <b>every port in use</b> is a separate collision domain — including the port that connects to another switch or router.",
     "<b>Router</b>: <b>every interface in use</b> is a separate collision domain <b>and</b> a separate broadcast domain. A link between two routers is its own broadcast domain.",
     "<b>VLANs</b>: each VLAN is a separate broadcast domain.",
     "Shortcut: number of broadcast domains = number of router interfaces in use (with no VLANs). Number of collision domains = number of switch ports in use + number of hub segments, with each link counted once.")
+ note("Strictly, a full-duplex switch port has no collisions at all. Exam questions still count 'one collision domain per switch port'; follow that convention.")
+ example("(a) 24 hosts on one <b>hub</b>: <b>1</b> collision domain, <b>1</b> broadcast domain.<br>"
          "(b) 24 hosts on one <b>switch</b>: <b>24</b> collision domains, <b>1</b> broadcast domain.<br>"
          "(c) The same switch with 20 hosts in <b>3 VLANs</b>: <b>20</b> collision domains, <b>3</b> broadcast domains.<br>"
          "(d) A <b>bridge</b> with 2 ports, each connected to a hub with 5 hosts: <b>2</b> collision domains, <b>1</b> broadcast domain.", "Worked example 1: single devices")
+ example("Router R has two LAN interfaces. Interface 1 → switch S1 with 4 PCs. Interface 2 → hub H1 with 3 PCs.<br>"
          "Collision domains: S1 has 5 ports in use (4 PCs + the link to R) → <b>5</b>. H1 and everything on it, including R's interface 2 → <b>1</b>. Total = <b>6</b>.<br>"
          "Broadcast domains: one per router interface → <b>2</b>.", "Worked example 2: router, switch and hub")
+ example("Switch S1 connects: hub H1 (3 PCs), hub H2 (4 PCs), PC-X directly, and an uplink to router R. R's other interface connects to switch S2 with 2 PCs.<br>"
          "Collision domains: H1's segment 1, H2's segment 1, PC-X's link 1, S1–R link 1, R–S2 link 1, S2's two PC links 2 → <b>7</b>.<br>"
          "Broadcast domains: the S1 side and the S2 side of R → <b>2</b>.", "Worked example 3: hubs behind a switch")
+ example("Router R1 and router R2 are joined by a link. R1's LAN: switch with 3 PCs. R2's LAN: hub with 5 PCs.<br>"
          "Collision domains: R1's switch: 3 PC ports + 1 uplink = 4; the R1–R2 link = 1; R2's hub segment = 1 → <b>6</b>.<br>"
          "Broadcast domains: R1's LAN, the R1–R2 link, R2's LAN → <b>3</b>.", "Worked example 4: two routers")
+ table(["Device", "Collision domains", "Broadcast domains"],
  ["Hub / repeater", "1 (for all ports)", "1"],
  ["Bridge / switch", "1 per port", "1 (or 1 per VLAN)"],
  ["Router", "1 per interface", "1 per interface"])
+ trap("A hub is layer 1 and divides <b>nothing</b>. A switch divides collision domains but <b>not</b> broadcast domains (unless VLANs are used). A router divides <b>both</b>. Do not forget the switch-to-router link and the router-to-router link when counting. Modem = layer 1; gateway = can work at all layers and converts between protocol suites; brouter = layers 2 and 3.")
+ key("Layer 1: repeater, hub (multiport repeater), modem, transceiver — no domain splitting; 5-4-3 rule. Layer 2: NIC (MAC address), bridge, switch (multiport bridge), access point — each switch/bridge port = separate collision domain, one broadcast domain (one per VLAN). Layer 3: router, layer-3 switch — each interface = separate collision <b>and</b> broadcast domain; routers block broadcasts. Brouter = layers 2 + 3. Gateway = all layers / protocol converter. Firewall 3–7, load balancer 4/7, proxy 7. Counting: hub = 1 collision domain; switch = ports in use; router = interfaces in use for broadcast domains; 24-port switch with 3 VLANs → 24 collision, 3 broadcast domains.", "Most likely to be asked")
)),

]
