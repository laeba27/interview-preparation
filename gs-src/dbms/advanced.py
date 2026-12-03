from h import S, plain, key, trap, note, h, p, ul, ol, table, example, code

PART = "Part 10 — Distributed, NoSQL and Security"
NAV = "Distributed, NoSQL, Security"

SECTIONS = [

S("d-dist", "Distributed Databases: Architecture, Transparency, Fragmentation and Allocation", (
plain("A <b>distributed database</b> is one logical database whose data is stored at several <b>sites</b> (computers) joined by a network. A <b>DDBMS</b> (distributed DBMS) is the software that manages it. To the user it should look like a single database. Hiding the distribution is called <b>transparency</b>.",
      "Why distribute at all? Banks, railways and companies already work from many places. Keeping each branch's data near that branch makes local work fast, and the business keeps running when one site goes down.",
      analogy="A library chain with branches in many cities. Each branch keeps the books its readers use most, but the central catalogue lets you search all branches as if they were one big library.")
+ h("Kinds of distributed database")
+ table(["Kind", "Meaning", "Example"],
  ["<b>Homogeneous</b>", "Every site runs the <b>same</b> DBMS and the same schema. Easy to manage", "All branches of a bank run the same Oracle setup"],
  ["<b>Heterogeneous</b>", "Sites run <b>different</b> DBMSs or data models, joined by middleware (gateways)", "One site on Oracle, one on MySQL, one on MongoDB"],
  ["<b>Federated / multidatabase</b>", "Independent, <b>autonomous</b> databases that agree to share some data through a common (global) schema", "Hospitals sharing patient records but each running its own system"])
+ ul("Architectures: <b>client–server</b> (clients send queries to server sites), <b>peer-to-peer</b> (every site is both client and server) and <b>multidatabase</b>.",
     "<b>Autonomy</b>: how far a site can act on its own — design autonomy, communication autonomy and execution autonomy.",
     "Advantages: local autonomy, reliability and availability (one site failing does not stop the others), faster local access, easier growth (add a site).",
     "Disadvantages: complexity, cost, harder concurrency control and recovery, security over the network, harder database design (what to put where).")
+ h("Transparency types")
+ table(["Transparency", "The user need not know …"],
  ["<b>Fragmentation</b>", "that a table is split into pieces. This is the <b>highest</b> level"],
  ["<b>Location</b> (network)", "at which site a piece is stored"],
  ["<b>Replication</b>", "that several copies exist, or which copy is used"],
  ["Local mapping", "the local name or format at each site. The <b>lowest</b> level: the user must name fragments and sites"],
  ["Naming", "the internal names: every object still has one unique name across the system"],
  ["Transaction / failure", "that a transaction runs at many sites, or that a site has failed and recovered"],
  ["Performance / heterogeneity", "how the query is planned, or that sites run different DBMSs"])
+ p("<b>C. J. Date's 12 rules</b> (1987) for distributed databases start from one 'fundamental principle': to the user, a distributed system should look exactly like a non-distributed one. The rules include local autonomy, no reliance on a central site, continuous operation, location, fragmentation and replication independence, distributed query processing, distributed transaction management, and hardware, OS, network and DBMS independence.")
+ h("Fragmentation")
+ plain("<b>Fragmentation</b> means splitting a table into smaller pieces (fragments) and storing each piece where it is used most. The unit of distribution becomes the fragment, not the whole table.")
+ table(["Type", "How the table is split", "Rebuilt by", "Example"],
  ["<b>Horizontal</b>", "By <b>rows</b>, using selection σ", "<b>UNION</b> of the fragments", "Delhi customers at Delhi, Mumbai customers at Mumbai"],
  ["<b>Derived horizontal</b>", "Rows of a child table split to <b>follow</b> the split of its parent, using a <b>semi-join</b>", "UNION", "Split ORDERS so each order goes to the site of its customer"],
  ["<b>Vertical</b>", "By <b>columns</b>, using projection π. Each fragment must keep the <b>primary key</b>", "<b>JOIN</b> on the key", "Salary columns at HR, contact columns at Sales"],
  ["<b>Mixed</b> (hybrid)", "Horizontal then vertical, or the other way", "Joins and unions in the reverse order", "Delhi employees' salary columns only"])
+ example("EMP(Eid, Name, City, Salary). "
          "<b>Horizontal</b>: EMP<sub>1</sub> = σ<sub>City='Delhi'</sub>(EMP), EMP<sub>2</sub> = σ<sub>City='Mumbai'</sub>(EMP), EMP<sub>3</sub> = σ<sub>City≠'Delhi' ∧ City≠'Mumbai'</sub>(EMP). Then EMP = EMP<sub>1</sub> ∪ EMP<sub>2</sub> ∪ EMP<sub>3</sub>. Without EMP<sub>3</sub>, an employee in Pune would be in no fragment and completeness would fail. "
          "<b>Vertical</b>: V<sub>1</sub> = π<sub>Eid, Name, City</sub>(EMP), V<sub>2</sub> = π<sub>Eid, Salary</sub>(EMP). Then EMP = V<sub>1</sub> ⋈ V<sub>2</sub> (join on Eid). "
          "<b>Derived</b>: if ORDERS(Oid, Eid, Amount) must follow EMP, then ORD<sub>1</sub> = ORDERS ⋉ EMP<sub>1</sub>, ORD<sub>2</sub> = ORDERS ⋉ EMP<sub>2</sub>, and so on.", label="Worked example: fragmenting EMP")
+ h("Correctness rules for fragmentation")
+ table(["Rule", "Meaning", "Horizontal", "Vertical"],
  ["<b>Completeness</b>", "No data is lost: every row (or column) is in at least one fragment", "Every row satisfies some fragment's condition", "Every column is in some fragment"],
  ["<b>Reconstruction</b>", "The original table can be rebuilt exactly", "R = R<sub>1</sub> ∪ R<sub>2</sub> ∪ … ", "R = R<sub>1</sub> ⋈ R<sub>2</sub> ⋈ … (lossless, because of the key)"],
  ["<b>Disjointness</b>", "No unnecessary overlap", "No row in two fragments", "Only the key is repeated; other columns appear once"])
+ p("Horizontal fragments are usually defined with <b>minterm predicates</b>: every combination of simple conditions (like City = 'Delhi' and Salary &gt; 50,000, with each either true or false). Minterms never overlap, so the fragments are disjoint and complete.")
+ h("Allocation and replication")
+ table(["Allocation", "Meaning", "Reads", "Updates"],
  ["<b>Non-redundant</b> (partitioned)", "Each fragment stored at exactly one site", "Slow if the data is remote", "Fast — only one copy to change"],
  ["<b>Full replication</b>", "A copy of the whole database at every site", "Fastest, most available", "Slowest — every copy must change"],
  ["<b>Partial replication</b>", "Some fragments copied at some sites", "In between", "In between"])
+ p("Allocation is chosen by cost: how often each site reads and writes each fragment, storage cost, network cost and the needed availability. The <b>rule of thumb</b>: replicate data that is read often and changed rarely.")
+ trap("Horizontal = rows = σ = rebuilt by <b>UNION</b>. Vertical = columns = π = rebuilt by <b>JOIN</b>, and every vertical fragment needs the key. Derived horizontal fragmentation uses a <b>semi-join</b>. The <b>highest</b> transparency is fragmentation transparency; the lowest is local mapping transparency.")
)),

S("d-dqp", "Distributed Query Processing and the Semi-join", (
plain("In a single database, the cost of a query is mostly <b>disk reads</b>. In a distributed database, the biggest cost is usually the <b>data sent over the network</b>. So the optimiser tries to move as few bytes as possible.",
      analogy="If two offices must compare lists, it is cheaper to post only the list of names than the full files. That is the semi-join idea.")
+ h("Steps")
+ ol("<b>Query decomposition</b>: turn SQL into relational algebra on the global tables and simplify it.",
     "<b>Data localisation</b>: replace each global table by its fragments (for example EMP becomes EMP<sub>1</sub> ∪ EMP<sub>2</sub>) and drop fragments that cannot match (a query on Delhi needs only the Delhi fragment).",
     "<b>Global optimisation</b>: choose the join order and the sites, keeping network transfer low.",
     "<b>Local optimisation</b>: each site plans its own part as in a normal DBMS.")
+ h("The semi-join")
+ p("R ⋉ S (R <b>semi-join</b> S) keeps the rows of R that have a match in S, with only R's columns. It equals π<sub>attributes of R</sub>(R ⋈ S). See relational algebra in [[d-ra]].")
+ ol("Site 2 sends only the <b>join column</b> of S to site 1: π<sub>A</sub>(S).",
     "Site 1 computes R ⋉ π<sub>A</sub>(S) — only the rows of R that will join.",
     "Site 1 sends those reduced rows to site 2, where the full join is done.")
+ example("EMP is at site S1: 10,000 rows of 100 bytes (Dno is 4 bytes). DEPT is at site S2: 100 rows of 40 bytes. Query, asked at S2: full details of employees who work in departments located in Delhi. 10 departments are in Delhi and 1,000 employees work in them.<br>"
          "<b>Plan A</b> — send all of EMP to S2: 10,000 × 100 = <b>1,000,000 bytes</b>.<br>"
          "<b>Plan B</b> — send the 10 Delhi DEPT rows to S1 (10 × 40 = 400 bytes), join at S1, send the 1,000 result rows back. Each result row has 100 + 40 − 4 = 136 bytes (Dno is not repeated), so 1,000 × 136 = 136,000. Total = <b>136,400 bytes</b>.<br>"
          "<b>Plan C (semi-join)</b> — send only the 10 Delhi Dno values to S1 (10 × 4 = 40 bytes). S1 sends back the 1,000 matching EMP rows (1,000 × 100 = 100,000 bytes). S2 does the join. Total = <b>100,040 bytes</b>.<br>"
          "The semi-join plan is the cheapest: about 10% of Plan A.", label="Worked example: data transfer")
+ ul("A semi-join helps when the join column is small and <b>few rows match</b>. If nearly every row matches, it adds an extra round trip for nothing.",
     "The answer can be needed at a <b>third site</b>. Then also count the cost of shipping the final result there.",
     "Bloom-join: send a compact bit-array (a Bloom filter) of the join values instead of the values themselves.")
+ trap("Semi-join is <b>not</b> symmetric: R ⋉ S ≠ S ⋉ R. It returns only the columns of the <b>left</b> table. Distributed optimisers minimise <b>network transfer</b>, not just disk I/O.")
)),

S("d-2pc", "Distributed Transactions: 2PC, 3PC, Concurrency and Deadlock", (
plain("A transaction that changes data at several sites must commit at <b>all</b> of them or at <b>none</b> (atomicity across sites). One site is the <b>coordinator</b> (usually the site where the transaction started); the others are <b>participants</b> (cohorts). Each site keeps its own log, as in [[d-rec]].",
      analogy="A wedding: the priest (coordinator) first asks both people 'Do you agree?'. Only if both say yes does the priest declare them married. If either says no, there is no wedding.")
+ h("Two-Phase Commit (2PC): message flow")
+ ol("<b>Phase 1 — Prepare (voting)</b>: the coordinator writes &lt;prepare T&gt; to its log and sends <b>PREPARE</b> to every participant.",
     "Each participant decides. If it can commit, it force-writes &lt;ready T&gt; to stable storage and votes <b>YES</b> (READY). Otherwise it writes &lt;no T&gt; and votes <b>NO</b>. After voting YES, a participant can no longer abort on its own.",
     "<b>Phase 2 — Decision</b>: if <b>all</b> votes are YES, the coordinator force-writes &lt;commit T&gt; — this is the <b>commit point</b> — and sends <b>COMMIT</b>. If <b>any</b> vote is NO, or a vote does not arrive in time, it writes &lt;abort T&gt; and sends <b>ABORT</b>.",
     "Each participant commits or aborts, writes that to its log, and sends an <b>ACK</b>. When all ACKs arrive, the coordinator writes &lt;end T&gt;.")
+ example("With n participants, 2PC sends n PREPARE + n votes + n decisions + n ACKs = <b>4n messages</b> (3n if the final ACKs are not counted). With a coordinator and 4 participants: 4 × 4 = <b>16 messages</b>.", label="Worked example: message count")
+ h("Failures in 2PC")
+ table(["What a recovering participant finds in its log", "What it does"],
  ["&lt;commit T&gt;", "Redo T"],
  ["&lt;abort T&gt;", "Undo T"],
  ["&lt;ready T&gt; only", "It is <b>in doubt</b>: it must ask the coordinator (or other sites) what was decided"],
  ["Nothing about T", "It never voted, so the coordinator must have aborted: undo T"])
+ ul("If the <b>coordinator</b> fails, the participants look at each other: if any has &lt;commit T&gt;, all commit; if any has &lt;abort T&gt; or has not voted YES, all abort.",
     "<b>Blocking problem</b>: if every live participant has only &lt;ready T&gt;, nobody knows the decision. They must <b>wait</b> for the coordinator to recover, still <b>holding their locks</b>. Other transactions that need those rows are stuck too.",
     "Optimisations: <b>presumed abort</b> (no record means abort, so fewer forced log writes) and presumed commit.")
+ h("Three-Phase Commit (3PC)")
+ ol("<b>CanCommit</b>: as in phase 1 of 2PC — ask and collect votes.",
     "<b>PreCommit</b>: if all said YES, the coordinator sends PRE-COMMIT; participants acknowledge. Now every site knows the decision will be commit.",
     "<b>DoCommit</b>: the coordinator sends COMMIT; participants commit.")
+ p("Because no site can be 'ready' without others also knowing the outcome, the surviving sites can elect a new coordinator and finish. So 3PC is <b>non-blocking</b> when sites fail, <b>if there is no network partition</b> and messages arrive in bounded time. The cost is an extra round of messages, so real systems mostly use 2PC (or consensus protocols like Paxos and Raft).")
+ table(["", "2PC", "3PC"],
  ["Phases", "2 (prepare, commit)", "3 (can-commit, pre-commit, do-commit)"],
  ["Blocking?", "<b>Yes</b>, if the coordinator fails at the wrong time", "<b>No</b> under site failures (no partitions)"],
  ["Messages", "Fewer", "More (one more round)"],
  ["Used in practice", "Very widely (XA transactions)", "Rarely"])
+ h("Distributed concurrency control")
+ ul("<b>Single (central) lock manager</b>: one site grants all locks. Simple, but a bottleneck and a single point of failure.",
     "<b>Distributed lock manager</b>: each site manages locks on its own data.",
     "<b>Primary copy</b>: for each replicated item one copy is the primary; lock only that copy.",
     "<b>Majority protocol</b>: lock more than half of the n copies of an item before using it.",
     "<b>Biased protocol</b>: a shared (read) lock on <b>any one</b> copy, but an exclusive (write) lock on <b>all</b> copies. Good when reads are common.",
     "<b>Quorum consensus</b>: give read quorum Q<sub>r</sub> and write quorum Q<sub>w</sub> with <b>Q<sub>r</sub> + Q<sub>w</sub> &gt; S</b> and <b>2 × Q<sub>w</sub> &gt; S</b> (S = total copies or weight). This covers the majority and biased protocols as special cases (see the R + W &gt; N rule in [[d-cap]]).",
     "<b>Timestamps</b> must be unique across sites: use (local clock or counter, site id). Basic timestamp ordering then works as in [[d-ts]].")
+ h("Distributed deadlock")
+ plain("Each site has a <b>local wait-for graph</b>. A deadlock may form a cycle that crosses sites, so no single local graph shows it. The <b>global wait-for graph</b> is the union of all the local graphs.")
+ example("At site S1, T1 waits for T2 (T2 holds a lock on X at S1). At site S2, T2 waits for T1 (T1 holds a lock on Y at S2). Local graph S1: T1 → T2. Local graph S2: T2 → T1. Neither has a cycle, but the global graph T1 → T2 → T1 <b>is a cycle</b>: a distributed deadlock.", label="Worked example: global wait-for graph")
+ ul("<b>Centralised detection</b>: one site (the deadlock detector) collects the local graphs and looks for cycles. Message delays can make it report a cycle that no longer exists — a <b>false (phantom) deadlock</b>.",
     "<b>Hierarchical detection</b>: detectors arranged in a tree.",
     "<b>Distributed detection</b>: sites pass probe messages along wait-for edges (edge chasing, e.g. the Chandy–Misra–Haas algorithm); a probe returning to its sender means a cycle.",
     "<b>Prevention</b>: wait-die or wound-wait with global timestamps (see [[d-deadlock]]), or simple <b>timeouts</b>.")
+ trap("2PC is <b>blocking</b>; 3PC is non-blocking only if there are no network partitions. The commit point in 2PC is when the coordinator writes &lt;commit T&gt; to its log. A participant that voted YES <b>cannot</b> abort on its own. Local wait-for graphs without cycles do <b>not</b> prove there is no deadlock.")
)),

S("d-parallel", "Replication, Sharding and Parallel Database Architectures", (
plain("Big systems spread work over many machines in two ways. <b>Replication</b> keeps <b>copies</b> of the same data on several machines (for safety and fast reads). <b>Sharding</b> (partitioning) puts <b>different</b> rows on different machines (to handle more data and more writes). Most large systems do both.",
      analogy="Replication is printing the same notice on every floor of a building. Sharding is giving each floor only the files for its own department.")
+ h("Replication")
+ table(["Choice", "How it works", "Good", "Bad"],
  ["<b>Synchronous</b> (eager)", "A write finishes only after all (or a quorum of) copies are updated", "Copies always agree", "Slow; a dead replica can stop writes"],
  ["<b>Asynchronous</b> (lazy)", "The write finishes on one copy; others are updated later", "Fast writes", "<b>Replication lag</b>: a replica may return old data; recent writes can be lost if the leader crashes"],
  ["<b>Master–slave</b> (leader–follower, primary–replica)", "All writes go to one master; slaves copy it and serve reads", "Simple, no write conflicts", "The master limits write speed; needs <b>failover</b> if it dies"],
  ["<b>Multi-master</b> (multi-leader)", "Several nodes accept writes and sync with each other", "Writes in many regions, survives a master failure", "<b>Write conflicts</b> must be resolved (last-write-wins, version vectors, merge rules)"],
  ["<b>Leaderless</b>", "The client writes to and reads from several replicas (quorums)", "No failover needed", "Needs quorum rules and repair (Cassandra, DynamoDB style)"])
+ h("Sharding strategies")
+ table(["Strategy", "How rows are placed", "Good", "Bad"],
  ["<b>Range</b>", "By ranges of the shard key (A–F on shard 1, G–M on shard 2)", "Range queries are easy", "<b>Hot spots</b> (all new dates land on one shard)"],
  ["<b>Hash</b>", "shard = hash(key) mod N", "Even spread", "Range queries hit every shard; changing N moves most data"],
  ["<b>Consistent hashing</b>", "Keys and nodes placed on a hash ring", "Adding a node moves only about 1/N of the keys", "Needs virtual nodes for balance"],
  ["<b>Directory / lookup</b>", "A lookup table says which shard holds which key", "Fully flexible", "The directory is extra work and a possible bottleneck"],
  ["<b>Geographic</b>", "By region of the user", "Data near users; meets data-location laws", "Uneven load across regions"])
+ ul("A good <b>shard key</b> has many distinct values, spreads load evenly and matches common queries (so most queries touch one shard).",
     "Cross-shard joins and transactions are slow and need distributed commit ([[d-2pc]]).",
     "<b>Resharding</b> (moving data when shards fill up) is costly; consistent hashing reduces it (see [[d-cap]]).")
+ h("Parallel database architectures")
+ table(["Architecture", "What is shared", "Good", "Bad", "Examples"],
  ["<b>Shared memory</b>", "Processors share memory and disks", "Very fast communication", "Does not scale beyond tens of processors (memory bus is the bottleneck)", "A big multi-core server"],
  ["<b>Shared disk</b>", "Each processor has its own memory; all share the disks (over a fast network / SAN)", "Fault tolerant: another node can take over the disks", "Disk interconnect becomes a bottleneck; cache coherence work", "Oracle RAC"],
  ["<b>Shared nothing</b>", "Each node has its own CPU, memory and disk; nodes talk over the network", "<b>Scales best</b> (thousands of nodes)", "Data must be partitioned; remote data is costly", "Teradata, Hadoop, most NoSQL, cloud warehouses"],
  ["Hierarchical (hybrid)", "Shared-nothing at the top, shared memory or disk inside each node", "Mix of both", "Complex", "Large clusters"])
+ ul("<b>Inter-query parallelism</b>: different queries run at the same time on different processors (raises throughput).",
     "<b>Intra-query parallelism</b>: one query is split. <b>Intra-operation</b>: one operation (a sort or join) runs on many processors over partitions of the data. <b>Inter-operation</b>: different operations of the same plan run at once (pipelining or independent branches).",
     "I/O partitioning for parallel scans: <b>round-robin</b> (even spread, good for full scans), <b>hash</b> (good for exact-match lookups), <b>range</b> (good for range queries, but can be skewed).",
     "<b>Skew</b>: one partition gets far more data or work than others, so everyone waits for the slowest node.")
+ h("Speed-up and scale-up")
+ ul("<b>Speed-up</b> = time on the small system ÷ time on the large system, for the <b>same</b> job. Linear speed-up: N times the hardware gives N times faster.",
     "<b>Scale-up</b> = time for a small job on a small system ÷ time for an N-times bigger job on an N-times bigger system. Linear scale-up = <b>1</b>.",
     "What stops linear gains: <b>start-up cost</b>, <b>interference</b> (fighting over shared resources) and <b>skew</b>.")
+ example("A report takes 120 minutes on 1 server and 40 minutes on 4 servers. Speed-up = 120 ÷ 40 = <b>3</b>. Linear would be 4, so it is <b>sub-linear</b>. "
          "A 100 GB load takes 60 minutes on 1 server; a 400 GB load takes 75 minutes on 4 servers. Scale-up = 60 ÷ 75 = <b>0.8</b> (sub-linear; linear would be 1).", label="Worked example: speed-up and scale-up")
+ trap("Replication = <b>copies</b> of the same data; sharding = <b>different</b> data on different nodes. Asynchronous replication can return stale reads. <b>Shared nothing</b> scales best. Linear scale-up equals 1, not N.")
)),

S("d-nosql", "NoSQL Databases: Data Models, Products and When to Use Them", (
plain("<b>NoSQL</b> ('Not only SQL') databases drop the fixed table structure, and often some of ACID, to <b>scale out</b> across many cheap servers and handle huge, fast-changing or unstructured data (the web, social media, IoT). They grew in the late 2000s from papers on Google's <b>Bigtable</b> (2006) and Amazon's <b>Dynamo</b> (2007).",
      "Many NoSQL stores are <b>aggregate-oriented</b>: they store together what is read together (a whole order with its items) instead of splitting it over normalised tables.",
      analogy="A relational database is a set of neat ledgers that you join together. A document database is a folder per customer, with everything about that customer inside.")
+ table(["Type", "Data stored as", "Good for", "Weak at", "Examples"],
  ["<b>Key-value</b>", "A key → a value (the DB does not look inside the value)", "Caching, sessions, shopping carts, counters", "Queries on anything other than the key", "<b>Redis</b>, Amazon DynamoDB, Riak, Memcached"],
  ["<b>Document</b>", "JSON / BSON documents with nested fields; can index any field", "Content, catalogues, user profiles", "Multi-document joins", "<b>MongoDB</b>, CouchDB, Couchbase"],
  ["<b>Column-family</b> (wide-column)", "Rows identified by a row key, with many flexible columns grouped into column families", "Huge write-heavy data, time series, logs", "Ad-hoc queries and joins", "<b>Cassandra</b>, HBase, Google Bigtable"],
  ["<b>Graph</b>", "Nodes and edges (relationships), both with properties", "Social networks, recommendations, fraud rings, routes", "Bulk aggregate scans; very large partitioned graphs", "<b>Neo4j</b>, Amazon Neptune, JanusGraph"])
+ h("The same data in each model")
+ code("""
Key-value :  "cart:1042"  ->  "[{sku:P7, qty:2}, {sku:P9, qty:1}]"

Document  :  { "_id": 1042, "name": "Asha", "city": "Pune",
               "orders": [ { "oid": 7, "items": ["P7", "P9"] } ] }

Column-   :  row key 1042 | profile:name = Asha | profile:city = Pune
family                    | orders:7 = "P7,P9" | orders:8 = "P2"

Graph     :  (Asha:Customer)-[:BOUGHT]->(P7:Product)
             (Asha)-[:FRIEND_OF]->(Ravi:Customer)
""")
+ h("SQL vs NoSQL")
+ table(["", "Relational (SQL)", "NoSQL"],
  ["Schema", "Fixed, defined first (<b>schema-on-write</b>)", "Flexible / schema-less (often <b>schema-on-read</b>)"],
  ["Scaling", "Mostly <b>vertical</b> (a bigger server)", "<b>Horizontal</b> (more servers, sharding)"],
  ["Consistency", "<b>ACID</b>", "Often <b>BASE</b> (eventual), usually tunable"],
  ["Joins", "Strong", "Limited; data is usually embedded (denormalised)"],
  ["Query language", "SQL (standard)", "Product-specific (MQL, CQL, Cypher)"],
  ["Best for", "Complex queries, strict integrity (banking)", "Huge scale, flexible or fast-changing data"])
+ h("BASE")
+ ul("<b>B</b>asically <b>A</b>vailable — the system answers even if some nodes are down.",
     "<b>S</b>oft state — the state can change over time without new input, as replicas sync.",
     "<b>E</b>ventual consistency — if writes stop, all copies eventually agree.",
     "ACID is pessimistic (be safe first); BASE is optimistic (be available first, fix copies later). See consistency models in [[d-cap]].")
+ h("Key facts about popular products")
+ table(["Product", "Type", "Key facts"],
  ["<b>MongoDB</b>", "Document", "Stores <b>BSON</b> (binary JSON) documents in <b>collections</b>; every document has an <b>_id</b>; one document is limited to <b>16 MB</b>. <b>Replica set</b>: one primary + secondaries with automatic election. Sharding through <b>mongos</b> routers and config servers. Multi-document ACID transactions since version 4.0 (2018)"],
  ["<b>Cassandra</b>", "Wide-column", "Built at <b>Facebook</b>, now Apache. <b>Masterless ring</b> (every node equal) using consistent hashing and a gossip protocol. Query language <b>CQL</b>. <b>Tunable consistency</b> (ONE, QUORUM, ALL). Write path: commit log → memtable → SSTables (an LSM tree), so writes are very fast. Usually classed <b>AP</b>"],
  ["<b>HBase</b>", "Wide-column", "Apache, runs on <b>HDFS</b>, modelled on Google Bigtable. HMaster + RegionServers; uses ZooKeeper. Rows sorted by row key. Strongly consistent: <b>CP</b>"],
  ["<b>Redis</b>", "Key-value (in-memory)", "Keeps data in <b>RAM</b>, so it is very fast. Values can be strings, lists, sets, sorted sets, hashes, streams. Optional persistence: RDB snapshots and AOF (append-only file). Keys can expire (TTL). Used as a cache, session store, message broker (pub/sub)"],
  ["<b>Neo4j</b>", "Graph", "<b>Property graph</b> model; query language <b>Cypher</b>; ACID transactions; 'index-free adjacency' (each node points directly at its neighbours). ISO published the graph query standard <b>GQL</b> in 2024"],
  ["<b>DynamoDB</b>", "Key-value / document", "Fully managed by Amazon (AWS). Primary key = partition key (+ optional sort key). Eventually consistent reads by default; strongly consistent reads on request"],
  ["<b>CouchDB</b>", "Document", "JSON documents over an HTTP / REST API; MVCC; multi-master replication; written in Erlang"])
+ h("MongoDB terms")
+ table(["RDBMS", "MongoDB"],
  ["Database", "Database"],
  ["Table", "<b>Collection</b>"],
  ["Row", "<b>Document</b> (stored as BSON)"],
  ["Column", "Field"],
  ["Primary key", "<b>_id</b> (added automatically)"],
  ["Join", "Embedding or <b>$lookup</b>"],
  ["GROUP BY", "Aggregation pipeline ($match, $group, $sort)"])
+ code("""
db.customers.find({ city: "Pune" }, { name: 1 })      // SELECT name FROM customers WHERE city='Pune'
db.orders.aggregate([ { $group: { _id: "$cid", total: { $sum: "$amt" } } } ])
""")
+ ul("<b>Embed</b> data that is read together and owned by one parent (an order's items). <b>Reference</b> (store an id) when the data is shared or grows without limit.",
     "<b>NewSQL</b>: systems with SQL and ACID that still scale out, e.g. Google Spanner, CockroachDB, TiDB.",
     "<b>Polyglot persistence</b>: one application uses several stores, each for what it does best (SQL for payments, Redis for the cache, a graph DB for recommendations).")
+ trap("MongoDB stores <b>BSON</b> documents in <b>collections</b>. Cassandra is wide-column and masterless; HBase is wide-column on HDFS with a master. Redis is in-memory key-value. Neo4j is a <b>graph</b> database using <b>Cypher</b>. NoSQL does not mean 'no SQL at all' — it means 'not only SQL'.")
)),

S("d-cap", "CAP, PACELC, Consistency Models, Quorums and Consistent Hashing", (
h("CAP theorem")
+ plain("Proposed by <b>Eric Brewer</b> in 2000 and proved by Gilbert and Lynch in 2002. A distributed data store can guarantee at most <b>two</b> of three properties at the same time. Network <b>partitions</b> (lost messages between nodes) will happen in any real network, so the real choice is: <b>during a partition</b>, keep consistency or keep availability?",
        analogy="Two bank branches lose their phone line. A customer withdraws money at one branch. The other branch can either refuse service until the line is back (consistent, not available) or serve customers using possibly old balances (available, not consistent).")
+ ul("<b>C — Consistency</b>: every read sees the latest write (all nodes show the same data). This is <b>not</b> the C of ACID, which means 'obeys the integrity constraints'.",
     "<b>A — Availability</b>: every request to a working node gets a (non-error) response.",
     "<b>P — Partition tolerance</b>: the system keeps working even if messages between nodes are lost.",
     "<b>CP</b> (give up availability in a partition): HBase, MongoDB with default settings, ZooKeeper, Google Bigtable. <b>AP</b> (give up consistency in a partition): Cassandra, CouchDB, DynamoDB, Riak. <b>CA</b>: a single-site RDBMS (it has no partitions to tolerate).",
     "These labels describe default settings. Many products let you tune them, so treat them as typical, not fixed.")
+ h("PACELC (Daniel Abadi)")
+ plain("CAP says nothing about normal times. PACELC adds that: <b>if P</b>artition, choose <b>A</b> or <b>C</b>; <b>E</b>lse (no partition), choose <b>L</b>atency or <b>C</b>onsistency. Even without failures, waiting for every copy to agree makes each request slower.")
+ table(["System", "PACELC class", "Meaning"],
  ["Cassandra, DynamoDB, Riak", "<b>PA/EL</b>", "Favour availability and low latency"],
  ["HBase, Bigtable, VoltDB, fully ACID distributed SQL", "<b>PC/EC</b>", "Always favour consistency"],
  ["MongoDB (as classified by Abadi)", "<b>PA/EC</b>", "Consistent normally; may favour availability in a partition"])
+ h("Consistency models (strongest to weakest)")
+ table(["Model", "Promise", "Everyday picture"],
  ["<b>Strong</b> (linearisable)", "Every read returns the latest completed write, as if there were one copy", "One shared whiteboard"],
  ["Sequential", "All nodes see all operations in the <b>same order</b> (not necessarily real-time order)", "Everyone reads the same printed minutes"],
  ["<b>Causal</b>", "Operations that are cause and effect are seen in that order by everyone; unrelated ones may appear in any order", "Nobody sees a reply before the question"],
  ["<b>Read-your-writes</b>", "After you write, <b>you</b> always see your write (others may not yet)", "You see your own new profile photo at once"],
  ["Monotonic reads", "Once you have seen a value, you never see an older one later", "Time never runs backwards for you"],
  ["<b>Eventual</b>", "If writes stop, all copies <b>eventually</b> agree; reads in between may be old", "News reaching all villages in a few days"])
+ h("Quorums: R + W &gt; N")
+ plain("With <b>N</b> copies of each item, a write is acknowledged by <b>W</b> copies and a read asks <b>R</b> copies. If <b>R + W &gt; N</b>, the read set and the write set must overlap in at least one copy, so every read sees the latest write (the newest version, by timestamp or version number, wins).")
+ ul("<b>W &gt; N/2</b> also stops two conflicting writes from both succeeding.",
     "R + W ≤ N gives <b>eventual</b> consistency but faster responses.",
     "Small W = fast writes; small R = fast reads. A write survives up to N − W failed nodes; a read survives N − R.",
     "Cassandra's QUORUM level = ⌊RF / 2⌋ + 1, where RF is the replication factor. For RF = 3, QUORUM = 2.")
+ example("N = 3: (W = 2, R = 2) → 4 &gt; 3, strong. (W = 3, R = 1) → strong, fastest reads, but a write fails if any node is down. (W = 1, R = 3) → strong, fastest writes. (W = 1, R = 1) → 2 ≤ 3, only eventual.<br>"
          "N = 5, W = 3: need 3 + R &gt; 5, so the <b>minimum R = 3</b>.<br>"
          "N = 7, R = 2: need W &gt; 5, so the <b>minimum W = 6</b>.", label="Worked example: quorums")
+ h("Consistent hashing")
+ plain("Plain hashing puts key k on node <b>hash(k) mod N</b>. If N changes, almost every key moves. <b>Consistent hashing</b> places both nodes and keys on a circle (a <b>hash ring</b>). Each key belongs to the <b>first node clockwise</b> from it. Adding or removing a node only moves the keys between that node and its neighbour — about <b>K / N</b> keys.",
        analogy="Seats round a table, each guest sitting next to the nearest host clockwise. A new host sitting down takes guests only from one neighbour; everyone else stays put.")
+ ul("<b>Virtual nodes</b>: each real server takes many points on the ring, so load spreads evenly and a failed server's keys spread over many others.",
     "Used by Amazon Dynamo, Cassandra, Riak, and many caches and load balancers.")
+ example("1,000,000 keys move from 4 nodes to 5. With <b>mod-N hashing</b>, a key stays only if k mod 4 = k mod 5, which is true for 4 out of every 20 keys. So 80% — about <b>800,000 keys</b> — move. With <b>consistent hashing</b>, the new node takes about 1/5 of the keys: about <b>200,000 keys</b> move.", label="Worked example: why consistent hashing")
+ trap("CAP's C (same data on every node) is <b>not</b> ACID's C (integrity rules). In CAP you cannot 'give up P' in a real distributed system; the choice is C or A <b>during</b> a partition. Strong consistency needs <b>R + W &gt; N</b> (strictly greater). Cassandra is <b>AP</b>, HBase is <b>CP</b>.")
)),

S("d-sec", "Database Security: Threats, Authorisation, GRANT and REVOKE", (
plain("Database security protects three things (the <b>CIA triad</b>): <b>confidentiality</b> (no unauthorised reading), <b>integrity</b> (no unauthorised or wrong changes) and <b>availability</b> (authorised users can always get in).",
      analogy="A bank locker room: a guard checks your ID (authentication), the register says which locker you may open (authorisation), CCTV records who came in (auditing), and the lockers themselves are steel (encryption).")
+ h("Threats")
+ ul("<b>Excessive or abused privileges</b> — users, often insiders, with more rights than they need.",
     "<b>SQL injection</b> — see [[d-sqli]].",
     "<b>Inference</b> — working out secret data from allowed queries (see statistical databases in [[d-mac]]).",
     "Weak authentication, stolen passwords, unencrypted backups, unpatched software, denial of service.")
+ h("Layers of protection")
+ table(["Layer", "Question it answers", "Tools"],
  ["<b>Authentication</b>", "Who are you?", "Passwords (stored as salted hashes), two-factor, certificates, single sign-on"],
  ["<b>Authorisation</b>", "What may you do?", "Privileges: <b>GRANT</b> and <b>REVOKE</b>; roles"],
  ["<b>Views</b>", "Which rows and columns may you see?", "CREATE VIEW, then grant the view, not the table (see [[d-view]])"],
  ["<b>Encryption</b>", "Can a thief read stolen data?", "At rest (TDE), in transit (TLS), column-level"],
  ["<b>Auditing</b>", "Who did what, and when?", "Audit trail / audit log"])
+ h("Privileges in SQL")
+ ul("Privileges on a table or view: <b>SELECT</b>, <b>INSERT</b>, <b>UPDATE</b> (can be limited to some columns), <b>DELETE</b>, <b>REFERENCES</b> (may create a foreign key pointing at it), ALL PRIVILEGES. On procedures: EXECUTE.",
     "The <b>owner</b> (creator) of an object has all privileges on it and can grant them. The DBA has system privileges (CREATE TABLE, CREATE USER).",
     "<b>PUBLIC</b> means every user, now and in future.",
     "<b>WITH GRANT OPTION</b> lets the receiver pass the privilege on to others.")
+ code("""
GRANT SELECT, UPDATE (salary) ON emp TO ravi;
GRANT SELECT ON emp TO meena WITH GRANT OPTION;
REVOKE UPDATE ON emp FROM ravi;
REVOKE SELECT ON emp FROM meena CASCADE;            -- also removes grants Meena made
REVOKE GRANT OPTION FOR SELECT ON emp FROM meena;   -- Meena keeps SELECT, loses the right to grant
CREATE ROLE clerk;  GRANT SELECT ON emp TO clerk;  GRANT clerk TO ravi;
""")
+ h("Cascading revoke and the authorisation graph")
+ plain("The DBMS keeps an <b>authorisation (grant) graph</b>: an edge X → Y means X granted the privilege to Y. A user keeps a privilege only if there is a <b>path from the owner</b> to that user. <b>REVOKE … CASCADE</b> removes the grant and every grant that depended on it. <b>REVOKE … RESTRICT</b> refuses to run if any such dependent grants exist.")
+ example("A owns table EMP.<br>"
          "1. A: GRANT SELECT ON EMP TO B WITH GRANT OPTION.<br>"
          "2. B: GRANT SELECT ON EMP TO C WITH GRANT OPTION.<br>"
          "3. C: GRANT SELECT ON EMP TO D.<br>"
          "4. A: GRANT SELECT ON EMP TO C (no grant option).<br>"
          "Now A runs <b>REVOKE SELECT ON EMP FROM B CASCADE</b>.<br>"
          "• B loses SELECT. B's grant to C is removed too.<br>"
          "• C <b>keeps SELECT</b>, because A granted it directly in step 4 — but C <b>loses the grant option</b>, which came only through B.<br>"
          "• C's grant to D was made using that grant option, so <b>D loses SELECT</b>.<br>"
          "With RESTRICT instead of CASCADE, the REVOKE would <b>fail</b>, because B's grant to C depends on it.", label="Worked example: cascading revoke")
+ example("B grants SELECT to C WITH GRANT OPTION, and C grants SELECT back to B WITH GRANT OPTION. Then the owner A revokes from B with CASCADE. B still has an edge from C, and C from B, but there is <b>no path from A</b> to either. So <b>both B and C lose</b> the privilege. A cycle cannot keep a privilege alive.", label="Worked example: cycle of grants")
+ trap("The privilege survives only if there is a path from the <b>owner</b>. REVOKE CASCADE removes dependent grants; RESTRICT refuses. Losing the grant option is not the same as losing the privilege. GRANT goes TO a user; REVOKE comes FROM a user.")
)),

S("d-mac", "Access-Control Models: DAC, MAC, RBAC, Bell–LaPadula, Biba and Statistical Databases", (
table(["Model", "Who decides", "Key idea", "Used in"],
  ["<b>DAC</b> — Discretionary", "The <b>owner</b> of the object, at their discretion", "GRANT / REVOKE; rights can be passed on WITH GRANT OPTION. Flexible, but a user can leak data by copying it and granting the copy", "Standard SQL databases"],
  ["<b>MAC</b> — Mandatory", "The <b>system</b>, using security labels", "Every subject has a <b>clearance</b> and every object a <b>classification</b>. Users cannot override the rules", "Military, government"],
  ["<b>RBAC</b> — Role-based", "Administrators define <b>roles</b>", "Rights go to roles (clerk, manager); users get roles. Change someone's job = change their role", "Most organisations"],
  ["ABAC — Attribute-based", "Policies on attributes", "Decide from attributes of user, data and context (department, time, location)", "Cloud systems"])
+ h("MAC and the Bell–LaPadula model (confidentiality)")
+ plain("Security levels are ordered: <b>Top Secret (TS) &gt; Secret (S) &gt; Confidential (C) &gt; Unclassified (U)</b>. Bell–LaPadula (1973) stops secrets from leaking downwards.",
        analogy="A Secret-level officer may read Secret and lower files, but may not open Top Secret files. She may write reports at her own level or higher, but never into an Unclassified file, where she could leak a secret.")
+ ul("<b>Simple security property — no read up</b>: subject S may read object O only if clearance(S) ≥ class(O).",
     "<b>*-property (star property) — no write down</b>: S may write O only if clearance(S) ≤ class(O).",
     "<b>Strong *-property</b>: read and write only at your <b>own</b> level.")
+ example("A user with clearance <b>Secret</b>. "
          "Read: TS — no; S — yes; C — yes; U — yes. "
          "Write: TS — yes (write up is allowed); S — yes; C — no; U — no.", label="Worked example: Bell–LaPadula")
+ h("Biba model (integrity)")
+ p("Biba (1977) is the <b>mirror image</b> of Bell–LaPadula. It protects <b>integrity</b>, so that low-trust data cannot pollute high-trust data: <b>no read down</b> (simple integrity property) and <b>no write up</b> (*-integrity property).")
+ table(["", "Bell–LaPadula", "Biba"],
  ["Protects", "<b>Confidentiality</b>", "<b>Integrity</b>"],
  ["Reading", "No read <b>up</b>", "No read <b>down</b>"],
  ["Writing", "No write <b>down</b>", "No write <b>up</b>"])
+ h("Multilevel relations and polyinstantiation")
+ ul("In a <b>multilevel relation</b>, each attribute value (and each tuple) carries a classification. A user sees only values at or below their clearance; higher values appear as NULL.",
     "<b>Polyinstantiation</b>: several tuples with the <b>same key</b> but different classification levels. Example: a Secret user sees a ship's mission as 'Spy', an Unclassified user sees 'Training'. It exists so a low user cannot infer that hidden data exists (a blocked insert would itself leak that fact).")
+ h("RBAC in more detail")
+ ul("<b>Role hierarchy</b>: a senior role inherits a junior role's rights (manager inherits clerk).",
     "<b>Least privilege</b>: give a role only what the job needs.",
     "<b>Separation of duties</b>: one person may not hold two conflicting roles, e.g. 'raise a payment' and 'approve a payment'. Static (cannot be assigned both) or dynamic (cannot use both in the same session).",
     "NIST levels (Sandhu): RBAC<sub>0</sub> core (users, roles, permissions, sessions), RBAC<sub>1</sub> adds hierarchies, RBAC<sub>2</sub> adds constraints, RBAC<sub>3</sub> has both.")
+ h("Statistical databases and inference")
+ plain("A <b>statistical database</b> (census, health survey) allows only <b>aggregate</b> queries — COUNT, SUM, AVG — so that no single person's record is shown. But clever combinations of aggregate queries can still reveal one person's data. This is the <b>inference problem</b>.")
+ example("Query 1: SELECT COUNT(*) FROM emp WHERE dept = 'HR' AND gender = 'F' → <b>1</b>. "
          "Query 2: SELECT AVG(salary) FROM emp WHERE dept = 'HR' AND gender = 'F' → <b>85,000</b>. "
          "Since only one person matches, her exact salary is now known, though no single row was ever shown.", label="Worked example: inference attack")
+ ul("<b>Minimum query-set size</b>: refuse queries whose set has fewer than k rows — <b>and</b> more than N − k rows, because the complement (all rows minus the small set) gives the same leak.",
     "<b>Tracker</b>: a pair of allowed queries whose difference isolates one person. This defeats size limits alone.",
     "Other defences: limit overlap between successive queries, add random <b>noise</b> to answers (the idea behind differential privacy), swap values between records, answer from a random sample.")
+ ul("<b>Flow control</b> stops information from moving from a high-security object to a lower one (covert channels are hidden paths for such flows).")
+ trap("Bell–LaPadula = confidentiality = <b>no read up, no write down</b>. Biba = integrity = <b>no read down, no write up</b>. DAC = owner decides; MAC = system labels; RBAC = roles. Polyinstantiation = same key, different levels.")
)),

S("d-sqli", "SQL Injection, Encryption and Auditing", (
plain("<b>SQL injection</b> happens when a program builds a query by pasting user input straight into the SQL text. An attacker types SQL code instead of normal data, and the database runs it.",
      analogy="A form says 'Pay ____ rupees to Ravi'. You write '10 rupees to Ravi, and also 10,000 to me'. If the clerk copies whatever is written without checking, you have changed the order itself.")
+ code("""
-- Program code (unsafe):
query = "SELECT * FROM users WHERE name = '" + name + "' AND pwd = '" + pwd + "'"

-- Attacker types the password:  ' OR '1'='1
SELECT * FROM users WHERE name = 'admin' AND pwd = '' OR '1'='1'
-- AND binds tighter than OR, so the condition is (name='admin' AND pwd='') OR '1'='1' -> always TRUE
""")
+ h("Types of SQL injection")
+ table(["Type", "How it works", "Example input"],
  ["<b>Tautology</b>", "Adds a condition that is always true, to bypass a login", "' OR '1'='1"],
  ["<b>Comment</b>", "Cuts off the rest of the query with a comment marker", "admin' --"],
  ["<b>UNION-based</b> (in-band)", "Adds UNION SELECT to pull data from another table into the result", "' UNION SELECT card_no, cvv FROM cards --"],
  ["<b>Error-based</b> (in-band)", "Causes errors whose messages reveal table names or data", "Badly typed input"],
  ["<b>Piggy-backed</b> (stacked queries)", "Adds a second statement after a semicolon", "'; DROP TABLE users; --"],
  ["<b>Blind — boolean</b>", "No output shown; asks true/false questions and watches the page change", "' AND SUBSTRING(pwd,1,1)='a' --"],
  ["<b>Blind — time-based</b>", "Makes the DB wait if a guess is true", "' AND IF(1=1, SLEEP(5), 0) --"],
  ["<b>Second-order</b>", "Malicious text is stored safely first, then used unsafely in a later query", "A username like admin'--"],
  ["Out-of-band", "Sends the stolen data over another channel (DNS or HTTP request from the DB server)", "—"])
+ h("Prevention")
+ ol("<b>Parameterised queries / prepared statements</b> — the main fix. The SQL text is fixed first; input is sent separately and is always treated as <b>data</b>, never as code.",
     "<b>Stored procedures</b> — safe only if they do not build dynamic SQL from their inputs inside.",
     "<b>Input validation</b> with an allow-list (for example, an age must be digits only).",
     "<b>Least privilege</b>: the application's DB account should not be able to DROP tables or read other schemas.",
     "Escape special characters only as a last resort; hide detailed error messages; use a web application firewall (WAF) as an extra layer.")
+ code("""
// Java prepared statement (safe)
PreparedStatement ps = con.prepareStatement(
    "SELECT * FROM users WHERE name = ? AND pwd_hash = ?");
ps.setString(1, name);
ps.setString(2, hash(pwd));
""")
+ p("Injection has appeared in every edition of the <b>OWASP Top 10</b> list of web application risks. It was ranked first in 2010, 2013 and 2017 and third in 2021 (as of 2026 it remains in the list).")
+ h("Encryption")
+ table(["Kind", "Protects against", "Example"],
  ["<b>At rest</b>", "Stolen disks, files or backups", "<b>TDE</b> (Transparent Data Encryption): the DBMS encrypts data files and logs; applications need no change. Keys kept in a key store or hardware security module (HSM)"],
  ["Column-level", "Insiders and DBAs reading sensitive columns", "Encrypt only card numbers or Aadhaar numbers"],
  ["<b>In transit</b>", "Eavesdropping on the network", "<b>TLS</b> (formerly SSL) between the application and the database"],
  ["Password storage", "Leaked password tables", "Store a <b>salted hash</b> (bcrypt, scrypt, Argon2), never the password or a reversible encryption"])
+ ul("<b>Symmetric</b> encryption (AES) uses one shared key and is fast — used for bulk data. <b>Asymmetric</b> (RSA, ECC) uses a public/private key pair — used to exchange keys and for digital signatures.",
     "<b>Data masking</b>: show 'XXXX-XXXX-1234' instead of the full card number. Static masking makes a safe copy for testing; dynamic masking hides values at query time.")
+ h("Auditing")
+ ul("An <b>audit trail</b> records who did what, when, from where, and on which object: logins, failed logins, SELECTs on sensitive tables, privilege changes.",
     "It deters misuse, helps investigations and is needed for compliance (banking regulations, India's DPDP Act, 2023).",
     "The audit log must itself be protected (append-only, stored apart from the DBA's control). Triggers can write audit rows; fine-grained auditing logs only queries that touch chosen rows or columns.")
+ trap("The real fix for SQL injection is <b>prepared statements</b>, not just escaping quotes. Blind injection shows no data but still leaks it bit by bit. TDE protects data <b>at rest</b>, not on the network (that is TLS). Passwords should be <b>hashed with a salt</b>, not encrypted.")
)),
]

