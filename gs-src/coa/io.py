from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 8 — Input/Output, Buses and Microprocessors"
NAV = "I/O, Buses &amp; 8085/8086"

DMA_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 310" role="img" aria-label="DMA transfer. The CPU, main memory, the DMA controller and the I/O device are on the system bus. The device raises DMA request (DRQ) to the DMA controller. The controller raises bus request (BR, HOLD) to the CPU. The CPU finishes its current bus cycle and answers with bus grant (BG, HLDA). The controller gives DMA acknowledge (DACK) to the device, and data moves between the device and memory over the bus without passing through the CPU. When the word count reaches zero the controller interrupts the CPU.">
  <rect class="d-box" x="40" y="20" width="160" height="60" rx="6"/>
  <text class="d-label" x="120" y="46" text-anchor="middle">CPU</text>
  <text class="d-sub" x="120" y="66" text-anchor="middle">floats its bus lines</text>
  <rect class="d-box" x="300" y="20" width="160" height="60" rx="6"/>
  <text class="d-label" x="380" y="46" text-anchor="middle">Main memory</text>
  <text class="d-sub" x="380" y="66" text-anchor="middle">RAM</text>
  <text class="d-sub" x="500" y="38">Data goes device ⇄ memory</text>
  <text class="d-sub" x="500" y="56">directly over the bus,</text>
  <text class="d-sub" x="500" y="74">not through the CPU</text>
  <path class="d-line-accent" d="M30 120H730"/>
  <text class="d-accent-text" x="500" y="112">system bus: address, data, control</text>
  <path class="d-line" d="M180 80V120"/>
  <path class="d-line" d="M380 80V120"/>
  <path class="d-line" d="M380 120V170"/>
  <path class="d-line" d="M640 120V170"/>
  <rect class="d-fill-accent" x="300" y="170" width="160" height="72" rx="6"/><rect class="d-box-accent" x="300" y="170" width="160" height="72" rx="6"/>
  <text class="d-accent-text" x="380" y="192" text-anchor="middle">DMA controller</text>
  <text class="d-sub" x="380" y="212" text-anchor="middle">address register</text>
  <text class="d-sub" x="380" y="230" text-anchor="middle">word count · control</text>
  <rect class="d-box" x="560" y="170" width="160" height="72" rx="6"/>
  <text class="d-label" x="640" y="200" text-anchor="middle">I/O device</text>
  <text class="d-sub" x="640" y="220" text-anchor="middle">(disk, network card)</text>
  <path class="d-line" d="M300 185H100V88"/><path class="d-arrow" d="M100 82l-4 8h8z"/>
  <text class="d-sub" x="160" y="180">BR (HOLD) ↑</text>
  <path class="d-line" d="M140 80V225H292"/><path class="d-arrow" d="M298 225l-8-4v8z"/>
  <text class="d-sub" x="160" y="219">BG (HLDA) →</text>
  <path class="d-line" d="M560 190H468"/><path class="d-arrow" d="M462 190l8-4v8z"/>
  <text class="d-sub" x="512" y="184" text-anchor="middle">DRQ</text>
  <path class="d-line" d="M460 225H552"/><path class="d-arrow" d="M558 225l-8-4v8z"/>
  <text class="d-sub" x="512" y="219" text-anchor="middle">DACK</text>
  <text class="d-sub" x="20" y="272">① CPU loads address, count, direction ② device raises DRQ ③ DMAC raises BR/HOLD ④ CPU ends its bus cycle, gives BG/HLDA</text>
  <text class="d-sub" x="20" y="294">⑤ DMAC sends DACK and moves the data, updating address and count ⑥ count = 0 → DMAC releases the bus and interrupts the CPU</text>
</svg>
<figcaption>Direct memory access. The CPU only sets the transfer up and is told when it is finished; in between, the DMA controller is the <b>bus master</b> and moves the data itself. The CPU can grant the bus at the end of any <b>bus (machine) cycle</b> — it does not have to wait for the instruction to finish.</figcaption>
</figure>
"""

DAISY_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="Daisy-chain priority interrupt. Three devices share one interrupt request line to the CPU. The CPU's interrupt acknowledge signal enters device 1 at its priority-in input, and passes from each device's priority-out to the next device's priority-in. A device that has requested an interrupt blocks the acknowledge and puts its vector address on the data bus. Device 1, nearest the CPU, has the highest priority.">
  <path class="d-line" d="M20 30H740"/>
  <text class="d-sub" x="380" y="22" text-anchor="middle">data bus: the device that keeps the acknowledge puts its vector address (VAD) here</text>
  <rect class="d-box" x="20" y="60" width="130" height="90" rx="6"/>
  <text class="d-label" x="85" y="94" text-anchor="middle">CPU</text>
  <text class="d-sub" x="85" y="114" text-anchor="middle">INTACK out</text>
  <text class="d-sub" x="85" y="140" text-anchor="middle">INT in</text>
  <rect class="d-box-accent" x="210" y="60" width="140" height="90" rx="6"/>
  <text class="d-accent-text" x="280" y="84" text-anchor="middle">Device 1</text>
  <text class="d-sub" x="280" y="100" text-anchor="middle">highest priority</text>
  <rect class="d-box" x="400" y="60" width="140" height="90" rx="6"/>
  <text class="d-label" x="470" y="84" text-anchor="middle">Device 2</text>
  <rect class="d-box" x="590" y="60" width="140" height="90" rx="6"/>
  <text class="d-label" x="660" y="84" text-anchor="middle">Device 3</text>
  <text class="d-sub" x="660" y="100" text-anchor="middle">lowest priority</text>
  <text class="d-mono" x="218" y="126">PI</text><text class="d-mono" x="342" y="126" text-anchor="end">PO</text>
  <text class="d-mono" x="408" y="126">PI</text><text class="d-mono" x="532" y="126" text-anchor="end">PO</text>
  <text class="d-mono" x="598" y="126">PI</text><text class="d-mono" x="722" y="126" text-anchor="end">PO</text>
  <path class="d-line-accent" d="M150 122H202"/><path class="d-arrow-accent" d="M208 122l-8-4v8z"/>
  <path class="d-line-accent" d="M350 122H392"/><path class="d-arrow-accent" d="M398 122l-8-4v8z"/>
  <path class="d-line-accent" d="M540 122H582"/><path class="d-arrow-accent" d="M588 122l-8-4v8z"/>
  <path class="d-line" d="M280 60V30M470 60V30M660 60V30"/>
  <path class="d-line" d="M280 150V190M470 150V190M660 150V190"/>
  <path class="d-line" d="M660 190H85V158"/><path class="d-arrow" d="M85 152l-4 8h8z"/>
  <text class="d-sub" x="380" y="210" text-anchor="middle">one shared interrupt-request line (wired-OR): any device can raise INT</text>
  <text class="d-accent-text" x="380" y="238" text-anchor="middle">acknowledge passes PI → PO only through devices that are NOT requesting</text>
</svg>
<figcaption>Daisy-chain priority. Priority is fixed by <b>position</b>: the device electrically nearest the CPU wins. It needs very few wires, but a far device can be starved, and the acknowledge signal is slowed by every device it passes through. The same idea is used for <b>bus arbitration</b> with the bus-grant line.</figcaption>
</figure>
"""

SEGMENT_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 210" role="img" aria-label="8086 physical address calculation. Segment register CS equals 2000 hex. Shift it left by 4 bits, which is the same as multiplying by 16, giving 20000 hex. Add the 16-bit offset IP equal to 1234 hex. The 20-bit physical address is 21234 hex.">
  <text class="d-label" x="40" y="40">Segment (CS)</text>
  <text class="d-mono" x="420" y="40" text-anchor="end">2 0 0 0 H</text>
  <text class="d-sub" x="470" y="40">16-bit segment register</text>
  <text class="d-label" x="40" y="74">× 16 (shift left 4 bits)</text>
  <rect class="d-fill-accent" x="300" y="56" width="132" height="26" rx="4"/>
  <text class="d-mono" x="420" y="74" text-anchor="end">2 0 0 0 0 H</text>
  <text class="d-sub" x="470" y="74">segment base: a 0 nibble appended</text>
  <text class="d-label" x="40" y="108">+ Offset (IP)</text>
  <text class="d-mono" x="420" y="108" text-anchor="end">1 2 3 4 H</text>
  <text class="d-sub" x="470" y="108">16-bit offset (effective address)</text>
  <path class="d-line" d="M290 122H440"/>
  <text class="d-accent-text" x="40" y="146">= Physical address</text>
  <rect class="d-box-accent" x="300" y="128" width="132" height="28" rx="4"/>
  <text class="d-mono" x="420" y="147" text-anchor="end">2 1 2 3 4 H</text>
  <text class="d-sub" x="470" y="146">20 bits → 1 MB address space</text>
  <text class="d-sub" x="40" y="186">The BIU's address adder (Σ) does this for every memory access. One segment covers base … base + FFFFH (64 KB).</text>
