from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 7 — Transactions and Serializability"
NAV = "Transactions"

STATE_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 220" role="img" aria-label="Transaction states: active to partially committed to committed; active or partially committed to failed; failed to aborted; committed and aborted end in terminated">
  <rect class="d-fill-accent" x="30" y="90" width="110" height="40" rx="20"/><rect class="d-box-accent" x="30" y="90" width="110" height="40" rx="20"/>
  <text class="d-label" x="85" y="115" text-anchor="middle">Active</text>
  <rect class="d-box" x="210" y="20" width="160" height="40" rx="20"/><text class="d-label" x="290" y="45" text-anchor="middle">Partially committed</text>
  <rect class="d-box" x="440" y="20" width="120" height="40" rx="20"/><text class="d-label" x="500" y="45" text-anchor="middle">Committed</text>
  <rect class="d-box" x="230" y="160" width="120" height="40" rx="20"/><text class="d-label" x="290" y="185" text-anchor="middle">Failed</text>
  <rect class="d-box" x="440" y="160" width="120" height="40" rx="20"/><text class="d-label" x="500" y="185" text-anchor="middle">Aborted</text>
  <rect class="d-box" x="600" y="90" width="110" height="40" rx="20"/><text class="d-label" x="655" y="115" text-anchor="middle">Terminated</text>
  <path class="d-line" d="M120 96L208 52"/><path class="d-arrow" d="M210 51l-9 0 4 7z"/>
  <path class="d-line" d="M370 40H436"/><path class="d-arrow" d="M440 40l-8-4v8z"/>
  <path class="d-line" d="M120 124L228 172"/><path class="d-arrow" d="M230 173l-9-1 4-6z"/>
  <path class="d-line" d="M290 60V156"/><path class="d-arrow" d="M290 160l-4-8h8z"/>
  <path class="d-line" d="M350 180H436"/><path class="d-arrow" d="M440 180l-8-4v8z"/>
  <path class="d-line" d="M560 50L640 88"/><path class="d-arrow" d="M643 90l-9-1 4-7z"/>
  <path class="d-line" d="M560 170L640 132"/><path class="d-arrow" d="M643 130l-5 8-4-6z"/>
  <text class="d-sub" x="40" y="66">last statement run</text>
  <text class="d-sub" x="405" y="12" text-anchor="middle">write to disk done</text>
  <text class="d-sub" x="120" y="166">error</text>
  <text class="d-sub" x="296" y="112">failure before commit</text>
  <text class="d-sub" x="362" y="172">rolled back</text>
  <text class="d-sub" x="612" y="176">restart or kill</text>
</svg>
<figcaption>The states of a transaction. An aborted transaction is either restarted (as a new transaction) or killed.</figcaption>
</figure>
"""

CLASSES_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 330" role="img" aria-label="Two overlapping families of schedules. Serial is inside conflict serializable, which is inside view serializable. Strict is inside cascadeless, which is inside recoverable. The two families overlap; serial schedules lie in both.">
  <rect class="d-box" x="10" y="10" width="700" height="310" rx="10"/>
  <text class="d-label" x="22" y="30">All schedules</text>
  <rect class="d-line" x="30" y="45" width="400" height="265" rx="10"/>
  <text class="d-label" x="42" y="66">View serializable</text>
  <rect class="d-line" x="50" y="80" width="370" height="180" rx="10"/>
  <text class="d-label" x="62" y="100">Conflict serializable</text>
  <rect class="d-line-accent" x="280" y="45" width="410" height="230" rx="10"/>
  <text class="d-accent-text" x="680" y="66" text-anchor="end">Recoverable</text>
  <rect class="d-line-accent" x="300" y="80" width="370" height="180" rx="10"/>
  <text class="d-accent-text" x="660" y="100" text-anchor="end">Cascadeless</text>
  <rect class="d-line-accent" x="320" y="115" width="330" height="130" rx="10"/>
  <text class="d-accent-text" x="640" y="135" text-anchor="end">Strict</text>
  <rect class="d-fill-accent" x="330" y="172" width="80" height="40" rx="8"/><rect class="d-box-accent" x="330" y="172" width="80" height="40" rx="8"/>
  <text class="d-label" x="370" y="197" text-anchor="middle">Serial</text>
  <text class="d-sub" x="66" y="186">serializable, not recoverable:</text>
  <text class="d-mono" x="66" y="204">w1(A) r2(A) c2 c1</text>
  <text class="d-sub" x="440" y="172">strict, not serializable:</text>
  <text class="d-mono" x="440" y="190">r1(A) r2(A) w1(A) c1</text>
  <text class="d-mono" x="440" y="206">w2(A) c2</text>
  <text class="d-sub" x="40" y="280">view, not conflict, not recoverable:</text>
  <text class="d-mono" x="38" y="298">w2(A) r1(A) w3(A) w1(A) c1 c2 c3</text>
</svg>
<figcaption>Two independent families. Left: how "correct" the result is (serializability). Right (accent): how safely an abort can be handled (recoverability). Serial schedules sit in both. (c = commit.)</figcaption>
</figure>
"""

