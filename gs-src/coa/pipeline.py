from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 6 — Computer Arithmetic, Pipelining and Performance"
NAV = "Arithmetic &amp; Pipelining"

BOOTH_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 300" role="img" aria-label="Flowchart of Booth's algorithm. Start with A equal to 0, Q minus 1 equal to 0 and count equal to n. Look at Q0 and Q minus 1. If they are 1 0, A becomes A minus M. If they are 0 1, A becomes A plus M. If 0 0 or 1 1, do nothing. Then arithmetic shift right A, Q and Q minus 1 together and decrease count. If count is 0, stop: the product is in A and Q. Otherwise repeat.">
  <rect class="d-box" x="15" y="80" width="140" height="64" rx="8"/>
  <text class="d-label" x="85" y="100" text-anchor="middle">Start</text>
  <text class="d-sub" x="85" y="118" text-anchor="middle">A ← 0, Q-1 ← 0</text>
  <text class="d-sub" x="85" y="134" text-anchor="middle">count ← n</text>
  <path class="d-line" d="M155 112H172"/><path class="d-arrow" d="M180 112l-8-4v8z"/>
  <path class="d-fill-accent" d="M240 72L300 112L240 152L180 112z"/><path class="d-box-accent" d="M240 72L300 112L240 152L180 112z"/>
  <text class="d-accent-text" x="240" y="116" text-anchor="middle">Q0, Q-1 ?</text>
  <path class="d-line" d="M240 72V40H334"/><path class="d-arrow" d="M340 40l-8-4v8z"/>
  <text class="d-accent-text" x="290" y="33" text-anchor="middle">1 0</text>
  <rect class="d-box" x="340" y="20" width="150" height="40" rx="6"/>
  <text class="d-mono" x="415" y="45" text-anchor="middle">A ← A − M</text>
  <path class="d-line" d="M240 152V184H334"/><path class="d-arrow" d="M340 184l-8-4v8z"/>
  <text class="d-accent-text" x="290" y="177" text-anchor="middle">0 1</text>
  <rect class="d-box" x="340" y="164" width="150" height="40" rx="6"/>
  <text class="d-mono" x="415" y="189" text-anchor="middle">A ← A + M</text>
  <path class="d-line" d="M300 112H524"/><path class="d-arrow" d="M530 112l-8-4v8z"/>
  <text class="d-sub" x="415" y="106" text-anchor="middle">0 0 or 1 1: nothing</text>
  <path class="d-line" d="M490 40H555V78"/><path class="d-arrow" d="M555 84l-4-8h8z"/>
  <path class="d-line" d="M490 184H555V146"/><path class="d-arrow" d="M555 140l-4 8h8z"/>
  <rect class="d-box" x="530" y="84" width="210" height="56" rx="8"/>
  <text class="d-label" x="635" y="102" text-anchor="middle">Arithmetic shift right</text>
  <text class="d-sub" x="635" y="118" text-anchor="middle">A, Q, Q-1 together (sign kept)</text>
  <text class="d-sub" x="635" y="133" text-anchor="middle">count ← count − 1</text>
  <path class="d-line" d="M680 140V174"/><path class="d-arrow" d="M680 180l-4-8h8z"/>
  <path class="d-box" d="M680 180L730 215L680 250L630 215z"/>
  <text class="d-sub" x="680" y="219" text-anchor="middle">count = 0?</text>
  <path class="d-line" d="M680 250V270H608"/><path class="d-arrow" d="M600 270l8-4v8z"/>
  <text class="d-sub" x="694" y="264">yes</text>
  <rect class="d-fill-accent" x="380" y="250" width="220" height="42" rx="8"/><rect class="d-box-accent" x="380" y="250" width="220" height="42" rx="8"/>
  <text class="d-accent-text" x="490" y="267" text-anchor="middle">End</text>
  <text class="d-sub" x="490" y="284" text-anchor="middle">product = A : Q (2n bits)</text>
  <path class="d-dash" d="M730 215H750V10H168V104"/><path class="d-arrow" d="M168 112l-4-8h8z"/>
  <text class="d-sub" x="738" y="206" text-anchor="middle">no</text>
</svg>
<figcaption>Booth's algorithm for signed (2's complement) multiplication. M = multiplicand, Q = multiplier, A = accumulator (starts at 0), Q<sub>−1</sub> = one extra bit to the right of Q. Look at the pair (Q<sub>0</sub>, Q<sub>−1</sub>): <b>10 → subtract M, 01 → add M</b>, 00 or 11 → nothing; then shift A, Q, Q<sub>−1</sub> right arithmetically. Repeat n times.</figcaption>
</figure>
"""

SPACETIME_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 228" role="img" aria-label="Space-time diagram of an ideal five-stage pipeline with stages IF, ID, EX, MEM and WB. Instruction 1 occupies cycles 1 to 5, instruction 2 cycles 2 to 6, instruction 3 cycles 3 to 7 and instruction 4 cycles 4 to 8. Four instructions finish in 8 cycles instead of 20.">
  <text class="d-label" x="380" y="22" text-anchor="middle">Ideal 5-stage pipeline: 4 instructions finish in k + n − 1 = 5 + 4 − 1 = 8 cycles</text>
  <text class="d-sub" x="60" y="46" text-anchor="middle">cycle →</text>
  <text class="d-mono" x="149" y="46" text-anchor="middle">1</text>
  <text class="d-mono" x="227" y="46" text-anchor="middle">2</text>
  <text class="d-mono" x="305" y="46" text-anchor="middle">3</text>
  <text class="d-mono" x="383" y="46" text-anchor="middle">4</text>
  <text class="d-mono" x="461" y="46" text-anchor="middle">5</text>
  <text class="d-mono" x="539" y="46" text-anchor="middle">6</text>
  <text class="d-mono" x="617" y="46" text-anchor="middle">7</text>
  <text class="d-mono" x="695" y="46" text-anchor="middle">8</text>
  <text class="d-label" x="60" y="76" text-anchor="middle">I1</text>
  <rect class="d-box" x="112" y="56" width="74" height="30" rx="4"/><text class="d-mono" x="149" y="76" text-anchor="middle">IF</text>
  <rect class="d-box" x="190" y="56" width="74" height="30" rx="4"/><text class="d-mono" x="227" y="76" text-anchor="middle">ID</text>
  <rect class="d-box" x="268" y="56" width="74" height="30" rx="4"/><text class="d-mono" x="305" y="76" text-anchor="middle">EX</text>
  <rect class="d-box" x="346" y="56" width="74" height="30" rx="4"/><text class="d-mono" x="383" y="76" text-anchor="middle">MEM</text>
  <rect class="d-fill-accent" x="424" y="56" width="74" height="30" rx="4"/><rect class="d-box-accent" x="424" y="56" width="74" height="30" rx="4"/><text class="d-accent-text" x="461" y="76" text-anchor="middle">WB</text>
  <text class="d-label" x="60" y="112" text-anchor="middle">I2</text>
  <rect class="d-box" x="190" y="92" width="74" height="30" rx="4"/><text class="d-mono" x="227" y="112" text-anchor="middle">IF</text>
  <rect class="d-box" x="268" y="92" width="74" height="30" rx="4"/><text class="d-mono" x="305" y="112" text-anchor="middle">ID</text>
  <rect class="d-box" x="346" y="92" width="74" height="30" rx="4"/><text class="d-mono" x="383" y="112" text-anchor="middle">EX</text>
  <rect class="d-box" x="424" y="92" width="74" height="30" rx="4"/><text class="d-mono" x="461" y="112" text-anchor="middle">MEM</text>
  <rect class="d-fill-accent" x="502" y="92" width="74" height="30" rx="4"/><rect class="d-box-accent" x="502" y="92" width="74" height="30" rx="4"/><text class="d-accent-text" x="539" y="112" text-anchor="middle">WB</text>
  <text class="d-label" x="60" y="148" text-anchor="middle">I3</text>
  <rect class="d-box" x="268" y="128" width="74" height="30" rx="4"/><text class="d-mono" x="305" y="148" text-anchor="middle">IF</text>
  <rect class="d-box" x="346" y="128" width="74" height="30" rx="4"/><text class="d-mono" x="383" y="148" text-anchor="middle">ID</text>
  <rect class="d-box" x="424" y="128" width="74" height="30" rx="4"/><text class="d-mono" x="461" y="148" text-anchor="middle">EX</text>
  <rect class="d-box" x="502" y="128" width="74" height="30" rx="4"/><text class="d-mono" x="539" y="148" text-anchor="middle">MEM</text>
  <rect class="d-fill-accent" x="580" y="128" width="74" height="30" rx="4"/><rect class="d-box-accent" x="580" y="128" width="74" height="30" rx="4"/><text class="d-accent-text" x="617" y="148" text-anchor="middle">WB</text>
  <text class="d-label" x="60" y="184" text-anchor="middle">I4</text>
  <rect class="d-box" x="346" y="164" width="74" height="30" rx="4"/><text class="d-mono" x="383" y="184" text-anchor="middle">IF</text>
  <rect class="d-box" x="424" y="164" width="74" height="30" rx="4"/><text class="d-mono" x="461" y="184" text-anchor="middle">ID</text>
  <rect class="d-box" x="502" y="164" width="74" height="30" rx="4"/><text class="d-mono" x="539" y="184" text-anchor="middle">EX</text>
  <rect class="d-box" x="580" y="164" width="74" height="30" rx="4"/><text class="d-mono" x="617" y="184" text-anchor="middle">MEM</text>
  <rect class="d-fill-accent" x="658" y="164" width="74" height="30" rx="4"/><rect class="d-box-accent" x="658" y="164" width="74" height="30" rx="4"/><text class="d-accent-text" x="695" y="184" text-anchor="middle">WB</text>
  <text class="d-sub" x="380" y="216" text-anchor="middle">Cycles 1–4 fill the pipeline; from cycle 5 one instruction completes (WB) every cycle. Without pipelining: 4 × 5 = 20 cycles.</text>
</svg>
<figcaption>Space–time diagram: rows are instructions, columns are clock cycles. Each new instruction starts one cycle after the previous one, so the diagram is a staircase. The first instruction needs k cycles; every later one adds just 1 cycle.</figcaption>
</figure>
"""

