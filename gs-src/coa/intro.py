from h import S, plain, key, trap, note, h, p, ul, ol, table, example

PART = "Part 0 — How COA and Digital Logic Are Asked"
NAV = "Start Here"

SECTIONS = [

S("co-map", "COA and Digital Logic in Your Exams", (
plain("Computer organisation (how a computer is built inside) and digital logic (the gates and circuits it is built from) form one subject in "
      "most IT papers. In <b>RCF MT (IT)</b>, <b>IBPS SO IT</b> and similar PSU tests it gives a steady share of the IT questions, mostly short facts. "
      "In <b>BHEL ET</b> and GATE-style papers it is numerical-heavy. Either way, the same <b>fixed question types</b> come back every year, so learn "
      "the facts once and practise each numerical type until it takes under two minutes.",
      analogy="Digital logic is the bricks; computer organisation is the house built from them. Exams ask what each brick does, and how the rooms "
              "(CPU, memory, I/O) are connected.")
+ h("Question types that come back again and again")
+ p("Section numbers are links.")
+ table(["Type", "Sections", "Time"],
  ["Base conversion, base-finding, 2's complement range, overflow", "[[co-numsys]], [[co-complements]], [[co-arith]]", "30 s – 1 min"],
  ["BCD, Gray, excess-3, ASCII facts", "[[co-codes]]", "20 s"],
  ["IEEE 754: value of a bit pattern, or pattern of a number", "[[co-float]]", "1–2 min"],
  ["Boolean simplification; NAND/NOR-only gate counts; number of functions", "[[co-boolean]], [[co-gates]], [[co-canonical]]", "30 s – 1 min"],
  ["K-map minimisation; prime and essential prime implicants", "[[co-kmap]]", "1–2 min"],
  ["Logic families (fastest, lowest power, fan-out)", "[[co-logicfam]]", "15 s"],
  ["Adder delay, MUX implementation, decoder/MUX trees", "[[co-adders]], [[co-mux]], [[co-decoder]]", "1 min"],
  ["Flip-flop tables, race-around, conversions", "[[co-latch]], [[co-ff]]", "30 s"],
  ["Counters: mod-N, ring/Johnson states, max frequency; shift registers", "[[co-counters]], [[co-registers]]", "1 min"],
  ["Mealy vs Moore; sequence detectors; ROM/RAM/PLA, chip expansion", "[[co-fsm]], [[co-memdevices]]", "1 min"],
  ["Registers, instruction cycle, instruction formats, expanding opcode", "[[co-basic]], [[co-isa]]", "30 s – 1 min"],
  ["<b>Addressing modes</b> and effective address", "[[co-addressing]]", "30 s"],
  ["Hardwired vs microprogrammed control; control memory size", "[[co-control]]", "1 min"],
  ["RISC vs CISC; Flynn's taxonomy", "[[co-risc]]", "15 s"],
  ["Booth's algorithm; division", "[[co-alualgo]]", "2 min"],
  ["<b>Pipeline speedup</b>, hazards, stalls, branch penalty", "[[co-pipeline]], [[co-pipehazards]]", "1–2 min"],
  ["CPI, MIPS, execution time, Amdahl's law", "[[co-perf]]", "1 min"],
  ["<b>Cache tag/index/offset bits</b>, AMAT, replacement traces", "[[co-cachemap]], [[co-cacheperf]]", "1–2 min"],
  ["Interleaving, DRAM refresh, disk access time, RAID", "[[co-mainmem]], [[co-secondary]]", "1 min"],
  ["DMA modes and cycle stealing, interrupts, buses", "[[co-io]], [[co-interrupts]], [[co-bus]]", "30 s – 1 min"],
  ["8085 / 8086 facts", "[[co-micro]]", "20 s"])
+ h("Study order (10 days, about 2 hours a day)")
+ table(["Day", "Topics", "Sections"],
  ["1", "Number systems, complements, codes", "[[co-numsys]]–[[co-codes]]"],
  ["2", "IEEE 754; Boolean algebra and gates", "[[co-float]]–[[co-canonical]]"],
  ["3", "K-maps; logic families; adders", "[[co-kmap]]–[[co-adders]]"],
  ["4", "MUX, decoders, comparators, hazards", "[[co-mux]]–[[co-comb-hazards]]"],
  ["5", "Latches, flip-flops, counters, registers", "[[co-latch]]–[[co-registers]]"],
  ["6", "FSMs, memory devices; CPU basics, instruction formats", "[[co-fsm]]–[[co-isa]]"],
  ["7", "Addressing modes, control unit, RISC/CISC; arithmetic algorithms", "[[co-addressing]]–[[co-alualgo]]"],
  ["8", "Pipelining, hazards, performance", "[[co-pipeline]]–[[co-perf]]"],
  ["9", "Memory hierarchy and cache", "[[co-memhier]]–[[co-secondary]]"],
  ["10", "I/O, interrupts, buses, 8085/8086; revision", "[[co-io]]–[[co-traps]]"])
+ note('Practise with real exam questions on this subject in the <a href="cs-pyq.html#p-coa-number">PYQ page (COA part)</a>.')
+ key("Facts take 20 seconds, so do them first. The highest-value numerical types are cache address bits, pipeline speedup, IEEE 754, "
      "2's complement ranges and K-maps. Skip a numerical unless you know the method (negative marking).", "Exam strategy")
)),
]
