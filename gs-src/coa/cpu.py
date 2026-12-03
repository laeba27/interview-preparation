from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 5 — CPU, Instructions and Control"
NAV = "CPU &amp; Instructions"

CPU_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 330" role="img" aria-label="Block diagram of a computer. The CPU holds the control unit, the ALU and the registers PC, IR, MAR, MDR, AC, SP, flags and general-purpose registers R0 to R7. The CPU, main memory and I/O devices are joined by the system bus, which has three parts: the address bus (one way, from the CPU), the data bus (both ways) and the control bus.">
  <rect class="d-box" x="20" y="20" width="450" height="220" rx="10"/>
  <text class="d-label" x="245" y="40" text-anchor="middle">CPU (processor)</text>
  <rect class="d-box" x="35" y="55" width="140" height="80" rx="6"/>
  <text class="d-label" x="105" y="82" text-anchor="middle">Control Unit (CU)</text>
  <text class="d-sub" x="105" y="102" text-anchor="middle">decodes the opcode,</text>
  <text class="d-sub" x="105" y="118" text-anchor="middle">sends control signals</text>
  <rect class="d-box" x="35" y="150" width="140" height="80" rx="6"/>
  <text class="d-label" x="105" y="178" text-anchor="middle">ALU</text>
  <text class="d-sub" x="105" y="198" text-anchor="middle">add, sub, AND, OR,</text>
  <text class="d-sub" x="105" y="214" text-anchor="middle">shift, compare</text>
  <rect class="d-fill-accent" x="195" y="55" width="125" height="38" rx="5"/><rect class="d-box-accent" x="195" y="55" width="125" height="38" rx="5"/>
  <text class="d-accent-text" x="257" y="71" text-anchor="middle">PC</text><text class="d-sub" x="257" y="86" text-anchor="middle">next instr. address</text>
  <rect class="d-fill-accent" x="330" y="55" width="125" height="38" rx="5"/><rect class="d-box-accent" x="330" y="55" width="125" height="38" rx="5"/>
  <text class="d-accent-text" x="392" y="71" text-anchor="middle">IR</text><text class="d-sub" x="392" y="86" text-anchor="middle">current instruction</text>
  <rect class="d-box" x="195" y="100" width="125" height="38" rx="5"/>
  <text class="d-label" x="257" y="116" text-anchor="middle">MAR</text><text class="d-sub" x="257" y="131" text-anchor="middle">address to access</text>
  <rect class="d-box" x="330" y="100" width="125" height="38" rx="5"/>
  <text class="d-label" x="392" y="116" text-anchor="middle">MDR (MBR)</text><text class="d-sub" x="392" y="131" text-anchor="middle">data read/written</text>
  <rect class="d-box" x="195" y="145" width="125" height="38" rx="5"/>
  <text class="d-label" x="257" y="161" text-anchor="middle">AC</text><text class="d-sub" x="257" y="176" text-anchor="middle">operand / result</text>
  <rect class="d-box" x="330" y="145" width="125" height="38" rx="5"/>
  <text class="d-label" x="392" y="161" text-anchor="middle">SP</text><text class="d-sub" x="392" y="176" text-anchor="middle">top of stack</text>
  <rect class="d-box" x="195" y="190" width="125" height="38" rx="5"/>
  <text class="d-label" x="257" y="206" text-anchor="middle">Flags (PSW)</text><text class="d-sub" x="257" y="221" text-anchor="middle">C Z S V P bits</text>
  <rect class="d-box" x="330" y="190" width="125" height="38" rx="5"/>
  <text class="d-label" x="392" y="206" text-anchor="middle">R0 – R7</text><text class="d-sub" x="392" y="221" text-anchor="middle">general purpose</text>
  <rect class="d-box" x="510" y="20" width="190" height="90" rx="8"/>
  <text class="d-label" x="605" y="50" text-anchor="middle">Main memory</text>
  <text class="d-sub" x="605" y="70" text-anchor="middle">program + data share it</text>
  <text class="d-sub" x="605" y="88" text-anchor="middle">(von Neumann)</text>
  <rect class="d-box" x="510" y="150" width="190" height="90" rx="8"/>
  <text class="d-label" x="605" y="185" text-anchor="middle">I/O devices</text>
  <text class="d-sub" x="605" y="205" text-anchor="middle">keyboard, display, disk</text>
  <path class="d-line-accent" d="M20 270H740"/>
  <path class="d-line" d="M20 290H740"/>
  <path class="d-line" d="M20 310H740"/>
  <text class="d-accent-text" x="28" y="265">Address bus — one way (CPU → memory, I/O)</text>
  <text class="d-sub" x="28" y="285">Data bus — both ways (width = word size)</text>
  <text class="d-sub" x="28" y="305">Control bus — read/write, clock, interrupts</text>
  <path class="d-line" d="M400 240V310"/><circle class="d-arrow" cx="400" cy="270" r="3.5"/><circle class="d-arrow" cx="400" cy="290" r="3.5"/><circle class="d-arrow" cx="400" cy="310" r="3.5"/>
  <path class="d-line" d="M605 240V310"/><circle class="d-arrow" cx="605" cy="270" r="3.5"/><circle class="d-arrow" cx="605" cy="290" r="3.5"/><circle class="d-arrow" cx="605" cy="310" r="3.5"/>
  <path class="d-line" d="M700 65H725V310"/><circle class="d-arrow" cx="725" cy="270" r="3.5"/><circle class="d-arrow" cx="725" cy="290" r="3.5"/><circle class="d-arrow" cx="725" cy="310" r="3.5"/>
</svg>
<figcaption>A von Neumann computer. The CPU = control unit + ALU + registers. The <b>system bus</b> joins the CPU, memory and I/O: the <b>address bus</b> says <i>where</i>, the <b>data bus</b> carries <i>what</i>, and the <b>control bus</b> says <i>when and which way</i> (read or write). PC and IR (accent) drive the fetch of every instruction.</figcaption>
</figure>
"""

CYCLE_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 215" role="img" aria-label="The instruction cycle: 1 fetch the instruction, 2 decode it, 3 fetch the operand by finding the effective address, 4 execute, 5 check for an interrupt, then go back to fetch the next instruction. Fetch micro-operations: MAR gets PC; MDR gets memory at MAR and PC is incremented; IR gets MDR.">
  <text class="d-label" x="380" y="24" text-anchor="middle">The instruction cycle (repeats for every instruction)</text>
  <rect class="d-fill-accent" x="20" y="50" width="130" height="62" rx="8"/><rect class="d-box-accent" x="20" y="50" width="130" height="62" rx="8"/>
  <text class="d-accent-text" x="85" y="76" text-anchor="middle">1. Fetch</text><text class="d-sub" x="85" y="96" text-anchor="middle">bring instruction to IR</text>
  <rect class="d-box" x="175" y="50" width="130" height="62" rx="8"/>
  <text class="d-label" x="240" y="76" text-anchor="middle">2. Decode</text><text class="d-sub" x="240" y="96" text-anchor="middle">CU reads the opcode</text>
  <rect class="d-box" x="330" y="50" width="130" height="62" rx="8"/>
  <text class="d-label" x="395" y="76" text-anchor="middle">3. Operand fetch</text><text class="d-sub" x="395" y="96" text-anchor="middle">find EA (indirect?)</text>
  <rect class="d-box" x="485" y="50" width="130" height="62" rx="8"/>
  <text class="d-label" x="550" y="76" text-anchor="middle">4. Execute</text><text class="d-sub" x="550" y="96" text-anchor="middle">ALU / memory / jump</text>
  <rect class="d-box" x="640" y="50" width="110" height="62" rx="8"/>
  <text class="d-label" x="695" y="76" text-anchor="middle">5. Interrupt?</text><text class="d-sub" x="695" y="96" text-anchor="middle">check, then loop</text>
  <path class="d-line" d="M150 81H169"/><path class="d-arrow" d="M175 81l-8-4v8z"/>
  <path class="d-line" d="M305 81H324"/><path class="d-arrow" d="M330 81l-8-4v8z"/>
  <path class="d-line" d="M460 81H479"/><path class="d-arrow" d="M485 81l-8-4v8z"/>
  <path class="d-line" d="M615 81H634"/><path class="d-arrow" d="M640 81l-8-4v8z"/>
  <path class="d-line-accent" d="M695 112V145H85V118"/><path class="d-arrow-accent" d="M85 112l-4 8h8z"/>
  <text class="d-accent-text" x="390" y="165" text-anchor="middle">next instruction (PC already points to it)</text>
  <text class="d-mono" x="380" y="198" text-anchor="middle">Fetch: T1 MAR ← PC · T2 MDR ← M[MAR], PC ← PC + 1 · T3 IR ← MDR</text>
</svg>
<figcaption>Fetch → decode → (indirect) operand fetch → execute → interrupt check, again and again. If an interrupt is pending at step 5, the CPU saves the PC and jumps to the interrupt service routine instead of fetching the next instruction.</figcaption>
</figure>
"""