STALL_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 305" role="img" aria-label="Two space-time diagrams for ADD R1,R2,R3 followed by SUB R4,R1,R5 and AND R6,R7,R8. Without forwarding, SUB must wait two stall cycles until ADD writes R1 in cycle 5, and AND is held back too, so the three instructions take 9 cycles. With forwarding, the ADD result goes from the end of its EX stage straight into the EX stage of SUB, there are no stalls, and the three instructions take 7 cycles.">
  <text class="d-label" x="20" y="18">Without forwarding: SUB waits until ADD writes R1 in cycle 5 → 2 stalls, 9 cycles</text>
  <text class="d-mono" x="182" y="38" text-anchor="middle">1</text>
  <text class="d-mono" x="246" y="38" text-anchor="middle">2</text>
  <text class="d-mono" x="310" y="38" text-anchor="middle">3</text>
  <text class="d-mono" x="374" y="38" text-anchor="middle">4</text>
  <text class="d-mono" x="438" y="38" text-anchor="middle">5</text>
  <text class="d-mono" x="502" y="38" text-anchor="middle">6</text>
  <text class="d-mono" x="566" y="38" text-anchor="middle">7</text>
  <text class="d-mono" x="630" y="38" text-anchor="middle">8</text>
  <text class="d-mono" x="694" y="38" text-anchor="middle">9</text>
  <text class="d-mono" x="20" y="65">ADD R1,R2,R3</text>
  <rect class="d-box" x="152" y="46" width="60" height="28" rx="4"/><text class="d-mono" x="182" y="64" text-anchor="middle">IF</text>
  <rect class="d-box" x="216" y="46" width="60" height="28" rx="4"/><text class="d-mono" x="246" y="64" text-anchor="middle">ID</text>
  <rect class="d-box" x="280" y="46" width="60" height="28" rx="4"/><text class="d-mono" x="310" y="64" text-anchor="middle">EX</text>
  <rect class="d-box" x="344" y="46" width="60" height="28" rx="4"/><text class="d-mono" x="374" y="64" text-anchor="middle">MEM</text>
  <rect class="d-fill-accent" x="408" y="46" width="60" height="28" rx="4"/><rect class="d-box-accent" x="408" y="46" width="60" height="28" rx="4"/><text class="d-accent-text" x="438" y="64" text-anchor="middle">WB</text>
  <text class="d-mono" x="20" y="99">SUB R4,R1,R5</text>
  <rect class="d-box" x="216" y="80" width="60" height="28" rx="4"/><text class="d-mono" x="246" y="98" text-anchor="middle">IF</text>
  <rect class="d-box" x="280" y="80" width="60" height="28" rx="4"/><text class="d-mono" x="310" y="98" text-anchor="middle">ID</text>
  <rect class="d-dash" x="344" y="80" width="60" height="28" rx="4"/><text class="d-sub" x="374" y="98" text-anchor="middle">stall</text>
  <rect class="d-dash" x="408" y="80" width="60" height="28" rx="4"/><text class="d-sub" x="438" y="98" text-anchor="middle">stall</text>
  <rect class="d-fill-accent" x="472" y="80" width="60" height="28" rx="4"/><rect class="d-box-accent" x="472" y="80" width="60" height="28" rx="4"/><text class="d-accent-text" x="502" y="98" text-anchor="middle">EX</text>
  <rect class="d-box" x="536" y="80" width="60" height="28" rx="4"/><text class="d-mono" x="566" y="98" text-anchor="middle">MEM</text>
  <rect class="d-box" x="600" y="80" width="60" height="28" rx="4"/><text class="d-mono" x="630" y="98" text-anchor="middle">WB</text>
  <text class="d-mono" x="20" y="133">AND R6,R7,R8</text>
  <rect class="d-box" x="280" y="114" width="60" height="28" rx="4"/><text class="d-mono" x="310" y="132" text-anchor="middle">IF</text>
  <rect class="d-dash" x="344" y="114" width="60" height="28" rx="4"/><text class="d-sub" x="374" y="132" text-anchor="middle">stall</text>
  <rect class="d-dash" x="408" y="114" width="60" height="28" rx="4"/><text class="d-sub" x="438" y="132" text-anchor="middle">stall</text>
  <rect class="d-box" x="472" y="114" width="60" height="28" rx="4"/><text class="d-mono" x="502" y="132" text-anchor="middle">ID</text>
  <rect class="d-box" x="536" y="114" width="60" height="28" rx="4"/><text class="d-mono" x="566" y="132" text-anchor="middle">EX</text>
  <rect class="d-box" x="600" y="114" width="60" height="28" rx="4"/><text class="d-mono" x="630" y="132" text-anchor="middle">MEM</text>
  <rect class="d-box" x="664" y="114" width="60" height="28" rx="4"/><text class="d-mono" x="694" y="132" text-anchor="middle">WB</text>
  <text class="d-accent-text" x="20" y="170">With forwarding: the ALU result of ADD goes straight into SUB's EX → no stall, 7 cycles</text>
  <text class="d-mono" x="182" y="190" text-anchor="middle">1</text>
  <text class="d-mono" x="246" y="190" text-anchor="middle">2</text>
  <text class="d-mono" x="310" y="190" text-anchor="middle">3</text>
  <text class="d-mono" x="374" y="190" text-anchor="middle">4</text>
  <text class="d-mono" x="438" y="190" text-anchor="middle">5</text>
  <text class="d-mono" x="502" y="190" text-anchor="middle">6</text>
  <text class="d-mono" x="566" y="190" text-anchor="middle">7</text>
  <text class="d-mono" x="630" y="190" text-anchor="middle">8</text>
  <text class="d-mono" x="694" y="190" text-anchor="middle">9</text>
  <text class="d-mono" x="20" y="217">ADD R1,R2,R3</text>
  <rect class="d-box" x="152" y="198" width="60" height="28" rx="4"/><text class="d-mono" x="182" y="216" text-anchor="middle">IF</text>
  <rect class="d-box" x="216" y="198" width="60" height="28" rx="4"/><text class="d-mono" x="246" y="216" text-anchor="middle">ID</text>
  <rect class="d-fill-accent" x="280" y="198" width="60" height="28" rx="4"/><rect class="d-box-accent" x="280" y="198" width="60" height="28" rx="4"/><text class="d-accent-text" x="310" y="216" text-anchor="middle">EX</text>
  <rect class="d-box" x="344" y="198" width="60" height="28" rx="4"/><text class="d-mono" x="374" y="216" text-anchor="middle">MEM</text>
  <rect class="d-box" x="408" y="198" width="60" height="28" rx="4"/><text class="d-mono" x="438" y="216" text-anchor="middle">WB</text>
  <text class="d-mono" x="20" y="251">SUB R4,R1,R5</text>
  <rect class="d-box" x="216" y="232" width="60" height="28" rx="4"/><text class="d-mono" x="246" y="250" text-anchor="middle">IF</text>
  <rect class="d-box" x="280" y="232" width="60" height="28" rx="4"/><text class="d-mono" x="310" y="250" text-anchor="middle">ID</text>
  <rect class="d-fill-accent" x="344" y="232" width="60" height="28" rx="4"/><rect class="d-box-accent" x="344" y="232" width="60" height="28" rx="4"/><text class="d-accent-text" x="374" y="250" text-anchor="middle">EX</text>
  <rect class="d-box" x="408" y="232" width="60" height="28" rx="4"/><text class="d-mono" x="438" y="250" text-anchor="middle">MEM</text>
  <rect class="d-box" x="472" y="232" width="60" height="28" rx="4"/><text class="d-mono" x="502" y="250" text-anchor="middle">WB</text>
  <text class="d-mono" x="20" y="285">AND R6,R7,R8</text>
  <rect class="d-box" x="280" y="266" width="60" height="28" rx="4"/><text class="d-mono" x="310" y="284" text-anchor="middle">IF</text>
  <rect class="d-box" x="344" y="266" width="60" height="28" rx="4"/><text class="d-mono" x="374" y="284" text-anchor="middle">ID</text>
  <rect class="d-box" x="408" y="266" width="60" height="28" rx="4"/><text class="d-mono" x="438" y="284" text-anchor="middle">EX</text>
  <rect class="d-box" x="472" y="266" width="60" height="28" rx="4"/><text class="d-mono" x="502" y="284" text-anchor="middle">MEM</text>
  <rect class="d-box" x="536" y="266" width="60" height="28" rx="4"/><text class="d-mono" x="566" y="284" text-anchor="middle">WB</text>
  <path class="d-line-accent" d="M330 226L352 238"/>
  <path class="d-arrow-accent" d="M358.0 241.3L349.1 241.0L352.9 234.0z"/>
