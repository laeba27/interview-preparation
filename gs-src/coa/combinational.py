from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 3 — Combinational Circuits"
NAV = "Combinational Circuits"

FA_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 270" role="img" aria-label="A full adder built from two half adders and one OR gate. Half adder 1 takes A and B and gives A XOR B and AB. Half adder 2 takes A XOR B and Cin and gives the final Sum, A XOR B XOR Cin, and a carry (A XOR B) times Cin. The OR gate combines AB and (A XOR B) Cin to give Cout.">
  <text class="d-label" x="30" y="74">A</text><text class="d-label" x="30" y="104">B</text><text class="d-label" x="30" y="184">Cin</text>
  <path class="d-line" d="M60 70H120"/><path class="d-line" d="M60 100H120"/>
  <rect class="d-box" x="120" y="50" width="130" height="80" rx="6"/>
  <text class="d-label" x="185" y="84" text-anchor="middle">Half adder 1</text>
  <text class="d-sub" x="185" y="104" text-anchor="middle">S = A⊕B, C = AB</text>
  <path class="d-line" d="M250 70H310V100H350"/><text class="d-mono" x="262" y="62">A⊕B</text>
  <path class="d-line" d="M250 116H290V225H545"/><text class="d-mono" x="300" y="219">AB</text>
  <path class="d-line" d="M60 180H350"/>
  <rect class="d-box" x="350" y="80" width="130" height="120" rx="6"/>
  <text class="d-label" x="415" y="136" text-anchor="middle">Half adder 2</text>
  <text class="d-sub" x="415" y="156" text-anchor="middle">inputs A⊕B, Cin</text>
  <path class="d-line-accent" d="M480 100H620"/><path class="d-arrow-accent" d="M628 100l-9-4.5v9z"/>
  <text class="d-accent-text" x="636" y="96">Sum</text><text class="d-mono" x="636" y="114">A⊕B⊕Cin</text>
  <path class="d-line" d="M480 180H520V195H545"/><text class="d-mono" x="484" y="172">(A⊕B)Cin</text>
  <path class="d-box" d="M540 182Q580 182 604 210Q580 238 540 238Q556 210 540 182Z"/>
  <text class="d-sub" x="569" y="214" text-anchor="middle">OR</text>
  <path class="d-line-accent" d="M604 210H620"/><path class="d-arrow-accent" d="M628 210l-9-4.5v9z"/>
  <text class="d-accent-text" x="636" y="215">Cout</text>
  <text class="d-mono" x="572" y="258" text-anchor="middle">Cout = AB + (A⊕B)Cin</text>
</svg>
<figcaption>Full adder = <b>two half adders + one OR gate</b>. The first half adder adds A and B; the second adds the carry-in to that partial sum. A carry-out comes from either half adder, so the two carries are ORed.</figcaption>
</figure>
"""

MUX_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 290" role="img" aria-label="A 4-to-1 multiplexer: four data inputs I0 to I3 on the left, two select lines S1 and S0 at the bottom, one output Y on the right. Table: select 00 gives I0, 01 gives I1, 10 gives I2, 11 gives I3.">
  <path class="d-fill-accent" d="M250 30L370 70V190L250 230Z"/>
  <path class="d-box-accent" d="M250 30L370 70V190L250 230Z"/>
  <text class="d-accent-text" x="310" y="125" text-anchor="middle">4 : 1</text>
  <text class="d-accent-text" x="310" y="143" text-anchor="middle">MUX</text>
  <text class="d-mono" x="160" y="69" text-anchor="end">I0</text><path class="d-line" d="M170 65H250"/>
  <text class="d-mono" x="160" y="109" text-anchor="end">I1</text><path class="d-line" d="M170 105H250"/>
  <text class="d-mono" x="160" y="149" text-anchor="end">I2</text><path class="d-line" d="M170 145H250"/>
  <text class="d-mono" x="160" y="189" text-anchor="end">I3</text><path class="d-line" d="M170 185H250"/>
  <text class="d-sub" x="40" y="130">4 data inputs</text>
  <path class="d-line-accent" d="M370 130H440"/><path class="d-arrow-accent" d="M448 130l-9-4.5v9z"/>
  <text class="d-accent-text" x="456" y="135">Y</text>
  <path class="d-line" d="M290 262V218"/><path class="d-line" d="M330 262V205"/>
  <text class="d-mono" x="290" y="280" text-anchor="middle">S1</text><text class="d-mono" x="330" y="280" text-anchor="middle">S0</text>
  <text class="d-sub" x="350" y="252" text-anchor="start">2 select lines</text>
  <rect class="d-box" x="520" y="40" width="170" height="170" rx="6"/>
  <text class="d-label" x="560" y="66" text-anchor="middle">S1 S0</text><text class="d-label" x="650" y="66" text-anchor="middle">Y</text>
  <path class="d-line" d="M520 76H690"/><path class="d-line" d="M605 40V210"/>
  <text class="d-mono" x="562" y="100" text-anchor="middle">0  0</text><text class="d-mono" x="648" y="100" text-anchor="middle">I0</text>
  <text class="d-mono" x="562" y="130" text-anchor="middle">0  1</text><text class="d-mono" x="648" y="130" text-anchor="middle">I1</text>
  <text class="d-mono" x="562" y="160" text-anchor="middle">1  0</text><text class="d-mono" x="648" y="160" text-anchor="middle">I2</text>
  <text class="d-mono" x="562" y="190" text-anchor="middle">1  1</text><text class="d-mono" x="648" y="190" text-anchor="middle">I3</text>
</svg>
<figcaption>A 4-to-1 multiplexer. The 2-bit number on the select lines picks which input reaches the output: Y = S1′S0′I0 + S1′S0I1 + S1S0′I2 + S1S0I3. In general 2<sup>n</sup> inputs need <b>n</b> select lines.</figcaption>
</figure>
"""

GLITCH_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 270" role="img" aria-label="Timing diagram of F = A AND (NOT A). A rises at time 0. NOT A falls 10 nanoseconds later because of the NOT gate delay. The AND gate, with 5 nanoseconds delay, sees both inputs at 1 between 0 and 10 nanoseconds, so F goes high from 5 to 15 nanoseconds: a 10 nanosecond glitch, although F should always be 0.">
  <text class="d-label" x="20" y="70">A</text>
  <text class="d-label" x="20" y="140">A′</text>
  <text class="d-label" x="20" y="210">F</text>
  <path class="d-dash" d="M190 30V232"/><path class="d-dash" d="M250 30V232"/><path class="d-dash" d="M310 30V232"/><path class="d-dash" d="M370 30V232"/>
  <path class="d-line" d="M70 80H190V50H490"/>
  <path class="d-line" d="M70 120H310V150H490"/>
  <path class="d-fill-accent" d="M250 190H370V220H250Z"/>
  <path class="d-line-accent" d="M70 220H250V190H370V220H490"/>
  <text class="d-sub" x="505" y="70">input A goes 0 → 1 at t = 0</text>
  <text class="d-sub" x="505" y="140">NOT A: falls 10 ns late</text>
  <text class="d-sub" x="505" y="202">F = A·A′ (AND, 5 ns)</text>
  <text class="d-accent-text" x="505" y="220">should stay 0, but</text>
  <text class="d-accent-text" x="505" y="238">gives a 10 ns glitch</text>
  <text class="d-mono" x="190" y="252" text-anchor="middle">0</text><text class="d-mono" x="250" y="252" text-anchor="middle">5</text>
  <text class="d-mono" x="310" y="252" text-anchor="middle">10</text><text class="d-mono" x="370" y="252" text-anchor="middle">15 ns</text>
