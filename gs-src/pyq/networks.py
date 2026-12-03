"""Computer Networks PYQs (ISRO, UGC NET, GATE, IBPS SO IT memory-based) with step-by-step solutions.

Answers follow the official keys (ISRO / GATE / UGC NET) or the published key of the memory-based paper (IBPS SO).
Every number was re-checked with a small Python script.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 2 — Computer Networks"
NAV = "Computer Networks"

CN = "cn-competitive.html"


def rv(*links):
    """Revise box: rv(('n-osi', 'OSI model'), ...)"""
    return note("Revise: " + ", ".join(f'<a href="{CN}#{i}">{t}</a>' for i, t in links))


SECTIONS = [
    # ------------------------------------------------------------------ 1
    S("p-cn-layers", "Layers, Devices and the Physical Layer",
      plain("These PYQs test which layer does what (and which protocol sits on which layer), what a switch or "
            "router splits, and the basic delay sums: transmission time = size / bandwidth, propagation time = "
            "distance / speed.")
      + q("GATE CS 2013",
          "Assume that source S and destination D are connected through two intermediate routers labeled R. "
          "Determine how many times each packet has to visit the network layer and the data link layer during a "
          "transmission from S to D.",
          ["Network layer – 4 times and Data link layer – 4 times",
           "Network layer – 4 times and Data link layer – 3 times",
           "Network layer – 4 times and Data link layer – 6 times",
           "Network layer – 2 times and Data link layer – 6 times"],
          "(c) Network layer – 4 times and Data link layer – 6 times",
          p("Path: S → R → R → D. Count each box on its own.")
          + ul("<b>S</b>: the packet goes down once. Network layer 1, data link layer 1.",
               "<b>Each router</b>: the frame comes in (data link layer), goes up to the network layer to choose the "
               "next hop, then a new frame goes out (data link layer again). Network layer 1, data link layer 2.",
               "<b>D</b>: the packet goes up once. Network layer 1, data link layer 1.")
          + p("Network layer = 1 + 1 + 1 + 1 = <b>4</b>. Data link layer = 1 + 2 + 2 + 1 = <b>6</b>.")
          + p("The trap is option (a): it forgets that a router uses the data link layer twice, once on the "
              "incoming link and once on the outgoing link.")
          + p("ISRO Dec 2017 asked the one-router version of this question: the same counting gives network "
              "layer 3 times, data link layer 4 times.")
          + rv(("n-encap", "encapsulation and PDUs"), ("n-devices", "devices by layer")), level="i")
      + q("GATE CS 2025 (Set 2)",
          "A machine receives an IPv4 datagram. The protocol field of the IPv4 header has the protocol number of a "
          "protocol X. Which ONE of the following is NOT a possible candidate for X?",
          ["Internet Control Message Protocol (ICMP)", "Internet Group Management Protocol (IGMP)",
           "Open Shortest Path First (OSPF)", "Routing Information Protocol (RIP)"],
          "(d) Routing Information Protocol (RIP)",
          p("The protocol field names the protocol whose message sits <i>directly</i> inside the IP datagram.")
          + ul("ICMP is carried directly in IP (protocol number 1).",
               "IGMP is carried directly in IP (protocol number 2).",
               "OSPF is carried directly in IP (protocol number 89).",
               "RIP is carried inside UDP (port 520). The IP protocol field then says UDP (17), never RIP.")
          + p("So RIP can never appear in the IP protocol field.")
          + key("Where routing protocols ride: RIP → UDP 520; OSPF → straight in IP, protocol 89; BGP → TCP 179.")
          + rv(("n-ipheader", "IPv4 header fields"), ("n-tcpip", "protocol-to-layer table")), level="i")
      + q("IBPS SO IT 2022 Mains (memory-based)",
          "Which of the following PDU units corresponds to the Transport and Network Layers in the OSI model?",
          ["Packet (Transport Layer), Datagram (Network Layer)", "Segment (Transport Layer), Packet (Network Layer)",
           "Datagram (Transport Layer), Frame (Network Layer)", "Packet (Transport Layer), Frame (Network Layer)",
           "None of the above"],
          "(b) Segment (Transport Layer), Packet (Network Layer)",
          p("Each layer gives its unit of data (PDU) a name. From top to bottom: application → message (data), "
            "transport → <b>segment</b> (TCP; a UDP unit is often called a user datagram), network → "
            "<b>packet</b> (also called an IP datagram), data link → frame, physical → bits.")
          + p("Option (b) matches. A frame is the data link unit, so (c) and (d) are wrong.")
          + rv(("n-encap", "PDU names")), level="b")
      + q("ISRO 2013",
          "Ethernet layer-2 switch is a network element type which gives",
          ["different collision domain and same broadcast domain", "different collision domain and different broadcast domain",
           "same collision domain and same broadcast domain", "same collision domain and different broadcast domain"],
          "(a) different collision domain and same broadcast domain",
          p("A switch gives every port its own link, so frames on two ports never collide: each port is a separate "
            "<b>collision domain</b>.")
          + p("But a switch floods a broadcast frame (destination FF:FF:FF:FF:FF:FF) out of every port, so all "
              "ports stay in <b>one broadcast domain</b>. Only a router (or a VLAN) splits broadcast domains.")
          + table(["Device", "Collision domains", "Broadcast domains"],
                  ["Hub / repeater", "one for all ports", "one"],
                  ["Switch / bridge", "one per port", "one"],
                  ["Router", "one per port", "one per port"])
          + rv(("n-devices", "devices and domains")), level="b")
      + q("ISRO 2020",
          "To send same bit sequence, NRZ encoding require",
          ["Same clock frequency as Manchester encoding", "Half the clock frequency as Manchester encoding",
           "Twice the clock frequency as Manchester encoding",
           "A clock frequency which depend on number of zeros and ones in the bit sequence"],
          "(b) Half the clock frequency as Manchester encoding",
          p("NRZ holds one level for the whole bit time: at most one signal change per bit.")
          + p("Manchester puts a transition in the <b>middle of every bit</b> (each bit is two half-bit levels), so "
              "it needs up to two signal changes per bit. Its baud rate is twice the bit rate.")
          + p("So for the same bits, NRZ needs half the clock (signal) rate of Manchester. In return, Manchester "
              "carries its own clock in the mid-bit transitions.")
          + rv(("n-encoding", "line coding"), ("n-signals", "bit rate and baud rate")), level="b")
      + q("UGC NET CS Dec 2014 (Paper II)",
          "An analog signal has a bit rate of 6000 bps and a baud rate of 2000 baud. How many data elements are "
          "carried by each signal element?",
          ["0.336 bits/baud", "3 bits/baud", "120,00,000 bits/baud", "None of the above"],
          "(b) 3 bits/baud",
          p("Bit rate = baud rate × bits per signal element.")
          + p("Bits per signal element = 6000 / 2000 = <b>3</b>. (So the signal must have 2<sup>3</sup> = 8 "
              "different levels or states.)")
          + rv(("n-signals", "bit rate and baud rate"), ("n-capacity", "Nyquist and Shannon")), level="b")
      + q("ISRO 2014",
          "Consider a 50 kbps satellite channel with a 500 milliseconds round trip propagation delay. If the sender "
          "wants to transmit 1000 bit frames, how much time will it take for the receiver to receive the frame?",
          ["250 milliseconds", "20 milliseconds", "520 milliseconds", "270 milliseconds"],
          "(d) 270 milliseconds",
          p("Time for the receiver to get the whole frame = transmission time + one-way propagation time.")
          + p("Transmission time = 1000 bits / 50,000 bps = 0.02 s = <b>20 ms</b>.")
          + p("One-way propagation = half the round trip = 500 / 2 = <b>250 ms</b>.")
          + p("Total = 20 + 250 = <b>270 ms</b>.")
          + p("The trap is (c) 520 ms: it adds the full round-trip delay, but the receiver only needs the one-way "
              "trip.")
          + rv(("n-perf", "latency and RTT"), ("n-delay", "delay numericals")), level="i")
      + q("GATE CS 2015 (Set 3)",
          "Two hosts are connected via a packet switch with 10<sup>7</sup> bits per second links. Each link has a "
          "propagation delay of 20 micro-seconds. The switch begins forwarding a packet 35 microseconds after it "
          "receives the same. If 10000 bits of data are to be transmitted between the two hosts using a packet size "
          "of 5000 bits, the time elapsed between the transmission of the first bit of data and the reception of the "
          "last bit of the data in microseconds is ______.",
          None, "1575",
          p("Two packets of 5000 bits. Transmission time per packet per link = 5000 / 10<sup>7</sup> s = "
            "<b>500 µs</b>. Propagation = 20 µs per link. Switch delay = 35 µs after a packet has fully arrived.")
          + table(["Event", "Packet 1 (µs)", "Packet 2 (µs)"],
                  ["Source sends", "0 – 500", "500 – 1000"],
                  ["Last bit reaches switch", "500 + 20 = 520", "1000 + 20 = 1020"],
                  ["Switch starts forwarding", "520 + 35 = 555", "1020 + 35 = 1055"],
                  ["Switch sends", "555 – 1055", "1055 – 1555"],
                  ["Last bit reaches destination", "1075", "1555 + 20 = <b>1575</b>"])
          + p("Packet 2 can start at 1055 exactly when the outgoing link becomes free, so there is no waiting. "
              "The answer is <b>1575 µs</b>.")
          + p("Shortcut (pipelining): time = (number of packets + number of hops − 1) × T<sub>t</sub> + hops × "
              "T<sub>p</sub> + switch delay = 3 × 500 + 2 × 20 + 35 = 1575.")
          + rv(("n-delay", "store-and-forward delay")), level="a")
      + key("Count layers box by box (a router uses the data link layer twice). Delay = transmission (size / "
            "bandwidth) + propagation (distance / speed); use one-way delay for 'time to receive'. "
            "Bits per baud = bit rate / baud rate.", "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-cn-errors", "Error Detection and Correction: CRC and Hamming",
      plain("CRC questions are mod-2 long division: append r zeros (r = degree of the generator), divide, and "
            "append the remainder. Hamming questions ask for check bits (2<sup>r</sup> ≥ m + r + 1) or for the "
            "minimum distance d: it detects d − 1 errors and corrects ⌊(d − 1)/2⌋.")
      + q("ISRO 2013",
          "If the frame to be transmitted is 1101011011 and the CRC polynomial to be used for generating checksum "
          "is x<sup>4</sup> + x + 1, then what is the transmitted frame?",
          ["11010110111011", "11010110111101", "11010110111110", "11010110111001"],
          "(c) 11010110111110",
          p("Generator x<sup>4</sup> + x + 1 = <b>10011</b> (degree 4, so append 4 zeros).")
          + p("Dividend = 1101011011 <b>0000</b>. Divide by 10011 using XOR, starting each step at the leftmost 1:")
          + code("11010110110000\n"
                 "10011             step 1 -> 01001110110000\n"
                 " 10011            step 2 -> 00000010110000\n"
                 "      10011       step 3 -> 00000000101000\n"
                 "        10011     step 4 -> 00000000001110")
          + p("Remainder (last 4 bits) = <b>1110</b>. Transmitted frame = message + remainder = "
              "1101011011<b>1110</b>.")
          + p("Quick check: every option starts with the same 10 message bits, so only the last 4 bits decide. "
              "This is the standard example in Tanenbaum.")
          + rv(("n-crc", "CRC")), level="i")
      + q("ISRO 2011",
          "The Hamming distance between the octets of 0xAA and 0x55 is",
          ["7", "5", "8", "6"],
          "(c) 8",
          p("0xAA = 1010 1010 and 0x55 = 0101 0101.")
          + p("Hamming distance = number of positions that differ = number of 1s in the XOR. "
              "1010 1010 XOR 0101 0101 = 1111 1111, which has <b>8</b> ones.")
          + rv(("n-errors", "Hamming distance")), level="b")
      + q("ISRO 2013",
          "How many check bits are required for 16 bit data word to detect 2 bit errors and single bit correction "
          "using hamming code?",
          ["5", "6", "7", "8"],
          "(b) 6",
          p("For single-error correction with m data bits, the number of check bits r must satisfy "
            "2<sup>r</sup> ≥ m + r + 1.")
          + p("m = 16: r = 4 gives 16 ≥ 21, false. r = 5 gives 32 ≥ 22, true. So <b>5</b> bits correct one error.")
          + p("To also <b>detect 2-bit errors</b> (SEC-DED), add one overall parity bit: 5 + 1 = <b>6</b>.")
          + p("The trap is (a) 5: that is enough for single-error correction only.")
          + rv(("n-hamming", "Hamming code")), level="i")
      + q("GATE CS 2017 (Set 2)",
          "Consider a binary code that consists of only four valid codewords as given below: "
          "00000, 01011, 10101, 11110. Let the minimum Hamming distance of the code be p and the maximum number of "
          "erroneous bits that can be corrected by the code be q. Then the values of p and q are",
          ["p = 3 and q = 1", "p = 3 and q = 2", "p = 4 and q = 1", "p = 4 and q = 2"],
          "(a) p = 3 and q = 1",
          p("Compare every pair (count the 1s in the XOR):")
          + table(["Pair", "XOR", "Distance"],
                  ["00000, 01011", "01011", "3"], ["00000, 10101", "10101", "3"], ["00000, 11110", "11110", "4"],
                  ["01011, 10101", "11110", "4"], ["01011, 11110", "10101", "3"], ["10101, 11110", "01011", "3"])
          + p("Minimum distance p = <b>3</b>. A code with minimum distance d corrects ⌊(d − 1)/2⌋ errors: "
              "q = ⌊2/2⌋ = <b>1</b>.")
          + rv(("n-errors", "detect d − 1, correct ⌊(d − 1)/2⌋")), level="i")
      + key("CRC: append (degree) zeros, XOR-divide, append the remainder. Check bits: smallest r with "
            "2<sup>r</sup> ≥ m + r + 1, plus 1 for double-error detection. Minimum distance d: detects d − 1, "
            "corrects ⌊(d − 1)/2⌋.", "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-cn-flow", "Flow Control, Sliding Window and Medium Access",
      plain("One ratio drives these numericals: a = T<sub>p</sub> / T<sub>t</sub>. Stop-and-wait efficiency is "
            "1 / (1 + 2a); a window of 1 + 2a frames keeps the link full; sequence bits come from the window "
            "(GBN: 2<sup>k</sup> − 1 ≥ W, SR: 2<sup>k</sup> ≥ 2W). For CSMA/CD the minimum frame time is twice "
            "the propagation time.")
      + q("ISRO 2013",
          "What will be the efficiency of a Stop and Wait protocol, if the transmission time for a frame is 20ns "
          "and the propagation time is 30ns?",
          ["20%", "25%", "40%", "66%"],
          "(b) 25%",
          p("In stop-and-wait the sender sends one frame (T<sub>t</sub>) and then waits a full round trip "
            "(2T<sub>p</sub>) for the ACK.")
          + p("Efficiency = T<sub>t</sub> / (T<sub>t</sub> + 2T<sub>p</sub>) = 20 / (20 + 60) = 20 / 80 = "
              "<b>25%</b>.")
          + p("The trap is (c) 40%: it uses only one propagation time, 20 / (20 + 30).")
          + rv(("n-flow-num", "utilisation formulas")), level="b")
      + q("ISRO Dec 2017",
          "Station A uses 32 byte packets to transmit messages to Station B using a sliding window protocol. The "
          "round trip time delay between A and B is 40 ms and the bottleneck bandwidth on the path A and B is "
          "64 kbps. What is the optimal window size that A should use?",
          ["5", "10", "40", "80"],
          "(b) 10",
          p("The best window fills the pipe for one round trip: window = bandwidth × RTT.")
          + p("Bandwidth × RTT = 64,000 bits/s × 0.040 s = 2560 bits = 320 bytes.")
          + p("Packets = 320 / 32 = <b>10</b>.")
          + p("The same question appeared in UGC NET Jan 2017 (Paper III), and GATE CS 2006 asked it with 80 ms "
              "and 128 kbps (answer 40).")
          + rv(("n-perf", "bandwidth–delay product"), ("n-flow-num", "window size")), level="i")
      + q("ISRO 2016 (repeat of GATE CS 2009)",
          "Frames of 1000 bits are sent over a 10<sup>6</sup> bps duplex link between two hosts. The propagation "
          "time is 25 ms. Frames are to be transmitted into this link to maximally pack them in transit (within the "
          "link). What is the minimum number of bits (i) that will be required to represent the sequence numbers "
          "distinctly? Assume that no time gap needs to be given between transmission of two frames.",
          ["i = 2", "i = 3", "i = 4", "i = 5"],
          "(d) i = 5",
          p("Transmission time of one frame = 1000 / 10<sup>6</sup> s = 1 ms.")
          + p("The link holds 25 ms of signal, so at one moment it can carry 25 ms / 1 ms = <b>25 frames</b> in "
              "transit.")
          + p("25 different frames need 25 different numbers: smallest i with 2<sup>i</sup> ≥ 25 is i = 5 "
              "(2<sup>5</sup> = 32).")
          + p("Note: the question asks only for frames <i>within the link</i> (one way). If you count a full round "
              "trip (window 1 + 2a = 51) you would get 6 bits, which is not an option. The official key is (d).")
          + rv(("n-flow-num", "sequence-number bits")), level="i")
      + q("GATE CS 2016 (Set 2)",
          "Consider a 128 × 10<sup>3</sup> bits/second satellite communication link with one way propagation delay "
          "of 150 milliseconds. Selective retransmission (repeat) protocol is used on this link to send data with a "
          "frame size of 1 kilobyte. Neglect the transmission time of acknowledgement. The minimum number of bits "
          "required for the sequence number field to achieve 100% utilization is ______.",
          None, "4",
          p("Frame = 1 KB = 8192 bits. T<sub>t</sub> = 8192 / 128,000 s = 64 ms. T<sub>p</sub> = 150 ms.")
          + p("For 100% utilization the sender must keep sending until the first ACK comes back, after "
              "T<sub>t</sub> + 2T<sub>p</sub> = 64 + 300 = 364 ms.")
          + p("Window W = 364 / 64 = 5.69, so <b>6 frames</b>.")
          + p("In selective repeat the window can be at most half the sequence space: 2<sup>k</sup> ≥ 2W = 12, "
              "so k = <b>4</b> bits. (Taking 1 KB = 8000 bits gives W = 5.8, still 6 frames and 4 bits.)")
          + p("Trap: with Go-Back-N the rule is 2<sup>k</sup> − 1 ≥ W, which would give 3 bits.")
          + rv(("n-flow-num", "SR vs GBN sequence bits")), level="a")
      + q("UGC NET CS July 2016 (Paper III)",
          "A pure ALOHA Network transmits 200 bit frames using a shared channel with 200 Kbps bandwidth. If the "
          "system (all stations put together) produces 500 frames per second, then the throughput of the system "
          "is ______.",
          ["0.384", "0.184", "0.286", "0.586"],
          "(b) 0.184",
          p("Frame time = 200 bits / 200,000 bps = 1 ms.")
          + p("Offered load G = frames per frame time = 500 frames/s × 0.001 s = <b>0.5</b>.")
          + p("Pure ALOHA throughput S = G e<sup>−2G</sup> = 0.5 × e<sup>−1</sup> = 0.5 × 0.368 = <b>0.184</b>, "
              "about 92 successful frames per second.")
          + p("G = 0.5 is also the load at which pure ALOHA reaches its maximum of 18.4%. Slotted ALOHA uses "
              "S = G e<sup>−G</sup> (maximum 36.8% at G = 1).")
          + rv(("n-mac-num", "ALOHA numericals")), level="i")
      + q("GATE CS 2015 (Set 3)",
          "Consider a CSMA/CD network that transmits data at a rate of 100 Mbps (10<sup>8</sup> bits per second) "
          "over a 1 km (kilometer) cable with no repeaters. If the minimum frame size required for this network is "
          "1250 bytes, what is the signal speed (km/sec) in the cable?",
          ["8000", "10000", "16000", "20000"],
          "(d) 20000",
          p("In CSMA/CD the sender must still be sending when news of a collision comes back from the far end, so "
            "minimum frame time = 2 × propagation time.")
          + p("Frame time = 1250 × 8 bits / 10<sup>8</sup> bps = 10<sup>4</sup> / 10<sup>8</sup> s = 10<sup>−4</sup> s.")
          + p("Propagation time = 10<sup>−4</sup> / 2 = 5 × 10<sup>−5</sup> s.")
          + p("Speed = distance / time = 1 km / (5 × 10<sup>−5</sup> s) = <b>20,000 km/s</b>.")
          + p("The trap is (b) 10000: it forgets the factor 2 (round trip).")
          + rv(("n-mac-num", "CSMA/CD minimum frame")), level="i")
      + q("ISRO 2016",
          "In a token ring network, the transmission speed is 10<sup>7</sup> bps and the propagation speed is "
          "200 m/µs. Then 1 bit delay in this network is equivalent to",
          ["500 m of cable", "200 m of cable", "20 m of cable", "50 m of cable"],
          "(c) 20 m of cable",
          p("Time for one bit = 1 / 10<sup>7</sup> s = 0.1 µs.")
          + p("In 0.1 µs the signal travels 200 m/µs × 0.1 µs = <b>20 m</b>. So a 1-bit delay equals 20 m of "
              "cable. (Also asked in GATE CS 2007.)")
          + rv(("n-mac", "token passing")), level="b")
      + key("a = T<sub>p</sub>/T<sub>t</sub>; stop-and-wait efficiency 1/(1 + 2a); optimal window = bandwidth × "
            "RTT / frame size; GBN 2<sup>k</sup> − 1 ≥ W, SR 2<sup>k</sup> ≥ 2W; pure ALOHA S = G e<sup>−2G</sup>; "
            "CSMA/CD: frame time ≥ 2 × propagation.", "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-cn-ip", "IP Addressing, Subnetting, CIDR, Fragmentation and IPv6",
      plain("The most repeated topic. Know the class ranges, how many bits a mask leaves for hosts "
            "(2<sup>h</sup> − 2 usable), how CIDR blocks must start at a multiple of their size, longest prefix "
            "match, and fragmentation (data per fragment a multiple of 8; offset counts 8-byte units).")
      + q("ISRO Dec 2017 (also GATE CS 2012)",
          "In the IPv4 addressing format, the number of networks allowed under Class C addresses is",
          ["2<sup>20</sup>", "2<sup>24</sup>", "2<sup>14</sup>", "2<sup>21</sup>"],
          "(d) 2<sup>21</sup>",
          p("A Class C address starts with the bits <b>110</b> and has a 24-bit network part.")
          + p("3 of those 24 bits are fixed, so 24 − 3 = 21 bits are free: 2<sup>21</sup> networks.")
          + table(["Class", "Leading bits", "Network bits free", "Networks"],
                  ["A", "0", "8 − 1 = 7", "2<sup>7</sup>"], ["B", "10", "16 − 2 = 14", "2<sup>14</sup>"],
                  ["C", "110", "24 − 3 = 21", "2<sup>21</sup>"])
          + p("The trap is (c) 2<sup>14</sup>, which is the Class B count.")
          + rv(("n-ipv4", "classes")), level="b")
      + q("GATE CS 2012",
          "An Internet Service Provider (ISP) has the following chunk of CIDR-based IP addresses available with "
          "it: 245.248.128.0/20. The ISP wants to give half of this chunk of addresses to Organization A, and a "
          "quarter to Organization B, while retaining the remaining with itself. Which of the following is a valid "
          "allocation of addresses to A and B?",
          ["245.248.136.0/21 and 245.248.128.0/22", "245.248.128.0/21 and 245.248.128.0/22",
           "245.248.132.0/22 and 245.248.132.0/21", "245.248.136.0/24 and 245.248.132.0/21"],
          "(a) 245.248.136.0/21 and 245.248.128.0/22",
          p("/20 leaves 12 host bits: 4096 addresses, from 245.248.128.0 to 245.248.143.255 (third octet 128–143).")
          + p("Half = 2048 addresses = a <b>/21</b>. A /21 block must start at a third octet that is a multiple of 8: "
              "128 or 136.")
          + p("Quarter = 1024 addresses = a <b>/22</b>, starting at a multiple of 4: 128, 132, 136 or 140.")
          + ul("(a) A = 136.0/21 (136–143), B = 128.0/22 (128–131). No overlap; ISP keeps 132.0/22. <b>Valid.</b>",
               "(b) 128.0/21 and 128.0/22 overlap.",
               "(c) A gets only a /22 (a quarter), and 132 is not a multiple of 8, so 132.0/21 is not a valid block.",
               "(d) A /24 is only 256 addresses, not half.")
          + p("This question was repeated in ISRO Dec 2017.")
          + rv(("n-cidr", "CIDR blocks")), level="i")
      + q("GATE CS 2015 (Set 3)",
          "In the network 200.10.11.144/27, the fourth octet (in decimal) of the last IP address of the network "
          "which can be assigned to a host is ______.",
          None, "158",
          p("/27 leaves 32 − 27 = 5 host bits, so each block has 2<sup>5</sup> = 32 addresses. Blocks in the last "
            "octet start at 0, 32, 64, 96, 128, 160, …")
          + p("144 lies in the block 128–159. So the network is 200.10.11.128/27.")
          + p("159 (all host bits 1) is the broadcast address. The last address a host can use is "
              "<b>158</b>.")
          + p("Trap: 200.10.11.144 is not the network address here; always find the block first.")
          + rv(("n-subnet", "network and broadcast address")), level="i")
      + q("GATE CS 2014 (Set 3)",
          "An IP router implementing Classless Inter-domain Routing (CIDR) receives a packet with address "
          "131.23.151.76. The router's routing table has the following entries:"
          "<pre>Prefix          Output Interface Identifier\n131.16.0.0/12   3\n131.28.0.0/14   5\n"
          "131.19.0.0/16   2\n131.22.0.0/15   1</pre>"
          "The identifier of the output interface on which this packet will be forwarded is ______.",
          None, "1",
          p("All prefixes are longer than 8 bits, so compare the second octet. 23 = 0001 0111.")
          + table(["Prefix", "Bits of 2nd octet checked", "Prefix bits", "Address bits", "Match?"],
                  ["131.16.0.0/12", "first 4", "0001", "0001", "yes"],
                  ["131.28.0.0/14", "first 6", "000111", "000101", "no"],
                  ["131.19.0.0/16", "all 8", "00010011", "00010111", "no"],
                  ["131.22.0.0/15", "first 7", "0001011", "0001011", "yes"])
          + p("Two entries match: /12 (interface 3) and /15 (interface 1). The router uses the <b>longest prefix "
              "match</b>, /15, so the packet leaves on interface <b>1</b>.")
          + p("UGC NET June 2015 (Paper II) reused this question.")
          + rv(("n-cidr", "longest prefix match")), level="i")
      + q("ISRO 2016 (repeat of GATE CS 2007)",
          "The address of a class B host is to be split into subnets with a 6-bit subnet number. What is the "
          "maximum number of subnets and the maximum number of hosts in each subnet?",
          ["62 subnets and 262142 hosts", "64 subnets and 262142 hosts", "62 subnets and 1022 hosts",
           "64 subnets and 1024 hosts"],
          "(c) 62 subnets and 1022 hosts",
          p("Class B: 16 bits for network, 16 for host. Borrow 6 bits for the subnet, so 16 − 6 = 10 host bits remain.")
          + p("Hosts per subnet = 2<sup>10</sup> − 2 = <b>1022</b> (all-0s is the subnet address, all-1s is broadcast).")
          + p("Subnets = 2<sup>6</sup> − 2 = <b>62</b> under the old rule that the all-0s and all-1s subnets are not "
              "used. (Today they are allowed, giving 64, but '64 and 1022' is not an option.)")
          + p("The 262142 options wrongly use 18 host bits.")
          + rv(("n-subnet", "subnet and host counts")), level="i")
      + q("IBPS SO IT 2022 Mains (memory-based)",
          "A Class B network with default mask 255.255.0.0 must be subnetted into at least 1024 subnets. Which "
          "subnet mask should be used under modern subnetting rules?",
          ["255.255.224.0", "255.255.240.0", "255.255.248.0", "255.255.255.192", "255.255.255.0"],
          "(d) 255.255.255.192",
          p("Modern rules allow all subnets, so we need 2<sup>s</sup> ≥ 1024: s = <b>10</b> subnet bits.")
          + p("New prefix = 16 + 10 = /26. A /26 mask is 255.255.255.<b>192</b> (third octet all 1s, fourth "
              "octet 11000000).")
          + p("Check: this leaves 6 host bits, 62 usable hosts per subnet. 255.255.255.0 (/24) gives only 256 "
              "subnets.")
          + rv(("n-subnet", "subnetting"), ("n-vlsm", "quick subnetting table")), level="i")
      + q("ISRO 2014",
          "An IP packet has arrived in which the fragmentation offset value is 100, the value of HLEN is 5 and the "
          "value of total length field is 200. What is the number of the last byte?",
          ["194", "394", "979", "1179"],
          "(c) 979",
          p("Fragment offset counts in units of 8 bytes: first data byte = 100 × 8 = <b>800</b>.")
          + p("HLEN counts 4-byte words: header = 5 × 4 = 20 bytes. Data in this fragment = 200 − 20 = <b>180</b> bytes.")
          + p("Bytes 800 to 800 + 180 − 1 = <b>979</b>.")
          + p("Trap: forgetting to multiply the offset by 8, or forgetting to subtract the header.")
          + rv(("n-frag", "fragmentation"), ("n-ipheader", "HLEN and offset units")), level="i")
      + q("GATE CS 2025 (Set 2)",
          "Consider a network that uses Ethernet and IPv4. Assume that IPv4 headers do not use any options field. "
          "Each Ethernet frame can carry a maximum of 1500 bytes in its data field. A UDP segment is transmitted. "
          "The payload (data) in the UDP segment is 7488 bytes. Which ONE of the following choices has the CORRECT "
          "total number of fragments transmitted and the size of the last fragment including IPv4 header?",
          ["5 fragments, 1488 bytes", "6 fragments, 88 bytes", "6 fragments, 108 bytes", "6 fragments, 116 bytes"],
          "(d) 6 fragments, 116 bytes",
          p("IP must carry the whole UDP segment: 7488 data + 8 UDP header = <b>7496</b> bytes.")
          + p("Each fragment can carry 1500 − 20 (IP header) = 1480 bytes of data. 1480 is a multiple of 8, so it "
              "is allowed.")
          + p("7496 / 1480 = 5.06, so <b>6 fragments</b>. Five full ones carry 5 × 1480 = 7400 bytes; the last "
              "carries 7496 − 7400 = 96 bytes.")
          + p("Last fragment size with its IP header = 96 + 20 = <b>116 bytes</b>.")
          + p("Option (c) 108 forgets the 8-byte UDP header (88 + 20). Only the first fragment holds the UDP "
              "header, but its bytes still count as data to IP.")
          + rv(("n-frag", "fragmentation numericals")), level="a")
      + q("IBPS SO IT 2023 Mains (memory-based)",
          "Identify the local link address from the following IPv6 addresses:",
          ["2001:0db8:abcd:0012:0000:0000:0000:0001", "FE80:0000:0000:0000:0202:B3FF:FE1E:8329",
           "FF02:0000:0000:0000:0000:0000:0000:0001", "::1", "2001:4860:4860::8888"],
          "(b) FE80:0000:0000:0000:0202:B3FF:FE1E:8329",
          p("IPv6 link-local addresses start with <b>FE80::/10</b>. They work only on one link and are made "
            "automatically by every IPv6 interface.")
          + ul("2001:db8::/32 is the documentation range (a global-format address).",
               "FF02::1 starts with FF, so it is multicast (all nodes on the link).",
               "::1 is the loopback address.",
               "2001:4860:4860::8888 is a global unicast address (Google DNS).")
          + rv(("n-ipv6", "IPv6 address types")), level="b")
      + q("IBPS SO IT 2025 Mains (memory-based)",
          "What does a router do if it receives an IP packet that is larger than the MTU of the outgoing link and "
          "the DF (Don't Fragment) bit is set?",
          ["Fragments the packet and forwards it", "Drops the packet and sends an ICMP \"Fragmentation Needed\" message",
           "Forwards the packet unchanged to the next router", "Reassembles the packet and resends it in parts",
           "Compresses the packet and resends it on the link"],
          "(b) Drops the packet and sends an ICMP \"Fragmentation Needed\" message",
          p("DF = 1 forbids fragmentation. The packet is too big for the link and may not be split, so the router "
            "<b>drops</b> it and sends back an ICMP Destination Unreachable message with code 'fragmentation "
            "needed and DF set'.")
          + p("Path MTU discovery uses exactly this: the sender sets DF and lowers its packet size when the ICMP "
              "message arrives. Routers never reassemble; only the final destination does.")
          + rv(("n-frag", "path MTU discovery")), level="b")
      + key("Block size 2<sup>32 − prefix</sup>; a block starts at a multiple of its size; usable hosts "
            "2<sup>h</sup> − 2; longest prefix wins; fragment data is a multiple of 8, offset = byte position / 8, "
            "HLEN × 4 = header bytes.", "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-cn-routing", "Routing: Distance Vector, Link State, RIP and OSPF",
      plain("Know the pairs: RIP = distance vector (Bellman–Ford, hop count, over UDP 520); OSPF = link state "
            "(Dijkstra, straight over IP protocol 89); BGP = path vector (over TCP 179). Hierarchical routing cuts "
            "table size.")
      + q("ISRO 2014",
          "What is routing algorithm used by OSPF routing protocol?",
          ["Distance vector", "Flooding", "Path vector", "Link state"],
          "(d) Link state",
          p("OSPF (Open Shortest Path First) is a <b>link state</b> protocol. Each router floods link state "
            "advertisements so that every router learns the whole map, then runs Dijkstra's shortest-path "
            "algorithm on it.")
          + p("Flooding is how OSPF spreads its advertisements, not its routing algorithm. Path vector is BGP; "
              "distance vector is RIP.")
          + rv(("n-ls", "link state and OSPF")), level="b")
      + q("GATE CS 2017 (Set 2)",
          "Consider the following statements about the routing protocols, Routing Information Protocol (RIP) and "
          "Open Shortest Path First (OSPF) in an IPv4 network.<br>I: RIP uses distance vector routing<br>"
          "II: RIP packets are sent using UDP<br>III: OSPF packets are sent using TCP<br>"
          "IV: OSPF operation is based on link-state routing<br>Which of the statements above are CORRECT?",
          ["I and IV only", "I, II and III only", "I, II and IV only", "II, III and IV only"],
          "(c) I, II and IV only",
          ul("I is true: RIP is distance vector (neighbours swap distance tables; metric = hop count, 15 max).",
             "II is true: RIP messages travel in UDP on port 520.",
             "III is false: OSPF uses neither TCP nor UDP. Its packets go straight inside IP with protocol "
             "number 89.",
             "IV is true: OSPF is link state (flooded LSAs + Dijkstra).")
          + p("So I, II and IV only.")
          + rv(("n-dv", "RIP"), ("n-ls", "OSPF"), ("n-bgp", "BGP over TCP")), level="i")
      + q("UGC NET CS Dec 2015 (Paper III)",
          "Consider a subnet with 720 routers. If a three-level hierarchy is chosen with eight clusters, each "
          "containing 9 regions of 10 routers, then total number of entries in the routing table is ______.",
          ["25", "27", "53", "72"],
          "(a) 25",
          p("With hierarchical routing a router keeps full detail only for its own group; every other group is one "
            "entry.")
          + ul("Routers in its own region: <b>10</b> entries (one per router, itself included).",
               "Other regions in its own cluster: 9 − 1 = <b>8</b> entries.",
               "Other clusters: 8 − 1 = <b>7</b> entries.")
          + p("Total = 10 + 8 + 7 = <b>25</b> entries, instead of 720 without hierarchy. (This is a Tanenbaum example.)")
          + rv(("n-routing", "kinds of routing")), level="i")
      + key("RIP ↔ distance vector ↔ UDP 520; OSPF ↔ link state ↔ Dijkstra ↔ IP protocol 89; BGP ↔ path vector ↔ "
            "TCP 179. Hierarchical table = own-region routers + other regions + other clusters.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-cn-transport", "Transport Layer: TCP, UDP, Congestion Control and Token Bucket",
      plain("TCP PYQs test the header (checksum covers a pseudo-header; sequence numbers count bytes), the "
            "three-way handshake, the congestion window after a timeout (slow start to half, then +1 MSS per RTT), "
            "sequence-number wrap-around time, and the token bucket burst formula C / (M − ρ).")
      + q("ISRO 2016 (repeat of GATE CS 2008)",
          "What is the maximum size of data that application layer can pass on to the TCP layer below?",
          ["Any size", "(2<sup>16</sup> bytes − the size of TCP header)", "2<sup>16</sup> bytes", "1500 bytes"],
          "(a) Any size",
          p("TCP is a <b>byte stream</b>. The application can hand it any amount of data; TCP cuts the stream "
            "into segments by itself (each limited by the MSS).")
          + p("The trap is (b): the 2<sup>16</sup> limit comes from the IP total-length field and limits one "
              "<i>segment</i>, not what the application can pass down.")
          + rv(("n-tcp", "TCP features")), level="b")
      + q("ISRO 2020",
          "Checksum field in TCP header is",
          ["ones complement of sum of header and data in bytes",
           "ones complement of sum of header, data and pseudo header in 16 bit words",
           "dropped from IPv6 header format", "better than md5 or sh1 methods"],
          "(b) ones complement of sum of header, data and pseudo header in 16 bit words",
          p("The TCP checksum is the 1's complement of the 1's complement sum of 16-bit words taken over the "
            "<b>TCP header, the data and a pseudo-header</b> (source IP, destination IP, protocol, TCP length).")
          + p("The pseudo-header lets the receiver catch a segment delivered to the wrong host. IPv6 removed the "
              "<i>IP</i> header checksum, not the TCP one (in IPv6 even the UDP checksum becomes compulsory). "
              "A 16-bit sum is far weaker than MD5 or SHA-1.")
          + rv(("n-tcp", "TCP header"), ("n-udp", "UDP checksum")), level="i")
      + q("GATE CS 2021 (Set 2)",
          "Consider the three-way handshake mechanism followed during TCP connection establishment between hosts "
          "P and Q. Let X and Y be two random 32-bit starting sequence numbers chosen by P and Q respectively. "
          "Suppose P sends a TCP connection request message to Q with a TCP segment having SYN bit = 1, SEQ number "
          "= X, and ACK bit = 0. Suppose Q accepts the connection request. Which one of the following choices "
          "represents the information present in the TCP segment header that is sent by Q to P?",
          ["SYN bit = 0, SEQ number = X + 1, ACK bit = 0, ACK number = Y, FIN bit = 1",
           "SYN bit = 1, SEQ number = X + 1, ACK bit = 0, ACK number = Y, FIN bit = 0",
           "SYN bit = 1, SEQ number = Y, ACK bit = 1, ACK number = X, FIN bit = 0",
           "SYN bit = 1, SEQ number = Y, ACK bit = 1, ACK number = X + 1, FIN bit = 0"],
          "(d) SYN bit = 1, SEQ number = Y, ACK bit = 1, ACK number = X + 1, FIN bit = 0",
          p("Q replies with a <b>SYN + ACK</b> segment:")
          + ul("SYN = 1 and SEQ = <b>Y</b>, because Q opens its own direction with its own starting number.",
               "ACK = 1 and ACK number = <b>X + 1</b>, because a SYN uses up one sequence number and the ACK number "
               "is always the next byte expected.",
               "FIN = 0, because FIN is only for closing.")
          + p("The trap is (c): ACK number X would mean 'I still expect byte X', i.e. the SYN was not received.")
          + rv(("n-tcpconn", "three-way handshake")), level="i")
      + q("GATE CS 2014 (Set 1)",
          "Let the size of congestion window of a TCP connection be 32 KB when a timeout occurs. The round trip "
          "time of the connection is 100 msec and the maximum segment size used is 2 KB. The time taken (in msec) "
          "by the TCP connection to get back to 32 KB congestion window is ______.",
          None, "1100 to 1300 (official range)",
          p("On a timeout TCP sets threshold = half the window = 16 KB and restarts the window at 1 MSS = 2 KB.")
          + p("<b>Slow start</b> (window doubles every RTT): 2 → 4 → 8 → 16 KB. That is 3 RTTs, and the threshold "
              "is reached.")
          + p("<b>Congestion avoidance</b> (window grows by 1 MSS = 2 KB per RTT): 16 → 18 → … → 32 KB. That is "
              "(32 − 16) / 2 = 8 RTTs.")
          + p("Total = 3 + 8 = 11 RTTs = 11 × 100 = <b>1100 ms</b>. Some count the first or last round "
              "differently, so the official key accepts 1100 to 1300.")
          + rv(("n-congestion", "slow start and AIMD"), ("n-tcp-num", "TCP numericals")), level="a")
      + q("GATE CS 2018",
          "Consider a long-lived TCP session with an end-to-end bandwidth of 1 Gbps (= 10<sup>9</sup> "
          "bits-per-second). The session starts with a sequence number of 1234. The minimum time (in seconds, "
          "rounded to the closest integer) before this sequence number can be used again is ______.",
          None, "34 (official range 34 to 35)",
          p("TCP numbers <b>bytes</b> with a 32-bit field, so the same number comes back after 2<sup>32</sup> "
            "bytes have been sent.")
          + p("Bytes per second = 10<sup>9</sup> / 8 = 1.25 × 10<sup>8</sup>.")
          + p("Wrap-around time = 2<sup>32</sup> / (1.25 × 10<sup>8</sup>) = 4,294,967,296 / 125,000,000 ≈ "
              "34.36 s → <b>34</b>.")
          + p("The starting value 1234 does not matter. Trap: dividing by 10<sup>9</sup> bits instead of bytes "
              "gives 4.3 s.")
          + rv(("n-tcp", "sequence numbers"), ("n-tcp-num", "wrap-around time")), level="i")
      + q("UGC NET CS Jan 2017 (Paper III)",
          "A node X on a 10 Mbps network is regulated by a token bucket. The token bucket is filled at a rate of "
          "2 Mbps. Token bucket is initially filled with 16 megabits. The maximum duration taken by X to transmit "
          "at full rate of 10 Mbps is ______ secs.",
          ["1", "2", "3", "4"],
          "(b) 2",
          p("While X sends at full speed M, the bucket loses tokens at M and gains them at ρ. It empties after "
            "S seconds where C + ρS = MS, so S = C / (M − ρ).")
          + p("S = 16 / (10 − 2) = 16 / 8 = <b>2 seconds</b>.")
          + p("Check: in 2 s X sends 20 Mb = 16 Mb already in the bucket + 4 Mb of new tokens. The trap is "
              "16 / 10 = 1.6 s, which ignores the tokens that keep arriving. (GATE CS 2008 asked the same.)")
          + rv(("n-congestion", "token bucket")), level="i")
      + key("TCP checksum covers a pseudo-header; ACK number = next byte expected; after a timeout: threshold = "
            "half, window = 1 MSS, double to the threshold, then +1 MSS per RTT; wrap time = 2<sup>32</sup> × 8 / "
            "bandwidth; token bucket burst S = C / (M − ρ).", "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-cn-app", "Application Layer: Email, HTTP and DNS",
      plain("Map each task to its protocol (send mail = SMTP; fetch = POP3 or IMAP; web mail = HTTP/HTTPS), "
            "know which protocols keep state, how non-persistent HTTP opens connections, and the DNS "
            "root → TLD → authoritative order.")
      + q("ISRO Dec 2017",
          "Consider the set of activities related to e-mail<br>A : Send an e-mail from a mail client to mail "
          "server<br>B : Download e-mail headers from mail box and retrieve mails from server to a cache<br>"
          "C : Checking e-mail through a web browser<br>The application level protocol used for each activity in "
          "the same sequence is",
          ["SMTP, HTTPS, IMAP", "SMTP, POP, IMAP", "SMTP, IMAP, HTTPS", "SMTP, IMAP, POP"],
          "(c) SMTP, IMAP, HTTPS",
          ul("A: a client <b>pushes</b> mail to its server with <b>SMTP</b>.",
             "B: downloading only the <b>headers</b> first and keeping mail on the server (copied to a local cache) "
             "is what <b>IMAP</b> allows. POP3 downloads whole messages.",
             "C: web mail is a web page, so the browser talks <b>HTTP/HTTPS</b>.")
          + p("GATE CS 2011 asked a simpler version (download = POP, browser = HTTP).")
          + rv(("n-email", "SMTP, POP3, IMAP")), level="i")
      + q("GATE CS 2016 (Set 1)",
          "Which of the following is/are example(s) of stateful application layer protocols?<br>(i) HTTP<br>"
          "(ii) FTP<br>(iii) TCP<br>(iv) POP3",
          ["(i) and (ii) only", "(ii) and (iii) only", "(ii) and (iv) only", "(iv) only"],
          "(c) (ii) and (iv) only",
          p("A stateful protocol makes the server remember something about the client between requests.")
          + ul("FTP: the server remembers the logged-in user, the current directory and the transfer mode over "
               "the control connection. <b>Stateful.</b>",
               "POP3: a session moves through authorization → transaction → update states and the server remembers "
               "messages marked for deletion. <b>Stateful.</b>",
               "HTTP: each request stands alone. <b>Stateless</b> (cookies add state on top).",
               "TCP keeps state but it is a transport protocol, not an application one.")
          + rv(("n-http", "HTTP is stateless"), ("n-ftp", "FTP")), level="i")
      + q("GATE CS 2020",
          "Assume that you have made a request for a web page through your web browser to a web server. "
          "Initially the browser cache is empty. Further, the browser is configured to send HTTP requests in "
          "non-persistent mode. The web page contains text and five very small images. The minimum number of TCP "
          "connections required to display the web page completely in your browser is ______.",
          None, "6",
          p("Non-persistent HTTP opens a new TCP connection for <b>every object</b> and closes it after one "
            "response.")
          + p("Objects = 1 base HTML page + 5 images = 6, so <b>6</b> connections.")
          + p("With persistent HTTP the answer would be 1. DNS uses UDP, so it adds no TCP connection.")
          + rv(("n-http", "persistent vs non-persistent")), level="b")
      + q("IBPS SO IT 2025 Mains (memory-based)",
          "Which sequence does a DNS resolver follow to translate a domain name into its corresponding IP address?",
          ["TLD server → root server → authoritative server → returns IP address",
           "Authoritative server → TLD server → root server → returns IP address",
           "Root server → TLD server → authoritative server → returns IP address",
           "TLD server → authoritative server → root server → returns IP address", "None of the above"],
          "(c) Root server → TLD server → authoritative server → returns IP address",
          p("When nothing is cached, the resolver starts at the top of the DNS tree and works down: the "
            "<b>root</b> server points to the TLD server (for .com, .in …), the <b>TLD</b> server points to the "
            "domain's <b>authoritative</b> server, and that server returns the IP address.")
          + rv(("n-dns", "DNS resolution")), level="b")
      + key("Send = SMTP (push); fetch = POP3 (download) or IMAP (keep on server, headers first); web mail = HTTP(S). "
            "Stateful: FTP, POP3, IMAP; stateless: HTTP. Non-persistent HTTP: one TCP connection per object.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 8
    S("p-cn-security", "Network Security: RSA, Hashes, Firewalls and Attacks",
      plain("RSA questions are arithmetic: φ(n) = (p − 1)(q − 1), then find d with e × d ≡ 1 (mod φ(n)). Also "
            "know that hashes (MD5, SHA) make digests, AES and DES are ciphers, and what a layer-4 firewall can and "
            "cannot see.")
      + q("ISRO 2014",
          "In a system an RSA algorithm with p = 5 and q = 11, is implemented for data security. What is the value "
          "of the decryption key if the value of the encryption key is 27?",
          ["3", "7", "27", "40"],
          "(a) 3",
          p("n = 5 × 11 = 55. φ(n) = (5 − 1)(11 − 1) = 4 × 10 = 40.")
          + p("The decryption key d satisfies 27 × d ≡ 1 (mod 40).")
          + p("Try the options: 27 × 3 = 81 = 2 × 40 + 1. So d = <b>3</b>.")
          + p("Trying the options is the fastest method in an MCQ. 40 is φ(n), not a key.")
          + rv(("n-asym", "RSA")), level="i")
      + q("GATE CS 2017 (Set 1)",
          "In a RSA cryptosystem, a participant A uses two prime numbers p = 13 and q = 17 to generate her public "
          "and private keys. If the public key of A is 35, then the private key of A is ______.",
          None, "11",
          p("n = 13 × 17 = 221. φ(n) = 12 × 16 = 192.")
          + p("Need d with 35d ≡ 1 (mod 192). Extended Euclid: 192 = 5 × 35 + 17; 35 = 2 × 17 + 1. "
              "Back-substitute: 1 = 35 − 2 × 17 = 35 − 2(192 − 5 × 35) = 11 × 35 − 2 × 192.")
          + p("So d = <b>11</b>. Check: 35 × 11 = 385 = 2 × 192 + 1.")
          + rv(("n-asym", "RSA key generation")), level="i")
      + q("ISRO Dec 2017 (also GATE CS 2014 Set 1)",
          "Which of the following are used to generate a message digest by the network security protocols?<br>"
          "(P) SHA-256 (Q) AES (R) DES (S) MD5",
          ["P and S only", "P and Q only", "R and S only", "P and R only"],
          "(a) P and S only",
          p("A message digest is the output of a <b>hash function</b>: SHA-256 and MD5 are hash functions.")
          + p("AES and DES are <b>symmetric block ciphers</b>: they encrypt with a key and can be reversed. They "
              "do not produce digests. (The GATE version listed RSA, SHA-1, DES, MD5; the answer was SHA-1 and MD5.)")
          + rv(("n-hash", "hash functions"), ("n-symm", "DES and AES")), level="b")
      + q("GATE CS 2011",
          "A layer-4 firewall (a device that can look at all protocol headers up to the transport layer) CANNOT",
          ["block entire HTTP traffic during 9:00 PM and 5:00 AM", "block all ICMP traffic",
           "stop incoming traffic from a specific IP address but allow outgoing traffic to the same IP address",
           "block TCP traffic from a specific user on a multi-user system during 9:00 PM and 5:00 AM"],
          "(d) block TCP traffic from a specific user on a multi-user system during 9:00 PM and 5:00 AM",
          p("A layer-4 firewall sees only IP header fields (addresses, protocol) and TCP/UDP header fields (ports, "
            "flags), plus its own clock.")
          + ul("(a) HTTP = TCP port 80, and time rules are allowed. Possible.",
               "(b) ICMP is protocol 1 in the IP header. Possible.",
               "(c) A rule on source address and direction. Possible.",
               "(d) All users of one multi-user machine share its IP address, and ports are picked at random. "
               "Nothing up to layer 4 names the <i>user</i>, so this is <b>not possible</b>.")
          + rv(("n-firewall", "firewall types")), level="i")
      + q("IBPS SO IT 2023 Mains (memory-based)",
          "Which type of DDoS attack uses spoofed ICMP echo requests sent to broadcast addresses, causing multiple "
          "systems to flood the victim with ICMP reply packets?",
          ["SYN Flood", "Ping of Death", "Smurf Attack", "DNS Amplification", "UDP Flood"],
          "(c) Smurf Attack",
          p("In a <b>Smurf attack</b> the attacker sends ping (ICMP echo request) packets to a network's "
            "broadcast address with the <b>victim's address as the source</b>. Every host on that network replies "
            "to the victim, flooding it.")
          + ul("SYN flood: many half-open TCP connections.",
               "Ping of Death: one oversized, malformed ping packet.",
               "DNS amplification: small spoofed DNS queries that trigger large replies (UDP, not ICMP).")
          + rv(("n-attacks", "network attacks")), level="b")
      + key("RSA: φ = (p − 1)(q − 1), d = e<sup>−1</sup> mod φ (try the options). Digest = hash (MD5, SHA); "
            "AES/DES = ciphers. Layer-4 firewall sees addresses, protocol, ports, flags — not users or content.",
            "What these PYQs test")),
]
