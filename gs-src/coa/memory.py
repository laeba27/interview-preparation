from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 7 — Memory Hierarchy"
NAV = "Memory &amp; Cache"

PYRAMID_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 310" role="img" aria-label="Memory hierarchy pyramid. From top to bottom: registers, under 1 nanosecond; cache L1 L2 L3, about 1 to 20 nanoseconds, SRAM; main memory, 50 to 100 nanoseconds, DRAM; SSD, 25 to 100 microseconds; magnetic disk, 5 to 10 milliseconds; tape, optical and cloud, seconds. Going up: faster, smaller, costlier per bit. Going down: bigger, slower, cheaper per bit.">
  <polygon class="d-box" points="185,20 315,20 340,56 160,56"/>
  <text class="d-label" x="250" y="43" text-anchor="middle">Registers</text>
  <path class="d-dash" d="M346 38H500"/>
  <text class="d-sub" x="506" y="42">&lt; 1 ns · bytes · inside the CPU</text>
  <polygon class="d-fill-accent" points="157,60 343,60 368,96 132,96"/><polygon class="d-box-accent" points="157,60 343,60 368,96 132,96"/>
  <text class="d-accent-text" x="250" y="83" text-anchor="middle">Cache (L1, L2, L3)</text>
  <path class="d-dash" d="M374 78H500"/>
  <text class="d-sub" x="506" y="82">~1–20 ns · KB to MB · SRAM</text>
  <polygon class="d-box" points="129,100 371,100 396,136 104,136"/>
  <text class="d-label" x="250" y="123" text-anchor="middle">Main memory</text>
  <path class="d-dash" d="M402 118H500"/>
  <text class="d-sub" x="506" y="122">~50–100 ns · GB · DRAM</text>
  <polygon class="d-box" points="101,140 399,140 424,176 76,176"/>
  <text class="d-label" x="250" y="163" text-anchor="middle">SSD (flash)</text>
  <path class="d-dash" d="M430 158H500"/>
  <text class="d-sub" x="506" y="162">~25–100 µs · hundreds of GB – TB</text>
  <polygon class="d-box" points="73,180 427,180 452,216 48,216"/>
  <text class="d-label" x="250" y="203" text-anchor="middle">Magnetic disk (HDD)</text>
  <path class="d-dash" d="M458 198H500"/>
  <text class="d-sub" x="506" y="202">~5–10 ms · TB · moving parts</text>
  <polygon class="d-box" points="45,220 455,220 480,256 20,256"/>
  <text class="d-label" x="250" y="243" text-anchor="middle">Tape / optical / cloud</text>
  <path class="d-dash" d="M486 238H500"/>
  <text class="d-sub" x="506" y="242">seconds · archive, offline</text>
  <text class="d-accent-text" x="20" y="282">Going up: faster, smaller, costlier per bit, used more often by the CPU</text>
  <text class="d-sub" x="20" y="302">Going down: bigger, slower, cheaper per bit. Registers to main memory = primary (volatile); below = secondary</text>
</svg>
<figcaption>The memory hierarchy. Each level keeps a copy of the most-used part of the level below it. Because of <b>locality</b>, most accesses are served by the small fast levels at the top, so the whole system feels almost as fast as the top and almost as big (and cheap) as the bottom.</figcaption>
</figure>
"""

SPLIT_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="How a 32-bit byte address is split for a 64 KB cache with 32-byte blocks, 2048 lines. Direct mapped: tag 16 bits, line index 11 bits, offset 5 bits. 4-way set associative: tag 18 bits, set index 9 bits, offset 5 bits. Fully associative: tag 27 bits, offset 5 bits.">
  <text class="d-label" x="380" y="20" text-anchor="middle">32-bit byte address · 64 KB cache · 32-byte blocks → 2¹¹ = 2048 lines</text>
  <text class="d-label" x="20" y="64">Direct mapped</text>
  <rect class="d-box" x="200" y="44" width="260" height="32"/><text class="d-label" x="330" y="65" text-anchor="middle">Tag 16</text>
  <rect class="d-fill-accent" x="460" y="44" width="179" height="32"/><rect class="d-box-accent" x="460" y="44" width="179" height="32"/><text class="d-accent-text" x="549" y="65" text-anchor="middle">Line index 11</text>
  <rect class="d-box" x="639" y="44" width="81" height="32"/><text class="d-label" x="679" y="65" text-anchor="middle">Offset 5</text>
  <text class="d-label" x="20" y="118">4-way set assoc.</text>
  <rect class="d-box" x="200" y="98" width="293" height="32"/><text class="d-label" x="346" y="119" text-anchor="middle">Tag 18</text>
  <rect class="d-fill-accent" x="493" y="98" width="146" height="32"/><rect class="d-box-accent" x="493" y="98" width="146" height="32"/><text class="d-accent-text" x="566" y="119" text-anchor="middle">Set index 9</text>
  <rect class="d-box" x="639" y="98" width="81" height="32"/><text class="d-label" x="679" y="119" text-anchor="middle">Offset 5</text>
  <text class="d-label" x="20" y="172">Fully associative</text>
  <rect class="d-box" x="200" y="152" width="439" height="32"/><text class="d-label" x="419" y="173" text-anchor="middle">Tag 27 (no index at all)</text>
  <rect class="d-box" x="639" y="152" width="81" height="32"/><text class="d-label" x="679" y="173" text-anchor="middle">Offset 5</text>
  <text class="d-mono" x="200" y="38">bit 31</text><text class="d-mono" x="720" y="38" text-anchor="end">bit 0</text>
  <text class="d-sub" x="20" y="214">offset = log₂(block size) · index = log₂(lines ÷ ways) · tag = address bits − index − offset</text>
  <text class="d-sub" x="20" y="236">Every doubling of the ways takes 1 bit from the index and gives it to the tag.</text>
</svg>
<figcaption>The same cache, three mappings. The offset never changes (it depends only on the block size). The index shrinks as associativity grows, and the tag grows by the same amount. Fully associative has no index: every line's tag must be compared.</figcaption>
</figure>
"""

SETASSOC_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 372" role="img" aria-label="Lookup in a 2-way set-associative cache. The set index field of the address selects set 2 in both ways. The two stored tags of set 2 go to two comparators which check them against the address tag at the same time. If either matches and its valid bit is 1, it is a hit; a 2-to-1 multiplexer passes the data block from the matching way to the CPU, and the offset picks the byte.">
  <rect class="d-box" x="200" y="20" width="140" height="32"/><text class="d-label" x="270" y="41" text-anchor="middle">Tag</text>
  <rect class="d-fill-accent" x="340" y="20" width="80" height="32"/><rect class="d-box-accent" x="340" y="20" width="80" height="32"/><text class="d-accent-text" x="380" y="41" text-anchor="middle">Set</text>
  <rect class="d-box" x="420" y="20" width="80" height="32"/><text class="d-label" x="460" y="41" text-anchor="middle">Offset</text>
  <text class="d-sub" x="194" y="41" text-anchor="end">address</text>
  <text class="d-label" x="170" y="72" text-anchor="middle">Way 0</text>
  <text class="d-label" x="590" y="72" text-anchor="middle">Way 1</text>
  <text class="d-sub" x="55" y="86" text-anchor="middle">V</text><text class="d-sub" x="120" y="86" text-anchor="middle">Tag</text><text class="d-sub" x="235" y="86" text-anchor="middle">Data block</text>
  <text class="d-sub" x="525" y="86" text-anchor="middle">Data block</text><text class="d-sub" x="640" y="86" text-anchor="middle">Tag</text><text class="d-sub" x="705" y="86" text-anchor="middle">V</text>
  <rect class="d-box" x="40" y="90" width="260" height="120"/>
  <rect class="d-box" x="460" y="90" width="260" height="120"/>
  <path class="d-line" d="M70 90V210M170 90V210M40 120H300M40 150H300M40 180H300"/>
  <path class="d-line" d="M690 90V210M590 90V210M460 120H720M460 150H720M460 180H720"/>
  <rect class="d-fill-accent" x="40" y="150" width="260" height="30"/>
  <rect class="d-fill-accent" x="460" y="150" width="260" height="30"/>
  <text class="d-mono" x="30" y="110" text-anchor="end">0</text><text class="d-mono" x="30" y="140" text-anchor="end">1</text>
  <text class="d-mono" x="30" y="170" text-anchor="end">2</text><text class="d-mono" x="30" y="200" text-anchor="end">3</text>
  <path class="d-line-accent" d="M380 52V165"/>
  <path class="d-line-accent" d="M380 165H308"/><path class="d-arrow-accent" d="M302 165l9-4.5v9z"/>
  <path class="d-line-accent" d="M380 165H452"/><path class="d-arrow-accent" d="M458 165l-9-4.5v9z"/>
  <text class="d-accent-text" x="388" y="110">set 2</text>
  <rect class="d-box" x="330" y="225" width="100" height="36" rx="4"/><text class="d-label" x="380" y="248" text-anchor="middle">2-to-1 MUX</text>
  <path class="d-line" d="M235 180V243H322"/><path class="d-arrow" d="M328 243l-8-4v8z"/>
  <path class="d-line" d="M525 180V243H438"/><path class="d-arrow" d="M432 243l8-4v8z"/>
  <text class="d-sub" x="380" y="280" text-anchor="middle">block of the matching way → CPU</text>
  <path class="d-line" d="M120 180V274"/><path class="d-arrow" d="M120 280l-4-8h8z"/>
  <path class="d-line" d="M640 180V274"/><path class="d-arrow" d="M640 280l-4-8h8z"/>
  <rect class="d-box-accent" x="95" y="282" width="50" height="30" rx="4"/><text class="d-accent-text" x="120" y="302" text-anchor="middle">=?</text>
  <rect class="d-box-accent" x="615" y="282" width="50" height="30" rx="4"/><text class="d-accent-text" x="640" y="302" text-anchor="middle">=?</text>
  <rect class="d-box" x="320" y="314" width="120" height="30" rx="4"/><text class="d-label" x="380" y="334" text-anchor="middle">OR → Hit?</text>
  <path class="d-line" d="M145 297L314 329"/><path class="d-line" d="M615 297L446 329"/>
  <text class="d-sub" x="380" y="364" text-anchor="middle">Both comparators check the address tag at the same time: a k-way cache needs k comparators</text>