</svg>
<figcaption>Why glitches happen. On paper A·A′ is always 0. In real hardware the NOT gate is slow, so for a short time <b>both</b> A and A′ are 1, and the AND gate outputs a false 1-pulse. The glitch width equals the difference in path delays (here the NOT delay, 10 ns), shifted by the AND delay.</figcaption>
</figure>
"""

SECTIONS = [

S("co-adders", "Adders and Subtractors: Half, Full, Ripple-Carry, Carry-Lookahead, BCD", (
plain("A <b>combinational circuit</b> is a circuit whose output depends <b>only on the present inputs</b>. It has no memory and no clock: change the inputs and, after a short delay, the outputs change. Adders, subtractors, multiplexers, decoders, encoders and comparators are all combinational. (Circuits <b>with</b> memory — flip-flops, counters — are <b>sequential</b>; see [[co-latch]].)",
      "An <b>adder</b> adds binary numbers one column at a time, exactly like you add on paper: add the two digits of a column plus the carry coming in from the right, write down the sum digit, and pass a carry to the next column on the left. A <b>half adder</b> handles a column with no carry coming in; a <b>full adder</b> handles a column with a carry coming in.",
      analogy="Think of a relay race. In a <b>ripple-carry adder</b> each runner (full adder) must wait for the baton (the carry) from the runner before, so the race is slow when there are many runners. A <b>carry-lookahead adder</b> is like every runner watching a big screen that tells them in advance whether a baton will arrive — they all start almost together.")
+ h("Half adder (HA): adds 2 bits")
+ p("Inputs A and B. Outputs <b>S</b> (sum) and <b>C</b> (carry).")
+ table(["A", "B", "Carry C", "Sum S"],
  ["0", "0", "0", "0"], ["0", "1", "0", "1"], ["1", "0", "0", "1"], ["1", "1", "1", "0"])
+ ul("<b>S = A ⊕ B</b> (XOR) and <b>C = A·B</b> (AND). So a half adder = <b>1 XOR gate + 1 AND gate</b>.",
     "Only NAND gates: <b>5 NAND gates</b> (4 for the XOR, and the carry is taken by inverting one of them with a 5th). Only NOR gates: also <b>5 NOR gates</b>.",
     "Limitation: it has <b>no carry input</b>, so it can only add the rightmost (least significant) column.")
+ h("Full adder (FA): adds 3 bits")
+ p("Inputs A, B and <b>Cin</b> (carry in). Outputs S and <b>Cout</b>.")
+ table(["A", "B", "Cin", "Cout", "S"],
  ["0", "0", "0", "0", "0"], ["0", "0", "1", "0", "1"], ["0", "1", "0", "0", "1"], ["0", "1", "1", "1", "0"],
  ["1", "0", "0", "0", "1"], ["1", "0", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "1", "1", "1"])
+ ul("<b>S = A ⊕ B ⊕ Cin</b> = Σm(1, 2, 4, 7). S is 1 when an <b>odd</b> number of inputs are 1 (S is the odd-parity function).",
     "<b>Cout = AB + BCin + ACin</b> = Σm(3, 5, 6, 7) (the <b>majority</b> function: 1 when two or more inputs are 1). Another form: <b>Cout = AB + Cin(A ⊕ B)</b>.",
     "Built from <b>2 half adders + 1 OR gate</b> (see the figure). Gate-level: 2 XOR + 2 AND + 1 OR.",
     "Only NAND gates: <b>9 NAND gates</b>. Only NOR gates: <b>9 NOR gates</b>.",
     "S and Cout cannot be simplified on a K-map (S is a checkerboard; Cout's three pairs are already minimal) — see [[co-kmap]].")
+ FA_SVG
+ h("Half subtractor and full subtractor")
+ p("Subtraction A − B column by column. Instead of a carry we have a <b>borrow</b>: when A is smaller than B in a column, we borrow 1 from the next column.")
+ table(["Circuit", "Difference D", "Borrow out", "Gates"],
  ["<b>Half subtractor</b> (A − B)", "D = A ⊕ B", "<b>Bout = A′B</b>", "1 XOR, 1 AND, 1 NOT (5 NAND gates)"],
  ["<b>Full subtractor</b> (A − B − Bin)", "D = A ⊕ B ⊕ Bin = Σm(1, 2, 4, 7)", "<b>Bout = A′B + A′Bin + BBin</b> = Σm(1, 2, 3, 7)", "2 half subtractors + 1 OR (9 NAND gates)"])
+ trap("The <b>sum</b> of a full adder and the <b>difference</b> of a full subtractor are the <b>same function</b> (A ⊕ B ⊕ C, minterms 1, 2, 4, 7). Only the carry and borrow differ: carry = AB + BC + AC, borrow = A′B + A′Bin + BBin (A is complemented). Half adder carry = AB; half subtractor borrow = <b>A′B</b>.", "Exam trap: sum vs difference")
+ h("Ripple-carry adder (RCA) — parallel adder")
+ p("To add two n-bit numbers, connect <b>n full adders</b> in a chain: the Cout of each stage goes to the Cin of the next stage on the left. (Or use one half adder for bit 0 and n − 1 full adders when there is no carry in.) It is called <b>ripple</b>-carry because the carry ripples from the rightmost bit to the leftmost, one stage at a time. ICs: <b>7483 / 74283</b> (4-bit adders).")
+ ul("<b>Worst case</b>: a carry generated in bit 0 has to pass through every stage (for example 0111…1 + 0000…1).",
     "If each full adder has <b>carry delay t<sub>c</sub></b> and <b>sum delay t<sub>s</sub></b>: last carry C<sub>n</sub> is ready at <b>n·t<sub>c</sub></b>; last sum bit S<sub>n−1</sub> is ready at <b>(n − 1)·t<sub>c</sub> + t<sub>s</sub></b>. The addition is complete at the larger of the two.",
     "If one delay t is given for a full adder (sum and carry equal): total = <b>n·t</b>.",
     "In gate delays (Hamacher's counting: carry = AND–OR = 2 gate delays per stage): C<sub>n</sub> after <b>2n</b> gate delays, S<sub>n−1</sub> after <b>2n − 1</b>.",
     "So delay grows <b>linearly</b> with n: <b>O(n)</b>. Hardware is also O(n) — cheap but slow.")
+ example("4-bit ripple-carry adder. Each full adder: carry delay = 20 ns, sum delay = 30 ns. "
          "C<sub>4</sub> (final carry) = 4 × 20 = <b>80 ns</b>. S<sub>3</sub> (last sum) = carry must reach stage 3 first: 3 × 20 = 60 ns, then its sum takes 30 ns: 60 + 30 = <b>90 ns</b>. "
          "The full result (all sums and the carry) is ready after max(80, 90) = <b>90 ns</b>.", "Numerical 1: ripple-carry delay")
+ example("16-bit ripple adder, each full adder takes 10 ns (sum and carry). Worst-case add time = 16 × 10 = <b>160 ns</b>. "
          "Additions per second = 1 / 160 ns = <b>6.25 million</b>.", "Numerical 2: additions per second")
+ example("32-bit ripple adder, gate delays: carry path through a full adder = 2 gate delays. "
          "C<sub>32</sub> appears after 2 × 32 = <b>64 gate delays</b>; S<sub>31</sub> after 2 × 32 − 1 = <b>63</b>. With 1 gate delay = 1 ns the adder needs 64 ns.", "Numerical 3: in gate delays")
+ h("Carry-lookahead adder (CLA)")
+ p("Idea: instead of waiting for the carry to ripple, <b>compute every carry directly from the inputs</b>. For each bit position i define:")
+ table(["Signal", "Formula", "Meaning"],
  ["<b>Generate</b> G<sub>i</sub>", "G<sub>i</sub> = A<sub>i</sub>·B<sub>i</sub>", "This bit <b>creates</b> a carry by itself (both bits are 1), whatever the carry in"],
  ["<b>Propagate</b> P<sub>i</sub>", "P<sub>i</sub> = A<sub>i</sub> ⊕ B<sub>i</sub> (some books use A<sub>i</sub> + B<sub>i</sub>)", "This bit <b>passes on</b> an incoming carry (exactly one bit is 1)"],
  ["Carry", "C<sub>i+1</sub> = G<sub>i</sub> + P<sub>i</sub>·C<sub>i</sub>", "Carry out if this bit generates one, or propagates the one coming in"],
  ["Sum", "S<sub>i</sub> = P<sub>i</sub> ⊕ C<sub>i</sub>", "Needs the XOR form of P<sub>i</sub>"])
+ p("Expanding the carry formula (substituting each carry into the next):")
+ code("""C1 = G0 + P0·C0
C2 = G1 + P1·G0 + P1·P0·C0
C3 = G2 + P2·G1 + P2·P1·G0 + P2·P1·P0·C0
C4 = G3 + P3·G2 + P3·P2·G1 + P3·P2·P1·G0 + P3·P2·P1·P0·C0""")
+ ul("Every carry is a <b>two-level AND–OR</b> expression of P, G and C0, so all carries appear at the <b>same time</b>.",
     "Delay of a 4-bit CLA: P and G — <b>1 gate delay</b>; all carries — <b>2 more</b> (total <b>3</b>); sums (one more XOR) — <b>4 gate delays</b>. In theory this is <b>independent of n</b>.",
     "Cost: carry C<sub>i</sub> needs i AND gates, so an n-bit carry network needs <b>n(n + 1)/2 AND gates and n OR gates</b> (4-bit: 10 AND + 4 OR); the largest AND gate has <b>n + 1 inputs</b> (5 for C4). Fan-in and wiring grow quickly, so real CLAs are built in <b>4-bit blocks</b>. IC: <b>74182</b> lookahead carry generator.",
     "Block signals for a 4-bit group: P* = P3P2P1P0 and G* = G3 + P3G2 + P3P2G1 + P3P2P1G0. These feed a <b>second-level</b> lookahead unit for 16 or 64 bits.",
     "With gates of fan-in at most 2, a CLA takes <b>Θ(log n)</b> time, versus <b>Θ(n)</b> for ripple carry — a fact GATE has asked.")
+ example("A 16-bit adder made of <b>four 4-bit CLA blocks</b> whose block carries ripple from block to block (Hamacher's counting, 1 unit = 1 gate delay). "
          "P, G inside every block: 1. C4 from the first block: 1 + 2 = <b>3</b>. Each later block passes the carry through one AND–OR level (2 delays): C8 = 5, C12 = 7, C16 = <b>9 gate delays</b>. "
          "Last sum S15: inside the last block, C15 is ready 2 delays after C12 (7 + 2 = 9), then one XOR: <b>10 gate delays</b>. "
          "A plain 16-bit ripple adder would need 2 × 16 = <b>32</b> gate delays for C16.", "Numerical 4: CLA blocks in ripple")
+ example("4-bit CLA built from AND, OR, NOT gates only (no XOR gate), all gates 1 unit, both forms of every input available, carry network two-level AND–OR. "
          "P<sub>i</sub> = A<sub>i</sub> ⊕ B<sub>i</sub> must be made as A<sub>i</sub>B<sub>i</sub>′ + A<sub>i</sub>′B<sub>i</sub>: <b>2 units</b> (G<sub>i</sub> is ready at 1). Carries: 2 more → <b>4 units</b>. "
          "Sum S<sub>i</sub> = P<sub>i</sub> ⊕ C<sub>i</sub>, again two-level: 2 more → <b>6 units</b>. (If an XOR gate counts as 1 unit, the answer becomes 1 + 2 + 1 = 4.) Always read which gates the question allows.", "Numerical 5: CLA delay when XOR is not available")
+ table(["Adder type", "Idea", "Delay", "Hardware"],
  ["Ripple-carry", "Carry passes stage by stage", "O(n) — slowest", "Least (n full adders)"],
  ["Carry-lookahead", "All carries from P and G at once", "O(log n) — fastest common", "Most"],
  ["Carry-select", "Compute each block twice (carry in = 0 and 1), pick with a MUX", "≈ O(√n)", "About double"],
  ["Carry-skip (bypass)", "If a whole block propagates (P* = 1), the carry skips it", "≈ O(√n)", "Little extra"],
  ["Carry-save (CSA)", "Adds 3 numbers into a sum vector and a carry vector, no carry propagation", "O(1) per level", "Used in multipliers ([[co-alualgo]])"],
  ["Serial adder", "One full adder + a D flip-flop for the carry, bits fed one per clock", "n clock cycles", "Least of all"])
+ h("Adder-subtractor (one circuit for both)")
+ p("A − B = A + (2's complement of B) = A + B′ + 1 (see [[co-complements]]). So put an <b>XOR gate</b> on each B input with a control line <b>M</b>, and connect M also to C<sub>0</sub>.")
+ ul("<b>M = 0</b>: B ⊕ 0 = B and C<sub>0</sub> = 0 → output = <b>A + B</b>.",
     "<b>M = 1</b>: B ⊕ 1 = B′ and C<sub>0</sub> = 1 → output = A + B′ + 1 = <b>A − B</b>.",
     "A 4-bit adder-subtractor = <b>4 full adders + 4 XOR gates</b>.",
     "Signed overflow flag <b>V = C<sub>n</sub> ⊕ C<sub>n−1</sub></b> (carry into the sign bit XOR carry out of it) — see [[co-arith]]. For unsigned numbers with M = 1, carry out C<sub>n</sub> = 1 means A ≥ B (no borrow), C<sub>n</sub> = 0 means A &lt; B.")
+ example("M = 1, A = 0101 (5), B = 0011 (3). B ⊕ 1111 = 1100; 0101 + 1100 + 1 = <b>1 0010</b>. Drop the carry: result <b>0010 = 2</b> ✓. Carry out = 1, so A ≥ B. "
          "Now A = 0011 (3), B = 0101 (5): 0011 + 1010 + 1 = <b>0 1110</b>. Carry out 0 → A &lt; B; 1110 is −2 in 2's complement ✓.", "Worked example: adder-subtractor")
+ example("4-bit signed add: 0110 (+6) + 0101 (+5) = 1011. Carry into the sign bit C<sub>3</sub> = 1, carry out C<sub>4</sub> = 0. V = 1 ⊕ 0 = <b>1 → overflow</b> (the true answer 11 does not fit in −8 … +7; 1011 reads as −5).", "Worked example: overflow flag")
+ h("BCD adder")
+ p("BCD (8421) stores each decimal digit in 4 bits, using only 0000–1001 (see [[co-codes]]). Adding two BCD digits with a normal 4-bit adder gives a binary sum from 0 to 19 (9 + 9 + carry 1). When the binary sum is <b>more than 9</b>, it is not a valid BCD digit, so we <b>add 6 (0110)</b> to skip the six unused codes 1010–1111 and produce a decimal carry.")
+ ul("Correction needed when <b>K = 1</b> (carry out of the first adder) <b>or Z8·Z4 = 1 or Z8·Z2 = 1</b> (sum 1010 to 1111). Output carry: <b>C = K + Z8Z4 + Z8Z2</b>.",
     "Hardware for one digit: <b>two 4-bit binary adders</b> + correction logic (2 AND + 1 OR). The second adder adds 0 C C 0 (that is 0110 when C = 1).",
     "n-digit BCD adder = n such stages, the decimal carry rippling between them.")
+ example("7 + 8: 0111 + 1000 = <b>1111</b> (15, more than 9). Add 0110: 1111 + 0110 = <b>1 0101</b>. Decimal carry 1, digit 0101 → <b>0001 0101 = 15</b> ✓.", "Numerical 6: BCD addition with correction")
+ example("9 + 9: 1001 + 1001 = <b>1 0010</b> (18; K = 1 so correct even though 0010 looks valid). 0010 + 0110 = 1000, decimal carry 1 → <b>0001 1000 = 18</b> ✓. "
          "4 + 5 = 1001 (9) — valid, <b>no correction</b>. 5 + 5 = 1010 → + 0110 = 1 0000 → <b>0001 0000 = 10</b> ✓.", "Numerical 7: when the carry forces correction")
+ trap("BCD correction is <b>+6 (0110)</b>, not +3. +3 (0011) is the excess-3 code. And the correction is needed when the sum exceeds <b>9</b> (1001), not 15.")
+ trap("Full adder = <b>2 half adders + 1 OR gate</b> (not 2 half adders alone, not an AND gate). Half adder with NAND only = 5 gates; full adder with NAND only = <b>9</b> gates.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-comb">PYQs on combinational circuits</a>.')
+ key("Half adder: S = A⊕B, C = AB (1 XOR + 1 AND; 5 NAND). Full adder: S = A⊕B⊕Cin = Σm(1,2,4,7), Cout = AB + BCin + ACin = Σm(3,5,6,7); = 2 HA + 1 OR; 9 NAND/9 NOR. Half subtractor borrow = A′B; full subtractor Bout = A′B + A′Bin + BBin. "
      "Ripple-carry n bits: carry at n·t<sub>c</sub>, last sum at (n−1)t<sub>c</sub> + t<sub>s</sub>; O(n). CLA: G = AB, P = A⊕B, C<sub>i+1</sub> = G<sub>i</sub> + P<sub>i</sub>C<sub>i</sub>; P,G 1 delay, carries 3, sums 4 gate delays; O(log n) with bounded fan-in; n(n+1)/2 AND gates. "
      "Adder-subtractor: XOR on each B input, M = 1 subtracts (A + B′ + 1); V = C<sub>n</sub>⊕C<sub>n−1</sub>. BCD adder: add 0110 when sum &gt; 9 or carry; C = K + Z8Z4 + Z8Z2; two 4-bit adders per digit.", "Most likely to be asked")
)),

S("co-mux", "Multiplexers and Demultiplexers", (
plain("A <b>multiplexer (MUX)</b> is a <b>data selector</b>: it has many data inputs, one output, and a few <b>select lines</b>. The binary number on the select lines decides which single input is connected to the output. With <b>n select lines</b> it can choose among <b>2<sup>n</sup> inputs</b>; it is called a 2<sup>n</sup>-to-1 (2<sup>n</sup> : 1) MUX.",
      "A <b>demultiplexer (DEMUX)</b> does the reverse: <b>one input</b> is sent to <b>one of 2<sup>n</sup> outputs</b>, chosen by n select lines. It is a <b>data distributor</b>.",
      analogy="A MUX is a TV remote: many channels come into the TV, but the channel number you press (the select lines) decides the single picture you see. A DEMUX is a postman with one bag of letters who drops each letter into one of many letterboxes, chosen by the house number.")
+ MUX_SVG
+ h("Facts about the MUX")
+ table(["Item", "Value"],
  ["2<sup>n</sup> : 1 MUX", "2<sup>n</sup> data inputs, <b>n select lines</b>, 1 output (plus often an enable/strobe input)"],
  ["Select lines for N inputs", "<b>⌈log<sub>2</sub> N⌉</b> (for example 10 inputs → 4 select lines)"],
  ["Gates in a 4 : 1 MUX", "4 AND gates (3 inputs each), 1 OR gate (4 inputs), 2 NOT gates"],
  ["Gates in a 2<sup>n</sup> : 1 MUX", "2<sup>n</sup> AND gates of (n + 1) inputs, one 2<sup>n</sup>-input OR gate, n NOT gates"],
  ["2 : 1 MUX equation", "Y = S′·I0 + S·I1"],
  ["Other names", "Data selector; <b>many-to-one</b> circuit; universal logic module; parallel-to-serial converter"],
  ["Common ICs", "74157 (quad 2:1), 74153 (dual 4:1), 74151 (8:1), 74150 (16:1)"])
+ h("A 2 : 1 MUX is functionally complete")
+ p("With the constants 0 and 1 available, a 2:1 MUX can make NOT, AND and OR, so it can build <b>any</b> Boolean function (like NAND and NOR, see [[co-gates]]).")
+ table(["Gate", "Select S", "I0", "I1", "Output Y = S′I0 + SI1"],
  ["NOT A", "A", "1", "0", "A′"],
  ["A AND B", "A", "0", "B", "AB"],
  ["A OR B", "A", "B", "1", "A + B"],
  ["A XOR B", "A", "B", "B′", "A′B + AB′ (needs B′: one more 2:1 MUX as a NOT, so 2 MUXes in all)"],
  ["A XNOR B", "A", "B′", "B", "A′B′ + AB"])
+ h("Implementing any function with a MUX")
+ p("Three standard ways for an n-variable function:")
+ ol("<b>2<sup>n</sup> : 1 MUX</b>: put all n variables on the select lines; tie each data input I<sub>m</sub> to 1 if m is a minterm of F, else to 0. Simple, but needs a big MUX.",
     "<b>2<sup>n−1</sup> : 1 MUX</b> (the standard exam method): put n − 1 variables on the select lines; each data input becomes one of <b>0, 1, x or x′</b>, where x is the remaining variable. So <b>any n-variable function can be built with one 2<sup>n−1</sup> : 1 MUX</b> (plus a NOT gate for x′).",
     "Smaller MUX (2<sup>n−2</sup> : 1) with extra gates on the data inputs.")
+ p("Method 2, step by step (select lines = the first n − 1 variables, the last variable x goes to the data inputs): group the minterms in pairs (0,1), (2,3), (4,5) … Each pair shares the same select value. For each pair: neither minterm present → <b>0</b>; both present → <b>1</b>; only the even one (x = 0) → <b>x′</b>; only the odd one (x = 1) → <b>x</b>.")
+ example("F(A, B, C) = Σm(1, 3, 5, 6) with a <b>4 : 1 MUX</b>, select S1 = A, S0 = B, data from C. "
          "Pair (0, 1) for AB = 00: only 1 present → I0 = <b>C</b>. Pair (2, 3) for AB = 01: only 3 → I1 = <b>C</b>. Pair (4, 5) for AB = 10: only 5 → I2 = <b>C</b>. Pair (6, 7) for AB = 11: only 6 (C = 0) → I3 = <b>C′</b>. "
          "Check: F = A′B′C + A′BC + AB′C + ABC′ = Σm(1, 3, 5, 6) ✓.", "Worked example 1: 3-variable function, 4:1 MUX")
+ example("Same F = Σm(1, 3, 5, 6) but select lines = <b>B, C</b> and the data variable is <b>A</b> (Mano's implementation-table method). "
          "Write the minterms in two rows: row A′ = 0 1 2 3, row A = 4 5 6 7. Circle 1, 3, 5, 6. "
          "Column BC = 00 (m0, m4): none → I0 = <b>0</b>. Column 01 (m1, m5): both → I1 = <b>1</b>. Column 10 (m2, m6): only m6 (A row) → I2 = <b>A</b>. Column 11 (m3, m7): only m3 (A′ row) → I3 = <b>A′</b>.", "Worked example 2: implementation table")
+ example("F(A, B, C, D) = Σm(0, 1, 3, 4, 8, 9, 15) with an <b>8 : 1 MUX</b>, select A, B, C, data from D. "
          "Pairs: (0,1) both → I0 = 1; (2,3) only 3 → I1 = D; (4,5) only 4 → I2 = D′; (6,7) none → I3 = 0; (8,9) both → I4 = 1; (10,11) none → I5 = 0; (12,13) none → I6 = 0; (14,15) only 15 → I7 = D. "
          "Answer: I0…I7 = <b>1, D, D′, 0, 1, 0, 0, D</b>.", "Worked example 3: 4-variable function, 8:1 MUX")
+ example("A 4:1 MUX has S1 = A, S0 = B and inputs I0 = C, I1 = C′, I2 = C′, I3 = C. What is F? "
          "F = A′B′C + A′BC′ + AB′C′ + ABC = Σm(1, 2, 4, 7) = <b>A ⊕ B ⊕ C</b> (odd parity, the full-adder sum).", "Worked example 4: find the function of a given MUX")
+ example("Two 2:1 MUXes in cascade. MUX 1: select B, I0 = 0, I1 = A → X = B′·0 + B·A = <b>AB</b>. MUX 2: select C, I0 = X, I1 = 1 → Y = C′·AB + C·1 = <b>AB + C</b> (since C′AB + C = AB + C).", "Worked example 5: cascaded MUXes")
+ h("MUX trees: building a big MUX from small ones")
+ p("To build an N : 1 MUX from k : 1 MUXes, put N/k MUXes in the first level, then N/k<sup>2</sup> in the next, and so on until one MUX remains. <b>Total = N/k + N/k<sup>2</sup> + … + 1</b> (round each level up). For 2:1 MUXes this is simply <b>N − 1</b>.")
+ table(["Build", "From", "Levels", "Count"],
  ["8 : 1", "2 : 1", "4 + 2 + 1", "<b>7</b>"],
  ["16 : 1", "2 : 1", "8 + 4 + 2 + 1", "<b>15</b>"],
  ["16 : 1", "4 : 1", "4 + 1", "<b>5</b>"],
  ["32 : 1", "4 : 1", "8 + 2 + 1 (last one uses 2 inputs)", "<b>11</b>"],
  ["32 : 1", "8 : 1", "4 + 1", "<b>5</b>"],
  ["64 : 1", "4 : 1", "16 + 4 + 1", "<b>21</b>"],
  ["256 : 1", "4 : 1", "64 + 16 + 4 + 1", "<b>85</b>"])
+ example("Build a 64 : 1 MUX from 4 : 1 MUXes. Level 1: 64 / 4 = 16 MUXes (each takes 4 data inputs; all get the 2 lowest select lines S1S0). Level 2: 16 / 4 = 4 MUXes (select S3S2). Level 3: 4 / 4 = 1 MUX (select S5S4). Total = 16 + 4 + 1 = <b>21</b>; select lines = log<sub>2</sub> 64 = <b>6</b>.", "Numerical: MUX tree")
+ h("Demultiplexer (DEMUX)")
+ table(["S1", "S0", "Y0", "Y1", "Y2", "Y3"],
  ["0", "0", "D", "0", "0", "0"], ["0", "1", "0", "D", "0", "0"], ["1", "0", "0", "0", "D", "0"], ["1", "1", "0", "0", "0", "D"])
+ ul("1 : 4 DEMUX: Y0 = S1′S0′D, Y1 = S1′S0D, Y2 = S1S0′D, Y3 = S1S0D. A 1 : 2<sup>n</sup> DEMUX has n select lines.",
     "A <b>decoder with an enable input is a demultiplexer</b>: feed the data into the enable pin and the select bits into the decoder inputs (see [[co-decoder]]). That is why ICs are sold as 'decoder/demultiplexer' (74138, 74139, 74154).",
     "DEMUX trees work like MUX trees: a 1 : 16 DEMUX needs 4 + 1 = <b>5</b> 1 : 4 DEMUXes, or 15 1 : 2 DEMUXes.",
     "Uses: <b>serial-to-parallel</b> conversion, sending one signal to many destinations, the receiving end of time-division multiplexing (TDM).")
+ table(["", "MUX", "DEMUX"],
  ["Inputs → outputs", "2<sup>n</sup> → 1 (many-to-one)", "1 → 2<sup>n</sup> (one-to-many)"],
  ["Also called", "Data selector", "Data distributor"],
  ["Conversion", "Parallel to serial", "Serial to parallel"],
  ["Used at", "Sender side of TDM", "Receiver side of TDM"])
+ trap("Number of <b>select lines = log<sub>2</sub>(number of data inputs)</b>, not the number of inputs. A 16 : 1 MUX has 4 select lines, 16 data inputs, 1 output. And an n-variable function needs only a <b>2<sup>n−1</sup> : 1</b> MUX (an 8 : 1 MUX for 4 variables), if the complement of a variable is available.")
+ trap("Building a 2<sup>n</sup> : 1 MUX from 2 : 1 MUXes needs <b>2<sup>n</sup> − 1</b> of them (an 8 : 1 needs 7, not 4 or 8).")
+ key("2<sup>n</sup> : 1 MUX: n select lines; data selector, parallel-to-serial; 2:1 MUX is functionally complete (with 0 and 1). Any n-variable function = one 2<sup>n−1</sup> : 1 MUX with data inputs 0, 1, x, x′. MUX tree count = N/k + N/k² + … + 1 (2:1 MUXes: N − 1); 16:1 from 4:1 = 5; 64:1 from 4:1 = 21. "
      "DEMUX: 1 → 2<sup>n</sup>, data distributor, serial-to-parallel; decoder + enable = DEMUX. XOR with 2:1 MUXes needs 2 (one for B′).", "Most likely to be asked")
)),

S("co-decoder", "Decoders, Encoders, Priority Encoders and 7-Segment Displays", (
plain("A <b>decoder</b> turns an n-bit binary code into <b>one active line out of 2<sup>n</sup></b>. Input 101 makes output line 5 go active and all others stay inactive. Each output is exactly one <b>minterm</b> of the inputs, so a decoder is a minterm generator.",
      "An <b>encoder</b> does the opposite: <b>one active input line out of 2<sup>n</sup></b> is turned into its n-bit code. A <b>priority encoder</b> is an encoder that still works when several inputs are active together: it reports only the highest-priority one.",
      analogy="A decoder is the lift panel in reverse: the lift controller receives the floor number 5 in binary and lights exactly one lamp, 'Floor 5'. An encoder is the panel of buttons: you press button 5 and it sends the binary code 101 to the controller. A priority encoder is a teacher who, when several students raise their hands, always picks the class monitor first.")
+ h("Decoder")
+ table(["E (enable)", "A1", "A0", "D0", "D1", "D2", "D3"],
  ["0", "x", "x", "0", "0", "0", "0"],
  ["1", "0", "0", "1", "0", "0", "0"],
  ["1", "0", "1", "0", "1", "0", "0"],
  ["1", "1", "0", "0", "0", "1", "0"],
  ["1", "1", "1", "0", "0", "0", "1"])
+ ul("n : 2<sup>n</sup> decoder: n inputs, 2<sup>n</sup> outputs; D<sub>i</sub> = minterm m<sub>i</sub> (D0 = A1′A0′, D1 = A1′A0, D2 = A1A0′, D3 = A1A0).",
     "Gates: 2<sup>n</sup> AND gates (n inputs each) + n NOT gates. A 3:8 decoder = 8 three-input ANDs + 3 NOTs.",
     "<b>Active-low</b> decoders (built with NAND gates, outputs marked with a bubble) make the selected output 0 and the rest 1; each output is then a <b>maxterm</b>. The <b>74138</b> 3:8 decoder has active-low outputs and three enables (G1 active-high, G2A and G2B active-low). 74139 = dual 2:4, 74154 = 4:16, 7442 = BCD-to-decimal (4:10).",
     "Uses: <b>memory address decoding</b> (choosing a chip, see [[co-memdevices]]), instruction decoding in the control unit, choosing an I/O device, driving displays.")
+ h("Building bigger decoders")
+ p("Use the enable inputs. The high-order address bits go to a 'top' decoder whose outputs enable the lower decoders; the low-order bits go to all the lower decoders together.")
+ table(["Build", "From", "How", "Count"],
  ["3 : 8", "2 : 4", "Two 2:4 decoders; A2 enables one directly and the other through a NOT (or a 1:2 decoder)", "<b>2</b> (+ 1 inverter)"],
  ["4 : 16", "3 : 8", "Two 3:8 decoders, A3 picks one (one inverter)", "<b>2</b> (+ 1 inverter)"],
  ["4 : 16", "2 : 4", "4 decoders for the outputs + 1 decoder driving their enables", "<b>5</b>"],
  ["5 : 32", "3 : 8 and 2 : 4", "Four 3:8 decoders + one 2:4 to enable them", "<b>4 + 1 = 5</b>"],
  ["6 : 64", "3 : 8", "8 + 1", "<b>9</b>"],
  ["6 : 64", "2 : 4", "16 + 4 + 1", "<b>21</b>"],
  ["8 : 256", "3 : 8", "32 + 4 + 1 (the top one uses only 4 outputs)", "<b>37</b>"])
+ example("Make a 4 : 16 decoder from 2 : 4 decoders with enable. Outputs needed = 16 → 16 / 4 = <b>4</b> decoders in the second level; all get A1A0. Their 4 enables come from <b>1</b> more 2 : 4 decoder driven by A3A2. Total = <b>5</b>.", "Numerical 1: decoder tree")
+ example("A 6 : 64 decoder from 2 : 4 decoders: 64/4 = 16, then 16/4 = 4, then 4/4 = 1 → 16 + 4 + 1 = <b>21</b>. From 3 : 8 decoders: 64/8 = 8, then 8/8 = 1 → <b>9</b>.", "Numerical 2: bigger tree")
+ h("Implementing functions with a decoder")
+ p("Since a decoder produces every minterm, <b>any function = decoder + an OR gate</b> that collects that function's minterms. With an active-low decoder use a <b>NAND</b> gate instead of OR. If a function has many minterms, use a <b>NOR</b> gate on the minterms it does <b>not</b> have (that gives F directly as the complement of F′).")
+ example("Full adder with one 3 : 8 decoder (inputs A, B, Cin): S = Σm(1, 2, 4, 7) → <b>4-input OR</b> of D1, D2, D4, D7. Cout = Σm(3, 5, 6, 7) → <b>4-input OR</b> of D3, D5, D6, D7. "
          "So: <b>one 3 : 8 decoder + two 4-input OR gates</b>. With the active-low 74138, use two 4-input NAND gates.", "Worked example: full adder from a decoder")
+ example("F(A, B, C) = Σm(0, 1, 2, 3, 4, 6) has 6 minterms. Its complement has only m5 and m7, so F = (D5 + D7)′: <b>one 2-input NOR gate</b> on outputs 5 and 7 instead of a 6-input OR.", "Worked example: fewer gate inputs")
+ h("Encoder")
+ ul("2<sup>n</sup> : n encoder: 2<sup>n</sup> inputs, n outputs. Assumes <b>only one input is 1</b> at a time.",
     "8 : 3 (octal-to-binary) encoder: <b>A2 = D4 + D5 + D6 + D7</b>, <b>A1 = D2 + D3 + D6 + D7</b>, <b>A0 = D1 + D3 + D5 + D7</b> — just 3 OR gates (4 inputs each). D0 is not connected anywhere.",
     "Problems: (1) if two inputs are 1 together (say D3 and D5), the output is 011 OR 101 = 111 — wrong; (2) the output 000 is the same for 'D0 active' and 'nothing active'. A priority encoder fixes both.",
     "Decimal-to-BCD encoder: 10 inputs, 4 outputs (IC 74147, which is a priority encoder).")
+ h("Priority encoder")
+ p("4 : 2 priority encoder, D3 has the highest priority. x = don't care. <b>V</b> (valid) = 1 when at least one input is active.")
+ table(["D0", "D1", "D2", "D3", "x", "y", "V"],
  ["0", "0", "0", "0", "x", "x", "<b>0</b>"],
  ["1", "0", "0", "0", "0", "0", "1"],
  ["x", "1", "0", "0", "0", "1", "1"],
  ["x", "x", "1", "0", "1", "0", "1"],
  ["x", "x", "x", "1", "1", "1", "1"])
+ ul("Equations (Mano): <b>x = D2 + D3</b>, <b>y = D3 + D1·D2′</b>, <b>V = D0 + D1 + D2 + D3</b>.",
     "<b>74148</b>: 8 : 3 priority encoder (active-low inputs and outputs, D7 highest), with enable-in, enable-out and group-select for cascading. <b>74147</b>: 10 : 4 (decimal-to-BCD) priority encoder.",
     "Uses: deciding which interrupt to serve first (see [[co-interrupts]]), keyboard encoders.")
+ example("An 8 : 3 priority encoder (D7 highest) gets D7…D0 = <b>0010 1100</b>, so D5, D3 and D2 are active. The highest active input is <b>D5</b>, so the output is <b>101</b> and V = 1. D3 and D2 are ignored.", "Numerical: priority encoder output")
+ trap("In a priority encoder the inputs of <b>lower</b> priority are don't-cares once a higher input is 1. If the question says D0 has the highest priority, reverse the logic: the lowest-numbered active input wins. Read which end has priority.")
+ h("7-segment display")
+ p("A 7-segment display has segments named <b>a</b> (top), <b>b</b> (top right), <b>c</b> (bottom right), <b>d</b> (bottom), <b>e</b> (bottom left), <b>f</b> (top left) and <b>g</b> (middle). A <b>BCD-to-7-segment decoder</b> takes a 4-bit BCD digit and turns on the right segments.")
+ table(["Digit", "Segments ON", "Count"],
  ["0", "a b c d e f", "6"], ["1", "b c", "2"], ["2", "a b d e g", "5"], ["3", "a b c d g", "5"], ["4", "b c f g", "4"],
  ["5", "a c d f g", "5"], ["6", "a c d e f g", "6"], ["7", "a b c", "3"], ["8", "a b c d e f g", "7"], ["9", "a b c d f g", "6"])
+ ul("<b>Common cathode (CC)</b>: all LED cathodes joined to ground; a segment lights when its input is <b>1</b> (active-high). Driver IC <b>7448</b>.",
     "<b>Common anode (CA)</b>: all anodes joined to +V; a segment lights when its input is <b>0</b> (active-low). Driver IC <b>7447</b>.",
     "Each segment is a 4-variable function with <b>don't cares for 10–15</b> (invalid BCD). Example: segment e is on for 0, 2, 6, 8 → e = Σm(0, 2, 6, 8) + d(10–15) = <b>B′D′ + CD′</b> (inputs ABCD, A = MSB).",
     "Some displays draw 6 without segment a, 7 with f, or 9 without d; the table above is the common form.")
+ trap("Decoder: n inputs → <b>2<sup>n</sup></b> outputs. Encoder: 2<sup>n</sup> inputs → <b>n</b> outputs. A BCD-to-decimal decoder is 4 : 10 (not 4 : 16) and a BCD-to-7-segment decoder has 4 inputs and 7 outputs.")
+ key("n:2<sup>n</sup> decoder = minterm generator; decoder + OR = any function (full adder = 3:8 decoder + two 4-input ORs). Decoder with enable = DEMUX. 4:16 from 2:4 = 5, from 3:8 = 2; 6:64 from 2:4 = 21. Active-low decoders (74138) need NAND gates. "
      "Encoder 2<sup>n</sup>:n (8:3: A2 = D4+D5+D6+D7 …) fails when two inputs are active; priority encoder gives the highest one plus a valid bit V (4:2: x = D2 + D3, y = D3 + D1D2′). 74148 = 8:3 priority encoder. "
      "7-segment: segments a–g; common cathode = active-high (7448), common anode = active-low (7447); digit 8 lights all 7, digit 1 lights b and c.", "Most likely to be asked")
)),

S("co-comparator", "Comparators, Parity Circuits, Code Converters and the ALU", (
plain("This section collects the other standard combinational blocks. A <b>magnitude comparator</b> tells whether A &gt; B, A = B or A &lt; B. A <b>parity generator</b> adds one extra bit so that errors can be detected, and a <b>parity checker</b> tests it. <b>Code converters</b> change one binary code into another (binary to Gray, BCD to excess-3). The <b>ALU</b> (arithmetic logic unit) is the calculator inside the CPU that joins an adder, logic gates and a multiplexer.",
      analogy="A comparator is a weighing balance: it tells you which side is heavier or whether they are equal, starting with the heaviest weights. A parity bit is like counting the pages of a parcel and writing 'even' or 'odd' on it — if one page goes missing on the way, the receiver notices.")
+ h("1-bit comparator")
+ table(["A", "B", "A &gt; B", "A = B", "A &lt; B"],
  ["0", "0", "0", "1", "0"], ["0", "1", "0", "0", "1"], ["1", "0", "1", "0", "0"], ["1", "1", "0", "1", "0"])
+ p("(A &gt; B) = <b>AB′</b>, (A &lt; B) = <b>A′B</b>, (A = B) = <b>A ⊙ B = (A ⊕ B)′</b> (XNOR). So equality is tested with XNOR gates.")
+ h("4-bit magnitude comparator (Mano; IC 7485)")
+ p("Let x<sub>i</sub> = A<sub>i</sub>B<sub>i</sub> + A<sub>i</sub>′B<sub>i</sub>′ (XNOR: 1 when bit i is equal). Compare from the most significant bit down — the first unequal bit decides.")
+ code("""(A = B) = x3·x2·x1·x0
(A > B) = A3·B3' + x3·A2·B2' + x3·x2·A1·B1' + x3·x2·x1·A0·B0'
(A < B) = A3'·B3 + x3·A2'·B2 + x3·x2·A1'·B1 + x3·x2·x1·A0'·B0""")
+ ul("The 7485 has three <b>cascading inputs</b> (A&gt;B, A=B, A&lt;B in) so two chips can compare 8-bit numbers: the low-order chip's outputs feed the high-order chip's cascading inputs.",
     "An n-bit comparator has 2n inputs, so its truth table has <b>2<sup>2n</sup></b> rows. A = B in <b>2<sup>n</sup></b> rows; A &gt; B and A &lt; B in <b>(2<sup>2n</sup> − 2<sup>n</sup>)/2</b> rows each. For 2 bits: 16 rows, equal 4, greater 6, less 6.",
     "Equality only (no greater/less): n XNOR gates + one n-input AND gate.")
+ example("A = 1011, B = 1001. Bit 3: 1 and 1 → x3 = 1. Bit 2: 0 and 0 → x2 = 1. Bit 1: A1 = 1, B1 = 0 → A1B1′ = 1, and x3x2 = 1, so the third term of (A &gt; B) is 1 → <b>A &gt; B</b> (11 &gt; 9 ✓). Bit 0 is never looked at.", "Worked example: 4-bit comparison")
+ example("How many rows of a 3-bit comparator's truth table give A &gt; B? Rows = 2<sup>6</sup> = 64; equal = 2<sup>3</sup> = 8; greater = (64 − 8)/2 = <b>28</b>.", "Numerical: counting rows")
+ h("Parity generator and checker")
+ p("A parity bit P makes the total number of 1s <b>even</b> (even parity) or <b>odd</b> (odd parity); see [[co-codes]]. XOR gives 1 when the number of 1s is odd, so XOR is the parity gate.")
+ ul("Even-parity generator for 3 data bits: <b>P = A ⊕ B ⊕ C</b>. Odd-parity generator: <b>P = (A ⊕ B ⊕ C)′</b>.",
     "Even-parity checker (data + P received): <b>C = A ⊕ B ⊕ C ⊕ P</b>. C = 0 → no error found; C = 1 → error.",
     "An n-bit parity generator needs <b>n − 1</b> two-input XOR gates. Arranged as a tree, the delay is ⌈log<sub>2</sub> n⌉ XOR delays (see [[co-comb-hazards]]).",
     "Parity detects any <b>odd number</b> of bit errors (1, 3, …) but <b>not an even number</b> (2, 4, …), and it cannot correct. ICs: 74180, <b>74280</b> (9-bit parity generator/checker).")
+ example("Data 1011 (three 1s). Even parity bit P = 1 ⊕ 0 ⊕ 1 ⊕ 1 = <b>1</b> → send 1011<b>1</b> (four 1s, even). "
          "Receiver gets 10111: XOR of all 5 bits = 0 → <b>no error</b>. If it gets 10011 (one bit flipped): XOR = 1 → <b>error detected</b>. If two bits flip (00011): XOR = 0 → error <b>missed</b>.", "Worked example: parity")
+ h("Code converters")
+ table(["Conversion", "Circuit", "Gates"],
  ["<b>Binary → Gray</b>", "G<sub>n−1</sub> = B<sub>n−1</sub>; G<sub>i</sub> = B<sub>i+1</sub> ⊕ B<sub>i</sub>", "n − 1 XOR gates"],
  ["<b>Gray → binary</b>", "B<sub>n−1</sub> = G<sub>n−1</sub>; B<sub>i</sub> = B<sub>i+1</sub> ⊕ G<sub>i</sub> (uses the binary bit just found)", "n − 1 XOR gates (in a chain)"],
  ["<b>BCD → excess-3</b>", "w = A + BC + BD, x = B′C + B′D + BC′D′, y = CD + C′D′, z = D′ (inputs ABCD; don't cares 10–15)", "Or simply a 4-bit adder adding 0011"],
  ["BCD → 7-segment", "7 functions of 4 variables with don't cares", "IC 7447 / 7448 ([[co-decoder]])"])
+ example("Binary 1011 → Gray: G3 = 1; G2 = 1 ⊕ 0 = 1; G1 = 0 ⊕ 1 = 1; G0 = 1 ⊕ 1 = 0 → <b>1110</b>. "
          "Gray 1101 → binary: B3 = 1; B2 = 1 ⊕ 1 = 0; B1 = 0 ⊕ 0 = 0; B0 = 0 ⊕ 1 = 1 → <b>1001</b>.", "Worked example: Gray conversion")
+ example("BCD 0101 (5) → excess-3 with the equations: A = 0, B = 1, C = 0, D = 1. w = 0 + 0 + 1 = 1; x = 0 + 0 + 0 = 0; y = 0 + 0 = 0; z = 0 → <b>1000</b> = 8 = 5 + 3 ✓.", "Worked example: BCD to excess-3")
+ h("ALU basics")
+ p("The <b>ALU</b> does arithmetic (add, subtract, increment, decrement) and logic (AND, OR, XOR, NOT) on two operands. <b>Function-select lines</b> choose the operation; a <b>mode</b> line chooses arithmetic or logic. It also sets the <b>status flags</b>.")
+ p("Mano's 4-bit arithmetic circuit: 4 full adders; each B input passes through a <b>4:1 MUX</b> whose select lines S1S0 choose B, B′, all 0s or all 1s as the adder's second input Y. With carry-in C<sub>in</sub> this gives 8 operations:")
+ table(["S1 S0", "Y input", "C<sub>in</sub> = 0", "C<sub>in</sub> = 1"],
  ["0 0", "B", "A + B (add)", "A + B + 1"],
  ["0 1", "B′", "A + B′ (subtract with borrow)", "<b>A + B′ + 1 = A − B</b> (subtract)"],
  ["1 0", "0000", "A (transfer)", "A + 1 (increment)"],
  ["1 1", "1111", "A − 1 (decrement)", "A (transfer)"])
+ ul("Logic part: AND, OR, XOR, NOT of A (and B) chosen by another 4:1 MUX; a final MUX (or mode bit) picks the arithmetic or the logic result.",
     "One <b>bit slice</b> of the ALU handles one bit; n slices make an n-bit ALU.",
     "Flags: <b>C</b> (carry out), <b>Z</b> (zero: NOR of all result bits), <b>S/N</b> (sign = MSB), <b>V</b> (overflow = C<sub>n</sub> ⊕ C<sub>n−1</sub>); see [[co-basic]].",
     "<b>74181</b>: classic 4-bit ALU with 4 select lines and a mode bit M — 16 logic functions + 16 arithmetic functions (32 in all).")
+ example("A = 0110 (6), B = 0011 (3), S1S0 = 01, C<sub>in</sub> = 1. Y = B′ = 1100. A + Y + 1 = 0110 + 1100 + 1 = <b>1 0011</b> → result <b>0011 = 3 = A − B</b>, carry 1 (no borrow). Z = 0, S = 0.", "Worked example: ALU operation")
+ trap("Equality uses <b>XNOR</b> (exclusive-NOR is the 'equivalence' gate); parity uses <b>XOR</b>. The comparator checks bits from the <b>MSB</b> downwards.")
+ key("1-bit comparator: A&gt;B = AB′, A&lt;B = A′B, A=B = XNOR. 4-bit (7485): A=B = x3x2x1x0, A&gt;B = A3B3′ + x3A2B2′ + x3x2A1B1′ + x3x2x1A0B0′; cascading inputs. n-bit table: 2<sup>2n</sup> rows, 2<sup>n</sup> equal. "
      "Parity: even P = XOR of data bits; n-bit generator = n−1 XOR gates; detects odd number of errors only (74280). Binary→Gray G<sub>i</sub> = B<sub>i+1</sub>⊕B<sub>i</sub>; Gray→binary B<sub>i</sub> = B<sub>i+1</sub>⊕G<sub>i</sub>; BCD→excess-3: add 0011. "
      "ALU: adder + MUX on B (B, B′, 0, 1) + C<sub>in</sub> → 8 arithmetic ops; A + B′ + 1 = A − B; flags C, Z, S, V; 74181 = 4-bit ALU, 32 functions.", "Most likely to be asked")
)),

S("co-comb-hazards", "Propagation Delay, Critical Path, Glitches and Hazards", (
plain("Real gates are not instant. Each gate takes a few nanoseconds to react — its <b>propagation delay</b>. When a signal reaches one gate by a short path and another gate by a long path, the two copies arrive at different times. For a moment the circuit sees a 'wrong' mix of old and new values and may output a short false pulse called a <b>glitch</b>. A circuit that <b>can</b> produce a glitch is said to have a <b>hazard</b>.",
      "The <b>critical path</b> is the slowest path from any input to any output. It decides how fast the circuit can work.",
      analogy="Two friends leave a cinema to meet at a café. One walks the short road, one takes the long road. Until the slow friend arrives, the waiter thinks only one person is coming and sets the wrong table for a few minutes. That wrong table is the glitch; the long road is the critical path.")
+ h("Delay terms")
+ table(["Term", "Meaning"],
  ["t<sub>PLH</sub>", "Delay when the output goes Low → High"],
  ["t<sub>PHL</sub>", "Delay when the output goes High → Low"],
  ["<b>t<sub>pd</sub></b> (propagation delay)", "Usually the average (t<sub>PLH</sub> + t<sub>PHL</sub>)/2, or the larger of the two (worst case) — say which. Typical values per family in [[co-logicfam]]"],
  ["<b>Critical path</b>", "Path with the largest total delay from an input to an output; total circuit delay = sum of gate delays on it"],
  ["Contamination (minimum) delay", "Shortest path delay; matters for hold-time checks ([[co-ff]])"],
  ["Gate levels", "Two-level SOP/POS = 2 gate delays (3 if input complements must be made with NOT gates)"])
+ example("Circuit: X = AND(A, B) (5 ns); Y = NOT(C) (2 ns); Z = OR(X, Y) (5 ns); F = XOR(Z, D) (8 ns). "
          "Paths: A or B → AND → OR → XOR = 5 + 5 + 8 = <b>18 ns</b>; C → NOT → OR → XOR = 2 + 5 + 8 = 15 ns; D → XOR = 8 ns. "
          "Critical path = A/B → AND → OR → XOR = <b>18 ns</b>. Fastest the inputs can change and still give a settled output each time: 1 / 18 ns ≈ <b>55.6 MHz</b>.", "Numerical 1: critical path")
+ example("An 8-input XOR (parity) made from 2-input XOR gates, each 10 ns. As a <b>chain</b> (each gate adds one more input): 7 gates in series → <b>70 ns</b>. As a <b>balanced tree</b>: ⌈log<sub>2</sub> 8⌉ = 3 levels → <b>30 ns</b>. Both use 7 gates. For 16 inputs: chain 150 ns, tree 40 ns.", "Numerical 2: chain vs tree")
+ example("In a 4-bit ripple adder (see [[co-adders]]) each full adder has carry delay 20 ns and sum delay 30 ns. The critical path is the carry chain into the last stage plus its sum: 3 × 20 + 30 = <b>90 ns</b>.", "Numerical 3: the adder critical path")
+ GLITCH_SVG
+ h("Types of hazards")
+ table(["Hazard", "What should happen", "What happens instead", "Typical in"],
  ["<b>Static-1</b>", "Output stays at 1", "Output dips 1 → <b>0</b> → 1 briefly", "AND–OR (SOP) circuits"],
  ["<b>Static-0</b>", "Output stays at 0", "Output jumps 0 → <b>1</b> → 0 briefly", "OR–AND (POS) circuits"],
  ["<b>Dynamic</b>", "Output changes once (0 → 1 or 1 → 0)", "Output changes 3 or more times (0 → 1 → 0 → 1)", "Multi-level circuits where one input reaches the output by 3 or more paths of different delays"],
  ["Essential", "—", "Wrong next state", "Asynchronous sequential circuits (delay in the feedback); cannot be removed by adding terms — needs delay elements"])
+ ul("A <b>logic hazard</b> comes from the way the circuit is built and can be removed by adding gates. A <b>function hazard</b> happens when two or more inputs change at the same time; it cannot be removed by logic, only by not sampling the output until it has settled (a clock).",
     "A two-level circuit that is free of static hazards is also free of dynamic hazards.")
+ h("Finding and removing a static-1 hazard (K-map method)")
+ ol("Draw the minimal SOP groups on the K-map ([[co-kmap]]).",
     "Look for two <b>adjacent 1-cells</b> that are covered by <b>different groups</b> with no single group covering both. Moving between those cells changes one variable — that change can cause a 0-glitch.",
     "Add a <b>redundant group</b> (the consensus term) that covers both cells. The function does not change, but the hazard goes.")
+ p("Rule: a two-level SOP that contains <b>all its prime implicants</b> is free of static-1 hazards for single-input changes. For POS, add the redundant sum term to remove a static-0 hazard.")
+ example("F = AB + A′C. When B = C = 1, F = A + A′ = 1 should stay 1 while A changes. Take NOT = 10 ns, AND = 5 ns, OR = 5 ns, and let A fall 1 → 0 at t = 0. "
          "AB falls at 5 ns; A′ rises only at 10 ns, so A′C rises at 15 ns. Between them neither AND gate is 1, so the OR output drops to <b>0 from 10 ns to 20 ns</b> — a 10 ns static-1 glitch. "
          "<b>Fix</b>: add the consensus term BC: F = AB + A′C + <b>BC</b>. With B = C = 1 the BC gate holds the output at 1 all the time — glitch gone. (Simulated: the fixed circuit never changes.)", "Worked example 1: static-1 hazard and its cure")
+ example("F(A, B, C) = Σm(1, 3, 6, 7). Minimal SOP = <b>A′C + AB</b>. Cells m3 (011) and m7 (111) are adjacent and both 1, but m3 is in A′C and m7 in AB — different groups. So a static-1 hazard exists when B = C = 1 and A changes. "
          "Hazard-free form: <b>A′C + AB + BC</b> (BC covers m3 and m7).", "Worked example 2: spotting the hazard on a K-map")
+ example("F = (A + B)(A′ + C). With B = C = 0, F = A·A′ = 0 should stay 0. Same delays, A rises at t = 0: A + B rises at 5 ns, A′ + C falls only at 15 ns, so the AND output is <b>1 from 10 ns to 20 ns</b> — a static-0 glitch. "
          "Fix: add the sum term <b>(B + C)</b>: F = (A + B)(A′ + C)(B + C).", "Worked example 3: static-0 hazard in POS")
+ example("A signal A drives both inputs of an AND gate, one input directly and one through a NOT gate (F = A·A′). NOT delay 10 ns, AND delay 5 ns, A rises at t = 0. "
          "Both AND inputs are 1 from 0 to 10 ns, so F = 1 from <b>5 ns to 15 ns</b>: a <b>10 ns</b> pulse (see the figure). Engineers sometimes use exactly this trick to make a short pulse on purpose (an edge detector).", "Worked example 4: glitch width")
+ h("Why synchronous design hides glitches")
+ p("In a clocked (synchronous) system, flip-flops only sample a combinational output at the clock edge. If the clock period is longer than the critical path (plus flip-flop overheads, see [[co-ff]]), every glitch has died away before the sample is taken, so hazards do no harm. Hazards matter when the output drives something that reacts at once: an asynchronous circuit, a clock or reset input, or the decoding of a ripple counter's outputs ([[co-counters]]).")
+ trap("Static-<b>1</b> hazard = output should stay at <b>1</b> but momentarily goes to 0 (happens in SOP). Static-<b>0</b> = should stay 0 but momentarily goes to 1 (POS). The number names the <b>correct</b> steady value, not the glitch.")
+ trap("Removing a hazard means <b>adding</b> a redundant (consensus) term — the circuit is no longer minimal. The minimal circuit is the one with the hazard.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-comb">PYQs on combinational circuits</a>.')
+ key("t<sub>pd</sub> = average of t<sub>PLH</sub> and t<sub>PHL</sub>; critical path = longest input-to-output delay; f<sub>max</sub> = 1 / critical-path delay. n-input XOR tree = ⌈log<sub>2</sub> n⌉ levels, chain = n − 1. "
      "Glitch = short false pulse from unequal path delays. Static-1 (should stay 1, dips to 0; SOP), static-0 (should stay 0, rises to 1; POS), dynamic (changes 3+ times; multi-level), essential (asynchronous sequential). "
      "Cure static hazards by adding the consensus term covering adjacent cells in different groups (AB + A′C → add BC). SOP with all prime implicants is static-1-hazard-free. Clocked design hides glitches.", "Most likely to be asked")
)),
]