MICRO_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 300" role="img" aria-label="Microprogrammed control unit. The mapping logic turns the opcode into a starting address; status flags are also fed to the sequencer. The sequencer chooses the next address and loads the control address register, CAR. CAR addresses the control memory, a ROM, and the selected microinstruction goes into the control data register, CDR. Its control bits become the control signals; its next-address and branch fields go back to the sequencer.">
  <rect class="d-box" x="20" y="30" width="165" height="50" rx="6"/>
  <text class="d-label" x="102" y="51" text-anchor="middle">Mapping logic</text><text class="d-sub" x="102" y="68" text-anchor="middle">opcode → routine address</text>
  <rect class="d-box" x="20" y="210" width="165" height="50" rx="6"/>
  <text class="d-label" x="102" y="231" text-anchor="middle">Status flags</text><text class="d-sub" x="102" y="248" text-anchor="middle">C, Z, S, V tested</text>
  <rect class="d-box" x="225" y="110" width="180" height="70" rx="6"/>
  <text class="d-label" x="315" y="133" text-anchor="middle">Sequencer</text>
  <text class="d-sub" x="315" y="151" text-anchor="middle">next address = CAR + 1,</text>
  <text class="d-sub" x="315" y="167" text-anchor="middle">branch, map or return</text>
  <rect class="d-fill-accent" x="460" y="20" width="190" height="44" rx="6"/><rect class="d-box-accent" x="460" y="20" width="190" height="44" rx="6"/>
  <text class="d-accent-text" x="555" y="38" text-anchor="middle">CAR</text><text class="d-sub" x="555" y="55" text-anchor="middle">control address register</text>
  <rect class="d-box" x="460" y="100" width="190" height="60" rx="6"/>
  <text class="d-label" x="555" y="125" text-anchor="middle">Control memory (ROM)</text><text class="d-sub" x="555" y="144" text-anchor="middle">stores the microprograms</text>
  <rect class="d-box" x="460" y="196" width="190" height="44" rx="6"/>
  <text class="d-label" x="555" y="214" text-anchor="middle">CDR (μIR)</text><text class="d-sub" x="555" y="231" text-anchor="middle">the microinstruction read</text>
  <path class="d-line" d="M185 55H290V104"/><path class="d-arrow" d="M290 110l-4-8h8z"/>
  <path class="d-line" d="M185 235H265V186"/><path class="d-arrow" d="M265 180l-4 8h8z"/>
  <path class="d-line" d="M405 145H430V42H454"/><path class="d-arrow" d="M460 42l-8-4v8z"/>
  <path class="d-line" d="M555 64V94"/><path class="d-arrow" d="M555 100l-4-8h8z"/>
  <path class="d-line" d="M555 160V190"/><path class="d-arrow" d="M555 196l-4-8h8z"/>
  <path class="d-line-accent" d="M650 218H684"/><path class="d-arrow-accent" d="M690 218l-8-4v8z"/>
  <text class="d-accent-text" x="694" y="214">control</text><text class="d-accent-text" x="694" y="230">signals</text>
  <path class="d-dash" d="M555 240V280H350V186"/><path class="d-arrow" d="M350 180l-4 8h8z"/>
  <text class="d-sub" x="455" y="272" text-anchor="middle">next-address + branch fields</text>
</svg>
<figcaption>A microprogrammed control unit works like a tiny computer inside the CPU: <b>CAR</b> plays the role of the PC, <b>control memory</b> holds the program (microprogram), and each <b>microinstruction</b> read into the CDR switches the control lines on or off for one clock cycle.</figcaption>
</figure>
"""

SECTIONS = [

S("co-basic", "Basic Computer Organisation: Von Neumann, Registers, Buses and the Instruction Cycle", (
plain("A computer has five basic parts: <b>input</b>, <b>output</b>, <b>memory</b>, the <b>ALU</b> (arithmetic and logic unit, which does the sums and comparisons) and the <b>control unit</b> (which tells every other part what to do and when). The ALU and control unit together, plus a few small, very fast storage boxes called <b>registers</b>, form the <b>CPU</b> (central processing unit).",
      "A program is a list of instructions kept in memory. The CPU runs it by repeating one simple loop for every instruction: <b>fetch</b> it from memory, <b>decode</b> it (work out what it asks for), <b>execute</b> it. Each loop is broken into tiny register-to-register steps called <b>micro-operations</b>.",
      analogy="Think of a cook in a kitchen. The recipe book on the shelf is memory. The cook's bookmark is the <b>program counter</b> (which step is next). The step the cook is reading right now is the <b>instruction register</b>. The chopping board is the <b>accumulator</b> (where the work happens), and the cook's hands are the ALU. The head chef shouting orders is the control unit. The passage between shelf and stove is the bus.")
+ h("The stored-program idea: von Neumann vs Harvard")
+ p("In 1945 John von Neumann described the <b>stored-program concept</b>: instructions are stored in the <b>same memory</b> as data, as ordinary binary numbers, so a new program can be loaded without rewiring the machine (EDVAC; the IAS machine was built this way). Almost every general computer follows it. The <b>Harvard</b> design (Harvard Mark I) keeps instructions and data in <b>separate</b> memories with separate buses.")
+ table(["Feature", "Von Neumann (Princeton)", "Harvard"],
  ["Memory for program and data", "<b>One shared memory</b>", "<b>Two separate memories</b> (instruction memory, data memory)"],
  ["Buses", "One set of address/data buses", "Two sets, one for each memory"],
  ["Fetch instruction and read data together?", "No — one after the other", "<b>Yes</b> — in the same cycle (faster)"],
  ["Main weakness", "<b>Von Neumann bottleneck</b>: the single bus between CPU and memory limits speed", "More hardware and wiring; fixed split of memory between code and data"],
  ["Cost and design", "Simpler, cheaper, flexible", "Costlier, more complex"],
  ["Self-modifying code", "Possible (code is just data)", "Not normally possible"],
  ["Used in", "General-purpose PCs, servers, most CPUs at main-memory level", "<b>DSPs</b>, microcontrollers (<b>8051</b>, AVR, PIC)"])
+ note("<b>Modified Harvard</b>: modern CPUs (x86, ARM) have one main memory (von Neumann) but <b>split level-1 caches</b> — an instruction cache and a data cache — so the pipeline can fetch an instruction and read data in the same cycle. This removes the structural hazard described in [[co-pipehazards]].")
+ CPU_SVG
+ h("CPU registers")
+ p("A <b>register</b> is a small group of flip-flops inside the CPU that holds one word. Registers are the fastest storage in the whole computer (see [[co-memhier]]). The ones every exam asks about:")
+ table(["Register", "Full form", "What it holds", "Width rule"],
  ["<b>PC</b>", "Program Counter (Intel: IP, Instruction Pointer)", "<b>Address of the next instruction</b> to fetch. Incremented during the fetch; changed by jumps, calls, returns and interrupts", "= number of address bits"],
  ["<b>IR</b>", "Instruction Register", "The <b>instruction now being executed</b>; the control unit decodes its opcode", "= instruction length"],
  ["<b>MAR</b>", "Memory Address Register", "The <b>address</b> of the memory word to read or write right now (instruction or data). Drives the address bus", "= number of address bits"],
  ["<b>MDR</b> / MBR", "Memory Data (Buffer) Register", "The <b>data</b> just read from memory or about to be written. Connects to the data bus", "= word size"],
  ["<b>AC</b>", "Accumulator", "One ALU operand and the ALU result (in one-address machines)", "= word size"],
  ["<b>GPRs</b>", "General-purpose registers R0 … Rn", "Operands, results, addresses — used freely by programs", "= word size"],
  ["<b>SP</b>", "Stack Pointer", "Address of the top of the stack (for calls, returns, PUSH, POP)", "= address bits"],
  ["<b>PSW</b> / flags", "Program Status Word / flag register", "Status flags (carry, zero, sign, overflow …) plus control bits such as interrupt-enable", "a few bits"],
  ["Index register (XR), base register", "—", "Hold an index or base address for indexed and based addressing ([[co-addressing]])", "= address bits"],
  ["TR, INPR, OUTR", "Temporary, input, output registers", "Mano's basic computer: TR for temporary data, INPR/OUTR hold one character from/to the terminal (8 bits)", "—"])
+ note("Textbook names differ: <b>Mano</b> calls MAR the <b>AR</b> (address register) and MDR the <b>DR</b> (data register); <b>Stallings</b> calls MDR the <b>MBR</b> (memory buffer register). All mean the same thing. Mano's 'basic computer' has 4096 × 16 memory, so AR and PC are <b>12 bits</b>, while DR, AC, IR and TR are <b>16 bits</b>.")
+ h("Flags (status bits)")
+ table(["Flag", "Set to 1 when …"],
  ["<b>C</b> — Carry", "There is a carry out of the most significant bit (or a borrow in subtraction). Signals overflow for <b>unsigned</b> numbers"],
  ["<b>Z</b> — Zero", "The result is all 0s"],
  ["<b>S</b> / N — Sign (negative)", "The MSB of the result is 1"],
  ["<b>V</b> / O — Overflow", "A <b>signed</b> (2's complement) result does not fit: carry into the MSB ≠ carry out of the MSB (see [[co-arith]])"],
  ["<b>P</b> — Parity", "8085/8086: the result has an <b>even</b> number of 1s"],
  ["<b>AC</b> — Auxiliary carry", "Carry from bit 3 into bit 4; used for BCD adjustment (DAA)"],
  ["I / IF, T / TF, D / DF", "Control flags of the 8086: interrupt enable, trap (single-step), direction for string instructions"])
+ example("8-bit addition <code>7F + 01</code> (127 + 1): result <code>80</code> (1000 0000). C = 0 (no carry out), Z = 0, S = 1 (MSB is 1), <b>V = 1</b> (two positives gave a 'negative' — signed overflow), P = 0 (one 1, odd).<br>"
          "<code>FF + 01</code>: result <code>00</code> with a carry out: <b>C = 1, Z = 1</b>, S = 0, V = 0 (−1 + 1 = 0 is correct for signed numbers; only the unsigned sum 256 overflowed).<br>"
          "<code>80 + 80</code> (−128 + −128): result <code>00</code>, C = 1, Z = 1, <b>V = 1</b>.", "Worked example: setting the flags")
+ h("Buses")
+ p("A <b>bus</b> is a shared group of wires that carries signals between parts. The <b>system bus</b> (between CPU, memory and I/O) has three parts:")
+ table(["Bus", "Direction", "Carries", "Its width decides"],
  ["<b>Address bus</b>", "<b>Unidirectional</b> (CPU → memory / I/O)", "The address of the location or port", "<b>How much memory</b> can be addressed: n lines → 2<sup>n</sup> locations"],
  ["<b>Data bus</b>", "<b>Bidirectional</b>", "The data or instruction being moved", "How many bits move in one transfer (usually = word size)"],
  ["<b>Control bus</b>", "Individual lines each way", "Memory read/write, I/O read/write, clock, reset, interrupt request/acknowledge, bus request/grant, ready", "—"])
+ example("<b>8085</b>: 16 address lines → 2<sup>16</sup> = <b>64 KB</b>; 8-bit data bus. <b>8086</b>: 20 address lines → 2<sup>20</sup> = <b>1 MB</b>; 16-bit data bus. A 32-bit address bus reaches 2<sup>32</sup> = <b>4 GB</b>. "
          "A 64-bit data bus moves 8 bytes per transfer; at 100 MHz with one transfer per clock the bandwidth is 8 × 100 × 10<sup>6</sup> = <b>800 MB/s</b>. More bus numericals are in [[co-bus]].", "Worked example: bus width")
+ h("Internal CPU bus organisation")
+ ul("<b>Single-bus</b> (one internal bus): only one transfer per clock cycle, so an addition R3 ← R1 + R2 takes about three steps (R1 → temporary Y, R2 → ALU and add into Z, Z → R3). Cheap but slow.",
     "<b>Two-bus</b> and <b>three-bus</b>: two source buses and one destination bus let R3 ← R1 + R2 happen in <b>one cycle</b>. Faster, more wires.",
     "<b>Common bus built from multiplexers</b> (Mano): to let any one of <i>n</i> registers of <i>m</i> bits each drive the bus, use <b>m multiplexers, each n × 1</b>, sharing <b>log<sub>2</sub> n</b> select lines. Bit <i>i</i> of every register goes to MUX <i>i</i> (see [[co-mux]]). Instead of MUXes, <b>tri-state buffers</b> plus a decoder can be used.")
+ example("A bus for <b>8 registers of 16 bits</b>: 16 MUXes, each 8 × 1, with log<sub>2</sub> 8 = <b>3 select lines</b>. A bus for <b>16 registers of 32 bits</b>: 32 MUXes of 16 × 1, 4 select lines. Mano's basic computer uses a 16-bit common bus with select lines S<sub>2</sub>S<sub>1</sub>S<sub>0</sub> choosing one of 7 sources (AR = 1, PC = 2, DR = 3, AC = 4, IR = 5, TR = 6, memory = 7).", "Worked example: building a common bus")
+ h("The instruction cycle")
+ CYCLE_SVG
+ ol("<b>Fetch</b>: copy PC into MAR; read memory into MDR and add 1 to PC (so PC now points to the next instruction); copy MDR into IR.",
     "<b>Decode</b>: the control unit decodes the opcode in IR to know which operation and which addressing mode.",
     "<b>Operand fetch / effective address</b>: work out where the operand is. For <b>indirect</b> addressing an extra memory read (the <b>indirect cycle</b>) gets the real address.",
     "<b>Execute</b>: do the operation (ALU work, a memory read/write, or load a new address into PC for a jump).",
     "<b>Interrupt check</b>: if an enabled interrupt is waiting, run the <b>interrupt cycle</b> (save PC, load the ISR address into PC — see [[co-interrupts]]); otherwise go back to fetch.")
+ h("Register transfer language (RTL)")
+ table(["Notation", "Meaning"],
  ["R2 ← R1", "Copy the contents of R1 into R2 (R1 is unchanged)"],
  ["M[AR] or M[MAR]", "The memory word whose address is in AR"],
  ["P: R2 ← R1", "Do the transfer only when the <b>control function</b> P = 1 (for example T<sub>1</sub>: …)"],
  ["R1 ← R1 + R2, R3 ← R4", "The comma means <b>both at the same time</b> (in the same clock edge)"],
  ["IR(0–11)", "Bits 0 to 11 of IR (the address part)"],
  ["R1 ← R1 + R2' + 1", "Subtraction R1 − R2 by adding the 2's complement"])
+ h("Micro-operations of the instruction cycle")
+ p("Each line below is one clock step (T<sub>1</sub>, T<sub>2</sub>, …). Operations on one line happen together.")
+ code("""
FETCH        T1: MAR <- PC
             T2: MDR <- M[MAR],  PC <- PC + 1
             T3: IR  <- MDR