</svg>
<figcaption>A RAW data hazard in the 5-stage pipeline. Without forwarding (register file written in the first half of a cycle and read in the second half), SUB stays in ID until cycle 5: <b>2 stall cycles</b>, and the instruction behind it is held up too. With <b>operand forwarding</b> (accent arrow) the result reaches SUB's EX stage just in time: <b>no stall</b>.</figcaption>
</figure>
"""

SECTIONS = [

S("co-alualgo", "Computer Arithmetic: Booth's Multiplication, Division Algorithms and Floating-Point Operations", (
plain("The ALU multiplies the same way you do long multiplication on paper, but in binary: for each bit of the multiplier, <b>add</b> the multiplicand if the bit is 1, then <b>shift</b>. Division is long division: <b>shift</b>, try to <b>subtract</b> the divisor, and write 1 in the quotient if it fitted, 0 if it did not.",
      "<b>Booth's algorithm</b> is a clever multiplication method for signed (2's complement) numbers: instead of adding for every 1 bit, it subtracts once at the start of a run of 1s and adds once at the end. For floating-point numbers (see [[co-float]]) the steps are different: line up the exponents before adding; add the exponents when multiplying.",
      analogy="To pay ₹99 at a shop you would not count out nine ₹10 notes and nine ₹1 coins — you hand over ₹100 and take ₹1 back. Booth's algorithm does exactly this with a run of 1s: 0111 1100 is treated as 1000 0000 minus 0000 0100 — one subtraction and one addition instead of five additions.")
+ h("Unsigned shift-and-add multiplication")
+ p("Registers: <b>M</b> = multiplicand, <b>Q</b> = multiplier, <b>A</b> = accumulator (starts at 0), <b>C</b> = carry bit. Repeat n times: if Q<sub>0</sub> = 1, A ← A + M (carry into C); then shift C, A, Q right by one (logical). The 2n-bit product ends up in A : Q.")
+ example("13 × 11 with 4-bit registers: M = <code>1101</code>, Q = <code>1011</code>.", "Worked example: shift-and-add (Stallings)")
+ table(["Step", "Q<sub>0</sub>", "Action", "C", "A", "Q"],
  ["Start", "", "", "0", "0000", "1011"],
  ["1", "1", "A ← A + M", "0", "1101", "1011"],
  ["", "", "shift right", "0", "0110", "1101"],
  ["2", "1", "A ← A + M", "1", "0011", "1101"],
  ["", "", "shift right", "0", "1001", "1110"],
  ["3", "0", "no add, shift right", "0", "0100", "1111"],
  ["4", "1", "A ← A + M", "1", "0001", "1111"],
  ["", "", "shift right", "0", "<b>1000</b>", "<b>1111</b>"])
+ p("Product = A : Q = <code>1000 1111</code> = <b>143</b> = 13 × 11. ✔ This method works only for unsigned numbers; for negative numbers use Booth's algorithm.")
+ h("Booth's algorithm (signed 2's complement multiplication)")
+ table(["Q<sub>0</sub>", "Q<sub>−1</sub>", "Meaning", "Action, then arithmetic shift right of A, Q, Q<sub>−1</sub>"],
  ["0", "0", "Middle of a run of 0s", "Nothing"],
  ["1", "0", "<b>Start</b> of a run of 1s", "<b>A ← A − M</b> (add the 2's complement of M)"],
  ["1", "1", "Middle of a run of 1s", "Nothing"],
  ["0", "1", "<b>End</b> of a run of 1s", "<b>A ← A + M</b>"])
+ BOOTH_SVG
+ ol("Set A = 0, Q<sub>−1</sub> = 0, put the multiplicand in M and the multiplier in Q. Count = n (number of bits).",
     "Look at Q<sub>0</sub> Q<sub>−1</sub> and add, subtract or do nothing as in the table.",
     "<b>Arithmetic</b> shift right A, Q, Q<sub>−1</sub> as one long register: the sign bit of A is copied, Q<sub>0</sub> moves into Q<sub>−1</sub>.",
     "Decrease the count; repeat until it reaches 0. The product (2n bits, 2's complement) is in A : Q.")
+ example("7 × 3, n = 4: M = <code>0111</code>, −M = <code>1001</code>, Q = <code>0011</code>.", "Worked example: Booth's algorithm, 7 × 3")
+ table(["Step", "Q<sub>0</sub> Q<sub>−1</sub>", "Action", "A", "Q", "Q<sub>−1</sub>"],
  ["Start", "", "", "0000", "0011", "0"],
  ["1", "1 0", "A ← A − M", "1001", "0011", "0"],
  ["", "", "ASR", "1100", "1001", "1"],
  ["2", "1 1", "nothing; ASR", "1110", "0100", "1"],
  ["3", "0 1", "A ← A + M", "0101", "0100", "1"],
  ["", "", "ASR", "0010", "1010", "0"],
  ["4", "0 0", "nothing; ASR", "<b>0001</b>", "<b>0101</b>", "0"])
+ p("Product = <code>0001 0101</code> = <b>+21</b>. ✔ (Two add/subtract operations.)")
+ example("5 × (−6), n = 4: M = <code>0101</code>, −M = <code>1011</code>, Q = −6 = <code>1010</code>.", "Worked example: Booth's algorithm with a negative multiplier")
+ table(["Step", "Q<sub>0</sub> Q<sub>−1</sub>", "Action", "A", "Q", "Q<sub>−1</sub>"],
  ["Start", "", "", "0000", "1010", "0"],
  ["1", "0 0", "nothing; ASR", "0000", "0101", "0"],
  ["2", "1 0", "A ← A − M", "1011", "0101", "0"],
  ["", "", "ASR", "1101", "1010", "1"],
  ["3", "0 1", "A ← A + M", "0010", "1010", "1"],
  ["", "", "ASR", "0001", "0101", "0"],
  ["4", "1 0", "A ← A − M", "1100", "0101", "0"],
  ["", "", "ASR", "<b>1110</b>", "<b>0010</b>", "1"])
+ p("Product = <code>1110 0010</code>. It is negative (MSB 1); its 2's complement is <code>0001 1110</code> = 30, so the product = <b>−30</b>. ✔ (Three add/subtract operations.)")
+ note("If the multiplicand is the most negative number (−8 in 4 bits), −M = +8 does not fit in 4 bits. Hamacher and Stallings avoid this by giving A (and M) one extra sign bit (n + 1 bits). Exam numericals normally avoid this case.")
+ h("Booth recoding: counting additions and subtractions")
+ p("Write the multiplier, put a 0 to its right (Q<sub>−1</sub>), and replace each bit by (bit on its right − the bit itself): pair <b>10 → −1</b>, <b>01 → +1</b>, 00 or 11 → 0. Each non-zero digit costs one addition or subtraction.")
+ table(["Multiplier", "Booth-recoded digits", "Add/sub operations", "Normal method (number of 1s)"],
  ["0011 (3)", "0 +1 0 −1", "2", "2"],
  ["0011 1100 (60)", "0 +1 0 0 0 −1 0 0", "<b>2</b>", "4"],
  ["0001 1110 (30)", "0 0 +1 0 0 0 −1 0", "2", "4"],
  ["0111 0110 (118)", "+1 0 0 −1 +1 0 −1 0", "4", "5"],
  ["0101 0101 (85)", "+1 −1 +1 −1 +1 −1 +1 −1", "<b>8</b> (worst case)", "4"])
+ ul("<b>Best case</b>: long runs of 1s (and of 0s) — few operations.",
     "<b>Worst case</b>: alternating bits <code>0101…</code> or <code>1010…</code> — an operation at <b>every</b> bit (n operations), worse than the plain method.",
     "Booth's algorithm treats positive and negative multipliers the same way — no sign correction step.")
+ h("Bit-pair (radix-4, modified Booth) recoding")
+ p("Group the multiplier bits in overlapping triples (b<sub>i+1</sub>, b<sub>i</sub>, b<sub>i−1</sub>), stepping 2 bits at a time, starting with an appended 0 on the right. Digit = −2·b<sub>i+1</sub> + b<sub>i</sub> + b<sub>i−1</sub>, a value in {−2, −1, 0, +1, +2}. Only <b>n/2 partial products</b> are needed — twice as fast.")
+ table(["Triple", "000", "001", "010", "011", "100", "101", "110", "111"],
  ["Digit", "0", "+1", "+1", "+2", "−2", "−1", "−1", "0"])
+ example("Multiplier <code>011010</code> (+26), with a 0 appended: triples from the right are (1 0 0) → −2, (1 0 1) → −1, (0 1 1) → +2. "
          "Value check: +2 × 4<sup>2</sup> − 1 × 4<sup>1</sup> − 2 × 4<sup>0</sup> = 32 − 4 − 2 = <b>26</b>. ✔ Three partial products instead of six.", "Worked example: bit-pair recoding")
+ h("Array multiplier")
+ ul("A <b>combinational</b> (no clock, no loop) multiplier: every partial-product bit a<sub>i</sub>b<sub>j</sub> is made by an <b>AND gate</b>, and rows of adders add them.",
     "Mano's rule: a <b>j-bit</b> multiplier and a <b>k-bit</b> multiplicand need <b>j × k AND gates</b> and <b>(j − 1) adders of k bits</b>, giving a <b>(j + k)-bit</b> product.",
     "4 × 4 bits: 16 AND gates and three 4-bit adders (12 adder cells: 8 full adders + 4 half adders in the usual layout); 8-bit product. 4 × 3 bits (Mano's figure): 12 AND gates and two 4-bit adders; 7-bit product.",
     "Fast but large: hardware grows as n<sup>2</sup>; delay grows about linearly with n. <b>Wallace-tree</b> multipliers with <b>carry-save adders</b> cut the delay to about log n levels.")
+ h("Restoring division")
+ p("Registers: <b>A</b> (n + 1 bits, starts at 0, ends as the remainder), <b>Q</b> (dividend, ends as the quotient), <b>M</b> (divisor). Repeat n times:")
+ ol("Shift A : Q left by one bit.",
     "A ← A − M.",
     "If A is <b>negative</b> (sign bit 1): set Q<sub>0</sub> = 0 and <b>restore</b> A ← A + M. Otherwise set Q<sub>0</sub> = 1.")
+ example("11 ÷ 3, n = 4: Q = <code>1011</code>, M = <code>00011</code>, −M = <code>11101</code>, A = <code>00000</code>. (_ marks the empty Q<sub>0</sub> after the shift.)", "Worked example: restoring division")
+ table(["Step", "Shift left A, Q", "A ← A − M", "Sign", "Then", "A", "Q"],
  ["1", "00001, 011_", "11110", "−", "Q<sub>0</sub> = 0, restore", "00001", "0110"],
  ["2", "00010, 110_", "11111", "−", "Q<sub>0</sub> = 0, restore", "00010", "1100"],
  ["3", "00101, 100_", "00010", "+", "Q<sub>0</sub> = 1", "00010", "1001"],
  ["4", "00101, 001_", "00010", "+", "Q<sub>0</sub> = 1", "<b>00010</b>", "<b>0011</b>"])
+ p("Quotient Q = <code>0011</code> = <b>3</b>, remainder A = <code>00010</code> = <b>2</b>. ✔ (11 = 3 × 3 + 2.)")
+ h("Non-restoring division")
+ p("Restoring wastes an addition every time the subtraction 'fails'. Non-restoring skips the restore and fixes it in the next step, using the fact that (A + M) × 2 − M = 2A + M. Repeat n times:")
+ ol("If A ≥ 0: shift A : Q left, then <b>A ← A − M</b>. If A &lt; 0: shift A : Q left, then <b>A ← A + M</b>.",
     "If the new A ≥ 0, set Q<sub>0</sub> = 1; otherwise Q<sub>0</sub> = 0.",
     "After the last step, if A &lt; 0, do one <b>final restore</b> A ← A + M to get the true remainder.")
+ example("11 ÷ 3 again (M = <code>00011</code>).", "Worked example: non-restoring division")
+ table(["Step", "A before", "Shift left A, Q", "Operation", "New A", "Q<sub>0</sub>", "Q"],
  ["1", "00000 (≥ 0)", "00001, 011_", "A − M", "11110", "0", "0110"],
  ["2", "11110 (&lt; 0)", "11100, 110_", "A + M", "11111", "0", "1100"],
  ["3", "11111 (&lt; 0)", "11111, 100_", "A + M", "00010", "1", "1001"],
  ["4", "00010 (≥ 0)", "00101, 001_", "A − M", "<b>00010</b>", "1", "<b>0011</b>"])
+ p("A is positive at the end, so no final restore: Q = <b>3</b>, R = <b>2</b>. ✔ For 8 ÷ 3 the last A is <code>11111</code> (negative), so the final restore gives A = 11111 + 00011 = <code>00010</code>: Q = <b>2</b>, R = <b>2</b>.")
+ table(["", "Restoring", "Non-restoring"],
  ["Operations per step", "Subtract, and add back when negative", "Exactly one: add or subtract"],
  ["Worst case add/sub count (n bits)", "2n", "n (+ 1 final restore)"],
  ["Speed", "Slower", "Faster"],
  ["Final correction", "None needed", "Remainder may need one A ← A + M"])
+ h("Floating-point addition and subtraction")
+ ol("Check for zeros (if one operand is 0, the answer is the other).",
     "<b>Align</b>: shift the mantissa of the number with the <b>smaller exponent to the right</b> by the exponent difference.",
     "<b>Add or subtract</b> the mantissas.",
     "<b>Normalise</b>: shift the result so it is 1.xxx again, adjusting the exponent (right shift by 1 if it became 1x.xxx; left shifts if leading zeros appeared).",
     "<b>Round</b> to the available bits, and check exponent <b>overflow</b> or <b>underflow</b>.")
+ example("9.75 + 0.5625. 9.75 = 1001.11 = <b>1.00111 × 2<sup>3</sup></b>; 0.5625 = 0.1001 = <b>1.001 × 2<sup>−1</sup></b>.<br>"
          "Exponent difference = 3 − (−1) = 4: shift the smaller one right 4 places → 0.0001001 × 2<sup>3</sup>.<br>"
          "Add: 1.0011100 + 0.0001001 = <b>1.0100101 × 2<sup>3</sup></b> (already normalised) = 1010.0101 = <b>10.3125</b>. ✔", "Worked example: floating-point addition")
+ example("4 − 3.75 = 1.000 × 2<sup>2</sup> − 1.111 × 2<sup>1</sup>. Align: 1.111 × 2<sup>1</sup> = 0.1111 × 2<sup>2</sup>. Subtract: 1.0000 − 0.1111 = 0.0001 × 2<sup>2</sup>. "
          "Normalise by shifting <b>left 4</b> places: <b>1.0 × 2<sup>−2</sup></b> = 0.25. ✔ Subtracting nearly equal numbers can need many left shifts (and loses precision).", "Worked example: floating-point subtraction with normalisation")
+ h("Floating-point multiplication and division")
+ ol("Sign of result = XOR of the signs.",
     "<b>Add the exponents</b>. With biased exponents (IEEE 754 bias 127 for single precision), <b>subtract the bias once</b>: E = E<sub>1</sub> + E<sub>2</sub> − 127.",
     "<b>Multiply the mantissas</b> (1.m<sub>1</sub> × 1.m<sub>2</sub>, a result between 1 and 4).",
     "Normalise (if the product is ≥ 2, shift right one place and add 1 to the exponent), round, check overflow/underflow.",
     "Division: <b>subtract</b> the exponents and <b>add the bias back</b> (E = E<sub>1</sub> − E<sub>2</sub> + 127), divide the mantissas.")
+ example("(1.5 × 2<sup>3</sup>) × (1.25 × 2<sup>−2</sup>). Biased exponents: 3 + 127 = 130 and −2 + 127 = 125. New biased exponent = 130 + 125 − 127 = <b>128</b> (true exponent 1). Mantissa 1.5 × 1.25 = 1.875. Result = 1.875 × 2<sup>1</sup> = <b>3.75</b>. ✔ (12 × 0.3125 = 3.75.)<br>"
          "Normalisation case: (1.5 × 2<sup>1</sup>) × (1.5 × 2<sup>2</sup>) = 2.25 × 2<sup>3</sup> → shift right: <b>1.125 × 2<sup>4</sup></b> = 18. ✔ (3 × 6.)", "Worked example: floating-point multiplication")
+ trap("Booth's algorithm uses an <b>arithmetic</b> shift right (copy the sign bit), Q<sub>−1</sub> starts at <b>0</b>, and the pair is read as (Q<sub>0</sub>, Q<sub>−1</sub>): <b>10 = subtract</b>, <b>01 = add</b>. Its worst case is the <b>alternating</b> multiplier 0101…. In floating-point addition the <b>smaller</b> exponent's mantissa is shifted <b>right</b>. When multiplying biased exponents, subtract the bias <b>once</b>; when dividing, <b>add</b> it back. In non-restoring division, remember the possible final restore.")
+ key("Shift-and-add: n steps, add M when Q<sub>0</sub> = 1, shift C, A, Q right (13 × 11 = 143). <b>Booth</b> (signed): pair Q<sub>0</sub>Q<sub>−1</sub>: 10 → A − M, 01 → A + M, 00/11 → none; then arithmetic shift right; n steps; product in A : Q (7 × 3 = 0001 0101; 5 × −6 = 1110 0010). Recoding: 10 → −1, 01 → +1; best case runs of 1s, worst case alternating 0101 (n operations). Bit-pair recoding halves the partial products (digits 0, ±1, ±2). Array multiplier j × k: j·k AND gates, (j − 1) k-bit adders. Restoring division: shift, A − M, if negative Q<sub>0</sub> = 0 and restore, else Q<sub>0</sub> = 1. Non-restoring: A ≥ 0 → shift, A − M; A &lt; 0 → shift, A + M; final restore if A &lt; 0. FP add: align (smaller exponent shifts right), add, normalise, round. FP multiply: add exponents − bias, multiply mantissas, XOR signs, normalise.", "Most likely to be asked")
+ note("Real exam questions on number representation: <a href=\"cs-pyq.html#p-coa-number\">number-system and arithmetic PYQs</a>.")
)),

S("co-pipeline", "Pipelining: Space–Time Diagram, Speedup, Efficiency and Throughput", (
plain("<b>Pipelining</b> splits the work of one instruction into <b>stages</b> (fetch, decode, execute …) and lets different instructions occupy different stages at the same time, like an assembly line. One instruction still takes as long (or slightly longer), but a new instruction <b>finishes every clock cycle</b> once the pipeline is full. Pipelining improves <b>throughput</b>, not the time of a single instruction (its <b>latency</b>).",
      "Between stages sit <b>pipeline registers</b> (latches or buffers) that hold each stage's result for the next stage. The clock period must be long enough for the <b>slowest stage plus the latch delay</b>.",
      analogy="Doing laundry: washing takes 30 min, drying 30 min, folding 30 min. Doing four loads one after another takes 4 × 90 = 360 min. But you can put load 2 in the washer while load 1 is drying: then a load comes out every 30 min and all four finish in 90 + 3 × 30 = 180 min. Each load still takes 90 min — you just keep all three machines busy.")
+ h("Common instruction pipelines")
+ table(["Pipeline", "Stages"],
  ["<b>Classic 5-stage RISC</b> (MIPS, Patterson–Hennessy)", "<b>IF</b> instruction fetch → <b>ID</b> decode and register read → <b>EX</b> execute / address calculation → <b>MEM</b> data memory access → <b>WB</b> write back to register"],
  ["Mano 4-segment", "FI fetch instruction → DA decode and calculate address → FO fetch operand → EX execute"],
  ["Stallings 6-stage", "FI fetch → DI decode → CO calculate operands → FO fetch operands → EI execute → WO write operand"],
  ["Mano floating-point adder (arithmetic pipeline)", "Compare exponents → align mantissas → add/subtract → normalise"])
+ ul("<b>Instruction pipeline</b>: overlaps fetch, decode, execute of successive instructions. <b>Arithmetic pipeline</b>: overlaps the steps of an arithmetic operation (floating-point add, multiply) on a stream of data.",
     "<b>Linear</b> (each stage used once, in order) vs <b>non-linear</b> (feedback; analysed with reservation tables). <b>Synchronous</b> (common clock, latches) vs asynchronous (handshaking).",
     "An instruction pipeline behaves like a <b>FIFO</b> queue: instructions leave in the order they entered (8086 prefetch queue).")
+ SPACETIME_SVG
+ h("The formulas")
+ table(["Quantity", "Formula", "Notes"],
  ["Pipeline clock (cycle time) t<sub>p</sub>", "<b>max(stage delays) + latch delay</b>", "The slowest stage sets the pace"],
  ["Time for n instructions, k stages", "<b>(k + n − 1) × t<sub>p</sub></b>", "k cycles for the first, then 1 cycle per instruction"],
  ["Non-pipelined time", "n × t<sub>n</sub>", "t<sub>n</sub> = time for one instruction without pipelining (usually the <b>sum</b> of stage delays, no latches)"],
  ["<b>Speedup</b> S", "n·t<sub>n</sub> / ((k + n − 1)·t<sub>p</sub>)", "As n → ∞: <b>S → t<sub>n</sub> / t<sub>p</sub></b>"],
  ["Ideal speedup (equal stages, no latch delay, t<sub>n</sub> = k·t<sub>p</sub>)", "S = nk / (k + n − 1) → <b>k</b>", "Maximum speedup = number of stages"],
  ["<b>Efficiency</b> η", "S / k = <b>n / (k + n − 1)</b> (equal stages)", "Fraction of stage-slots doing useful work"],
  ["<b>Throughput</b>", "n / ((k + n − 1)·t<sub>p</sub>)", "Instructions per second; maximum = 1/t<sub>p</sub>"],
  ["Latency of one instruction", "k × t<sub>p</sub>", "Usually <b>larger</b> than the non-pipelined time"])
+ h("Numericals with equal stages")
+ example("<b>4 stages, 20 ns each</b>, no latch delay, <b>100 instructions</b>.<br>"
          "Non-pipelined: 100 × (4 × 20) = <b>8,000 ns</b>. Pipelined: (4 + 100 − 1) × 20 = 103 × 20 = <b>2,060 ns</b>.<br>"
          "Speedup = 8000 / 2060 = <b>3.88</b> (limit 4). Efficiency = 100 / 103 = <b>0.971</b> (97.1%). Throughput = 100 / 2060 ns = <b>48.5 MIPS</b> (limit 1/20 ns = 50 MIPS).", "Numerical: speedup, efficiency, throughput")
+ example("Mano: a non-pipelined unit takes t<sub>n</sub> = <b>50 ns</b> per task. A 4-segment pipeline has t<sub>p</sub> = <b>20 ns</b>. 100 tasks.<br>"
          "Pipelined: (4 + 99) × 20 = <b>2,060 ns</b>. Non-pipelined: 100 × 50 = <b>5,000 ns</b>. Speedup = 5000 / 2060 = <b>2.43</b>. Maximum speedup (n → ∞) = 50 / 20 = <b>2.5</b> — <i>not</i> 4, because t<sub>n</sub> ≠ k·t<sub>p</sub>.", "Numerical: when non-pipelined time is given separately")
+ example("A 5-stage balanced pipeline: how many instructions give a speedup of at least 4? S = 5n / (n + 4) ≥ 4 → 5n ≥ 4n + 16 → <b>n ≥ 16</b>.", "Numerical: instructions needed for a target speedup")
+ h("Numericals with unequal stages and latch delay")
+ example("Stages of <b>150, 120, 160, 140 ns</b>, latch delay <b>5 ns</b>, <b>1000 instructions</b>.<br>"
          "t<sub>p</sub> = 160 + 5 = <b>165 ns</b>. Non-pipelined instruction time = 150 + 120 + 160 + 140 = <b>570 ns</b>.<br>"
          "Pipelined: (4 + 999) × 165 = <b>165,495 ns</b>. Non-pipelined: 1000 × 570 = <b>570,000 ns</b>. Speedup = <b>3.44</b>; limit = 570 / 165 = <b>3.45</b>.<br>"
          "Latency of one instruction in the pipeline = 4 × 165 = <b>660 ns</b> — longer than 570 ns.", "Numerical: unequal stages")
+ example("GATE CS 2011: four stages of <b>5, 6, 11, 8 ns</b>, pipeline register delay <b>1 ns</b>. Steady-state speedup = (5 + 6 + 11 + 8) / (11 + 1) = 30 / 12 = <b>2.5</b>.", "Numerical: steady-state speedup")
+ example("GATE IT 2007: a processor takes <b>12 cycles</b> per instruction. The pipelined version has 6 stages of <b>3, 2, 5, 4, 6, 2</b> cycles. Asymptotic speedup = 12 / 6 = <b>2</b> (the clock must fit the 6-cycle stage). Not 6!", "Numerical: asymptotic speedup")
+ example("GATE CS: a non-pipelined single-cycle processor at <b>100 MHz</b> (10 ns per instruction) becomes a 5-stage pipeline with stages <b>2.5, 1.5, 2, 1.5, 2.5 ns</b> and latch delay <b>0.5 ns</b>. t<sub>p</sub> = 2.5 + 0.5 = 3 ns. Speedup for many instructions = 10 / 3 = <b>3.33</b>.", "Numerical: single-cycle to pipelined")
+ example("GATE CS: which pipeline has the highest peak clock frequency? P1: 1, 2, 2, 1 ns → 1/2 ns = 0.5 GHz. P2: 1, 1.5, 1.5, 1.5 → 0.67 GHz. P3: 0.5, 1, 1, 0.6, 1 → <b>1 GHz</b>. P4: 0.5, 0.5, 1, 1, 1.1 → 0.91 GHz. Answer <b>P3</b> — only the slowest stage matters.", "Numerical: peak clock frequency")
+ example("GATE CS 2016: stages of <b>800, 500, 400, 300 ps</b>. The 800 ps stage is replaced by two stages of <b>600 and 350 ps</b>. Old t<sub>p</sub> = 800 ps, new t<sub>p</sub> = 600 ps. Throughput rises from 1/800 to 1/600: increase = (800 − 600) / 600 = <b>33.33%</b>.", "Numerical: splitting the slowest stage")
+ example("GATE CS 2017: stages IF, ID, OF, EX, WB take <b>5, 4, 20, 10, 3 ns</b>, buffer delay <b>2 ns</b>. Naive pipeline NP: t<sub>p</sub> = 20 + 2 = 22 ns, k = 5. Efficient pipeline EP splits OF into <b>12 + 8 ns</b>: t<sub>p</sub> = 12 + 2 = 14 ns, k = 6. For <b>20</b> instructions: NP = (5 + 19) × 22 = <b>528 ns</b>; EP = (6 + 19) × 14 = <b>350 ns</b>. Speedup of EP over NP = 528 / 350 = <b>1.51</b>.", "Numerical: comparing two pipelines")
+ example("Mano's floating-point adder pipeline: segment delays <b>60, 70, 100, 80 ns</b>, interface register delay <b>10 ns</b>. t<sub>p</sub> = 100 + 10 = <b>110 ns</b>. Mano takes the non-pipelined time as t<sub>n</sub> = 60 + 70 + 100 + 80 + 10 = <b>320 ns</b> (he adds one register delay). Speedup ≈ 320 / 110 = <b>2.9</b>.", "Numerical: arithmetic pipeline")
+ note("Textbooks differ on whether the non-pipelined time includes a register (latch) delay: <b>Mano</b> adds one (320 ns above); most GATE questions take t<sub>n</sub> = <b>sum of stage delays only</b> (as in the 570 ns example). Follow the question's wording.")
+ trap("Cycle time = <b>slowest</b> stage + latch delay, never the average. The ideal speedup k holds only for <b>equal</b> stages, no latch delay and very many instructions; otherwise the limit is t<sub>n</sub> / t<sub>p</sub>. Time for n instructions is (k + n − 1) cycles, not nk. Pipelining <b>increases</b> the latency of one instruction and improves <b>throughput</b>.")
+ key("k stages, n instructions: pipelined time = <b>(k + n − 1)·t<sub>p</sub></b>; t<sub>p</sub> = max stage + latch delay; non-pipelined = n·t<sub>n</sub> (t<sub>n</sub> = sum of stages). Speedup = n·t<sub>n</sub> / ((k + n − 1)t<sub>p</sub>) → t<sub>n</sub>/t<sub>p</sub> (= k if balanced). Efficiency = n / (k + n − 1); throughput = n / ((k + n − 1)t<sub>p</sub>), max 1/t<sub>p</sub>. 5-stage RISC: IF ID EX MEM WB. Pipelines improve throughput, not single-instruction latency. Classic answers: 12 cycles vs stages 3,2,5,4,6,2 → 2; stages 5,6,11,8 + 1 → 2.5; 100 MHz single-cycle → 2.5 + 0.5 ns stage → 3.33; 800 → 600 ps → +33.3% throughput.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-pipe\">pipelining PYQs</a>.")
)),

S("co-pipehazards", "Pipeline Hazards: Structural, Data and Control; Forwarding, Branch Prediction and CPI with Stalls", (
plain("A <b>hazard</b> is a situation that stops the next instruction from entering its stage in the next cycle. The pipeline must then <b>stall</b> — insert empty cycles called <b>bubbles</b> — and the ideal 'one instruction per cycle' is lost. There are three kinds: <b>structural</b> (two instructions need the same hardware), <b>data</b> (an instruction needs a result that is not ready yet) and <b>control</b> (after a branch, we do not yet know which instruction comes next).",
      "Most of the exam work is counting stall cycles and turning them into CPI (cycles per instruction): <b>CPI = 1 + average stall cycles per instruction</b>.",
      analogy="On a car assembly line: if two stations need the only welding robot at once, one waits (structural). If the painting station needs a door that the previous station has not finished, it waits (data) — unless the door is handed across directly instead of going back to the store first (forwarding). If the manager may change the car model after a decision, cars already started may have to be scrapped (control).")
+ h("The three kinds of hazard")
+ table(["Hazard", "Cause", "Example", "Remedies"],
  ["<b>Structural</b> (resource conflict)", "Two instructions need the same hardware in the same cycle", "One memory port: IF of one instruction and MEM of a load at the same time; a single ALU or a non-pipelined multiplier", "Duplicate resources: <b>separate instruction and data caches</b> (Harvard), more ALUs, pipelined units; or stall"],
  ["<b>Data</b> (data dependence)", "An instruction uses a value that an earlier instruction has not yet produced", "ADD R1,R2,R3 then SUB R4,R1,R5", "<b>Operand forwarding</b> (bypassing), stalls (interlocks), compiler <b>instruction scheduling</b>, register renaming"],
  ["<b>Control</b> (branch)", "The next instruction depends on a branch outcome not yet known", "BEQ, JMP, CALL, RET, interrupts", "Stall, predict not-taken / taken, <b>delayed branch</b>, branch prediction (BTB, 2-bit counters), resolve branches earlier"])
+ h("Data dependences: RAW, WAR, WAW")
+ table(["Type", "Also called", "Meaning (I1 before I2)", "Example", "Problem in a simple in-order 5-stage pipeline?"],
  ["<b>RAW</b> — read after write", "<b>True (flow) dependence</b>", "I2 reads a register that I1 writes", "I1: R1 ← R2 + R3; I2: R4 ← R1 − R5", "<b>Yes</b> — the common one"],
  ["<b>WAR</b> — write after read", "<b>Anti-dependence</b>", "I2 writes a register that I1 reads", "I1: R4 ← R1 + R5; I2: R5 ← R6 × R7", "No — only with out-of-order execution"],
  ["<b>WAW</b> — write after write", "<b>Output dependence</b>", "Both write the same register", "I1: R4 ← …; I2: R4 ← …", "No — only with out-of-order or multi-cycle units"])
+ p("WAR and WAW are <b>name dependences</b> — they come from reusing a register name, not from passing a value — and <b>register renaming</b> removes them. RAW is a real flow of data and can only be shortened (forwarding), not removed. (RAR, read after read, is not a hazard.)")
+ example("Find every dependence:<br>"
          "I1: ADD R1, R2, R3 &nbsp;(R1 ← R2 + R3)<br>"
          "I2: SUB R4, R1, R5 &nbsp;(R4 ← R1 − R5)<br>"
          "I3: MUL R5, R6, R7 &nbsp;(R5 ← R6 × R7)<br>"
          "I4: ADD R4, R5, R1 &nbsp;(R4 ← R5 + R1)<br>"
          "<b>RAW</b>: I1→I2 (R1), I1→I4 (R1), I3→I4 (R5) — <b>3</b>. <b>WAR</b>: I2→I3 (R5: I2 reads it, I3 writes it) — <b>1</b>. <b>WAW</b>: I2→I4 (R4) — <b>1</b>.", "Worked example: classifying dependences")
+ h("Stalls, with and without forwarding")
+ STALL_SVG
+ ul("<b>Operand forwarding (bypassing)</b>: extra paths and MUXes send an ALU result from the EX/MEM (or MEM/WB) pipeline register <b>straight to the ALU input</b> of the next instruction, without waiting for write-back.",
     "With forwarding, ALU → ALU dependences cost <b>0</b> stalls in the 5-stage pipeline.",
     "<b>Load-use hazard</b>: a LOAD gets its data only at the end of MEM, so an instruction that uses it <b>immediately</b> still needs <b>1 stall</b> even with forwarding. The compiler tries to place an independent instruction in that slot (<b>load delay slot</b> / instruction scheduling).",
     "Without forwarding, a dependent instruction right after the producer waits <b>2 stalls</b> if the register file is written in the first half of a cycle and read in the second half (Patterson–Hennessy), or <b>3 stalls</b> if not.")
+ note("Textbooks differ on stalls without forwarding: Patterson–Hennessy's split-cycle register file gives <b>2</b> stalls for back-to-back dependent instructions; books (and some exam keys) without the split assume <b>3</b>. These notes use 2 unless the question says otherwise.")
+ example("5-stage pipeline (IF ID EX MEM WB):<br>"
          "LW R1, 0(R2) &nbsp;→&nbsp; ADD R3, R1, R4 &nbsp;→&nbsp; SUB R5, R3, R6 &nbsp;→&nbsp; SW R5, 4(R2). Every instruction depends on the one before it. Ideal time = 5 + 4 − 1 = 8 cycles.<br>"
          "<b>With forwarding</b>: LW → ADD is load-use (1 stall); ADD → SUB and SUB → SW are forwarded (0). Total = 8 + 1 = <b>9 cycles</b>.<br>"
          "<b>Without forwarding, split register file</b>: 2 stalls for each of the 3 dependences: 8 + 6 = <b>14 cycles</b>.<br>"
          "<b>Without forwarding, no split</b>: 3 stalls each: 8 + 9 = <b>17 cycles</b>.", "Numerical: counting cycles with and without forwarding")
+ table(["Cycle", "1", "2", "3", "4", "5", "6", "7", "8", "9"],
  ["LW R1", "IF", "ID", "EX", "MEM", "WB", "", "", "", ""],
  ["ADD R3, R1", "", "IF", "ID", "<i>stall</i>", "EX", "MEM", "WB", "", ""],
  ["SUB R5, R3", "", "", "IF", "<i>stall</i>", "ID", "EX", "MEM", "WB", ""],
  ["SW R5", "", "", "", "", "IF", "ID", "EX", "MEM", "WB"])
+ example("ADD R1, R2, R3 followed by three instructions that all read R1 (SUB, AND, OR). With forwarding: <b>8 cycles</b> (no stalls). Without forwarding (split): only SUB waits <b>2</b> cycles; by the time AND decodes, R1 is written → <b>10 cycles</b>. Without the split: 3 stalls → <b>11 cycles</b>. A dependence more than 2 instructions apart (3 without the split) causes no stall.", "Numerical: how far a dependence reaches")
+ example("GATE CS 2007: 4-stage pipeline IF, ID, EX, WB; IF, ID, WB take 1 cycle; EX takes 1 cycle for ADD/SUB and <b>3 cycles for MUL</b>; operand forwarding is used.", "Numerical: multi-cycle EX stage")
+ table(["Instruction", "1", "2", "3", "4", "5", "6", "7", "8"],
  ["ADD R2, R1, R0", "IF", "ID", "EX", "WB", "", "", "", ""],
  ["MUL R4, R3, R2", "", "IF", "ID", "EX", "EX", "EX", "WB", ""],
  ["SUB R6, R5, R4", "", "", "IF", "ID", "<i>stall</i>", "<i>stall</i>", "EX", "WB"])
+ p("ADD's result is forwarded to MUL (no stall). SUB needs R4, which MUL produces at the end of cycle 6, so SUB executes in cycle 7. Total = <b>8 cycles</b>.")
+ h("Structural hazard numerical")
+ example("A pipeline has a <b>single memory port</b> for instructions and data. <b>30%</b> of instructions are loads or stores, and each one blocks one instruction fetch for a cycle. CPI = 1 + 0.30 × 1 = <b>1.3</b>. Split instruction and data caches bring it back to 1.", "Numerical: structural stalls")
+ h("Control hazards and branch handling")
+ p("The <b>branch penalty</b> is the number of cycles lost after a branch until the correct next instruction is fetched. If a branch is decided in stage s, about <b>s − 1</b> instructions behind it have already been fetched and must be thrown away (flushed). Resolving branches early (in ID instead of EX/MEM) reduces the penalty.")
+ table(["Method", "How it works", "Penalty"],
  ["<b>Stall (freeze / flush)</b>", "Stop fetching until the branch is resolved", "Always the full penalty"],
  ["<b>Predict not taken</b>", "Keep fetching the next sequential instructions; flush them if the branch is taken", "Only when taken"],
  ["<b>Predict taken</b>", "Fetch from the target (needs the target address early — a BTB)", "Only when not taken"],
  ["<b>Delayed branch</b>", "The instruction(s) right after the branch (<b>delay slot</b>) <b>always execute</b>; the compiler fills the slot with a useful, independent instruction (or a NOP)", "0 if the slot is filled usefully"],
  ["<b>Branch target buffer</b> (BTB)", "A small cache from branch address → predicted target, looked up during IF", "Low"],
  ["<b>Dynamic prediction</b>", "History bits per branch: 1-bit (last outcome) or <b>2-bit saturating counter</b> (must be wrong twice to change its prediction)", "Only on misprediction"],
  ["Loop unrolling, prefetching both paths", "Fewer branches; fetch both possible paths", "—"])
+ example("Delayed branch: <code>ADD R1, R2, R3 ; BEQ R4, R5, L</code>. ADD does not affect the branch condition, so the compiler moves it into the delay slot: <code>BEQ R4, R5, L ; ADD R1, R2, R3</code>. The ADD runs whether or not the branch is taken, and no cycle is wasted.", "Worked example: filling a delay slot")
+ example("An inner loop branch is taken 9 times and then not taken once (10 iterations); the loop is entered again and again.<br>"
          "<b>1-bit predictor</b>: after the first pass, each pass mispredicts <b>twice</b> — the first iteration (it remembers 'not taken' from the last exit) and the exit.<br>"
          "<b>2-bit predictor</b>: one wrong exit only moves it from 'strongly taken' to 'weakly taken', so it still predicts taken next time: <b>1</b> misprediction per pass. Over 3 passes: 1-bit = 5 misses, 2-bit = 3 (starting from 'taken').", "Worked example: 1-bit vs 2-bit prediction")
+ h("CPI with stalls and branch-penalty numericals")
+ table(["Formula", "Use"],
  ["CPI<sub>pipelined</sub> = 1 + stall cycles per instruction", "Ideal pipelined CPI is 1"],
  ["Stalls per instruction from branches = branch fraction × (fraction that cause a penalty) × penalty", "e.g. only taken branches under predict-not-taken"],
  ["Speedup over non-pipelined (balanced stages) = <b>k / (1 + stalls per instruction)</b>", "Non-pipelined CPI = k with the same clock"],
  ["General speedup = (CPI<sub>old</sub> × T<sub>old</sub>) / (CPI<sub>new</sub> × T<sub>new</sub>)", "When the clocks differ"])
+ example("GATE CS 2014: a <b>6-stage</b> balanced pipeline; <b>25%</b> of instructions incur <b>2</b> stall cycles. CPI = 1 + 0.25 × 2 = 1.5. Speedup = 6 / 1.5 = <b>4</b>.", "Numerical: speedup with stalls")
+ example("<b>20%</b> of instructions are branches with a <b>3-cycle</b> penalty (always stall). CPI = 1 + 0.2 × 3 = <b>1.6</b>. Speedup of a 5-stage pipeline over the non-pipelined machine = 5 / 1.6 = <b>3.125</b>.", "Numerical: branch penalty")
+ example("<b>20%</b> branches, <b>50%</b> of them taken, penalty <b>2</b> cycles. Always stall: CPI = 1 + 0.2 × 2 = <b>1.4</b>. Predict not taken (penalty only when taken): CPI = 1 + 0.2 × 0.5 × 2 = <b>1.2</b>. With 60% taken: 1 + 0.2 × 0.6 × 2 = <b>1.24</b>.", "Numerical: predict-not-taken")
+ example("Loads are <b>25%</b> of instructions and <b>40%</b> of loads are followed by a dependent instruction (1 load-use stall); branches are <b>15%</b> with a <b>2</b>-cycle penalty. CPI = 1 + 0.25 × 0.4 × 1 + 0.15 × 2 = 1 + 0.1 + 0.3 = <b>1.4</b>.", "Numerical: combined stalls")
+ example("GATE CS 2013: 5 stages FI, DI, FO, EI, WO with delays <b>5, 7, 10, 8, 6 ns</b> and a <b>1 ns</b> buffer after each stage; 12 instructions I1–I12; I4 is the only branch, its target is I9, and the branch is taken (decided at the end of EI, no prediction).<br>"
          "t<sub>p</sub> = 10 + 1 = 11 ns. I1–I4 enter in cycles 1–4. I4 finishes EI in cycle 4 + 3 = 7, so I9 is fetched in cycle 8 (I5–I7, already fetched, are flushed). I9–I12 are fetched in cycles 8–11; I12 finishes WO in cycle 11 + 4 = <b>15</b>.<br>"
          "Time = 15 × 11 = <b>165 ns</b>.", "Numerical: a taken branch in a timed pipeline")
+ trap("Forwarding does <b>not</b> remove the <b>load-use</b> stall (1 cycle). WAR and WAW cannot occur in a simple in-order 5-stage pipeline — only RAW can. In a delayed branch the delay-slot instruction <b>always</b> executes. The 2-bit predictor changes its prediction only after <b>two</b> wrong guesses. Separate I-cache and D-cache remove the memory structural hazard. Check whether the question uses a split-cycle register file (2 vs 3 stalls).")
+ key("Hazards: <b>structural</b> (resource conflict → duplicate hardware, split caches), <b>data</b> (RAW true dependence; WAR anti; WAW output — WAR/WAW are name dependences removed by register renaming), <b>control</b> (branches). Remedies: stall/bubble, <b>operand forwarding</b> (bypassing), compiler scheduling, delayed branch (slot always executes), predict taken / not taken, BTB, 2-bit saturating counter. Load-use costs 1 stall even with forwarding; without forwarding a back-to-back RAW costs 2 (split register file) or 3. CPI = 1 + stalls per instruction; speedup = k / (1 + stalls per instruction). GATE answers: 25% × 2 stalls in 6 stages → 4; ADD/MUL(3)/SUB with forwarding → 8 cycles; 5, 7, 10, 8, 6 ns + 1 ns, branch I4 → I9 → 165 ns.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-pipe\">pipelining and hazard PYQs</a>.")
)),

S("co-perf", "Performance: Clock Rate, CPI, MIPS, Execution Time and Amdahl's Law", (
plain("How fast is a computer? The only honest measure is <b>how long it takes to run your program</b> (execution time). That time depends on three things: how many instructions the program runs (<b>instruction count</b>, IC), how many clock cycles each instruction needs on average (<b>CPI</b>, cycles per instruction) and how long one clock cycle is (<b>clock period</b> = 1 / clock rate).",
      "<b>CPU time = IC × CPI × clock period = IC × CPI / clock rate.</b> Nearly every performance numerical is this one formula, plus <b>Amdahl's law</b>, which says that speeding up one part of a job helps only as much as that part's share of the time.",
      analogy="A road trip's time depends on the number of stops (instructions), the minutes spent at each stop (CPI) and how fast the clock ticks. A sports car (high clock rate) that stops for long at every dhaba can still arrive after a slower car that hardly stops. And making the highway part twice as fast does nothing for the hour stuck in city traffic — that is Amdahl's law.")
+ h("The basic quantities")
+ table(["Quantity", "Formula", "Unit / note"],
  ["Clock period (cycle time) T", "1 / f", "2.5 GHz → 0.4 ns; 500 MHz → 2 ns"],
  ["<b>CPU (execution) time</b>", "<b>IC × CPI × T = IC × CPI / f</b>", "The 'iron law' of performance"],
  ["Average CPI", "Σ (CPI<sub>i</sub> × fraction<sub>i</sub>) = total cycles / IC", "Weighted by the instruction mix"],
  ["IPC", "1 / CPI", "Instructions per cycle (superscalar: IPC &gt; 1)"],
  ["<b>MIPS</b>", "IC / (time × 10<sup>6</sup>) = <b>f / (CPI × 10<sup>6</sup>)</b>", "Million instructions per second"],
  ["<b>MFLOPS</b>", "FP operations / (time × 10<sup>6</sup>)", "Million floating-point operations per second; GFLOPS, TFLOPS for bigger machines"],
  ["Performance", "1 / execution time", "'A is n times faster than B': n = time<sub>B</sub> / time<sub>A</sub>"],
  ["Response time vs throughput", "Time for one job vs jobs per unit time", "A faster CPU improves both; more CPUs mainly improve throughput"])
+ h("Execution-time numericals")
+ example("A program runs <b>2 × 10<sup>9</sup></b> instructions with CPI <b>1.5</b> on a <b>3 GHz</b> CPU. Time = 2 × 10<sup>9</sup> × 1.5 / (3 × 10<sup>9</sup>) = <b>1 second</b>. MIPS = 3000 / 1.5 = <b>2000</b>.", "Numerical: CPU time")
+ example("Instruction mix: ALU 40% (CPI 1), load 20% (CPI 4), store 10% (CPI 3), branch 30% (CPI 2).<br>"
          "Average CPI = 0.4 × 1 + 0.2 × 4 + 0.1 × 3 + 0.3 × 2 = 0.4 + 0.8 + 0.3 + 0.6 = <b>2.1</b>.<br>"
          "At <b>2 GHz</b> with 10<sup>9</sup> instructions: time = 10<sup>9</sup> × 2.1 / (2 × 10<sup>9</sup>) = <b>1.05 s</b>. MIPS = 2000 / 2.1 = <b>952.4</b>.", "Numerical: weighted CPI")
+ example("Same ISA and program. Machine A: <b>2 GHz</b>, CPI <b>2.0</b>. Machine B: <b>1.5 GHz</b>, CPI <b>1.2</b>. Time per instruction: A = 2.0 / 2 GHz = 1.0 ns; B = 1.2 / 1.5 GHz = 0.8 ns. <b>B is faster</b>, by 1.0 / 0.8 = <b>1.25 times</b> — despite the slower clock.", "Numerical: comparing two machines")
+ example("GATE CS 2014: on P2 a program takes <b>25% less time</b> but has <b>20% more CPI</b> than on P1; P1 runs at <b>1 GHz</b>. Same IC, so time ∝ CPI / f: 0.75 = 1.2 / f<sub>2</sub> (with f<sub>1</sub> = 1) → f<sub>2</sub> = 1.2 / 0.75 = <b>1.6 GHz</b>.", "Numerical: required clock frequency")
+ example("A compiler optimisation cuts the instruction count by <b>20%</b> but raises CPI by <b>10%</b>. New time = 0.8 × 1.1 = <b>0.88</b> of the old → speedup = 1 / 0.88 = <b>1.136</b> (about 13.6% faster).", "Numerical: trade-off between IC and CPI")
+ example("Base CPI = <b>1.0</b>; instruction-cache miss rate <b>2%</b>, data-cache miss rate <b>4%</b>, <b>36%</b> of instructions are loads/stores, miss penalty <b>100</b> cycles. Memory stall cycles per instruction = 0.02 × 100 + 0.36 × 0.04 × 100 = 2 + 1.44 = 3.44. Effective CPI = <b>4.44</b> — memory stalls dominate (see [[co-cacheperf]]).", "Numerical: CPI with cache misses (adapted from Patterson–Hennessy)")
+ h("Why MIPS can mislead")
+ example("A 4 GHz machine has instruction classes A, B, C with CPI 1, 2, 3. Compiler 1 produces 5, 1, 1 million instructions of A, B, C; compiler 2 produces 10, 1, 1 million.<br>"
          "Compiler 1: cycles = 5 + 2 + 3 = 10 million → time = <b>2.5 ms</b>; MIPS = 7 million / 2.5 ms = <b>2800</b>.<br>"
          "Compiler 2: cycles = 10 + 2 + 3 = 15 million → time = <b>3.75 ms</b>; MIPS = 12 million / 3.75 ms = <b>3200</b>.<br>"
          "Compiler 2 has the <b>higher MIPS</b> but the program runs <b>slower</b>. MIPS ignores how much work each instruction does, cannot compare different ISAs, and changes from program to program.", "Worked example: higher MIPS, slower program")
+ example("A program does <b>4 × 10<sup>8</sup></b> floating-point operations in <b>2 s</b>: MFLOPS = 4 × 10<sup>8</sup> / (2 × 10<sup>6</sup>) = <b>200 MFLOPS</b>.", "Numerical: MFLOPS")
+ h("Amdahl's law")
+ p("If a fraction <b>f</b> of the execution time (measured <i>before</i> the improvement) can be sped up by a factor <b>s</b>, the overall speedup is:")
+ p("<b>Speedup = 1 / ((1 − f) + f / s)</b>. As s → ∞, the speedup can never exceed <b>1 / (1 − f)</b>. For p processors running the parallel part: Speedup = 1 / ((1 − f) + f / p).")
+ example("<b>40%</b> of the time is made <b>10×</b> faster. Speedup = 1 / (0.6 + 0.4 / 10) = 1 / 0.64 = <b>1.5625</b>. Even an infinitely fast enhancement gives at most 1 / 0.6 = <b>1.67</b>.", "Numerical: Amdahl's law")
+ example("<b>90%</b> of a program runs in parallel on <b>8</b> cores. Speedup = 1 / (0.1 + 0.9 / 8) = 1 / 0.2125 = <b>4.71</b>. With unlimited cores the limit is 1 / 0.1 = <b>10</b>.", "Numerical: parallel speedup")
+ example("We want an overall speedup of <b>2</b> and can improve a part that takes <b>80%</b> of the time. 2 = 1 / (0.2 + 0.8 / s) → 0.2 + 0.8 / s = 0.5 → 0.8 / s = 0.3 → s = <b>2.67</b>. (If the part were only 50%, a speedup of 2 would be impossible: the limit is 1 / 0.5 = 2.)", "Numerical: required enhancement")
+ example("Patterson–Hennessy: option 1 makes the square-root instruction (<b>20%</b> of the time) <b>10×</b> faster: 1 / (0.8 + 0.02) = <b>1.22</b>. Option 2 makes all floating-point instructions (<b>50%</b> of the time) <b>1.6×</b> faster: 1 / (0.5 + 0.3125) = <b>1.23</b>. Option 2 is slightly better — <b>make the common case fast</b>.", "Numerical: choosing an enhancement")
+ note("<b>Gustafson's law</b> is the optimistic counterpart: if the problem size grows with the number of processors, the scaled speedup = p − f<sub>serial</sub>(p − 1), which keeps growing with p. Amdahl assumes a <b>fixed</b> problem size.")
+ h("Benchmarks")
+ table(["Benchmark", "Measures"],
  ["<b>SPEC CPU</b> (SPECint, SPECfp; SPEC CPU 2017)", "Real programs (compilers, compression, physics); result = <b>geometric mean</b> of time ratios against a reference machine"],
  ["<b>LINPACK</b> (HPL)", "Solving dense linear equations — FLOPS; used to rank the <b>TOP500</b> supercomputers"],
  ["<b>Dhrystone</b>", "Synthetic <b>integer</b> benchmark (DMIPS)"],
  ["<b>Whetstone</b>", "Synthetic <b>floating-point</b> benchmark"],
  ["<b>TPC</b> (TPC-C, TPC-H)", "Database transactions per minute"],
  ["CoreMark, MLPerf, Geekbench", "Embedded cores; machine-learning training/inference; consumer devices"])
+ example("A machine is 2 times faster than the reference on program 1 and 8 times faster on program 2. Geometric mean = √(2 × 8) = <b>4</b>. The geometric mean gives the same ranking whichever machine is chosen as the reference — that is why SPEC uses it.", "Worked example: geometric mean")
+ ul("Kinds of benchmark: real programs (best), kernels (small key loops, e.g. Livermore loops), toy benchmarks, and synthetic benchmarks (Dhrystone, Whetstone — easy to 'cheat' with compilers).",
     "Dynamic power ∝ capacitive load × voltage<sup>2</sup> × frequency. This 'power wall' is why clock rates stopped rising around 4 GHz and chips went <b>multicore</b> instead.")
+ trap("A higher clock rate or a higher MIPS figure does <b>not</b> by itself mean a faster machine — compare <b>execution time</b> (IC × CPI / f). In Amdahl's law, f is the fraction of the <b>original</b> time, and the speedup is capped at 1 / (1 − f) however large s is. 'A is 25% faster than B' means time<sub>B</sub> / time<sub>A</sub> = 1.25. MIPS = f / (CPI × 10<sup>6</sup>) — the 10<sup>6</sup> is easy to forget.")
+ key("CPU time = <b>IC × CPI / f</b> (= IC × CPI × T). Average CPI = Σ fraction × CPI. MIPS = f / (CPI × 10<sup>6</sup>) = IC / (time × 10<sup>6</sup>); MFLOPS = FP ops / (time × 10<sup>6</sup>). Performance = 1 / time; speedup = old time / new time. MIPS misleads (compiler example: 3200 MIPS but slower than 2800 MIPS). GATE 2014: 25% less time, 20% more CPI, 1 GHz → 1.6 GHz. <b>Amdahl</b>: speedup = 1 / ((1 − f) + f/s), limit 1 / (1 − f); 40% × 10 → 1.56; 90% on 8 cores → 4.71, limit 10. Make the common case fast. Benchmarks: SPEC (geometric mean), LINPACK (TOP500, FLOPS), Dhrystone (integer), Whetstone (floating point), TPC (transactions). Effective CPI adds memory-stall cycles.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-pipe\">pipelining and performance PYQs</a>.")
)),

]