</svg>
<figcaption>A 2-way set-associative lookup. The <b>set</b> bits choose one row (set) in every way; the <b>tags</b> stored there are compared in parallel with the address tag; a match with valid bit 1 is a <b>hit</b>, and the multiplexer passes that way's block on. Direct mapped is the special case with 1 way (1 comparator); fully associative has 1 set and a comparator for every line.</figcaption>
</figure>
"""

SECTIONS = [

S("co-memhier", "The Memory Hierarchy and Locality of Reference", (
plain("A computer needs memory that is <b>fast</b> (to keep up with the CPU), <b>big</b> (to hold all programs and data) and <b>cheap</b>. No single technology is all three. "
      "Fast memory (SRAM, registers) is expensive and small; big memory (disk) is cheap but slow. So we build a <b>hierarchy</b>: a few levels, each smaller and faster than the one below it.",
      "The trick that makes this work is <b>locality of reference</b>: programs keep using the same few things, and things stored next to each other. So if we keep that small working set in the fast level, most accesses never have to go down to the slow levels.",
      analogy="Think of studying for an exam. The page you are reading is on your desk (registers). A few books you are using today are on the shelf beside you (cache). The whole syllabus is in your cupboard (main memory). Old notes are in a trunk in the store room (disk). You rarely walk to the store room, because what you need right now is almost always on the desk or the shelf.")
+ PYRAMID_SVG
+ h("The levels")
+ table(["Level", "Technology", "Typical size", "Typical access time", "Managed by", "Unit moved to the level above"],
  ["<b>Registers</b>", "Flip-flops inside the CPU", "Tens of registers (bytes)", "&lt; 1 ns (one clock)", "Compiler / programmer", "Word"],
  ["<b>L1 cache</b>", "SRAM on the CPU core", "32–64 KB per core (often split into I-cache and D-cache)", "~1 ns (3–5 cycles)", "Hardware", "Word / byte"],
  ["<b>L2 cache</b>", "SRAM on the chip", "256 KB – 2 MB per core", "~3–10 ns", "Hardware", "Block (line)"],
  ["<b>L3 cache</b>", "SRAM on the chip, shared by cores", "Several MB to tens of MB", "~10–20 ns", "Hardware", "Block (line)"],
  ["<b>Main memory</b>", "DRAM", "GB", "~50–100 ns", "Operating system", "Block (line)"],
  ["<b>SSD</b>", "NAND flash", "Hundreds of GB to TB", "~25–100 µs", "OS / file system", "Page"],
  ["<b>Hard disk</b>", "Magnetic platters", "TB", "~5–10 ms", "OS / file system", "Page"],
  ["<b>Tape, optical, cloud</b>", "Magnetic tape, DVD, remote storage", "Very large", "Seconds to minutes", "Operator / backup software", "File"])
+ h("What changes as you go down the hierarchy")
+ table(["Property", "Going down (registers → disk)"],
  ["Capacity", "Increases"],
  ["Access time", "Increases (slower)"],
  ["Cost per bit", "<b>Decreases</b>"],
  ["Frequency of access by the CPU", "Decreases"],
  ["Size of the unit transferred", "Increases: word (CPU ↔ cache), block (cache ↔ main memory), page (main memory ↔ disk)"])
+ trap("The CPU can read only <b>registers, cache and main memory</b> directly (these are <b>primary</b> memory). Disk, SSD, tape and optical media are <b>secondary</b> (auxiliary) memory: data must first be copied into main memory. Cache is <b>not</b> secondary memory, and ROM is primary memory.")
+ h("Locality of reference (principle of locality)")
+ table(["Type", "Meaning", "Where it comes from", "How the hierarchy uses it"],
  ["<b>Temporal locality</b> (locality in time)", "An item used now will probably be used <b>again soon</b>", "Loops, loop counters, often-called functions, the stack", "Keep recently used items in cache (that is why <b>LRU</b> replacement works)"],
  ["<b>Spatial locality</b> (locality in space)", "Items <b>near</b> a used item will probably be used soon", "Arrays, records, instructions stored one after another", "Bring a whole <b>block</b> of neighbouring words, not one word; prefetch the next block"],
  ["Sequential locality (a kind of spatial)", "Instructions are fetched one after another in order", "Straight-line code with no branches", "Prefetch the next instructions"])
+ example("<code>for (i = 0; i &lt; 1000; i++) sum = sum + a[i];</code> "
          "<br>The variables <b>i</b> and <b>sum</b> and the loop's instructions are used again and again → <b>temporal</b> locality. "
          "<br>The array elements a[0], a[1], a[2] … sit next to each other in memory → <b>spatial</b> locality. With 32-byte blocks and 4-byte integers, one miss brings 8 elements, so at most 1 in 8 array accesses misses.", "Worked example: spotting locality")
+ h("Properties of a hierarchy (Hwang)")
+ ul("<b>Inclusion</b>: whatever is in an upper level is also present in the level below it (M1 ⊆ M2 ⊆ M3 …). An <b>inclusive</b> cache keeps every L1 block in L2 as well; an <b>exclusive</b> cache keeps a block in only one of L1 or L2 (more total space); <b>non-inclusive</b> (NINE) is in between.",
     "<b>Coherence</b>: copies of the same item at different levels must agree (or be marked out of date). Write policies and the MESI protocol handle this — see [[co-cacheperf]].",
     "<b>Locality</b>: the reason the hierarchy works at all.")
+ h("Ways of accessing memory (Stallings)")
+ table(["Access method", "How a location is reached", "Access time", "Example"],
  ["<b>Sequential</b>", "Pass through every earlier record in order", "Depends heavily on position", "Magnetic <b>tape</b>"],
  ["<b>Direct</b>", "Jump to the general area (track), then search sequentially inside it", "Variable", "Magnetic <b>disk</b>"],
  ["<b>Random</b>", "Every location has its own address wiring", "<b>Same for every location</b>", "RAM, ROM (main memory)"],
  ["<b>Associative</b>", "Search by <b>content</b> — all words compared at the same time", "Same for every location", "<b>Cache</b> tags, TLB, CAM (content-addressable memory)"])
+ h("Performance terms")
+ table(["Term", "Meaning"],
  ["<b>Access time</b> (latency)", "Time from giving the address until the data is available"],
  ["<b>Memory cycle time</b>", "Access time + recovery time before the next access can start. For DRAM, cycle time &gt; access time (precharge, and a read is destructive so the row is written back)"],
  ["<b>Transfer rate</b> (bandwidth)", "Data moved per second. For random-access memory = 1 ÷ cycle time (words per second)"],
  ["Non-random memory", "Time to read n bits: <b>T<sub>n</sub> = T<sub>A</sub> + n ÷ R</b> (T<sub>A</sub> = average access time, R = transfer rate in bits per second)"],
  ["Volatile", "Loses data without power (SRAM, DRAM). Non-volatile: ROM, flash, disk, tape"],
  ["Destructive read-out", "Reading erases the bit, so it must be rewritten (DRAM, old magnetic-core memory)"])
+ example("A disk has average access time T<sub>A</sub> = 5 ms and transfer rate R = 10<sup>6</sup> bits/s. Time to read a 4,096-bit block: "
          "T = 5 ms + 4096 ÷ 10<sup>6</sup> s = 5 ms + 4.096 ms = <b>9.096 ms</b>.", "Numerical: T<sub>n</sub> = T<sub>A</sub> + n/R")
+ example("A system has 1 MB of cache costing ₹100 per MB and 1,024 MB of main memory costing ₹0.50 per MB. "
          "<br>Average cost per MB = (C<sub>1</sub>S<sub>1</sub> + C<sub>2</sub>S<sub>2</sub>) ÷ (S<sub>1</sub> + S<sub>2</sub>) = (1 × 100 + 1024 × 0.5) ÷ (1 + 1024) = 612 ÷ 1025 ≈ <b>₹0.597 per MB</b>. "
          "<br>The average cost is close to that of the <b>cheap</b> memory, while (thanks to locality) the speed is close to that of the <b>fast</b> memory. That is the whole point of a hierarchy.", "Numerical: average cost per bit")
+ trap("Memory sizes use powers of 2: 1 KB = 2<sup>10</sup> = 1,024 bytes, 1 MB = 2<sup>20</sup>, 1 GB = 2<sup>30</sup>. Disk makers and data rates use powers of 10 (1 GB = 10<sup>9</sup> bytes, 1 Mbps = 10<sup>6</sup> bits/s). In cache and address-bit questions always use powers of 2.")
+ key("Hierarchy: registers → cache (L1/L2/L3, SRAM) → main memory (DRAM) → SSD → disk → tape. Going down: capacity ↑, access time ↑, <b>cost per bit ↓</b>, access frequency ↓. "
      "CPU directly accesses only registers, cache and main memory. <b>Temporal locality</b> = same item reused soon (loops) → LRU; <b>spatial locality</b> = neighbours used soon (arrays) → bring whole blocks. "
      "Unit moved: word (CPU–cache), <b>block</b> (cache–memory), <b>page</b> (memory–disk). Access methods: tape = sequential, disk = direct, RAM = random, cache/TLB = associative (by content). "
      "Inclusion property: upper level ⊆ lower level. Average cost = ΣC<sub>i</sub>S<sub>i</sub> ÷ ΣS<sub>i</sub>. DRAM cycle time &gt; access time.", "Most likely to be asked")
+ note("Real exam questions on this: <a href=\"cs-pyq.html#p-coa-mem\">COA memory PYQs</a>.")
)),

S("co-cachemap", "Cache Mapping: Direct, Fully Associative and Set Associative", (
plain("Cache is small, so it can hold only a few of main memory's blocks. <b>Mapping</b> is the rule that says <b>where in the cache</b> a given memory block may be placed, and therefore how the cache can <b>find</b> it again.",
      "Main memory and cache are both cut into equal pieces called <b>blocks</b> (in the cache these slots are called <b>lines</b> or block frames). Every address is split into fields: the <b>offset</b> says which byte inside the block, the <b>index</b> says which line or set to look in, and the <b>tag</b> is stored with the line to tell which of the many possible memory blocks is sitting there now.",
      analogy="A cinema with numbered seats. <b>Direct mapping</b>: your ticket fixes one exact seat — fast to find, but if two friends get the same seat number, one must leave. <b>Fully associative</b>: sit anywhere — no clashes, but the usher must check every seat to find you. <b>Set associative</b>: your ticket fixes a row, and you may sit in any seat of that row — the usher checks only that row.")
+ h("Basic terms")
+ table(["Term", "Meaning"],
  ["<b>Block</b> (line)", "Fixed-size chunk moved between main memory and cache (for example 32 or 64 bytes). Block size = line size"],
  ["<b>Line</b> / block frame", "A slot in the cache that can hold one block. Number of lines N = cache size ÷ block size"],
  ["<b>Set</b>", "A group of k lines (k-way). Number of sets = N ÷ k"],
  ["<b>Block number</b>", "Memory address ÷ block size (drop the offset bits). Number of memory blocks = memory size ÷ block size"],
  ["<b>Tag</b>", "The high-order address bits stored with each line, saying which memory block is in it"],
  ["<b>Valid bit</b>", "1 if the line holds real data (0 at power-on)"],
  ["<b>Dirty (modified) bit</b>", "1 if the line was written and differs from memory — only in <b>write-back</b> caches"],
  ["<b>Tag directory</b> (tag memory)", "All the tags (plus valid, dirty and replacement bits) kept by the cache controller"],
  ["Hit / miss", "Hit: the wanted block is in the cache. Miss: it is not, so it is fetched from the level below"])
+ h("The three mappings")
+ table(["", "Direct mapped", "Fully associative", "k-way set associative"],
  ["Where can block j go?", "Exactly one line: <b>line = j mod N</b>", "<b>Any</b> line", "Any line of one set: <b>set = j mod S</b>, where S = N ÷ k"],
  ["Address fields", "Tag | Line | Offset", "Tag | Offset", "Tag | Set | Offset"],
  ["Comparators needed", "<b>1</b> (tag width)", "<b>N</b> (one per line)", "<b>k</b>"],
  ["Replacement policy needed?", "<b>No</b> — the victim is fixed", "Yes (LRU, FIFO, random)", "Yes, within the set"],
  ["Hit time", "Fastest, simplest, cheapest", "Slowest, most hardware (CAM)", "In between"],
  ["Conflict misses", "<b>Most</b> (thrashing when two busy blocks share a line)", "<b>None</b>", "Fewer as k grows"],
  ["Hit ratio", "Lowest", "Highest", "In between"],
  ["Special cases", "= 1-way set associative", "= N-way set associative (1 set)", "k = 1 → direct; k = N → fully associative"])
+ SPLIT_SVG
+ h("The formulas")
+ table(["Quantity", "Formula"],
  ["Physical address bits", "log₂(main memory size in addressable units)"],
  ["Offset (word / byte) bits", "log₂(block size in addressable units)"],
  ["Number of lines N", "cache size ÷ block size"],
  ["Index bits (direct)", "log₂ N"],
  ["Set bits (k-way)", "log₂(N ÷ k)"],
  ["Tag bits", "address bits − index (or set) bits − offset bits. Fully associative: address bits − offset bits"],
  ["Tag bits (shortcut, direct)", "log₂(main memory size ÷ cache size)"],
  ["Tag bits (shortcut, k-way)", "log₂(main memory size ÷ cache size) + log₂ k"],
  ["Tag directory size", "N × (tag bits + valid bit + dirty bit + replacement bits, as given)"],
  ["Memory blocks competing for one line (direct)", "2<sup>tag bits</sup> = memory blocks ÷ N"],
  ["Comparator size and count", "Direct: 1 comparator of tag width; k-way: k comparators; fully associative: N comparators"])
+ example("Main memory 4 GB, byte addressable (32-bit address). Cache 64 KB, block 32 bytes. "
          "<br>Offset = log₂32 = <b>5</b> bits. Lines N = 64 KB ÷ 32 B = 2<sup>16</sup> ÷ 2<sup>5</sup> = 2<sup>11</sup> = 2,048. "
          "<br><b>Direct mapped</b>: index = <b>11</b>, tag = 32 − 11 − 5 = <b>16</b>. (Shortcut: log₂(4 GB ÷ 64 KB) = log₂ 2<sup>16</sup> = 16.) Tag directory = 2048 × 16 bits = 32,768 bits = <b>4 KB</b>. "
          "<br><b>2-way</b>: sets = 1024, set bits = 10, tag = 17. Tag directory = 2048 × 17 = 34,816 bits = 4.25 KB. "
          "<br><b>4-way</b>: sets = 512, set bits = <b>9</b>, tag = 32 − 9 − 5 = <b>18</b>. Tag directory = 2048 × 18 = 36,864 bits = <b>4.5 KB</b>. "
          "<br><b>8-way</b>: sets = 256, set bits = 8, tag = 19. Tag directory = 4.75 KB. "
          "<br><b>Fully associative</b>: tag = 32 − 5 = <b>27</b>, no index. Tag directory = 2048 × 27 = 55,296 bits = <b>6.75 KB</b>.", "Numerical: tag, index and offset for every mapping")
+ example("An 8 KB direct-mapped <b>write-back</b> cache has 32-byte blocks; addresses are 32 bits. Each line keeps 1 valid bit, 1 modified (dirty) bit and the minimum tag. Total tag-memory (metadata) size? "
          "<br>Lines = 8 KB ÷ 32 B = 2<sup>13</sup> ÷ 2<sup>5</sup> = 256 → index 8 bits; offset 5 bits; tag = 32 − 8 − 5 = 19 bits. "
          "<br>Bits per line = 19 + 1 + 1 = 21. Total = 256 × 21 = <b>5,376 bits</b>. (This is GATE 2011.)", "Numerical: tag directory with valid and dirty bits")
+ example("A 4-way set-associative cache uses 32-bit addresses, 16-byte blocks and a <b>20-bit tag</b>. What is the cache size? "
          "<br>Offset = log₂16 = 4. Set bits = 32 − 20 − 4 = 8 → 2<sup>8</sup> = 256 sets. "
          "<br>Cache size = sets × ways × block size = 256 × 4 × 16 = 16,384 bytes = <b>16 KB</b>.", "Numerical: working backwards from the tag")
+ example("Main memory has 32K words of 12 bits; the cache holds 512 words; block size = 1 word (word addressable). "
          "<br>Address = log₂ 32K = <b>15 bits</b>. <b>Direct</b>: index = log₂512 = 9 bits, tag = 15 − 9 = <b>6 bits</b>; each cache word stores 6 + 12 = 18 bits. "
          "<br><b>2-way set associative</b>: 256 sets → set bits 8, tag = 7 bits; each set stores 2 × (7 + 12) = 38 bits. (Mano's own figure instead keeps 512 sets — so the cache really holds 1,024 words — and gets a 6-bit tag and a 512 × 36 cache; check which the question means.) "
          "<br><b>Associative</b>: the cache stores the whole 15-bit address with the 12-bit data (27 bits per word). (Morris Mano's standard example.)", "Numerical: word-addressable memory")
+ example("Main memory 64K words, cache 2K words, block 16 words, word addressable, 2-way set associative. "
          "<br>Address = log₂ 64K = 16 bits. Offset = log₂16 = 4. Lines = 2K ÷ 16 = 128; sets = 64 → set bits 6. Tag = 16 − 6 − 4 = <b>6 bits</b>.", "Numerical: block size in words")
+ h("Which line or set does an address go to?")
+ ol("Find the <b>block number</b>: address ÷ block size (or simply drop the offset bits).",
     "Direct mapped: <b>line = block number mod N</b>. Set associative: <b>set = block number mod S</b>.",
     "<b>Tag</b> = block number ÷ N (direct) or ÷ S (set associative) — the bits left over on the left.")
+ example("A direct-mapped cache has 128 lines. Memory block 1,234 goes to line 1234 mod 128 = <b>82</b> (1234 = 9 × 128 + 82; the tag is 9). "
          "<br>If the same cache were 4-way set associative, it would have 128 ÷ 4 = 32 sets, and block 1,234 would go to set 1234 mod 32 = <b>18</b> (any of the 4 lines in that set). "
          "<br>Blocks that share line 82 in the direct cache: 82, 210, 338, 466, … (every 128th block).", "Numerical: block number → line and set")
+ example("32-bit address <b>0x12345678</b>, 64 KB direct-mapped cache, 32-byte blocks (tag 16, index 11, offset 5). "
          "<br>Binary: 0001 0010 0011 0100 | 0101 0110 011 | 1 1000. "
          "<br>Tag = top 16 bits = <b>0x1234</b>. Index = next 11 bits = 010 1011 0011 = <b>0x2B3 = 691</b>. Offset = last 5 bits = 11000 = <b>24</b>. "
          "<br>So the byte is at offset 24 of line 691, and the line's tag must be 0x1234 for a hit. "
          "<br>For the 4-way version (tag 18, set 9): set = (0x12345678 ÷ 32) mod 512 = <b>179 (0xB3)</b>, tag = 0x12345678 ÷ 2<sup>14</sup> = <b>0x48D1</b>.", "Numerical: splitting a hex address")
+ SETASSOC_SVG
+ h("How a lookup works")
+ ol("Use the index (set) bits to pick the line (or set). Fully associative: every line is a candidate.",
     "Compare the stored tag(s) with the address tag — all ways of the set in parallel.",
     "Hit if a tag matches <b>and</b> the valid bit is 1: the offset selects the byte or word.",
     "Miss: fetch the whole block from the next level, place it in the line (or choose a victim in the set), update tag and valid bit, then serve the CPU.")
+ trap("The <b>offset</b> depends only on the block size — it is the same for every mapping. When associativity doubles, the <b>set field loses 1 bit and the tag gains 1 bit</b>; the total stays equal to the address width. Fully associative has <b>no index field</b>.")
+ trap("Word addressable vs byte addressable: if memory is <b>word addressable</b>, count block size and memory size in <b>words</b>, not bytes. A 64 KB memory with 4-byte words addressed by word needs only 14 address bits, not 16.")
+ trap("Direct mapping needs <b>no replacement algorithm</b> (each block has only one possible line). So 'LRU in a direct-mapped cache' is a trick option.")
+ key("Offset = log₂(block); lines N = cache ÷ block; direct: index = log₂N, <b>line = block mod N</b>; k-way: sets = N/k, <b>set = block mod sets</b>; tag = address − index − offset; fully associative: tag = address − offset. "
      "Direct-mapped tag shortcut = log₂(MM size ÷ cache size). Each doubling of ways: index −1, tag +1. Tag directory = lines × (tag + valid + dirty …). "
      "Comparators: direct 1, k-way k, fully associative N. Direct = cheapest, fastest, most conflict misses, no replacement policy; fully associative = no conflict misses, costliest (CAM). "
      "Worked base case: 32-bit address, 64 KB cache, 32 B blocks → direct 16/11/5, 4-way 18/9/5, fully associative 27/5.", "Most likely to be asked")
)),

S("co-cacheperf", "Cache Performance: AMAT, Write Policies, Replacement and Coherence", (
plain("A cache is judged by how often it has the data (<b>hit ratio</b>) and by the <b>average time</b> the CPU waits for memory. We also need rules for what to do on a write (<b>write policy</b>), which block to throw out when the cache is full (<b>replacement policy</b>), and how to keep several CPUs' caches in agreement (<b>coherence</b>).",
      analogy="A kitchen with a small fridge (cache) and a market (main memory). The hit ratio is how often you find what you need in the fridge. A miss costs a trip to the market. Write-through is telling the market about every change at once; write-back is noting changes on a slip and settling up only when the item leaves the fridge. When the fridge is full, LRU throws out the item you have not touched for the longest time.")
+ h("Hit ratio and the basic terms")
+ table(["Term", "Meaning"],
  ["Hit ratio h", "hits ÷ total accesses"],
  ["Miss ratio (miss rate)", "1 − h"],
  ["Hit time t<sub>c</sub>", "Time to access the cache (and decide hit or miss)"],
  ["Miss penalty", "Extra time to get the block from the level below (main-memory access + block transfer)"],
  ["AMAT / T<sub>avg</sub> / EMAT", "Average (effective) memory access time"])
+ h("Two ways to organise the access — and two formulas")
+ table(["Organisation", "How it works", "Formula (one cache + main memory)"],
  ["<b>Simultaneous</b> (parallel, look-aside)", "Cache and main memory are started <b>at the same time</b>; on a miss the memory access is already under way", "<b>T = h·t<sub>c</sub> + (1 − h)·t<sub>m</sub></b>"],
  ["<b>Hierarchical</b> (serial, look-through)", "Cache is checked <b>first</b>; memory is started only after a miss is found", "<b>T = h·t<sub>c</sub> + (1 − h)(t<sub>c</sub> + t<sub>m</sub>) = t<sub>c</sub> + (1 − h)·t<sub>m</sub></b>"],
  ["Textbook form (Hennessy–Patterson)", "Same as hierarchical, with the miss penalty", "<b>AMAT = hit time + miss rate × miss penalty</b>"])
+ example("t<sub>c</sub> = 10 ns, t<sub>m</sub> = 100 ns, h = 0.9. "
          "<br>Simultaneous: 0.9 × 10 + 0.1 × 100 = 9 + 10 = <b>19 ns</b>. "
          "<br>Hierarchical: 10 + 0.1 × 100 = <b>20 ns</b> (same as 0.9 × 10 + 0.1 × (10 + 100)). "
          "<br>Speed-up over no cache (100 ns): 100 ÷ 19 ≈ <b>5.26</b> (simultaneous) or 100 ÷ 20 = <b>5</b> (hierarchical).", "Numerical: AMAT both ways")
+ example("t<sub>c</sub> = 20 ns, t<sub>m</sub> = 120 ns (hierarchical). What hit ratio gives an average of 30 ns? "
          "<br>30 = 20 + (1 − h) × 120 → 1 − h = 10 ÷ 120 = 0.0833 → <b>h ≈ 0.917 (91.7%)</b>.", "Numerical: finding the hit ratio needed")
+ example("Cache hit time 5 ns, hit ratio 0.95. On a miss an 8-word block is brought from memory, 20 ns per word (no interleaving). "
          "<br>Miss penalty = 8 × 20 = 160 ns. AMAT = 5 + 0.05 × 160 = <b>13 ns</b>. "
          "<br>When the question gives a block transfer, the miss penalty is the time for the <b>whole block</b>, not for one word.", "Numerical: miss penalty from block size")
+ trap("Read the question: if it says the cache and memory are accessed <b>simultaneously</b> (or 'in parallel'), use h·t<sub>c</sub> + (1 − h)·t<sub>m</sub>. If it says memory is accessed only <b>after</b> a miss (hierarchical, or gives a 'miss penalty'), add t<sub>c</sub> to every miss. If nothing is said, most GATE keys use the hierarchical form.")
+ h("Multilevel caches")
+ p("Adding an L2 (and L3) cache reduces the penalty of an L1 miss. The L1 miss now goes to L2, and only an L2 miss goes all the way to main memory.")
+ table(["Organisation", "Two-level formula"],
  ["Hierarchical", "T = t<sub>1</sub> + (1 − h<sub>1</sub>)[t<sub>2</sub> + (1 − h<sub>2</sub>)·t<sub>m</sub>]"],
  ["Simultaneous", "T = h<sub>1</sub>t<sub>1</sub> + (1 − h<sub>1</sub>)h<sub>2</sub>t<sub>2</sub> + (1 − h<sub>1</sub>)(1 − h<sub>2</sub>)t<sub>m</sub>"],
  ["Local miss rate of L2", "L2 misses ÷ accesses that <b>reach</b> L2 (= 1 − h<sub>2</sub>)"],
  ["Global miss rate of L2", "L2 misses ÷ <b>all</b> CPU accesses = (1 − h<sub>1</sub>)(1 − h<sub>2</sub>)"])
+ example("L1: 1 ns, h<sub>1</sub> = 0.9. L2: 10 ns, local hit ratio h<sub>2</sub> = 0.8. Main memory 100 ns. "
          "<br>Hierarchical: 1 + 0.1 × (10 + 0.2 × 100) = 1 + 0.1 × 30 = <b>4 ns</b>. "
          "<br>Simultaneous: 0.9 × 1 + 0.1 × 0.8 × 10 + 0.1 × 0.2 × 100 = 0.9 + 0.8 + 2 = <b>3.7 ns</b>. "
          "<br>Global miss rate of L2 = 0.1 × 0.2 = <b>0.02</b> (2% of all accesses go to memory); local miss rate = 0.2.", "Numerical: two-level cache")
+ h("Cache stalls and CPI")
+ p("Memory stall cycles per instruction = (instruction-fetch misses + data-access misses) per instruction × miss penalty. Effective CPI = base CPI + stall cycles per instruction (see [[co-perf]]).")
+ example("Base CPI = 1. Instruction-cache miss rate 2%, data-cache miss rate 5%, 30% of instructions are loads/stores, miss penalty 100 cycles. "
          "<br>Instruction stalls = 1 × 0.02 × 100 = 2. Data stalls = 0.3 × 0.05 × 100 = 1.5. "
          "<br>Effective CPI = 1 + 2 + 1.5 = <b>4.5</b> — the machine runs 4.5 times slower than with a perfect cache.", "Numerical: CPI with cache misses")
+ h("Write policies")
+ table(["Policy", "On a write hit", "Advantages", "Drawbacks"],
  ["<b>Write-through</b>", "Write to the cache <b>and</b> to main memory at the same time", "Memory is always up to date; simple; good for coherence and DMA", "Every write goes to slow memory → heavy bus traffic. A <b>write buffer</b> hides some of the delay"],
  ["<b>Write-back</b> (copy-back, write-behind)", "Write only to the cache and set the <b>dirty bit</b>; write the block to memory only when it is <b>replaced</b>", "Far less memory traffic; repeated writes to one block cost one write-back", "Memory may be stale; needs a dirty bit; a miss that evicts a dirty block costs two transfers"])
+ table(["Policy", "On a write miss", "Usually paired with"],
  ["<b>Write-allocate</b> (fetch on write)", "Bring the block into the cache, then write it", "<b>Write-back</b>"],
  ["<b>No-write-allocate</b> (write-around)", "Write directly to memory; do not load the block into the cache", "<b>Write-through</b>"])
+ example("A program writes the same variable 1,000 times in a loop. Block = 32 bytes, word = 4 bytes. "
          "<br>Write-through: 1,000 writes go to memory = 1,000 × 4 = <b>4,000 bytes</b> of bus traffic. "
          "<br>Write-back: the writes stay in the cache; one block write happens when the line is finally evicted = <b>32 bytes</b>.", "Worked example: write traffic")
+ example("80% of accesses are reads, 20% writes. Cache 20 ns, memory 200 ns, read hit ratio 0.9; write-through with no write buffer, so every write takes a memory cycle; simultaneous access for reads. "
          "<br>T<sub>avg</sub> = 0.8 × (0.9 × 20 + 0.1 × 200) + 0.2 × 200 = 0.8 × 38 + 40 = 30.4 + 40 = <b>70.4 ns</b>. "
          "<br>The writes, though only 20%, cause more than half the average time — the reason write buffers and write-back exist.", "Numerical: write-through average time")
+ example("Write-back cache: hit time 10 ns, miss rate 5%, block fetch 100 ns, and 30% of replaced blocks are dirty (each needs a 100 ns write-back first). "
          "<br>Average miss penalty = 100 + 0.3 × 100 = 130 ns. AMAT = 10 + 0.05 × 130 = <b>16.5 ns</b>.", "Numerical: write-back with dirty blocks")
+ h("Replacement policies (when the set is full)")
+ table(["Policy", "Throws out", "Notes"],
  ["<b>LRU</b> (least recently used)", "The block not used for the longest time", "Best practical policy (uses temporal locality). Exact LRU needs log₂k! bits per set or counters; caches often use pseudo-LRU"],
  ["<b>FIFO</b>", "The block that came in earliest", "Simple (a round-robin pointer per set); ignores how often a block is used; can show Belady's anomaly"],
  ["<b>Random</b>", "Any block at random", "Very cheap; nearly as good as LRU for large caches"],
  ["LFU (least frequently used)", "The block with the fewest uses", "Needs counters; an old popular block may stay too long"],
  ["Optimal (Belady's MIN)", "The block that will be used farthest in the future", "Not implementable (needs the future); used only as a yardstick"])
+ example("Cache of 4 blocks; block references: <b>0, 8, 0, 6, 8</b>. "
          "<br><b>Direct mapped</b> (line = block mod 4): 0 → line 0 miss; 8 → line 0 miss (evicts 0); 0 → miss (evicts 8); 6 → line 2 miss; 8 → line 0 miss. <b>5 misses, 0 hits</b>. "
          "<br><b>2-way set associative, LRU</b> (2 sets; set = block mod 2, all go to set 0): 0 M; 8 M; 0 <b>H</b>; 6 M (evicts 8, the LRU); 8 M (evicts 0). <b>4 misses, 1 hit</b>. "
          "<br><b>Fully associative</b>: 0 M, 8 M, 0 H, 6 M, 8 H. <b>3 misses, 2 hits</b>. "
          "<br>More associativity → fewer conflict misses. (Hennessy–Patterson's example; checked with a small simulator.)", "Hit/miss trace: effect of associativity")
+ example("Direct-mapped cache with 4 lines; block references <b>0, 1, 4, 0, 8, 1, 5, 4, 0, 1</b> (line = block mod 4). The table below traces it. "
          "Total: <b>1 hit, 9 misses</b> (hit ratio 0.1). Lines 2 and 3 were never used — the misses come from blocks fighting over lines 0 and 1. "
          "The same trace in a 2-way cache gives 3 hits, and in a fully associative LRU cache also 3 hits.", "Hit/miss trace: direct mapped")
+ table(["Ref", "Line", "Result", "Line 0", "Line 1"],
                  ["0", "0", "Miss (compulsory)", "0", "–"],
                  ["1", "1", "Miss (compulsory)", "0", "1"],
                  ["4", "0", "Miss (compulsory), evicts 0", "4", "1"],
                  ["0", "0", "Miss, evicts 4", "0", "1"],
                  ["8", "0", "Miss (compulsory), evicts 0", "8", "1"],
                  ["1", "1", "<b>Hit</b>", "8", "1"],
                  ["5", "1", "Miss (compulsory), evicts 1", "8", "5"],
                  ["4", "0", "Miss, evicts 8", "4", "5"],
                  ["0", "0", "Miss, evicts 4", "0", "5"],
                  ["1", "1", "Miss, evicts 5", "0", "1"])
+ example("Fully associative cache with 4 lines; references <b>1, 2, 3, 4, 1, 5, 1, 2, 6, 1</b> (traced in the table below). "
          "LRU: <b>3 hits, 7 misses</b>. FIFO: <b>2 hits, 8 misses</b>. FIFO threw out block 1 even though it had just been used, because it had <b>arrived</b> first.", "Hit/miss trace: LRU vs FIFO")
+ table(["Ref", "LRU: result (contents, oldest use first)", "FIFO: result (contents, oldest arrival first)"],
                  ["1, 2, 3, 4", "4 misses → 1 2 3 4", "4 misses → 1 2 3 4"],
                  ["1", "<b>Hit</b> → 2 3 4 1", "<b>Hit</b> → 1 2 3 4 (order unchanged)"],
                  ["5", "Miss, evict 2 → 3 4 1 5", "Miss, evict 1 → 2 3 4 5"],
                  ["1", "<b>Hit</b> → 3 4 5 1", "Miss, evict 2 → 3 4 5 1"],
                  ["2", "Miss, evict 3 → 4 5 1 2", "Miss, evict 3 → 4 5 1 2"],
                  ["6", "Miss, evict 4 → 5 1 2 6", "Miss, evict 4 → 5 1 2 6"],
                  ["1", "<b>Hit</b>", "<b>Hit</b>"])
+ example("2-way set-associative cache with 4 lines (2 sets; set = block mod 2); references <b>0, 2, 0, 4, 0, 6, 1, 3, 1, 2</b>. "
          "<br><b>LRU</b>: set 0 sees 0 M, 2 M, 0 H, 4 M (evict 2), 0 H, 6 M (evict 4); set 1 sees 1 M, 3 M, 1 H; then 2 → set 0 M (evict 0). <b>3 hits, 7 misses</b>. "
          "<br><b>FIFO</b>: 0 M, 2 M, 0 H, 4 M (evict 0, the oldest arrival), 0 M (evict 2), 6 M (evict 4), 1 M, 3 M, 1 H, 2 M (evict 0). <b>2 hits, 8 misses</b>.", "Hit/miss trace: set associative")
+ h("The 3 Cs: why misses happen")
+ table(["Miss type", "Cause", "Reduced by", "Side effect"],
  ["<b>Compulsory</b> (cold-start, first-reference)", "First access to a block — it was never in the cache", "Larger blocks, prefetching", "Larger blocks raise the miss penalty and may add conflict misses"],
  ["<b>Capacity</b>", "The cache cannot hold all the blocks the program needs", "Larger cache", "Longer hit time, more cost"],
  ["<b>Conflict</b> (collision, interference)", "Too many blocks map to the same set, though other lines are free", "Higher associativity, victim cache", "Longer hit time"],
  ["Coherence (4th C)", "Another processor invalidated the block", "Better sharing patterns", "—"])
+ example("For the direct-mapped trace above (0, 1, 4, 0, 8, 1, 5, 4, 0, 1 with 4 lines, 9 misses): "
          "<br>Compulsory = number of distinct blocks = {0, 1, 4, 8, 5} = <b>5</b>. "
          "<br>A fully associative LRU cache of the same size misses 7 times, so capacity misses = 7 − 5 = <b>2</b>. "
          "<br>Conflict misses = 9 − 7 = <b>2</b> (the extra misses caused only by the direct mapping).", "Numerical: classifying misses")
+ h("Other ways caches are improved")
+ ul("<b>Split caches</b>: separate L1 instruction and data caches (a Harvard-style L1) so a fetch and a load can happen in the same cycle; L2/L3 are <b>unified</b>.",
     "<b>Victim cache</b>: a tiny fully associative buffer that holds recently evicted blocks — cuts conflict misses of a direct-mapped cache.",
     "<b>Prefetching</b> (hardware or compiler): fetch the next block before it is asked for.",
     "<b>Non-blocking (lockup-free) cache</b>: keeps serving hits while a miss is being handled. <b>Early restart / critical word first</b>: send the needed word to the CPU as soon as it arrives.",
     "Larger block size helps up to a point, then hurts (fewer blocks fit, larger miss penalty).")
+ h("Cache coherence (multiprocessors)")
+ p("When several cores each have a private cache, one core may change its copy of a block while another still holds the old value. Keeping all copies consistent is the <b>cache coherence problem</b>.")
+ table(["Approach", "Idea"],
  ["<b>Write-invalidate</b>", "Before writing, a core <b>invalidates</b> all other copies (most common, used by MESI)"],
  ["<b>Write-update</b> (write-broadcast)", "A write sends the new value to all other copies"],
  ["<b>Snooping</b> protocols", "Every cache watches (snoops) the shared bus; good for a few cores on one bus"],
  ["<b>Directory-based</b> protocols", "A directory records which caches hold each block; scales to many cores (no broadcast)"])
+ table(["MESI state", "Meaning", "Matches memory?", "Other copies?"],
  ["<b>M</b>odified", "Only this cache has it and has changed it (dirty)", "No", "None"],
  ["<b>E</b>xclusive", "Only this cache has it, unchanged", "Yes", "None"],
  ["<b>S</b>hared", "Unchanged; other caches may also hold it", "Yes", "Possibly"],
  ["<b>I</b>nvalid", "The line holds no valid data", "—", "—"])
+ p("MSI has three states (no E); <b>MOESI</b> (AMD) adds <b>O</b>wned; <b>MESIF</b> (Intel) adds <b>F</b>orward. MESI is also called the <b>Illinois protocol</b>.")
+ trap("Hierarchical AMAT is never smaller than t<sub>c</sub>, and the simultaneous formula has <b>no</b> t<sub>c</sub> in the miss term. Do not mix them. A <b>global</b> miss rate multiplies the miss rates of all levels; a <b>local</b> miss rate is for one level alone.")
+ trap("The <b>dirty bit</b> exists only in <b>write-back</b> caches. Write-through caches need only a valid bit. 'Write-through + write-allocate' and 'write-back + no-write-allocate' are possible but unusual pairings.")
+ key("Simultaneous: <b>T = h·t<sub>c</sub> + (1−h)·t<sub>m</sub></b>; hierarchical: <b>T = t<sub>c</sub> + (1−h)·t<sub>m</sub></b> (= hit time + miss rate × miss penalty). "
      "Two-level hierarchical: t<sub>1</sub> + (1−h<sub>1</sub>)[t<sub>2</sub> + (1−h<sub>2</sub>)t<sub>m</sub>]; global L2 miss rate = (1−h<sub>1</sub>)(1−h<sub>2</sub>). "
      "Miss penalty includes the whole block transfer. Write-through: memory always updated, more traffic, pairs with no-write-allocate. "
      "<b>Write-back</b>: dirty bit, writes memory only on replacement, pairs with write-allocate. "
      "LRU = best practical (temporal locality); FIFO may suffer Belady's anomaly; optimal not implementable; direct mapped needs no policy. "
      "3 Cs: compulsory (bigger blocks/prefetch), capacity (bigger cache), conflict (more associativity). "
      "Coherence: snooping (bus) or directory; write-invalidate vs write-update; <b>MESI = Modified, Exclusive, Shared, Invalid</b>.", "Most likely to be asked")
)),

S("co-mainmem", "Main Memory: Organisation, Interleaving, DRAM Refresh and Virtual Memory", (
plain("<b>Main memory</b> is the big working memory (RAM) that holds the programs and data currently in use. It is built from many <b>DRAM chips</b> arranged in rows and columns. "
      "Three practical questions come up: how chips are combined into a memory of the required size, how to make memory feel faster (<b>interleaving</b> and wide buses), and how DRAM keeps its data (<b>refresh</b>). "
      "Finally, <b>virtual memory</b> lets programs use more memory than is physically present.",
      analogy="Interleaving is like a bank with four cashiers instead of one: while the first cashier is still counting your money, the second can already start on the next customer, so the queue moves almost four times faster. DRAM refresh is like a leaking water tank that must be topped up every few milliseconds, or it empties.")
+ h("Memory chip organisation (recap)")
+ p("A chip described as <b>m × n</b> has m words of n bits each: it needs log₂ m address lines and n data lines, plus chip select (CS), read/write and power. Larger memories use several chips; the full method is in [[co-memdevices]].")
+ example("Build a 256K × 16 memory from 64K × 8 chips. "
          "<br>Chips = (256K ÷ 64K) × (16 ÷ 8) = 4 × 2 = <b>8 chips</b> (4 rows of 2 chips side by side). "
          "<br>Address lines in total = log₂ 256K = <b>18</b>; each chip uses 16 (log₂ 64K); the remaining 2 lines go to a <b>2-to-4 decoder</b> that selects one row of chips.", "Numerical: number of chips")
+ h("SRAM vs DRAM (quick recap)")
+ table(["", "SRAM (static)", "DRAM (dynamic)"],
  ["Cell", "Flip-flop of 6 transistors", "1 transistor + 1 capacitor"],
  ["Refresh", "Not needed (while powered)", "<b>Needed</b> every few ms (charge leaks)"],
  ["Speed", "Faster", "Slower"],
  ["Density / cost per bit", "Low density, costly", "High density, cheap"],
  ["Used for", "<b>Cache</b>, registers", "<b>Main memory</b>"],
  ["Address pins", "Full address at once", "Row and column addresses <b>multiplexed</b> on the same pins using RAS and CAS — so a 16M × 1 DRAM (24 address bits) needs only 12 address pins"])
+ h("DRAM generations")
+ table(["Type", "Key idea", "Voltage", "Prefetch"],
  ["SDRAM", "Synchronous with the bus clock; one transfer per clock", "3.3 V", "1n"],
  ["DDR SDRAM", "<b>Double data rate</b>: transfers on both rising and falling clock edges", "2.5 V", "2n"],
  ["DDR2", "Higher clock, lower power", "1.8 V", "4n"],
  ["DDR3", "Higher speed again", "1.5 V (DDR3L 1.35 V)", "8n"],
  ["DDR4", "Bank groups, up to 3200 MT/s (standard)", "1.2 V", "8n"],
  ["DDR5", "Two independent 32-bit sub-channels per module, on-module power management, on-die ECC; 4800–8800 MT/s", "1.1 V", "16n"])
+ p("Also: <b>GDDR</b> (graphics cards), <b>LPDDR</b> (phones, laptops), <b>HBM</b> (high-bandwidth memory stacked beside GPUs and AI chips).")
+ h("Memory bandwidth")
+ p("Bandwidth = bytes per transfer × transfers per second. For random-access memory with no overlap: bandwidth = word size ÷ cycle time.")
+ example("A memory has a 64-bit (8-byte) word and a 50 ns cycle time: bandwidth = 8 B ÷ 50 ns = <b>160 MB/s</b>. "
          "<br>A 64-bit DDR bus clocked at 200 MHz: 8 B × 200 M × 2 = <b>3.2 GB/s</b> (this is DDR-400 / PC-3200). "
          "<br>DDR4-3200 on a 64-bit channel: 3200 MT/s × 8 B = <b>25.6 GB/s</b>. DDR5-6400: 51.2 GB/s per 64-bit module.", "Numerical: bandwidth")
+ h("Memory interleaving")
+ p("Memory is split into several <b>modules</b> (banks), each with its own address and data registers, so several modules can be busy at once. How addresses are spread over the modules decides whether consecutive words can be read in parallel.")
+ table(["", "High-order interleaving", "Low-order interleaving"],
  ["Module chosen by", "The <b>high</b> (most significant) address bits", "The <b>low</b> (least significant) address bits"],
  ["Consecutive addresses", "Are in the <b>same</b> module", "Are in <b>different</b> modules (address mod m)"],
  ["Parallel access to a block", "No — one module does all the work", "<b>Yes</b> — m consecutive words come from m modules at once"],
  ["Good for", "Easy expansion (add a module); different programs in different modules; fault isolation", "<b>Fast block transfer</b> to cache, vector access"],
  ["Also called", "Consecutive (memory banking)", "True interleaving, m-way interleaving"])
+ example("16 words, 4 modules of 4 words each. Where is address <b>13</b> (binary 1101)? "
          "<br><b>Low-order</b>: module = 13 mod 4 = <b>1</b> (low 2 bits = 01), word inside module = 13 ÷ 4 = <b>3</b> (high bits 11). Addresses 0, 4, 8, 12 are in module 0; 1, 5, 9, 13 in module 1, and so on. "
          "<br><b>High-order</b>: module = 13 ÷ 4 = <b>3</b> (high bits 11), word = 13 mod 4 = <b>1</b>. Module 3 holds addresses 12–15.", "Numerical: which module holds an address")
+ example("A cache block is 4 words. Sending the address takes 1 clock cycle, each DRAM access takes 15 cycles, and sending one word on the bus takes 1 cycle (Hennessy–Patterson). "
          "<br><b>One-word-wide memory</b>: 1 + 4 × 15 + 4 × 1 = <b>65 cycles</b>; bandwidth = 16 B ÷ 65 ≈ 0.25 bytes/cycle. "
          "<br><b>4-way low-order interleaved</b> (one-word bus): all four modules are accessed together → 1 + 15 + 4 × 1 = <b>20 cycles</b>; 0.8 bytes/cycle. "
          "<br><b>Four-word-wide memory and bus</b>: 1 + 15 + 1 = <b>17 cycles</b>; ≈ 0.94 bytes/cycle (but a wide bus is costly).", "Numerical: interleaving and miss penalty")
+ example("Hamacher's version: 8-word blocks; 1 cycle to send the address; the first word is ready after 8 cycles and each later word of the same module after 4 more cycles; 1 cycle to send each word. "
          "<br>No interleaving: 1 + 8 + 7 × 4 + 1 = <b>38 cycles</b>. "
          "<br>4 interleaved modules: 1 + 8 (first 4 words, one from each module, in parallel) + 4 (send them, while the next 4 are being read) + 4 (send the last 4) = <b>17 cycles</b>.", "Numerical: interleaving (Hamacher)")
+ h("DRAM refresh")
+ p("A DRAM cell is a tiny capacitor whose charge leaks away, so every row must be read and rewritten (refreshed) within the <b>refresh period</b> (typically 64 ms in modern DRAM; older textbook chips use 2–16 ms). Refreshing a row refreshes every cell in it, so the time depends on the number of <b>rows</b>, not cells.")
+ table(["Method", "How it works"],
  ["<b>Burst</b> (centralised) refresh", "All rows refreshed one after another in a single burst; memory is unavailable for that whole stretch"],
  ["<b>Distributed</b> refresh", "One row refreshed every (refresh period ÷ number of rows); short pauses spread evenly"],
  ["RAS-only refresh", "Controller supplies the row address with RAS"],
  ["CAS-before-RAS (CBR)", "Chip uses its own internal row counter"],
  ["Self-refresh", "The chip refreshes itself in low-power (sleep) mode"])
+ example("A DRAM has 8,192 (8K) rows; each row must be refreshed every 64 ms; one row refresh takes 50 ns. "
          "<br>Time spent refreshing per period = 8192 × 50 ns = 409.6 µs. Fraction = 409.6 µs ÷ 64 ms = <b>0.64%</b> of the time. "
          "<br>Distributed refresh: one row every 64 ms ÷ 8192 = <b>7.8125 µs</b>.", "Numerical: refresh overhead")
+ example("A 1M × 1 DRAM chip is organised as 1024 rows × 1024 columns, refresh period 2 ms, one row refresh 50 ns. "
          "<br>Refresh time = 1024 × 50 ns = 51.2 µs per 2 ms → <b>2.56%</b>. A row must be refreshed every 2 ms ÷ 1024 ≈ <b>1.95 µs</b>. "
          "<br>If one row took 100 ns, the overhead would be 1024 × 100 ns ÷ 2 ms = <b>5.12%</b>. "
          "<br>If a memory is built from many such chips refreshed <b>in parallel</b>, the overhead stays the same — count the rows of <b>one</b> chip.", "Numerical: refresh with a square array")
+ trap("Refresh time depends on the number of <b>rows</b>, not on the number of cells or chips (chips are refreshed in parallel). SRAM needs <b>no</b> refresh. A DRAM read is destructive inside the chip, which is why DRAM cycle time is longer than its access time.")
+ h("Virtual memory (recap — full details on the OS page)")
+ p("<b>Virtual memory</b> lets each program use a large, private address space (virtual addresses) that the hardware maps to physical memory in fixed-size <b>pages</b>; pages not in RAM stay on disk and are loaded on a <b>page fault</b>. The <b>MMU</b> (memory management unit) does the translation using the <b>page table</b>, and the <b>TLB</b> (translation lookaside buffer, a small fully associative cache of page-table entries) makes it fast. "
    "Read <a href=\"operating-systems.html#s23\">Paging &amp; the TLB</a> and <a href=\"operating-systems.html#s25\">Virtual Memory &amp; Page Faults</a> for the OS side.")
+ table(["Cache", "Virtual memory"],
  ["Block (line), 32–128 bytes", "Page, typically 4 KB"],
  ["Miss → fetched by <b>hardware</b>", "Page fault → handled by the <b>OS</b> (software)"],
  ["Miss penalty ~100 cycles", "Page-fault penalty ~millions of cycles (disk)"],
  ["Mostly direct or set associative", "Fully associative (a page may go into any frame)"],
  ["Write-through or write-back", "Always <b>write-back</b> (disk is far too slow for write-through)"])
+ example("TLB lookup 20 ns, memory access 100 ns, TLB hit ratio 0.9 (one-level page table). "
          "<br>TLB hit: 20 + 100 = 120 ns. TLB miss: 20 + 100 (page table) + 100 (data) = 220 ns. "
          "<br>EMAT = 0.9 × 120 + 0.1 × 220 = 108 + 22 = <b>130 ns</b> (without a TLB every access would take 200 ns).", "Numerical: effective access time with a TLB")
+ example("Memory access 100 ns, page-fault service time 8 ms, page-fault rate 1 in a million (p = 10<sup>−6</sup>). "
          "<br>EAT = (1 − p) × 100 ns + p × 8,000,000 ns = 99.9999 + 8 ≈ <b>108 ns</b>. Even one fault per million accesses slows memory by 8%.", "Numerical: page-fault effect")
+ example("32-bit virtual address, 4 KB pages, 4-byte page-table entries. "
          "<br>Pages = 2<sup>32</sup> ÷ 2<sup>12</sup> = 2<sup>20</sup>. Page table = 2<sup>20</sup> × 4 B = <b>4 MB</b> per process. Page offset = 12 bits; virtual page number = 20 bits.", "Numerical: page-table size")
+ key("Chips needed = (total words ÷ chip words) × (word width ÷ chip width); extra address lines → decoder. SRAM (6T, no refresh) = cache; DRAM (1T1C, refresh, RAS/CAS multiplexed address) = main memory. "
      "DDR = 2 transfers per clock. Bandwidth = bytes per transfer × transfers/s. "
      "<b>Low-order interleaving</b>: module = address mod m, consecutive words in different modules → fast block transfer; high-order: module = high bits, easy expansion. "
      "Miss penalty: one-word 1 + 4×15 + 4 = 65; interleaved 1 + 15 + 4 = 20; wide 17. "
      "Refresh overhead = rows × row-refresh time ÷ refresh period; distributed interval = period ÷ rows. "
      "Virtual memory: page table + TLB in the MMU; EMAT with TLB = h(t<sub>TLB</sub> + m) + (1−h)(t<sub>TLB</sub> + 2m); page table = (2<sup>VA</sup> ÷ page size) × PTE size; VM is always write-back.", "Most likely to be asked")
)),

S("co-secondary", "Secondary Storage: Magnetic Disk, SSD, RAID and Optical Media", (
plain("<b>Secondary storage</b> keeps data permanently (it is non-volatile) and in huge amounts, but it is far slower than RAM. The classic device is the <b>hard disk</b>: spinning platters with a moving read/write head. "
      "Most exam numericals ask how long a disk takes to reach and read data (<b>seek + rotational latency + transfer</b>) and how much it can hold. <b>RAID</b> combines several disks for speed or safety; <b>SSDs</b> use flash chips with no moving parts.",
      analogy="A hard disk is like an old record player: the arm must first swing to the right groove (seek time), then you wait for the right part of the record to come round under the needle (rotational latency), and then the music plays as it passes (transfer time).")
+ h("Structure of a magnetic disk")
+ table(["Part", "Meaning"],
  ["<b>Platter</b>", "A rigid disk coated with magnetic material; usually both sides (surfaces) are used"],
  ["<b>Surface</b>", "One side of a platter, with its own read/write <b>head</b>. Surfaces = heads"],
  ["<b>Track</b>", "A concentric circle on a surface"],
  ["<b>Sector</b>", "A piece of a track — the smallest unit read or written (512 bytes traditionally, 4 KB on 'Advanced Format' disks). Sectors are separated by gaps"],
  ["<b>Cylinder</b>", "The set of tracks at the same arm position on all surfaces. Number of cylinders = tracks per surface"],
  ["Actuator / arm", "Moves all heads together (only one head reads at a time)"],
  ["Spindle", "Spins the platters at a constant speed: 5,400, 7,200, 10,000 or 15,000 rpm"],
  ["Cluster / block", "The OS's allocation unit: a group of sectors"])
+ h("Recording layouts")
+ table(["Layout", "Idea", "Effect"],
  ["<b>CAV</b> — constant angular velocity", "Same number of sectors on every track; disk spins at a fixed speed", "Simple addressing; outer tracks waste space (bits spread out). Older hard disks, floppies"],
  ["<b>CLV</b> — constant linear velocity", "Bit density the same everywhere; motor speeds up for inner tracks", "More capacity; used by <b>CD and DVD</b> (single spiral track)"],
  ["<b>ZBR</b> — zoned bit recording (multiple-zone)", "Tracks grouped into zones; outer zones have more sectors", "Used by modern hard disks; outer zones transfer faster"])
+ h("Disk access time")
+ table(["Component", "Meaning", "How to compute"],
  ["<b>Seek time</b>", "Moving the arm to the right track", "Given (average seek); sometimes 'average seek = time to cross one-third of the tracks'"],
  ["<b>Rotational latency</b>", "Waiting for the sector to come under the head", "Average = <b>½ × time for one rotation</b> = ½ × 60 ÷ rpm"],
  ["<b>Transfer time</b>", "Reading the data as it passes under the head", "(bytes to read ÷ bytes per track) × rotation time; or bytes ÷ data transfer rate"],
  ["Controller overhead", "Electronics", "Added if given"],
  ["Queuing delay", "Waiting for earlier requests", "Added if given (disk scheduling — see <a href=\"operating-systems.html#s29\">Disk Scheduling</a>)"])
+ p("<b>Access time = seek time + rotational latency + transfer time (+ controller overhead)</b>. Data transfer rate = bytes per track × rotations per second.")
+ example("A disk spins at <b>7,200 rpm</b>, average seek 5 ms, 64 sectors per track, 512 bytes per sector, controller overhead 0.2 ms. Time to read a 4 KB block? "
          "<br>One rotation = 60 ÷ 7200 s = <b>8.33 ms</b>; average rotational latency = 4.17 ms. "
          "<br>Track capacity = 64 × 512 = 32 KB; 4 KB = 8 sectors = 1/8 of a track → transfer = 8.33 ÷ 8 = 1.04 ms. "
          "<br>Access time = 5 + 4.17 + 1.04 + 0.2 = <b>≈ 10.41 ms</b>. "
          "<br>Data transfer rate = 32 KB × 120 rotations/s = 3,932,160 B/s = <b>3.75 MB/s</b>.", "Numerical: disk access time")
+ example("Speed facts to remember: 3,600 rpm → 16.67 ms per rotation (8.33 ms latency); 5,400 rpm → 11.1 ms; 6,000 rpm → <b>10 ms</b> (5 ms latency); 7,200 rpm → 8.33 ms; 7,500 rpm → 8 ms; 10,000 rpm → 6 ms; 15,000 rpm → 4 ms (2 ms latency). "
          "<br>A 3,600 rpm disk with 100 KB per track transfers 100 KB × 60 = <b>6,000 KB/s</b>.", "Quick numbers: rpm to rotation time")
+ example("Average seek 4 ms, 7,500 rpm, 512-byte sectors, 500 sectors per track. A file of 2,500 sectors (1.28 MB) is read. (Stallings.) "
          "<br>Rotation = 8 ms, latency = 4 ms, one sector = 8 ÷ 500 = 0.016 ms. "
          "<br><b>Stored sequentially</b> on 5 adjacent tracks: first track = 4 (seek) + 4 (latency) + 8 (read a full track) = 16 ms; the other 4 tracks need no seek: 4 × (4 + 8) = 48 ms. Total = <b>64 ms</b>. "
          "<br><b>Sectors scattered randomly</b>: each sector costs 4 + 4 + 0.016 = 8.016 ms → 2,500 × 8.016 = <b>20.04 s</b>, about 300 times slower. Layout matters more than raw speed.", "Numerical: sequential vs random reading")
+ example("Seek time 4 ms, 10,000 rpm, 600 sectors per track, 512 bytes per sector. A file of 2,000 sectors; every sector needs a fresh seek and an average rotational latency. "
          "<br>Rotation = 60 ÷ 10000 = 6 ms; latency = 3 ms; reading one sector = 6 ÷ 600 = 0.01 ms. "
          "<br>Per sector = 4 + 3 + 0.01 = 7.01 ms; total = 2,000 × 7.01 = <b>14,020 ms</b> (GATE 2015).", "Numerical: file read with a seek per sector")
+ h("Disk capacity")
+ p("<b>Capacity = surfaces × tracks per surface × sectors per track × bytes per sector</b>. (Platters × 2 = surfaces, if both sides are used.)")
+ example("A disk pack has 8 platters (16 surfaces), 1,024 tracks per surface, 64 sectors per track, 512 bytes per sector. "
          "<br>Capacity = 16 × 1024 × 64 × 512 = 2<sup>4</sup> × 2<sup>10</sup> × 2<sup>6</sup> × 2<sup>9</sup> = 2<sup>29</sup> bytes = <b>512 MB</b>. Cylinders = <b>1,024</b>. "
          "<br>Bits to address a sector = 4 (surface) + 10 (track) + 6 (sector) = <b>20 bits</b>; to address a byte = 20 + 9 = 29 bits. "
          "<br>A cylinder holds 16 × 64 × 512 = 512 KB.", "Numerical: capacity and address bits")
+ trap("Rotational latency is <b>half</b> a rotation on average — not a full rotation. Formatted capacity is less than unformatted (gaps, headers, ECC). Disk makers quote GB = 10<sup>9</sup> bytes, which is why a '1 TB' disk shows about 931 GiB in the OS.")
+ h("Solid-state drive (SSD)")
+ table(["Feature", "Detail"],
  ["Storage", "<b>NAND flash</b> memory chips; no moving parts → no seek or rotational latency"],
  ["Cells", "SLC (1 bit per cell, fastest, most durable), MLC (2), TLC (3), QLC (4 — cheapest, least endurance)"],
  ["Read / write unit", "Read and write by <b>page</b> (4–16 KB); erase only by whole <b>block</b> (many pages). A page must be erased before it can be rewritten"],
  ["Wear", "Each block survives a limited number of program/erase (P/E) cycles → <b>wear levelling</b> spreads writes"],
  ["Controller jobs", "Flash translation layer (FTL), garbage collection, wear levelling, ECC; the OS sends <b>TRIM</b> to mark deleted blocks"],
  ["Interfaces", "SATA (up to ~550 MB/s) or <b>NVMe over PCIe</b> (several GB/s); M.2 is a form factor, not a protocol"],
  ["vs HDD", "Much faster random access, silent, shock-proof, less power; costlier per GB; limited write endurance"])
+ h("RAID — Redundant Array of Independent (Inexpensive) Disks")
+ p("RAID combines several disks so they act as one. <b>Striping</b> spreads data over disks for speed; <b>mirroring</b> or <b>parity</b> adds redundancy so data survives a disk failure. (Term from Patterson, Gibson and Katz, 1988.)")
+ table(["Level", "Method", "Usable capacity (n disks of size C)", "Disk failures survived", "Notes"],
  ["<b>RAID 0</b>", "Block-level striping, <b>no redundancy</b>", "n × C", "<b>0</b>", "Fastest, cheapest; one failure loses everything. Not truly 'redundant'"],
  ["<b>RAID 1</b>", "<b>Mirroring</b> (duplicate copies)", "n × C ÷ 2", "1 per mirrored pair", "Fast reads, 100% overhead"],
  ["RAID 2", "Bit-level striping with <b>Hamming code</b> ECC disks", "Less than n × C", "1", "Obsolete (disks now have internal ECC)"],
  ["RAID 3", "Byte-level striping, one dedicated <b>parity</b> disk", "(n − 1) × C", "1", "Good for large sequential transfers"],
  ["RAID 4", "Block-level striping, one dedicated parity disk", "(n − 1) × C", "1", "Parity disk is a write <b>bottleneck</b>"],
  ["<b>RAID 5</b>", "Block-level striping with <b>distributed parity</b>", "(n − 1) × C", "<b>1</b>", "Needs at least 3 disks; most popular balance"],
  ["<b>RAID 6</b>", "Block-level striping with <b>two</b> independent parities (P + Q)", "(n − 2) × C", "<b>2</b>", "Needs at least 4 disks"],
  ["RAID 10 (1+0)", "Mirrored pairs, then striped", "n × C ÷ 2", "At least 1 (one per pair)", "Fast and safe; costly"])
+ example("Six 2 TB disks. Usable capacity: RAID 0 = 6 × 2 = <b>12 TB</b> (no protection); RAID 1 / RAID 10 = 12 ÷ 2 = <b>6 TB</b>; RAID 5 = (6 − 1) × 2 = <b>10 TB</b> (survives 1 failure); RAID 6 = (6 − 2) × 2 = <b>8 TB</b> (survives 2 failures).", "Numerical: RAID capacity")
+ trap("RAID 0 has <b>no</b> fault tolerance. RAID 4 and RAID 5 both use block striping with one parity block per stripe; the difference is that RAID 4 keeps all parity on <b>one</b> disk while RAID 5 <b>distributes</b> it. RAID 6 survives <b>two</b> failures. RAID is not a backup: it does not protect against deletion or viruses.")
+ h("Optical media and tape")
+ table(["Medium", "Capacity", "Laser wavelength", "Notes"],
  ["<b>CD</b> (compact disc)", "650–700 MB", "780 nm (infrared)", "Single spiral track, CLV; CD-ROM, CD-R (write once), CD-RW"],
  ["<b>DVD</b>", "4.7 GB single layer; 8.5 GB dual layer; 17 GB double-sided dual-layer", "650 nm (red)", "Smaller pits, tighter track"],
  ["<b>Blu-ray</b>", "25 GB per layer (50 GB dual; 100–128 GB BDXL)", "<b>405 nm (blue-violet)</b>", "Shortest wavelength → most data"],
  ["Magnetic tape (LTO)", "LTO-9: 18 TB native", "—", "<b>Sequential access</b>; cheapest per GB; backups and archives"],
  ["Floppy disk (historic)", "1.44 MB (3.5-inch)", "—", "Magnetic, removable"])
+ p("Optical discs are read with a laser that detects <b>pits</b> and <b>lands</b>. WORM = write once, read many (CD-R, DVD-R).")
+ key("Disk: platters → surfaces (one head each) → tracks → sectors; cylinder = same track on all surfaces. "
      "<b>Access time = seek + rotational latency + transfer (+ controller)</b>; average latency = ½ × 60/rpm (7200 rpm → 4.17 ms; 6000 rpm → 5 ms). "
      "Transfer rate = bytes per track × rotations per second. <b>Capacity = surfaces × tracks × sectors × bytes per sector</b>. "
      "CAV = same sectors per track (HDD, floppy); CLV = same density (CD/DVD); ZBR in modern HDDs. "
      "SSD: NAND flash, page read/write, block erase, wear levelling, TRIM, NVMe. "
      "RAID 0 striping (no fault tolerance, n·C), RAID 1 mirroring (n·C/2), RAID 3/4 dedicated parity, <b>RAID 5 distributed parity ((n−1)·C, 1 failure)</b>, <b>RAID 6 dual parity ((n−2)·C, 2 failures)</b>. "
      "CD 700 MB/780 nm, DVD 4.7 GB/650 nm, Blu-ray 25 GB/405 nm. Tape = sequential access.", "Most likely to be asked")
+ note("Real exam questions on memory and disks: <a href=\"cs-pyq.html#p-coa-mem\">COA memory PYQs</a>.")
)),

]