INDIRECT     T1: MAR <- IR(address)
(only if     T2: MDR <- M[MAR]
 I = 1)      T3: IR(address) <- MDR          (now IR holds the real address)

EXECUTE      T1: MAR <- IR(address)
ADD X        T2: MDR <- M[MAR]
             T3: AC  <- AC + MDR

INTERRUPT    T1: MDR <- PC
             T2: MAR <- save-address,  PC <- ISR-address
             T3: M[MAR] <- MDR                (old PC saved)
""")
+ p("Mano's basic computer writes the fetch and decode as: T<sub>0</sub>: AR ← PC; T<sub>1</sub>: IR ← M[AR], PC ← PC + 1; T<sub>2</sub>: D<sub>0</sub>…D<sub>7</sub> ← decode IR(12–14), AR ← IR(0–11), I ← IR(15); T<sub>3</sub>: if I = 1 then AR ← M[AR]. Its 16-bit instruction = 1 mode bit (I) + 3-bit opcode + 12-bit address, so it reaches 2<sup>12</sup> = 4096 words.")
+ h("The four kinds of micro-operation (Mano)")
+ table(["Type", "Examples"],
  ["<b>Register transfer</b>", "R2 ← R1; MAR ← PC"],
  ["<b>Arithmetic</b>", "Add, subtract (R1 + R2' + 1), increment, decrement, negate"],
  ["<b>Logic</b>", "AND, OR, XOR, complement; selective set (OR), selective clear (AND with complement), mask (AND), insert"],
  ["<b>Shift</b>", "Logical, circular (rotate) and arithmetic shifts"])
+ example("Start with <code>10110011</code>.<br>"
          "<b>Logical shift right</b> (0 enters on the left): <code>01011001</code>. <b>Logical shift left</b> (0 enters on the right): <code>01100110</code>.<br>"
          "<b>Arithmetic shift right</b> (sign bit is copied, keeps the sign; divides a signed number by 2): <code>11011001</code>.<br>"
          "<b>Circular shift (rotate) right</b> (the bit that falls off re-enters on the other side): <code>11011001</code>. <b>Rotate left</b>: <code>01100111</code>.<br>"
          "Arithmetic shift left is the same as logical shift left; it <b>overflows</b> if the sign bit changes.", "Worked example: shift micro-operations")
+ h("Clock, machine cycle and instruction cycle")
+ ul("<b>Clock cycle</b> (8085: <b>T-state</b>): one period of the clock, the smallest unit of time. At 2 GHz it is 0.5 ns.",
     "<b>Machine cycle</b>: the time for one bus operation (opcode fetch, memory read, memory write, I/O read, I/O write). In the 8085 an opcode fetch takes 4 T-states, a memory read or write 3.",
     "<b>Instruction cycle</b>: all machine cycles needed for one instruction. 8085 <code>MVI A, 32H</code> = opcode fetch (4) + memory read (3) = <b>7 T-states</b>.")
+ example("Count memory accesses (one-word instructions): <code>ADD X</code> (direct) = 1 fetch + 1 operand read = <b>2</b>. <code>ADD @X</code> (indirect) = 1 fetch + 1 read of the address + 1 operand read = <b>3</b>. "
          "A <b>two-word</b> <code>STORE X</code> = 2 fetches + 1 write = <b>3</b>. A register-to-register <code>ADD R1, R2</code> = only the <b>1</b> fetch.", "Worked example: memory references per instruction")
+ trap("The PC holds the address of the <b>next</b> instruction, not the current one — it is incremented <b>during the fetch</b>, so by the execute step it already points past the current instruction (this matters for PC-relative addressing). The <b>MAR</b> holds whatever address is being accessed now (instruction or data). The <b>IR</b> holds the instruction itself, not its address. The address bus is <b>one-way</b>; the data bus is two-way.")
+ trap("The von Neumann <b>bottleneck</b> is the single path between CPU and memory, not the slowness of the ALU. Harvard architecture allows <b>simultaneous</b> instruction fetch and data access. 8051 microcontroller = Harvard.", "Exam trap: architectures")
+ key("Stored-program concept = von Neumann (1945): program and data in the same memory → <b>von Neumann bottleneck</b>; Harvard = separate instruction and data memories and buses (DSPs, 8051); modern CPUs = modified Harvard (split L1 I-cache and D-cache). CPU = ALU + CU + registers. <b>PC</b> = next instruction address; <b>IR</b> = current instruction; <b>MAR</b> = address being accessed (width = address bits); <b>MDR/MBR</b> = data (width = word size); AC, SP, PSW/flags (C, Z, S, V, P, AC). Address bus unidirectional (n lines → 2<sup>n</sup> locations), data bus bidirectional, control bus. Common bus for n registers of m bits = m MUXes of n × 1 with log<sub>2</sub> n select lines. Instruction cycle: fetch (MAR ← PC; MDR ← M[MAR], PC ← PC + 1; IR ← MDR), decode, indirect, execute, interrupt. Micro-operation types: transfer, arithmetic, logic, shift. Arithmetic shift right keeps the sign.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-cpu\">CPU and instruction PYQs</a>.")
)),

S("co-isa", "Instruction Set: Formats, Opcode Bits, Instruction Types, Stack Machines and Endianness", (
plain("An <b>instruction</b> is one command the CPU understands, stored as a binary word. It is split into <b>fields</b>: the <b>opcode</b> (operation code — <i>what</i> to do, such as ADD or LOAD), and one or more <b>operand</b> or <b>address</b> fields (<i>on what</i>: a register number, a memory address or a constant). Some formats also have <b>mode bits</b> that say how to read the address field (see [[co-addressing]]).",
      "The full list of instructions a CPU understands is its <b>instruction set architecture</b> (ISA). How many address fields an instruction has, and how many bits each field gets, are the favourite numericals: a field that must name one of N things needs <b>⌈log<sub>2</sub> N⌉ bits</b>.",
      analogy="A form at a bank counter: one box says what you want (deposit, withdraw — the opcode), the other boxes give account numbers and amounts (the operands). A form with three boxes does a transfer in one go; a form with one box needs several trips to the counter. Fewer boxes make a smaller form but more forms.")
+ h("Fields and how many bits each needs")
+ ul("<b>Opcode bits</b> = ⌈log<sub>2</sub>(number of distinct operations)⌉. 45 instructions → ⌈log<sub>2</sub> 45⌉ = 6 bits (2<sup>5</sup> = 32 is too few).",
     "<b>Register field</b> = ⌈log<sub>2</sub>(number of registers)⌉. 64 registers → 6 bits; 24 registers → 5 bits.",
     "<b>Memory address field</b> = log<sub>2</sub>(number of addressable words). 64 K words → 16 bits.",
     "<b>Immediate field</b> of b bits holds 0 to 2<sup>b</sup> − 1 (unsigned) or −2<sup>b−1</sup> to 2<sup>b−1</sup> − 1 (signed, 2's complement).",
     "<b>Instruction length</b> = sum of all fields. In a fixed-length ISA, whatever is left over after opcode and register fields goes to the address or immediate field.")
+ h("Instruction formats by number of addresses")
+ table(["Format", "Example", "Meaning", "Typical machine"],
  ["<b>Three-address</b>", "ADD R1, A, B", "R1 ← M[A] + M[B]", "RISC register machines (ADD R1, R2, R3), VAX"],
  ["<b>Two-address</b>", "ADD R1, A", "R1 ← R1 + M[A] (first operand is also the destination)", "Most CISC, x86"],
  ["<b>One-address</b>", "ADD A", "AC ← AC + M[A] (the accumulator is implied)", "Accumulator machines, Mano's basic computer, 8085 (A register)"],
  ["<b>Zero-address</b>", "ADD", "Pop two values from the stack, push their sum", "Stack machines: Burroughs B5000, Java Virtual Machine, HP calculators"])
+ p("Mano's classic exercise: evaluate <b>X = (A + B) × (C + D)</b> in each format.")
+ code("""
THREE-ADDRESS (3 instructions)      TWO-ADDRESS (6 instructions)
  ADD R1, A, B    R1 <- A + B          MOV R1, A     R1 <- A
  ADD R2, C, D    R2 <- C + D          ADD R1, B     R1 <- R1 + B
  MUL X, R1, R2   X  <- R1 * R2        MOV R2, C     R2 <- C
                                       ADD R2, D     R2 <- R2 + D
                                       MUL R1, R2    R1 <- R1 * R2
                                       MOV X, R1     X  <- R1