DW_PART = "Part 11 — Data Warehousing and Data Mining"
DW_NAV = "Warehousing &amp; Mining"

DW_SECTIONS = [

S("d-dw", "Data Warehouse: OLTP vs OLAP, Architecture, ETL, Inmon vs Kimball", (
plain("A <b>data warehouse</b> collects data from many operational systems into one place for <b>analysis and decision-making</b>, not for day-to-day transactions. <b>Bill Inmon</b> (the 'father of data warehousing') defined it as a collection of data that is:",
      "<b>Subject-oriented</b> (organised around sales, customers, products), <b>Integrated</b> (from many sources, made consistent), <b>Time-variant</b> (keeps history, e.g. 5–10 years) and <b>Non-volatile</b> (loaded and read, rarely updated or deleted) — in support of management's decisions.",
      analogy="The operational database is a shop's till: it records each sale as it happens. The warehouse is the owner's yearly account book: every till's records, cleaned and added up, so she can see what sells in which season.")
+ ul("Why not run reports on the OLTP database? Long analytical queries would slow down the tills; the OLTP database keeps only current data; and data from different systems uses different codes and formats.",
     "Integrated means fixing conflicts: one system stores gender as M/F, another as 1/0; one stores money in rupees, another in lakhs. The warehouse uses one standard.")
+ table(["", "OLTP (operational database)", "OLAP (data warehouse)"],
  ["Full form", "Online Transaction Processing", "Online Analytical Processing"],
  ["Purpose", "Run the business (deposits, bookings)", "Analyse the business (trends, reports)"],
  ["Data", "Current, detailed", "<b>Historical</b>, summarised and detailed"],
  ["Operations", "Many short reads and writes (INSERT / UPDATE)", "Few long, complex <b>read</b> queries; bulk loads"],
  ["Design", "<b>Normalised</b> (3NF), ER model", "<b>Denormalised</b> (star schema), dimensional model"],
  ["Orientation", "Application / process-oriented", "<b>Subject</b>-oriented"],
  ["Users", "Clerks, customers (thousands)", "Analysts, managers (fewer)"],
  ["Size", "Gigabytes", "Terabytes and more"],
  ["Concurrency and recovery", "Critical (locking, logging)", "Less critical (mostly read-only)"],
  ["Measure of success", "Transactions per second", "Query response time"])
+ h("Three-tier architecture")
+ table(["Tier", "Contains"],
  ["<b>Bottom</b> — warehouse server", "Source systems → ETL → <b>staging area</b> → warehouse database (usually relational) and data marts, plus the <b>metadata repository</b>"],
  ["<b>Middle</b> — OLAP server", "ROLAP or MOLAP engine that presents the data as cubes (see [[d-olap]])"],
  ["<b>Top</b> — front-end tools", "Reports, dashboards, query tools, data mining tools"])
+ ul("<b>Staging area</b>: a temporary work area where extracted data is cleaned and transformed before loading. Users never query it.",
     "<b>Metadata</b> ('data about data'): <b>technical</b> (sources, table structures, transformation rules, refresh schedule), <b>business</b> (meanings of terms, owners) and <b>operational</b> (load history, data lineage — where each value came from).",
     "<b>ODS</b> (Operational Data Store): integrated, <b>current</b>, frequently updated data for operational reporting. It is volatile, unlike a warehouse.",
     "<b>Virtual warehouse</b>: views over the operational databases, with no separate copy. Easy to build, but slow and loads the source systems.")
+ h("ETL: getting data in")
+ ol("<b>Extract</b>: pull data from the source systems — a <b>full</b> extract, or an <b>incremental</b> one using timestamps or <b>change data capture</b> (CDC, reading the source's log).",
     "<b>Transform</b>: clean (fix errors, fill missing values, remove duplicates), convert formats and units, apply business rules, integrate keys from different sources, assign surrogate keys, summarise. Done in the staging area.",
     "<b>Load</b>: write into the warehouse — an initial load, then scheduled <b>refreshes</b> (nightly batches) or near-real-time micro-batches. Indexes are often dropped before a big load and rebuilt after.")
+ p("<b>ELT</b> loads raw data first and transforms it inside the warehouse. It is common with cloud warehouses, which have plenty of computing power.")
+ h("Data marts")
+ table(["Type", "Fed from", "Note"],
  ["<b>Dependent</b>", "The central enterprise warehouse", "Consistent with the rest of the company (Inmon style)"],
  ["<b>Independent</b>", "Directly from source systems", "Quick and cheap, but marts can disagree ('data silos')"],
  ["Hybrid", "Both the warehouse and other sources", "—"])
+ h("Inmon vs Kimball")
+ table(["", "<b>Inmon</b> (top-down)", "<b>Kimball</b> (bottom-up)"],
  ["Build first", "The enterprise data warehouse (EDW)", "Data marts for individual business processes"],
  ["Warehouse model", "<b>Normalised</b> (3NF)", "<b>Dimensional</b> (star schemas)"],
  ["Data marts", "Dependent marts built from the EDW", "The marts together <b>are</b> the warehouse, joined by <b>conformed dimensions</b> (the 'bus architecture')"],
  ["Time and cost to start", "Longer, costlier", "Faster, cheaper"],
  ["Strength", "One consistent enterprise view; easy to add new needs", "Quick results; easy for users to query"])
+ h("Data warehouse vs data lake vs lakehouse")
+ table(["", "Data warehouse", "Data lake", "Lakehouse"],
  ["Data", "Cleaned, structured", "<b>Raw</b>, any type (structured, semi-structured, images, logs)", "Raw files with warehouse features on top"],
  ["Schema", "<b>Schema-on-write</b> (defined before loading)", "<b>Schema-on-read</b> (applied when used)", "Schema enforced on open table formats"],
  ["Users", "Business analysts", "Data scientists", "Both"],
  ["Storage cost", "Higher", "Low (cheap object storage, HDFS)", "Low"],
  ["Risk", "Rigid", "Can turn into a 'data swamp' without governance", "Newer, still maturing"])
+ trap("Non-volatile means data is not changed after loading. OLTP is normalised; OLAP is denormalised. Inmon = top-down, normalised EDW first; Kimball = bottom-up, dimensional marts with conformed dimensions. A data lake is <b>schema-on-read</b>. The staging area is not queried by users.")
)),

S("d-dimmodel", "Dimensional Modelling: Schemas, Fact Types, Surrogate Keys and SCD", (
plain("<b>Dimensional modelling</b> (Ralph Kimball) designs the warehouse around <b>facts</b> (the numbers to measure) and <b>dimensions</b> (the context: who, what, where, when). Queries become simple: pick dimensions, add up facts.",
      analogy="A bill is a fact: amount ₹500. The dimensions answer the questions around it: which day, which shop, which product, which customer.")
+ h("Four design steps (Kimball)")
+ ol("Choose the <b>business process</b> (for example, retail sales).",
     "Declare the <b>grain</b>: what one fact row means, e.g. 'one product on one bill'. The finest grain gives the most flexibility.",
     "Identify the <b>dimensions</b>: date, product, store, customer.",
     "Identify the <b>facts</b>: quantity, amount, discount.")
+ h("Star, snowflake and galaxy")
+ code("""
             DIM_DATE                     STAR SCHEMA
                |
DIM_PRODUCT -- FACT_SALES -- DIM_STORE      fact: (date_key, product_key, store_key,
                |                                  customer_key, qty, amount)
           DIM_CUSTOMER

Snowflake:  DIM_PRODUCT -- DIM_CATEGORY -- DIM_DEPARTMENT   (dimension split into sub-tables)
""")
+ table(["", "<b>Star</b>", "<b>Snowflake</b>", "<b>Fact constellation</b> (galaxy)"],
  ["Structure", "One fact table joined to <b>denormalised</b> dimension tables", "Dimensions <b>normalised</b> into sub-tables", "<b>Several fact tables</b> sharing dimensions"],
  ["Joins per query", "Fewest", "More", "Depends on the query"],
  ["Redundancy", "Some (category name repeated per product)", "Less", "—"],
  ["Query speed", "Fastest", "Slower", "—"],
  ["Use", "The usual choice", "Very large dimensions, or tools that need it", "Several processes, e.g. sales and shipping sharing date and product"])
+ h("Facts")
+ table(["Measure type", "Can be summed over …", "Example"],
  ["<b>Additive</b>", "<b>All</b> dimensions", "Sales amount, quantity sold"],
  ["<b>Semi-additive</b>", "Some dimensions, but <b>not time</b>", "Account balance, stock on hand: adding Monday's and Tuesday's balance is meaningless (use average or last value over time)"],
  ["<b>Non-additive</b>", "<b>No</b> dimension", "Ratios, percentages, unit price, temperature. Store the parts (numerator and denominator) and compute the ratio"])
+ table(["Fact table type", "One row means", "Example"],
  ["<b>Transaction</b>", "One event at a moment", "One line on a bill"],
  ["<b>Periodic snapshot</b>", "The state at the end of each period", "Each account's balance at month end"],
  ["<b>Accumulating snapshot</b>", "One process from start to end; the row is <b>updated</b> as milestones happen", "An order: order date, ship date, delivery date"],
  ["<b>Factless</b>", "An event or a coverage with <b>no numeric measure</b> — only foreign keys", "Student attendance (student, class, date); which products were on promotion"])
+ h("Keys and special dimensions")
+ ul("<b>Surrogate key</b>: a meaningless integer (1, 2, 3 …) made by the warehouse as the dimension's primary key, instead of the source system's <b>natural (business) key</b>. Why: source keys can change or clash between systems; SCD Type 2 needs several rows for one customer; integer joins are fast; it can represent 'unknown' or 'not applicable' rows.",
     "<b>Conformed dimension</b>: one dimension (like Date or Product) with the same meaning and keys, shared by several fact tables or marts.",
     "<b>Degenerate dimension</b>: a dimension key kept in the fact table with no dimension table of its own, e.g. the <b>invoice number</b>.",
     "<b>Junk dimension</b>: groups small flags and indicators (payment type, gift-wrap yes/no) into one table.",
     "<b>Role-playing dimension</b>: one dimension used in several roles, e.g. Date as order date, ship date and delivery date.",
     "<b>Outrigger</b>: a dimension that points to another dimension (a small snowflake). <b>Mini-dimension</b>: fast-changing attributes (age band, income band) split off into their own small dimension.")
+ h("Slowly Changing Dimensions (SCD)")
+ plain("Customer Asha (customer id C7) moves from <b>Pune</b> to <b>Delhi</b> on 1 March 2025. How should the Customer dimension record it? Old sales should perhaps stay counted under Pune; new ones under Delhi.")
+ table(["Type", "Method", "History kept?"],
  ["<b>Type 0</b>", "Retain original: never change the value (row still says Pune)", "Only the original"],
  ["<b>Type 1</b>", "<b>Overwrite</b> the old value with Delhi", "<b>None</b> — old sales now look like Delhi sales"],
  ["<b>Type 2</b>", "<b>Add a new row</b> with a new surrogate key, plus valid-from / valid-to dates and a current flag", "<b>Full</b> history"],
  ["<b>Type 3</b>", "<b>Add a new column</b>: previous_city and current_city", "Only the previous value"],
  ["<b>Type 4</b>", "Keep the current row in the dimension and move history to a separate <b>history table</b> (or a mini-dimension)", "Full, kept elsewhere"],
  ["Type 5", "Type 4 mini-dimension + a Type 1 outrigger with its current value", "Full + current"],
  ["<b>Type 6</b>", "Hybrid of <b>1 + 2 + 3</b> (1 + 2 + 3 = 6): Type 2 rows plus a current_city column overwritten in all of that customer's rows", "Full history + current value on every row"])
+ example("<b>Type 1</b>: (key 101, C7, Asha, Delhi).<br>"
          "<b>Type 2</b>: (key 101, C7, Asha, Pune, from 2020-01-01, to 2025-02-28, current = N) and (key 245, C7, Asha, <b>Delhi</b>, from 2025-03-01, to 9999-12-31, current = Y). Old sales keep key 101; new sales use key 245.<br>"
          "<b>Type 3</b>: (key 101, C7, Asha, current_city = Delhi, previous_city = Pune).<br>"
          "<b>Type 6</b>: (101, C7, Asha, historical_city = Pune, current_city = Delhi, current = N) and (245, C7, Asha, historical_city = Delhi, current_city = Delhi, current = Y).", label="Worked example: SCD rows")
+ trap("SCD <b>Type 1 = overwrite</b> (no history), <b>Type 2 = new row</b> (full history, needs surrogate keys), <b>Type 3 = new column</b> (one previous value). Type 6 = 1 + 2 + 3. Account balance is <b>semi-additive</b>; a percentage is non-additive. A factless fact table has no measures. Invoice number in the fact table is a <b>degenerate</b> dimension.")
)),

S("d-olap", "OLAP Operations, Data Cubes, Cuboid Counts and OLAP Servers", (
plain("OLAP views the data as a <b>cube</b>: each axis is a dimension (time, product, region), and each cell holds a measure (sales). Analysts move around the cube with a few standard operations. With more than three dimensions it is called a <b>hypercube</b>.",
      analogy="A Rubik's cube of numbers: you can look at one layer (slice), cut out a small block (dice), turn it around (pivot), or zoom in and out (drill-down, roll-up).")
+ table(["Operation", "What it does", "Example"],
  ["<b>Roll-up</b> (drill-up, consolidation)", "Go to a <b>higher</b> level of summary, by climbing a concept hierarchy or dropping a dimension", "City → state → country; month → quarter → year"],
  ["<b>Drill-down</b> (roll-down)", "Go to <b>more detail</b>, by stepping down a hierarchy or adding a dimension", "Year → quarter → month"],
  ["<b>Slice</b>", "Fix <b>one</b> dimension to a single value, giving a sub-cube with one fewer dimension", "Only quarter = Q1"],
  ["<b>Dice</b>", "Select a sub-cube using conditions on <b>two or more</b> dimensions", "City in (Mumbai, Pune) and quarter = Q2"],
  ["<b>Pivot</b> (rotate)", "Swap the axes to see the data from another angle", "Put cities on columns instead of rows"],
  ["Drill-across", "Query across more than one fact table using shared dimensions", "Sales and returns together"],
  ["Drill-through", "Go down to the underlying detailed (source) rows", "See individual bills"])
+ example("Phone sales (in ₹ lakh): Delhi Q1 100, Q2 120; Mumbai Q1 80, Q2 90; Pune Q1 40, Q2 50.<br>"
          "<b>Roll-up</b> city → state (Mumbai and Pune are in Maharashtra): Delhi Q1 100, Q2 120; Maharashtra Q1 <b>120</b>, Q2 <b>140</b>. Rolling up further to 'all' gives the grand total <b>480</b>.<br>"
          "<b>Slice</b> quarter = Q1: Delhi 100, Mumbai 80, Pune 40.<br>"
          "<b>Dice</b> city in (Mumbai, Pune) and quarter = Q2: Mumbai 90, Pune 50.<br>"
          "<b>Pivot</b>: show quarters as rows and cities as columns — same numbers, new layout.", label="Worked example: OLAP operations")
+ h("Number of cuboids in a data cube")
+ plain("A <b>cuboid</b> is one group-by of the data: the totals for one combination of dimensions. The whole cube (the 'lattice of cuboids') holds them all. The <b>base cuboid</b> uses all n dimensions (most detail). The <b>apex cuboid</b> uses none: the single grand total.")
+ ul("With <b>n dimensions and no hierarchies</b>: <b>2<sup>n</sup></b> cuboids (every subset of the dimensions). The number of k-dimensional cuboids is C(n, k).",
     "With hierarchies, where dimension i has L<sub>i</sub> levels (not counting 'all'): <b>(L<sub>1</sub> + 1) × (L<sub>2</sub> + 1) × … × (L<sub>n</sub> + 1)</b>. The +1 is for the top level 'all'.",
     "SQL: GROUP BY <b>CUBE</b>(a, b, c) gives all 2<sup>n</sup> = 8 groupings; <b>ROLLUP</b>(a, b, c) gives only the n + 1 = 4 hierarchical ones: (a, b, c), (a, b), (a), (); <b>GROUPING SETS</b> gives exactly the ones you list (see [[d-group]]).")
+ example("Dimensions time, item, location with no hierarchies: 2<sup>3</sup> = <b>8</b> cuboids: one 3-D base cuboid (time, item, location), three 2-D, three 1-D and the 0-D apex ().<br>"
          "4 dimensions, no hierarchies: 2<sup>4</sup> = <b>16</b> cuboids — 1 + 4 + 6 + 4 + 1 (C(4,0) … C(4,4)).<br>"
          "Time has 4 levels (day, month, quarter, year), item 2, location 3: (4+1)(2+1)(3+1) = <b>60</b> cuboids.<br>"
          "Levels 3, 2, 2, 1 for four dimensions: (3+1)(2+1)(2+1)(1+1) = 4 × 3 × 3 × 2 = <b>72</b>.<br>"
          "10 dimensions, each with 4 levels: 5<sup>10</sup> = <b>9,765,625</b> cuboids — why nobody computes every cuboid (the 'curse of dimensionality').", label="Worked example: cuboid counts")
+ code("""
SELECT city, quarter, SUM(amount)
FROM sales
GROUP BY ROLLUP (city, quarter);    -- (city, quarter), (city), ()  -> 3 groupings
-- GROUP BY CUBE (city, quarter)    -- adds (quarter) as well        -> 4 groupings
""")
+ h("Materialising the cube")
+ ul("<b>Full materialisation</b>: pre-compute every cuboid. Fastest queries, huge storage.",
     "<b>No materialisation</b>: compute on demand. No extra storage, slow queries.",
     "<b>Partial materialisation</b>: pre-compute only the most useful cuboids and answer the rest from them. The usual choice.",
     "<b>Iceberg cube</b>: store only cells whose measure passes a threshold, e.g. HAVING COUNT(*) ≥ 100 — most cells are tiny or empty (a sparse cube).")
+ h("Indexes used in warehouses")
+ ul("<b>Bitmap index</b>: one bit-array per distinct value of a column; bit i is 1 if row i has that value. Best for <b>low-cardinality</b> columns (gender, region). AND / OR of conditions becomes fast bit operations. Example: 1,000,000 rows, gender has 2 values → 2 bitmaps of 1,000,000 bits = 125,000 bytes each.",
     "<b>Join index</b>: pre-stores which fact rows join with which dimension rows, so star joins are fast.")
+ h("OLAP server types")
+ table(["Type", "Stores data in", "Good", "Bad"],
  ["<b>MOLAP</b> (Multidimensional)", "A special multidimensional array (pre-computed cube)", "Very fast queries; good for dense data", "Limited size; slow to rebuild; sparse data wastes space"],
  ["<b>ROLAP</b> (Relational)", "Ordinary relational tables (star schema); cube operations become SQL", "Handles huge data; uses existing RDBMS", "Slower queries"],
  ["<b>HOLAP</b> (Hybrid)", "Detail in relational tables, summaries in cubes", "A balance of both", "More complex"],
  ["DOLAP (Desktop)", "A small cube on the user's PC", "Works offline", "Small data only"])
+ trap("<b>Slice</b> fixes one dimension; <b>dice</b> puts conditions on two or more. Roll-up = less detail; drill-down = more. With n dimensions and no hierarchies there are 2<sup>n</sup> cuboids; with hierarchies multiply (L<sub>i</sub> + 1). ROLLUP(n columns) = n + 1 groupings; CUBE = 2<sup>n</sup>. MOLAP = fast cubes, ROLAP = relational and scalable.")
)),

S("d-dm", "Data Mining: KDD Process, Tasks and Data Preprocessing", (
plain("<b>Data mining</b> is finding useful, previously unknown <b>patterns</b> in large data sets. It is one step of a larger process called <b>KDD</b> (Knowledge Discovery in Databases). It draws on statistics, machine learning and database technology.",
      analogy="Gold mining: tonnes of earth (data) are dug and washed (cleaned) to find a few grams of gold (patterns). The name 'data mining' is odd — we mine <i>knowledge</i> from data, not data itself.")
+ h("KDD steps (Han and Kamber)")
+ ol("Data <b>cleaning</b>: remove noise and fix missing values.",
     "Data <b>integration</b>: combine several sources.",
     "Data <b>selection</b>: pick the data relevant to the task.",
     "Data <b>transformation</b>: summarise, normalise or aggregate into a form ready for mining.",
     "<b>Data mining</b>: apply algorithms to extract patterns.",
     "<b>Pattern evaluation</b>: keep only the interesting patterns (by measures such as support, confidence, lift).",
     "<b>Knowledge presentation</b>: show the results with visualisations and reports.")
+ p("Steps 1–4 are <b>data preprocessing</b>, and often take most of the effort. Industry also uses <b>CRISP-DM</b>, with six phases: business understanding, data understanding, data preparation, modelling, evaluation, deployment.")
+ h("Kinds of task")
+ table(["Task", "Type", "Learning", "Example"],
  ["<b>Classification</b>", "Predictive", "<b>Supervised</b> (class labels known)", "Will this loan default? Yes / No"],
  ["<b>Regression</b> (numeric prediction)", "Predictive", "Supervised", "Predict next month's sales value"],
  ["<b>Clustering</b>", "Descriptive", "<b>Unsupervised</b> (no labels)", "Group customers by buying behaviour"],
  ["<b>Association rules</b>", "Descriptive", "Unsupervised", "People who buy bread also buy butter (market-basket analysis)"],
  ["Outlier (anomaly) detection", "Descriptive", "Usually unsupervised", "Credit-card fraud"],
  ["Sequential patterns", "Descriptive", "Unsupervised", "Buy a phone, then a cover within a week"],
  ["Summarisation / characterisation", "Descriptive", "—", "Profile of customers who spend over ₹1 lakh a year"])
+ h("Types of attribute")
+ table(["Type", "Meaning", "Example", "Allowed operations"],
  ["<b>Nominal</b>", "Names or categories, no order", "Colour, city", "=, ≠ (mode)"],
  ["<b>Binary</b>", "Two values. <b>Symmetric</b> if both equally important (gender); <b>asymmetric</b> if one matters more (test positive)", "Smoker yes/no", "=, ≠"],
  ["<b>Ordinal</b>", "Ordered categories, gaps not equal", "Small &lt; medium &lt; large; grades", "&lt;, &gt; (median)"],
  ["<b>Interval</b>", "Numeric, no true zero", "Temperature in °C, calendar year", "+, − (mean)"],
  ["<b>Ratio</b>", "Numeric with a true zero", "Salary, age, weight", "+, −, ×, ÷ ('twice as much' makes sense)"])
+ h("Data preprocessing")
+ table(["Step", "Problems handled", "Techniques"],
  ["<b>Cleaning</b>", "Missing values, noise, inconsistencies", "Missing: ignore the row, fill a constant, fill the <b>mean</b> (or the class mean), fill the most probable value (regression). Noise: <b>binning</b>, regression, outlier analysis"],
  ["<b>Integration</b>", "Same thing named differently; duplicate attributes", "Entity identification; detect redundancy with <b>correlation</b> (numeric) or the <b>χ² test</b> (nominal)"],
  ["<b>Reduction</b>", "Too much data", "<b>Dimensionality</b> reduction (PCA, attribute subset selection), <b>numerosity</b> reduction (sampling, histograms, clustering), compression"],
  ["<b>Transformation</b>", "Different scales and formats", "<b>Normalisation</b>, discretisation, concept hierarchies (city → state), aggregation"])
+ h("Normalisation formulas")
+ ul("<b>Min-max</b>: v′ = (v − min) / (max − min) × (new_max − new_min) + new_min. Maps values into a chosen range such as [0, 1]. Sensitive to outliers.",
     "<b>Z-score</b>: v′ = (v − mean) / standard deviation. Useful when min and max are unknown or there are outliers.",
     "<b>Decimal scaling</b>: v′ = v / 10<sup>j</sup>, with j the smallest integer that makes every |v′| &lt; 1.")
+ example("Income ranges from ₹12,000 to ₹98,000. Normalise v = 73,600 to [0, 1].<br>"
          "<b>Min-max</b>: (73,600 − 12,000) / (98,000 − 12,000) = 61,600 / 86,000 = <b>0.716</b>.<br>"
          "<b>Z-score</b> (mean 54,000, standard deviation 16,000): (73,600 − 54,000) / 16,000 = 19,600 / 16,000 = <b>1.225</b>.<br>"
          "<b>Decimal scaling</b>: values from −986 to 917. The largest |v| is 986, so j = 3: −986 → <b>−0.986</b>, 917 → <b>0.917</b>.", label="Worked example: normalisation")
+ h("Binning (smoothing noisy data)")
+ example("Sorted prices: 4, 8, 15, 21, 21, 24, 25, 28, 34. Split into 3 <b>equal-frequency</b> (equal-depth) bins of 3 values each:<br>"
          "Bin 1: 4, 8, 15 · Bin 2: 21, 21, 24 · Bin 3: 25, 28, 34.<br>"
          "<b>Smoothing by bin means</b>: 9, 9, 9 · 22, 22, 22 · 29, 29, 29.<br>"
          "<b>Smoothing by bin boundaries</b> (each value replaced by the nearer of the bin's min and max): 4, 4, 15 · 21, 21, 24 · 25, 25, 34.<br>"
          "<b>Equal-width</b> bins instead split the range into equal intervals: range 4–34 in 3 bins of width 10 → [4, 14), [14, 24), [24, 34].", label="Worked example: binning")
+ trap("Classification = <b>supervised</b>; clustering = <b>unsupervised</b>. Data mining is only <b>one step</b> of KDD. Temperature in °C is <b>interval</b> (no true zero); salary is <b>ratio</b>. Min-max uses min and max; z-score uses mean and standard deviation.")
)),

S("d-assoc", "Association Rules: Support, Confidence, Lift, Apriori and FP-Growth", (
plain("<b>Association rule mining</b> finds items that appear together often, like 'customers who buy bread also buy butter'. A rule <b>X → Y</b> means: when X is in a basket, Y tends to be too. X and Y are <b>itemsets</b> with no item in common.",
      analogy="A shopkeeper notices that most people who buy tea also buy biscuits, so she keeps them on the same shelf.")
+ h("Terms and measures")
+ ul("<b>Itemset</b>: a set of items; a <b>k-itemset</b> has k items. <b>Support count</b> σ(X): how many transactions contain X.",
     "<b>Support</b>(X → Y) = σ(X ∪ Y) / N. How often the items appear together in all N transactions.",
     "<b>Confidence</b>(X → Y) = σ(X ∪ Y) / σ(X). Of the transactions with X, the fraction that also have Y.",
     "<b>Lift</b>(X → Y) = confidence / support(Y) = support(X ∪ Y) / (support(X) × support(Y)). Lift &gt; 1: positively related; = 1: independent; &lt; 1: negatively related.",
     "A <b>frequent itemset</b> has support ≥ minimum support. A rule is <b>strong</b> if it meets both minimum support and minimum confidence.",
     "Mining is two steps: (1) find all frequent itemsets — the expensive part; (2) generate strong rules from them.")
+ example("Transactions: T1 {Bread, Milk}, T2 {Bread, Butter}, T3 {Bread, Milk, Butter}, T4 {Milk, Butter}, T5 {Bread, Milk}. Rule Bread → Milk. "
          "Bread appears in 4, Bread and Milk together in 3, Milk in 4. Support = 3/5 = <b>60%</b>. Confidence = 3/4 = <b>75%</b>. Lift = 0.75 / 0.8 = <b>0.94</b> (slightly below 1, so not a useful rule despite high confidence).", label="Worked example: measures")
+ example("1,000 bills: 100 contain tea, 200 contain biscuits, 60 contain both. Rule tea → biscuits: support = 60/1,000 = <b>6%</b>; confidence = 60/100 = <b>60%</b>; lift = 0.60 / 0.20 = <b>3</b>. Tea buyers are three times as likely as an average shopper to buy biscuits.", label="Worked example: lift greater than 1")
+ h("How many itemsets and rules?")
+ p("With d distinct items there are <b>2<sup>d</sup> − 1</b> non-empty itemsets and <b>3<sup>d</sup> − 2<sup>d+1</sup> + 1</b> possible rules. For d = 5: 31 itemsets and 3<sup>5</sup> − 2<sup>6</sup> + 1 = 243 − 64 + 1 = <b>180</b> rules; for d = 6: 63 itemsets and <b>602</b> rules. This explosion is why pruning matters.")
+ h("Apriori algorithm (Agrawal and Srikant, 1994)")
+ plain("<b>Apriori property</b>: every subset of a frequent itemset is also frequent. Turned around (the <b>anti-monotone</b> property): if an itemset is infrequent, every superset of it is infrequent too, so it need not be counted.")
+ ol("Scan the database; count each item; keep those with enough support → L<sub>1</sub>.",
     "<b>Join</b>: make candidates C<sub>k</sub> by joining L<sub>k−1</sub> with itself (two itemsets that share their first k − 2 items).",
     "<b>Prune</b>: remove any candidate that has an infrequent (k − 1)-subset.",
     "Scan the database to count the remaining candidates; keep the frequent ones → L<sub>k</sub>.",
     "Repeat until no new frequent itemsets appear.")
+ example("Nine transactions, minimum support count = 2:<br>"
          "T1 {A, B, E}, T2 {B, D}, T3 {B, C}, T4 {A, B, D}, T5 {A, C}, T6 {B, C}, T7 {A, C}, T8 {A, B, C, E}, T9 {A, B, C}.<br>"
          "<b>Pass 1</b>: A 6, B 7, C 6, D 2, E 2. All ≥ 2, so L<sub>1</sub> = {A, B, C, D, E}.<br>"
          "<b>Pass 2</b>: C<sub>2</sub> = all 10 pairs. Counts: AB 4, AC 4, AD 1, AE 2, BC 4, BD 2, BE 2, CD 0, CE 1, DE 0. L<sub>2</sub> = {AB, AC, AE, BC, BD, BE}.<br>"
          "<b>Pass 3 — join</b> pairs of L<sub>2</sub> that share the first item: ABC, ABE, ACE, BCD, BCE, BDE. "
          "<b>Prune</b>: ACE (CE infrequent), BCD (CD), BCE (CE), BDE (DE) are removed. Count the rest: ABC 2, ABE 2. L<sub>3</sub> = {ABC, ABE}.<br>"
          "<b>Pass 4</b>: join ABC and ABE → ABCE; prune it because ACE is not frequent. C<sub>4</sub> is empty, so stop.<br>"
          "<b>Rules from {A, B, E}</b> with minimum confidence 70%: E → AB (2/2 = 100%), AE → B (2/2 = 100%), BE → A (2/2 = 100%) are strong; AB → E (2/4 = 50%), A → BE (2/6 = 33%), B → AE (2/7 = 29%) are not.", label="Worked example: Apriori step by step")
+ ul("<b>Drawbacks</b> of Apriori: it can generate a huge number of candidates, and needs one full database scan per level.",
     "Improvements: hash-based counting of pairs, transaction reduction (drop transactions with no frequent k-itemset), partitioning, sampling, dynamic itemset counting.")
+ h("FP-Growth (Han, Pei and Yin, 2000)")
+ ol("Scan 1: count items; drop infrequent ones; sort the frequent items by falling support.",
     "Scan 2: insert each transaction (items in that order) into an <b>FP-tree</b> (frequent-pattern tree). Shared prefixes share a path, so the tree is compact. A header table links all nodes of each item.",
     "Mine the tree item by item, from the least frequent: build its <b>conditional pattern base</b> (the paths leading to it) and a conditional FP-tree, and grow patterns recursively.")
+ p("FP-Growth needs <b>only two scans</b> and <b>no candidate generation</b>, so it is usually much faster than Apriori. Its drawback: the tree may not fit in memory for huge data.")
+ h("Closed and maximal frequent itemsets")
+ ul("<b>Closed</b>: frequent, and <b>no superset has the same support</b>. Closed itemsets keep full support information in less space.",
     "<b>Maximal</b>: frequent, and <b>no superset is frequent</b>. The smallest summary, but support counts of subsets are lost.",
     "Every maximal itemset is closed, but not the other way round.",
     "In the Apriori example: maximal = {BD, ABC, ABE}. AB (support 4) is closed (no superset has 4) but not maximal (ABC is frequent). E (support 2) is not closed, because ABE also has support 2.")
+ trap("Confidence = support(X ∪ Y) / support(<b>X</b>), not support(Y). High confidence can still mean lift &lt; 1. Apriori prunes with the <b>anti-monotone</b> property; FP-Growth needs <b>no candidate generation</b> and two scans. Maximal ⊂ closed ⊂ frequent.")
)),

S("d-classify", "Classification: Decision Trees, Naive Bayes, k-NN and Evaluation", (
plain("<b>Classification</b> learns a model from rows whose class is known (the <b>training set</b>), then predicts the class of new rows. It is checked on a separate <b>test set</b> that the model never saw.",
      analogy="A bank officer learns from past loan files which kinds of applicants repaid. Then she judges new applicants with that experience.")
+ h("Decision trees: choosing the split")
+ ul("<b>Entropy</b> (impurity) of a set: H = − Σ p<sub>i</sub> log<sub>2</sub> p<sub>i</sub>. It is 0 when all rows share one class and 1 for a 50–50 split of two classes.",
     "<b>Information gain</b> (ID3) = H(parent) − weighted average H(children). Split on the attribute with the <b>highest</b> gain.",
     "<b>Gain ratio</b> (C4.5) = gain / split information, where split info = − Σ (|D<sub>j</sub>|/|D|) log<sub>2</sub>(|D<sub>j</sub>|/|D|). It corrects information gain's bias towards attributes with many values (like an ID number).",
     "<b>Gini index</b> (CART) = 1 − Σ p<sub>i</sub><sup>2</sup>. 0 = pure; maximum 0.5 for two classes. Choose the split with the <b>lowest</b> weighted Gini. CART builds <b>binary</b> trees.")
+ example("The classic 'play tennis' data: 14 days, <b>9 Yes and 5 No</b>.<br>"
          "H(root) = −(9/14) log<sub>2</sub>(9/14) − (5/14) log<sub>2</sub>(5/14) = <b>0.940</b>.<br>"
          "Outlook: Sunny 5 days (2 Yes, 3 No), Overcast 4 (4 Yes, 0 No), Rain 5 (3 Yes, 2 No).<br>"
          "H(Sunny) = H(Rain) = 0.971; H(Overcast) = 0.<br>"
          "Weighted entropy = (5/14)(0.971) + (4/14)(0) + (5/14)(0.971) = <b>0.694</b>.<br>"
          "Gain(Outlook) = 0.940 − 0.694 = <b>0.247</b> (books that round early print 0.246).<br>"
          "Likewise Gain(Humidity) = 0.152, Gain(Wind) = 0.048, Gain(Temperature) = 0.029. <b>Outlook has the highest gain, so it is the root.</b> The Overcast branch is pure (always Yes) and becomes a leaf.<br>"
          "Gain ratio: split info for sizes 5, 4, 5 = 1.577, so gain ratio(Outlook) = 0.247 / 1.577 = <b>0.156</b>.<br>"
          "<b>Gini</b>: Gini(root) = 1 − (9/14)<sup>2</sup> − (5/14)<sup>2</sup> = <b>0.459</b>. Gini(Sunny) = Gini(Rain) = 1 − 0.4<sup>2</sup> − 0.6<sup>2</sup> = 0.48, Gini(Overcast) = 0. Weighted = (10/14)(0.48) = <b>0.343</b>.", label="Worked example: entropy, gain and Gini")
+ ul("<b>Overfitting</b>: the tree grows until it fits every training row, including noise, and then does badly on new data. Cure: <b>pruning</b>. <b>Pre-pruning</b> stops growing early (minimum gain, maximum depth); <b>post-pruning</b> grows the full tree and then cuts weak branches.",
     "<b>Underfitting</b>: the model is too simple to capture the pattern.",
     "Trees are easy to read as IF–THEN rules: IF Outlook = Overcast THEN Play = Yes.",
     "<b>Random forest</b>: many trees, each trained on a random sample of rows and attributes; they vote (an <b>ensemble</b> method, like bagging and boosting).")
+ h("Naive Bayes")
+ plain("Uses <b>Bayes' theorem</b>: P(class | X) = P(X | class) × P(class) / P(X). It is 'naive' because it assumes the attributes are <b>independent</b> of each other, given the class. Then P(X | class) is just the product of P(x<sub>i</sub> | class). Pick the class with the larger product (P(X) is the same for both, so it can be ignored).")
+ example("Same tennis data. New day X = (Outlook = Sunny, Temperature = Cool, Humidity = High, Wind = Strong).<br>"
          "Counts among the 9 Yes days: Sunny 2, Cool 3, High 3, Strong 3. Among the 5 No days: Sunny 3, Cool 1, High 4, Strong 3.<br>"
          "<b>Yes</b>: (9/14) × (2/9) × (3/9) × (3/9) × (3/9) = <b>0.0053</b>.<br>"
          "<b>No</b>: (5/14) × (3/5) × (1/5) × (4/5) × (3/5) = <b>0.0206</b>.<br>"
          "0.0206 &gt; 0.0053, so predict <b>Play = No</b>. Normalised, P(No | X) = 0.0206 / (0.0206 + 0.0053) ≈ <b>0.80</b>.", label="Worked example: Naive Bayes")
+ p("<b>Zero-frequency problem</b>: if a value never appears with a class, one factor is 0 and wipes out the whole product. Fix: <b>Laplace smoothing</b> — add 1 to every count.")
+ h("k-Nearest Neighbour (k-NN)")
+ plain("A new point gets the <b>majority class of its k nearest</b> training points (usually by Euclidean distance). There is no training step — all work happens at prediction time, so it is a <b>lazy learner</b>. Use an odd k for two classes to avoid ties, and normalise attributes first so that one large-valued attribute does not dominate.")
+ example("Training points: Blue (4, 3), (5, 4), (6, 5); Red (3, 1), (2, 2), (1, 1). Classify q = (4, 2).<br>"
          "Distances: (4, 3) Blue 1.000; (3, 1) Red 1.414; (2, 2) Red 2.000; (5, 4) Blue 2.236; (1, 1) Red 3.162; (6, 5) Blue 3.606.<br>"
          "<b>k = 1</b>: nearest is Blue → <b>Blue</b>. <b>k = 3</b>: Blue, Red, Red → <b>Red</b>. The answer depends on k.", label="Worked example: k-NN")
+ h("Other classifiers")
+ table(["Algorithm", "Key idea"],
  ["<b>Support Vector Machine</b> (SVM)", "Finds the boundary with the widest margin between classes; the <b>kernel trick</b> handles curved boundaries"],
  ["Neural network", "Layers of weighted units trained by <b>back-propagation</b> of errors"],
  ["Rule-based", "IF–THEN rules learned directly (for example, by sequential covering)"],
  ["Logistic regression", "Estimates the probability of a class with an S-shaped (sigmoid) curve; despite the name, it classifies"],
  ["<b>Eager vs lazy</b>", "Decision trees, Naive Bayes, SVM are <b>eager</b> (build a model first). k-NN is <b>lazy</b>"])
+ h("Evaluating a classifier: the confusion matrix")
+ table(["", "Predicted positive", "Predicted negative"],
  ["<b>Actually positive</b>", "<b>TP</b> (true positive)", "<b>FN</b> (false negative — a miss)"],
  ["<b>Actually negative</b>", "<b>FP</b> (false positive — a false alarm)", "<b>TN</b> (true negative)"])
+ ul("<b>Accuracy</b> = (TP + TN) / total. Misleading when classes are unbalanced (if 99% of transactions are genuine, 'always genuine' is 99% accurate and useless).",
     "<b>Precision</b> = TP / (TP + FP): of those flagged positive, how many really are.",
     "<b>Recall</b> (sensitivity, true positive rate) = TP / (TP + FN): of the real positives, how many were caught.",
     "<b>F1 score</b> = 2 × precision × recall / (precision + recall) — the harmonic mean.",
     "<b>Specificity</b> = TN / (TN + FP). <b>Error rate</b> = 1 − accuracy.",
     "<b>ROC curve</b>: true positive rate against false positive rate at different thresholds; the <b>AUC</b> (area under it) is 1 for perfect, 0.5 for random guessing.")
+ example("A fraud model is tested on 200 cases: TP = 40, FP = 10, FN = 20, TN = 130.<br>"
          "Accuracy = (40 + 130) / 200 = <b>0.85</b>. Precision = 40 / 50 = <b>0.80</b>. Recall = 40 / 60 = <b>0.667</b>.<br>"
          "F1 = 2 × 0.80 × 0.667 / (0.80 + 0.667) = <b>0.727</b>. Specificity = 130 / 140 = <b>0.929</b>.", label="Worked example: confusion matrix")
+ h("Testing methods")
+ ul("<b>Hold-out</b>: e.g. two-thirds of the data to train, one-third to test.",
     "<b>k-fold cross-validation</b>: split the data into k equal parts (folds); train on k − 1 and test on the remaining one; repeat k times so each fold is tested once; average the results. 10-fold is common.",
     "<b>Leave-one-out</b>: k-fold with k = number of rows.",
     "<b>Bootstrap</b>: sample with replacement for training; the rows never picked (about 36.8%) form the test set (the '.632 bootstrap').")
+ trap("Information gain → <b>highest</b> wins; Gini → <b>lowest</b> wins. ID3 = information gain, C4.5 = gain ratio, CART = Gini (binary splits). Naive Bayes assumes attributes are independent <b>given the class</b>. Precision is about false alarms (FP); recall is about misses (FN). k-NN is lazy.")
)),

S("d-cluster", "Clustering and Outlier Detection: k-Means, Hierarchical, DBSCAN", (
plain("<b>Clustering</b> puts similar objects in the same group (cluster) and different objects in different groups, <b>without any labels</b>. Good clustering has high similarity within a cluster and low similarity between clusters.",
      analogy="Sorting a pile of mixed coins by size and colour when no one has told you the coin names.")
+ h("Distance measures")
+ table(["Measure", "Formula for points x, y", "For (1, 2) and (4, 6)"],
  ["<b>Euclidean</b>", "√ Σ (x<sub>i</sub> − y<sub>i</sub>)<sup>2</sup>", "√(9 + 16) = <b>5</b>"],
  ["<b>Manhattan</b> (city block)", "Σ |x<sub>i</sub> − y<sub>i</sub>|", "3 + 4 = <b>7</b>"],
  ["Minkowski", "(Σ |x<sub>i</sub> − y<sub>i</sub>|<sup>p</sup>)<sup>1/p</sup>; p = 1 Manhattan, p = 2 Euclidean", "—"],
  ["Supremum (Chebyshev)", "max |x<sub>i</sub> − y<sub>i</sub>|", "max(3, 4) = <b>4</b>"],
  ["<b>Jaccard</b> (asymmetric binary)", "f<sub>11</sub> / (f<sub>11</sub> + f<sub>10</sub> + f<sub>01</sub>) — ignores matching 0s", "For 10110 and 11100: 2 / (2 + 1 + 1) = <b>0.5</b>"],
  ["Cosine similarity", "x · y / (|x| |y|)", "Used for text documents"])
+ h("Partitioning: k-means")
+ ol("Choose k and pick k initial centres (means).",
     "Assign every point to the <b>nearest</b> centre.",
     "Recompute each centre as the <b>mean</b> of its points.",
     "Repeat steps 2–3 until no point changes cluster.")
+ example("Points: 2, 3, 4, 10, 11, 12, 20, 25, 30. k = 2, initial means m<sub>1</sub> = 2, m<sub>2</sub> = 12.<br>"
          "<b>Iteration 1</b>: C1 = {2, 3, 4}, C2 = {10, 11, 12, 20, 25, 30}. New means 3 and 18.<br>"
          "<b>Iteration 2</b>: 10 is now nearer 3 (distance 7) than 18 (distance 8). C1 = {2, 3, 4, 10}, C2 = {11, 12, 20, 25, 30}. Means 4.75 and 19.6.<br>"
          "<b>Iteration 3</b>: 11 (6.25 vs 8.6) and 12 (7.25 vs 7.6) move to C1. C1 = {2, 3, 4, 10, 11, 12}, C2 = {20, 25, 30}. Means <b>7</b> and <b>25</b>.<br>"
          "<b>Iteration 4</b>: no point moves, so stop. Final clusters {2, 3, 4, 10, 11, 12} and {20, 25, 30}.", label="Worked example: k-means")
+ ul("k-means minimises the <b>sum of squared errors</b> (SSE) within clusters. Time is about O(n·k·t) for n points and t iterations, so it is fast.",
     "Weaknesses: k must be given (try several k and use the <b>elbow method</b>); the result depends on the starting centres (a <b>local</b> optimum); it finds only round (convex) clusters of similar size; it is <b>sensitive to outliers</b>; it needs numeric data (the mean must make sense).",
     "<b>k-medoids</b> (PAM): uses an actual data point (the most central one) as each centre, so outliers pull it less. <b>k-modes</b> handles categorical data.")
+ h("Hierarchical clustering")
+ plain("<b>Agglomerative</b> (bottom-up, AGNES): start with each point as its own cluster and repeatedly merge the two closest. <b>Divisive</b> (top-down, DIANA): start with one cluster and split. The result is a tree called a <b>dendrogram</b>; cutting it at a height gives clusters. No k is needed in advance, but merges cannot be undone.")
+ table(["Linkage", "Distance between two clusters", "Behaviour"],
  ["<b>Single</b> link (MIN)", "The <b>closest</b> pair of points", "Can find long, thin shapes; suffers from <b>chaining</b>"],
  ["<b>Complete</b> link (MAX)", "The <b>farthest</b> pair of points", "Compact, round clusters; sensitive to outliers"],
  ["Average link", "Average of all pairwise distances", "In between"],
  ["Centroid / Ward", "Distance between means / increase in SSE", "Ward tends to give equal-size clusters"])
+ example("Points on a line: A = 0, B = 2, C = 5, D = 7.5, E = 11.<br>"
          "Both methods first merge A, B (distance 2), then C, D (2.5).<br>"
          "<b>Single link</b>: d({A,B}, {C,D}) = min = 5 − 2 = 3; d(E, {C,D}) = 11 − 7.5 = 3.5. Merge {A,B} with {C,D} at 3, then E joins at 3.5.<br>"
          "<b>Complete link</b>: d({A,B}, {C,D}) = max = 7.5 − 0 = 7.5; d(E, {C,D}) = 11 − 5 = 6; d(E, {A,B}) = 11. Merge E with {C,D} at 6, then everything at 11.<br>"
          "Same data, <b>different trees</b>: single link gives ((A,B),(C,D)),E; complete link gives (A,B),((C,D),E).", label="Worked example: single vs complete link")
+ p("BIRCH (uses a CF-tree) and CHAMELEON are hierarchical methods for large data.")
+ h("Density-based: DBSCAN")
+ ul("Two settings: <b>ε (eps)</b>, the neighbourhood radius, and <b>MinPts</b>, the minimum number of points in that radius.",
     "<b>Core point</b>: has at least MinPts points (itself included) within ε. <b>Border point</b>: not core, but within ε of a core point. <b>Noise</b>: neither — reported as an outlier.",
     "A cluster = core points that are density-connected, plus their border points.",
     "Strengths: finds clusters of <b>any shape</b>, does not need k, labels noise. Weakness: struggles when clusters have very different densities; choosing ε is tricky. <b>OPTICS</b> eases this.")
+ p("Other families: <b>grid-based</b> (STING, CLIQUE — divide space into cells; fast) and <b>model-based</b> (EM with Gaussian mixtures — each point gets a probability for each cluster).")
+ h("Judging clusters")
+ p("<b>Silhouette coefficient</b> for a point: s = (b − a) / max(a, b), where a = average distance to its own cluster and b = average distance to the nearest other cluster. It ranges from −1 to +1; near +1 is good, near 0 means on a border, negative means probably in the wrong cluster.")
+ h("Outlier detection")
+ ul("Kinds: <b>global</b> (far from everything — a ₹50 lakh card payment), <b>contextual</b> (unusual in its context — 30 °C in Delhi in January) and <b>collective</b> (a group that is odd together — many small payments from one card within minutes).",
     "<b>Statistical</b>: flag values with |z-score| &gt; 3, or outside the <b>IQR fences</b> [Q1 − 1.5 × IQR, Q3 + 1.5 × IQR].",
     "<b>Distance-based</b>: few neighbours within a radius. <b>Density-based</b>: <b>LOF</b> (local outlier factor) compares a point's density with its neighbours'.",
     "An outlier is not always an error: in fraud detection it is exactly what we want to find.")
+ example("Q1 = 20, Q3 = 40, so IQR = 20. Lower fence = 20 − 1.5 × 20 = <b>−10</b>; upper fence = 40 + 1.5 × 20 = <b>70</b>. A value of 85 is an outlier; 65 is not.", label="Worked example: IQR rule")
+ trap("k-means needs k and is sensitive to outliers; k-medoids is more robust. Single link = closest pair (chaining); complete link = farthest pair. DBSCAN needs ε and MinPts, finds any shape and marks noise. A dendrogram comes from <b>hierarchical</b> clustering.")
)),

S("d-bigdata", "Big Data: Hadoop, HDFS, MapReduce, YARN, Spark and Text / Web Mining", (
plain("<b>Big data</b> is data too large, too fast or too varied for one ordinary database server. The answer is to split it over a <b>cluster</b> of many cheap machines and to send the <b>computation to the data</b> rather than the data to the computation.",
      analogy="Counting every vote in India: no single officer could do it, so thousands of counting centres each count their own boxes, then the totals are added up. That is exactly the MapReduce idea.")
+ h("The V's")
+ table(["V", "Meaning", "Example"],
  ["<b>Volume</b>", "Huge size", "Petabytes of transaction logs"],
  ["<b>Velocity</b>", "Speed of arrival and processing", "Millions of UPI payments per hour, sensor streams"],
  ["<b>Variety</b>", "Many forms: structured, semi-structured (JSON, XML), unstructured (text, images, video)", "Tweets, CCTV footage"],
  ["<b>Veracity</b>", "Quality and trustworthiness", "Fake reviews, faulty sensors"],
  ["<b>Value</b>", "Usefulness for decisions", "Fraud caught, sales gained"])
+ p("The original three V's (volume, velocity, variety) come from <b>Doug Laney</b> (2001); veracity and value make the common '5 V's'. Some lists add variability and visualisation.")
+ h("Hadoop")
+ ul("Open-source Apache framework created by <b>Doug Cutting</b> and Mike Cafarella, based on Google's papers on the <b>Google File System</b> (2003) and <b>MapReduce</b> (2004). Named after a toy elephant. Written in <b>Java</b>.",
     "Core parts: <b>HDFS</b> (storage), <b>MapReduce</b> (processing), <b>YARN</b> (resource management, from Hadoop 2) and Hadoop Common (shared libraries).",
     "Designed for commodity hardware, where failures are normal: it handles them by replication and by re-running failed tasks.")
+ h("HDFS — Hadoop Distributed File System")
+ table(["Part", "Role"],
  ["<b>NameNode</b> (master)", "Keeps the <b>metadata</b>: the file-system tree and which blocks make up each file and where they are. Stores no file data. In Hadoop 1 it was a single point of failure; Hadoop 2 added a standby NameNode for high availability"],
  ["<b>DataNode</b> (workers)", "Store the actual <b>blocks</b>; send a <b>heartbeat</b> (every 3 seconds by default) and block reports to the NameNode"],
  ["<b>Secondary NameNode</b>", "Periodically merges the edit log into the fsimage (a <b>checkpoint</b>). It is <b>not</b> a backup or hot standby"])
+ ul("Default <b>block size 128 MB</b> (64 MB in Hadoop 1). Large blocks keep the metadata small and make reads mostly sequential.",
     "Default <b>replication factor 3</b>. Rack-aware placement: the first copy on the writer's node, the second on a node in a <b>different rack</b>, the third on another node in that same second rack.",
     "<b>Write once, read many</b>: files can be appended to, but not edited in the middle. Built for large streaming reads, not many small files or low-latency random access.")
+ example("A 500 MB file with 128 MB blocks: 500 / 128 = 3.9 → <b>4 blocks</b> (three of 128 MB and one of 116 MB — the last block uses only the space it needs). With replication 3 there are 4 × 3 = <b>12 block copies</b>, using about 500 × 3 = <b>1,500 MB</b> of raw disk.<br>"
          "A 1 GB (1,024 MB) file: 8 blocks × 3 = <b>24 block copies</b>.", label="Worked example: HDFS blocks")
+ h("MapReduce: word count")
+ ol("<b>Input split</b>: the input is cut into splits (usually one per block); one <b>map task</b> per split, run on the node that holds the block (data locality).",
     "<b>Map</b>: for each record emit (key, value) pairs.",
     "<b>Shuffle and sort</b>: all pairs with the same key are sent to the same reducer, sorted by key. A <b>partitioner</b> decides which reducer (by default hash(key) mod number of reducers).",
     "<b>Reduce</b>: combine all values for one key into the result.")
+ code("""
Input  : line 1 "deer bear river"     line 2 "car car river"     line 3 "deer car bear"

Map    : (deer,1) (bear,1) (river,1) | (car,1) (car,1) (river,1) | (deer,1) (car,1) (bear,1)

Shuffle: bear  -> [1, 1]
         car   -> [1, 1, 1]
         deer  -> [1, 1]
         river -> [1, 1]

Reduce : (bear,2) (car,3) (deer,2) (river,2)
""")
+ ul("A <b>combiner</b> is a 'mini-reducer' run on each mapper's output before the shuffle — mapper 2 could send (car, 2) instead of two (car, 1) pairs — cutting network traffic.",
     "Weakness: every job writes its results to disk, so programs that loop many times (machine learning, graph algorithms) are slow.")
+ h("YARN (Yet Another Resource Negotiator)")
+ table(["Part", "Role"],
  ["<b>ResourceManager</b>", "One per cluster; gives out resources to applications (the scheduler)"],
  ["<b>NodeManager</b>", "One per node; launches and watches <b>containers</b> (bundles of CPU and memory)"],
  ["<b>ApplicationMaster</b>", "One per application; asks for containers and tracks its tasks"])
+ p("In Hadoop 1, the <b>JobTracker</b> and <b>TaskTrackers</b> did both resource management and job tracking, and only MapReduce could run. YARN separates the two, so Spark and other engines share the same cluster.")
+ h("Apache Spark")
+ ul("Processes data <b>in memory</b>, so jobs that reuse data (iterative or interactive) run many times faster than disk-based MapReduce. Written in Scala; APIs in Scala, Java, Python (PySpark), R and SQL.",
     "<b>RDD</b> (Resilient Distributed Dataset): an <b>immutable</b>, partitioned collection spread over the cluster. 'Resilient' because each RDD remembers its <b>lineage</b> (how it was built), so a lost partition is recomputed rather than restored from a copy.",
     "<b>Transformations</b> (map, filter, join) are <b>lazy</b> — they only record the plan. <b>Actions</b> (count, collect, save) trigger the work. Spark builds a <b>DAG</b> of stages and optimises it.",
     "Higher-level APIs: DataFrames and <b>Spark SQL</b>, Structured Streaming, <b>MLlib</b> (machine learning), GraphX (graphs). Can run on YARN, Kubernetes or standalone, and read from HDFS, S3, Cassandra and more.")
+ h("The Hadoop ecosystem")
+ table(["Tool", "What it does"],
  ["<b>Hive</b>", "Data warehouse on Hadoop with a SQL-like language, <b>HiveQL</b>; started at Facebook. Keeps table definitions in a <b>metastore</b>; schema-on-read"],
  ["<b>Pig</b>", "Data-flow scripts in <b>Pig Latin</b>; started at Yahoo"],
  ["<b>HBase</b>", "Column-family NoSQL store on HDFS for fast random reads and writes (see [[d-nosql]])"],
  ["Sqoop", "Bulk transfer between relational databases and Hadoop (Apache retired the project in 2021, but it is still asked in exams)"],
  ["Flume", "Collects and moves large volumes of log data into HDFS"],
  ["<b>Kafka</b>", "Distributed publish–subscribe log for real-time data streams"],
  ["<b>ZooKeeper</b>", "Coordination service: configuration, naming, leader election, locks"],
  ["Oozie", "Workflow scheduler for Hadoop jobs"],
  ["Mahout", "Machine-learning library"])
+ h("Text mining")
+ ul("Steps: <b>tokenisation</b> (split into words), <b>stop-word removal</b> (drop 'the', 'is', 'of'), <b>stemming</b> (connected, connecting → 'connect') or lemmatisation (better → 'good'), then represent each document as a vector of term weights (the <b>bag-of-words</b> or vector space model).",
     "<b>TF-IDF</b>: weight = TF × IDF, where TF = how often the term appears in this document and IDF = log(N / number of documents containing the term). A word common in one document but rare overall gets a high weight; a word found everywhere gets a weight near 0.",
     "Tasks: document classification (spam filtering), clustering, sentiment analysis, information extraction, summarisation. Measures: precision and recall, as in [[d-classify]].")
+ example("A 100-word document contains 'warehouse' 3 times, so TF = 3 / 100 = 0.03. The collection has 10,000 documents and 100 of them contain 'warehouse', so IDF = log<sub>10</sub>(10,000 / 100) = log<sub>10</sub>(100) = 2. TF-IDF = 0.03 × 2 = <b>0.06</b>.", label="Worked example: TF-IDF")
+ h("Web mining")
+ table(["Type", "Mines", "Example"],
  ["<b>Web content mining</b>", "Text, images and data on the pages", "Classifying news articles"],
  ["<b>Web structure mining</b>", "The <b>hyperlink graph</b> between pages", "<b>PageRank</b>, <b>HITS</b>"],
  ["<b>Web usage mining</b>", "Server logs and click-streams", "Which pages users visit in sequence"])
+ ul("<b>PageRank</b> (Brin and Page, Google, 1998): a page is important if important pages link to it. PR(A) = (1 − d) + d × Σ PR(T)/C(T) over pages T linking to A, where C(T) is T's number of out-links and d (damping factor) is usually 0.85. (Some books divide 1 − d by the number of pages.)",
     "<b>HITS</b> (Kleinberg): each page gets two scores — a good <b>hub</b> links to many good authorities; a good <b>authority</b> is linked to by many good hubs.")
+ trap("NameNode holds <b>metadata only</b>; DataNodes hold the blocks. The Secondary NameNode is a <b>checkpointing</b> helper, not a backup. Default block 128 MB (Hadoop 2+), replication 3. In MapReduce the order is map → shuffle and sort → reduce. Spark transformations are <b>lazy</b>; RDDs are immutable and rebuilt from lineage. Hive = HiveQL; Pig = Pig Latin.")
)),
]
