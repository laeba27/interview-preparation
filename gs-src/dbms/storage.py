from h import S, plain, key, trap, note, h, p, ul, ol, table, example

PART = "Part 6 — Storage, Indexing and Query Processing"
NAV = "Storage &amp; Indexing"

BPLUS_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 210" role="img" aria-label="B+ tree with root keys 30 and 60, three leaves 10 20, 30 40 50, 60 70 linked left to right, each leaf key pointing to a record">
  <rect class="d-fill-accent" x="290" y="20" width="140" height="36" rx="4"/><rect class="d-box-accent" x="290" y="20" width="140" height="36" rx="4"/>
  <text class="d-label" x="337" y="43" text-anchor="middle">30</text><text class="d-label" x="383" y="43" text-anchor="middle">60</text>
  <path class="d-line" d="M360 20V56"/>
  <path class="d-line" d="M296 56L120 110M360 56V110M424 56L600 110"/>
  <text class="d-sub" x="160" y="80">&lt; 30</text><text class="d-sub" x="368" y="88">30 ≤ k &lt; 60</text><text class="d-sub" x="530" y="80">≥ 60</text>
  <rect class="d-box" x="60" y="110" width="120" height="36" rx="4"/><text class="d-mono" x="95" y="133" text-anchor="middle">10</text><text class="d-mono" x="145" y="133" text-anchor="middle">20</text>
  <rect class="d-box" x="290" y="110" width="140" height="36" rx="4"/><text class="d-mono" x="320" y="133" text-anchor="middle">30</text><text class="d-mono" x="360" y="133" text-anchor="middle">40</text><text class="d-mono" x="400" y="133" text-anchor="middle">50</text>
  <rect class="d-box" x="540" y="110" width="120" height="36" rx="4"/><text class="d-mono" x="575" y="133" text-anchor="middle">60</text><text class="d-mono" x="625" y="133" text-anchor="middle">70</text>
  <path class="d-line-accent" d="M180 128H284M430 128H534"/>
  <path class="d-arrow-accent" d="M290 128l-8-4v8zM540 128l-8-4v8z"/>
  <text class="d-accent-text" x="235" y="122" text-anchor="middle">next leaf</text><text class="d-accent-text" x="485" y="122" text-anchor="middle">next leaf</text>
  <path class="d-dash" d="M95 146V172M145 146V172M320 146V172M360 146V172M400 146V172M575 146V172M625 146V172"/>
  <text class="d-sub" x="360" y="192" text-anchor="middle">every key in a leaf points to its record on disk; internal keys (30, 60) are only signposts and are repeated in the leaves</text>
</svg>
<figcaption>A small B+ tree. Searches go from the root down to a leaf; range queries then walk along the linked leaves.</figcaption>
</figure>
"""

EXT_HASH_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 240" role="img" aria-label="Extendible hashing with global depth 2: directory entries 00, 01, 10, 11. Entry 00 points to bucket A holding 4 with local depth 2; entries 01 and 11 both point to bucket B holding 9 and 13 with local depth 1; entry 10 points to bucket C holding 6 and 22 with local depth 2">
  <text class="d-label" x="130" y="36" text-anchor="middle">directory (global depth 2)</text>
  <rect class="d-box" x="90" y="50" width="80" height="30" rx="4"/><text class="d-mono" x="130" y="70" text-anchor="middle">00</text>
  <rect class="d-box" x="90" y="90" width="80" height="30" rx="4"/><text class="d-mono" x="130" y="110" text-anchor="middle">01</text>
  <rect class="d-box" x="90" y="130" width="80" height="30" rx="4"/><text class="d-mono" x="130" y="150" text-anchor="middle">10</text>
  <rect class="d-box" x="90" y="170" width="80" height="30" rx="4"/><text class="d-mono" x="130" y="190" text-anchor="middle">11</text>
  <text class="d-label" x="530" y="36" text-anchor="middle">buckets (capacity 2)</text>
  <rect class="d-box" x="420" y="48" width="220" height="34" rx="4"/><text class="d-mono" x="436" y="70">A: 4</text><text class="d-sub" x="628" y="70" text-anchor="end">local depth 2</text>
  <rect class="d-fill-accent" x="420" y="108" width="220" height="34" rx="4"/><rect class="d-box-accent" x="420" y="108" width="220" height="34" rx="4"/><text class="d-mono" x="436" y="130">B: 9, 13</text><text class="d-accent-text" x="628" y="130" text-anchor="end">local depth 1</text>
  <rect class="d-box" x="420" y="168" width="220" height="34" rx="4"/><text class="d-mono" x="436" y="190">C: 6, 22</text><text class="d-sub" x="628" y="190" text-anchor="end">local depth 2</text>
  <path class="d-line" d="M170 65H412M170 145H260L400 185H412"/>
  <path class="d-arrow" d="M420 65l-8-4v8zM420 185l-8-4v8z"/>
  <path class="d-line-accent" d="M170 105H260L400 125H412M170 185H240L400 125H412"/>
  <path class="d-arrow-accent" d="M420 125l-8-4v8z"/>
  <text class="d-sub" x="360" y="226" text-anchor="middle">B has local depth 1 &lt; global depth 2, so 2^(2 − 1) = 2 directory entries share it; it can split without doubling the directory</text>
</svg>
<figcaption>Extendible hashing after inserting 4, 6, 9, 13, 22 (last bits of the key, bucket size 2). Two directory slots point to the same bucket B.</figcaption>
</figure>
"""