ONE-ADDRESS (7 instructions)        ZERO-ADDRESS (8 instructions)
  LOAD  A     AC <- A                  PUSH A
  ADD   B     AC <- AC + B             PUSH B
  STORE T     T  <- AC                 ADD           TOS <- A + B
  LOAD  C     AC <- C                  PUSH C
  ADD   D     AC <- AC + D             PUSH D
  MUL   T     AC <- AC * T             ADD           TOS <- C + D
  STORE X     X  <- AC                 MUL           TOS <- (A+B)*(C+D)
                                       POP X

LOAD/STORE RISC (8 instructions): LOAD R1,A  LOAD R2,B  LOAD R3,C  LOAD R4,D
                                  ADD R1,R1,R2  ADD R3,R3,R4  MUL R1,R1,R3  STORE X,R1
""")
+ p("Counts: three-address <b>3</b>, two-address <b>6</b>, one-address <b>7</b>, zero-address <b>8</b>. The rule: <b>fewer address fields → shorter instructions but longer programs</b>. Note that the zero-address program still has addresses in PUSH and POP; only the arithmetic instructions are address-free.")
+ h("Expanding opcode")
+ p("When instructions have different numbers of address fields, the <b>opcode grows</b> into address bits that the shorter instructions do not need. Count by <b>leftover patterns</b>: each unused opcode pattern of the longer-address group can be extended by the freed bits.")
+ example("A computer has <b>32-bit instructions</b> and <b>12-bit addresses</b>. There are <b>250 two-address</b> instructions. How many one-address instructions can be added?<br>"
          "Two-address: 2 × 12 = 24 address bits, so the opcode has 32 − 24 = 8 bits → 2<sup>8</sup> = 256 patterns.<br>"
          "Used 250, so <b>6 patterns are free</b>. Each free pattern, with the 12 bits of the second address now used as extra opcode bits, gives 2<sup>12</sup> one-address instructions.<br>"
          "Maximum one-address instructions = 6 × 2<sup>12</sup> = 6 × 4096 = <b>24,576</b>.", "Numerical: expanding opcode (Mano)")
+ example("<b>16-bit instructions, 6-bit address field</b>. There are <b>12 two-address</b> instructions and <b>200 one-address</b> instructions. Find the maximum number of zero-address instructions.<br>"
          "Two-address: opcode = 16 − 2 × 6 = 4 bits → 16 patterns; 12 used, <b>4 free</b>.<br>"
          "One-address patterns available = 4 × 2<sup>6</sup> = 256; 200 used, <b>56 free</b>.<br>"
          "Zero-address = 56 × 2<sup>6</sup> = <b>3,584</b>.", "Numerical: three levels of expanding opcode")
+ example("GATE CS 2018: a processor has 16 integer registers and 64 floating-point registers, and a <b>2-byte (16-bit)</b> instruction. Type-1: 4 instructions with 3 integer registers; Type-2: 8 instructions with 2 FP registers; Type-3: 14 instructions with 1 integer + 1 FP register; Type-4: N instructions with 1 FP register. Maximum N?<br>"
          "Total encodings = 2<sup>16</sup> = 65,536. Integer register = 4 bits, FP register = 6 bits.<br>"
          "Type-1 uses 4 × 2<sup>4+4+4</sup> = 4 × 4096 = 16,384. Type-2 uses 8 × 2<sup>6+6</sup> = 8 × 4096 = 32,768. Type-3 uses 14 × 2<sup>4+6</sup> = 14 × 1024 = 14,336.<br>"
          "Left = 65,536 − 16,384 − 32,768 − 14,336 = 2,048. Each Type-4 instruction uses 2<sup>6</sup> = 64 encodings → N = 2,048 ÷ 64 = <b>32</b>.", "Numerical: counting encodings")
+ example("GATE CS 2014: 32-bit, one-word instructions, <b>64 registers</b>, <b>45 instructions</b>, each with two register operands and an unsigned immediate operand. Largest immediate value?<br>"
          "Opcode = ⌈log<sub>2</sub> 45⌉ = 6 bits. Two registers = 2 × 6 = 12 bits. Immediate = 32 − 6 − 12 = 14 bits. Largest value = 2<sup>14</sup> − 1 = <b>16,383</b>.", "Numerical: immediate field")
+ example("GATE CS 2016: <b>40</b> instructions, <b>24</b> general registers, 32-bit instruction = opcode + two register operands + immediate. Opcode = ⌈log<sub>2</sub> 40⌉ = 6, each register = ⌈log<sub>2</sub> 24⌉ = 5. Immediate = 32 − 6 − 10 = <b>16 bits</b>.", "Numerical: bits for the immediate field")
+ example("A machine has <b>60 operations</b>, <b>16 registers</b>, memory of <b>64 K words</b>; format = opcode + one register + one memory address. Length = ⌈log<sub>2</sub> 60⌉ + log<sub>2</sub> 16 + log<sub>2</sub> 65,536 = 6 + 4 + 16 = <b>26 bits</b>.<br>"
          "Reverse: a <b>24-bit</b> instruction with a 6-bit opcode and one register field (16 registers) leaves 24 − 6 − 4 = <b>14</b> address bits → direct addressing reaches 2<sup>14</sup> = <b>16 K words</b>.", "Numerical: instruction length and memory reach")
+ h("Byte-addressable vs word-addressable memory")
+ example("4 GB of memory. <b>Byte-addressable</b>: 4 × 2<sup>30</sup> = 2<sup>32</sup> bytes → <b>32 address bits</b>. <b>Word-addressable</b> with 32-bit (4-byte) words: 2<sup>32</sup> ÷ 4 = 2<sup>30</sup> words → <b>30 address bits</b>. "
          "In a byte-addressable machine with 4-byte instructions, PC advances by 4 after each fetch; in a word-addressable one, by 1.", "Worked example: address bits")
+ ul("<b>Alignment</b>: a 4-byte word is <b>aligned</b> if its address is a multiple of 4 (ends in binary 00). Unaligned accesses are slower or not allowed (many RISCs trap on them).")
+ h("Types of instructions")
+ table(["Type", "Purpose", "Examples"],
  ["<b>Data transfer</b>", "Move data; nothing is computed", "MOV, LOAD (LD), STORE (ST), PUSH, POP, XCHG, IN, OUT"],
  ["<b>Arithmetic</b>", "Calculations; set flags", "ADD, ADC (add with carry), SUB, SBB, INC, DEC, MUL, DIV, NEG, CMP (subtract, keep only flags)"],
  ["<b>Logical and bit</b>", "Bitwise operations", "AND, OR, XOR, NOT (CMA), TEST, CLR, SET"],
  ["<b>Shift and rotate</b>", "Move bits", "SHL/SAL, SHR, SAR, ROL, ROR, RCL, RCR (rotate through carry)"],
  ["<b>Control transfer</b> (program control)", "Change the PC", "JMP (unconditional), JZ/JNZ/JC (conditional branch), CALL, RET, skip, INT (software interrupt), IRET"],
  ["<b>I/O</b>", "Talk to devices (isolated I/O, see [[co-io]])", "IN, OUT"],
  ["<b>Machine / processor control</b>", "Change CPU state", "HLT, NOP, EI, DI, WAIT, LOCK"],
  ["String (CISC)", "Whole blocks of bytes", "MOVS, CMPS, REP prefix (8086)"])
+ ul("<b>Fixed-length</b> instructions (all RISC: 32 bits in MIPS, ARM, RISC-V) are easy to fetch and decode and suit pipelining. <b>Variable-length</b> instructions (x86: 1 to 15 bytes) give denser code but harder decoding.",
     "<b>CALL</b> pushes the return address (the PC) on the stack and jumps; <b>RET</b> pops it back into the PC. Nested and recursive calls need a stack.")
+ h("Stack-organised (zero-address) machines")
+ p("A <b>stack</b> is a last-in, first-out (LIFO) list in memory or in registers. The <b>stack pointer (SP)</b> holds the address of the top. Arithmetic instructions take their operands from the top of the stack and push the result.")
+ table(["Operation", "Stack that grows downward (most CPUs, Mano's memory stack)", "Stack that grows upward (Mano's register stack)"],
  ["PUSH", "SP ← SP − 1; M[SP] ← DR", "SP ← SP + 1; M[SP] ← DR"],
  ["POP", "DR ← M[SP]; SP ← SP + 1", "DR ← M[SP]; SP ← SP − 1"])
+ p("Expressions are evaluated in <b>reverse Polish (postfix) notation</b>: operands first, operator after. A + B → <code>A B +</code>; (A + B) × (C − D) → <code>A B + C D − ×</code>; A × B + C × D → <code>A B × C D × +</code>.")
+ example("Evaluate <code>3 4 + 5 2 − ×</code> on a stack.", "Worked example: postfix evaluation")
+ table(["Read", "Action", "Stack (top on the right)"],
  ["3", "PUSH 3", "3"], ["4", "PUSH 4", "3, 4"], ["+", "pop 4 and 3, push 7", "7"],
  ["5", "PUSH 5", "7, 5"], ["2", "PUSH 2", "7, 5, 2"], ["−", "pop 2 and 5, push 5 − 2 = 3", "7, 3"],
  ["×", "pop 3 and 7, push 21", "<b>21</b>"])
+ p("Stack machines: short instructions, simple compiler, no register allocation — but many memory accesses and hard to pipeline. Mano's 64-word register stack needs a <b>6-bit SP</b> and FULL / EMPTY flags.")
+ h("Endianness: byte order in memory")
+ p("A word of several bytes must be stored in several byte addresses. <b>Big-endian</b> puts the <b>most significant byte at the lowest address</b> ('big end first'); <b>little-endian</b> puts the <b>least significant byte at the lowest address</b>.")
+ table(["Address", "Big-endian (0x12345678)", "Little-endian (0x12345678)"],
  ["1000", "12", "78"], ["1001", "34", "56"], ["1002", "56", "34"], ["1003", "78", "12"])
+ table(["Byte order", "Used by"],
  ["<b>Big-endian</b>", "<b>Network byte order</b> (TCP/IP headers), Motorola 68000, IBM mainframes (System/360, z), SPARC (classic), Java class files"],
  ["<b>Little-endian</b>", "<b>Intel x86 / x86-64</b>, AMD, most ARM systems in practice, RISC-V, 8085/8086"],
  ["<b>Bi-endian</b> (switchable)", "ARM, PowerPC, MIPS, IA-64"])
+ trap("In expanding-opcode questions, count <b>free patterns × 2<sup>(freed bits)</sup></b> — do not simply subtract instruction counts. Opcode bits use the <b>ceiling</b> of log<sub>2</sub>: 33 to 64 instructions all need 6 bits. 'Little-endian stores the little end (LSB) at the lowest address.' x86 is little-endian; network order is big-endian.")
+ key("Instruction = opcode + address/operand fields (+ mode bits); field bits = ⌈log<sub>2</sub> N⌉. Three/two/one/zero-address formats; for X = (A + B)(C + D): 3, 6, 7, 8 instructions; fewer addresses → shorter instructions, more of them. One-address uses the <b>accumulator</b>; zero-address uses the <b>stack</b> (postfix). Expanding opcode: free patterns × 2<sup>freed bits</sup> (Mano: 250 two-address in 32-bit/12-bit → 6 × 4096 = 24,576 one-address). Immediate b bits → max 2<sup>b</sup> − 1 unsigned. Instruction types: data transfer, arithmetic, logical, shift, control transfer, I/O, machine control. Byte-addressable 4 GB → 32 bits. Big-endian = MSB at lowest address (network order, Motorola, IBM); little-endian = LSB at lowest address (x86).", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-cpu\">CPU and instruction PYQs</a>.")
)),

S("co-addressing", "Addressing Modes and Effective-Address Numericals", (
plain("An <b>addressing mode</b> is the rule that says how to turn the address field of an instruction into the actual operand. The address worked out is called the <b>effective address (EA)</b> — the real memory address where the operand sits. Different modes exist so that one short instruction can handle constants, variables, pointers, arrays, stacks and jumps.",
      "All the numericals reduce to one skill: for each mode, write the EA formula, then look up memory if needed. Count how many <b>extra memory reads</b> each mode needs — that is the other favourite question.",
      analogy="Finding a friend's gift. <b>Immediate</b>: the gift is in your hand. <b>Direct</b>: 'it is in locker 500'. <b>Indirect</b>: 'locker 500 has a note telling you which locker has the gift'. <b>Register</b>: it is in your own pocket. <b>Register indirect</b>: your pocket has a slip with the locker number. <b>Indexed</b>: 'start at locker 500 and walk i lockers'. <b>Relative</b>: 'it is 20 lockers to the right of where you are standing'.")
+ h("All addressing modes")
+ table(["Mode", "Address field holds", "Effective address / operand", "Extra memory reads for the operand", "Best for"],
  ["<b>Implied / implicit</b>", "Nothing — the operand is part of the opcode's meaning", "e.g. CMA complements AC; zero-address stack ADD", "0", "Accumulator and stack instructions"],
  ["<b>Immediate</b>", "The <b>operand itself</b>", "Operand = A (no EA)", "<b>0</b>", "<b>Constants</b>, initial values (x = 5)"],
  ["<b>Register</b>", "A register number", "Operand = R", "0", "Fast temporary values, loop counters"],
  ["<b>Direct</b> (absolute)", "The memory address", "EA = A", "<b>1</b>", "Global / static variables"],
  ["<b>Indirect</b> (memory indirect)", "Address of a word that holds the address", "EA = M[A]", "<b>2</b>", "<b>Pointers</b> kept in memory, passing parameters by reference"],
  ["<b>Register indirect</b>", "A register that holds the address", "EA = R", "1", "<b>Pointers</b> in registers (*p)"],
  ["<b>Displacement</b> (general)", "A register + a constant A", "EA = A + R", "1", "Covers the next three"],
  ["→ <b>PC-relative</b>", "Signed offset", "EA = <b>PC</b> + A (PC already points to the next instruction)", "1 (0 for a branch)", "<b>Branches</b>, <b>position-independent (relocatable) code</b>"],
  ["→ <b>Base register</b>", "Displacement; base register holds the start of a segment", "EA = R<sub>base</sub> + A", "1", "<b>Relocation</b> of programs; local variables via frame pointer; record fields"],
  ["→ <b>Indexed</b>", "Start address of an array; index register holds i", "EA = A + R<sub>index</sub>", "1", "<b>Arrays</b> (a[i])"],
  ["<b>Auto-increment</b>", "A register", "EA = R, <b>then</b> R ← R + d", "1", "Walking through arrays; stack POP"],
  ["<b>Auto-decrement</b>", "A register", "R ← R − d <b>first</b>, then EA = R", "1", "Walking backwards; stack PUSH"],
  ["Base + index (+ disp.)", "Two registers (+ constant)", "EA = R<sub>b</sub> + R<sub>i</sub> (+ A)", "1", "2-D arrays, arrays of records (x86)"],
  ["Scaled index", "Base, index, scale s", "EA = A + R<sub>b</sub> + R<sub>i</sub> × s (s = 1, 2, 4, 8)", "1", "Arrays of 2/4/8-byte elements (x86)"])
+ note("Hamacher writes auto-increment as <b>(Ri)+</b> and auto-decrement as <b>−(Ri)</b>, and increments by the <b>operand size</b> (1 for bytes, 4 for 32-bit words). Mano's example increments by 1 because his memory is word-addressable. Index vs base: in <b>indexed</b> mode the <i>address field</i> holds the array start and the <i>register</i> holds the offset; in <b>base</b> mode the <i>register</i> holds the start and the <i>field</i> holds the offset. The arithmetic is the same.")
+ h("The classic Mano numerical")
+ p("A two-word instruction is stored at addresses <b>200</b> and <b>201</b>: word 200 = 'Load to AC' + mode, word 201 = address field <b>500</b>. The next instruction is at <b>202</b>, so after fetching PC = 202. Register R1 = <b>400</b>, index register XR = <b>100</b>. Memory: M[399] = 450, M[400] = 700, M[500] = 800, M[600] = 900, M[702] = 325, M[800] = 300. Find the EA and the value loaded into AC for each mode.")
+ table(["Mode", "Working", "EA", "AC gets"],
  ["Direct", "EA = A = 500", "500", "<b>800</b>"],
  ["Immediate", "The operand is the address field itself (stored at 201)", "201", "<b>500</b>"],
  ["Indirect", "EA = M[500] = 800", "800", "<b>300</b>"],
  ["Relative", "EA = PC + A = 202 + 500", "702", "<b>325</b>"],
  ["Indexed", "EA = XR + A = 100 + 500", "600", "<b>900</b>"],
  ["Register", "Operand is in R1", "—", "<b>400</b>"],
  ["Register indirect", "EA = R1 = 400", "400", "<b>700</b>"],
  ["Auto-increment", "EA = R1 = 400, then R1 becomes 401", "400", "<b>700</b>"],
  ["Auto-decrement", "R1 becomes 399 first, EA = 399", "399", "<b>450</b>"])
+ example("An instruction is at address <b>300</b>, its address field at <b>301</b> holds <b>400</b>; R1 = <b>200</b>. EA for: <b>direct</b> = 400; <b>immediate</b> = 301 (the operand is in the instruction's own second word); <b>relative</b> = 302 + 400 = <b>702</b> (PC = 302 after fetching both words); <b>register indirect</b> = 200; <b>indexed</b> with R1 = 200 + 400 = <b>600</b>.", "Numerical: EA for five modes (Mano)")
+ h("PC-relative numericals")
+ example("A relative-mode branch is stored at decimal address <b>750</b> (a one-word instruction) and must branch to <b>500</b>. After the fetch, PC = 751. Offset = target − PC = 500 − 751 = <b>−251</b>. "
          "In 12-bit 2's complement: 4096 − 251 = 3845 = <code>1111 0000 0101</code> = <b>F05</b> hex.", "Numerical: finding the relative offset (Mano)")
+ example("Byte-addressable machine, <b>4-byte</b> instructions. A branch at <code>0x2000</code> has offset <code>0x40</code>. PC after fetch = 0x2004, so target = 0x2004 + 0x40 = <b>0x2044</b>. "
          "Word-addressable machine: a <b>2-word</b> branch at 1000 with offset −20 → PC = 1002 → target = 1002 − 20 = <b>982</b>.", "Numerical: branch target")
+ example("A 2-word PC-relative branch at address 620 must jump to 530 (word-addressable). PC = 622 after the fetch; offset = 530 − 622 = <b>−92</b>. "
          "If an exam says 'relative to the address of the current instruction', then offset = 530 − 620 = −90; read the question carefully.", "Numerical: backward branch")
+ trap("PC-relative uses the <b>updated</b> PC (address of the <b>next</b> instruction), because PC is incremented during the fetch. Add the full instruction length (in words or bytes) to the instruction's address first.")
+ h("Counting memory references")
+ example("Count all memory reads for <code>LOAD</code> with a one-word instruction: immediate = 1 (fetch only); register = 1; direct = 2; register indirect = 2; indexed = 2; <b>indirect = 3</b>. "
          "With a two-word instruction (address in the second word), add one more fetch to every mode except register and implied.", "Worked example: memory references per mode")
+ h("Which mode for which job")
+ table(["Programming need", "Mode", "C-like example"],
  ["Constant", "<b>Immediate</b>", "x = 5;"],
  ["Local or temporary variable kept in a register", "<b>Register</b>", "i++ in a loop counter"],
  ["Global / static variable", "<b>Direct</b>", "count = count + 1;"],
  ["Pointer", "<b>Register indirect</b> or <b>indirect</b>", "y = *p;"],
  ["Array element", "<b>Indexed</b> (or base + index, scaled)", "a[i]"],
  ["Stepping through an array; loops", "<b>Auto-increment / auto-decrement</b>", "*p++"],
  ["Stack push / pop", "Auto-decrement / auto-increment (via SP)", "function calls"],
  ["Relocatable / position-independent code; branches", "<b>PC-relative</b>", "if, while, goto"],
  ["Program relocation, segment start, local variables on a stack frame", "<b>Base register</b>", "x86 [BP + 8]"],
  ["Record (struct) field through a pointer", "Base + displacement", "p-&gt;field"])
+ ul("Classic matching question (GATE-style): <b>indirect → pointers</b>, <b>immediate → constants</b>, <b>auto-decrement → loops</b>, <b>indexed → arrays</b>, <b>relative → relocatable code</b>.",
     "<b>Fastest</b> to get the operand: immediate and register (no memory access). <b>Slowest</b>: memory indirect (two accesses).",
     "The size of an immediate operand is limited by the field width; the reach of direct addressing is limited by the address field width — base and indexed modes reach the whole memory using a full-width register.")
+ trap("Immediate mode has <b>no effective address</b> in memory — the operand is in the instruction. Indirect mode needs <b>two</b> memory accesses (one for the address, one for the operand). Auto-<b>decrement</b> decrements <b>before</b> use; auto-<b>increment</b> increments <b>after</b> use. Register indirect = one memory access; register = none.")
+ key("EA = effective address. Immediate: operand = A (constants, 0 accesses). Register: operand in R. Direct: EA = A (1 access). <b>Indirect: EA = M[A]</b> (2 accesses, pointers). Register indirect: EA = R. <b>Relative: EA = PC + A</b> with the updated PC (branches, <b>position-independent code</b>). Base: EA = R<sub>base</sub> + A (relocation). <b>Indexed: EA = A + R<sub>index</sub></b> (arrays). Auto-increment: use R then R + d; auto-decrement: R − d then use (stacks, loops). Mano table (A = 500, PC = 202, R1 = 400, XR = 100): direct 800, immediate 500, indirect 300, relative 325, indexed 900, register 400, register indirect 700, autoinc 700, autodec 450. Branch offset = target − (address of next instruction), in 2's complement.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-cpu\">CPU and instruction PYQs</a>.")
)),

S("co-control", "Control Unit: Hardwired vs Microprogrammed, Microinstructions and Control-Memory Numericals", (
plain("The <b>control unit</b> (CU) is the part of the CPU that makes things happen in the right order. For each instruction it switches on the right <b>control signals</b> at the right clock step — 'copy PC into MAR', 'read memory', 'ALU: add', 'load IR' and so on.",
      "There are two ways to build it. A <b>hardwired</b> CU makes the signals with fixed logic gates, flip-flops and decoders: very fast, but changing it means redesigning the circuit. A <b>microprogrammed</b> CU stores the signal patterns as words (<b>microinstructions</b>) in a small, fast memory called the <b>control memory</b>, and reads them out one by one: slower, but easy to change and extend.",
      analogy="A hardwired CU is a music box: the tune is fixed in the pins of the drum, plays fast, and you need a new drum for a new tune. A microprogrammed CU is a pianola (player piano) reading a paper roll: change the roll and it plays a new tune — but reading the roll takes a little time.")
+ h("What the control unit uses and produces")
+ ul("<b>Inputs</b>: the opcode (and mode bits) in IR, the <b>clock</b>, the <b>flags</b> (status bits such as Z and C, needed for conditional branches) and control-bus inputs (interrupt request, ready, bus grant).",
     "<b>Outputs</b>: control signals inside the CPU (register loads, ALU function select, bus select, increment PC) and on the control bus (memory read/write, I/O read/write, interrupt acknowledge).")
+ h("Hardwired control")
+ ul("Built from a <b>sequence counter</b> (timing), <b>decoders</b> and <b>combinational logic</b> gates. Mano's basic computer: a 4-bit sequence counter SC feeds a <b>4 × 16 decoder</b> giving timing signals T<sub>0</sub>–T<sub>15</sub>; the 3-bit opcode IR(12–14) feeds a <b>3 × 8 decoder</b> giving D<sub>0</sub>–D<sub>7</sub>; the I bit says direct/indirect. A control signal is an AND–OR expression of these, for example D<sub>1</sub>T<sub>4</sub>: DR ← M[AR] for ADD.",
     "Design methods: state table (finite-state machine, see [[co-fsm]]), delay-element method, sequence-counter method, PLA-based control.",
     "<b>Fast</b> — no control memory to read. Hard to design for large instruction sets, hard to modify or debug. Used in <b>RISC</b> processors.")
+ h("Microprogrammed control")
+ MICRO_SVG
+ table(["Term", "Meaning"],
  ["<b>Control word</b>", "A string of bits in which each bit (or field) says which control signals are on in one clock step"],
  ["<b>Microinstruction</b>", "A control word stored in control memory, usually with extra fields for the next address and branch condition"],
  ["<b>Microprogram</b> / microroutine", "The sequence of microinstructions that carries out one machine instruction (or the fetch cycle)"],
  ["<b>Micro-operation</b>", "One elementary register-transfer step (MAR ← PC) caused by control signals"],
  ["<b>Control memory</b> (control store)", "Fast memory, usually <b>ROM</b>, holding all microprograms. Writable control store (RAM) allows the instruction set to be changed"],
  ["<b>CAR</b>", "Control address register — address of the next microinstruction (the 'PC' of the microprogram)"],
  ["<b>CDR</b> / μIR", "Control data register / microinstruction register — holds the microinstruction just read"],
  ["<b>Sequencer</b> (next-address generator)", "Logic that loads CAR with the next address"],
  ["<b>Firmware</b>", "Microprograms are called firmware — between hardware and software"],
  ["Origin", "Proposed by <b>Maurice Wilkes</b> in <b>1951</b>; made popular by the IBM System/360 (1964)"])
+ h("How the next microinstruction is chosen (sequencing)")
+ ol("<b>Increment</b>: CAR ← CAR + 1 (next microinstruction in sequence).",
     "<b>Unconditional branch</b>: CAR ← address field of the microinstruction.",
     "<b>Conditional branch</b>: test a status bit (Z, C, I, …); if it is 1, CAR ← address field, else CAR ← CAR + 1. A MUX selects which status bit is tested.",
     "<b>Mapping</b>: at the end of the fetch routine, the opcode is turned into the start address of that instruction's microroutine.",
     "<b>Subroutine call and return</b>: save CAR + 1 in a subroutine register (SBR), later reload it.")
+ p("Two styles of next-address: <b>explicit</b> (every microinstruction carries a full next-address field — simple, wider words) and <b>implicit</b> (use a counter, and only branch microinstructions carry an address — narrower, needs an incrementer).")
+ example("Mano's mapping: a 4-bit opcode <code>1011</code> is mapped to the 7-bit control address <code>0 1011 00</code> = <b>0101100</b> (decimal <b>44</b>). The two zero bits at the end give every instruction a block of <b>4 microinstructions</b>; the leading 0 keeps addresses 0–63 for instruction routines. "
          "Mano's microinstruction is <b>20 bits</b>: F1, F2, F3 (3 bits each, three micro-operation fields) + CD (2-bit condition) + BR (2-bit branch type) + AD (7-bit address), and the control memory is <b>128 × 20</b>.", "Worked example: Mano's mapping and format")
+ h("Horizontal vs vertical microprogramming")
+ table(["Feature", "Horizontal", "Vertical"],
  ["Control field", "<b>One bit per control signal</b> (unencoded)", "<b>Encoded</b> fields; each field names one signal of a group"],
  ["Microinstruction width", "<b>Wide</b> (often 50–100+ bits)", "<b>Narrow</b> (≈ 16–30 bits)"],
  ["Decoders needed", "<b>None</b>", "Yes — a decoder per field (adds delay)"],
  ["Parallelism", "Any number of signals can be on together — high", "Limited to one signal per field"],
  ["Speed", "<b>Faster</b>", "Slower"],
  ["Control memory size", "Larger", "Smaller"],
  ["Flexibility to write", "Harder (like assembly with many bits)", "Easier (looks like machine code)"])
+ ul("<b>Nanoprogramming</b> (two-level control, Motorola 68000): a narrow micro-memory points to a small nano-memory that holds the wide horizontal words. It saves control-memory space when many microinstructions share the same control words.",
     "Rule of thumb for vertical encoding: put signals that are <b>never on at the same time</b> (mutually exclusive) into the same field. A field for a group of <i>n</i> signals needs ⌈log<sub>2</sub>(n + 1)⌉ bits — the extra code means 'none of them'.")
+ h("Control-memory numericals")
+ example("GATE CS 1996: a microprogrammed CU must generate <b>25 control signals</b>, and at most <b>two</b> are active at once. Minimum control-word bits?<br>"
          "Use two encoded fields, each able to name any one of the 25 signals or 'none' = 26 codes → ⌈log<sub>2</sub> 26⌉ = 5 bits. Two fields = <b>10 bits</b>. (Horizontal would need 25 bits.)", "Numerical: vertical encoding")
+ example("GATE CS 2004: microinstructions are <b>26 bits</b> wide: a <b>13-bit</b> micro-operation field, a next-address field X and a MUX-select field Y. The MUX has <b>8 status bits</b> as inputs. Find X, Y and the control-memory size.<br>"
          "Y must select one of 8 inputs → Y = log<sub>2</sub> 8 = <b>3 bits</b>. X = 26 − 13 − 3 = <b>10 bits</b>. Control memory = 2<sup>10</sup> = <b>1024 words</b> (of 26 bits).", "Numerical: field sizes and control-memory words")
+ example("A horizontal CU has <b>48 control signals</b>, must test one of <b>4 conditions</b>, and holds <b>1024 microinstructions</b> (explicit next address).<br>"
          "Control field = 48 bits; condition select = log<sub>2</sub> 4 = 2 bits; next address = log<sub>2</sub> 1024 = 10 bits.<br>"
          "Microinstruction width = 48 + 2 + 10 = <b>60 bits</b>. Control memory = 1024 × 60 = 61,440 bits = <b>7.5 KB</b>.", "Numerical: microinstruction width and control-memory size")
+ example("46 control signals fall into <b>5 mutually exclusive groups</b> of 6, 13, 3, 20 and 4 signals. Vertical (encoded) control field = ⌈log<sub>2</sub> 7⌉ + ⌈log<sub>2</sub> 14⌉ + ⌈log<sub>2</sub> 4⌉ + ⌈log<sub>2</sub> 21⌉ + ⌈log<sub>2</sub> 5⌉ = 3 + 4 + 2 + 5 + 3 = <b>17 bits</b>, against <b>46 bits</b> horizontal — a saving of 29 bits per microinstruction.", "Numerical: field encoding")
+ note("Some textbooks and keys use ⌈log<sub>2</sub> n⌉ per group (no 'none' code) when a group always has exactly one active signal. These notes add 1 for 'none', which is what the GATE 1996 answer (10 bits) needs; state your assumption if an option differs.")
+ h("Hardwired vs microprogrammed")
+ table(["Feature", "Hardwired", "Microprogrammed"],
  ["Built from", "Gates, flip-flops, decoders, sequence counter", "Control memory + sequencer + CAR/CDR"],
  ["Speed", "<b>Faster</b>", "Slower (a control-memory read per step)"],
  ["Changing / adding instructions", "Redesign the circuit", "<b>Rewrite the microprogram</b>"],
  ["Design and debugging of complex ISAs", "Difficult", "Systematic, easier"],
  ["Cost for a large instruction set", "High", "Lower"],
  ["Emulating another ISA", "No", "Possible (load other microcode)"],
  ["Typical use", "<b>RISC</b> (MIPS, ARM, SPARC)", "<b>CISC</b> (x86 complex instructions, IBM 360, VAX)"])
+ trap("<b>Horizontal = more bits, faster, no decoders, more parallel. Vertical = fewer bits, slower, needs decoders.</b> 'Horizontal microprogramming uses one bit per signal, needs no decoders and has longer microinstructions' — all three statements are true. CAR is to microprograms what PC is to programs. Control memory is normally <b>ROM</b>. RISC prefers <b>hardwired</b> control.")
+ key("CU generates control signals from opcode + clock + flags. <b>Hardwired</b>: gates, sequence counter + decoders (Mano: 4 × 16 timing decoder, 3 × 8 opcode decoder); fast, inflexible, RISC. <b>Microprogrammed</b> (Wilkes 1951): control memory (ROM) holds microprograms; CAR (address), CDR/μIR (data), sequencer, mapping logic; flexible, slower, CISC; microcode = firmware. Sequencing: increment, branch, conditional branch on flags, mapping (Mano: opcode → 0xxxx00), subroutine. <b>Horizontal</b>: 1 bit per signal, wide, fast, no decoders; <b>vertical</b>: encoded fields ⌈log<sub>2</sub>(n + 1)⌉ bits each, narrow, slow. Width = control bits + condition-select bits + next-address bits; control memory = 2<sup>address bits</sup> words × width. GATE 1996: 25 signals, 2 active → 10 bits. GATE 2004: 26 = 13 + X + Y, 8 flags → Y = 3, X = 10, 1024 words.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-cpu\">CPU and control-unit PYQs</a>.")
)),

S("co-risc", "RISC vs CISC, Flynn's Taxonomy and Parallel Processors", (
plain("<b>CISC</b> (Complex Instruction Set Computer) gives the programmer many powerful instructions — one instruction may read memory, compute and write back. <b>RISC</b> (Reduced Instruction Set Computer) gives a small set of simple, fixed-size instructions that each take about one clock cycle, and only LOAD and STORE touch memory. RISC moves the complexity into the <b>compiler</b>; CISC keeps it in the <b>hardware</b>.",
      "Beyond one CPU, <b>Flynn's taxonomy</b> sorts computers by how many instruction streams and data streams they handle at once: SISD, SIMD, MISD and MIMD. Modern chips use all the tricks: pipelines, several instructions per cycle (superscalar), many cores and GPUs.",
      analogy="CISC is a Swiss army knife with a special tool for every job — handy, but heavy and slow to open the right blade. RISC is a cook with a few sharp, simple knives used very quickly, one cut per beat. SIMD is a teacher saying 'everyone write 5' to a whole class at once; MIMD is a class where every student works on a different sum.")
+ h("RISC vs CISC")
+ table(["Feature", "RISC", "CISC"],
  ["Number of instructions", "Few, simple (often &lt; 100–150)", "Many (hundreds), some very complex"],
  ["Instruction length", "<b>Fixed</b> (usually 32 bits)", "<b>Variable</b> (x86: 1–15 bytes)"],
  ["Formats and addressing modes", "Few formats; few modes (register, immediate, displacement)", "Many formats; many modes (up to 12–24)"],
  ["Memory access", "<b>Load/store architecture</b>: only LOAD and STORE use memory; arithmetic is register-to-register", "Arithmetic can use memory operands directly"],
  ["Cycles per instruction", "About <b>1</b> (with pipelining)", "Several (variable)"],
  ["Control unit", "<b>Hardwired</b>", "Usually <b>microprogrammed</b>"],
  ["Registers", "<b>Many</b> (32 or more; register windows)", "Fewer (8–16 in classic x86)"],
  ["Pipelining", "Easy and efficient", "Harder (variable length, complex instructions)"],
  ["Code size", "Larger (more instructions per program)", "Smaller (denser code)"],
  ["Complexity lies in", "<b>Compiler</b> (software)", "<b>Hardware</b> (microcode)"],
  ["Examples", "<b>ARM, MIPS, SPARC, PowerPC, RISC-V</b>, Alpha, PA-RISC", "<b>Intel x86</b>, AMD x86-64, VAX, Motorola 68000, IBM System/360"])
+ p("Execution time = instruction count × CPI × clock period (see [[co-perf]]). <b>CISC</b> lowers the <i>instruction count</i>; <b>RISC</b> lowers the <i>CPI</i> and the <i>clock period</i>.")
+ ul("History: <b>IBM 801</b> (John Cocke, 1970s) was the first RISC design; <b>Berkeley RISC I</b> (David Patterson, 1980–82, the name 'RISC') led to SPARC; <b>Stanford MIPS</b> (John Hennessy, 1981) led to MIPS. ARM (Acorn, 1985) now powers almost every phone. RISC-V (Berkeley, 2010) is an open, royalty-free ISA.",
     "Modern x86 chips are CISC outside but RISC inside: the decoder breaks each x86 instruction into simple <b>micro-ops</b> that run on a RISC-like superscalar core.",
     "RISC features to tick in an MCQ: load/store, fixed-length, few addressing modes, hardwired control, many registers, single-cycle execution, pipelining, optimising compiler, delayed branch.")
+ h("Register windows (Berkeley RISC, SPARC)")
+ p("Procedure calls are frequent, and saving registers to memory on every call is slow. A large register file is split into overlapping <b>windows</b>. Each procedure sees: <b>global</b> registers (shared by all), its own <b>local</b> registers, and two <b>common/overlap</b> groups — one shared with the caller (incoming parameters) and one shared with the callee (outgoing parameters). A call just moves the window pointer; parameters pass with <b>no copying</b>.")
+ ul("Registers visible to one procedure (window size) = <b>L + 2C + G</b>.",
     "Total registers in the file = <b>(L + C) × W + G</b>, where G = globals, L = locals per window, C = common (overlap) registers, W = number of windows.")
+ example("Mano: G = 10, L = 10, C = 6, W = 4. Window = 10 + 2 × 6 + 10 = <b>32</b> registers. Register file = (10 + 6) × 4 + 10 = <b>74</b> registers.<br>"
          "SPARC-style: G = 8, L = 8, C = 8, W = 8. Window = 8 + 16 + 8 = <b>32</b>; file = (8 + 8) × 8 + 8 = <b>136</b> registers.", "Numerical: register windows")
+ h("Flynn's taxonomy (1966)")
+ table(["Class", "Instruction streams", "Data streams", "Examples"],
  ["<b>SISD</b>", "Single", "Single", "Classic uniprocessor von Neumann machine (pipelined or not), old PCs"],
  ["<b>SIMD</b>", "Single", "Multiple", "<b>Array and vector processors</b> (ILLIAC IV, Cray vector units), <b>GPUs</b>, MMX/SSE/AVX and ARM NEON instructions"],
  ["<b>MISD</b>", "Multiple", "Single", "<b>Rare / mostly theoretical</b>; systolic arrays, fault-tolerant redundant computers (Space Shuttle flight control)"],
  ["<b>MIMD</b>", "Multiple", "Multiple", "<b>Multiprocessors, multicore CPUs, clusters</b>, distributed systems, supercomputers"])
+ ul("SPMD (single program, multiple data) is the common way to program MIMD machines (MPI). NVIDIA calls its GPU model <b>SIMT</b> (single instruction, multiple threads) — a form of SIMD.",
     "Pipelined processors are counted as SISD by most books; a few list pipelines under MISD. For MCQs: MISD = 'least used / no commercial machine'.")
+ h("Multiprocessors, multicore and GPUs")
+ table(["Kind", "Memory", "Communication", "Notes"],
  ["<b>Shared-memory multiprocessor</b> (tightly coupled)", "One address space shared by all CPUs", "Through shared variables", "<b>UMA / SMP</b> (uniform access time) or <b>NUMA</b> (local memory faster than remote). Needs cache coherence (MESI, see [[co-cacheperf]])"],
  ["<b>Distributed-memory multicomputer</b> (loosely coupled)", "Each node has private memory", "<b>Message passing</b> (MPI) over a network", "Clusters, most supercomputers; scales to thousands of nodes"],
  ["<b>Multicore</b>", "Several cores on one chip, usually sharing an L3 cache", "Shared memory", "MIMD on a chip; Intel Core, AMD Ryzen, Apple M-series"],
  ["<b>GPU</b>", "Own high-bandwidth memory (GDDR/HBM)", "Thousands of simple cores run the same code on different data", "Graphics, AI, scientific work; SIMD/SIMT; high throughput, not low latency"])
+ ul("<b>Simultaneous multithreading (SMT)</b> — Intel <b>Hyper-Threading</b>: one core runs two threads at once by sharing its execution units, so one physical core appears as two logical CPUs.",
     "Interconnects: shared bus, crossbar switch, multistage networks (omega), mesh, hypercube. A crossbar for p processors and m memories needs p × m switches.",
     "Speedup of a parallel machine is limited by the serial part of the program — <b>Amdahl's law</b> in [[co-perf]].")
+ h("Superscalar, VLIW and superpipelining")
+ table(["Feature", "Superscalar", "VLIW (very long instruction word)", "Superpipelined"],
  ["Idea", "Hardware issues <b>2 or more instructions per cycle</b> to several execution units", "<b>Compiler</b> packs several independent operations into one long instruction", "Many more, shorter pipeline stages, so a faster clock"],
  ["Who finds parallelism", "<b>Hardware</b> at run time (dynamic scheduling, out-of-order, register renaming)", "<b>Compiler</b> at compile time (static scheduling)", "—"],
  ["Hardware complexity", "High", "Low (simple decoding)", "Medium"],
  ["Ideal CPI", "&lt; 1 (IPC &gt; 1)", "&lt; 1", "≈ 1, but shorter cycle"],
  ["Examples", "Intel Pentium (2-issue) onwards, all modern x86 and ARM cores", "Intel <b>Itanium</b> (IA-64, EPIC), TI C6x DSPs, Transmeta Crusoe", "MIPS R4000"])
+ example("A <b>2-issue</b> superscalar with a <b>4-stage</b> pipeline runs <b>100</b> independent instructions. Ideal time = k + (n − m)/m = 4 + (100 − 2)/2 = <b>53 cycles</b> (m = issue width). A scalar 4-stage pipeline needs k + n − 1 = <b>103 cycles</b>. Speedup = 103 / 53 ≈ <b>1.94</b> (close to the issue width 2).", "Numerical: ideal superscalar time")
+ note("Formula used is Hwang's T(m, 1) = k + (n − m)/m cycles. Some books approximate the superscalar time as k + n/m − 1 (= 53 here as well). Both tend to a speedup of m for large n.")
+ trap("GPUs and vector processors = <b>SIMD</b>; multicore CPUs and clusters = <b>MIMD</b>; ordinary uniprocessor = <b>SISD</b>; <b>MISD</b> is the rarely built one. In VLIW the <b>compiler</b> schedules; in superscalar the <b>hardware</b> does. 'RISC programs are shorter' is false — CISC programs are shorter; RISC instructions are simpler. RISC uses <b>hardwired</b>, CISC <b>microprogrammed</b> control.")
+ key("RISC: few simple fixed-length instructions, load/store, register-to-register arithmetic, many registers (register windows), CPI ≈ 1, hardwired, easy pipelining, compiler does the work (ARM, MIPS, SPARC, PowerPC, RISC-V). CISC: many variable-length instructions, many addressing modes, memory operands, microprogrammed, smaller code (x86, VAX, 68000). Register window = L + 2C + G; file = (L + C)W + G. Flynn: SISD (uniprocessor), SIMD (vector/array, GPU, SSE), MISD (rare), MIMD (multiprocessor, multicore, cluster). Shared memory UMA/SMP vs NUMA; distributed memory = message passing. Superscalar = hardware issues several instructions per cycle (CPI &lt; 1); VLIW = compiler bundles them (Itanium); superpipelining = deeper pipeline; SMT = Hyper-Threading.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-cpu\">CPU and RISC/CISC PYQs</a>.")
)),

]