SECTIONS = [

S("d-txn", "Transactions, ACID Properties and Transaction States", (
plain("A <b>transaction</b> is a group of operations that must be treated as one unit: either all of them happen, or none of them do. Transferring ₹500 from A to B means 'read A, subtract 500, write A, read B, add 500, write B', and stopping halfway would lose money.",
      "Operations: <b>read(X)</b> copies X from the database into a local variable of the transaction; <b>write(X)</b> copies the local value back. Every transaction ends with <b>commit</b> (success: make the changes permanent) or <b>abort / rollback</b> (failure: cancel every change).",
      analogy="A transaction is like a bank's cash-deposit slip. The clerk either completes the whole slip or tears it up. You never get 'half a deposit'.")
+ h("Why run transactions at the same time?")
+ ul("<b>Better throughput</b>: while one transaction waits for the disk, another can use the CPU. More transactions finish per second.",
     "<b>Shorter waiting time</b>: a short transaction does not have to wait behind a long one.",
     "The price: if operations mix freely, they can disturb each other (lost updates, dirty reads). <b>Concurrency control</b> (Part 8) stops this, and <b>recovery</b> (Part 9) cleans up after failures.")
+ h("ACID properties")
+ table(["Property", "Meaning", "Ensured by"],
  ["<b>Atomicity</b>", "All or nothing. A half-done transaction is undone", "<b>Recovery manager</b> (transaction manager), using the log"],
  ["<b>Consistency</b>", "A transaction moves the database from one valid state to another (A + B stays the same)", "The <b>application programmer</b> and integrity constraints"],
  ["<b>Isolation</b>", "Running together gives the same result as running one after another; no transaction sees another's half-done work", "<b>Concurrency-control manager</b>"],
  ["<b>Durability</b>", "Once committed, changes survive any crash", "<b>Recovery manager</b>"])
+ h("What goes wrong when each property is missing (the ₹500 transfer, A = 1000, B = 2000)")
+ table(["Missing property", "What could happen"],
  ["Atomicity", "Power fails after write(A). A = 500 but B is still 2000. ₹500 has vanished"],
  ["Consistency", "A bug adds 600 to B instead of 500. Every step 'worked', but A + B is now wrong"],
  ["Isolation", "Another transaction reads A after write(A) but before write(B) and sees a total of 2500 instead of 3000"],
  ["Durability", "The user sees 'Transfer successful', then the server crashes and the change is lost because it was only in memory"])
+ STATE_SVG
+ table(["State", "Meaning"],
  ["<b>Active</b>", "Running; the initial state"],
  ["<b>Partially committed</b>", "The last statement has run, but the changes may still be only in main memory (buffers)"],
  ["<b>Committed</b>", "Changes are permanent; the commit record is on stable storage"],
  ["<b>Failed</b>", "Normal execution cannot continue (error, crash, deadlock victim)"],
  ["<b>Aborted</b>", "Rolled back; the database is as it was before the transaction"],
  ["Terminated", "Committed or aborted: the transaction has left the system"])
+ ul("After abort, the system can <b>restart</b> the transaction (if the failure was not its own fault, e.g. a deadlock) or <b>kill</b> it (if it has a logical error, e.g. bad input).",
     "A committed transaction can never be rolled back. To 'undo' it you must run a new <b>compensating transaction</b> (e.g. transfer ₹500 back).",
     "<b>Observable external writes</b> (printing a cheque, sending an SMS) cannot be taken back, so systems delay them until after commit.")
+ trap("<b>Consistency</b> is the programmer's responsibility; atomicity and durability belong to the <b>recovery</b> system; isolation belongs to <b>concurrency control</b>. After 'partially committed', a transaction can still <b>fail</b>. A committed transaction is undone only by a separate <b>compensating</b> transaction.")
)),

S("d-sched", "Schedules and Conflict Serializability", (
plain("A <b>schedule</b> is the order in which the operations of several transactions are run. In a <b>serial</b> schedule, transactions run one after another with no mixing, which is always correct but slow. A <b>concurrent</b> (non-serial) schedule mixes them. We want concurrent schedules that are still <b>equivalent to some serial schedule</b>: these are <b>serializable</b>.",
      "Notation: <b>r1(A)</b> = T1 reads A, <b>w2(B)</b> = T2 writes B, <b>c1</b> = T1 commits, <b>a1</b> = T1 aborts. Inside a schedule, each transaction's own operations keep their original order.",
      analogy="Two cooks sharing one kitchen. Any mixing of their steps is fine as long as the final dishes taste exactly as if one cook had finished before the other started.")
+ h("Kinds of schedule")
+ table(["Term", "Meaning"],
  ["<b>Complete schedule</b>", "Every transaction in it ends with commit or abort"],
  ["<b>Serial</b>", "All operations of one transaction, then all of the next. n transactions give n! serial schedules"],
  ["<b>Non-serial</b>", "Operations of different transactions are mixed"],
  ["<b>Serializable</b>", "Non-serial, but equivalent to some serial schedule"],
  ["<b>Result equivalent</b>", "Gives the same final database for one particular starting value. Too weak: it can happen by coincidence, so it is not used"])
+ h("Conflicting operations")
+ plain("Two operations <b>conflict</b> if they (1) belong to <b>different transactions</b>, (2) use the <b>same data item</b>, and (3) at least one of them is a <b>write</b>. So R–W, W–R and W–W conflict; R–R does not.",
        "Why these? If you swap a conflicting pair, the result can change: swapping w1(A) and r2(A) changes the value T2 reads; swapping two writes changes the final value. Swapping two reads changes nothing.")
+ table(["Pair (different transactions, same item)", "Conflict?", "Can we swap them?"],
  ["r1(A), r2(A)", "No", "Yes"],
  ["r1(A), w2(A)", "Yes (read–write)", "No"],
  ["w1(A), r2(A)", "Yes (write–read)", "No"],
  ["w1(A), w2(A)", "Yes (write–write)", "No"],
  ["w1(A), w2(B)", "No (different items)", "Yes"],
  ["r1(A), w1(A)", "Not counted (same transaction): their order is fixed anyway", "Never"])
+ ul("Two schedules are <b>conflict-equivalent</b> if one can be turned into the other by swapping adjacent <b>non-conflicting</b> operations. Equivalently: every pair of conflicting operations appears in the same order in both.",
     "A schedule is <b>conflict serializable</b> if it is conflict-equivalent to some serial schedule.")
+ example("S: r1(A) w1(A) r2(A) w2(A) r1(B) w1(B) r2(B) w2(B). Goal: turn it into the serial T1 T2. "
          "Move r1(B) left past w2(A) and r2(A) (different items, so allowed). Then move w1(B) left past w2(A) and r2(A) the same way. "
          "Result: r1(A) w1(A) r1(B) w1(B) r2(A) w2(A) r2(B) w2(B) = <b>T1 then T2</b>. So S is <b>conflict serializable</b>.")
+ h("Test: the precedence graph (serialization graph)")
+ ol("Draw one node per transaction.",
     "For every conflicting pair where Ti's operation comes <b>before</b> Tj's, draw an edge Ti → Tj (\"Ti must come before Tj\").",
     "If the graph has <b>no cycle</b>, the schedule is conflict serializable. Any <b>topological order</b> of the graph gives an equivalent serial schedule.",
     "If there is a cycle, it is <b>not</b> conflict serializable (it may still be view serializable, see [[d-viewser]]).")
+ example("S: r1(A), r2(A), w1(A), w2(A). r1(A) before w2(A) gives T1 → T2. r2(A) before w1(A) gives T2 → T1. <b>Cycle: not conflict serializable.</b> (This is the lost-update pattern.)")
+ example("S: r2(A), r1(B), w2(A), r3(A), w1(B), w3(B). On A: w2(A) before r3(A) gives T2 → T3. On B: r1(B) and w1(B) before w3(B) give T1 → T3. "
          "Graph: T1 → T3 and T2 → T3, with no cycle. <b>Conflict serializable.</b> Topological orders: T1 T2 T3 and T2 T1 T3, so <b>2</b> conflict-equivalent serial schedules.")
+ example("Same transactions in a different order: r1(A) w1(A) r2(A) w2(A) r2(B) w2(B) r1(B) w1(B). On A, T1 comes first: T1 → T2. On B, T2 comes first: T2 → T1. <b>Cycle, not conflict serializable.</b> "
          "Moral: the <b>order of conflicts must agree on every item</b>.")
+ h("Shortcut checks")
+ ul("If two transactions share <b>no data item</b>, there is no edge between them; any order works.",
     "If every shared item is only <b>read</b>, there is no edge.",
     "A self-loop never appears (we ignore pairs from the same transaction).",
     "Edges are drawn for <b>every</b> conflicting pair, not just adjacent ones: r1(A) … (ten steps) … w2(A) still gives T1 → T2.")
+ trap("R–R is the only pair that never conflicts. Count conflicts only between <b>different</b> transactions on the <b>same</b> item. The number of equivalent serial schedules = the number of topological orders. A cycle means 'not <b>conflict</b> serializable', not automatically 'not serializable'.")
)),

S("d-precg", "Precedence-Graph Practice: Three and Four Transactions", (
plain("Exams usually give a schedule of three or four transactions and ask: is it conflict serializable, and if so, which serial order(s)? Work item by item, list the edges, then look for a cycle.")
+ h("Method that never misses an edge")
+ ol("Make a list of data items (A, B, X, Y …).",
     "For each item, write down its operations in schedule order, e.g. on X: r1, w1, r2, w2.",
     "For each operation, look at every <b>later</b> operation on the same item by a <b>different</b> transaction. If at least one is a write, add an edge from the earlier to the later transaction.",
     "Remove duplicate edges, draw the graph, and check for a cycle.",
     "If there is no cycle, list all topological orders: repeatedly pick a node with no incoming edge.")
+ example("S: r3(Y) r3(Z) r1(X) w1(X) w3(Y) w3(Z) r2(Z) r1(Y) w1(Y) r2(Y) w2(Y) r2(X) w2(X).<br>"
          "On X: r1, w1, r2, w2 → T1 → T2.<br>"
          "On Y: r3, w3, r1, w1, r2, w2 → T3 → T1, T3 → T2, T1 → T2.<br>"
          "On Z: r3, w3, r2 → T3 → T2.<br>"
          "Edges: T3 → T1, T3 → T2, T1 → T2. No cycle. Only T3 has no incoming edge, then only T1. <b>Conflict serializable; the only equivalent serial order is T3 → T1 → T2.</b>")
+ example("S: r1(A) r2(B) r3(C) w1(B) w2(C) w3(A).<br>"
          "On A: r1 before w3 → T1 → T3. On B: r2 before w1 → T2 → T1. On C: r3 before w2 → T3 → T2.<br>"
          "T1 → T3 → T2 → T1 is a <b>cycle of length 3</b>. <b>Not conflict serializable</b>, even though no pair of transactions alone forms a 2-cycle.")
+ h("Same schedule written as a table (one column per transaction)")
+ table(["Step", "T1", "T2", "T3"],
  ["1", "r(A)", "", ""], ["2", "", "r(B)", ""], ["3", "", "", "r(C)"],
  ["4", "w(B)", "", ""], ["5", "", "w(C)", ""], ["6", "", "", "w(A)"])
+ p("Reading it this way, each write is checked against earlier reads of the same item in <i>other</i> columns.")
+ h("Four transactions and several serial orders")
+ example("S: w1(A) w1(B) r2(A) r3(B) w2(C) w3(D) r4(C) w4(D).<br>"
          "A: w1 before r2 → T1 → T2. B: w1 before r3 → T1 → T3. C: w2 before r4 → T2 → T4. D: w3 before w4 → T3 → T4.<br>"
          "No cycle. T1 must be first and T4 last; T2 and T3 can go either way. <b>Equivalent serial orders: T1 T2 T3 T4 and T1 T3 T2 T4 (2 orders).</b>")
+ example("Edges only T2 → T1 and T3 → T1; T4 has no edges at all (e.g. S: r2(A) r3(B) w1(A) w1(B) r4(C)). "
          "Arrange T1, T2, T3 with T1 last: 2 ways (T2 T3 T1 or T3 T2 T1). T4 is free: it can go in any of the 4 positions. "
          "<b>Number of equivalent serial schedules = 2 × 4 = 8.</b>")
+ table(["Shape of the graph (no cycle)", "Number of serial orders"],
  ["A chain T1 → T2 → … → Tn", "1"],
  ["No edges at all, n transactions", "n!"],
  ["Ti → Tj and Tk with no edges, 3 transactions", "3 (Tk in any of 3 places)"],
  ["One source to two sinks: T1 → T2, T1 → T3", "2"],
  ["Diamond: T1 → T2, T1 → T3, T2 → T4, T3 → T4", "2"])
+ trap("A cycle can involve three or more transactions; check the <b>whole</b> graph, not just pairs. When counting serial orders, an isolated node multiplies the count. Always write edges as 'earlier → later' in the schedule, never by transaction number.")
)),

S("d-schedcount", "Counting Schedules", (
plain("Counting questions ask: how many schedules are possible, how many are serial, and how many are conflict serializable or conflict-equivalent to a given serial schedule. Remember the one rule: <b>inside a schedule, each transaction keeps its own order</b>; only the mixing changes.")
+ h("The formulas")
+ table(["What you count", "Formula", "Example"],
  ["Serial schedules of n transactions", "<b>n!</b>", "3 transactions → 6"],
  ["All schedules of 2 transactions with n<sub>1</sub>, n<sub>2</sub> operations", "<b>(n<sub>1</sub> + n<sub>2</sub>)! / (n<sub>1</sub>! · n<sub>2</sub>!)</b>", "3 and 2 ops → 5!/(3!·2!) = 10"],
  ["All schedules of k transactions", "(n<sub>1</sub> + … + n<sub>k</sub>)! / (n<sub>1</sub>! · … · n<sub>k</sub>!)", "2, 2, 1 ops → 5!/(2!·2!·1!) = 30"],
  ["k transactions with m operations each", "(km)! / (m!)<sup>k</sup>", "3 × 2 ops → 6!/(2!)<sup>3</sup> = 90"],
  ["Non-serial schedules", "All schedules − n!", "10 − 2 = 8"])
+ p("Why the formula works: choose which of the n<sub>1</sub> + n<sub>2</sub> slots belong to T1 (C(n<sub>1</sub> + n<sub>2</sub>, n<sub>1</sub>) ways). Once the slots are chosen, each transaction's operations go in their fixed order, so there is nothing more to choose.")
+ example("T1 has 3 operations and T2 has 2. Total schedules = 5! / (3! × 2!) = <b>10</b>. Serial ones = 2! = 2. Non-serial = <b>8</b>.")
+ h("Counting conflict-serializable schedules (small cases)")
+ example("T1: r1(A) w1(A); T2: r2(A) w2(A). Total = 4!/(2!·2!) = 6:<br>"
          "r1 w1 r2 w2 (serial T1 T2) · r2 w2 r1 w1 (serial T2 T1) · r1 r2 w1 w2 · r1 r2 w2 w1 · r2 r1 w1 w2 · r2 r1 w2 w1.<br>"
          "In the last four, both transactions read A before either writes it, so the graph has T1 → T2 and T2 → T1. "
          "<b>Only 2 of the 6 are conflict serializable</b> (just the serial ones).")
+ example("T1: r1(A) w1(A) r1(B) w1(B); T2: r2(A) w2(A) r2(B) w2(B). Total = 8!/(4!·4!) = <b>70</b>.<br>"
          "<b>Conflict-equivalent to T1 T2</b>: T1 must finish with A before T2 touches A, and the same for B. So r1(A) w1(A) come first; then T1's r1(B) w1(B) mix with T2's r2(A) w2(A) in C(4, 2) = 6 ways; then r2(B) w2(B) come last. <b>6 schedules</b>.<br>"
          "By symmetry, 6 are conflict-equivalent to T2 T1. A schedule cannot be equivalent to both (the order on A fixes it). "
          "<b>Conflict serializable = 6 + 6 = 12</b> out of 70.")
+ example("Now let T2 work on B first: T2: r2(B) w2(B) r2(A) w2(A), same T1. To be equivalent to T1 T2, T1 must be first on B too, so T2's very first operation r2(B) must come after w1(B), T1's very last operation. "
          "That forces the serial schedule. The same happens for T2 T1 (w2(A), T2's last operation, must come before r1(A), T1's first). "
          "So only the <b>2 serial schedules</b> are conflict serializable out of 70 (checked by listing all 70).")
+ example("T1: r1(A) w1(A) r1(B) w1(B); T2: r2(A) r2(B) (T2 only reads). Total = 6!/(4!·2!) = 15.<br>"
          "Equivalent to T1 T2: r2(A) after w1(A) and r2(B) after w1(B): <b>3</b> schedules. Equivalent to T2 T1: r2(A) before w1(A) and r2(B) before w1(B): <b>7</b> schedules. "
          "So <b>10</b> are conflict serializable and 5 are not (those where T2 reads A after T1 wrote it but reads B before T1 writes it).")
+ example("If T1 and T2 share <b>no</b> data item (T1: r1(A) w1(A), T2: r2(B) w2(B)), there are no conflicts at all, so <b>all 6</b> schedules are conflict serializable, and each one is equivalent to <b>both</b> serial orders.")
+ trap("'Conflict serializable' total = the number of schedules equivalent to <b>at least one</b> serial order. Adding the counts for each serial order double-counts schedules that fit two orders (this happens when some transactions have no conflict between them). In the shared-A-and-B example, no schedule fits both orders, so 6 + 6 = 12 is correct.")
)),

S("d-viewser", "View Serializability", (
plain("Conflict serializability is strict: it rejects some schedules that are actually correct. <b>View serializability</b> is a wider test that looks only at what each transaction <b>reads</b> and who writes the <b>final</b> value.",
      "Two schedules are <b>view-equivalent</b> if, for every data item:",
      "(1) <b>Initial read</b>: the same transaction reads the initial value. (2) <b>Read-from</b>: each read reads the value written by the same transaction in both schedules. (3) <b>Final write</b>: the same transaction does the last write.",
      "A schedule is <b>view serializable</b> if it is view-equivalent to some serial schedule.",
      analogy="Two news reports are 'view-equivalent' if every reader got the same story from the same source, and the last word on each topic came from the same person, even if some earlier drafts were written in a different order.")
+ ul("Every conflict-serializable schedule is view serializable, but not the reverse.",
     "A schedule that is view serializable but <b>not</b> conflict serializable always has a <b>blind write</b> (a write without a prior read of that item in the same transaction).",
     "So, if there are no blind writes, view serializable = conflict serializable.",
     "Testing view serializability is <b>NP-complete</b>, so real systems use conflict serializability.")
+ h("How to test view serializability by hand")
+ ol("First run the precedence-graph test. If there is no cycle, the schedule is conflict serializable and therefore view serializable. Stop.",
     "If there is a cycle, look for blind writes. <b>No blind writes → not view serializable</b>. Stop.",
     "Otherwise, write down the three facts for each item: who reads the initial value, who reads from whom, and who writes last.",
     "Turn the facts into order rules: a transaction that reads the initial value of X must come <b>before</b> every other writer of X; if Tj reads X from Ti, Ti comes before Tj and no other writer of X may sit between them; the final writer of X must come <b>last</b> among writers of X.",
     "Try to find a serial order that obeys every rule (with 3 transactions, just try all 6).")
+ example("S: r1(A), w2(A), w1(A), w3(A). The precedence graph has T1 → T2 and T2 → T1, so it is <b>not</b> conflict serializable. "
          "Facts on A: T1 reads the initial value; nobody else reads; T3 writes last. Rules: T1 before T2 and T3; T3 last. Order: <b>T1 T2 T3</b>. "
          "Check: in T1 T2 T3, T1 reads the initial A and T3 writes last, same as S. <b>View serializable.</b> W2(A) and W3(A) are blind writes.")
+ example("S: r1(A), w2(A), w1(A) (drop T3). Facts: T1 reads the initial A, so T1 must come before T2. T1 writes last, so T1 must come after T2. "
          "Contradiction: <b>not view serializable</b>. The blind write w3(A) at the end in the previous example is what 'rescued' it: T3's final write hides the wrong order of T1 and T2.")
+ example("T1: r1(A) w1(A); T2: w2(A); T3: w3(A) (T2 and T3 are blind writes). Of the 4!/(2!·1!·1!) = 12 schedules, <b>6</b> are conflict serializable and <b>10</b> are view serializable. "
          "The 4 that are view but not conflict serializable: r1 w2 w1 w3 (≡ T1 T2 T3), r1 w3 w1 w2 (≡ T1 T3 T2), w2 r1 w3 w1 (≡ T3 T2 T1), w3 r1 w2 w1 (≡ T2 T3 T1).")
+ h("Conflict vs view serializability")
+ table(["", "Conflict serializable", "View serializable"],
  ["Looks at", "Order of every conflicting pair", "Initial reads, read-from, final writes"],
  ["Test", "Precedence graph: polynomial time", "<b>NP-complete</b> (a 'polygraph' test in theory)"],
  ["Size of class", "Smaller", "Larger (includes all conflict-serializable ones)"],
  ["Extra schedules allowed", "—", "Only those with blind writes"],
  ["Used in practice?", "Yes (2PL, timestamp ordering)", "Indirectly: Thomas's write rule allows some ([[d-ts]])"])
+ trap("Cycle in the precedence graph + no blind write = <b>not serializable at all</b> (neither conflict nor view). A blind write is necessary for 'view but not conflict', but having one does <b>not</b> guarantee view serializability; you still have to check. Final-write rule: the last writer of each item must match, not just 'someone writes'.")
)),

S("d-recov", "Recoverable, Cascadeless and Strict Schedules", (
plain("Serializability assumes every transaction commits. But transactions can <b>abort</b>. Recoverability asks: if one transaction aborts, can we undo its effects cleanly?",
      "<b>Ti reads from Tj</b> when Ti reads an item whose last write (before the read) was by Tj. If Tj then aborts, Ti has used a value that 'never existed' (a <b>dirty read</b>).")
+ table(["Schedule type", "Rule", "Prevents"],
  ["<b>Recoverable</b>", "If Tj reads data written by Ti, then Ti <b>commits before</b> Tj commits", "A committed transaction having used data that is later rolled back"],
  ["<b>Cascadeless</b> (ACA: avoids cascading aborts)", "Tj reads X only after the Ti that wrote X has <b>committed</b> (no dirty reads)", "One abort forcing many others to abort"],
  ["<b>Strict</b>", "No transaction <b>reads or writes</b> X until the last transaction that wrote X has committed or aborted", "Also makes undo simple (just restore the old value)"])
+ CLASSES_SVG
+ h("One example at each boundary")
+ example("W1(A), R2(A), C2, C1: T2 read T1's value and committed first. If T1 now aborts, T2 cannot be undone (it is already committed). <b>Not recoverable.</b> It is still conflict serializable (T1 → T2): the two families are independent.", label="Not recoverable")
+ example("W1(A), R2(A), C1, C2: <b>recoverable</b> (T1 commits first), but <b>not cascadeless</b>, because T2 read uncommitted data. If T1 had aborted, T2 would have had to abort too.", label="Recoverable, not cascadeless")
+ example("W1(A), W2(A), C1, C2: no one reads uncommitted data, so it is <b>cascadeless</b>. But T2 overwrote A while T1 was uncommitted, so it is <b>not strict</b>. "
          "If T1 aborts, restoring A's old value (from before T1) would wipe out T2's write. Undo becomes complicated.", label="Cascadeless, not strict")
+ example("W1(A), C1, R2(A), W2(A), C2: T2 touches A only after T1 committed. <b>Strict</b> (and so cascadeless and recoverable).", label="Strict")
+ example("R1(A), R2(A), W1(A), C1, W2(A), C2: no dirty read and no dirty write, so it is <b>strict</b>. Yet the precedence graph has T1 → T2 and T2 → T1: <b>not serializable</b> (it is a lost update).", label="Strict but not serializable")
+ h("Cascading rollback, step by step")
+ table(["Step", "T1", "T2", "T3"],
  ["1", "w(A)", "", ""], ["2", "", "r(A)", ""], ["3", "", "w(B)", ""],
  ["4", "", "", "r(B)"], ["5", "abort", "", ""])
+ p("T2 read A from T1, so T2 must abort. T3 read B from T2, so T3 must abort too. One failure undid three transactions. A cascadeless schedule would have made T2 wait until T1 committed.")
+ h("How to classify a schedule quickly")
+ ol("Find every 'reads from' pair (Tj reads an item last written by an uncommitted Ti).",
     "If for some pair Tj commits <b>before</b> Ti commits (or Ti aborts after Tj commits) → <b>not recoverable</b>.",
     "If there is any such pair at all (a read of uncommitted data) → <b>not cascadeless</b>.",
     "If any transaction <b>writes</b> an item last written by an uncommitted transaction → <b>not strict</b>.",
     "If none of these happens → strict.")
+ h("How the classes nest")
+ ul("Serial ⊂ conflict serializable ⊂ view serializable ⊂ all schedules.",
     "Strict ⊂ cascadeless ⊂ recoverable ⊂ all schedules.",
     "The two families are independent: a schedule can be serializable but not recoverable, or recoverable (even strict) but not serializable. A <b>serial</b> schedule is always strict and serializable.",
     "Which protocols give what: <b>strict 2PL</b> gives strict + conflict-serializable schedules ([[d-2plvar]]); basic 2PL and basic timestamp ordering can give non-recoverable ones.")
+ trap("Recoverable is about the <b>commit order</b>. Cascadeless is about <b>no dirty reads</b>. Strict adds <b>no dirty writes</b>. Every cascadeless schedule is recoverable, but not every recoverable schedule is cascadeless. A schedule with no commit/abort information cannot be judged for recoverability; questions must show c and a.")
)),
]