</svg>
<figcaption>How the 8086 makes a 20-bit address from two 16-bit numbers: <b>physical address = segment × 10H + offset</b>. Here CS:IP = 2000H:1234H points to 21234H, and the code segment spans 20000H to 2FFFFH.</figcaption>
</figure>
"""

SECTIONS = [

S("co-io", "I/O Organisation: Interfaces, Programmed I/O, Interrupt-Driven I/O and DMA", (
plain("Input/output (I/O) devices — keyboard, disk, printer, network card — are far slower than the CPU and each works in its own way. An <b>I/O interface</b> (I/O module, controller) sits between the bus and the device and makes it look simple to the CPU.",
      "There are three ways to move data between a device and memory: the CPU keeps checking the device itself (<b>programmed I/O</b>), the device taps the CPU on the shoulder when it is ready (<b>interrupt-driven I/O</b>), or a helper chip moves whole blocks while the CPU does other work (<b>DMA</b>).",
      analogy="Waiting for a parcel. Programmed I/O: you stand at the door checking every minute and do nothing else. Interrupt-driven: you work, and the courier rings the bell, but you still carry each box in yourself. DMA: you hire a helper who receives all the boxes and stacks them in the storeroom, then tells you once when everything is done.")
+ h("Why an I/O interface is needed")
+ ul("Devices use different signals, data formats and speeds from the CPU (a printer is electromechanical, a keyboard sends a character at a time).",
     "Devices are much slower, so data must be <b>buffered</b> and the timing <b>synchronised</b>.",
     "The interface does: address decoding (recognise its own port address), command decoding, data buffering, status reporting (busy / ready / error), error detection, and conversion (serial ↔ parallel, voltage levels).",
     "Typical registers in an interface: <b>data register</b> (data in/out buffer), <b>status register</b> (ready, busy, error flags), <b>control register</b> (commands, mode).",
     "Mano's four kinds of I/O command: <b>control</b> (start the device), <b>status</b> (test a flag), <b>data output</b>, <b>data input</b>.")
+ h("Isolated I/O vs memory-mapped I/O")
+ table(["", "Isolated I/O (I/O-mapped, port-mapped)", "Memory-mapped I/O"],
  ["Address space", "<b>Separate</b> addresses for I/O ports and for memory", "I/O registers take part of the <b>memory</b> address space"],
  ["Instructions", "Special <b>IN</b> and <b>OUT</b> instructions", "Ordinary memory instructions (MOV, LOAD, STORE, ADD …)"],
  ["Control lines", "Separate I/O read/write lines (IOR, IOW) or an IO/M signal", "Same MEMR / MEMW lines"],
  ["Memory space", "Whole memory space left for memory", "Some memory addresses are used up by I/O"],
  ["Flexibility", "Few instructions and addressing modes for I/O", "Any instruction and addressing mode works on I/O registers"],
  ["Examples", "Intel 8085 (256 ports, 8-bit port address), x86 (64K ports, 16-bit port address)", "ARM, MIPS, Motorola 68000; most modern devices on PCIe"])
+ h("The three modes of data transfer")
+ table(["", "Programmed I/O", "Interrupt-driven I/O", "DMA"],
  ["Who checks readiness?", "CPU, by <b>polling</b> the status flag in a loop (busy waiting)", "Device sends an <b>interrupt</b> when ready", "DMA controller"],
  ["Who moves the data?", "CPU (each word passes through a CPU register)", "CPU, inside the interrupt service routine", "<b>DMA controller</b>, directly between device and memory"],
  ["CPU involvement", "<b>Highest</b> — CPU is tied up the whole time", "One interrupt per word or small group", "<b>Lowest</b> — only at the start (set-up) and the end (one interrupt)"],
  ["Best for", "Very simple or very fast devices; embedded systems", "Slow devices with small data (keyboard, mouse)", "<b>Block transfer</b> by fast devices (disk, network, graphics)"],
  ["Weakness", "Wastes CPU time", "Overhead of saving and restoring state on every interrupt", "Extra hardware; competes with the CPU for the bus"])
+ example("CPU at 500 MHz; one poll (check the device and move the data) costs 400 clock cycles. (Hennessy–Patterson.) "
          "<br><b>Mouse</b> polled 30 times a second: 30 × 400 = 12,000 cycles/s → 12,000 ÷ 500×10<sup>6</sup> = <b>0.0024%</b> of the CPU. Harmless. "
          "<br><b>Floppy disk</b> sending 50 KB/s in 2-byte units: 25,000 polls/s × 400 = 10<sup>7</sup> cycles/s → <b>2%</b>. "
          "<br><b>Hard disk</b> sending 4 MB/s in 16-byte units: 250,000 polls/s × 400 = 10<sup>8</sup> cycles/s → <b>20%</b> of the CPU just for polling.", "Numerical: polling overhead")
+ example("Same hard disk (4 MB/s, 16 bytes per transfer), now <b>interrupt-driven</b>, 500 cycles per interrupt: 250,000 × 500 = 1.25 × 10<sup>8</sup> cycles/s → <b>25%</b> of the CPU — no better, because the disk is always busy. "
          "<br>With <b>DMA</b>: set-up 1,000 cycles + completion interrupt 500 cycles = 1,500 cycles per 8 KB block. At 4,000 KB/s that is 500 blocks/s × 1,500 = 750,000 cycles/s → <b>0.15%</b>. DMA is the clear winner for a fast block device.", "Numerical: interrupt and DMA overhead")
+ example("A device transfers <b>10 KB/s</b>, one byte at a time. The interrupt overhead is 4 µs per byte; the transfer itself takes negligible time. What is the minimum performance gain of interrupt mode over program-controlled mode? "
          "<br>One byte arrives every 1 ÷ 10,000 s = 100 µs. Programmed I/O keeps the CPU busy-waiting the whole 100 µs; interrupt mode costs only 4 µs. "
          "<br>Gain = 100 ÷ 4 = <b>25</b> (GATE 2005).", "Numerical: interrupt vs programmed I/O")
+ h("Direct memory access (DMA)")
+ p("A <b>DMA controller</b> (DMAC) has an <b>address register</b> (where in memory), a <b>word-count register</b> (how many words) and a <b>control register</b> (read or write, mode). The CPU fills these, then forgets about the transfer. Intel's 8257 and 8237 are 4-channel DMA controllers.")
+ DMA_SVG
+ table(["DMA mode", "How the bus is used", "Effect on the CPU", "DMA speed"],
  ["<b>Burst</b> (block) mode", "DMAC keeps the bus until the <b>whole block</b> is transferred", "CPU cannot use the bus for the whole block (it may still run from cache)", "<b>Fastest</b>"],
  ["<b>Cycle stealing</b>", "DMAC takes the bus for <b>one word</b> (one bus cycle), then returns it; repeats", "CPU is delayed by one bus cycle now and then — slowed, not stopped", "Medium"],
  ["<b>Transparent</b> (hidden) mode", "DMAC uses the bus only in cycles when the CPU is <b>not</b> using it (decode, ALU work)", "<b>No slowdown</b> at all", "<b>Slowest</b>; needs logic to detect free cycles"])
+ trap("The CPU can hand the bus to DMA at the end of any <b>bus (machine) cycle</b>, even in the middle of an instruction. An <b>interrupt</b>, by contrast, is recognised only at the <b>end of the current instruction</b>. 'DMA breakpoints' are many per instruction; the 'interrupt breakpoint' is one.")
+ h("DMA numericals")
+ p("<b>Cycle stealing</b>: % of time the CPU is blocked = (time the DMA holds the bus for one word) ÷ (time between two words). If a question gives a <b>preparation time X</b> (device getting a word ready, bus free) and a <b>transfer time Y</b> (bus held), many coaching keys use Y ÷ X for cycle stealing (preparation of the next word overlaps the transfer) and Y ÷ (X + Y) for burst mode; follow what the question describes.")
+ example("A device delivers 2 MB/s; the DMA moves one 2-byte word per stolen cycle; one memory cycle = 100 ns. "
          "<br>Words per second = 2×10<sup>6</sup> ÷ 2 = 10<sup>6</sup> → one word every 1 µs. CPU blocked = 100 ns ÷ 1 µs = <b>10%</b>.", "Numerical: cycle-stealing percentage")
+ example("Disk: 512 sectors per track, 1 KB per sector, <b>3,000 rpm</b>. Cycle-stealing DMA sends one 4-byte word per DMA cycle; memory cycle = 40 ns. Maximum percentage of time the CPU is blocked? "
          "<br>One rotation = 60 ÷ 3000 = 20 ms, and one track (512 KB) passes in that time → rate = 512 × 1024 B ÷ 20 ms = 26,214,400 B/s. "
          "<br>One 4-byte word every 4 ÷ 26,214,400 s ≈ 152.6 ns. Blocked = 40 ÷ 152.6 ≈ <b>26%</b> (closest GATE option: 25%).", "Numerical: cycle stealing from a disk")
+ example("Data preparation time X = 500 ns per word, transfer time Y = 50 ns. Cycle stealing (overlapped preparation): Y ÷ X = 50 ÷ 500 = <b>10%</b>. Burst mode (same convention): Y ÷ (X + Y) = 50 ÷ 550 ≈ <b>9.1%</b>.", "Numerical: preparation and transfer times")
+ example("A burst-mode DMA moves a 1 KB block, one byte per 50 ns bus cycle. The CPU is kept off the bus for 1,024 × 50 ns = <b>51.2 µs</b>.", "Numerical: burst-mode hold time")
+ example("A DMA controller's data-count register is <b>16 bits</b>. A file of 29,154 KB must be moved from disk to byte-addressable memory. Minimum number of times the DMAC must get the bus? "
          "<br>One grant can move at most 2<sup>16</sup> bytes = 64 KB. 29,154 ÷ 64 = 455.5 → <b>456</b> (GATE 2016).", "Numerical: DMA count register")
+ h("I/O processors and channels")
+ p("An <b>I/O processor</b> (IOP) or <b>I/O channel</b> is a small processor that runs its own I/O programs (channel programs, made of channel command words) from memory, so the CPU only starts the program and is interrupted at the end. Mainframes (IBM System/360 and its successors) use channels.")
+ table(["Channel type", "Works with"],
  ["<b>Selector channel</b>", "One <b>high-speed</b> device at a time (disk, tape); serves it for a whole block"],
  ["<b>Multiplexer channel</b> (byte multiplexer)", "Many <b>low-speed</b> devices at once, interleaving them byte by byte (terminals, card readers, printers)"],
  ["Block multiplexer channel", "Several high-speed devices, interleaving whole blocks"])
+ table(["Evolution of I/O (Stallings)", "Step"],
  ["1", "CPU controls the device directly"],
  ["2", "A controller (I/O module) is added; CPU uses programmed I/O"],
  ["3", "Interrupts are added"],
  ["4", "DMA: the I/O module reaches memory directly"],
  ["5", "The I/O module becomes a processor with its own instruction set (I/O channel)"],
  ["6", "The I/O module gets its own local memory too (I/O processor), e.g. a full computer controlling terminals"])
+ key("I/O interface: data, status and control registers; address decoding, buffering, synchronisation. <b>Isolated I/O</b> = separate address space + IN/OUT (8085: 256 ports, x86: 64K); <b>memory-mapped I/O</b> = I/O in memory space, any memory instruction (ARM, 68000). "
      "Programmed I/O = CPU polls (busy wait, most CPU time); interrupt-driven = device interrupts, CPU still moves each word; <b>DMA</b> = DMAC moves blocks, CPU interrupted only at the end. "
      "DMA signals: DRQ → DMAC → BR/HOLD → CPU → BG/HLDA → DACK. Modes: <b>burst</b> (fastest, CPU blocked for the block), <b>cycle stealing</b> (one word at a time), <b>transparent</b> (only free cycles, no CPU slowdown, slowest). "
      "CPU yields to DMA after a <b>bus cycle</b>; serves an interrupt after an <b>instruction</b>. Cycle-stealing % = bus time per word ÷ time between words. "
      "Count register of n bits → at most 2<sup>n</sup> units per grant. Channels: selector (one fast device), multiplexer (many slow devices).", "Most likely to be asked")
+ note("OS view of I/O: <a href=\"operating-systems.html#s30\">I/O: Interrupts, Polling, DMA &amp; Buffering</a>. Real exam questions: <a href=\"cs-pyq.html#p-coa-io\">COA I/O PYQs</a>.")
)),

S("co-interrupts", "Interrupts: Types, Priority, the Interrupt Cycle and Latency", (
plain("An <b>interrupt</b> is a signal that makes the CPU stop what it is doing (after finishing the current instruction), save its place, run a special routine called the <b>interrupt service routine</b> (ISR, interrupt handler), and then return exactly where it left off.",
      "Interrupts let slow devices get attention only when they need it, let the OS take back control (timer), and report errors (divide by zero, page fault).",
      analogy="You are reading a book and the doorbell rings. You put a bookmark in (save the program counter), answer the door (run the ISR), then return to the marked page (return from interrupt). If the doorbell and the phone ring together, you decide which to answer first (priority). A fire alarm cannot be ignored (non-maskable).")
+ h("Kinds of interrupt")
+ table(["Kind", "Caused by", "Examples"],
  ["<b>Hardware (external)</b>", "A signal on an interrupt pin from a device", "Keyboard, disk done, timer tick, network packet"],
  ["<b>Software</b> interrupt", "An <b>instruction</b> in the program", "INT n (x86), RST n (8085), SVC/SWI system call, breakpoint INT 3"],
  ["<b>Internal</b> interrupt / <b>exception</b> (Mano calls these <b>traps</b>)", "An error or special condition inside the CPU while executing", "Divide by zero, overflow, invalid opcode, page fault, protection violation"],
  ["<b>Maskable</b>", "Can be disabled (ignored) by software", "8085 RST 7.5/6.5/5.5, INTR; 8086 INTR"],
  ["<b>Non-maskable</b> (NMI)", "Cannot be disabled — for emergencies", "Power failure, memory parity error; 8085 <b>TRAP</b>; 8086 <b>NMI</b> pin"],
  ["<b>Vectored</b>", "The ISR address is <b>fixed</b> or supplied by hardware", "8085 TRAP, RST 7.5, 6.5, 5.5; 8086 type numbers"],
  ["<b>Non-vectored</b>", "The device must supply the address (or an instruction) during acknowledge", "8085 <b>INTR</b> (device puts an RST or CALL instruction on the data bus)"],
  ["Edge vs level triggered", "Edge: responds to a transition (latched). Level: responds while the line is held high", "8085: RST 7.5 edge; RST 6.5, 5.5, INTR level; TRAP both"])
+ table(["Exception class (x86)", "When reported", "Return address", "Example"],
  ["<b>Fault</b>", "Before the instruction completes", "The <b>same</b> instruction is re-executed", "Page fault, segment not present"],
  ["<b>Trap</b>", "After the instruction completes", "The <b>next</b> instruction", "Breakpoint (INT 3), overflow (INTO), software interrupt"],
  ["<b>Abort</b>", "Severe error; location may be unknown", "No reliable return", "Double fault, hardware failure"])
+ h("What happens on an interrupt (the interrupt cycle)")
+ ol("The device raises an interrupt request (IRQ).",
     "The CPU <b>finishes the current instruction</b>, then checks for pending interrupts (in the interrupt cycle that follows the execute cycle) if interrupts are enabled (interrupt-enable flip-flop IEN / IF = 1).",
     "The CPU acknowledges (INTA) and, for vectored interrupts, gets the ISR address (vector).",
     "It saves the <b>program counter</b> and the status register (PSW / flags) — usually on the <b>stack</b> — and disables further interrupts.",
     "It loads the PC with the ISR address and runs the ISR. The ISR saves any other registers it will use.",
     "At the end, a <b>return-from-interrupt</b> instruction (IRET, RETI) restores the PC and flags, and the interrupted program continues.")
+ p("In Mano's basic computer the interrupt cycle is: RT<sub>0</sub>: AR ← 0, TR ← PC; RT<sub>1</sub>: M[AR] ← TR, PC ← 0; RT<sub>2</sub>: PC ← PC + 1, IEN ← 0, R ← 0, SC ← 0. The return address goes to location 0 and the ISR starts at location 1 (which holds a branch to the real ISR).")
+ table(["Interrupt (ISR call)", "Subroutine call (CALL)"],
  ["Started by a hardware signal or an event, at an unpredictable time", "Started by an instruction at a known point"],
  ["Saves PC <b>and flags (PSW)</b>", "Saves only the PC (return address)"],
  ["Returns with IRET / RETI", "Returns with RET"],
  ["Address from a vector table or fixed location", "Address is in the instruction"])
+ h("Handling several devices: priority")
+ table(["Method", "How it decides", "Pros", "Cons"],
  ["<b>Software polling</b>", "One common ISR checks each device's status flag in a fixed order; the order is the priority", "No extra hardware; priority easily changed", "<b>Slow</b> when many devices"],
  ["<b>Daisy chaining</b> (serial priority)", "Acknowledge passes from device to device; the first requesting device keeps it and sends its vector", "Few wires; simple", "Priority fixed by position; far devices may starve; slow chain"],
  ["<b>Parallel priority</b> (Mano)", "A <b>priority encoder</b> plus an <b>interrupt mask register</b>; the highest unmasked request gives the vector address", "Fast; priorities can be masked by software", "More hardware"],
  ["<b>PIC</b> — Programmable Interrupt Controller (Intel 8259A)", "A chip that accepts 8 requests, resolves priority and sends the vector to the CPU", "Programmable modes (fully nested, rotating, special mask); can be <b>cascaded</b>", "Extra chip (modern PCs use the APIC)"])
+ DAISY_SVG
+ p("<b>8259A facts</b>: 8 interrupt inputs (IR0–IR7); <b>cascading</b> one master with up to 8 slaves gives <b>64</b> interrupt levels; programmed with ICW1–ICW4 (initialisation) and OCW1–OCW3 (operation command words); in fully nested mode IR0 has the highest priority.")
+ p("<b>Nested interrupts</b>: a higher-priority interrupt may interrupt a running ISR if the ISR re-enables interrupts. A lower or equal one must wait.")
+ h("Interrupt latency and overhead numericals")
+ p("<b>Interrupt latency</b> = time from the request until the first instruction of the ISR runs. Worst case = time to finish the <b>longest</b> instruction + time to save the context (PC, flags, registers) + time to fetch the vector and jump (+ time interrupts are disabled by other code).")
+ example("A 100 MHz CPU: longest instruction 20 cycles, saving PC, flags and registers 30 cycles, fetching the vector and jumping 10 cycles. "
          "<br>Worst-case latency = 20 + 30 + 10 = 60 cycles = 60 × 10 ns = <b>600 ns</b>.", "Numerical: worst-case latency")
+ example("A device interrupts 1,000 times a second, and each interrupt (entry + ISR + return) takes 50 µs. CPU time used = 1,000 × 50 µs = 50 ms per second = <b>5%</b>.", "Numerical: interrupt load")
+ example("An ISR takes 20 µs, plus 5 µs of entry/exit overhead. The maximum rate the CPU could handle (doing nothing else) = 1 ÷ 25 µs = <b>40,000 interrupts per second</b>. Above that, requests are lost.", "Numerical: maximum interrupt rate")
+ h("Interrupt vectors in Intel processors")
+ table(["Processor", "Vector rule", "Examples"],
  ["8085", "RST n jumps to address <b>8 × n</b> (hex)", "RST 0 → 0000H, RST 1 → 0008H, RST 7 → 0038H; TRAP (4.5) → <b>0024H</b>; RST 5.5 → 002CH; RST 6.5 → 0034H; RST 7.5 → <b>003CH</b>"],
  ["8086", "Interrupt vector table at 00000H–003FFH (1 KB): <b>256 types × 4 bytes</b> (IP then CS); type n's entry is at <b>4 × n</b>", "Type 0 divide error, 1 single step (TF), <b>2 NMI</b>, 3 breakpoint (1-byte INT 3), 4 overflow (INTO); INT 21H entry at 84H"])
+ trap("An interrupt is serviced only after the <b>current instruction finishes</b> (DMA can step in after any bus cycle). The CPU saves the <b>PC and flags</b> — not the whole memory. A software interrupt (INT, RST) is an <b>instruction</b>, so it is synchronous; hardware interrupts are asynchronous.")
+ key("Types: hardware (external), software (INT/RST/SVC), internal = exception (Mano: trap); maskable vs <b>non-maskable</b> (power failure; 8085 TRAP, 8086 NMI); vectored vs non-vectored (8085 INTR). "
      "x86 exceptions: fault (re-execute, page fault), trap (next instruction, INT 3), abort. "
      "Sequence: finish instruction → check IEN → acknowledge → save PC + flags on stack → jump to ISR via vector → IRET. "
      "Priority: polling (software, slow), <b>daisy chain</b> (position = priority, starvation), parallel (priority encoder + mask), <b>8259 PIC</b> (8 inputs, cascade to 64). "
      "Latency = longest instruction + context save + vector fetch. Load = rate × ISR time. "
      "8085 vector = 8n (TRAP 0024H, 7.5 → 003CH); 8086 IVT 1 KB, 256 × 4 bytes, type n at 4n, type 2 = NMI.", "Most likely to be asked")
)),

S("co-bus", "Buses: Types, Width, Timing, Arbitration and Standards", (
plain("A <b>bus</b> is a shared set of wires that connects the CPU, memory and I/O. Only one device can send on it at a time. The <b>system bus</b> has three parts: the <b>address bus</b> (which location), the <b>data bus</b> (the data itself) and the <b>control bus</b> (read or write, timing, requests).",
      "The width of the address bus decides <b>how much memory</b> can be addressed; the width and speed of the data bus decide <b>how fast</b> data moves. When several devices want the bus, <b>arbitration</b> decides who gets it.",
      analogy="A bus is like a single-lane road shared by many houses. The address is the house number, the data is the parcel, and the control signals are the traffic lights. Only one vehicle may use the lane at a time, so a traffic policeman (the arbiter) decides who goes next.")
+ h("The three buses")
+ table(["Bus", "Carries", "Direction", "Width tells you"],
  ["<b>Address bus</b>", "Address of the memory location or I/O port", "<b>Unidirectional</b> (CPU → memory/I/O)", "<b>Addressable memory</b> = 2<sup>n</sup> locations for n lines"],
  ["<b>Data bus</b>", "The data being read or written", "<b>Bidirectional</b>", "Bits moved per transfer (often the word size)"],
  ["<b>Control bus</b>", "Memory read/write, I/O read/write, clock, reset, interrupt request/acknowledge, bus request/grant, ready", "Individual lines in either direction", "—"])
+ h("Address-bus width numericals")
+ table(["Address lines", "Locations", "Byte-addressable memory", "Processor"],
  ["16", "2<sup>16</sup>", "<b>64 KB</b>", "8085, 8080, Z80"],
  ["20", "2<sup>20</sup>", "<b>1 MB</b>", "8086, 8088"],
  ["24", "2<sup>24</sup>", "<b>16 MB</b>", "80286"],
  ["32", "2<sup>32</sup>", "<b>4 GB</b>", "80386, 80486, Pentium"],
  ["36", "2<sup>36</sup>", "64 GB", "Pentium Pro and later with PAE"],
  ["48 (virtual, typical x86-64)", "2<sup>48</sup>", "256 TB", "x86-64 (4-level paging)"])
+ example("A CPU has a 24-bit address bus and a 32-bit data bus, and memory is <b>word addressable</b> (one 32-bit word per address). "
          "<br>Locations = 2<sup>24</sup> = 16M words; memory = 16M × 4 B = <b>64 MB</b>. (If it were byte addressable: 2<sup>24</sup> B = 16 MB.)", "Numerical: word-addressable memory size")
+ example("How many address lines for 1 MB of byte-addressable memory? log₂ 2<sup>20</sup> = <b>20</b>. For 4 GB: <b>32</b>. For 256 KB of 16-bit words, word addressable: 256 KB ÷ 2 = 128K words → log₂ 2<sup>17</sup> = <b>17</b> lines.", "Numerical: lines needed")
+ h("Bus bandwidth")
+ p("<b>Bandwidth = bytes per transfer × transfers per second</b> (= data-bus width ÷ 8 × clock rate ÷ cycles per transfer).")
+ example("A 32-bit bus at 100 MHz, one transfer per clock: 4 B × 100 M = <b>400 MB/s</b>. If each transfer needs 2 clocks: <b>200 MB/s</b>. "
          "<br>PCI (32-bit, 33 MHz): 4 × 33.33 M ≈ <b>133 MB/s</b>.", "Numerical: bus bandwidth")
+ h("Synchronous vs asynchronous buses")
+ table(["", "Synchronous bus", "Asynchronous bus"],
  ["Timing", "A shared <b>clock</b>; every event happens on clock edges", "No clock; uses <b>handshaking</b> signals (request / acknowledge)"],
  ["Speed", "Fast, simple logic", "Adapts to devices of any speed; each step waits for the reply"],
  ["Weakness", "Every device must keep up with the clock; clock skew limits length", "Handshake overhead on every transfer"],
  ["Examples", "PCI, the processor–memory bus, DDR memory bus", "Older buses (Unibus, early SCSI), many I/O protocols"])
+ example("A synchronous bus has a 50 ns clock and each bus step (send address, send data) takes one clock; an asynchronous bus needs 40 ns per handshake step; the bus is 32 bits wide; memory takes 200 ns to read a word. (Hennessy–Patterson.) "
          "<br><b>Synchronous</b>: send address 50 + memory read 200 + send data 50 = 300 ns → 4 B ÷ 300 ns = <b>13.3 MB/s</b>. "
          "<br><b>Asynchronous</b>: step 1 = 40 ns; steps 2–4 overlap the memory read, so max(3 × 40, 200) = 200 ns; steps 5–7 = 3 × 40 = 120 ns. Total 360 ns → 4 B ÷ 360 ns = <b>11.1 MB/s</b>.", "Numerical: synchronous vs asynchronous bandwidth")
+ h("Handshaking and asynchronous data transfer (Mano)")
+ table(["Method", "How it works", "Weakness"],
  ["<b>Strobe control</b>", "One control line (strobe) says 'data is valid now'. Source-initiated or destination-initiated", "The sender never learns whether the receiver actually took the data"],
  ["<b>Two-wire handshaking</b>", "Source-initiated: 'data valid' → receiver answers 'data accepted'. Destination-initiated: 'ready for data' → source answers 'data valid'", "Slightly slower; a timeout detects a dead unit"])
+ p("<b>Asynchronous serial transmission</b> sends each character framed by a <b>start bit</b> (0) and one or more <b>stop bits</b> (1); the line idles at 1. A <b>UART</b> (universal asynchronous receiver-transmitter; Intel 8251 is a USART) does the conversion. <b>Baud rate</b> = signal changes per second (equal to bit rate for two-level signals).")
+ example("A link at 9,600 bit/s sends characters with 1 start bit, 8 data bits and 1 stop bit (10 bits per character). "
          "<br>Characters per second = 9600 ÷ 10 = <b>960</b>. Efficiency = 8 ÷ 10 = <b>80%</b>. "
          "<br>Mano's teletype: 11 bits per character (1 start, 8 data, 2 stop) at 10 characters per second → <b>110 baud</b>.", "Numerical: asynchronous serial transfer")
+ h("Bus arbitration")
+ p("A device that can take control of the bus is a <b>bus master</b> (CPU, DMA controller); the rest are slaves. Arbitration picks one master when several request the bus.")
+ table(["Method", "How", "Control lines for n masters", "Pros / cons"],
  ["<b>Daisy chaining</b> (centralised)", "One bus-request line shared; <b>bus grant</b> passes serially through the masters; the first requester in line keeps it", "Fixed: bus request, bus grant, bus busy (3 lines) — does not grow with n", "Cheap, simple; priority fixed by position, starvation, a faulty device breaks the chain, slow"],
  ["<b>Polling</b> (centralised)", "The arbiter puts device numbers (poll count) on address lines in turn; the requesting device answers", "⌈log₂ n⌉ poll lines + request + busy", "Priority programmable; slower than independent request"],
  ["<b>Independent request</b> (centralised)", "Each master has its own request and grant line to the arbiter (with a priority encoder)", "<b>2n</b> (n requests + n grants), plus bus busy", "<b>Fastest</b>, flexible priority; most wires"],
  ["<b>Distributed</b> arbitration", "No central arbiter; each device puts its ID on shared lines and the highest ID wins (self-selection), or collision detection", "Shared ID lines", "No single point of failure; more complex logic"])
+ example("8 masters. Daisy chain: 3 control lines (BR, BG, BB). Polling: log₂ 8 = 3 poll lines + BR + BB = 5. Independent request: 8 request + 8 grant = 16 (+ BB).", "Numerical: arbitration lines")
+ h("Bus structures")
+ ul("<b>Dedicated</b> lines (one job each) vs <b>multiplexed</b> lines (address and data share wires at different times — 8085's AD0–AD7 and 8086's AD0–AD15, separated with the <b>ALE</b> signal): fewer pins, but slower.",
     "<b>Single-bus</b> systems are simple but everything competes. <b>Bus hierarchy</b> (Stallings): a fast <b>local / processor–memory bus</b>, a <b>system bus</b>, and slower <b>expansion (I/O) buses</b> joined by bridges.",
     "Modern PCs replace shared parallel buses with <b>point-to-point serial links</b> (PCIe, QPI/UPI, Infinity Fabric, DMI).",
     "A bus transaction = address phase + data phase. A <b>bus cycle</b> is one read or write; it may take several clock cycles (wait states are added for slow devices using the READY line).")
+ h("Bus and interface standards")
+ table(["Standard", "Type", "Speed / width", "Used for"],
  ["ISA", "Parallel, shared", "8/16-bit, 8.33 MHz (~8–16 MB/s)", "Original IBM PC/AT expansion bus"],
  ["EISA, VESA local bus (VLB)", "Parallel", "32-bit", "1990s successors of ISA"],
  ["<b>PCI</b> (Intel, 1992)", "Parallel, shared, synchronous", "32-bit at 33 MHz = <b>133 MB/s</b>; 64-bit/66 MHz = 533 MB/s", "Expansion cards (replaced by PCIe)"],
  ["AGP", "Parallel, point-to-point", "32-bit, 66 MHz, 1×–8× (up to 2.1 GB/s)", "Graphics cards (before PCIe)"],
  ["<b>PCI Express (PCIe)</b>", "<b>Serial</b>, point-to-point lanes (×1, ×4, ×8, ×16)", "Per lane per direction: 1.0 = 2.5 GT/s (250 MB/s), 2.0 = 5 GT/s (500 MB/s), 3.0 = 8 GT/s (~985 MB/s), 4.0 = 16 GT/s (~2 GB/s), 5.0 = 32 GT/s (~4 GB/s), 6.0 = 64 GT/s (PAM4, ~8 GB/s), 7.0 = 128 GT/s (spec 2025)", "Graphics cards, NVMe SSDs, network cards"],
  ["<b>USB</b> 1.0 / 1.1", "Serial", "Low speed 1.5 Mbps; Full speed <b>12 Mbps</b>", "Keyboards, mice"],
  ["<b>USB 2.0</b> (2000)", "Serial", "High speed <b>480 Mbps</b>", "General peripherals"],
  ["<b>USB 3.x</b>", "Serial", "3.0 / 3.1 Gen 1 / 3.2 Gen 1 = <b>5 Gbps</b> (SuperSpeed); 3.1 Gen 2 = 10 Gbps; 3.2 Gen 2×2 = 20 Gbps", "Drives, docks"],
  ["<b>USB4</b>", "Serial, Type-C only", "<b>40 Gbps</b>; USB4 v2.0 = 80 Gbps (120 Gbps one way)", "Docks, displays; based on Thunderbolt 3"],
  ["Thunderbolt", "Serial, carries PCIe + DisplayPort", "TB3/TB4 = 40 Gbps; TB5 = 80 Gbps (120 boost)", "Apple / Intel laptops"],
  ["IDE / PATA (ATA)", "Parallel, 40/80-wire ribbon", "Up to 133 MB/s (ATA-133)", "Old hard disks, CD drives"],
  ["<b>SATA</b>", "Serial", "I = 1.5 Gb/s (150 MB/s), II = 3 Gb/s (300 MB/s), <b>III = 6 Gb/s (600 MB/s)</b>", "Hard disks, SATA SSDs"],
  ["SCSI / SAS", "Parallel SCSI → Serial Attached SCSI", "SAS-3 12 Gb/s, SAS-4 22.5 Gb/s", "Servers"],
  ["<b>NVMe</b>", "Protocol over PCIe", "Several GB/s", "Fast SSDs (M.2, U.2)"],
  ["<b>HDMI</b>", "Serial (TMDS / FRL), audio + video", "1.4 = 10.2 Gbps, 2.0 = 18 Gbps, 2.1 = 48 Gbps, 2.2 = 96 Gbps", "TVs, monitors"],
  ["DisplayPort", "Serial, packet based", "1.4 = 32.4 Gbps; 2.0/2.1 = up to 80 Gbps", "Monitors"],
  ["RS-232", "Serial, asynchronous", "Up to ~20 kbps (standard), longer cables at low speed", "Old COM ports, industrial"],
  ["IEEE 1394 (FireWire)", "Serial", "400 / 800 Mbps", "Old camcorders, Macs"],
  ["I²C / SPI / CAN", "Serial, on-board and embedded", "I²C: 2 wires (SDA, SCL); SPI: 4 wires (MOSI, MISO, SCLK, SS); CAN: vehicles", "Sensors, microcontrollers, cars"])
+ trap("GT/s (transfers per second) is not the same as GB/s: PCIe 1.0 and 2.0 lose 20% to <b>8b/10b</b> encoding, PCIe 3.0–5.0 only ~1.5% (<b>128b/130b</b>). USB, SATA and PCIe are <b>serial</b>; PCI, ISA, PATA and parallel SCSI are <b>parallel</b>. The address bus is <b>unidirectional</b>; the data bus is <b>bidirectional</b>.")
+ key("System bus = address (unidirectional, width n → 2<sup>n</sup> locations) + data (bidirectional, width = bits per transfer) + control. "
      "16 lines → 64 KB (8085), 20 → 1 MB (8086), 24 → 16 MB (80286), 32 → 4 GB. Word addressable: multiply locations by word size. "
      "Bandwidth = bytes per transfer × transfers/s. Synchronous = clock (fast, PCI); asynchronous = handshake (any speed). "
      "Arbitration: daisy chain (3 lines, position priority, starvation), polling (log₂n lines), <b>independent request (2n lines, fastest)</b>, distributed (no arbiter). "
      "Serial async frame: start bit + data + stop bit(s); 9600 bps with 10-bit frames = 960 chars/s. "
      "USB 1.1 = 12 Mbps, <b>USB 2.0 = 480 Mbps</b>, USB 3.0 = 5 Gbps, USB4 = 40 Gbps; SATA III = 6 Gb/s; PCI = 133 MB/s; PCIe 3.0 ≈ 1 GB/s per lane, doubling each generation.", "Most likely to be asked")
)),

S("co-micro", "Microprocessors: 8085, 8086 and the Intel Family", (
plain("A <b>microprocessor</b> is a whole CPU on one chip. Exams ask about two classic Intel chips: the <b>8085</b> (8-bit, 1976) and the <b>8086</b> (16-bit, 1978, ancestor of today's x86 PCs).",
      "For each, learn: how wide the data and address buses are (and so how much memory it can address), its registers and flags, its interrupts, a few pins, and the most common instructions. For the 8086, learn <b>segmentation</b>: how a 20-bit address is made from two 16-bit numbers.",
      analogy="Segmentation is like addresses in a big city: 'Block 2000, house 1234'. The block (segment) tells you the neighbourhood's starting point and the house number (offset) tells you how far in to walk. Two different block-and-house pairs can lead to the same door.")
+ h("Intel 8085 at a glance")
+ table(["Feature", "8085"],
  ["Word size", "<b>8-bit</b> microprocessor (8-bit data bus, 8-bit ALU)"],
  ["Address bus", "<b>16 lines</b> → 2<sup>16</sup> = <b>64 KB</b> of memory"],
  ["Pins / package / supply", "<b>40-pin</b> DIP, single <b>+5 V</b> supply, NMOS, about 6,500 transistors"],
  ["Clock", "Crystal frequency is <b>divided by 2</b>: 6 MHz crystal → <b>3 MHz</b> operation (one T-state = 333 ns); 8085A-2: 5 MHz"],
  ["Multiplexed bus", "<b>AD0–AD7</b> carry the low address byte first, then data; <b>ALE</b> (address latch enable) tells an external latch to grab the address. A8–A15 carry the high byte"],
  ["Registers", "Accumulator <b>A</b>; general B, C, D, E, H, L (pairs <b>BC, DE, HL</b>; HL is the memory pointer M); 16-bit <b>SP</b> and <b>PC</b>; flag register; temporary W, Z (not visible); instruction register"],
  ["Flags (5)", "<b>S</b> (sign, D7), <b>Z</b> (zero, D6), <b>AC</b> (auxiliary carry, D4), <b>P</b> (parity, D2 — set for even parity), <b>CY</b> (carry, D0)"],
  ["Instruction set", "<b>74 instructions, 246 opcodes</b> (counts vary slightly between books); instructions are 1, 2 or 3 bytes"],
  ["I/O", "Isolated I/O with <b>IN/OUT</b> and an 8-bit port address → <b>256</b> input + 256 output ports; memory-mapped I/O also possible"],
  ["Serial I/O", "<b>SID</b> (serial input data) and <b>SOD</b> (serial output data) pins, read and written with RIM and SIM"],
  ["Interrupts", "5 hardware: TRAP, RST 7.5, RST 6.5, RST 5.5, INTR (table below); 8 software: RST 0–7"],
  ["DMA pins", "<b>HOLD</b> (request) and <b>HLDA</b> (acknowledge)"],
  ["Other pins", "RD, WR, IO/M (high = I/O), S0 and S1 (status), READY (adds wait states), RESET IN, RESET OUT, CLK OUT, X1, X2, INTA, Vcc, Vss"])
+ h("8085 interrupts")
+ table(["Interrupt", "Priority", "Maskable?", "Triggering", "Vector address"],
  ["<b>TRAP</b> (RST 4.5)", "1 (highest)", "<b>No</b> (non-maskable)", "Edge <b>and</b> level (rising edge that stays high)", "<b>0024H</b>"],
  ["<b>RST 7.5</b>", "2", "Yes (SIM)", "<b>Rising edge</b> (latched)", "<b>003CH</b>"],
  ["<b>RST 6.5</b>", "3", "Yes (SIM)", "Level (high)", "<b>0034H</b>"],
  ["<b>RST 5.5</b>", "4", "Yes (SIM)", "Level (high)", "<b>002CH</b>"],
  ["<b>INTR</b>", "5 (lowest)", "Yes (EI / DI)", "Level (high)", "<b>Non-vectored</b>: the device puts RST n or a CALL on the data bus after INTA"])
+ p("<b>EI</b> / <b>DI</b> enable or disable all maskable interrupts; <b>SIM</b> (set interrupt mask) masks RST 7.5, 6.5, 5.5 individually and sends SOD; <b>RIM</b> (read interrupt mask) reads the masks, pending interrupts and SID. Software <b>RST n</b> jumps to 8 × n: RST 0 → 0000H … RST 7 → 0038H.")
+ h("8085 machine cycles and timing")
+ table(["Machine cycle", "T-states", "IO/M, S1, S0"],
  ["Opcode fetch", "4 (6 for some, e.g. INX, PUSH, CALL)", "0, 1, 1"],
  ["Memory read", "3", "0, 1, 0"],
  ["Memory write", "3", "0, 0, 1"],
  ["I/O read", "3", "1, 1, 0"],
  ["I/O write", "3", "1, 0, 1"],
  ["Interrupt acknowledge", "6 or 3", "1, 1, 1"])
+ table(["Instruction", "Bytes", "T-states"],
  ["MOV r1, r2", "1", "4"], ["MOV r, M", "1", "7"], ["MVI r, data", "2", "7"], ["LXI rp, data16", "3", "10"],
  ["LDA / STA addr", "3", "13"], ["LHLD / SHLD addr", "3", "16"], ["ADD r / INR r / DCR r", "1", "4"], ["INX / DCX rp", "1", "6"],
  ["JMP addr", "3", "10"], ["JNZ / JZ (taken / not taken)", "3", "10 / 7"], ["CALL addr", "3", "18"], ["RET", "1", "10"],
  ["PUSH / POP rp", "1", "12 / 10"], ["IN / OUT port", "2", "10"])
+ example("At 3 MHz one T-state = 1 ÷ 3 MHz = <b>333 ns</b>. MVI A, 32H (7 T) takes 7 × 333 ns = <b>2.33 µs</b>; LDA 2050H (13 T) takes <b>4.33 µs</b>.", "Numerical: instruction time")
+ example("Delay loop: <code>MVI C, FFH</code> (7 T); <code>LOOP: DCR C</code> (4 T); <code>JNZ LOOP</code> (10 T when it jumps, 7 T when it falls through). "
          "<br>FFH = 255 passes. T-states = 7 + 255 × 4 + 254 × 10 + 7 = 7 + 1020 + 2540 + 7 = <b>3,574</b> (formula: 7 + 14N − 3 with N = 255). "
          "<br>At 3 MHz: 3,574 × 333.3 ns ≈ <b>1.19 ms</b>.", "Numerical: delay loop")
+ h("Common 8085 instructions")
+ table(["Group", "Instructions"],
  ["Data transfer", "MOV, MVI, LDA, STA, LDAX, STAX, LXI, LHLD, SHLD, XCHG (HL ↔ DE), IN, OUT, PUSH, POP, XTHL, SPHL"],
  ["Arithmetic", "ADD, ADC, ADI, ACI, SUB, SBB, SUI, SBI, INR, DCR, INX, DCX, DAD (16-bit add to HL), DAA (decimal adjust)"],
  ["Logical", "ANA, ANI, ORA, ORI, XRA, XRI, CMP, CPI, CMA (complement A), CMC, STC, RLC, RRC, RAL, RAR (rotates)"],
  ["Branch", "JMP, JZ/JNZ/JC/JNC/JP/JM/JPE/JPO, CALL and conditional calls, RET and conditional returns, RST n, PCHL"],
  ["Machine control", "HLT, NOP, EI, DI, SIM, RIM"])
+ ul("Addressing modes of 8085: <b>immediate</b> (MVI A, 05H), <b>register</b> (MOV A, B), <b>direct</b> (LDA 2050H), <b>register indirect</b> (MOV A, M; LDAX B), <b>implied/implicit</b> (CMA, RAL). See [[co-addressing]].",
     "<b>INX/DCX affect no flags</b>; INR/DCR affect all flags <b>except CY</b>; DAD affects <b>only CY</b>; ANA sets AC and clears CY; ORA/XRA clear CY and AC. CMP r: A &lt; r → CY = 1; A = r → Z = 1.",
     "The stack grows <b>downwards</b>: PUSH decrements SP by 2, then stores the pair; POP does the reverse.",
     "XRA A clears the accumulator and the carry in one byte — a classic trick.")
+ h("Intel 8086 at a glance")
+ table(["Feature", "8086"],
  ["Word size", "<b>16-bit</b> (16-bit data bus, 16-bit ALU and registers)"],
  ["Address bus", "<b>20 lines</b> → 2<sup>20</sup> = <b>1 MB</b> of memory"],
  ["Package / clock", "40-pin DIP, +5 V, HMOS, about 29,000 transistors; 5 MHz (8086-2: 8 MHz, 8086-1: 10 MHz)"],
  ["Multiplexed bus", "AD0–AD15 (address/data) and A16–A19/S3–S6 (address/status), latched with ALE"],
  ["Internal units", "<b>BIU</b> (bus interface unit): segment registers, IP, address adder, <b>6-byte instruction queue</b>; <b>EU</b> (execution unit): ALU, general registers, flags, control. The BIU <b>prefetches</b> instructions while the EU executes — a simple 2-stage <b>pipeline</b>"],
  ["Registers (14 × 16-bit)", "General <b>AX, BX, CX, DX</b> (each splits into high/low bytes: AH/AL …); pointer and index <b>SP, BP, SI, DI</b>; segment <b>CS, DS, SS, ES</b>; <b>IP</b>; <b>FLAGS</b>"],
  ["Flags (9 used)", "6 status: <b>CF, PF, AF, ZF, SF, OF</b>; 3 control: <b>TF</b> (trap / single step), <b>IF</b> (interrupt enable), <b>DF</b> (direction for string instructions)"],
  ["Memory banks", "Two banks of 512 KB: even bank (A0 = 0) and odd bank (<b>BHE</b> = 0). A word at an even address is read in 1 bus cycle; at an odd address it needs 2"],
  ["Modes", "<b>Minimum mode</b> (MN/MX = 1, single processor, CPU makes control signals) and <b>maximum mode</b> (MN/MX = 0, multiprocessor with 8087/8089, 8288 bus controller makes them)"],
  ["I/O", "Isolated I/O with 16-bit port addresses → <b>64K</b> ports (8-bit) or 32K (16-bit)"],
  ["Interrupts", "NMI (type 2) and INTR pins; <b>256</b> interrupt types; vector table 00000H–003FFH"],
  ["8088", "Same inside but an <b>8-bit</b> external data bus and a <b>4-byte</b> queue (used in the first IBM PC, 1981)"])
+ h("8086 segmentation")
+ p("The 8086's registers are 16 bits but addresses need 20 bits. So memory is seen as <b>segments</b> of up to <b>64 KB</b>, each starting at a multiple of 16 bytes (a <b>paragraph</b> boundary). <b>Physical address = segment × 10H + offset</b> — shift the segment left 4 bits (append a hex 0) and add the offset.")
+ SEGMENT_SVG
+ table(["Segment register", "Holds", "Default offset register"],
  ["<b>CS</b> (code)", "Program instructions", "<b>IP</b>"],
  ["<b>DS</b> (data)", "Variables", "BX, SI, DI, direct address"],
  ["<b>SS</b> (stack)", "Stack", "<b>SP</b>, BP"],
  ["<b>ES</b> (extra)", "Extra data, string destination", "<b>DI</b> in string instructions"])
+ example("CS = 2000H, IP = 1234H → 20000H + 1234H = <b>21234H</b>. "
          "<br>DS = 1234H, offset 5678H → 12340H + 5678H = <b>179B8H</b>. "
          "<br>SS = 3000H, SP = FFFEH → 30000H + FFFEH = <b>3FFFEH</b>. "
          "<br>A segment starting at 3000H covers 30000H to 3FFFFH (64 KB).", "Numerical: segment:offset → physical address")
+ example("1000H:0020H → 10000H + 0020H = <b>10020H</b>, and 1002H:0000H → 10020H + 0000H = <b>10020H</b>. Different pairs, same byte: segments <b>overlap</b>. "
          "One physical address can be reached by up to 2<sup>16</sup> ÷ 16 = <b>4,096</b> different segment:offset pairs. "
          "<br>FFFFH:0010H → FFFF0H + 10H = 100000H, which needs 21 bits; the 8086 has only 20, so it <b>wraps round to 00000H</b> (later CPUs use this as the 'high memory area', controlled by the A20 line).", "Numerical: overlapping segments and wrap-round")
+ p("Advantages of segmentation: 20-bit addresses from 16-bit registers; programs can be <b>relocated</b> just by changing segment registers; code, data and stack are kept apart.")
+ h("Common 8086 instructions")
+ table(["Group", "Instructions"],
  ["Data transfer", "MOV, XCHG, PUSH, POP, IN, OUT, LEA (load effective address), LDS, LES, XLAT, LAHF, SAHF"],
  ["Arithmetic", "ADD, ADC, SUB, SBB, INC, DEC, NEG, CMP, MUL, IMUL, DIV, IDIV, DAA, AAA, CBW, CWD"],
  ["Logical / shift", "AND, OR, XOR, NOT, TEST, SHL/SAL, SHR, SAR, ROL, ROR, RCL, RCR"],
  ["String", "MOVSB/MOVSW, CMPS, SCAS, LODS, STOS with the <b>REP</b> prefix (CX = count, SI → DI, DF sets direction)"],
  ["Control transfer", "JMP, Jcc (JZ, JNZ, JC …), <b>LOOP</b> (decrement CX, jump if not 0), CALL, RET, INT n, INTO, IRET"],
  ["Processor control", "CLC, STC, CMC, CLD, STD, CLI, STI, HLT, NOP, WAIT, LOCK, ESC"])
+ p("8086 addressing modes: immediate, register, direct, register indirect, based (BX/BP + disp), indexed (SI/DI + disp), based-indexed, based-indexed with displacement, string, I/O port (direct and indirect via DX), relative (jumps), implied. MUL with a 16-bit operand puts the result in <b>DX:AX</b>.")
+ h("8085 vs 8086")
+ table(["", "8085", "8086"],
  ["Type", "8-bit", "16-bit"],
  ["Address lines / memory", "16 / 64 KB", "20 / 1 MB"],
  ["Data bus", "8-bit", "16-bit"],
  ["Pipelining", "None", "6-byte prefetch queue (BIU and EU overlap)"],
  ["Memory organisation", "Flat (linear)", "<b>Segmented</b>"],
  ["Flags", "5", "9"],
  ["I/O ports", "256", "64K"],
  ["Multiply / divide instructions", "No", "Yes (MUL, DIV)"],
  ["Clock", "3 MHz", "5–10 MHz"],
  ["Multiprocessing support", "No", "Yes (maximum mode)"])
+ h("Intel family and generations")
+ table(["Chip", "Year", "Data width", "Address lines / memory", "Remember"],
  ["4004", "1971", "4-bit", "12 / 4 KB", "<b>First microprocessor</b> (2,300 transistors), for a calculator"],
  ["8008", "1972", "8-bit", "14 / 16 KB", "First 8-bit"],
  ["8080", "1974", "8-bit", "16 / 64 KB", "Needed three supply voltages"],
  ["<b>8085</b>", "1976", "8-bit", "16 / 64 KB", "Single +5 V; '5' stands for the 5 V supply"],
  ["<b>8086</b>", "1978", "16-bit", "20 / 1 MB", "Segmentation; start of x86"],
  ["8088", "1979", "16-bit (8-bit bus)", "20 / 1 MB", "IBM PC (1981)"],
  ["80286", "1982", "16-bit", "<b>24 / 16 MB</b>", "<b>Protected mode</b>"],
  ["80386", "1985", "<b>32-bit</b>", "32 / 4 GB", "Paging, virtual 8086 mode"],
  ["80486", "1989", "32-bit", "32 / 4 GB", "<b>On-chip cache (8 KB) and FPU</b>, 5-stage pipeline"],
  ["Pentium", "1993", "32-bit (64-bit data bus)", "32 / 4 GB", "<b>Superscalar</b> (U and V pipes), branch prediction"],
  ["Pentium Pro", "1995", "32-bit", "36 / 64 GB", "Out-of-order execution, PAE"],
  ["x86-64 (AMD64; Intel 64)", "2003 (AMD Opteron/Athlon 64)", "<b>64-bit</b>", "48-bit virtual (typical)", "Today's PCs; Intel Core 2 (2006) onward"])
+ p("Other famous chips: Zilog <b>Z80</b> (8-bit, 1976), Motorola <b>6800</b> (8-bit) and <b>68000</b> (16/32-bit, 1979, early Macintosh), ARM (RISC, phones). Support chips for 8085/8086: <b>8255</b> PPI (programmable peripheral interface, 3 × 8-bit ports), <b>8253/8254</b> timer (3 × 16-bit counters), <b>8259</b> PIC, <b>8257/8237</b> DMA controller (4 channels), <b>8251</b> USART, <b>8279</b> keyboard/display controller, <b>8087</b> maths co-processor.")
+ table(["Computer generation", "Years (approx.)", "Technology", "Examples"],
  ["First", "1940–1956", "<b>Vacuum tubes</b>; machine language; magnetic drums", "ENIAC, EDVAC, UNIVAC I"],
  ["Second", "1956–1963", "<b>Transistors</b>; assembly, FORTRAN, COBOL; magnetic core memory", "IBM 1401, IBM 7094"],
  ["Third", "1964–1971", "<b>Integrated circuits</b> (SSI/MSI); operating systems, multiprogramming", "IBM System/360, PDP-8"],
  ["Fourth", "1971–present", "<b>Microprocessors</b> (LSI/VLSI); PCs, networks, GUIs", "Intel 4004 onward, IBM PC, Apple Macintosh"],
  ["Fifth", "Present and beyond", "ULSI, parallel processing, <b>artificial intelligence</b>, natural language", "AI systems, quantum research"])
+ trap("8085: <b>16 address lines (64 KB)</b> but an <b>8-bit</b> data bus — it is an 8-bit processor. 8086: <b>20 address lines (1 MB)</b>, 16-bit data. TRAP is the only <b>non-maskable</b> 8085 interrupt and has the <b>highest</b> priority; INTR is the only <b>non-vectored</b> one. The 8086 queue is <b>6 bytes</b> (8088: 4). Physical address = segment × <b>16</b> + offset (not × 256, not segment + offset).")
+ key("<b>8085</b>: 8-bit, 16 address lines → 64 KB, 40 pins, +5 V, 3 MHz (crystal ÷ 2), AD0–AD7 multiplexed with ALE; registers A, B–L (BC, DE, HL), SP, PC; 5 flags S Z AC P CY; 74 instructions/246 opcodes; 256 I/O ports; "
      "interrupts TRAP (NMI, 0024H) &gt; RST 7.5 (edge, 003CH) &gt; 6.5 (0034H) &gt; 5.5 (002CH) &gt; INTR (non-vectored); SIM/RIM; HOLD/HLDA for DMA; opcode fetch 4 T, memory read/write 3 T. "
      "<b>8086</b>: 16-bit, 20 address lines → 1 MB, BIU + EU, <b>6-byte queue</b>, 14 registers, 9 flags (TF, IF, DF control), segments CS/DS/SS/ES of 64 KB, <b>PA = segment × 10H + offset</b> (CS 2000H, IP 1234H → 21234H), 256 interrupt types (IVT 1 KB), min/max mode, 64K I/O ports. "
      "Family: 4004 first (4-bit, 1971), 80286 24-bit address/protected mode, 80386 first 32-bit, 80486 on-chip cache + FPU, Pentium superscalar.", "Most likely to be asked")
+ note("Real exam questions on CPU and I/O: <a href=\"cs-pyq.html#p-coa-cpu\">COA CPU PYQs</a> and <a href=\"cs-pyq.html#p-coa-io\">COA I/O PYQs</a>.")
)),

]