SECTIONS = [

# ---------------------------------------------------------------- storage
S("d-file", "Storage Hierarchy, Disk Structure and Access Time", (
plain("Data lives on disk in <b>blocks</b> (also called <b>pages</b>). A block is the unit that moves between disk and memory: the DBMS never reads one record alone, it reads the whole block that holds it. Reading a block from a hard disk takes milliseconds; reading memory takes nanoseconds, about <b>100,000 times faster</b>. So database speed is measured mostly in <b>number of block accesses</b>, and almost every idea in this part (indexes, B+ trees, hashing, join algorithms) exists to reduce that number.",
      analogy="RAM is your desk and the disk is a cupboard in another room. Each trip to the cupboard is slow, so you bring back a whole box (a block), not one sheet.")
+ h("Memory hierarchy")
+ table(["Level", "Example", "Rough access time", "Survives power cut?", "Cost per GB"],
  ["Registers, cache", "CPU cache (SRAM)", "about 1–10 ns", "No (volatile)", "Highest"],
  ["<b>Main memory</b>", "RAM (DRAM)", "about 50–100 ns", "No (volatile)", "High"],
  ["Flash / <b>SSD</b>", "NAND flash", "about 20–100 µs per page", "Yes", "Medium"],
  ["<b>Magnetic disk</b> (HDD)", "Hard disk", "about 5–10 ms per random block", "Yes", "Low"],
  ["Tertiary", "Magnetic tape, optical disc", "Seconds to minutes (load and wind)", "Yes", "Lowest"])
+ ul("Going down the table: <b>slower, bigger and cheaper</b> per byte. Going up: faster, smaller, costlier.",
     "<b>Primary storage</b> = cache and RAM (the CPU works on it directly). <b>Secondary storage</b> = disk and SSD (online, non-volatile). <b>Tertiary storage</b> = tape and optical (offline, for archives and backups).",
     "<b>Volatile</b> storage loses its contents when power goes; <b>non-volatile</b> storage keeps them. This is why every committed change must reach non-volatile storage (the log) before the DBMS says 'done'.",
     "<b>Stable storage</b> is a theoretical store that never loses data. It is approximated by keeping copies on several disks or sites (RAID, remote copies). The recovery log is kept on it.",
     "<b>SSD</b>: no moving parts, so no seek or rotational delay; random reads are far faster than on a hard disk. But flash is written in pages and erased in large blocks, and each cell survives only a limited number of writes, so the drive spreads writes evenly (<b>wear levelling</b>).",
     "Tape allows only <b>sequential access</b> (to reach the end you wind through everything before it). Disks allow <b>direct (random) access</b>.")
+ h("Structure of a hard disk")
+ ul("A disk has several <b>platters</b> on one spindle. Each platter has two <b>surfaces</b>, each with its own read–write <b>head</b>.",
     "Each surface is divided into concentric circles called <b>tracks</b>; each track is divided into <b>sectors</b> (commonly 512 bytes or 4 KB). The sector is the smallest unit the hardware reads.",
     "All heads sit on one <b>arm assembly</b> and move together. The set of tracks at the same position on all surfaces is a <b>cylinder</b>. Data placed in one cylinder can be read without moving the arm.",
     "A <b>block</b> is a group of consecutive sectors, chosen by the operating system or DBMS (for example 4 KB or 8 KB).",
     "<b>Capacity = surfaces × tracks per surface × sectors per track × bytes per sector.</b> Number of cylinders = tracks per surface.")
+ example("A disk has 16 surfaces, 2,048 tracks per surface, 256 sectors per track and 512 bytes per sector.<br>"
          "Capacity = 16 × 2048 × 256 × 512 = 4,294,967,296 bytes = <b>4 GB</b> (2<sup>4</sup> × 2<sup>11</sup> × 2<sup>8</sup> × 2<sup>9</sup> = 2<sup>32</sup>).<br>"
          "Cylinders = <b>2,048</b>. One cylinder holds 16 × 256 × 512 bytes = <b>2 MB</b>.<br>"
          "To name one sector you need 4 bits (surface) + 11 bits (track) + 8 bits (sector) = <b>23 bits</b>.", "Worked example: disk capacity")
+ h("Disk access time")
+ plain("Time to read one block = <b>seek time</b> (move the arm to the right track) + <b>rotational latency</b> (wait until the sector comes under the head) + <b>transfer time</b> (read the bytes as they pass).")
+ ul("One rotation takes <b>60 / rpm seconds</b> = 60,000 / rpm milliseconds.",
     "<b>Average rotational latency = half a rotation.</b> Sometimes the sector is just arriving, sometimes it has just passed, so on average you wait half a turn.",
     "Transfer rate = bytes on one track / time for one rotation. Transfer time for one sector = rotation time / sectors per track.",
     "If only the maximum seek time is given, many textbooks take the <b>average seek ≈ one-third</b> of the maximum.",
     "Seek and latency are paid once per <b>random</b> access. When blocks are next to each other (sequential), you pay them once and then only transfer time. This is why sorted files, clustered indexes and linked B+ tree leaves are so much faster for range scans.")
+ example("7200 rpm disk: one rotation = 60,000 / 7200 = 8.33 ms, so average rotational latency ≈ <b>4.17 ms</b>. With 5 ms average seek and a 4 KB block at 100 MB/s (4,096 / 10<sup>8</sup> s ≈ 0.041 ms), one random block read takes 5 + 4.17 + 0.04 ≈ <b>9.2 ms</b>.", "Worked example 1")
+ example("6000 rpm disk, 100 sectors per track, 512 bytes per sector, average seek 8 ms.<br>"
          "Rotation = 60,000 / 6000 = 10 ms, so latency = <b>5 ms</b>.<br>"
          "Transfer rate = (100 × 512) bytes per 10 ms = 5,120 bytes per ms = <b>5.12 MB/s</b>.<br>"
          "Transfer time for one sector = 10 / 100 = <b>0.1 ms</b>.<br>"
          "Average time to read one sector = 8 + 5 + 0.1 = <b>13.1 ms</b>.", "Worked example 2")
+ example("Read 1,000 blocks on the 7200 rpm disk of example 1.<br>"
          "<b>Random</b> (blocks scattered): 1000 × 9.2 ms ≈ <b>9.2 seconds</b>.<br>"
          "<b>Sequential</b> (blocks next to each other): one seek + one latency + 1000 transfers = 5 + 4.17 + 1000 × 0.041 ≈ <b>50 ms</b>.<br>"
          "Sequential reading is about 180 times faster. Lesson: <b>layout on disk matters</b> as much as the number of blocks.", "Worked example 3: random vs sequential")
+ trap("Average rotational latency is <b>half</b> a rotation, not a full one. Convert rpm carefully: 60,000 / rpm gives <b>milliseconds</b>. Number of <b>cylinders = tracks per surface</b> (do not multiply by surfaces). '8 platters' means 16 surfaces only if both sides are used; follow the question.")
)),

S("d-bufmgr", "Buffer Manager: Pinning, Dirty Pages and Replacement Policies", (
plain("The <b>buffer pool</b> is the part of main memory where the DBMS keeps copies of disk blocks. It is divided into equal slots called <b>frames</b>, each holding one block. The <b>buffer manager</b> decides which blocks stay in memory and which are thrown out, so that most requests are served from RAM without touching the disk.",
      analogy="A small reading table in a library. Only a few books fit on the table. When it is full and you need a new book, you must return one to the shelf. Which one you return decides how many trips you make.")
+ h("What happens when a block is requested")
+ ol("The buffer manager looks for the block in the pool. If it is there, that is a <b>hit</b>: return its address.",
     "If not (a <b>miss</b>), choose a <b>victim</b> frame using the replacement policy. Only frames with pin count 0 can be chosen.",
     "If the victim is <b>dirty</b> (changed since it was read), write it back to disk first.",
     "Read the requested block into the frame, set its <b>pin count</b> to 1 and return its address.",
     "When the caller has finished, it <b>unpins</b> the block (pin count − 1) and tells the manager whether it changed the block (sets the dirty bit).")
+ table(["Term", "Meaning"],
  ["<b>Frame</b>", "One slot of the buffer pool, the size of one block"],
  ["<b>Pin count</b>", "How many users are using the block right now. A block with pin count &gt; 0 <b>cannot</b> be thrown out. It is a counter, not just a yes/no bit"],
  ["<b>Dirty bit</b>", "Set when the block has been changed in memory. A dirty block must be written to disk before its frame is reused"],
  ["<b>Hit ratio</b>", "Fraction of requests served from the pool"],
  ["<b>Forced output</b>", "Writing a block to disk on purpose (for example at commit or checkpoint), even though its frame is not needed"],
  ["<b>Prefetching</b>", "Reading blocks before they are asked for, when the DBMS knows a sequential scan is running"])
+ h("Replacement policies")
+ table(["Policy", "Throws out", "Good for", "Weakness"],
  ["<b>LRU</b> (least recently used)", "The block unused for the longest time", "General use; most common", "Fails badly for repeated sequential scans (see below)"],
  ["<b>MRU</b> (most recently used)", "The block used most recently", "<b>Repeated sequential scans</b>, such as the inner relation of a nested-loop join", "Bad when recent blocks are reused soon"],
  ["FIFO", "The block that came in first", "Simple", "Throws out hot blocks that are used again and again"],
  ["<b>Clock</b> (second chance)", "The first unpinned frame whose reference bit is 0, scanning in a circle", "Cheap approximation of LRU", "Only approximate"],
  ["Toss-immediate", "A block as soon as its last tuple is processed", "Blocks of the outer relation in a scan", "—"])
+ ul("<b>Clock</b>: each frame has a <b>reference bit</b>, set to 1 when the block is used. A 'hand' moves round the frames. If the bit is 1, set it to 0 and move on (the block gets a second chance). If the bit is 0 and the frame is unpinned, choose it.",
     "Why the DBMS keeps its own buffer manager instead of trusting the operating system: it <b>knows the access pattern</b> of each query (so it can prefetch or use MRU), and for recovery it must <b>control when pages reach disk</b>. The write-ahead log rule says the log record must be on disk before the changed data block (section [[d-rec]]).")
+ example("3 frames; a query scans a 4-block file (blocks 1, 2, 3, 4) three times in a row, so the requests are 1 2 3 4 1 2 3 4 1 2 3 4.<br>"
          "<b>LRU</b>: after 1, 2, 3 fill the pool, block 4 throws out block 1, which is exactly the next block needed. Then 1 throws out 2, 2 throws out 3, and so on. <b>Every one of the 12 requests is a miss.</b> This is called <b>sequential flooding</b>.<br>"
          "<b>MRU</b>: block 4 throws out 3 (the most recent), keeping 1 and 2. Then 1 and 2 are hits; 3 is a miss (throws out 2); 4 and 1 are hits; 2 is a miss; 3 and 4 are hits. Total = <b>6 misses</b>, half of LRU.", "Worked example: why MRU beats LRU for repeated scans")
+ example("Hit ratio 0.9, memory access 0.0001 ms, disk access 10 ms.<br>"
          "Average access time = 0.9 × 0.0001 + 0.1 × 10 ≈ <b>1.0 ms</b>.<br>"
          "With hit ratio 0.99: 0.99 × 0.0001 + 0.01 × 10 ≈ <b>0.1 ms</b>, ten times faster. A small rise in hit ratio gives a large gain, because the disk dominates.", "Worked example: effect of hit ratio")
+ trap("A <b>pinned</b> block can never be the victim, even if LRU picks it. A <b>dirty</b> block can be a victim; it only has to be written back first. 'MRU is good for repeated sequential scans; LRU suffers sequential flooding' is a favourite one-liner.")
)),

S("d-raid", "RAID Levels: Striping, Mirroring, Parity and Capacity Numericals", (
plain("<b>RAID</b> (Redundant Array of Independent Disks; originally 'Inexpensive') makes many disks work as one. It uses two ideas: <b>striping</b> spreads data across disks so they work in parallel (speed), and <b>redundancy</b> (mirroring or parity) lets the data survive a disk failure (reliability).",
      analogy="Striping is splitting a long book among friends so each reads a few chapters at the same time. Mirroring is keeping a photocopy. Parity is a check page from which any one lost page can be rebuilt.")
+ h("Why redundancy is needed")
+ ul("With many disks, <b>some</b> disk fails often. If one disk lasts 100,000 hours on average (MTTF, mean time to failure), then in an array of 100 disks some disk fails about every 100,000 / 100 = <b>1,000 hours ≈ 42 days</b>.",
     "<b>Mirrored pair</b>: data is lost only if the second disk fails while the first is being repaired. Mean time to data loss ≈ MTTF² / (2 × MTTR). With MTTF = 100,000 h and repair time MTTR = 10 h: 100,000² / 20 = 5 × 10<sup>8</sup> hours ≈ <b>57,000 years</b> (assuming independent failures).")
+ h("How parity works (XOR)")
+ plain("Parity block = data blocks combined with <b>XOR</b> (exclusive OR: 1 when the bits differ, 0 when they are the same). If any one block is lost, XOR of all the others gives it back.")
+ example("Data blocks on three disks: 1011, 0110, 1100. Parity = 1011 ⊕ 0110 ⊕ 1100 = <b>0001</b>.<br>"
          "The disk with 0110 fails. Rebuild it: 1011 ⊕ 1100 ⊕ 0001 = <b>0110</b>. Correct.", "Worked example: rebuilding a lost block")
+ ul("<b>Small-write penalty in RAID 5</b>: to change one data block, new parity = old parity ⊕ old data ⊕ new data. So one logical write needs <b>4 disk I/Os</b>: read old data, read old parity, write new data, write new parity.",
     "RAID 6 keeps two parity blocks, so one small write needs <b>6 I/Os</b>. RAID 1 needs 2 writes (one per copy) and no reads.")
+ h("RAID levels compared (n disks, each of capacity C)")
+ table(["Level", "Technique", "Min disks", "Usable space", "Failures survived", "Remarks"],
  ["<b>RAID 0</b>", "Block <b>striping</b>, no redundancy", "2", "<b>nC</b>", "<b>0</b>", "Fastest; any failure loses data; for temporary data"],
  ["<b>RAID 1</b>", "<b>Mirroring</b>", "2", "nC / 2", "1 per mirror pair", "Reads fast (either copy); good for logs"],
  ["RAID 2", "Bit-level striping with <b>Hamming-code</b> ECC disks", "Several", "Less than nC", "1", "Obsolete (disks have their own ECC)"],
  ["RAID 3", "Bit- or byte-level striping, one <b>dedicated parity</b> disk", "3", "(n − 1)C", "1", "Good for large sequential transfers"],
  ["RAID 4", "<b>Block</b>-level striping, one dedicated parity disk", "3", "(n − 1)C", "1", "Parity disk is a <b>bottleneck</b> on writes"],
  ["<b>RAID 5</b>", "Block-level striping, parity <b>distributed</b> over all disks", "<b>3</b>", "<b>(n − 1)C</b>", "<b>1</b>", "Most common; small writes cost 4 I/Os"],
  ["<b>RAID 6</b>", "Like RAID 5 with <b>two</b> parity blocks (P + Q)", "<b>4</b>", "<b>(n − 2)C</b>", "<b>Any 2</b>", "Large arrays where rebuild takes long"],
  ["<b>RAID 10</b> (1+0)", "Mirror pairs, then stripe across the pairs", "4", "nC / 2", "1 for sure; up to n/2 if each is in a different pair", "Fast and safe; best for heavy-write databases; costly"])
+ example("6 disks of 2 TB each (raw 12 TB).<br>"
          "RAID 0: <b>12 TB</b>, survives 0 failures.<br>"
          "RAID 1 (3 mirrored pairs) or RAID 10: <b>6 TB</b>; survives 1 failure for sure, up to 3 if each failed disk is in a different pair.<br>"
          "RAID 5: (6 − 1) × 2 = <b>10 TB</b>, survives any 1.<br>"
          "RAID 6: (6 − 2) × 2 = <b>8 TB</b>, survives any 2.<br>"
          "Storage efficiency of RAID 5 = (n − 1)/n = 5/6 ≈ 83%; RAID 6 = 4/6 ≈ 67%; RAID 1 = 50%.", "Worked example: capacity")
+ ul("<b>RAID 1+0 vs 0+1</b>: 1+0 mirrors first and then stripes; 0+1 stripes first and then mirrors the whole stripe. 1+0 survives more failure combinations and rebuilds only one disk, so it is preferred.",
     "<b>Hot spare</b>: an idle disk that the controller uses at once to rebuild a failed disk. <b>Hot swapping</b>: replacing a disk without switching the system off.",
     "Hardware RAID uses a controller card (often with battery-backed cache); software RAID is done by the operating system.")
+ trap("RAID 0 has <b>no</b> redundancy (the '0'). RAID 4 has a <b>dedicated</b> parity disk; RAID 5 has <b>distributed</b> parity. RAID 6 survives <b>any two</b> failures; RAID 10 survives two only if they are in <b>different</b> mirror pairs. RAID is <b>not a backup</b>: a wrongly deleted row is deleted on every mirror too.")
)),

S("d-fileorg", "Records, Blocking and File Organisations (Heap, Sorted, Hashed)", (
plain("A table is stored as a <b>file</b>: a sequence of <b>records</b> (rows) packed into blocks. How records are laid out inside a block, and in what order blocks are filled, decides how fast we can scan, search, insert and delete.")
+ h("Fixed-length and variable-length records")
+ ul("<b>Fixed-length</b> record (all fields fixed size, e.g. CHAR, INT): record i starts at byte i × R, so it is easy to find. After a delete, either move the last record into the hole or keep a <b>free list</b> (a linked list of empty slots).",
     "<b>Variable-length</b> records arise from VARCHAR fields, optional (NULL) fields, repeating fields, or several record types in one file.",
     "Common layout of a variable-length record: a fixed part with an <b>(offset, length)</b> pair for each variable field and a <b>null bitmap</b> (one bit per field that says 'this field is NULL'), followed by the actual variable data.",
     "Very large values (BLOB, CLOB: images, long text) are stored in separate blocks, and the record keeps only a pointer to them.")
+ h("Slotted-page structure")
+ plain("Each block has a <b>header</b> at the start: the number of records, the end of free space, and an array of <b>slots</b>, one (location, size) entry per record. Records are packed from the <b>end</b> of the block; free space stays in the middle. If a record moves inside the block (to close a gap after a delete), only its slot entry changes. Outside pointers point to (block number, slot number), called the <b>record id (RID)</b>, so they stay valid.",
      analogy="A hotel register: a guest may move to another room, but the register line number stays the same, so anyone who knows the line number can still find the guest.")
+ h("Blocking: unspanned and spanned")
+ ul("<b>Blocking factor bfr = ⌊B / R⌋</b> records per block (B = block size, R = record size). Use the <b>floor</b>: a part of a record does not count.",
     "<b>Number of blocks b = ⌈r / bfr⌉</b> for r records. Use the <b>ceiling</b>: a half-filled block is still a block.",
     "<b>Unspanned</b>: a record must lie fully inside one block. The leftover B − bfr × R bytes in each block are wasted. Simple and fast to read one record.",
     "<b>Spanned</b>: a record may start in one block and continue in the next (a pointer at the end of the block links them). No space is wasted. <b>Required</b> when a record is larger than a block.",
     "For spanned blocking, b ≈ ⌈r × R / B⌉ if you ignore the pointer bytes.")
+ example("B = 1,024 bytes, R = 300 bytes, r = 10,000 records.<br>"
          "<b>Unspanned</b>: bfr = ⌊1024 / 300⌋ = 3; wasted per block = 1024 − 900 = 124 bytes; b = ⌈10000 / 3⌉ = <b>3,334 blocks</b>.<br>"
          "<b>Spanned</b>: b = ⌈10000 × 300 / 1024⌉ = ⌈2929.7⌉ = <b>2,930 blocks</b>, saving 404 blocks, but some records now need 2 block reads.<br>"
          "If R were 1,500 bytes (larger than B), bfr = 0 and unspanned storage is impossible; it must be spanned.", "Worked example: blocking")
+ h("File organisations")
+ table(["Organisation", "How records are placed", "Good for", "Bad for"],
  ["<b>Heap</b> (unordered, pile)", "Wherever there is space, usually at the end", "Fast inserts, bulk loading, full scans", "Searching (linear search)"],
  ["<b>Sequential</b> (sorted)", "Sorted on an ordering field", "Binary search, range queries, reading in order", "Inserts and deletes (order must be kept; uses an overflow area and periodic reorganisation)"],
  ["<b>Hashed</b>", "A hash function of a field decides the bucket", "Equality search (about 1 block)", "Range queries, reading in order"],
  ["Clustered (multi-table)", "Related rows of different tables stored in the same block", "Frequent joins of those tables", "Scanning one table alone"],
  ["B+ tree file", "Records kept in the leaves of a B+ tree", "Both equality and range", "Some space overhead"])
+ h("Cost of operations (b data blocks, counting block accesses)")
+ table(["Operation", "Heap file", "Sorted file (on the search key)", "Hashed file (on the search key)"],
  ["Full scan", "b", "b", "about 1.25 b (buckets are kept about 80% full)"],
  ["Equality search on a key", "<b>b / 2</b> on average; b if absent", "<b>⌈log<sub>2</sub> b⌉</b> (binary search)", "<b>about 1</b> (plus any overflow chain)"],
  ["Range search", "b (must check every block)", "⌈log<sub>2</sub> b⌉ + matching blocks", "b (hashing keeps no order)"],
  ["Insert", "<b>2</b> (read the last block, write it back)", "search + about b (shift half the file: read and write b/2 blocks)", "2 (read the bucket, write it)"],
  ["Delete", "search + 1 write", "search + about b (shift to close the gap)", "search + 1 write"])
+ note("These are the usual textbook estimates (Ramakrishnan's cost model). Books differ in small constants; use the model the question states.")
+ example("A file has b = 3,000 blocks.<br>"
          "Find one employee by unique id: heap ≈ 3000 / 2 = <b>1,500</b> blocks; sorted file = ⌈log<sub>2</sub> 3000⌉ = <b>12</b>; hashed ≈ <b>1–2</b>.<br>"
          "Find all employees with salary between two values, matching rows in 50 blocks: heap = <b>3,000</b>; sorted on salary ≈ 12 + 50 = <b>62</b>; hashed on salary = <b>3,000</b> (no order).", "Worked example: choosing an organisation")
+ trap("Average linear search b/2 holds only for a <b>key</b> value that <b>exists</b>. For a non-key field (several matches) or a missing value you must read all <b>b</b> blocks. Binary search counts <b>blocks</b>: ⌈log<sub>2</sub> b⌉, not ⌈log<sub>2</sub> r⌉. Use ⌊ ⌋ for records per block and ⌈ ⌉ for number of blocks.")
)),

# ---------------------------------------------------------------- indexing
S("d-index", "Indexing: Types and Block-Access Numericals", (
plain("An <b>index</b> is a small sorted file of (key, pointer) entries that leads you to the right block, so you do not scan the whole table. It is small because each entry holds only the key and a pointer, not the whole record, so many entries fit in one block.",
      analogy="The index at the back of a textbook: look up 'deadlock', jump straight to page 214 instead of reading the whole book.")
+ h("Types of single-level ordered index")
+ table(["Index", "Built on", "Number of entries", "Dense or sparse (Elmasri)", "How many per file"],
  ["<b>Primary</b>", "The <b>ordering key</b> field (file sorted on a unique field)", "One per data <b>block</b> (the first record of the block, called the block anchor)", "<b>Sparse</b>", "At most one"],
  ["<b>Clustering</b>", "The ordering <b>non-key</b> field (file sorted, values repeat)", "One per <b>distinct value</b> (points to the first block with that value)", "Sparse", "At most one"],
  ["<b>Secondary</b> on a key", "A <b>non-ordering</b> unique field", "One per <b>record</b>", "<b>Dense</b>", "<b>Many</b>"],
  ["Secondary on a non-key", "A non-ordering field with repeats", "One per record, or one per distinct value with a list of pointers", "Dense or sparse", "Many"])
+ ul("A file can have <b>only one</b> primary <i>or</i> clustering index, because it can be physically sorted in only one way. It can have many secondary indexes.",
     "Korth calls an index whose order matches the file's order a <b>clustering (primary) index</b>, and any other a <b>non-clustering (secondary) index</b>.",
     "<b>Clustered index</b> (SQL Server / MySQL InnoDB term): the table rows themselves are stored in index order. Non-clustered: a separate structure that points to the rows.",
     "<b>Sparse search</b>: find the largest index entry ≤ the search key, go to that block, then scan forward. This works only because the file is <b>sorted</b> on that key.",
     "Every index speeds up reads but <b>slows down inserts, deletes and updates</b>, because each index must also be changed. That is why we do not index every column.",
     "Other kinds: <b>composite</b> (several columns; usable only if the query uses the leading column), <b>covering</b> (the index holds every column the query needs, so the table is not read), <b>bitmap</b> (section [[d-mlindex]]), full-text, spatial (R-tree), <b>hash index</b> (section [[d-hash]]).")
+ h("Dense vs sparse")
+ table(["", "Dense index", "Sparse index"],
  ["Entries", "One for every search-key value (every record, for a key)", "Only for some values (one per block)"],
  ["Size", "Larger", "Much smaller"],
  ["File must be sorted on the key?", "No", "<b>Yes</b>"],
  ["Can answer 'does this value exist?' from the index alone?", "Yes", "No, must read the data block"],
  ["Insert / delete upkeep", "More work", "Less work (changes only when a block's first record changes)"],
  ["Secondary index can be", "Dense (normal case)", "Not on its own; needs a sorted file"])
+ trap("Two definitions of 'dense' exist. <b>Korth</b>: dense = an entry for every <b>search-key value</b>, so a clustering index with one entry per distinct value is <i>dense</i>. <b>Elmasri</b>: dense = an entry for every <b>record</b>, so the same clustering index is <i>sparse</i> (non-dense). In exams the primary index is always sparse and a secondary index on a key is always dense; for the clustering index, follow your book or the options given.", "Exam trap: dense vs sparse")
+ h("Block pointer vs record pointer")
+ ul("<b>Block pointer</b> (P): the address of a block on disk. Primary and clustering indexes need only block pointers, because they lead to a block and you scan inside it.",
     "<b>Record pointer</b> (P<sub>r</sub>): block address + position (offset or slot) inside the block. A dense secondary index usually stores record pointers. It is the same size or larger than a block pointer.",
     "B+ tree internal nodes hold <b>block (tree) pointers</b> to child nodes; leaves hold <b>record pointers</b> (section [[d-btree]]).")
+ h("Secondary index on a non-key field: three options")
+ ol("One index entry per record (duplicate key values repeated): dense, simple, large.",
     "One entry per distinct value with a variable-length list of pointers: awkward to store.",
     "<b>Most common</b>: one entry per distinct value pointing to a <b>block of record pointers</b> (an extra level of indirection). Cost = index search + <b>1</b> (the pointer block) + one block per matching record.")
+ h("Worked numerical 1 (the classic textbook example)")
+ p("r = 30,000 records, record size R = 100 bytes, block size B = 1,024 bytes, key field V = 9 bytes, block pointer P = 6 bytes.")
+ table(["Step", "Calculation", "Result"],
  ["Records per block", "bfr = ⌊1024 / 100⌋", "10"],
  ["Data blocks", "b = ⌈30000 / 10⌉", "3,000"],
  ["Linear search (key field, average)", "b / 2", "1,500 block accesses"],
  ["Binary search on sorted file", "⌈log<sub>2</sub> 3000⌉", "12 block accesses"],
  ["Index entry size", "V + P = 9 + 6", "15 bytes"],
  ["Index entries per block (fan-out)", "⌊1024 / 15⌋", "68"],
  ["<b>Primary (sparse) index</b>: entries = data blocks = 3,000", "⌈3000 / 68⌉", "45 index blocks"],
  ["Search with primary index", "⌈log<sub>2</sub> 45⌉ + 1", "6 + 1 = <b>7</b> block accesses"],
  ["<b>Secondary (dense) index</b>: entries = records = 30,000", "⌈30000 / 68⌉", "442 index blocks"],
  ["Search with secondary index", "⌈log<sub>2</sub> 442⌉ + 1", "9 + 1 = <b>10</b> block accesses"])
+ example("r = 300,000 records, R = 100 bytes, B = 4,096 bytes. The file is sorted on a non-key field Zip (V = 5 bytes) with 1,000 distinct values spread evenly (300 records each). P = 6 bytes.<br>"
          "bfr = ⌊4096 / 100⌋ = 40; b = ⌈300000 / 40⌉ = 7,500 data blocks.<br>"
          "Clustering index: 1,000 entries (one per distinct value) of 5 + 6 = 11 bytes; fan-out = ⌊4096 / 11⌋ = 372; index blocks = ⌈1000 / 372⌉ = <b>3</b>.<br>"
          "Binary search on the index = ⌈log<sub>2</sub> 3⌉ = 2 blocks. The 300 matching records fill ⌈300 / 40⌉ = 8 consecutive blocks (9 if they start mid-block).<br>"
          "Total ≈ 2 + 8 = <b>10</b> block accesses, compared with ⌈log<sub>2</sub> 7500⌉ = 13 for binary search on the file alone (plus the same 8 blocks).", "Worked numerical 2: clustering index")
+ example("r = 1,000,000 records, R = 200 bytes, B = 4,096 bytes, key V = 12 bytes, pointer P = 8 bytes; file sorted on the key.<br>"
          "bfr = ⌊4096 / 200⌋ = 20; b = 1,000,000 / 20 = 50,000 blocks. Binary search on the file: ⌈log<sub>2</sub> 50000⌉ = <b>16</b>.<br>"
          "Entry = 20 bytes; fan-out = ⌊4096 / 20⌋ = 204.<br>"
          "<b>Dense</b> index: ⌈1000000 / 204⌉ = 4,902 blocks; search = ⌈log<sub>2</sub> 4902⌉ + 1 = 13 + 1 = <b>14</b>.<br>"
          "<b>Sparse</b> index: ⌈50000 / 204⌉ = 246 blocks; search = ⌈log<sub>2</sub> 246⌉ + 1 = 8 + 1 = <b>9</b>.<br>"
          "The sparse index is 20 times smaller and faster, but only possible because the file is sorted.", "Worked numerical 3: dense vs sparse")
+ trap("A <b>primary</b> index has one entry per data <b>block</b>; a <b>secondary</b> index on a key has one entry per <b>record</b>; a <b>clustering</b> index has one entry per <b>distinct value</b>. Always add <b>+1</b> for reading the data block itself (and +1 more for the pointer block in the indirection method). Use ⌊ ⌋ for entries per block and ⌈ ⌉ for number of blocks.")
)),

S("d-mlindex", "Multilevel Indexes, Fan-out and Bitmap Indexes", (
plain("A single-level index is itself a sorted file, so we can build a <b>sparse index on the index</b>, then an index on that, and so on, until the top level fits in <b>one block</b>. Binary search divides the search space by 2 at each step; a multilevel index divides it by the <b>fan-out</b> (often 100 or more) at each level, so it needs far fewer block reads.",
      analogy="Finding a house: country → state → city → street → house number. Each level cuts the search down to a small part.")
+ h("Formulas")
+ ul("<b>Fan-out fo</b> = index entries per block = ⌊B / (V + P)⌋.",
     "First level has r<sub>1</sub> entries (blocks for a primary index, records for a dense secondary index). Level 2 has ⌈r<sub>1</sub> / fo⌉ entries, level 3 has ⌈r<sub>2</sub> / fo⌉, … until one block.",
     "<b>Number of levels t = ⌈log<sub>fo</sub>(r<sub>1</sub>)⌉.</b> Search cost = <b>t + 1</b> block accesses (one per level, plus the data block).",
     "A t-level index with fan-out fo can address at most fo<sup>t</sup> first-level entries.")
+ example("Secondary dense index of numerical 1 in section [[d-index]]: 30,000 entries, fo = 68.<br>"
          "Level 1 = ⌈30000 / 68⌉ = 442 blocks; level 2 = ⌈442 / 68⌉ = 7 blocks; level 3 = ⌈7 / 68⌉ = 1 block. So t = <b>3</b> (check: log<sub>68</sub> 30000 ≈ 2.44 → 3).<br>"
          "Search = 3 + 1 = <b>4</b> block accesses, compared with 10 for binary search on the single-level index.", "Worked example 1")
+ example("Primary sparse index on the same file: 3,000 entries, fo = 68.<br>"
          "Level 1 = 45 blocks; level 2 = ⌈45 / 68⌉ = 1 block. t = 2, search = <b>3</b> block accesses (compared with 7 single-level).", "Worked example 2")
+ example("The 1,000,000-record file of section [[d-index]] (fo = 204).<br>"
          "Dense: 4,902 → 25 → 1, so 3 levels, search = <b>4</b>.<br>"
          "Sparse: 246 → 2 → 1, so also 3 levels, search = <b>4</b>.<br>"
          "Lesson: once the index is multilevel, dense and sparse can need the <b>same</b> number of levels, even though their sizes differ a lot.", "Worked example 3: an edge case")
+ example("How many records can a 3-level dense index with fan-out 68 handle? 68<sup>3</sup> = <b>314,432</b>. A 4th level is needed only beyond that.", "Worked example 4: reverse question")
+ table(["Method (classic file of 30,000 records)", "Block accesses"],
  ["Linear search, average", "1,500"],
  ["Binary search on sorted data file", "12"],
  ["Single-level secondary (dense) index", "10"],
  ["Single-level primary (sparse) index", "7"],
  ["Multilevel secondary index", "4"],
  ["Multilevel primary index", "3"])
+ ul("A <b>static</b> multilevel index (for example IBM's <b>ISAM</b>) works well for reads, but inserts and deletes cause overflow chains and the index slowly degrades. <b>Dynamic multilevel indexes</b>, the B tree and B+ tree, fix this by splitting and merging nodes automatically (section [[d-btree]]).")
+ h("Bitmap indexes")
+ plain("A <b>bitmap index</b> keeps, for each distinct value of a column, a string of bits with <b>one bit per row</b>: bit i is 1 if row i has that value. Conditions are answered by fast bitwise AND, OR and NOT on these strings.")
+ table(["Row", "1", "2", "3", "4", "5", "6", "7", "8"],
  ["Gender", "M", "F", "F", "M", "F", "M", "F", "M"],
  ["Grade", "A", "B", "A", "C", "A", "B", "A", "C"])
+ example("Bitmap for Gender = F: <code>01101010</code>. Bitmap for Grade = A: <code>10101010</code>.<br>"
          "Query <i>Gender = 'F' AND Grade = 'A'</i>: 01101010 AND 10101010 = <code>00101010</code>, so rows <b>3, 5 and 7</b>.<br>"
          "COUNT(*) for this query = number of 1s = <b>3</b>, found without reading any table block.<br>"
          "Size: 1,000,000 rows and 3 distinct values need 3 × 10<sup>6</sup> bits = 375,000 bytes ≈ <b>366 KB</b>.", "Worked example: bitmap index")
+ ul("Best for <b>low-cardinality</b> columns (few distinct values: gender, state, grade) and <b>read-mostly</b> data, as in data warehouses (section [[d-dw]]).",
     "Bad for columns with many distinct values (too many bitmaps, unless compressed) and for tables with frequent updates (changing one row touches several bitmaps and locks large parts of them).",
     "Long runs of 0s are compressed (run-length encoding), so even moderate cardinality can be handled.",
     "NOT needs care with NULLs: NOT(Gender = F) also picks rows whose gender is NULL unless a NULL bitmap is used.")
+ trap("Bitmap index = <b>one bitmap per distinct value</b>, each with <b>one bit per row</b>. Its size is rows × distinct values bits. It suits <b>low</b> cardinality, the opposite of a unique key. Number of levels of a multilevel index uses log base <b>fan-out</b>, not base 2.")
)),

S("d-btree", "B Trees and B+ Trees: Structure, Order and Height Numericals", (
plain("A <b>B tree</b> is a balanced multi-way search tree: every node holds many keys, and every leaf is at the <b>same depth</b>. One node = one disk block, so the tree is very short (3–4 levels for millions of rows) and a search needs only a few block reads. It is a <b>dynamic</b> multilevel index: it stays balanced by itself as rows are inserted and deleted. Almost every DBMS uses the <b>B+ tree</b> variant for its indexes.",
      analogy="A well-run library catalogue: no matter which book you look for, you go through the same number of drawers.")
+ BPLUS_SVG
+ h("B tree vs B+ tree")
+ table(["", "B tree", "B+ tree"],
  ["Record (data) pointers", "In <b>every</b> node, internal and leaf", "<b>Only in leaves</b>"],
  ["Keys repeated?", "Each key appears once", "Internal keys are <b>copies</b> of leaf keys (signposts)"],
  ["Leaves linked?", "No", "<b>Yes</b>, a linked list in key order"],
  ["Range queries", "Slow (in-order tree walk)", "<b>Fast</b>: find the start, then follow leaf links"],
  ["Fan-out of internal nodes", "Lower (they also store record pointers)", "<b>Higher</b>, so the tree is <b>shorter</b>"],
  ["Search may end", "At any level (sometimes faster for one key)", "Always at a leaf (every search costs the same)"],
  ["Deletion", "Harder (key may be in an internal node)", "Easier (always from a leaf)"],
  ["Used for", "Rarely for DB indexes today", "Almost all DBMS indexes; also file systems such as NTFS and XFS"])
+ h("What 'order' means: books differ")
+ table(["Book / convention", "Order means", "Node holds"],
  ["Knuth, Elmasri–Navathe (this page)", "p = <b>maximum number of children (pointers)</b>", "⌈p/2⌉ to p children, so ⌈p/2⌉ − 1 to p − 1 keys"],
  ["Korth (Silberschatz)", "n = maximum number of pointers", "Internal: ⌈n/2⌉ to n pointers; leaf: ⌈(n − 1)/2⌉ to n − 1 keys"],
  ["Ramakrishnan", "d = <b>minimum</b> occupancy", "d to 2d keys (root may have fewer)"],
  ["Cormen (CLRS)", "t = minimum degree", "t − 1 to 2t − 1 keys, t to 2t children"])
+ trap("Before solving, check what 'order' means in the question: <b>maximum children</b>, <b>maximum keys</b> or <b>minimum keys</b>. A B tree of order 5 (max children) holds at most 4 keys per node; a B tree with 'minimum degree 5' holds up to 9.", "Exam trap: order definitions")
+ h("Rules for a B tree of order p")
+ ul("Each node has at most <b>p</b> children and <b>p − 1</b> keys.",
     "Every node except the root has at least <b>⌈p/2⌉</b> children, so at least <b>⌈p/2⌉ − 1</b> keys. This 'at least half full' rule keeps the tree short and space use above 50%.",
     "The root has at least <b>2</b> children (unless it is a leaf) and at least 1 key.",
     "All leaves are on the same level. Keys inside a node are sorted; a node with k keys has k + 1 children.",
     "Insertion and deletion are traced step by step in section [[d-bplusops]].")
+ h("Rules for a B+ tree (Elmasri convention)")
+ ul("Internal node: at most p tree pointers and p − 1 keys; at least ⌈p/2⌉ pointers (except the root, which needs at least 2).",
     "Leaf node: at most p<sub>leaf</sub> (key, record pointer) pairs plus one next-leaf pointer; at least ⌈p<sub>leaf</sub>/2⌉ pairs.",
     "Every key that appears in an internal node also appears in some leaf.")
+ h("Maximum and minimum with L levels (B tree of order p, root at level 1)")
+ table(["Quantity", "Formula", "p = 5, L = 3"],
  ["Maximum nodes (all full)", "1 + p + p<sup>2</sup> + … + p<sup>L−1</sup> = (p<sup>L</sup> − 1)/(p − 1)", "1 + 5 + 25 = <b>31</b>"],
  ["Maximum keys", "(p − 1) × max nodes = <b>p<sup>L</sup> − 1</b>", "125 − 1 = <b>124</b>"],
  ["Minimum nodes (root 1 key, others half full)", "1 + 2 + 2⌈p/2⌉ + … + 2⌈p/2⌉<sup>L−2</sup>", "1 + 2 + 6 = <b>9</b>"],
  ["Minimum keys", "<b>2⌈p/2⌉<sup>L−1</sup> − 1</b>", "2 × 3<sup>2</sup> − 1 = <b>17</b>"])
+ ul("Height bounds for n keys: <b>⌈log<sub>p</sub>(n + 1)⌉ ≤ L ≤ 1 + ⌊log<sub>⌈p/2⌉</sub>((n + 1)/2)⌋</b>. The lower bound is when nodes are full, the upper when they are half full.")
+ example("n = 1,000,000 keys, B tree of order p = 100, so ⌈p/2⌉ = 50.<br>"
          "Minimum height: 3 full levels hold at most 100<sup>3</sup> − 1 = 999,999 keys, one short of a million, so at least <b>4</b> levels are needed.<br>"
          "Maximum height: 1 + ⌊log<sub>50</sub>(500,000.5)⌋ = 1 + ⌊3.35⌋ = <b>4</b>. (Check: 5 half-full levels would already need 2 × 50<sup>4</sup> − 1 = 12,499,999 keys.)<br>"
          "So the height is <b>exactly 4</b>.", "Worked example: height of a B tree")
+ h("Finding the order from the block size (most asked numerical)")
+ p("Block B = 512 bytes, search key V = 9 bytes, block (tree) pointer P = 6 bytes, record pointer P<sub>r</sub> = 7 bytes.")
+ table(["Node", "Must fit in one block", "Solve", "Order"],
  ["<b>B+ tree internal</b>", "p·P + (p − 1)·V ≤ B", "6p + 9(p − 1) ≤ 512 → 15p ≤ 521 → p ≤ 34.7", "<b>p = 34</b>"],
  ["<b>B+ tree leaf</b>", "p<sub>leaf</sub>·(V + P<sub>r</sub>) + P ≤ B (one P for the next-leaf link)", "16p<sub>leaf</sub> + 6 ≤ 512 → p<sub>leaf</sub> ≤ 31.6", "<b>p<sub>leaf</sub> = 31</b>"],
  ["<b>B tree</b> node", "p·P + (p − 1)·(V + P<sub>r</sub>) ≤ B", "6p + 16(p − 1) ≤ 512 → 22p ≤ 528", "<b>p = 24</b>"])
+ example("B = 1,024 bytes, V = 10 bytes, block pointer P = 8 bytes, record pointer P<sub>r</sub> = 12 bytes.<br>"
          "B+ internal: 8p + 10(p − 1) ≤ 1024 → 18p ≤ 1034 → p ≤ 57.4 → <b>p = 57</b>.<br>"
          "B+ leaf: 22p<sub>leaf</sub> + 8 ≤ 1024 → p<sub>leaf</sub> ≤ 46.2 → <b>46</b>.<br>"
          "B tree: 8p + 22(p − 1) ≤ 1024 → 30p ≤ 1046 → p ≤ 34.9 → <b>p = 34</b>.<br>"
          "The B+ tree's internal fan-out (57) is much higher than the B tree's (34), which is why B+ trees are shorter.", "Worked example: order (second set of values)")
+ h("Capacity and height of a B+ tree")
+ ul("Maximum records with L levels (L − 1 internal levels + 1 leaf level) = <b>p<sup>L−1</sup> × p<sub>leaf</sub></b>.",
     "Minimum records (L ≥ 2) = 2 × ⌈p/2⌉<sup>L−2</sup> × ⌈p<sub>leaf</sub>/2⌉ (root has 2 children, other internal nodes half full, leaves half full).",
     "Search cost = L block reads to reach the leaf + 1 to read the data block.")
+ example("p = 34, p<sub>leaf</sub> = 31, L = 3.<br>"
          "Maximum: the root points to 34 internal nodes, each points to 34 leaves (1,156 leaves), each leaf holds 31 keys: 34 × 34 × 31 = <b>35,836</b> records.<br>"
          "Minimum: 2 × ⌈34/2⌉ × ⌈31/2⌉ = 2 × 17 × 16 = <b>544</b> records.", "Worked example: capacity")
+ example("1,000,000 records, p = 34, p<sub>leaf</sub> = 31, nodes full.<br>"
          "Leaves = ⌈1000000 / 31⌉ = 32,259; next level = ⌈32259 / 34⌉ = 949; next = ⌈949 / 34⌉ = 28; next = 1 (root).<br>"
          "So <b>4 levels</b> (root, two internal levels, leaves); a search costs 4 + 1 = <b>5</b> block accesses.", "Worked example: levels for a given number of records")
+ example("In practice nodes are about 69% full. With p = 34 that is about 23 pointers per internal node and 21 keys per leaf (Elmasri's example).<br>"
          "Root: 1 node, 23 pointers → level 2: 23 nodes, 529 pointers → level 3: 529 nodes, 12,167 pointers → leaves: 12,167 nodes × 21 = <b>255,507</b> records in 4 levels.", "Worked example: typical (not full) B+ tree")
+ trap("In a B+ tree only <b>leaves</b> have record pointers, and the leaf formula has an extra <b>+P</b> for the next-leaf pointer. Order p means p <b>pointers</b> but only <b>p − 1 keys</b>. Always round the order <b>down</b> (floor), but round the number of nodes or levels <b>up</b> (ceiling). Minimum-key formulas use ⌈p/2⌉, and the root is the exception (it may have just 1 key).")
)),

S("d-bplusops", "B Tree and B+ Tree Insertion, Deletion and Bulk Loading", (
plain("Insertion keeps the tree balanced by <b>splitting</b> a node that becomes too full; deletion keeps it balanced by <b>borrowing</b> from a neighbour or <b>merging</b> with it when a node becomes too empty. The tree only grows or shrinks <b>at the root</b>, so all leaves always stay at the same depth.",
      analogy="A row of shelves: when a shelf overflows, you add a new shelf and move half the books; when a shelf is almost empty, you borrow books from the next shelf or join the two shelves.")
+ h("B+ tree insertion: the rules")
+ ol("Search down to the correct <b>leaf</b> and insert the key there in sorted position.",
     "If the leaf now has too many keys, <b>split</b> it into two leaves. The left keeps the first half (here, ⌈(keys)/2⌉), the right gets the rest.",
     "<b>Copy</b> the first key of the new right leaf up into the parent (it stays in the leaf too, because leaves must hold every key).",
     "If the parent internal node overflows, split it too, but now the middle key is <b>moved</b> up (it does not stay in either half).",
     "If the root splits, create a new root with one key: the tree becomes <b>one level taller</b>.")
+ p("<b>Traced example.</b> Order p = 4: every node holds at most <b>3 keys</b>. Splitting 4 keys: left gets 2, right gets 2. Insert 8, 5, 1, 7, 3, 12, 9, 6, 10, 15. Notation: <code>root / next level / leaves</code>.")
+ table(["Insert", "What happens", "Tree after"],
  ["8, 5, 1", "All fit in one leaf (which is also the root)", "<code>[1 5 8]</code>"],
  ["7", "Leaf becomes 1 5 7 8 (4 keys) → split into [1 5] and [7 8]; <b>copy</b> 7 up to a new root", "<code>[7] / [1 5] [7 8]</code>"],
  ["3", "Goes left of 7 → leaf [1 3 5]", "<code>[7] / [1 3 5] [7 8]</code>"],
  ["12", "Right leaf → [7 8 12]", "<code>[7] / [1 3 5] [7 8 12]</code>"],
  ["9", "Right leaf becomes 7 8 9 12 → split [7 8] [9 12]; copy 9 up", "<code>[7 9] / [1 3 5] [7 8] [9 12]</code>"],
  ["6", "Left leaf becomes 1 3 5 6 → split [1 3] [5 6]; copy 5 up", "<code>[5 7 9] / [1 3] [5 6] [7 8] [9 12]</code>"],
  ["10", "Last leaf → [9 10 12]", "<code>[5 7 9] / [1 3] [5 6] [7 8] [9 10 12]</code>"],
  ["15", "Last leaf becomes 9 10 12 15 → split [9 10] [12 15], copy 12 up. Root becomes 5 7 9 12 (4 keys) → internal split: left [5 7], <b>move</b> 9 up, right [12]. New root.", "<code>[9] / [5 7] [12] / [1 3] [5 6] [7 8] [9 10] [12 15]</code>"])
+ note("Books differ on whether the left or the right half gets the extra key when the number is odd. GATE-style questions usually state the rule; if not, use the one in your book consistently.")
+ h("B tree insertion (keys are moved up, not copied)")
+ example("B tree of order 3 (at most 2 keys per node). Insert 10, 20, 30, 40, 50, 60, 70.<br>"
          "30: node 10 20 30 overflows → middle 20 goes up: <code>[20] / [10] [30]</code> (split 1).<br>"
          "40: <code>[20] / [10] [30 40]</code>. 50: [30 40 50] overflows → 40 up: <code>[20 40] / [10] [30] [50]</code> (split 2).<br>"
          "60: <code>[20 40] / [10] [30] [50 60]</code>. 70: [50 60 70] → 60 up (split 3); root becomes 20 40 60 → 40 up (split 4), new root.<br>"
          "Final: <code>[40] / [20] [60] / [10] [30] [50] [70]</code>: 3 levels, <b>4 splits</b>, and every node holds just 1 key.<br>"
          "Lesson: inserting keys in <b>sorted order</b> one by one leaves nodes only half full. Bulk loading (below) avoids this.", "Worked example: B tree insertion")
+ h("Deletion: the rules")
+ ol("Find the leaf and remove the key. If the leaf still has at least the minimum number of keys, stop.",
     "<b>Underflow</b> (too few keys): if an adjacent <b>sibling</b> (same parent) has more than the minimum, <b>borrow</b> (redistribute) one key from it and update the separating key in the parent.",
     "Otherwise <b>merge</b> the leaf with a sibling and delete the separating key (and one pointer) from the parent.",
     "If the parent now underflows, repeat at the parent level: borrow (the key rotates through the grandparent) or merge (the separating key comes down from the grandparent).",
     "If the root is left with no keys and one child, remove it: the tree becomes <b>one level shorter</b>.",
     "<b>B tree only</b>: to delete a key from an internal node, replace it with its in-order predecessor (largest key in the left subtree) or successor, then delete that key from its leaf.")
+ p("<b>Traced example</b> on the final tree above (at most 3 keys; minimum 2 keys in a non-root leaf, minimum 1 key in a non-root internal node).")
+ table(["Delete", "What happens", "Tree after"],
  ["8", "Leaf [7 8] → [7] underflows. Its only sibling [5 6] has the minimum 2, cannot lend → <b>merge</b> into [5 6 7]; remove separator 7 from parent [5 7] → [5] (still has 1 key, fine)", "<code>[9] / [5] [12] / [1 3] [5 6 7] [9 10] [12 15]</code>"],
  ["3", "Leaf [1 3] → [1] underflows. Right sibling [5 6 7] has 3 keys → <b>borrow</b> 5: leaves [1 5] and [6 7]; parent separator becomes 6", "<code>[9] / [6] [12] / [1 5] [6 7] [9 10] [12 15]</code>"],
  ["10", "Leaf [9 10] → [9] underflows; sibling [12 15] has only 2 → <b>merge</b> [9 12 15]; parent [12] loses its key and underflows. Its sibling [6] has only 1 key → merge the two internal nodes, pulling 9 down from the root: [6 9]. Root is now empty → removed; <b>height shrinks</b>", "<code>[6 9] / [1 5] [6 7] [9 12 15]</code>"])
+ trap("In a B+ tree, after a delete a key may <b>survive in an internal node</b> as a signpost even though it is gone from the leaves. This is allowed and the tree is still correct. Leaf split: key <b>copied</b> up; internal split: key <b>moved</b> up. Borrow only from an <b>adjacent sibling under the same parent</b>.")
+ h("Bulk loading")
+ plain("To build a B+ tree on a large existing table, inserting rows one by one is slow (one root-to-leaf walk per row, random I/O) and leaves nodes half full. <b>Bulk loading</b> instead: (1) <b>sort</b> the (key, pointer) entries (section [[d-extsort]]); (2) fill leaf pages left to right up to a chosen <b>fill factor</b>, and link them; (3) build each parent level bottom-up from the first key of each child page; (4) repeat until one root is left.")
+ ul("Benefits: far fewer I/Os, leaves stored <b>sequentially</b> on disk (fast range scans), and nodes filled as planned.",
     "A fill factor below 100% (for example 80%) leaves room for future inserts without immediate splits.")
+ example("Bulk load 100,000 entries; a leaf holds 50 entries, an internal node 100 pointers; fill factor 80%.<br>"
          "Leaves: 40 entries each → ⌈100000 / 40⌉ = 2,500 leaves.<br>"
          "Internal: 80 pointers each → ⌈2500 / 80⌉ = 32 nodes → ⌈32 / 80⌉ = 1 root. Height = <b>3 levels</b>.", "Worked example: bulk loading")
+ h("Cost of B+ tree operations (height h, counting block accesses)")
+ table(["Operation", "Cost"],
  ["Equality search on a key", "h (to reach the leaf) + 1 (data block)"],
  ["Range search", "h + number of leaf blocks scanned + one block per matching record (fewer if the file is clustered on the key)"],
  ["Insert / delete", "h reads + 1 write, plus extra writes for each split or merge (at most about h of them)"])
)),

# ---------------------------------------------------------------- hashing
S("d-hash", "Hashing: Hash Functions, Collisions and Static Hashing", (
plain("<b>Hashing</b> computes the address of a record from its key: h(K) = bucket number. A <b>bucket</b> is one block (or a few blocks) that holds several records. An equality search needs only about <b>one block access</b>. Hashing is useless for range queries, because nearby keys land in unrelated buckets.",
      analogy="Lockers numbered by the last digit of your roll number. To find your locker you compute the digit; you do not walk past every locker.")
+ h("Common hash functions")
+ ul("<b>Division</b>: h(K) = K mod M. Choose M as a <b>prime</b> not close to a power of 2, so keys spread evenly.",
     "<b>Mid-square</b>: square the key and take some middle digits.",
     "<b>Folding</b>: cut the key into parts and add them (for long keys like phone numbers).",
     "<b>Multiplication</b>: take the fractional part of K × A (0 &lt; A &lt; 1) and multiply by M.",
     "A good hash function is <b>uniform</b> (each bucket gets about the same number of keys) and <b>random-looking</b> (no pattern in the keys shows up in the buckets).")
+ h("Static hashing")
+ ul("The number of buckets M is fixed when the file is created.",
     "<b>Collision</b>: two keys hash to the same address. <b>Bucket overflow</b>: the bucket is full. Overflow happens because there are too few buckets or because the keys are skewed.",
     "<b>Load factor</b> α = number of records / (number of buckets × records per bucket). Keep it around 0.7–0.8 to leave room.",
     "Problem: the file grows or shrinks, but M does not, so either overflow chains get long or space is wasted. Dynamic hashing fixes this (section [[d-dynhash]]).")
+ example("10,000 records; a bucket (one block) holds 20 records; we want buckets 80% full.<br>"
          "Number of buckets = ⌈10000 / (20 × 0.8)⌉ = <b>625</b>.", "Worked example: number of buckets")
+ h("Collision resolution")
+ table(["Method", "How", "Problem"],
  ["<b>Chaining</b> (separate chaining)", "Each bucket keeps a linked list (overflow chain) of all keys that hash there", "Long chains if the hash is poor; extra pointer space"],
  ["<b>Linear probing</b>", "Try h, h + 1, h + 2, … (mod table size)", "<b>Primary clustering</b>: long runs of filled slots grow"],
  ["<b>Quadratic probing</b>", "Try h + 1², h + 2², h + 3², …", "<b>Secondary clustering</b>: keys with the same h follow the same path"],
  ["<b>Double hashing</b>", "Try h<sub>1</sub>(K) + i × h<sub>2</sub>(K) for i = 0, 1, 2, …", "Needs a second hash; h<sub>2</sub>(K) must never be 0"])
+ example("Table size 10, h(K) = K mod 10, linear probing. Insert 23, 43, 13, 27, 33.<br>"
          "23 → slot 3. 43 → 3 taken → slot 4. 13 → 3, 4 taken → slot 5. 27 → slot 7. 33 → 3, 4, 5 taken → slot 6.<br>"
          "Final: <b>3: 23, 4: 43, 5: 13, 6: 33, 7: 27</b>. Notice the cluster 3–7 that forms.", "Worked example 1: linear probing")
+ example("Same keys, quadratic probing (h, h + 1, h + 4, h + 9, …).<br>"
          "23 → 3. 43 → 3 taken → 3 + 1 = 4. 13 → 3, 4 taken → 3 + 4 = 7. 27 → 7 taken → 7 + 1 = 8. 33 → 3, 4, 7 taken → (3 + 9) mod 10 = 2.<br>"
          "Final: <b>2: 33, 3: 23, 4: 43, 7: 13, 8: 27</b>.", "Worked example 2: quadratic probing")
+ example("Table size 11, h<sub>1</sub>(K) = K mod 11, h<sub>2</sub>(K) = 7 − (K mod 7). Insert 14, 25, 36, 47 (all have h<sub>1</sub> = 3).<br>"
          "14 → 3. 25: h<sub>2</sub> = 7 − 4 = 3 → 3 + 3 = 6. 36: h<sub>2</sub> = 7 − 1 = 6 → 3 + 6 = 9. 47: h<sub>2</sub> = 7 − 5 = 2 → 3 + 2 = 5.<br>"
          "Final: <b>3: 14, 5: 47, 6: 25, 9: 36</b>. Keys with the same home slot take different paths, so no clustering.", "Worked example 3: double hashing")
+ ul("In open addressing, a deleted slot must be marked 'deleted' (a <b>tombstone</b>), not emptied, otherwise a later search would stop early and miss keys stored beyond it.",
     "Open addressing needs load factor &lt; 1; chaining can go above 1.",
     "A <b>hash index</b> stores (key, pointer) entries in buckets; a <b>hash file organisation</b> stores the records themselves in buckets.")
+ trap("Confusing names: <b>open hashing</b> (Korth) = <b>separate chaining</b>, while <b>open addressing</b> = <b>closed hashing</b> (probing inside the table). Hashing is best for <b>equality</b> (=) searches and worst for <b>range</b> searches; B+ trees handle both.")
)),

S("d-dynhash", "Extendible and Linear Hashing: Worked Examples", (
plain("<b>Dynamic hashing</b> lets the number of buckets grow and shrink with the file, so there are no long overflow chains and no big rehash of the whole file. The two exam favourites are <b>extendible hashing</b> (uses a directory) and <b>linear hashing</b> (no directory).")
+ h("Extendible hashing")
+ ul("Use the last (or first) <b>d</b> bits of h(K), where d = <b>global depth</b>. The <b>directory</b> is an array of 2<sup>d</sup> pointers to buckets.",
     "Each bucket has a <b>local depth</b> d′ ≤ d: the number of bits all its keys really share. <b>Number of directory entries pointing to a bucket = 2<sup>d − d′</sup>.</b>",
     "<b>On overflow</b>: if d′ &lt; d, split the bucket into two with local depth d′ + 1 and fix the directory pointers; the directory does not change size. If d′ = d, first <b>double the directory</b> (d + 1, each entry copied), then split.",
     "Only the full bucket is split, never the others. The directory only ever <b>doubles</b> or <b>halves</b>.",
     "Lookup: 1 access if the directory is in memory, 2 if it is on disk.",
     "Delete: when two 'buddy' buckets (same local depth, differing only in the last used bit) fit into one, merge them; if every local depth becomes less than d, halve the directory.")
+ p("<b>Traced example.</b> h(K) = K, use the <b>last bits</b>, bucket capacity 2. Start with global depth 1 and two buckets: '0' (A) and '1' (B), both local depth 1.")
+ table(["Insert (binary)", "What happens", "State after"],
  ["4 (00100), 6 (00110)", "Last bit 0 → bucket A", "A[4, 6], B[ ]; d = 1"],
  ["9 (01001), 13 (01101)", "Last bit 1 → bucket B", "A[4, 6], B[9, 13]; d = 1"],
  ["22 (10110)", "Goes to A, which is full; d′ = 1 = d → <b>double</b> directory to d = 2 (00, 01, 10, 11). Split A on 2 bits: 4 ends in 00, 6 and 22 end in 10 → new bucket C", "00→A[4], 10→C[6, 22] (both d′ = 2); 01 and 11 → B[9, 13] (d′ = 1)"],
  ["11 (01011)", "Last two bits 11 → B, full; d′ = 1 &lt; d = 2 → split <b>without doubling</b>: 9 and 13 end in 01 stay in B, 11 goes to new D", "00→A[4], 01→B[9, 13], 10→C[6, 22], 11→D[11]; all d′ = 2"],
  ["8 (01000)", "Bits 00 → A, has room", "A[4, 8]"],
  ["26 (11010)", "Bits 10 → C, full; d′ = 2 = d → <b>double</b> to d = 3 (8 entries). Split C on 3 bits: 6 (110) and 22 (110) → new E; 26 (010) stays in C", "C[26] and E[6, 22] have d′ = 3; A, B, D still d′ = 2, each pointed to by 2<sup>3−2</sup> = 2 entries"])
+ EXT_HASH_SVG
+ ul("Edge case: if more keys than the bucket capacity have the <b>same</b> hash value, splitting can never separate them; the directory would keep doubling. Real systems use an overflow page in that case.",
     "Directory size grows as 2<sup>d</sup>: global depth 10 means 1,024 directory entries, even if many point to the same bucket.")
+ h("Linear hashing")
+ ul("No directory. Start with N buckets; use h<sub>0</sub>(K) = K mod N. Keep a pointer <b>next</b> (the next bucket to split), starting at 0, and a <b>level</b> i.",
     "At level i, use h<sub>i</sub>(K) = K mod (2<sup>i</sup>N). If the result is <b>less than next</b>, that bucket has already been split this round, so use h<sub>i+1</sub>(K) = K mod (2<sup>i+1</sup>N).",
     "When an insert causes an overflow (in the basic version), put the record in an <b>overflow page</b> of its bucket, then <b>split the bucket at next</b> (not necessarily the full one!), rehashing its keys with h<sub>i+1</sub>; add the new bucket at the end; move next forward.",
     "When next reaches 2<sup>i</sup>N, all buckets of this round have split: level becomes i + 1 and next goes back to 0.",
     "Buckets are added <b>one at a time, in round-robin order</b>, so growth is smooth.")
+ p("<b>Traced example.</b> N = 2 buckets, h<sub>0</sub> = K mod 2, h<sub>1</sub> = K mod 4, bucket capacity 2, split on every overflow.")
+ table(["Insert", "Bucket", "What happens", "Buckets after (level, next)"],
  ["8, 11, 5, 14", "8, 14 → 0; 11, 5 → 1", "All fit", "0:[8, 14] 1:[11, 5] (level 0, next 0)"],
  ["3", "3 mod 2 = 1", "Bucket 1 overflows → 3 goes to an overflow page. Split bucket <b>0</b> (next = 0) with mod 4: 8 → 0, 14 → 2. next = 1", "0:[8] 1:[11, 5 + overflow 3] 2:[14] (level 0, next 1)"],
  ["21", "21 mod 2 = 1, and 1 is not less than next = 1, so use bucket 1", "Overflows again → split bucket 1 with mod 4: 11 → 3, 5 → 1, 3 → 3, 21 → 1. next reaches 2 = N → <b>level 1, next 0</b>", "0:[8] 1:[5, 21] 2:[14] 3:[11, 3] (level 1, next 0)"],
  ["10", "10 mod 4 = 2", "Fits", "2:[14, 10]"])
+ ul("Look up 14 after inserting 3 (level 0, next 1): h<sub>0</sub>(14) = 0, which is less than next, so use h<sub>1</sub>(14) = 14 mod 4 = <b>2</b>. Correct, 14 moved to bucket 2.")
+ h("Extendible vs linear hashing")
+ table(["", "Extendible hashing", "Linear hashing"],
  ["Directory", "<b>Yes</b>: 2<sup>d</sup> pointers (d = global depth)", "<b>No</b> directory"],
  ["Bucket address", "Last (or first) d bits of h(K)", "h<sub>i</sub>(K) = K mod 2<sup>i</sup>N; use h<sub>i+1</sub> if the result &lt; next"],
  ["Which bucket splits", "The bucket that overflowed", "The bucket at <b>next</b> (round robin), not necessarily the full one"],
  ["Overflow pages", "Not needed (except identical hash values)", "Allowed temporarily"],
  ["Growth", "Directory doubles in a jump", "One bucket at a time, smooth"],
  ["Lookup", "1–2 accesses (directory + bucket)", "About 1, plus any overflow chain"])
+ trap("In extendible hashing the directory doubles only when the full bucket's local depth <b>equals</b> the global depth; otherwise only the bucket splits. Entries pointing to a bucket = 2<sup>d − d′</sup>. In linear hashing the bucket that <b>splits</b> is the one at the next pointer, which is usually <b>not</b> the bucket that overflowed.")
)),

# ---------------------------------------------------------------- query processing
S("d-query", "Query Processing: Steps, Cost Measures and Selection Algorithms", (
plain("When you send SQL, the DBMS does not just run it. It translates it, considers many equivalent ways (plans) to compute the answer, and runs the <b>cheapest</b>. Cost is counted mainly in <b>disk block transfers</b> and <b>seeks</b>, because disk time dominates.",
      analogy="Planning a trip across a city: many routes reach the same place. A good planner checks the traffic (statistics) and picks the fastest route before leaving.")
+ h("Steps")
+ ol("<b>Parsing and translation</b>: check syntax, check that tables and columns exist (using the catalog), expand views, and turn SQL into a relational-algebra expression (a <b>query tree</b>).",
     "<b>Optimisation</b>: generate equivalent expressions and, for each operator, possible algorithms; estimate their costs using statistics from the catalog; choose the cheapest <b>query-evaluation plan</b> (an algebra tree where each operator is labelled with the algorithm to use).",
     "<b>Evaluation</b>: the query-execution engine runs the chosen plan and returns the result.")
+ h("Cost measure")
+ ul("Cost = b × t<sub>T</sub> + S × t<sub>S</sub>, where b = blocks transferred, S = number of seeks, t<sub>T</sub> = time to transfer one block, t<sub>S</sub> = time for one seek (including rotational latency).",
     "CPU time and the cost of writing the final result are usually ignored. Most exam questions count only <b>block transfers</b>.")
+ example("A plan reads 400 blocks with 10 seeks; t<sub>T</sub> = 0.1 ms, t<sub>S</sub> = 4 ms.<br>"
          "Cost = 400 × 0.1 + 10 × 4 = 40 + 40 = <b>80 ms</b>. The same 400 blocks read with 400 random seeks would cost 40 + 1600 = <b>1,640 ms</b>.", "Worked example: cost measure")
+ h("Selection algorithms (σ)")
+ p("Notation: b<sub>r</sub> = blocks of relation r, h<sub>i</sub> = height of the B+ tree index, n = number of matching records, b = number of blocks holding them.")
+ table(["Algorithm", "When", "Cost (block transfers)"],
  ["A1 <b>Linear scan</b>", "Always works, any condition", "b<sub>r</sub>; b<sub>r</sub>/2 on average for equality on a key that exists"],
  ["A2 Primary B+ index, equality on key", "Index on the sort key", "<b>h<sub>i</sub> + 1</b>"],
  ["A3 Primary B+ index, equality on non-key", "File sorted on that attribute", "h<sub>i</sub> + b (matches are in consecutive blocks)"],
  ["A4 Secondary index, equality", "Key: one match; non-key: n matches", "Key: h<sub>i</sub> + 1. Non-key: <b>h<sub>i</sub> + n</b> (each match may be in a different block)"],
  ["A5 Primary index, comparison", "A ≥ v: find v, scan forward. A &lt; v: scan from the start, no index needed", "h<sub>i</sub> + b"],
  ["A6 Secondary index, comparison", "Scan index leaves, fetch each record", "h<sub>i</sub> + leaf blocks + n; can be worse than a scan"])
+ ul("<b>Conjunction</b> (θ<sub>1</sub> AND θ<sub>2</sub>): use the most selective index for one condition and test the rest in memory; or use a <b>composite</b> index; or intersect the record-pointer sets from several indexes.",
     "<b>Disjunction</b> (θ<sub>1</sub> OR θ<sub>2</sub>): union of pointer sets works only if <b>every</b> condition has an index; otherwise a linear scan is needed.",
     "<b>Negation</b> (NOT θ): usually a linear scan.")
+ example("Relation: 10,000 tuples in 500 blocks; B+ tree index of height 3.<br>"
          "Equality on the primary key with the index: 3 + 1 = <b>4</b>; linear scan average: 500 / 2 = <b>250</b>.<br>"
          "Secondary (non-clustered) index on a non-key attribute with 100 matches: 3 + 100 = <b>103</b>, better than scanning 500.<br>"
          "Same index with 1,000 matches: 3 + 1000 = <b>1,003</b>, worse than the <b>500</b>-block scan.<br>"
          "Lesson: a secondary index helps only when the condition is <b>selective</b> (few matches). This is why optimisers sometimes ignore an index.", "Worked example: choosing a selection method")
+ h("Other operations")
+ ul("<b>Duplicate elimination</b> (DISTINCT), <b>projection</b> with DISTINCT, <b>GROUP BY</b> and aggregation are done by <b>sorting</b> (section [[d-extsort]]) or <b>hashing</b>, so equal values come together.",
     "Set operations (∪, ∩, −) also sort or hash both inputs and then merge.")
+ h("Materialisation vs pipelining")
+ table(["", "Materialisation", "Pipelining"],
  ["How", "Each operator writes its full result to a temporary table on disk; the next operator reads it", "Rows are passed straight to the next operator as they are produced"],
  ["Cost", "Extra writes and reads of temporaries", "Cheaper; no temporaries"],
  ["Always possible?", "Yes", "No: <b>blocking</b> operators (sort, hash-join build, aggregation) need their whole input first"])
+ ul("<b>Demand-driven</b> (pull, lazy) pipelining: the top operator asks its child for the next row; each operator is an <b>iterator</b> with open(), next(), close(). <b>Producer-driven</b> (push, eager): operators push rows into buffers for their parents.")
+ trap("Linear scan is the only selection method that works for <b>any</b> condition. A secondary index on a non-key attribute costs about <b>one block per matching record</b>, so it can lose to a full scan. OR conditions can use indexes only if <b>all</b> parts have one.")
)),

S("d-extsort", "External Merge Sort: Passes and Cost", (
plain("<b>External sorting</b> sorts a file that is <b>bigger than main memory</b>. It is used for ORDER BY, GROUP BY, DISTINCT, sort-merge join and bulk loading of B+ trees. The standard method is <b>external merge sort</b>: make sorted pieces (runs) that fit in memory, then merge them many at a time.",
      analogy="Sorting 10,000 exam papers with a small table: sort a pile that fits on the table, put it aside, repeat; then merge the sorted piles by always taking the smallest top paper.")
+ h("The algorithm (M buffer blocks, b blocks in the file)")
+ ol("<b>Pass 0 (run creation)</b>: read M blocks at a time, sort them in memory, write them out as one sorted run. This gives <b>⌈b / M⌉ runs</b>.",
     "<b>Merge passes</b>: use M − 1 buffers for input runs and 1 for output, and merge <b>M − 1 runs at a time</b> into one longer run.",
     "Repeat merge passes until only one run is left.")
+ h("Formulas")
+ ul("Number of merge passes = <b>⌈log<sub>M−1</sub>(⌈b / M⌉)⌉</b>.",
     "Total passes = 1 + ⌈log<sub>M−1</sub>(⌈b / M⌉)⌉. Each pass reads and writes every block once, so <b>cost = 2b × (total passes)</b> block transfers.",
     "Korth's version does not count writing the final output: cost = b(2⌈log<sub>M−1</sub>(b / M)⌉ + 1).",
     "Sorting in <b>two passes</b> (one run pass + one merge pass) is possible when ⌈b / M⌉ ≤ M − 1, roughly when <b>b ≤ M(M − 1)</b>, i.e. M ≈ √b.",
     "If b ≤ M, the whole file is sorted in memory: one read (and one write).")
+ example("b = 108 blocks, M = 5 buffers (Ramakrishnan's example).<br>"
          "Pass 0: ⌈108 / 5⌉ = <b>22 runs</b> of 5 blocks (the last has 3).<br>"
          "Pass 1: merge 4 at a time → ⌈22 / 4⌉ = 6 runs. Pass 2: ⌈6 / 4⌉ = 2 runs. Pass 3: 1 run.<br>"
          "Total passes = <b>4</b>; cost = 2 × 108 × 4 = <b>864</b> block transfers (756 by Korth's formula, which skips the final write of 108).", "Worked example 1")
+ example("b = 1,000,000 blocks, M = 101 buffers.<br>"
          "Pass 0: ⌈1000000 / 101⌉ = 9,901 runs. Merge 100 at a time: 9,901 → 100 → 1, so 2 merge passes.<br>"
          "Total passes = <b>3</b>; cost = 2 × 1,000,000 × 3 = <b>6,000,000</b> block transfers.", "Worked example 2")
+ example("What is the smallest M that sorts b = 10,000 blocks in two passes? Need M(M − 1) ≥ 10,000.<br>"
          "M = 100 gives 9,900 (too small); M = 101 gives 10,100. Answer: <b>M = 101</b>.", "Worked example 3: buffers for two passes")
+ ul("<b>Two-way merge sort</b> with 3 buffers (the simplest version): pass 0 sorts each block alone (b runs), then each pass merges 2 runs. Passes = ⌈log<sub>2</sub> b⌉ + 1. For b = 8: 4 passes, cost 2 × 8 × 4 = <b>64</b>.",
     "<b>Replacement selection</b> (heap-based) produces runs about <b>2M</b> long on average, halving the number of runs.",
     "Giving each run several buffer blocks (<b>double buffering</b>) reduces seeks but lowers the merge fan-in.")
+ trap("Merge fan-in is <b>M − 1</b>, not M (one buffer is kept for output). Pass 0 creates runs of <b>M</b> blocks. Check whether the question counts the final write: '2b × passes' counts it; Korth's formula does not.")
)),

S("d-joinalg", "Join Algorithms and Their Costs", (
plain("A join is the most expensive common operation, so the choice of join algorithm matters most. Below, r is the <b>outer</b> relation and s the <b>inner</b>; n<sub>r</sub> = tuples of r, b<sub>r</sub> = blocks of r, M = buffer blocks. Costs are worst-case <b>block transfers</b>, ignoring the cost of writing the result.")
+ h("The algorithms")
+ ul("<b>Nested-loop join</b>: for each tuple of r, scan all of s. Works for <b>any</b> join condition. Cost = <b>n<sub>r</sub> × b<sub>s</sub> + b<sub>r</sub></b>.",
     "<b>Block nested-loop join</b>: for each <b>block</b> of r, scan all of s and join every pair of tuples in the two blocks. Cost = <b>b<sub>r</sub> × b<sub>s</sub> + b<sub>r</sub></b>. With M buffers (M − 2 for the outer, 1 for the inner, 1 for output): <b>⌈b<sub>r</sub> / (M − 2)⌉ × b<sub>s</sub> + b<sub>r</sub></b>.",
     "If the smaller relation fits entirely in memory: <b>b<sub>r</sub> + b<sub>s</sub></b> (read each once).",
     "<b>Indexed nested-loop join</b>: for each tuple of r, use an index on s's join attribute. Cost = <b>b<sub>r</sub> + n<sub>r</sub> × c</b>, where c = cost of one index lookup + fetch. The inner relation must have the index.",
     "<b>Sort-merge join</b>: sort both on the join attribute, then merge like merging two sorted lists. Cost = <b>b<sub>r</sub> + b<sub>s</sub></b> + the cost of sorting any unsorted input. Equi-joins and natural joins only.",
     "<b>Hash join</b>: (1) <b>partition</b> both relations with the same hash function on the join attribute; (2) for each partition i, load s<sub>i</sub> (the <b>build</b> input, the smaller relation) into an in-memory hash table and <b>probe</b> it with each tuple of r<sub>i</sub>. Cost ≈ <b>3(b<sub>r</sub> + b<sub>s</sub>)</b> (read and write both during partitioning, read both again). Needs roughly M &gt; √b<sub>s</sub>; otherwise partitions must be partitioned again (<b>recursive partitioning</b>), which adds passes. Equi-joins only.")
+ h("Worked example (Korth's student–takes data)")
+ p("student: n = 5,000 tuples, b = 100 blocks. takes: n = 10,000 tuples, b = 400 blocks. takes has a B+ tree index on ID with lookup cost c = 5 (4 levels + 1 data block).")
+ table(["Algorithm", "Calculation", "Block transfers"],
  ["Nested loop, student outer", "5000 × 400 + 100", "2,000,100"],
  ["Nested loop, <b>takes</b> outer", "10000 × 100 + 400", "<b>1,000,400</b>"],
  ["Block nested loop, student outer", "100 × 400 + 100", "<b>40,100</b>"],
  ["Block nested loop, takes outer", "400 × 100 + 400", "40,400"],
  ["Block nested loop, student outer, M = 12", "⌈100 / 10⌉ × 400 + 100", "<b>4,100</b>"],
  ["Either, if student fits in memory", "100 + 400", "500"],
  ["Indexed nested loop, student outer", "100 + 5000 × 5", "<b>25,100</b>"],
  ["Sort-merge, already sorted", "100 + 400", "500"],
  ["Sort-merge, unsorted, M = 11", "sort student: 2 passes = 400; sort takes: 37 → 4 → 1 runs, 3 passes = 2,400; merge = 500", "<b>3,300</b>"],
  ["Hash join", "3 × (100 + 400)", "<b>1,500</b>"])
+ trap("For tuple-at-a-time nested loop, the 'smaller relation outer' rule can <b>fail</b>: here takes (the bigger one) as outer gives 1,000,400, half of 2,000,100, because the cost multiplies the outer's <b>tuple count</b> by the inner's <b>block count</b>. Always compute both orders. For <b>block</b> nested loop, the smaller relation (fewer blocks) as outer is better.", "Exam trap: choosing the outer relation")
+ example("R has 1,000 blocks, S has 500 blocks, M = 52 buffers (so 50 blocks of the outer at a time).<br>"
          "Block nested loop, S outer: ⌈500 / 50⌉ × 1000 + 500 = 10 × 1000 + 500 = <b>10,500</b>.<br>"
          "Block nested loop, R outer: ⌈1000 / 50⌉ × 500 + 1000 = 20 × 500 + 1000 = <b>11,000</b>.<br>"
          "Hash join: 3 × (1000 + 500) = <b>4,500</b> (M = 52 &gt; √500 ≈ 22, so no recursive partitioning).<br>"
          "Best: <b>hash join</b>, if the condition is an equality.", "Worked example 2")
+ h("Which algorithm when")
+ table(["Situation", "Good choice"],
  ["Join condition is not an equality (&lt;, &gt;, ≠, complex)", "<b>Nested loop</b> or block nested loop (the only ones that work)"],
  ["One relation small enough to fit in memory", "Block nested loop with the small one in memory: b<sub>r</sub> + b<sub>s</sub>"],
  ["Small outer, and an index on the inner's join attribute", "<b>Indexed nested loop</b>"],
  ["Both inputs already sorted, or result needed sorted", "<b>Sort-merge</b>"],
  ["Large unsorted inputs, equi-join", "<b>Hash join</b> (smaller relation as build input)"])
+ ul("Seeks: block nested loop needs about 2b<sub>r</sub> seeks (one for each outer block and one for each inner scan); this is why giving the outer relation more buffers helps so much.",
     "<b>Hybrid hash join</b> keeps the first partition of the build relation in memory, saving some I/O when memory is fairly large.",
     "Outer joins can be done with modified merge or hash joins; anti-joins and semi-joins (from NOT EXISTS / EXISTS) likewise.")
+ trap("Merge join and hash join work only for <b>equi-joins</b> and natural joins. In block nested loop with M buffers, divide by <b>M − 2</b>, not M. In indexed nested loop the <b>inner</b> relation must have the index, and the cost multiplies the <b>outer's tuple count</b>.")
)),

S("d-qopt", "Query Optimisation: Equivalence Rules, Heuristics, Size Estimation and Join Order", (
plain("<b>Query optimisation</b> picks the cheapest of many equivalent plans. Two expressions are <b>equivalent</b> if they give the same set of rows on every legal database. The optimiser uses equivalence rules to produce alternatives and statistics to estimate their cost.")
+ h("Two kinds of optimiser")
+ table(["", "Heuristic (rule-based)", "Cost-based"],
  ["How it decides", "Applies fixed rules that usually help (for example 'push selections down')", "Estimates the cost of each candidate plan from catalog statistics and picks the cheapest"],
  ["Needs statistics?", "No", "Yes (row counts, distinct values, histograms)"],
  ["Speed of optimising", "Fast", "Slower; the search space can be huge"],
  ["Plan quality", "Good on average; can be poor", "Usually better"],
  ["Used by", "Early systems; also as a first pruning step", "Modern DBMSs (Oracle's CBO, PostgreSQL, IBM System R style), together with heuristics"])
+ h("Main equivalence rules")
+ ol("<b>Cascade of σ</b>: σ<sub>θ1 ∧ θ2</sub>(E) = σ<sub>θ1</sub>(σ<sub>θ2</sub>(E)).",
     "<b>σ is commutative</b>: σ<sub>θ1</sub>(σ<sub>θ2</sub>(E)) = σ<sub>θ2</sub>(σ<sub>θ1</sub>(E)).",
     "<b>Cascade of π</b>: only the last (outermost) projection matters: π<sub>L1</sub>(π<sub>L2</sub>(E)) = π<sub>L1</sub>(E) when L1 ⊆ L2.",
     "<b>σ with ×</b> gives a join: σ<sub>θ</sub>(E1 × E2) = E1 ⋈<sub>θ</sub> E2.",
     "<b>Joins are commutative</b>: E1 ⋈ E2 = E2 ⋈ E1 (up to column order).",
     "<b>Natural joins are associative</b>: (E1 ⋈ E2) ⋈ E3 = E1 ⋈ (E2 ⋈ E3).",
     "<b>σ distributes over ⋈</b> when θ uses only attributes of E1: σ<sub>θ</sub>(E1 ⋈ E2) = σ<sub>θ</sub>(E1) ⋈ E2. This is the basis of 'push selections down'.",
     "<b>π distributes over ⋈</b> if the projection keeps the join attributes.",
     "∪ and ∩ are commutative and associative; <b>− (set difference) is not commutative</b>.",
     "σ distributes over ∪, ∩ and −: σ(E1 − E2) = σ(E1) − σ(E2) = σ(E1) − E2.",
     "π distributes over ∪: π(E1 ∪ E2) = π(E1) ∪ π(E2). It does <b>not</b> distribute over ∩ or −.")
+ h("Heuristic optimisation steps (Elmasri)")
+ ol("Break each conjunctive selection into a cascade of single selections (rule 1).",
     "Move each <b>selection as far down</b> the tree as possible (rules 2, 7, 10), so fewer rows travel up.",
     "Rearrange the leaves so the <b>most restrictive</b> selections and joins run first, and avoid Cartesian products.",
     "Combine a Cartesian product followed by a selection into a <b>join</b> (rule 4).",
     "Break projections and move them down, keeping only the columns needed later (rules 3, 8).",
     "Identify subtrees that can be <b>pipelined</b>.")
+ example("Employee(10,000 rows, column dno), Dept(50 rows, columns dno, city); 10 distinct cities, spread evenly.<br>"
          "<code>SELECT E.name FROM Employee E, Dept D WHERE E.dno = D.dno AND D.city = 'Pune'</code><br>"
          "<b>Naive tree</b>: Employee × Dept = 10,000 × 50 = <b>500,000</b> rows, then filter.<br>"
          "<b>Optimised</b>: σ<sub>city='Pune'</sub>(Dept) first → 50 / 10 = <b>5</b> rows; join with Employee on dno → 10,000 × 5 / 50 = <b>1,000</b> rows; then project name.<br>"
          "The largest intermediate result drops from 500,000 rows to 1,000.", "Worked example: pushing selections down")
+ h("Catalog statistics")
+ ul("n<sub>r</sub> = number of tuples in r; b<sub>r</sub> = number of blocks; l<sub>r</sub> = size of a tuple; f<sub>r</sub> = tuples per block; <b>V(A, r)</b> = number of distinct values of A in r; min(A, r) and max(A, r).",
     "Many systems also keep <b>histograms</b> (counts per value range), which give much better estimates for skewed data than assuming uniform spread.",
     "<b>Selectivity</b> of a condition = fraction of rows that satisfy it (between 0 and 1). Estimated rows = n<sub>r</sub> × selectivity.")
+ h("Size estimation formulas (uniform, independent values assumed)")
+ table(["Expression", "Estimated number of tuples"],
  ["σ<sub>A = v</sub>(r)", "<b>n<sub>r</sub> / V(A, r)</b> (exactly 1 if A is a key)"],
  ["σ<sub>A ≤ v</sub>(r)", "n<sub>r</sub> × (v − min) / (max − min); if v is unknown, many books use n<sub>r</sub> / 2"],
  ["σ<sub>θ1 ∧ θ2</sub>(r)", "n<sub>r</sub> × (s<sub>1</sub>/n<sub>r</sub>) × (s<sub>2</sub>/n<sub>r</sub>) (multiply selectivities)"],
  ["σ<sub>θ1 ∨ θ2</sub>(r)", "n<sub>r</sub> × [1 − (1 − s<sub>1</sub>/n<sub>r</sub>)(1 − s<sub>2</sub>/n<sub>r</sub>)]"],
  ["σ<sub>¬θ</sub>(r)", "n<sub>r</sub> − size of σ<sub>θ</sub>(r)"],
  ["r × s", "n<sub>r</sub> × n<sub>s</sub>"],
  ["r ⋈ s, no common attributes", "n<sub>r</sub> × n<sub>s</sub> (same as ×)"],
  ["r ⋈ s, common attribute is a key of r", "<b>at most n<sub>s</sub></b>"],
  ["r ⋈ s, common attribute is a key of r and a foreign key in s (NOT NULL)", "<b>exactly n<sub>s</sub></b>"],
  ["r ⋈ s on A, A not a key of either", "<b>n<sub>r</sub> × n<sub>s</sub> / max(V(A, r), V(A, s))</b>"])
+ example("Student: 10,000 tuples. σ<sub>dept='CS'</sub> gives s<sub>1</sub> = 500 rows (selectivity 0.05); σ<sub>year=2</sub> gives s<sub>2</sub> = 2,000 rows (selectivity 0.2).<br>"
          "<b>AND</b>: 10000 × 0.05 × 0.2 = <b>100</b>.<br>"
          "<b>OR</b>: 10000 × [1 − 0.95 × 0.8] = 10000 × 0.24 = <b>2,400</b> (check: 500 + 2000 − 100 = 2,400).<br>"
          "<b>Range</b>: salary from 10,000 to 110,000, condition salary ≥ 85,000: 10000 × (110000 − 85000) / (110000 − 10000) = <b>2,500</b>.", "Worked example: selection sizes")
+ example("student (5,000 tuples) ⋈ takes (10,000 tuples) on ID. ID is the key of student and a foreign key in takes, so the result has exactly <b>10,000</b> tuples.<br>"
          "With the general formula: V(ID, student) = 5,000 and V(ID, takes) = 2,500, so 5000 × 10000 / max(5000, 2500) = <b>10,000</b>. Same answer.", "Worked example: join size")
+ h("Join order")
+ ul("For n relations, the number of different join orders (all tree shapes, both sides of each join) = <b>(2(n − 1))! / (n − 1)!</b>.",
     "Only <b>left-deep</b> trees (the right child of every join is a base table): <b>n!</b> orders. Left-deep trees allow pipelining of the outer input and suit indexed nested-loop joins, so many optimisers (System R) consider only them.",
     "<b>Bushy</b> trees allow joins of two intermediate results; the search space is larger.",
     "Optimisers use <b>dynamic programming</b>: find the best plan for every subset of relations once and reuse it. Time about O(3<sup>n</sup>) for all trees, O(n × 2<sup>n</sup>) for left-deep trees, far less than n!.",
     "System R also keeps the best plan for each <b>interesting sort order</b> (an order useful to a later merge join, GROUP BY or ORDER BY), even if it is not the cheapest overall.")
+ table(["n", "All join orders (2(n − 1))! / (n − 1)!", "Left-deep orders n!"],
  ["2", "2", "2"], ["3", "<b>12</b>", "6"], ["4", "120", "24"], ["5", "<b>1,680</b>", "120"],
  ["7", "665,280", "5,040"], ["10", "about 1.76 × 10<sup>10</sup>", "3,628,800"])
+ trap("'Push selections down' is the first heuristic, and projections come next. Join-order count (2(n − 1))!/(n − 1)! is for <b>all</b> trees (12 for 3 relations); left-deep only is <b>n!</b> (6 for 3). Projection does <b>not</b> distribute over set difference or intersection. A cost-based optimiser needs <b>statistics</b>; stale statistics give bad plans.")
)),
]