CC_PART = "Part 8 — Concurrency Control"
CC_NAV = "Concurrency Control"

CC_SECTIONS = [

S("d-problems", "Concurrency Problems and Isolation Levels", (
plain("Running transactions together without control causes these classic problems.")
+ table(["Problem", "Also called", "Conflict", "What happens"],
  ["<b>Lost update</b>", "W–W conflict", "Write–Write", "T1 and T2 both read A = 100. T1 writes 150, then T2 writes 120. T1's update is lost"],
  ["<b>Dirty read</b>", "Temporary update, uncommitted dependency", "Write–Read", "T2 reads the value T1 wrote, then T1 aborts. T2 used a value that never officially existed"],
  ["<b>Unrepeatable read</b>", "Inconsistent retrieval", "Read–Write", "T1 reads A, T2 changes A and commits, T1 reads A again and gets a different value"],
  ["<b>Phantom read</b>", "—", "Insert / delete", "T1 counts the CS employees, T2 inserts a new CS employee, T1 counts again and finds an extra 'phantom' row"],
  ["Incorrect summary", "—", "Read–Write", "T1 sums balances while T2 moves money between accounts, so the total is wrong"])
+ h("Each problem as a schedule")
+ table(["Step", "T1", "T2", "A"],
  ["1", "r(A) → 100", "", "100"], ["2", "", "r(A) → 100", "100"],
  ["3", "A = A + 50; w(A)", "", "150"], ["4", "", "A = A + 20; w(A)", "<b>120</b>"],
  ["5", "commit", "commit", "120 (should be 170)"])
+ p("<b>Lost update</b>: T2 wrote using its old copy (100), so T1's +50 disappeared. Schedule: r1(A) r2(A) w1(A) w2(A): the precedence graph has a cycle.")
+ table(["Step", "T1", "T2"],
  ["1", "w(A): A = 500 (was 1000)", ""], ["2", "", "r(A) → 500, uses it, commits"],
  ["3", "<b>abort</b>: A back to 1000", ""])
+ p("<b>Dirty read</b>: T2 acted on 500, a value that was cancelled.")
+ table(["Step", "T1", "T2"],
  ["1", "r(A) → 100", ""], ["2", "", "w(A) = 80; commit"], ["3", "r(A) → <b>80</b>", ""])
+ p("<b>Unrepeatable read</b>: the same read in one transaction gave two answers. No uncommitted data was seen; the problem is that T2 changed A in between.")
+ p("<b>Phantom</b>: the difference from an unrepeatable read is that no <i>existing</i> row changed. A <b>new</b> row appeared that matches T1's condition (WHERE dept = 'CS'). Locking the rows T1 read does not stop it; you need to lock the <b>condition</b> (predicate lock) or an index range.")
+ h("SQL isolation levels (weakest to strongest)")
+ table(["Isolation level", "Dirty read", "Unrepeatable read", "Phantom", "Typical locking implementation"],
  ["<b>Read uncommitted</b>", "Possible", "Possible", "Possible", "No read locks at all"],
  ["<b>Read committed</b>", "<b>Prevented</b>", "Possible", "Possible", "Short read locks (released right after the read); X locks till commit"],
  ["<b>Repeatable read</b>", "Prevented", "<b>Prevented</b>", "Possible", "Read locks on rows held till commit, but no range/predicate locks"],
  ["<b>Serializable</b>", "Prevented", "Prevented", "<b>Prevented</b>", "Strict 2PL plus range (predicate) locks"])
+ p("The SQL standard defines the levels only by the three phenomena above. Two more anomalies are often asked:")
+ table(["Anomaly", "Read uncommitted", "Read committed", "Repeatable read", "Snapshot isolation", "Serializable"],
  ["Dirty <b>write</b> (overwrite uncommitted data)", "Prevented", "Prevented", "Prevented", "Prevented", "Prevented"],
  ["<b>Lost update</b> (read-modify-write)", "Possible", "Possible", "Prevented (locking)", "Prevented", "Prevented"],
  ["<b>Write skew</b>", "Possible", "Possible", "Usually prevented (locking)", "<b>Possible</b>", "Prevented"])
+ h("Setting the level")
+ code("""
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
SET TRANSACTION READ ONLY;          -- the transaction promises not to write
START TRANSACTION;  ...  COMMIT;    -- or ROLLBACK;
SAVEPOINT s1;  ...  ROLLBACK TO SAVEPOINT s1;   -- partial rollback
""")
+ ul("The SQL standard's default level is <b>Serializable</b>. Real products choose weaker defaults for speed: <b>Read committed</b> in Oracle, PostgreSQL and SQL Server; <b>Repeatable read</b> in MySQL (InnoDB).",
     "Oracle offers only Read committed and Serializable (its 'Serializable' is really <b>snapshot isolation</b>, see [[d-mvcc]]).",
     "A weaker level gives more concurrency and fewer waits, but the programmer must accept the anomalies it allows.",
     "Dirty <b>writes</b> are prevented at every level because writes always take exclusive locks held till commit. The read-then-write <b>lost update</b> can still happen at Read committed.")
+ trap("Phantoms are stopped only by <b>Serializable</b>. Repeatable read stops unrepeatable reads but not phantoms. Dirty read = reading <b>uncommitted</b> data; unrepeatable read = re-reading <b>committed</b> changes. 'Lost updates never happen' is wrong: only dirty writes are blocked at every level.")
)),

S("d-locks", "Locks and Two-Phase Locking (2PL)", (
plain("A <b>lock</b> is a permission a transaction must get before touching a data item. <b>Shared (S)</b> lock: for reading; many transactions can hold it together. <b>Exclusive (X)</b> lock: for writing (and reading); only one transaction can hold it, and nobody else can hold any lock on that item.",
      "The <b>lock manager</b> keeps a lock table: for each item, who holds which lock and a queue of who is waiting. If a request is not compatible, the transaction <b>waits</b> in the queue.",
      analogy="A library book: many people can read the reference copy together (S lock), but only one person can take it home to write notes in it (X lock), and then nobody else can even look at it.")
+ table(["Held \\ Requested", "S", "X"],
  ["<b>S</b>", "Yes (compatible)", "No"],
  ["<b>X</b>", "No", "No"])
+ ul("<b>Upgrade</b> (S → X): a transaction that read an item now wants to write it. Allowed only if no one else holds S on it. <b>Downgrade</b> (X → S): it has finished writing and lets others read.",
     "Two transactions both holding S on A and both asking to upgrade will <b>deadlock</b> (each waits for the other's S). Some systems use an <b>update (U) lock</b> to avoid this; you only need the idea.",
     "Locking alone does not guarantee serializability; you also need a rule about <i>when</i> to release locks. That rule is 2PL.")
+ h("Why early unlocking is dangerous")
+ p("A = 100, B = 200, so A + B = 300. T1 moves 50 from B to A and releases each lock as soon as it is done with it. T2 shows A + B.")
+ table(["Step", "T1", "T2"],
  ["1", "X(B); r(B); w(B) = 150; unlock(B)", ""],
  ["2", "", "S(A); r(A) → 100; unlock(A)"],
  ["3", "", "S(B); r(B) → 150; unlock(B); display <b>250</b>"],
  ["4", "X(A); r(A); w(A) = 150; unlock(A)", ""])
+ p("Every read and write was locked, yet T2 shows 250 instead of 300. T1 unlocked B and <i>then</i> locked A. That is exactly what 2PL forbids.")
+ h("Two-Phase Locking")
+ plain("Every transaction has two phases. <b>Growing phase</b>: it may get locks but release none. <b>Shrinking phase</b>: it may release locks but get none. The moment it gets its last lock is the <b>lock point</b>.",
        analogy="Collect every key you need before you return any. Once you start handing keys back, you cannot ask for new ones.")
+ ul("2PL <b>guarantees conflict serializability</b>. The equivalent serial order is the order of the lock points.",
     "Why: if T1 → T2 in the precedence graph, T2 had to wait for a lock T1 released, so T1 reached its lock point first. A cycle would need some transaction to lock after unlocking, which 2PL forbids.",
     "2PL does <b>not</b> prevent <b>deadlock</b>, and basic 2PL does not prevent <b>cascading rollback</b>.",
     "Upgrades may happen only in the growing phase; downgrades only in the shrinking phase.",
     "Test: a transaction that does UNLOCK(A) and later LOCK(B) is <b>not</b> two-phase.")
+ example("T1: lock-S(A); r(A); lock-X(B); unlock(A); r(B); w(B); unlock(B). All locks come before the first unlock, so <b>T1 is two-phase</b>; its lock point is lock-X(B). "
          "It is not <b>strict</b> 2PL unless unlock(B) happens after commit.<br>"
          "T2: lock-S(A); r(A); unlock(A); lock-X(B); w(B); unlock(B). It locks B after unlocking A: <b>not two-phase</b>.", label="Is it 2PL?")
+ example("T1: X(A) … wants X(B). T2: X(B) … wants X(A). Both follow 2PL (no unlock yet), but T1 waits for T2 and T2 waits for T1: <b>deadlock</b>. 2PL guarantees serializability, not progress.", label="2PL and deadlock")
+ example("S: r1(X) w2(X) w3(Y) w1(Y). Edges: T1 → T2 (on X) and T3 → T1 (on Y). No cycle, so it is <b>conflict serializable</b> (order T3 T1 T2). "
          "Can 2PL produce it? T1 must release its lock on X before w2(X). Under 2PL, T1 must already hold X(Y) by then. But w3(Y) comes later and needs X(Y) while T1 still holds it. <b>Impossible under 2PL.</b> "
          "So 2PL schedules are a <b>proper subset</b> of conflict-serializable schedules.", label="Serializable but not allowed by 2PL")
+ trap("Basic 2PL gives serializability but <b>not</b> freedom from deadlock or cascading rollback. Not every conflict-serializable schedule can be produced by 2PL. The serial order under 2PL is the order of <b>lock points</b> (for rigorous 2PL it equals the commit order).")
)),

S("d-2plvar", "2PL Variants: Basic, Conservative, Strict and Rigorous", (
plain("Basic 2PL leaves two gaps: deadlocks and cascading rollbacks. Each variant closes one gap by changing <b>when locks are taken</b> or <b>when they are released</b>.")
+ table(["Variant", "Rule", "Serializable", "Deadlock-free", "Cascadeless / strict"],
  ["<b>Basic 2PL</b>", "Growing phase, then shrinking phase", "Yes", "No", "No"],
  ["<b>Conservative (static) 2PL</b>", "Lock <b>everything needed before starting</b> (all at once, or wait and take none)", "Yes", "<b>Yes</b>", "No (in theory)"],
  ["<b>Strict 2PL</b>", "Hold all <b>exclusive</b> locks until commit or abort", "Yes", "No", "<b>Yes</b>: strict schedules"],
  ["<b>Rigorous 2PL</b>", "Hold <b>all</b> locks (S and X) until commit or abort", "Yes; serial order = <b>commit order</b>", "No", "Yes"])
+ h("The lock 'shape' over time")
+ table(["Variant", "When locks are taken", "When locks are released"],
  ["Basic", "Gradually (growing)", "Gradually (shrinking), may be before commit"],
  ["Conservative", "All at the very start", "Gradually, any time after"],
  ["Strict", "Gradually", "S locks gradually; <b>X locks all at commit</b>"],
  ["Rigorous", "Gradually", "<b>All</b> locks at commit"],
  ["Conservative + strict", "All at start", "X locks at commit (deadlock-free <b>and</b> strict)"])
+ h("Why each one works")
+ ul("<b>Conservative</b>: a transaction never holds one lock while waiting for another (it gets all or none), so the <b>hold-and-wait</b> condition of deadlock is gone. Drawback: it must know its read and write sets in advance, and it holds locks longer than needed.",
     "<b>Strict</b>: nobody can read or overwrite an item written by T until T commits, so there are no dirty reads or writes. The schedule is strict, hence cascadeless and recoverable.",
     "<b>Rigorous</b>: since nothing is released before commit, a transaction that commits first must also have reached its lock point first; so the serial order is the commit order. Every rigorous schedule is also strict.",
     "Most commercial databases use <b>strict or rigorous 2PL</b> for their Serializable level.")
+ example("T1: X(A) w(A) unlock(A) commit; T2 then S(A) r(A). Basic 2PL allows this. If T1 aborts after T2 read A, T2 must abort too (<b>cascading rollback</b>). "
          "Under strict 2PL, T1 keeps X(A) until commit, so T2 waits, and the problem cannot arise.", label="Basic vs strict")
+ trap("<b>Conservative</b> 2PL = deadlock-free, but can still cascade. <b>Strict</b> 2PL = cascadeless, but can still deadlock. No 2PL variant gets both for free except conservative <i>and</i> strict together. Rigorous ⊂ strict ⊂ basic 2PL (as sets of schedules).")
)),

S("d-mgl", "Multiple-Granularity Locking and Intention Locks", (
plain("Data has levels: <b>database → table (file) → page → row</b>. A transaction that reads a whole table should take <b>one</b> table lock, not a million row locks. A transaction that updates one row should lock <b>only that row</b>. Multiple-granularity locking allows both.",
      "The problem: if T1 wants an S lock on the whole table, how does it know no one holds an X lock on some row inside? Checking every row would be slow. <b>Intention locks</b> solve this: before locking a row, a transaction puts an 'intention' mark on all its ancestors.",
      analogy="Before you go into one room of a hotel to clean it, you hang a 'staff inside' sign at the floor entrance. Someone who wants to book the whole floor sees the sign and does not need to check every room.")
+ table(["Mode", "Meaning"],
  ["<b>IS</b> (intention-shared)", "I will take S locks on some nodes below"],
  ["<b>IX</b> (intention-exclusive)", "I will take X (or S) locks on some nodes below"],
  ["<b>S</b>", "This node and everything below it is locked for reading"],
  ["<b>SIX</b> (shared + intention-exclusive)", "I read this whole node (S) and will write some nodes below (IX)"],
  ["<b>X</b>", "This node and everything below it is locked for writing"])
+ table(["Held \\ Req.", "IS", "IX", "S", "SIX", "X"],
  ["<b>IS</b>", "✓", "✓", "✓", "✓", "✗"],
  ["<b>IX</b>", "✓", "✓", "✗", "✗", "✗"],
  ["<b>S</b>", "✓", "✗", "✓", "✗", "✗"],
  ["<b>SIX</b>", "✓", "✗", "✗", "✗", "✗"],
  ["<b>X</b>", "✗", "✗", "✗", "✗", "✗"])
+ p("How to remember the matrix: X conflicts with everything. IS conflicts only with X. IX conflicts with anything that reads the whole node (S, SIX) or writes it (X). SIX is compatible only with IS.")
+ h("Locking rules")
+ ol("Obey the compatibility matrix.",
     "Lock the <b>root</b> first, in any mode.",
     "A node can be locked in <b>S or IS</b> only if its parent is locked in <b>IS or IX</b> by the same transaction.",
     "A node can be locked in <b>X, SIX or IX</b> only if its parent is locked in <b>IX or SIX</b> by the same transaction.",
     "Locks follow 2PL: no new lock after any unlock.",
     "A node can be unlocked only if <b>none of its children</b> is still locked by the same transaction.")
+ p("So locks are taken <b>top-down</b> (root to leaf) and released <b>bottom-up</b> (leaf to root).")
+ example("Tree: DB → tables Account, Loan → rows.<br>"
          "T1 reads row r1 of Account: <b>IS(DB), IS(Account), S(r1)</b>.<br>"
          "T2 updates row r7 of Account: <b>IX(DB), IX(Account), X(r7)</b>. Compatible with T1? DB: IS–IX ✓; Account: IS–IX ✓; different rows ✓. <b>Both run together.</b><br>"
          "T3 wants to read all of Account: <b>IS(DB), S(Account)</b>. S(Account) vs T2's IX(Account): ✗. <b>T3 waits</b> (correctly: T2 is changing a row inside).<br>"
          "T4 wants to read all of Account and change a few rows: <b>IX(DB), SIX(Account)</b>, then X on those rows. SIX vs T1's IS ✓, but SIX vs T2's IX ✗: <b>T4 waits</b>.<br>"
          "T5 reads row r3 of Loan: IS(DB), IS(Loan), S(r3). No conflict with anyone.")
+ ul("<b>Lock escalation</b>: when a transaction holds too many row locks, the system swaps them for one table lock to save memory.",
     "Fine granularity (rows) → more concurrency, more locking overhead. Coarse granularity (tables) → less overhead, less concurrency.",
     "Deadlocks are still possible; multiple granularity reduces overhead, not deadlocks.")
+ trap("IS is compatible with everything except X. IX–IX is compatible (two writers to <b>different</b> rows of one table). S–IX is <b>not</b>. Acquire top-down, release bottom-up. To put S on a node, the parent needs at least IS; to put X, the parent needs IX or SIX.")
)),

S("d-treeproto", "Tree (Graph-Based) Locking Protocol", (
plain("If we know in advance the order in which items will be accessed, we can arrange the items in a <b>tree</b> (or a directed acyclic graph) and allow a protocol that is <b>not two-phase</b> but is still serializable and even <b>deadlock-free</b>.")
+ h("Rules (only X locks are used)")
+ ol("The <b>first</b> lock of a transaction can be on <b>any</b> node.",
     "After that, a node can be locked only if its <b>parent</b> is currently locked by the same transaction.",
     "Locks can be <b>released at any time</b> (no shrinking-phase rule).",
     "A node that the transaction has locked and unlocked <b>cannot be locked again</b> by it.")
+ example("Tree: A is the root; B and C are A's children; D and E are B's children; G is D's child.<br>"
          "T1: lock(B), lock(E), lock(D), unlock(B), unlock(E), lock(G), unlock(D), unlock(G). "
          "Valid: E and D were locked while their parent B was held; G was locked while its parent D was held. T1 unlocked B before locking G, so it is <b>not two-phase</b>, yet it is allowed.<br>"
          "Invalid: lock(D), unlock(D), lock(D) (relocking); or lock(B), unlock(B), lock(D) (D's parent B is no longer held).")
+ table(["Property", "Tree protocol", "2PL"],
  ["Conflict serializable", "Yes", "Yes"],
  ["Deadlock-free", "<b>Yes</b>", "No"],
  ["Can release early", "Yes (more concurrency)", "Only in shrinking phase"],
  ["Recoverable / cascadeless", "Not guaranteed (needs commit dependencies or holding X locks to commit)", "Only strict 2PL"],
  ["Needs to lock extra items", "Yes: to reach G from A you must lock A, B, D on the way", "No"],
  ["Needs access order known in advance", "Yes", "No"])
+ ul("Some schedules are possible under the tree protocol but not under 2PL, and vice versa. Neither class contains the other.")
+ trap("The tree protocol is <b>not</b> two-phase but is still <b>serializable and deadlock-free</b>. It is not automatically recoverable or cascadeless. 'Lock a child only while holding its parent' and 'never relock' are the two key rules.")
)),

S("d-deadlock", "Deadlock: Detection, Prevention, Wait-Die and Wound-Wait", (
plain("<b>Deadlock</b>: T1 holds A and waits for B, while T2 holds B and waits for A. Neither can ever continue.",
      "It needs all four <b>Coffman conditions</b> together: <b>mutual exclusion, hold and wait, no pre-emption, circular wait</b>. Remove any one and deadlock cannot happen.",
      analogy="Two cars meet on a one-lane bridge from opposite sides. Each waits for the other to reverse. Someone has to be told to back up.")
+ h("Three ways to handle it")
+ table(["Approach", "How", "Good when"],
  ["<b>Prevention</b>", "Make deadlock impossible: conservative 2PL (lock everything first), lock items in a fixed global order, or timestamp schemes (wait-die, wound-wait)", "Deadlocks would be frequent"],
  ["<b>Detection and recovery</b>", "Let it happen, then find it with a <b>wait-for graph</b> (edge Ti → Tj when Ti waits for a lock Tj holds). A <b>cycle</b> means deadlock. Roll back a <b>victim</b>", "Deadlocks are rare (the usual choice)"],
  ["<b>Timeout</b>", "If a transaction waits longer than a limit, assume deadlock and roll it back", "Simple systems; may abort transactions that were only slow"])
+ h("Deadlock detection: the wait-for graph")
+ table(["Step", "Request", "Result", "Edge added"],
  ["1", "T1: X(A)", "Granted", "—"],
  ["2", "T2: X(B)", "Granted", "—"],
  ["3", "T3: S(C)", "Granted", "—"],
  ["4", "T1: S(B)", "Waits (T2 holds X on B)", "T1 → T2"],
  ["5", "T2: X(C)", "Waits (T3 holds S on C)", "T2 → T3"],
  ["6", "T3: X(A)", "Waits (T1 holds X on A)", "T3 → T1"])
+ p("After step 6 the graph has the cycle <b>T1 → T2 → T3 → T1</b>: deadlock. If instead T3 had asked for an unrelated item D, there would be no cycle; T1 and T2 would simply wait until T3 finished.")
+ ul("A transaction that waits for a deadlocked one (e.g. T4 → T1) is <b>blocked</b> but not part of the deadlock; it continues once the cycle is broken.",
     "<b>How often to run detection?</b> If deadlocks are frequent, run it often (or on every wait). Each run costs time; a deadlock left undetected wastes the locks it holds.",
     "<b>Victim selection</b>: choose the transaction whose rollback is cheapest: least work done, least work left, fewest locks held, fewest other transactions that would have to roll back with it.",
     "<b>Rollback</b>: either <b>total</b> (abort and restart) or <b>partial</b> (roll back only to the point that breaks the deadlock, using savepoints).",
     "<b>Starvation</b>: if the same transaction is always chosen as victim, it never finishes. Fix: add the <b>number of times it has been rolled back</b> to the cost.")
+ h("Timestamp-based prevention")
+ plain("Each transaction gets a timestamp TS when it starts; a <b>smaller TS = older</b>. Suppose Ti requests an item that Tj holds.")
+ table(["Scheme", "Ti older than Tj", "Ti younger than Tj", "Type"],
  ["<b>Wait-die</b>", "Ti <b>waits</b>", "Ti <b>dies</b> (rolled back)", "<b>Non-pre-emptive</b>"],
  ["<b>Wound-wait</b>", "Ti <b>wounds</b> Tj (Tj is rolled back)", "Ti <b>waits</b>", "<b>Pre-emptive</b>"])
+ ul("In both schemes only the <b>younger</b> transaction is ever rolled back.",
     "Why no deadlock: in wait-die, only older transactions wait for younger ones; in wound-wait, only younger ones wait for older ones. Waits always go in one direction of age, so a cycle is impossible.",
     "A rolled-back transaction restarts with its <b>original timestamp</b>, so it eventually becomes the oldest. This prevents <b>starvation</b>.",
     "Wait-die may roll back the same young transaction many times (it keeps dying while the old one holds the item); wound-wait usually causes fewer rollbacks.",
     "Both may roll back transactions that would never actually have deadlocked (they are cautious).")
+ example("TS(T1) = 5, TS(T2) = 10, TS(T3) = 15. "
          "T2 requests an item held by T1 (T2 is younger): wait-die → <b>T2 dies</b>; wound-wait → <b>T2 waits</b>. "
          "T2 requests an item held by T3 (T2 is older): wait-die → <b>T2 waits</b>; wound-wait → <b>T3 is rolled back</b>.")
+ h("Full trace (each row starts from the same lock state)")
+ p("TS(T1) = 5, TS(T2) = 10, TS(T3) = 15. T1 holds A, T2 holds B, T3 holds C.")
+ table(["Request", "Requester vs holder", "Wait-die", "Wound-wait"],
  ["T3 asks for A", "T3 younger than T1", "T3 <b>dies</b>, restarts with TS 15", "T3 <b>waits</b>"],
  ["T1 asks for B", "T1 older than T2", "T1 <b>waits</b>", "T2 <b>wounded</b> (rolled back); T1 gets B"],
  ["T2 asks for C", "T2 older than T3", "T2 <b>waits</b>", "T3 <b>wounded</b>; T2 gets C"],
  ["T3 asks for B", "T3 younger than T2", "T3 <b>dies</b>", "T3 <b>waits</b>"])
+ example("Deadlock in the making: T1 (TS 5) holds A, T2 (TS 10) holds B. T1 asks for B, then T2 asks for A.<br>"
          "<b>Wait-die</b>: T1 is older, so it waits for B. T2 is younger, so when it asks for A it <b>dies</b>, releasing B; T1 gets B. No deadlock.<br>"
          "<b>Wound-wait</b>: T1 is older, so asking for B <b>wounds T2</b>; T1 gets B at once. No deadlock.<br>"
          "In both, T2 restarts later with its original TS 10.")
+ h("Other prevention schemes (Elmasri)")
+ ul("<b>No waiting</b>: if a lock cannot be granted, abort immediately and restart after a delay.",
     "<b>Cautious waiting</b>: Ti may wait for Tj only if Tj is not itself waiting; otherwise Ti aborts.",
     "<b>Resource ordering</b>: number all items and lock them in increasing order. A cycle would need someone to request a smaller number after a bigger one.")
+ trap("Memory hook: in <b>wait-die</b>, the old wait and the young die; in <b>wound-wait</b>, the old wound and the young wait. Wait-for graph edge Ti → Tj means Ti is <b>waiting for</b> Tj (opposite of 'Tj gives to Ti'). <b>Starvation</b> (one transaction never getting a chance) is different from deadlock. A restarted transaction keeps its <b>old</b> timestamp in wait-die and wound-wait, but gets a <b>new</b> one in timestamp ordering ([[d-ts]]).")
)),

S("d-ts", "Timestamp Ordering and Thomas's Write Rule", (
plain("<b>Timestamp ordering (TO)</b> uses no locks. Each transaction gets a timestamp TS(T) when it starts, and the schedule must be equivalent to the serial order of timestamps. Each data item X remembers <b>R-TS(X)</b> (largest TS that read it) and <b>W-TS(X)</b> (largest TS that wrote it).",
      "Timestamps come from the system clock or a counter. The idea: an <b>older</b> transaction must never see the effect of a <b>younger</b> one, and a younger one must never be overwritten 'from the past'.",
      analogy="A queue with token numbers. If token 10 arrives at the counter and finds that token 20 has already been served on that item, token 10 is 'too late' and must take a new token.")
+ h("Basic timestamp-ordering rules")
+ table(["Ti wants to", "Reject (roll back Ti) if", "Otherwise"],
  ["<b>read(X)</b>", "TS(Ti) &lt; W-TS(X): a younger transaction already wrote X", "Allow; R-TS(X) = max(R-TS(X), TS(Ti))"],
  ["<b>write(X)</b>", "TS(Ti) &lt; R-TS(X) (a younger one already read the old value) <b>or</b> TS(Ti) &lt; W-TS(X) (a younger one already wrote X)", "Allow; W-TS(X) = TS(Ti)"])
+ ul("A rolled-back transaction restarts with a <b>new</b> (larger) timestamp.",
     "Guarantees <b>conflict serializability</b> (every conflict edge goes from smaller TS to larger TS, so no cycle) and is <b>deadlock-free</b> (nobody waits).",
     "Can cause <b>starvation</b> (a long transaction keeps getting restarted) and <b>cascading rollbacks</b>; basic TO is not necessarily recoverable.",
     "<b>Strict TO</b>: a transaction that wants to read or write X waits until the transaction that last wrote X has committed or aborted. The schedule becomes strict (and recoverable). Waiting is only for older writers, so there is still no deadlock.")
+ h("Full trace")
+ p("TS(T1) = 5, TS(T2) = 10, TS(T3) = 15. All R-TS and W-TS start at 0.")
+ table(["Step", "Operation", "Check", "Result", "A (R-TS, W-TS)", "B (R-TS, W-TS)"],
  ["1", "r1(A)", "5 ≥ W-TS(A) 0", "Allowed", "(5, 0)", "(0, 0)"],
  ["2", "r2(B)", "10 ≥ W-TS(B) 0", "Allowed", "(5, 0)", "(10, 0)"],
  ["3", "w2(A)", "10 ≥ R-TS 5 and ≥ W-TS 0", "Allowed", "(5, 10)", "(10, 0)"],
  ["4", "r3(A)", "15 ≥ W-TS(A) 10", "Allowed (reads T2's value)", "(15, 10)", "(10, 0)"],
  ["5", "w1(B)", "5 &lt; R-TS(B) 10", "<b>T1 rolled back</b>", "(15, 10)", "(10, 0)"],
  ["6", "w3(B)", "15 ≥ 10 and ≥ 0", "Allowed", "(15, 10)", "(10, 15)"],
  ["7", "w2(B)", "10 ≥ R-TS 10, but 10 &lt; W-TS(B) 15", "Basic TO: <b>T2 rolled back</b>", "", ""])
+ p("In step 7 under basic TO, T2 is rolled back. But T3 read A from T2 in step 4, so <b>T3 must roll back too</b>: a cascading rollback. Strict TO would have made r3(A) wait until T2 committed.")
+ h("Thomas's write rule")
+ plain("A change to the write rule. If TS(Ti) &lt; R-TS(X), still roll back. But if TS(Ti) &lt; W-TS(X), the write is <b>obsolete</b> (a younger transaction has already overwritten X, and nobody younger has read Ti's value), so just <b>ignore</b> it and let Ti continue.",
        "This allows some schedules that are <b>view serializable but not conflict serializable</b>.")
+ table(["Case on write(X) by Ti", "Basic TO", "Thomas's write rule"],
  ["TS(Ti) &lt; R-TS(X)", "Roll back", "Roll back"],
  ["TS(Ti) &lt; W-TS(X) (but ≥ R-TS)", "Roll back", "<b>Ignore the write</b>, continue"],
  ["Otherwise", "Write; W-TS = TS(Ti)", "Write; W-TS = TS(Ti)"])
+ example("In the trace above, step 7 under Thomas's rule: 10 is not &lt; R-TS(B) 10, and 10 &lt; W-TS(B) 15, so w2(B) is simply <b>ignored</b>. T2 and T3 both survive. "
          "The result is view-equivalent to the serial order <b>T2, T3</b> (T3 reads A from T2; T3 writes B last). T1 restarts later with a new timestamp.")
+ example("TS(T1) = 10, TS(T2) = 20; X starts with R-TS = W-TS = 0. "
          "R1(X): allowed, R-TS(X) = 10. W2(X): 20 ≥ 10 and 20 ≥ 0, allowed, W-TS(X) = 20. "
          "W1(X): 10 &lt; W-TS 20. Basic TO → <b>roll back T1</b>. Thomas's rule → 10 is not &lt; R-TS 10, so <b>ignore the write</b> and T1 continues.")
+ table(["", "2PL", "Basic TO"],
  ["Serial order fixed by", "Lock points (decided while running)", "Start timestamps (decided at start)"],
  ["Conflict handled by", "Waiting", "Rolling back"],
  ["Deadlock", "Possible", "Impossible"],
  ["Starvation", "Possible", "Possible (restarts)"],
  ["Restart timestamp", "—", "New, larger timestamp"])
+ trap("Basic TO is <b>deadlock-free</b> but can starve and can cascade. Thomas's write rule <b>ignores</b> outdated writes instead of rolling back, and allows view-serializable (not conflict-serializable) schedules. A read is never 'ignored', only writes. In TO a restarted transaction gets a <b>new</b> timestamp.")
)),

S("d-occ", "Validation-Based (Optimistic) Concurrency Control", (
plain("Locking and timestamp checks are <b>pessimistic</b>: they check before every operation. <b>Optimistic</b> control assumes conflicts are rare. Each transaction works freely on private copies, and the system checks for conflicts only <b>at the end</b>.",
      analogy="Several people edit their own copy of a document. When one wants to save, the system checks whether anyone saved a change to the same lines meanwhile. If not, the save goes through; if so, they redo their edit.")
+ h("Three phases")
+ table(["Phase", "What happens"],
  ["<b>Read</b> (working) phase", "Read items from the database, compute, and write only to <b>local copies</b>. Record the read set RS and write set WS"],
  ["<b>Validation</b> phase", "Check that applying the writes will not break serializability"],
  ["<b>Write</b> phase", "If validation passes, copy local writes into the database; otherwise <b>restart</b> the transaction"])
+ p("Each transaction has three times: Start(T), Validation(T), Finish(T). Its timestamp is <b>TS(T) = Validation(T)</b>, so the serial order is the order in which transactions reach validation.")
+ h("The validation test (Silberschatz)")
+ p("For Tj to pass, every older Ti (TS(Ti) &lt; TS(Tj)) must satisfy one of:")
+ ol("<b>Finish(Ti) &lt; Start(Tj)</b>: Ti finished completely before Tj started. No overlap at all.",
     "<b>Start(Tj) &lt; Finish(Ti) &lt; Validation(Tj)</b> and <b>WS(Ti) ∩ RS(Tj) = ∅</b>: they overlapped, but Ti finished writing before Tj validates, and Tj read nothing Ti wrote.")
+ p("Elmasri states three conditions (the third covers Ti still writing): (1) Ti finishes its write phase before Tj starts; (2) Ti finishes its write phase before Tj starts its write phase and WS(Ti) ∩ RS(Tj) = ∅; (3) WS(Ti) ∩ RS(Tj) = ∅ and WS(Ti) ∩ WS(Tj) = ∅, and Ti finishes its read phase before Tj finishes its read phase.")
+ example("Ti: Start 1, Validation 5, Finish 7, WS(Ti) = {A}. Tj: Start 3, Validation 8, RS(Tj) = {B}, WS(Tj) = {B}.<br>"
          "Condition 1: Finish(Ti) 7 &lt; Start(Tj) 3? No.<br>"
          "Condition 2: 3 &lt; 7 &lt; 8 ✓ and {A} ∩ {B} = ∅ ✓. <b>Tj passes</b> and enters its write phase.<br>"
          "If RS(Tj) had been {A, B}, then {A} ∩ {A, B} = {A} ≠ ∅, so <b>Tj fails and restarts</b>: Tj may have read A before Ti wrote it.")
+ ul("No locks, so <b>no deadlocks</b>, and readers never wait.",
     "Cascading rollback cannot happen: writes go to the database only after validation, so nobody reads uncommitted data.",
     "Bad for write-heavy workloads: many transactions fail validation and redo all their work (wasted effort), and long transactions can <b>starve</b>.",
     "Good for read-mostly workloads with few conflicts.")
+ trap("The timestamp in validation-based control is given at the start of the <b>validation</b> phase, not when the transaction starts. Conflicts are checked at the <b>end</b>. Order of phases: read → validate → write.")
)),

S("d-mvcc", "Multiversion Concurrency Control (MVCC) and Snapshot Isolation", (
plain("In MVCC each write creates a <b>new version</b> of the item instead of overwriting it. A reader is given the version that is right for it. So <b>readers never block writers, and writers never block readers</b>.",
      "Used by Oracle, PostgreSQL, MySQL InnoDB and SQL Server (snapshot mode).",
      analogy="A shared Google Doc with version history. Someone reading yesterday's version is not disturbed by today's editors.")
+ h("Multiversion timestamp ordering")
+ p("Each version Q<sub>k</sub> of item Q stores its content, <b>W-TS(Q<sub>k</sub>)</b> (TS of the transaction that created it) and <b>R-TS(Q<sub>k</sub>)</b> (largest TS that read it). For transaction Ti, let Q<sub>k</sub> be the version with the largest W-TS ≤ TS(Ti).")
+ table(["Ti wants to", "Rule"],
  ["<b>read(Q)</b>", "Return Q<sub>k</sub>. <b>Never rejected.</b> Set R-TS(Q<sub>k</sub>) = max(R-TS, TS(Ti))"],
  ["<b>write(Q)</b>", "If TS(Ti) &lt; R-TS(Q<sub>k</sub>): roll back Ti (a younger transaction already read Q<sub>k</sub> and should have seen Ti's write). If TS(Ti) = W-TS(Q<sub>k</sub>): overwrite Q<sub>k</sub>. Otherwise: create a new version"])
+ example("TS(T1) = 10, TS(T2) = 20, TS(T3) = 30. A has one version A<sub>0</sub> (W-TS 0).<br>"
          "1. r2(A): reads A<sub>0</sub>; R-TS(A<sub>0</sub>) = 20.<br>"
          "2. w1(A): newest version with W-TS ≤ 10 is A<sub>0</sub>, and 10 &lt; R-TS 20 → <b>T1 rolled back</b> (T2 already read the value T1 would have replaced).<br>"
          "3. w3(A): 30 ≥ R-TS 20 → creates <b>A<sub>30</sub></b>.<br>"
          "4. r2(A) again: newest version with W-TS ≤ 20 is still A<sub>0</sub>, so T2 reads <b>A<sub>0</sub></b>, not A<sub>30</sub>. "
          "Under basic TO this read would be rejected (20 &lt; W-TS 30); under MVCC it succeeds.")
+ ul("Old versions that no active transaction can need are deleted by <b>garbage collection</b> (PostgreSQL calls it VACUUM).",
     "<b>Multiversion 2PL</b>: update transactions use strict 2PL; read-only transactions read a snapshot without locks.",
     "Cost: extra storage for versions and the work of cleaning them up.")
+ h("Snapshot isolation (SI)")
+ ul("Each transaction reads from a <b>snapshot</b> of the committed database as of its start. It never sees other transactions' later changes.",
     "Writes are kept private until commit. At commit, if another transaction that ran at the same time has already committed a write to the <b>same item</b>, this one is aborted (<b>first committer wins</b>). This prevents lost updates.",
     "SI prevents dirty reads, unrepeatable reads and lost updates, and in practice most phantoms. But it is <b>not serializable</b>: it allows <b>write skew</b>.")
+ h("Write skew")
+ p("Rule: at least one doctor must be on call. Alice and Bob are both on call.")
+ table(["Step", "T1 (Alice)", "T2 (Bob)"],
  ["1", "Count on-call doctors → 2", ""],
  ["2", "", "Count on-call doctors → 2"],
  ["3", "Set Alice off-call", ""],
  ["4", "", "Set Bob off-call"],
  ["5", "Commit", "Commit"])
+ p("Each read 2 from its own snapshot, so each thought it was safe. They wrote <b>different</b> rows, so 'first committer wins' did not stop them. Now nobody is on call. No serial order gives this result.")
+ ul("Fixes: lock the rows read with SELECT … FOR UPDATE, or use <b>Serializable Snapshot Isolation (SSI)</b>, which PostgreSQL uses for its Serializable level (from version 9.1).",
     "Oracle's 'SERIALIZABLE' level is snapshot isolation, so it can show write skew.")
+ trap("MVCC: reads <b>never wait and are never rejected</b> (in multiversion TO only writes can be rejected). Snapshot isolation ≠ serializable: the anomaly it allows is <b>write skew</b> (two transactions read overlapping data and write <b>different</b> items).")
)),

S("d-ccsum", "Comparing Concurrency-Control Protocols", (
plain("One table to revise all protocols. 'Strict' means the schedules produced are strict (so cascadeless and recoverable).")
+ table(["Protocol", "Conflict serializable", "Deadlock possible", "Starvation possible", "Cascadeless / strict", "Conflicts handled by"],
  ["Basic 2PL", "Yes", "Yes", "Yes", "No", "Waiting"],
  ["Conservative 2PL", "Yes", "<b>No</b>", "Yes", "No", "Waiting (before start)"],
  ["Strict 2PL", "Yes", "Yes", "Yes", "<b>Yes</b>", "Waiting"],
  ["Rigorous 2PL", "Yes (commit order)", "Yes", "Yes", "Yes", "Waiting"],
  ["Tree protocol", "Yes", "<b>No</b>", "Possible", "No", "Waiting"],
  ["Basic timestamp ordering", "Yes", "<b>No</b>", "Yes", "No", "Rollback"],
  ["Strict timestamp ordering", "Yes", "No", "Yes", "Yes", "Rollback + waiting for older writers"],
  ["TO + Thomas's write rule", "View serializable (not always conflict)", "No", "Yes", "No", "Rollback / ignore write"],
  ["Validation (optimistic)", "Yes", "No", "Yes (long transactions)", "Yes", "Rollback at validation"],
  ["Multiversion TO", "Yes", "No", "Yes", "No (needs extra rule)", "Rollback of writers only"],
  ["Snapshot isolation", "<b>No</b> (write skew)", "Readers never wait; writers can", "Possible (repeated aborts)", "Yes", "First committer wins"])
+ trap("Deadlock-free protocols: conservative 2PL, tree protocol, every timestamp scheme, validation, wait-die and wound-wait. Not deadlock-free: basic, strict and rigorous 2PL. The only common protocol that is <b>not</b> serializable is snapshot isolation.")
)),
]

REC_PART = "Part 9 — Recovery"
REC_NAV = "Recovery"

REC_SECTIONS = [

S("d-rec", "Failures, Storage Types and the Log", (
plain("Recovery makes sure that after any failure, committed transactions are kept (<b>durability</b>) and uncommitted ones leave no trace (<b>atomicity</b>).")
+ h("Types of failure")
+ table(["Failure", "Cause", "What is lost", "Recovery action"],
  ["<b>Transaction failure</b>", "Logical error (bad input, constraint broken) or system error (deadlock victim)", "Only that transaction's work", "Undo that transaction using the log"],
  ["<b>System crash</b>", "Power cut, OS or DBMS bug", "Main memory (buffers); the disk is safe (<b>fail-stop</b> assumption)", "Undo uncommitted and redo committed transactions"],
  ["<b>Disk (media) failure</b>", "Head crash, disk damage", "Data on that disk", "Restore a <b>backup</b> and replay the archived log ([[d-backup]])"])
+ h("Types of storage")
+ table(["Storage", "Survives a crash?", "Examples"],
  ["<b>Volatile</b>", "No", "Main memory, cache"],
  ["<b>Non-volatile</b>", "Yes, but can fail (disk crash)", "Disk, SSD, tape"],
  ["<b>Stable</b>", "Assumed never lost", "Built by keeping copies on several disks / sites (RAID, remote copies). The log is kept here"])
+ p("Data moves between disk and memory in <b>blocks</b>: input(B) reads a block from disk into the buffer; output(B) writes it back. A transaction's write(X) changes only the buffer; the block reaches disk later. That gap is why recovery is needed.")
+ h("The log")
+ plain("The <b>log</b> (journal) is a file on stable storage that records every change, in order. It is written <b>sequentially</b> (append only), which is fast.")
+ table(["Log record", "Meaning"],
  ["&lt;Ti start&gt;", "Ti has begun"],
  ["&lt;Ti, X, V1, V2&gt;", "Ti changed X from the <b>old value</b> V1 (before image, for undo) to the <b>new value</b> V2 (after image, for redo)"],
  ["&lt;Ti commit&gt;", "Ti committed"],
  ["&lt;Ti abort&gt;", "Ti aborted and its rollback is finished"],
  ["&lt;checkpoint L&gt;", "A checkpoint; L lists the transactions active at that moment"],
  ["&lt;Ti, X, V1&gt; (redo-only record)", "Written while <b>undoing</b> Ti: X was set back to V1. Also called a compensation record"])
+ ul("A transaction is <b>committed</b> at the moment its &lt;Ti commit&gt; record reaches stable storage, not when its data pages reach disk.",
     "<b>undo(Ti)</b>: restore old values, going <b>backwards</b> through the log. <b>redo(Ti)</b>: re-apply new values, going <b>forwards</b>. Both are <b>idempotent</b>: running them twice gives the same result, so a crash during recovery is harmless.",
     "<b>Group commit</b>: several transactions' commit records are flushed in one disk write, to save I/O.",
     "Rolling back a single transaction during normal work: scan the log backwards; for each &lt;Ti, X, V1, V2&gt; write V1 back into X and log &lt;Ti, X, V1&gt;; at &lt;Ti start&gt; write &lt;Ti abort&gt;.")
+ trap("Commit happens when the <b>commit log record</b> is on stable storage. Undo uses the <b>old</b> value and runs <b>backwards</b>; redo uses the <b>new</b> value and runs <b>forwards</b>. Disk failure needs a backup; system crash needs only the log.")
)),

S("d-wal", "Write-Ahead Logging, Deferred vs Immediate Update, Steal and Force", (
plain("<b>Write-ahead logging (WAL)</b>: a log record must reach stable storage <b>before</b> the data page it describes is written to disk, and all of a transaction's log records (including commit) must be on disk before it is declared committed.",
      "Why: if a changed page reached disk first and the system crashed before the log record, we would have a change on disk with no old value to undo it.",
      analogy="A shopkeeper first writes the sale in the ledger, then hands over the goods. If something goes wrong, the ledger tells exactly what to reverse.")
+ h("Two update strategies")
+ table(["", "Deferred update", "Immediate update"],
  ["When the database is changed", "Only <b>after commit</b> (changes are kept in the log until then)", "Any time <b>before commit</b> (after the log record)"],
  ["Log needs", "Only new values", "Old and new values"],
  ["After a crash", "<b>Redo</b> committed transactions; ignore uncommitted ones", "<b>Undo</b> uncommitted and <b>redo</b> committed transactions"],
  ["Name", "<b>NO-UNDO / REDO</b>", "<b>UNDO / REDO</b>"])
+ h("Worked example (textbook style)")
+ p("A = 1000, B = 2000, C = 700. T0 moves 50 from A to B. T1 then takes 100 from C. T0 runs before T1.")
+ table(["Crash happens just after", "Deferred update: action", "Immediate update: action"],
  ["&lt;T0, B, 2000, 2050&gt; (T0 not committed)", "Nothing (T0 never touched the database). A = 1000, B = 2000", "<b>Undo T0</b>: B = 2000, A = 1000"],
  ["&lt;T1, C, 700, 600&gt; (T0 committed, T1 not)", "<b>Redo T0</b>: A = 950, B = 2050. Ignore T1", "<b>Undo T1</b>: C = 700; <b>redo T0</b>: A = 950, B = 2050"],
  ["&lt;T1 commit&gt;", "<b>Redo T0 and T1</b>", "<b>Redo T0 and T1</b>: A = 950, B = 2050, C = 600"])
+ p("Order of passes in immediate update: the classic method does <b>undo first (backwards), then redo (forwards)</b>. Modern methods (Silberschatz's later editions, ARIES) <b>redo everything first ('repeat history'), then undo</b> the incomplete transactions. Either way: undo backwards, redo forwards.")
+ h("Buffer policies: steal and force")
+ table(["Policy", "Meaning", "Consequence"],
  ["<b>Steal</b>", "Pages changed by an <b>uncommitted</b> transaction may be written to disk (to free buffer space)", "Needs <b>UNDO</b>"],
  ["No-steal", "They may not", "No undo needed, but needs a huge buffer"],
  ["<b>Force</b>", "All changed pages are written to disk <b>at commit</b>", "No redo needed (but slow commits: many random writes)"],
  ["<b>No-force</b>", "They need not be", "Needs <b>REDO</b>"])
+ table(["", "<b>Force</b>", "<b>No-force</b>"],
  ["<b>No-steal</b>", "No undo, no redo (simplest, slowest; not practical)", "Redo only (like deferred update)"],
  ["<b>Steal</b>", "Undo only", "<b>Undo and redo</b> (fastest; used by ARIES and real systems)"])
+ p("Real systems use <b>steal + no-force</b> (fast), so they need both undo and redo. ARIES works this way ([[d-aries]]).")
+ trap("Deferred update needs <b>no undo</b>. Immediate update needs <b>both</b>. Steal → undo; no-force → redo. Under WAL, the <b>log</b> is written <b>first</b>, then the data. Shadow paging ([[d-shadow]]) needs neither undo nor redo.")
)),

S("d-ckpt", "Checkpoints and Crash Recovery with Undo/Redo Lists", (
plain("Without checkpoints, recovery would have to scan the whole log from the beginning, and would redo work that is already safely on disk. A <b>checkpoint</b> forces all log records and dirty pages to disk and writes &lt;checkpoint L&gt;. After a crash, only transactions that were active at the last checkpoint, or started after it, need attention.",
      analogy="A video game save point. After a crash you restart from the last save, not from level 1.")
+ h("Taking a (simple) checkpoint")
+ ol("Stop accepting new updates for a moment.",
     "Write all log records in memory to stable storage.",
     "Write all modified buffer blocks to disk.",
     "Write &lt;checkpoint L&gt; to the log, where L = list of active transactions.",
     "Resume. (A <b>fuzzy</b> checkpoint avoids the pause; see [[d-aries]].)")
+ h("Recovery rule after a crash (immediate update, with checkpoint)")
+ ul("Committed <b>before</b> the checkpoint → <b>nothing to do</b> (already on disk).",
     "Committed <b>after</b> the checkpoint, before the crash (whether started before or after it) → <b>REDO</b>.",
     "<b>No commit</b> record before the crash → <b>UNDO</b>.")
+ h("Building the lists mechanically")
+ ol("Find the last &lt;checkpoint L&gt;. Start with <b>undo-list = L</b>, <b>redo-list = empty</b>.",
     "Scan <b>forward</b> from the checkpoint to the end of the log.",
     "On &lt;Ti start&gt;: add Ti to the undo-list.",
     "On &lt;Ti commit&gt;: move Ti from the undo-list to the redo-list.",
     "On &lt;Ti abort&gt;: Ti's rollback already finished and was logged; remove it from the undo-list (in the 'repeat history' method its compensation records are simply redone).",
     "Undo the undo-list going <b>backwards</b> (possibly past the checkpoint, to each transaction's &lt;Ti start&gt;); redo the redo-list going <b>forwards</b> from the checkpoint.")
+ example("Log: &lt;T1 start&gt; &lt;T1, A, 100, 150&gt; &lt;T1 commit&gt; &lt;T2 start&gt; &lt;T2, B, 200, 250&gt; <b>&lt;checkpoint {T2}&gt;</b> &lt;T3 start&gt; &lt;T3, C, 300, 350&gt; &lt;T2 commit&gt; &lt;T4 start&gt; &lt;T4, D, 400, 450&gt; &lt;T3 commit&gt; — <b>crash</b>. "
          "T1: committed before the checkpoint → ignore. T2 and T3: committed after it → <b>redo list {T2, T3}</b>, so B = 250, C = 350. T4: no commit → <b>undo list {T4}</b>, so D goes back to 400. "
          "With <b>deferred</b> update, T4 never touched the database, so it is simply ignored.")
+ h("Five-transaction timeline")
+ table(["Transaction", "Started", "Committed", "Action"],
  ["T1", "Before checkpoint", "Before checkpoint", "<b>Ignore</b>"],
  ["T2", "Before checkpoint", "After checkpoint, before crash", "<b>Redo</b>"],
  ["T3", "After checkpoint", "Before crash", "<b>Redo</b>"],
  ["T4", "Before checkpoint", "Never", "<b>Undo</b> (its undo goes back past the checkpoint)"],
  ["T5", "After checkpoint", "Never", "<b>Undo</b>"])
+ example("Log after the checkpoint &lt;checkpoint {T4, T5}&gt;: &lt;T6 start&gt; &lt;T4 commit&gt; &lt;T7 start&gt; &lt;T6, X, 5, 9&gt; &lt;T5, Y, 1, 2&gt; &lt;T7 commit&gt; — crash.<br>"
          "Start: undo = {T4, T5}, redo = {}. &lt;T6 start&gt;: undo = {T4, T5, T6}. &lt;T4 commit&gt;: undo = {T5, T6}, redo = {T4}. &lt;T7 start&gt;: undo = {T5, T6, T7}. &lt;T7 commit&gt;: undo = {T5, T6}, redo = {T4, T7}.<br>"
          "<b>Undo list {T5, T6}</b> (Y back to 1, X back to 5); <b>redo list {T4, T7}</b>.", label="Worked example: build the lists")
+ trap("Transactions committed <b>before</b> the checkpoint need nothing. A transaction that <b>started</b> before the checkpoint and committed after it is <b>redone</b>, not ignored. Undo goes <b>backwards</b> through the log and may go back past the checkpoint; redo goes <b>forwards</b>. Redoing an already-applied change is harmless (idempotent).")
)),

S("d-shadow", "Shadow Paging", (
plain("Shadow paging is a recovery method <b>without a log</b> (for a single transaction at a time). Instead of changing pages in place, it writes changed pages to new places and switches over in one step at commit.",
      analogy="Instead of editing your only copy of an essay, you write a fresh draft. When it is finished you throw away the old one; if you give up, you throw away the draft. You always have one complete version.")
+ ul("Keeps two page tables: the <b>shadow</b> page table (never changed during the transaction, kept on disk) and the <b>current</b> page table (in memory).",
     "A changed page is written to a <b>new</b> location, and only the current table points to it.",
     "<b>Commit</b> = write the current page table to disk, then atomically switch the database pointer from the shadow table to the current table (one disk write). <b>Abort</b> = throw the current table away.",
     "Needs <b>no undo and no redo</b>, and in a single-user setting no log.",
     "Drawbacks: commit overhead (the whole page table must be written), <b>data fragmentation</b> (related pages scatter), <b>garbage collection</b> of old pages, and difficulty with concurrent transactions.")
+ example("Page table before: page 1 → block 10, page 2 → block 20. Transaction changes page 2: it writes the new page to block 35; current table: 1 → 10, 2 → 35; shadow table still 1 → 10, 2 → 20.<br>"
          "<b>Crash before commit</b>: the database pointer still points to the shadow table, so page 2 is block 20 (old value). Nothing to undo.<br>"
          "<b>Commit</b>: the pointer switches to the current table; block 20 becomes garbage.")
+ trap("Shadow paging = <b>no-undo / no-redo</b>. Its commit is a single atomic pointer switch. It is rarely used in big multi-user databases because of fragmentation and garbage collection (used in some small systems; the idea is used in copy-on-write file systems).")
)),

S("d-aries", "ARIES Recovery Algorithm", (
plain("<b>ARIES</b> (Algorithms for Recovery and Isolation Exploiting Semantics, IBM) is the recovery method used by DB2, SQL Server and many others. It uses <b>WAL</b> with <b>steal / no-force</b> and has three passes: <b>Analysis, Redo, Undo</b>.",
      "Its three big ideas: (1) <b>repeat history</b> during redo (redo every change, even by losers), (2) log the undo actions with <b>CLRs</b>, (3) use <b>LSNs</b> to know exactly what is on disk.")
+ h("Vocabulary")
+ table(["Term", "Meaning"],
  ["<b>LSN</b> (log sequence number)", "A unique, increasing number for each log record"],
  ["<b>prevLSN</b>", "Stored in each log record: the LSN of the previous record of the <b>same</b> transaction (a backward chain per transaction)"],
  ["<b>pageLSN</b>", "Stored in each data page: the LSN of the latest change applied to that page"],
  ["<b>flushedLSN</b>", "Highest LSN already on stable storage. WAL rule: a page may go to disk only if pageLSN ≤ flushedLSN"],
  ["<b>Transaction table</b>", "One row per active transaction: its <b>lastLSN</b> and status (running / committing)"],
  ["<b>Dirty page table (DPT)</b>", "One row per dirty page in the buffer: its <b>recLSN</b> = LSN of the first record that made it dirty"],
  ["<b>CLR</b> (compensation log record)", "Written when a change is undone. Has <b>undoNextLSN</b> = the next record of that transaction still to undo. CLRs are redone but <b>never undone</b>"],
  ["<b>Fuzzy checkpoint</b>", "Write &lt;begin_checkpoint&gt;, then &lt;end_checkpoint&gt; containing the transaction table and DPT. No pages are forced and work does not stop"])
+ h("The three passes")
+ table(["Pass", "Direction", "What it does"],
  ["<b>Analysis</b>", "Forward from the last checkpoint", "Rebuilds the transaction table and DPT. Finds the <b>losers</b> (no commit/end) and the <b>redo start point</b> = smallest recLSN in the DPT"],
  ["<b>Redo</b>", "Forward from the smallest recLSN", "Repeats history: reapplies every update and CLR, unless the change is surely already on disk"],
  ["<b>Undo</b>", "Backward", "Rolls back the losers, latest change first, writing a CLR for each undone change"])
+ p("In the redo pass, a logged change to page P with number LSN is <b>skipped</b> if: P is not in the DPT, or recLSN(P) &gt; LSN, or pageLSN(P) on disk ≥ LSN. Otherwise it is redone and pageLSN(P) is set to LSN.")
+ h("Worked example")
+ table(["LSN", "Log record", "prevLSN"],
  ["10", "T1 updates P1", "—"], ["20", "T2 updates P2", "—"], ["30", "begin_checkpoint", ""],
  ["40", "end_checkpoint: TT = {T1: 10, T2: 20}; DPT = {P1: 10, P2: 20}", ""],
  ["50", "T1 updates P3", "10"], ["60", "T2 commit", "20"], ["70", "T2 end", "60"],
  ["80", "T3 updates P1", "—"], ["90", "T1 updates P2", "50"], ["—", "<b>CRASH</b>. On disk: P1 has pageLSN 10 (it was flushed after the checkpoint); P2 and P3 were never written", ""])
+ example("<b>Analysis</b> (start at the checkpoint's tables): LSN 50 → T1 lastLSN = 50, add P3 to DPT with recLSN 50. LSN 60 → T2 committing. LSN 70 → remove T2. LSN 80 → add T3 (lastLSN 80); P1 is already in DPT. LSN 90 → T1 lastLSN = 90.<br>"
          "Result: transaction table = {T1: 90, T3: 80} (both <b>losers</b>); DPT = {P1: 10, P2: 20, P3: 50}. Redo starts at <b>min recLSN = 10</b>.<br>"
          "<b>Redo</b>: LSN 10 on P1: pageLSN on disk is 10 ≥ 10 → <b>skip</b> (already on disk). LSN 20 on P2 → redo. LSN 50 on P3 → redo. LSN 80 on P1 → 10 &lt; 80 → redo. LSN 90 on P2 → redo. (Losers' changes are redone too: repeating history.)<br>"
          "<b>Undo</b>: to-undo = {90, 80}. Undo 90 (T1, P2) → write CLR 100 with undoNextLSN 50. Undo 80 (T3, P1) → CLR 110, undoNextLSN none → write T3 end (LSN 120). Undo 50 (T1, P3) → CLR 130, undoNextLSN 10. Undo 10 (T1, P1) → CLR 140, undoNextLSN none → write T1 end (LSN 150). Recovery done.", label="Worked example: ARIES")
+ ul("If the system crashes <b>again during undo</b>, the next recovery redoes the CLRs and, thanks to undoNextLSN, continues undoing from where it stopped. No change is undone twice.",
     "Why redo the losers too? It brings every page to the exact state at the crash, so undo can work with simple, logical 'reverse this change' steps.",
     "ARIES supports fine-grained (row-level) locking, partial rollbacks (savepoints) and fuzzy checkpoints.")
+ trap("ARIES order: <b>Analysis → Redo → Undo</b>. Redo starts at the <b>smallest recLSN</b> in the dirty page table, which can be <b>before</b> the checkpoint. Redo repeats history for <b>all</b> transactions, losers included. CLRs are never undone. pageLSN is in the <b>page</b>; prevLSN is in the <b>log record</b>; recLSN is in the <b>dirty page table</b>.")
)),

S("d-backup", "Media Recovery, Backups, RPO and RTO", (
plain("A disk failure destroys the data itself, so the log alone is not enough. We need a <b>backup</b> (archival dump) of the database plus the <b>archived log</b> of everything since the backup.",
      analogy="Photocopy your important papers every Sunday, and keep a diary of every change during the week. If the house floods, rebuild from the photocopy and the diary.")
+ h("Media recovery steps")
+ ol("Replace the damaged disk.",
     "Restore the most recent <b>full backup</b> (and any incremental or differential backups after it).",
     "<b>Redo</b> the archived log forward from the backup point, for committed transactions (roll forward).",
     "Undo transactions that were incomplete at the moment of failure.")
+ h("Backups")
+ table(["Backup", "Copies", "Backup size / time", "Restore needs"],
  ["<b>Full</b>", "The whole database", "Largest, slowest", "Just this one"],
  ["<b>Incremental</b>", "Changes since the last backup of <b>any</b> kind", "Smallest, fastest", "Last full + <b>every</b> incremental after it, in order (slowest restore)"],
  ["<b>Differential</b>", "Changes since the last <b>full</b> backup", "Grows each day", "Last full + the <b>latest</b> differential only"],
  ["Hot / online backup", "Taken while the database is running", "—", "Needs the log to fix up changes made during the copy (a 'fuzzy dump')"],
  ["Cold / offline backup", "Taken with the database shut down", "—", "Consistent by itself"])
+ example("Full backup on Sunday night. Crash on Friday morning.<br>"
          "With <b>incrementals</b> each night Mon–Thu: restore Sunday full + Mon + Tue + Wed + Thu incrementals (5 restores), then replay the log for Friday.<br>"
          "With <b>differentials</b> each night Mon–Thu: restore Sunday full + Thursday's differential (2 restores), then replay the log.")
+ h("RPO and RTO")
+ table(["Term", "Question it answers", "Example"],
  ["<b>RPO</b> (Recovery Point Objective)", "How much data (measured in time) can we afford to <b>lose</b>?", "RPO = 15 minutes → back up or ship logs at least every 15 minutes"],
  ["<b>RTO</b> (Recovery Time Objective)", "How long can the system be <b>down</b>?", "RTO = 1 hour → service must be back within an hour"])
+ ul("Smaller RPO → more frequent backups or continuous log shipping. Smaller RTO → hot standby or ready-to-use replicas.",
     "<b>Remote backup / standby</b>: a second site receives the log continuously and can take over if the main site fails. <b>Hot spare</b>: takes over almost at once; <b>warm/cold</b>: take longer.",
     "<b>Point-in-time recovery</b>: restore a backup and replay the log only up to a chosen moment (e.g. just before someone dropped a table).",
     "<b>RAID</b> protects against a disk failure but <b>not</b> against deleting data by mistake; it is not a backup.")
+ trap("Incremental = since the last backup of <b>any</b> type (small backups, long restore). Differential = since the last <b>full</b> backup (bigger backups, quick restore). RPO = data loss you can tolerate; RTO = downtime you can tolerate.")
)),
]
