from h import S, plain, key, trap, note, h, p, ul, ol, table, example

PART = "Part 5 — Functional Dependencies and Normalisation"
NAV = "FDs &amp; Normalisation"

SECTIONS = [

S("d-fd", "Functional Dependencies and Armstrong's Axioms", (
plain("<b>X → Y</b> (X functionally determines Y) means: whenever two rows have the same X value, they must have the same Y value. 'Roll_No → Name': one roll number can never belong to two names. X is the <b>determinant</b>; Y is the <b>dependent</b>.",
      "Why we care: FDs are the rules that tell us which data is repeated. If Dept → HOD, then the HOD's name is a fact about the department, not about the student. Storing it in every student row repeats it. Normalisation uses FDs to find and remove such repetition.",
      analogy="Knowing a car's number plate tells you its owner. Knowing the owner does not always tell you the plate, because one person can own two cars.")
+ h("Types of FD")
+ table(["Type", "Condition", "Example"],
  ["<b>Trivial</b>", "Y ⊆ X", "AB → A"],
  ["<b>Non-trivial</b>", "Y ⊄ X", "AB → C"],
  ["Completely non-trivial", "X ∩ Y = ∅", "A → B"],
  ["<b>Full</b> functional dependency", "Y depends on all of X, not on any proper part", "{Roll, Course} → Marks"],
  ["<b>Partial</b> dependency", "Y depends on a <b>proper part</b> of a candidate key", "{Roll, Course} → Name, but Roll → Name alone"],
  ["<b>Transitive</b> dependency", "X → Y and Y → Z (Y is not a key), so X → Z indirectly", "Roll → Dept, Dept → HOD"],
  ["Multivalued (MVD)", "X →→ Y: X decides a <b>set</b> of Y values, independent of other columns", "Course →→ Teacher (section [[d-nf45]])"])
+ h("Where FDs come from")
+ ul("An FD is a <b>rule about the real world</b> (the meaning of the data), not a pattern you notice in today's rows.",
     "From a table of sample rows you can <b>prove that an FD does not hold</b> (find two rows with the same X but different Y). You can <b>never prove</b> that it holds, because tomorrow's rows may break it.",
     "If X is unique in every row (no two rows share an X value), then X → every column holds in that sample, trivially.")
+ example("Sample rows of R(A, B, C): (1, x, p), (1, x, q), (2, y, p), (3, x, p). Which non-trivial FDs with one attribute on the right are <b>not broken</b> by this data? "
          "A → B: A = 1 gives x and x. Not broken. "
          "B → A: B = x gives 1 and 3. Broken. A → C: A = 1 gives p and q. Broken. B → C: x gives p and q. Broken. C → A and C → B: p gives 1, 2, 3 and x, y. Broken. "
          "AB → C: (1, x) gives p and q. Broken. BC → A: (x, p) gives 1 and 3. Broken. AC → B: every (A, C) pair is different, so it holds. "
          "<b>Answer: only A → B and AC → B</b> (and AC → B already follows from A → B).", "Worked example: reading FDs from rows")
+ h("Armstrong's axioms (sound and complete)")
+ table(["Rule", "Statement"],
  ["<b>Reflexivity</b>", "If Y ⊆ X, then X → Y"],
  ["<b>Augmentation</b>", "If X → Y, then XZ → YZ"],
  ["<b>Transitivity</b>", "If X → Y and Y → Z, then X → Z"],
  ["Union (derived)", "If X → Y and X → Z, then X → YZ"],
  ["Decomposition (derived)", "If X → YZ, then X → Y and X → Z"],
  ["Pseudo-transitivity (derived)", "If X → Y and WY → Z, then WX → Z"],
  ["Composition (derived)", "If X → Y and Z → W, then XZ → YW"])
+ ul("<b>Sound</b>: they never produce a wrong FD. <b>Complete</b>: they can produce every FD that follows from F.",
     "<b>F<sup>+</sup></b> (closure of F) is the set of all FDs that can be derived from F.",
     "Proofs of the derived rules, and how to test whether an FD is in F<sup>+</sup>, are in section [[d-fdproof]].")
+ trap("You may split the <b>right</b> side (A → BC gives A → B), but <b>never the left</b>: AB → C does <b>not</b> mean A → C. 'If AB → C, then A → C or B → C' is also false.")
+ trap("A sample table can only show that an FD is <b>violated</b>. If a question asks 'which FD holds in this instance', it means 'which FD is not broken by these rows'. It does not mean the FD is a rule of the schema.", "Exam trap: instance vs schema")
)),

S("d-fdproof", "Proving Rules from the Axioms and Testing Whether an FD Follows", (
plain("Only three rules are basic: reflexivity, augmentation and transitivity. Every other rule can be built from them. Knowing the short proofs helps in 'which rule is valid' questions. For numericals, the quick and safe tool is the <b>attribute closure</b>: X → Y follows from F exactly when Y ⊆ X<sup>+</sup>.")
+ h("Proofs of the derived rules")
+ table(["Rule", "Proof from the three axioms"],
  ["<b>Union</b>: X → Y, X → Z ⊢ X → YZ", "Augment X → Y with X: X → XY. Augment X → Z with Y: XY → YZ. Transitivity: X → YZ."],
  ["<b>Decomposition</b>: X → YZ ⊢ X → Y", "Reflexivity: YZ → Y. Transitivity with X → YZ: X → Y."],
  ["<b>Pseudo-transitivity</b>: X → Y, WY → Z ⊢ WX → Z", "Augment X → Y with W: WX → WY. Transitivity with WY → Z: WX → Z."],
  ["<b>Composition</b>: X → Y, Z → W ⊢ XZ → YW", "Augment X → Y with Z: XZ → YZ. Augment Z → W with Y: YZ → YW. Transitivity: XZ → YW."],
  ["<b>Left side can grow</b>: X → Y ⊢ XZ → Y", "Augment with Z: XZ → YZ. Decomposition: XZ → Y."],
  ["X → Y, XY → Z ⊢ X → Z", "Augment X → Y with X: X → XY. Transitivity with XY → Z: X → Z. (Looks wrong, but is true.)"])
+ h("Showing that a rule is false: give a counter-example table")
+ example("Claim: AB → C implies A → C. Take rows (A, B, C) = (1, 1, p) and (1, 2, q). AB → C holds (the two AB values differ). A → C fails (A = 1 gives p and q). <b>So the claim is false.</b> "
          "Second claim: A → B implies B → A. Take rows (A, B) = (1, x) and (2, x). A → B holds, B → A fails (x gives 1 and 2). <b>Also false.</b>", "Worked example: counter-example")
+ h("Is X → Y in F<sup>+</sup>? Use the closure")
+ ol("Compute X<sup>+</sup> using F (section [[d-closure]]).",
     "If every attribute of Y is in X<sup>+</sup>, then X → Y is in F<sup>+</sup>. Otherwise it is not.")
+ example("F = {A → B, B → C, CD → E}. Is AD → E implied? (AD)<sup>+</sup>: A, D → B → C → (CD → E) E. <b>Yes.</b> Is A → E implied? A<sup>+</sup> = ABC, no E. <b>No.</b> "
          "Derivation with axioms, for practice: A → B and B → C give A → C (transitivity). Augment with D: AD → CD. With CD → E, transitivity: <b>AD → E</b>.")
+ example("R(A, B, C, D), F = {AB → C, C → D, D → A}. Which of BD → C, BC → A, AC → B, D → C are in F<sup>+</sup>? "
          "(BD)<sup>+</sup> = B, D, A (D → A), C (AB → C) = ABCD: yes. (BC)<sup>+</sup> = B, C, D, A: yes. (AC)<sup>+</sup> = A, C, D: no B, so no. D<sup>+</sup> = AD: no C, so no. "
          "<b>Answer: BD → C and BC → A only.</b>", "Worked example: GATE-style 'which FD is implied'")
+ h("How many FDs are in F<sup>+</sup>?")
+ plain("For each non-empty set X, every non-empty Y ⊆ X<sup>+</sup> gives one FD X → Y (trivial ones included). So the count is the sum, over all non-empty X, of (2<sup>|X<sup>+</sup>|</sup> − 1).")
+ example("R(A, B), F = {A → B}. A<sup>+</sup> = AB: 3 FDs (A → A, A → B, A → AB). B<sup>+</sup> = B: 1 FD. (AB)<sup>+</sup> = AB: 3 FDs. <b>|F<sup>+</sup>| = 7.</b>")
+ example("R(A, B, C), F = {A → B, B → C}. Closures: A → ABC (7), B → BC (3), C → C (1), AB → ABC (7), AC → ABC (7), BC → BC (3), ABC → ABC (7). <b>|F<sup>+</sup>| = 7 + 3 + 1 + 7 + 7 + 3 + 7 = 35.</b>")
+ trap("Books differ on whether to count FDs with an empty left or right side. With the rule above (both sides non-empty, trivial FDs counted), R(A, B) with A → B gives 7. Read the question's convention before counting.")
)),

S("d-closure", "Attribute Closure and Finding Candidate Keys", (
plain("The <b>closure X<sup>+</sup></b> is the set of all attributes that X determines, directly or through a chain. If X<sup>+</sup> contains <b>every</b> attribute of R, X is a <b>super key</b>. If, in addition, no smaller part of X does this, X is a <b>candidate key</b>.",
      analogy="Think of X<sup>+</sup> as 'everything you can find out once you know X'. A roll number lets you look up the name, then the department, then the HOD: all of these are in Roll<sup>+</sup>.")
+ h("Closure algorithm")
+ ol("Start with X<sup>+</sup> = X.",
     "Look at each FD L → R. If all of L is already in X<sup>+</sup>, add R.",
     "Repeat until nothing new is added.")
+ example("F = {A → B, BC → D, D → E, E → C}. A<sup>+</sup> = {A, B} (BC → D needs C). (AC)<sup>+</sup>: {A, C} → A → B gives B → BC → D gives D → D → E gives E. <b>(AC)<sup>+</sup> = ABCDE</b>, so AC is a super key of R(ABCDE).")
+ h("Fast method to find all candidate keys")
+ ol("Put each attribute into one of three groups: appears <b>only on the left</b> or <b>nowhere</b> in F (call it the <b>core</b>), <b>only on the right</b>, or <b>on both sides</b>.",
     "The core must be in <b>every</b> candidate key. Attributes only on the right are in <b>no</b> candidate key.",
     "Find core<sup>+</sup>. If it is everything, the core is the <b>only</b> candidate key.",
     "Otherwise add 'both sides' attributes to the core, one at a time, then two at a time, and so on. Keep each set whose closure is everything and which contains no smaller key already found.")
+ p("Why step 2 works: an attribute that is never on a right side can never be 'reached' from other attributes, so a key must contain it. An attribute that is only on the right is always reached from others, so keeping it in a key would make the key non-minimal.")
+ example("R(A, B, C, D, E, F), F = {A → B, B → C, C → D, E → F}. A and E never appear on the right, so the core = AE. "
          "(AE)<sup>+</sup> = A, E, B, C, D, F = everything. <b>Only candidate key: AE.</b>")
+ example("R(A, B, C, D), F = {A → B, B → C, C → A}. D is never on the right, so D is in every key; D<sup>+</sup> = D. "
          "Add one attribute: (AD)<sup>+</sup> = ABCD, (BD)<sup>+</sup> = ABCD, (CD)<sup>+</sup> = ABCD. <b>Candidate keys: AD, BD, CD.</b> Prime attributes: A, B, C, D.")
+ example("R(A, B, C, D, E), F = {A → B, BC → E, ED → A}. C and D are never on the right, so the core = CD, and (CD)<sup>+</sup> = CD. "
          "Try one more: (ACD)<sup>+</sup> = A, C, D, B, E = all; (BCD)<sup>+</sup> = B, C, D, E, A = all; (CDE)<sup>+</sup> = C, D, E, A, B = all. <b>Candidate keys: ACD, BCD, CDE</b> (a frequently asked GATE-style question).")
+ key("Swap trick to find more keys: if a key K contains an attribute A, and some FD Y → A exists, then (K − A) ∪ Y is also a super key, so check whether it is a new candidate key. "
      "In the last example, ACD contains A and ED → A, so swap A for ED: <b>CDE</b>. CDE contains E and BC → E, so swap E for BC: <b>BCD</b>.", "Finding all keys")
+ trap("The attributes that never appear on any right side are always part of every key. If the core alone covers everything, there is exactly <b>one</b> candidate key, so stop searching.")
+ trap("An attribute that appears in <b>no FD at all</b> still belongs to the core. Students often forget it because it is 'not in the question'. Example: R(A, B, C) with only A → B has key <b>AC</b>, not A.")
+ p("Harder key questions (cycles, six or seven attributes, counting keys and super keys) are in section [[d-ckeys]].")
)),

S("d-ckeys", "Candidate Keys: Harder Cases and Counting Super Keys", (
plain("Bigger questions are solved with the same core method plus the swap trick. When FDs form <b>cycles</b> (A → B → C → A), every attribute in the cycle can stand in for the others, so there are several keys of the same size.")
+ example("R(A, B, C, D), F = {AB → C, C → D, D → A}. Core: B (never on the right); B<sup>+</sup> = B. "
          "(AB)<sup>+</sup> = A, B, C, D: key. (BC)<sup>+</sup> = B, C, D, A: key. (BD)<sup>+</sup> = B, D, A, C: key. "
          "<b>Candidate keys: AB, BC, BD.</b> Swap check: AB has A and D → A, so BD; BD has D and C → D, so BC. Same three.", "Worked example: a cycle")
+ example("R(A, B, C, D, E, F), F = {AB → C, C → D, D → B, E → F}. Core: A and E; (AE)<sup>+</sup> = AEF. "
          "Add one attribute: (ABE)<sup>+</sup> = all; (ACE)<sup>+</sup> = A, C, E, D, B, F = all; (ADE)<sup>+</sup> = A, D, E, B, C, F = all; (AEF)<sup>+</sup> = AEF, no. "
          "<b>Candidate keys: ABE, ACE, ADE (3 keys).</b> Prime: A, B, C, D, E. Non-prime: F.", "Worked example: six attributes")
+ example("R(A, B, C, D, E, F, G), F = {A → B, B → C, C → A, D → E, E → D, F → G}. "
          "F is never on the right: core = F, F<sup>+</sup> = FG. G is only on the right: in no key. "
          "{A, B, C} form a cycle, so any <b>one</b> of them brings the other two. {D, E} form a cycle, so any one of them brings the other. "
          "A key = F + one of {A, B, C} + one of {D, E}. <b>Number of candidate keys = 3 × 2 = 6</b>: ADF, AEF, BDF, BEF, CDF, CEF.", "Worked example: counting keys with seven attributes")
+ example("R(A, B, C, D, E, F), F = {AB → C, C → A, DE → F, F → D}. Core: B, E. Because of AB → C and C → A, with B present A and C replace each other. Because of DE → F and F → D, with E present D and F replace each other. "
          "<b>Keys: ABDE, ABEF, BCDE, BCEF (4 keys).</b> Every attribute is prime.")
+ key("If the FDs split into groups that share no attributes, then the number of candidate keys = the <b>product</b> of the number of choices in each group.", "Product rule")
+ h("Counting super keys")
+ plain("A super key is any set that contains at least one candidate key. With n attributes, a candidate key of k attributes can be extended by any subset of the other n − k attributes, so it gives <b>2<sup>n−k</sup></b> super keys. When there are several keys, use inclusion–exclusion so that sets containing two keys are not counted twice.")
+ table(["Candidate keys", "Super keys"],
  ["One key K", "2<sup>n − |K|</sup>"],
  ["Two keys K1, K2", "2<sup>n − |K1|</sup> + 2<sup>n − |K2|</sup> − 2<sup>n − |K1 ∪ K2|</sup>"],
  ["Three keys K1, K2, K3", "Add the three singles, subtract the three pairs (using unions), add back the triple"])
+ example("R(A, B, C, D). (1) Only key A: 2<sup>3</sup> = <b>8</b>. "
          "(2) Keys A and B: 2<sup>3</sup> + 2<sup>3</sup> − 2<sup>2</sup> = <b>12</b>. "
          "(3) Keys AB and CD: 2<sup>2</sup> + 2<sup>2</sup> − 2<sup>0</sup> = <b>7</b>. "
          "(4) Keys A, B and C: 3 × 2<sup>3</sup> − 3 × 2<sup>2</sup> + 2<sup>1</sup> = 24 − 12 + 2 = <b>14</b>. Check: all 16 subsets except ∅ and {D} = 14.", "Worked example: super key counts")
+ example("R(A, B, C, D, E) with keys AB and BC: 2<sup>3</sup> + 2<sup>3</sup> − 2<sup>5−3</sup> = 8 + 8 − 4 = <b>12 super keys</b>.")
+ example("R(A, B, C, D), F = {A → B, B → C, C → A}. Keys AD, BD, CD. A super key must contain D and at least one of A, B, C. Subsets of {A, B, C} that are non-empty: 2<sup>3</sup> − 1 = 7. <b>7 super keys.</b> "
          "Same idea for R(A, B, C, D, E) with keys ACD, BCD, CDE: must contain CD plus at least one of A, B, E, so again <b>7</b>.", "Worked example: super keys straight from FDs")
+ h("Limits worth remembering")
+ ul("Maximum number of <b>super keys</b> with n attributes: 2<sup>n</sup> − 1 (when every single attribute is a key).",
     "Maximum number of <b>candidate keys</b> with n attributes: C(n, ⌊n/2⌋). For n = 4 this is 6: every pair is a key, for example with F = {AB → CD, AC → BD, AD → BC, BC → AD, BD → AC, CD → AB}.",
     "Every relation has <b>at least one</b> candidate key (in the worst case, all attributes together).")
+ trap("Do not add super key counts of each key and stop. Sets that contain two keys get counted twice; subtract them. And remember that the full set of attributes is also a super key.")
)),

S("d-cover", "Minimal Cover and Equivalence of FD Sets", (
plain("A <b>minimal (canonical) cover</b> is the smallest set of FDs that means exactly the same as F: no extra FDs and no extra attributes. It is the first step of 3NF synthesis.",
      analogy="Like cleaning a rule book: remove rules that are already implied by others, and remove words from a rule that make no difference.")
+ h("Three steps")
+ ol("<b>Split</b> every right side into single attributes (A → BC becomes A → B, A → C).",
     "<b>Remove extraneous left-side attributes</b>: in XY → Z, drop Y if X<sup>+</sup> (using the full F) already contains Z.",
     "<b>Remove redundant FDs</b>: drop an FD if its right side is still in the closure of its left side computed <b>without</b> that FD.")
+ example("F = {A → BC, B → C, AB → D}. "
          "Step 1: A → B, A → C, B → C, AB → D. "
          "Step 2: in AB → D, A<sup>+</sup> = ABCD already contains D, so B is extraneous: AB → D becomes A → D. "
          "Step 3: is A → C redundant? Without it, A<sup>+</sup> = A, B, C, D (A → B, B → C) — yes, drop it. Check the others: none is redundant. "
          "<b>Minimal cover = {A → B, A → D, B → C}.</b>")
+ example("F = {A → BC, B → C, A → B, AB → C}. Step 1: A → B, A → C, B → C, A → B (duplicate, keep one), AB → C. "
          "Step 2: AB → C: A<sup>+</sup> = ABC contains C, so B is extraneous; it becomes A → C (already there). "
          "Step 3: A → C is redundant (A → B → C). <b>Minimal cover = {A → B, B → C}.</b>")
+ example("F = {A → B, B → A, A → C, B → C}. Either A → C or B → C can be dropped (each follows from the other via A ↔ B), but not both. "
          "So {A → B, B → A, A → C} and {A → B, B → A, B → C} are <b>both</b> minimal covers: a minimal cover need not be unique.")
+ h("Are two FD sets equivalent?")
+ plain("F and G are <b>equivalent</b> if F covers G <b>and</b> G covers F. 'F covers G' means every FD in G can be derived from F: for each X → Y in G, compute X<sup>+</sup> using F and check that it contains Y.")
+ example("F = {A → B, AB → C}, G = {A → B, A → C}. "
          "Using F: A<sup>+</sup> = ABC, so A → B and A → C hold, and F covers G. "
          "Using G: (AB)<sup>+</sup> = ABC, so AB → C holds, and G covers F. <b>F and G are equivalent.</b>")
+ example("F = {A → B, B → C}, G = {A → B, A → C}. F covers G (A<sup>+</sup> = ABC under F). But under G, B<sup>+</sup> = B, so B → C does not follow. "
          "<b>Not equivalent</b>: F says more than G.")
+ example("F = {A → B, B → C, C → A}, G = {A → C, C → B, B → A}. Under each set, A<sup>+</sup> = B<sup>+</sup> = C<sup>+</sup> = ABC. Every FD of one follows from the other. <b>Equivalent</b>, even though no FD is common to both.")
+ trap("Do step 2 (extraneous attributes) <b>before</b> step 3 (redundant FDs). In step 3, compute the closure <b>without</b> the FD you are testing. A minimal cover is not always unique. More subtle cases are in section [[d-cover2]].")
)),

S("d-cover2", "Minimal Cover: Subtle Points and a Big Example", (
plain("Most mistakes in minimal-cover questions come from doing the steps in the wrong order, using the wrong FD set for a closure, or dropping two attributes at once. This section shows each mistake with an example.")
+ h("Subtle points")
+ ul("<b>Testing a left-side attribute</b>: to test whether Y is extraneous in XY → Z, compute X<sup>+</sup> using the <b>whole current F, including XY → Z itself</b>. You are asking 'does X → Z already follow from F?'.",
     "<b>Testing a whole FD</b> (step 3): compute the closure <b>without</b> that FD. Otherwise every FD would look redundant.",
     "<b>One attribute at a time</b>: after you drop one attribute from a left side, test the next attribute against the new, shorter FD.",
     "<b>Right-side extraneous</b> attributes are handled by step 1 + step 3: after splitting, an extra right-side attribute is just a redundant single FD.",
     "<b>'Minimal' is not 'minimum'</b>: a minimal cover has nothing removable, but two minimal covers of the same F can have different numbers of FDs.")
+ example("F = {B → A, D → A, AB → D}. "
          "<b>Correct order.</b> Step 2: in AB → D, B<sup>+</sup> = B, A, D (B → A, then AB → D) contains D, so A is extraneous: B → D. Now F = {B → A, D → A, B → D}. Step 3: B → A is redundant (B → D → A). <b>Result {B → D, D → A}.</b> "
          "<b>Wrong order.</b> Step 3 first: no FD is redundant in the original F. Then step 2 turns AB → D into B → D, giving {B → A, D → A, B → D}, which still has the redundant B → A. "
          "<b>So the wrong order leaves a cover that is not minimal.</b>", "Worked example: why step 2 comes first")
+ example("F = {A → B, B → A, AB → C}. In AB → C, A is extraneous (B<sup>+</sup> = BAC) and B is also extraneous (A<sup>+</sup> = ABC). "
          "You may drop only <b>one</b> of them. Drop A: B → C. Now the left side has one attribute, so stop. "
          "<b>Minimal cover: {A → B, B → A, B → C}</b> (or, dropping B instead, {A → B, B → A, A → C}).", "Worked example: two attributes look extraneous")
+ h("A big example with two different answers")
+ p("R(A, B, C, D, E, G), F = {AB → C, C → A, BC → D, ACD → B, D → EG, BE → C, CG → BD, CE → AG}. This is a textbook example (Ullman) and its pattern is used in GATE-style questions.")
+ ol("<b>Split</b>: AB → C, C → A, BC → D, ACD → B, D → E, D → G, BE → C, CG → B, CG → D, CE → A, CE → G.",
     "<b>Extraneous left attributes</b>: in ACD → B, (CD)<sup>+</sup> = C, D, A, E, G, B contains B, so A is extraneous: CD → B. In CE → A, C<sup>+</sup> = CA contains A, so E is extraneous: C → A (a duplicate, drop it). No other left side can shrink (for example in AB → C, A<sup>+</sup> = A and B<sup>+</sup> = B).",
     "Now F = {AB → C, C → A, BC → D, CD → B, D → E, D → G, BE → C, CG → B, CG → D, CE → G}. Three FDs are redundant on their own: CD → B, CG → B and CG → D. Which ones you remove depends on the order.",
     "<b>Path 1</b>: remove CG → B (without it, (CG)<sup>+</sup> = C, G, A, D, E, then CD → B gives B). Now neither CD → B nor CG → D is redundant. <b>Cover 1 (9 FDs)</b>: AB → C, C → A, BC → D, CD → B, D → E, D → G, BE → C, CG → D, CE → G.",
     "<b>Path 2</b>: remove CD → B first (without it, (CD)<sup>+</sup> = C, D, A, E, G, then CG → B gives B). Now CG → D is redundant (CG → B, then BC → D); remove it. <b>Cover 2 (8 FDs)</b>: AB → C, C → A, BC → D, D → E, D → G, BE → C, CG → B, CE → G.")
+ key("Both covers are correct minimal covers of the same F. One has 9 FDs and the other has 8. If an MCQ asks for 'the number of FDs in the minimal cover', it is assuming a simpler F where the answer is unique.", "Lesson")
+ trap("Removing every FD that is redundant <b>in the original list</b> at once is wrong. In the example above, CD → B, CG → B and CG → D are each redundant, but removing all three loses information. Remove one, then re-test the rest.")
)),

S("d-nf12", "Why Normalise: Anomalies, 1NF and 2NF", (
plain("<b>Normalisation</b> means splitting a badly designed table into smaller, well-designed tables, to remove <b>redundancy</b> (repeated data) and the <b>anomalies</b> it causes. It was introduced by <b>Codd</b>.",
      "Each normal form removes one kind of 'wrong dependency'. The idea is the same every time: a fact should be stored in a table whose key is exactly what the fact depends on.",
      analogy="If a school writes the principal's phone number on every student's form, changing that number means fixing hundreds of forms, and missing one leaves wrong data.")
+ p("Example table: Student(Roll, Name, Dept, HOD), with Dept → HOD.")
+ table(["Anomaly", "What goes wrong"],
  ["<b>Insertion</b>", "You cannot record a new department and its HOD until some student joins it"],
  ["<b>Deletion</b>", "Deleting the last student of a department also deletes the HOD's information"],
  ["<b>Update (modification)</b>", "If the HOD changes, every student row of that department must change; missing one leaves the data inconsistent"])
+ h("First Normal Form (1NF)")
+ ul("Every value is <b>atomic</b>: no lists, no repeating groups and no composite values inside one cell.",
     "Fix: move each repeating value to its own row, or to a separate table.",
     "Example: Phone = '98…, 99…' in one cell breaks 1NF. Make a table StudentPhone(Roll, Phone).",
     "Repeating groups such as columns Phone1, Phone2, Phone3 are also a 1NF problem in spirit: the number of phones is fixed by the design and empty cells pile up.",
     "'Atomic' depends on use. A date or a full name can be treated as one value if the database never needs its parts.",
     "By definition, every relation in the relational model is already in 1NF.")
+ h("Second Normal Form (2NF)")
+ ul("In 1NF <b>and</b> there is <b>no partial dependency</b>: no non-prime attribute depends on a <b>proper part</b> of any candidate key.",
     "Example: Enrol(Roll, Course, Name, Marks), key {Roll, Course}. Roll → Name is partial (Name needs only half of the key). Not 2NF.",
     "Fix: Student(Roll, Name) and Enrol(Roll, Course, Marks).",
     "Why it matters: in Enrol, a student taking 5 courses has the name stored 5 times. Changing the name means 5 updates (update anomaly). A student with no course cannot be stored at all (insertion anomaly).",
     "If every candidate key is a <b>single attribute</b>, the relation is automatically in 2NF, because there is no 'part' of a key.",
     "The 2NF split is always lossless: the part of the key (Roll) is the key of the new table Student, and it is also the common column.")
+ example("R(A, B, C, D, E), F = {AB → C, A → D, B → E}. Only key: AB. A → D and B → E are partial dependencies (D and E are non-prime). <b>R is in 1NF only.</b> "
          "2NF decomposition: move each partial dependency out: <b>(A, D), (B, E), (A, B, C)</b>. Each piece now has no partial dependency.", "Worked example: 2NF decomposition")
+ trap("2NF is only about <b>non-prime</b> attributes depending on <b>part of</b> a key. A dependency like C → D, where C is not part of any key, is a <b>transitive</b> dependency and is checked by 3NF, not 2NF.")
+ trap("A partial dependency of a <b>prime</b> attribute on part of a key does not break 2NF. Example: R(A, B, C) with B → C and C → B has keys AB and AC. B → C has B as part of the key AB, but C is prime, so 2NF still holds.")
)),

S("d-nf3", "3NF, BCNF and Finding the Highest Normal Form", (
h("Third Normal Form (3NF)")
+ plain("In 2NF <b>and</b> there is no <b>transitive</b> dependency of a non-prime attribute on a key. The test used in exams: for <b>every</b> non-trivial FD X → A, at least one is true:",
        "(1) X is a <b>super key</b>, or (2) A is a <b>prime</b> attribute.",
        analogy="In a 3NF table, every ordinary column describes 'the key, the whole key, and nothing but the key' (Kent's famous line). HOD describes the department, not the student, so it does not belong in the student table.")
+ ul("Example: Student(Roll, Dept, HOD) with Roll → Dept, Dept → HOD. Dept is not a key and HOD is non-prime, so 3NF fails. Fix: (Roll, Dept) and (Dept, HOD).",
     "Why 3NF allows a prime right side: this small exception is what makes a <b>lossless and dependency-preserving</b> 3NF design always possible (section [[d-algo]]).")
+ h("Boyce–Codd Normal Form (BCNF)")
+ plain("Stricter: for every non-trivial FD X → A, <b>X must be a super key</b>. There is no exception for prime attributes. Every BCNF relation is in 3NF, but not the reverse.",
        analogy="BCNF says: only a full ID card may decide anything. 3NF lets a partial ID decide a part of another ID card.")
+ ul("Classic 3NF-but-not-BCNF case: Teach(Student, Subject, Teacher) with {Student, Subject} → Teacher and Teacher → Subject (each teacher teaches one subject). Keys: {Student, Subject} and {Student, Teacher}. Teacher → Subject: Teacher is not a super key, but Subject is prime. So <b>3NF, not BCNF</b>.",
     "The redundancy left: the fact 'Teacher teaches Subject' is repeated for every student of that teacher.")
+ table(["Normal form", "Condition on each non-trivial FD X → A"],
  ["2NF", "Not (X is a proper part of a candidate key <b>and</b> A is non-prime)"],
  ["<b>3NF</b>", "X is a super key <b>or</b> A is prime"],
  ["<b>BCNF</b>", "X is a super key"])
+ h("Step-by-step: highest normal form")
+ ol("Find <b>all</b> candidate keys (section [[d-closure]]) and list the prime attributes.",
     "Split all FDs so each right side has one attribute.",
     "For each FD, check BCNF, then 3NF, then 2NF using the table above.",
     "The relation's highest normal form is the <b>lowest</b> form that <b>every</b> FD satisfies.")
+ example("R(A, B, C, D), F = {AB → C, B → D}. Key AB. B → D: B is part of the key and D is non-prime, so this is a <b>partial dependency</b>. <b>Highest: 1NF.</b>")
+ example("R(A, B, C, D), F = {AB → C, C → D}. Key AB. C → D: C is not a super key and D is non-prime, so 3NF fails. But C is not part of the key, so there is no partial dependency. <b>Highest: 2NF.</b>")
+ example("R(A, B, C), F = {AB → C, C → B}. Keys: AB and AC, so all of A, B, C are prime. C → B: C is not a super key, but B is prime, so 3NF holds; BCNF fails. <b>Highest: 3NF.</b>")
+ example("R(A, B, C, D, E), F = {A → B, BC → E, ED → A}. Keys ACD, BCD, CDE, so every attribute is prime. No left side is a super key, so BCNF fails; but every right side is prime, so <b>3NF</b> holds.")
+ example("R(A, B, C), F = {A → B, B → A, A → C}. Keys A and B. Every left side (A, B) is a key. <b>Highest: BCNF.</b>")
+ h("Facts to remember")
+ ul("Any relation with only <b>two attributes</b> is in BCNF.",
     "If <b>every attribute is prime</b>, the relation is at least in 3NF.",
     "If a relation is in 3NF and <b>every candidate key is a single attribute</b>, it is in BCNF (in fact in 5NF, by Date and Fagin).",
     "3NF but not BCNF happens only when there are <b>overlapping composite candidate keys</b>. So a 3NF relation with only <b>one</b> candidate key is in BCNF.",
     "BCNF was proposed by Raymond Boyce and Edgar Codd in 1974.")
+ trap("3NF allows X → A when A is <b>prime</b>; BCNF does not. When asked for the 'highest normal form', you must find <b>all</b> candidate keys first. Missing one key makes you mark a prime attribute as non-prime.")
+ p("A decision flowchart, a hidden 2NF trap and a true/false fact table are in section [[d-nfcheck]].")
)),

S("d-nfcheck", "Highest Normal Form: Flowchart, Hidden Traps and Fact Table", (
plain("This section turns the rules into a fixed routine, shows one trap where checking only the given FDs gives the wrong answer, and lists the statements that MCQs most often ask you to mark true or false.")
+ h("Decision flowchart")
+ ol("Are all values atomic? If not, the table is <b>not in 1NF</b>. (In exam questions they always are, so start at 1NF.)",
     "Find <b>all</b> candidate keys. Mark prime attributes (in some key) and non-prime ones.",
     "Split every FD so it has one attribute on the right. Drop trivial FDs.",
     "Is every left side a super key? <b>Yes → BCNF</b>. (If MVDs are given, go on to the 4NF test in section [[d-mvd]].)",
     "Otherwise: does every bad FD (left side not a super key) have a <b>prime</b> right side? <b>Yes → 3NF</b>.",
     "Otherwise: is there a non-prime attribute that depends on a <b>proper part of some key</b>? Test this with the closure of every proper subset of every key. <b>Yes → 1NF. No → 2NF.</b>")
+ h("The hidden partial dependency")
+ plain("For the BCNF and 3NF tests on the whole relation R, checking only the given FDs is enough. For the <b>2NF</b> test it is not: a partial dependency can hide inside a chain when F is not minimal.")
+ example("R(A, B, C, D, E), F = {AB → D, B → C, C → B, BC → E}. Core A; keys <b>AB and AC</b>. Prime: A, B, C. Non-prime: D, E. "
          "FD by FD: AB → D is fine (key). B → C and C → B have prime right sides. BC → E: BC is not a super key and E is non-prime, so 3NF fails; BC is not a part of any key, so this looks like a 'transitive' FD and you might answer 2NF. "
          "But B<sup>+</sup> = B, C, E. So <b>B → E</b> is in F<sup>+</sup>: E (non-prime) depends on B, a proper part of the key AB. <b>Highest: 1NF, not 2NF.</b>", "Worked example: GATE-style trap")
+ key("Safe 2NF test: for every proper subset S of every candidate key, compute S<sup>+</sup>. If S<sup>+</sup> contains any non-prime attribute that is not in S, 2NF fails. Using the minimal cover of F (section [[d-cover]]) also exposes such hidden FDs.", "Safe test")
+ h("More numericals")
+ table(["R and F", "Candidate keys", "Reason", "Highest NF"],
  ["R(ABCDE), A → B, B → C, C → D, D → E", "A", "Single-attribute key, so no partial dependency; B → C is transitive (C non-prime)", "<b>2NF</b>"],
  ["R(ABCD), A → B, B → C, C → D, D → A", "A, B, C, D", "Every left side is a key", "<b>BCNF</b>"],
  ["R(ABCDE), AB → CDE, D → A", "AB, BD", "D → A: D not a super key, A prime", "<b>3NF</b>"],
  ["R(ABCD), A → B, C → D", "AC", "A → B: B non-prime, A part of key", "<b>1NF</b>"],
  ["R(ABCDE), CE → D, D → B, C → A", "CE", "C → A is partial", "<b>1NF</b>"],
  ["R(ABCD), AB → C, C → D, D → A", "AB, BC, BD", "All prime; C → D and D → A have non-key left sides", "<b>3NF</b>"],
  ["R(ABCDE), A → BC, CD → E, B → D, E → A", "A, E, BC, CD", "B → D: B not a super key, D prime", "<b>3NF</b>"],
  ["R(ABCDEF), AB → C, C → D, D → B, E → F", "ABE, ACE, ADE", "E → F: F non-prime, E part of keys", "<b>1NF</b>"],
  ["R(ABCDEF), AB → C, C → A, DE → F, F → D", "ABDE, ABEF, BCDE, BCEF", "All prime; C → A and F → D are not key FDs", "<b>3NF</b>"])
+ h("True or false: the fact table")
+ table(["Statement", "True / False"],
  ["BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF", "<b>True</b>"],
  ["Every relation with exactly two attributes is in BCNF (and in 4NF)", "<b>True</b>"],
  ["A relation with no non-trivial FDs is in BCNF", "<b>True</b> (but it may fail 4NF)"],
  ["A BCNF relation has no redundancy at all", "<b>False</b> (MVDs can still cause redundancy)"],
  ["If all attributes are prime, the relation is in 3NF", "<b>True</b>"],
  ["If all attributes are prime, the relation is in BCNF", "<b>False</b> (R(A, B, C), AB → C, C → B)"],
  ["If every candidate key is a single attribute, the relation is in 2NF", "<b>True</b>"],
  ["If every candidate key is a single attribute, the relation is in 3NF", "<b>False</b> (A → B, B → C)"],
  ["A 3NF relation with only one candidate key is in BCNF", "<b>True</b>"],
  ["A lossless, dependency-preserving 3NF decomposition always exists", "<b>True</b>"],
  ["A lossless, dependency-preserving BCNF decomposition always exists", "<b>False</b>"],
  ["A lossless BCNF decomposition always exists", "<b>True</b>"],
  ["Any decomposition of R is lossless", "<b>False</b>"],
  ["To test a decomposed piece for BCNF you need the FDs of F<sup>+</sup> projected onto it", "<b>True</b> (section [[d-proj]])"],
  ["The minimal cover of F is unique", "<b>False</b>"],
  ["4NF ⇒ BCNF, and 5NF ⇒ 4NF", "<b>True</b>"],
  ["BCNF ⇒ 4NF", "<b>False</b>"],
  ["DKNF ⇒ 5NF", "<b>True</b>"])
+ trap("A relation in a higher normal form is <b>also</b> in every lower one. 'R is in 3NF' and 'R is in 2NF' can both be true; the question usually wants the <b>highest</b> one.")
)),

S("d-decomp", "Lossless Join and Dependency Preservation", (
plain("When you split R into smaller tables, two things should hold. <b>Lossless join</b>: joining the pieces gives back exactly R, with no extra (<b>spurious</b>) rows. This is <b>compulsory</b>. <b>Dependency preservation</b>: every FD can still be checked inside a single piece, without joining. This is <b>desirable</b>.",
      analogy="Tearing a page into strips is fine if you can tape it back exactly. If two strips could fit together in several ways, you get a page that never existed: those are spurious rows.")
+ h("Lossless-join test for two pieces")
+ plain("R → R1, R2 is lossless if and only if <b>R1 ∪ R2 = R</b> and the common attributes <b>(R1 ∩ R2) form a super key of R1 or of R2</b>.")
+ p("Why it works: if the common columns are a key of R2, each row of R1 matches <b>at most one</b> row of R2 in the join. So no row can pair up with a wrong partner, and no extra rows appear.")
+ example("R(A, B, C), F = {B → C}, split into R1(A, B), R2(B, C). Common = B; B<sup>+</sup> = BC, which covers R2. <b>Lossless.</b>")
+ example("R(A, B, C), F = {A → B, C → B}, split into R1(A, B), R2(B, C). Common = B; B<sup>+</sup> = B, a key of neither. <b>Lossy.</b> "
          "With rows (1, x, p) and (2, x, q): R1 = {(1, x), (2, x)}, R2 = {(x, p), (x, q)}; the join gives 4 rows, 2 of them spurious.")
+ example("R(A, B, C, D), F = {A → B, C → D}, split into (A, B) and (C, D). Common attributes = ∅. The join is a Cartesian product. <b>Lossy</b> (unless R has at most one row).", "Worked example: nothing in common")
+ example("R(A, B, C, D, E), F = {A → B, B → C}, split into (A, B, C) and (C, D, E). Common = C; C<sup>+</sup> = C, a key of neither piece. <b>Lossy.</b> Split instead into (A, B, C) and (A, D, E): common = A, A<sup>+</sup> = ABC covers the first piece. <b>Lossless.</b>")
+ h("More than two pieces")
+ ul("Merge pieces two at a time using the same rule. If you can merge them all back into R, the decomposition is lossless.",
     "Formal method (the <b>chase</b> or matrix test): make a table with one row per piece and one column per attribute. Put 'a' where the piece has the attribute. Apply each FD: when two rows agree on the left side, copy 'a' on the right side. If some row becomes all 'a', it is lossless. Full worked tables are in section [[d-chase]].")
+ h("Dependency-preservation test")
+ plain("Let F<sub>i</sub> be the FDs of F<sup>+</sup> that use only attributes of R<sub>i</sub>. The decomposition preserves dependencies if (F<sub>1</sub> ∪ F<sub>2</sub> ∪ …)<sup>+</sup> = F<sup>+</sup>. In practice, check each FD X → Y of F: start with Z = X, and for each piece R<sub>i</sub> add ((Z ∩ R<sub>i</sub>)<sup>+</sup> ∩ R<sub>i</sub>) to Z, repeating until Z stops growing. If Z contains Y, the FD is preserved.")
+ p("Why it matters: if an FD is lost, the database must join tables on every insert just to check that rule. That is slow, so in practice the rule goes unchecked.")
+ example("R(A, B, C), F = {AB → C, C → B}, split into (A, C) and (B, C). Test AB → C: Z = AB. In (A, C): A<sup>+</sup> = A, nothing new. In (B, C): B<sup>+</sup> = B, nothing new. C is never reached, so <b>AB → C is lost</b>. (The split is lossless, because C → B makes C a key of (B, C).)")
+ example("R(A, B, C, D), F = {A → B, B → C, C → D, D → A}, split into AB, BC, CD. D → A seems lost, but in CD we get D → C (because D<sup>+</sup> = ABCD), in BC C → B, and in AB B → A. So D → C → B → A: <b>preserved</b>. A favourite trap.")
+ table(["Lossless?", "Dependency preserving?", "Possible?"],
  ["Yes", "Yes", "Best case; always reachable with 3NF"],
  ["Yes", "No", "Common with BCNF"],
  ["No", "Yes", "Possible, but useless: the data is wrong"],
  ["No", "No", "Worst case"])
+ trap("Lossless join is <b>always required</b>; dependency preservation is only <b>desirable</b>. Do not decide 'FD lost' just because no single piece contains both sides. Check whether it can be derived from the projected FDs.")
+ trap("A 'lossy' join never <b>loses</b> rows: the join of the projections always contains every original row. It <b>adds</b> spurious rows, and that is how information is lost (you can no longer tell which rows were real).", "Exam trap: what 'lossy' means")
)),

S("d-chase", "The Chase (Matrix) Test Worked in Full", (
plain("For three or more pieces, the safest lossless-join test is the <b>chase</b>. It works for any number of pieces and always gives the right answer. Pairwise merging is quicker but can fail to find a merge order even when the decomposition is lossless.")
+ h("Steps")
+ ol("Draw a table: one <b>row per piece</b>, one <b>column per attribute</b> of R.",
     "In row i, column j, write <b>a</b> if piece i contains attribute j. Otherwise write <b>b<sub>ij</sub></b> (a different symbol in every cell).",
     "Take an FD X → Y. Find rows that agree on <b>all</b> X columns. Make their Y column equal: if any of them has 'a', write 'a' in all of them; otherwise copy one of their b symbols.",
     "Repeat over all FDs, again and again, until nothing changes.",
     "If some row is <b>all a</b>, the decomposition is <b>lossless</b>. If no row is all a at the end, it is <b>lossy</b>.")
+ h("Example 1: lossless in one pass")
+ p("R(A, B, C, D, E), F = {A → B, C → D, AC → E}. Pieces R1(A, B), R2(C, D), R3(A, C, E). (Think: A = Employee, B = Name, C = Project, D = Title, E = Hours.)")
+ table(["Piece", "A", "B", "C", "D", "E"],
  ["R1 (AB)", "a", "a", "b<sub>13</sub>", "b<sub>14</sub>", "b<sub>15</sub>"],
  ["R2 (CD)", "b<sub>21</sub>", "b<sub>22</sub>", "a", "a", "b<sub>25</sub>"],
  ["R3 (ACE)", "a", "b<sub>32</sub>", "a", "b<sub>34</sub>", "a"])
+ ul("A → B: rows R1 and R3 agree on A (both a). R1 has B = a, so R3 gets B = a.",
     "C → D: rows R2 and R3 agree on C. R2 has D = a, so R3 gets D = a.",
     "R3 is now a, a, a, a, a. <b>Lossless.</b>")
+ h("Example 2: lossless only after a chain")
+ p("R(A, B, C, D), F = {A → B, B → C, C → D}. Pieces (A, B), (B, C), (C, D).")
+ table(["Piece", "A", "B", "C", "D"],
  ["R1 (AB)", "a", "a", "b<sub>13</sub>", "b<sub>14</sub>"],
  ["R2 (BC)", "b<sub>21</sub>", "a", "a", "b<sub>24</sub>"],
  ["R3 (CD)", "b<sub>31</sub>", "b<sub>32</sub>", "a", "a"])
+ ul("A → B: no two rows agree on A. No change.",
     "B → C: R1 and R2 agree on B. R2 has C = a, so R1 gets C = a.",
     "C → D: now R1, R2, R3 all have C = a. R3 has D = a, so R1 and R2 get D = a.",
     "R1 = a, a, a, a. <b>Lossless.</b>")
+ table(["Piece (final)", "A", "B", "C", "D"],
  ["R1 (AB)", "<b>a</b>", "<b>a</b>", "<b>a</b>", "<b>a</b>"],
  ["R2 (BC)", "b<sub>21</sub>", "a", "a", "a"],
  ["R3 (CD)", "b<sub>31</sub>", "b<sub>32</sub>", "a", "a"])
+ h("Example 3: lossy, with real data")
+ p("Same pieces (A, B), (B, C), (C, D), but now F = {A → B, C → D}.")
+ ul("A → B: no two rows agree on A. No change.",
     "C → D: R2 and R3 agree on C. R3 has D = a, so R2 gets D = a. R2 = b<sub>21</sub>, a, a, a.",
     "Nothing else changes. No row is all a. <b>Lossy.</b>")
+ table(["Piece (final)", "A", "B", "C", "D"],
  ["R1 (AB)", "a", "a", "b<sub>13</sub>", "b<sub>14</sub>"],
  ["R2 (BC)", "b<sub>21</sub>", "a", "a", "a"],
  ["R3 (CD)", "b<sub>31</sub>", "b<sub>32</sub>", "a", "a"])
+ example("Take R = {(1, x, p, 10), (2, x, q, 20)}. It obeys A → B and C → D. "
          "Projections: AB = {(1, x), (2, x)}; BC = {(x, p), (x, q)}; CD = {(p, 10), (q, 20)}. "
          "AB ⋈ BC = (1, x, p), (1, x, q), (2, x, p), (2, x, q). Joining with CD: (1, x, p, 10), (1, x, q, 20), (2, x, p, 10), (2, x, q, 20). "
          "<b>4 rows instead of 2: (1, x, q, 20) and (2, x, p, 10) are spurious.</b>", "Worked example: the spurious rows")
+ h("Example 4: the chase succeeds where pairwise merging fails")
+ p("R(A, B, C, D, E), F = {A → C, B → C, C → D, DE → C, CE → A}. Pieces AD, AB, BE, CDE, AE (Ullman's example).")
+ ul("Pairwise check: no two pieces can be merged first in a way that leads back to R by the two-piece rule. So pairwise merging says nothing useful.",
     "Chase: A → C makes C equal (b<sub>13</sub>) in rows AD, AB, AE. B → C copies b<sub>13</sub> into row BE. C → D: rows AD, AB, BE, AE now share C, and AD has D = a, so all four get D = a.",
     "DE → C: rows BE, CDE, AE agree on D and E; CDE has C = a, so BE and AE get C = a. CE → A: rows BE, CDE, AE agree on C and E; AE has A = a, so BE and CDE get A = a.",
     "Row BE is now a, a, a, a, a. <b>Lossless.</b>")
+ trap("The order in which you apply FDs does not change the final answer, but you must keep looping until a full pass changes nothing. Stopping after one pass is the usual mistake.")
)),

S("d-proj", "Projecting FDs onto Pieces: Normal Form and Preservation After a Split", (
plain("After a split, each piece has its own FDs. These are <b>not</b> just the FDs of F whose attributes all lie in the piece. They are <b>all</b> FDs of F<sup>+</sup> that lie in the piece. Some of them only appear after a chain through attributes that are no longer in the piece.",
      analogy="If you know 'Roll → Dept' and 'Dept → HOD' and then throw away the Dept column, the rule 'Roll → HOD' is still true for the rows that are left, even though neither original rule fits.")
+ h("How to project F onto a piece R<sub>i</sub>")
+ ol("For every non-empty subset X of R<sub>i</sub>, compute X<sup>+</sup> using the <b>original F</b>.",
     "Write X → (X<sup>+</sup> ∩ R<sub>i</sub>) − X, if that is not empty.",
     "Shortcuts: skip X = R<sub>i</sub>; once X is a key of the piece, its supersets add nothing new.",
     "Optionally reduce the result to a minimal cover.")
+ example("R(A, B, C, D), F = {A → B, B → C}. Piece R1(A, C, D). "
          "Looking only at F, no FD lies inside ACD, so you might say 'no FDs, so BCNF'. <b>Wrong.</b> "
          "Projection: A<sup>+</sup> = ABC, so <b>A → C</b> holds in R1. C<sup>+</sup> = C, D<sup>+</sup> = D, (CD)<sup>+</sup> = CD, (AD)<sup>+</sup> = ABCD gives nothing new. "
          "So F<sub>1</sub> = {A → C}. Key of R1: AD. A → C: A is part of the key and C is non-prime. <b>R1 is only in 1NF.</b>", "Worked example: the F⁺ trap")
+ example("R(A, B, C, D, E), F = {A → B, B → C, C → D, D → E}. Pieces (A, B, C) and (A, D, E). "
          "Piece ABC: A → B, B → C (key A): B → C is transitive, so <b>2NF</b>. Piece ADE: A<sup>+</sup> = ABCDE gives A → D and A → E; D<sup>+</sup> = DE gives D → E. Key A; D → E is transitive: <b>2NF</b>. "
          "The split is lossless (common A is a key of ADE), but C → D is lost: Z = C, C ∩ ADE = ∅, C ∩ ABC = C and C<sup>+</sup> ∩ ABC = C. D is never reached.")
+ h("Dependency preservation: a step table")
+ example("R(A, B, C, D), F = {A → B, B → C, C → D}. Split by the key: (A, B), (A, C), (A, D). "
          "<b>Lossless</b> (A is a key of every piece). Check each FD: "
          "A → B is inside AB: preserved. "
          "B → C: Z = B. In AB: B<sup>+</sup> ∩ AB = B. In AC and AD: Z ∩ piece = ∅. Z stays B, no C. <b>Lost.</b> "
          "C → D: Z = C. In AC: C<sup>+</sup> = CD, ∩ AC = C. Nothing new. <b>Lost.</b> "
          "<b>Two FDs are lost.</b> Splitting everything around the key is lossless but loses the chain.", "Worked example: lossless but not preserving")
+ table(["Step", "Z", "Piece used", "Added"],
  ["Start (test CD → E)", "CD", "—", "—"],
  ["1", "CD", "BD: (D)<sup>+</sup> ∩ BD = D", "nothing"],
  ["2", "CD", "ABCE: (C)<sup>+</sup> ∩ ABCE = C", "nothing"],
  ["End", "CD", "Z stopped growing; E not in Z", "<b>CD → E lost</b>"])
+ p("The table above is for R(A, B, C, D, E), F = {A → BC, CD → E, B → D, E → A}, split into (B, D) and (A, B, C, E). This is the BCNF result worked out in section [[d-algo2]].")
+ trap("To find the normal form of a piece, or whether an FD is preserved, always use closures computed with the <b>original F</b>, then intersect with the piece. Looking only at the FDs of F that 'fit' the piece misses FDs like A → C above.")
)),

S("d-algo", "Decomposition Algorithms: 3NF Synthesis and BCNF", (
table(["", "3NF (synthesis)", "BCNF (decomposition)"],
  ["Lossless join", "<b>Always</b>", "<b>Always</b>"],
  ["Dependency preserving", "<b>Always</b>", "<b>Not always</b>"],
  ["Redundancy left", "A little may remain", "None from FDs"])
+ h("3NF synthesis (Bernstein's algorithm)")
+ ol("Find a <b>minimal cover</b> of F.",
     "Make one relation for each FD X → A. Combine FDs with the same left side into one relation (X ∪ all their A's).",
     "If no relation contains a <b>candidate key</b> of R, add one relation that is just a candidate key.",
     "Remove any relation whose attributes are contained in another.")
+ ul("Why it preserves dependencies: every FD of the minimal cover lives inside its own relation.",
     "Why it is lossless: the relation holding a candidate key 'glues' all the others together (the chase on that row reaches all a).",
     "Each piece made from X → A is in 3NF, but it need not be in BCNF.")
+ example("R(A, B, C, D, E), F = {A → B, B → C, D → E}. F is already minimal. Relations: (A, B), (B, C), (D, E). "
          "The candidate key is AD (A and D never appear on the right), and no relation contains it, so add (A, D). "
          "<b>Result: AB, BC, DE, AD</b>, which is lossless and preserves every FD. (The original R was only in 1NF, because A → B is a partial dependency on the key AD.)")
+ h("BCNF decomposition")
+ ol("Find an FD X → Y that violates BCNF (X is not a super key).",
     "Replace R by R1 = X<sup>+</sup> (or X ∪ Y) and R2 = R − (R1 − X). The common part X is a key of R1, so this split is lossless.",
     "Repeat on each piece until every piece is in BCNF. Test each piece with its <b>projected</b> FDs (section [[d-proj]]).")
+ example("R(A, B, C, D), F = {A → B, B → C}. Key AD. A → B violates BCNF; A<sup>+</sup> = ABC, so split into R1(A, B, C) and R2(A, D). "
          "In R1, the key is A and B → C violates; split R1 into (B, C) and (A, B). <b>Result: BC, AB, AD</b>, all in BCNF.")
+ example("R(A, B, C), F = {AB → C, C → B}. C → B violates BCNF. Split into (C, B) and (A, C). Both are in BCNF and the split is lossless, but <b>AB → C is lost</b>. This is the standard proof that BCNF cannot always preserve dependencies.")
+ trap("If the question says 'lossless <b>and</b> dependency-preserving', the answer is <b>3NF</b>. BCNF guarantees only lossless.")
+ p("Bigger walkthroughs, including two different BCNF answers for the same relation, are in section [[d-algo2]].")
)),

S("d-algo2", "Bigger 3NF Synthesis and BCNF Walkthroughs", (
plain("This section works the two algorithms on larger relations, and shows that BCNF decomposition can give <b>different answers</b> depending on which bad FD you pick first.")
+ h("3NF synthesis with eight attributes")
+ p("R(A, B, C, D, E, F, G, H), F = {A → B, ABCD → E, EF → G, EF → H, ACDF → EG}.")
+ ol("<b>Minimal cover.</b> Split: A → B, ABCD → E, EF → G, EF → H, ACDF → E, ACDF → G. In ABCD → E, B is extraneous because A → B: it becomes <b>ACD → E</b>. ACDF → E is redundant (ACD → E). ACDF → G is redundant (ACD → E, then EF → G). Cover: {A → B, ACD → E, EF → G, EF → H}.",
     "<b>Keys.</b> A, C, D, F never appear on the right. (ACDF)<sup>+</sup> = A, C, D, F, B, E, G, H = all. The only key is <b>ACDF</b>, so R itself is in 1NF (A → B is partial).",
     "<b>One relation per left side</b>: (A, B), (A, C, D, E), (E, F, G, H).",
     "<b>Key relation</b>: no relation contains ACDF, so add <b>(A, C, D, F)</b>.",
     "<b>Result: AB, ACDE, EFGH, ACDF.</b> Every piece is in BCNF here, the split is lossless (the chase on the ACDF row reaches all a), and every FD of the cover is inside one piece.")
+ h("3NF synthesis where a piece is 3NF but not BCNF")
+ example("R(A, B, C, D), F = {AB → C, C → D, D → A} (already minimal). Keys AB, BC, BD. "
          "Relations: (A, B, C), (C, D), (D, A). The key AB is inside ABC, so no key relation is needed. "
          "Piece ABC has projected FDs AB → C and C → A (C<sup>+</sup> = CDA). Its keys are AB and BC, so C → A has a prime right side: <b>3NF, not BCNF</b>. CD and DA are in BCNF. "
          "<b>Result: ABC, CD, DA</b>, lossless and dependency preserving.")
+ h("BCNF decomposition walkthrough")
+ example("R(A, B, C, D, E), F = {A → BC, CD → E, B → D, E → A}. Keys: A, E, BC, CD. "
          "A → BC (A key), CD → E (key), E → A (key) are fine. <b>B → D</b> violates: B is not a super key. "
          "B<sup>+</sup> = BD, so split into <b>(B, D)</b> and R − D = <b>(A, B, C, E)</b>. "
          "Projected FDs on ABCE: A → BCE, E → A, BC → AE. Keys of ABCE: A, E, BC. Every left side is a key: BCNF. "
          "<b>Result: BD, ABCE.</b> Lossless (B is the key of BD). But <b>CD → E is lost</b> (no piece has C, D and E, and the step table in section [[d-proj]] shows it cannot be derived).", "Worked example: BCNF with a lost FD")
+ h("Same relation, two different BCNF answers")
+ p("R(A, B, C, D), F = {AB → C, C → D, D → A}. Keys AB, BC, BD. Bad FDs: C → D and D → A. Use the split R1 = X ∪ Y, R2 = R − Y.")
+ table(["", "Start with D → A", "Start with C → D"],
  ["First split", "(D, A) and (B, C, D)", "(C, D) and (A, B, C)"],
  ["Second piece's FDs", "BCD: C → D, BD → C; keys BC, BD; C → D is bad", "ABC: AB → C, C → A; keys AB, BC; C → A is bad"],
  ["Second split", "(C, D) and (B, C)", "(C, A) and (B, C)"],
  ["Final result", "<b>AD, CD, BC</b>", "<b>CD, AC, BC</b>"],
  ["Lossless?", "Yes", "Yes"],
  ["FDs lost", "AB → C", "AB → C <b>and</b> D → A"])
+ key("BCNF decomposition is not unique. Different choices of the violating FD (and of X<sup>+</sup> versus X ∪ Y) can give different pieces, and some choices preserve more FDs than others. All results are lossless.", "Lesson")
+ trap("When an MCQ shows one particular BCNF decomposition, do not reject it just because your own answer looks different. Check it directly: is each piece in BCNF (with projected FDs) and is the split lossless?")
)),

S("d-nf45", "Multivalued Dependencies, 4NF and 5NF: The Basics", (
h("Multivalued dependency (MVD)")
+ plain("<b>X →→ Y</b> means that for one X value there is a <b>set</b> of Y values, and that set does not depend on the other columns. The trouble starts when one table has two independent sets.",
        analogy="A course has a list of teachers and a list of books. Which books are used has nothing to do with which teacher is teaching. Putting both lists in one table forces you to write every teacher–book pair.")
+ p("Course(Course, Teacher, Book): each course has several teachers and several books, chosen independently.")
+ table(["Course", "Teacher", "Book"],
  ["DBMS", "Rao", "Korth"],
  ["DBMS", "Rao", "Navathe"],
  ["DBMS", "Iyer", "Korth"],
  ["DBMS", "Iyer", "Navathe"])
+ ul("Course →→ Teacher and Course →→ Book. Adding one new book means adding a row for <b>every</b> teacher.",
     "The table is in BCNF (it has no non-trivial FDs at all), but it still has redundancy.",
     "Every FD is also an MVD (if X → Y then X →→ Y), but not the reverse.",
     "<b>Complementation</b>: if X →→ Y then X →→ (R − X − Y).",
     "An MVD X →→ Y is <b>trivial</b> if Y ⊆ X or X ∪ Y = R.")
+ h("Fourth Normal Form (4NF)")
+ ul("In BCNF <b>and</b>, for every non-trivial MVD X →→ Y, X is a super key.",
     "Fix: split into CourseTeacher(Course, Teacher) and CourseBook(Course, Book).",
     "Proposed by Ronald Fagin (1977). The full rules and the algorithm are in section [[d-mvd]].")
+ h("Fifth Normal Form (5NF / PJNF)")
+ ul("Deals with <b>join dependencies</b>: a table that can be rebuilt only by joining <b>three or more</b> of its projections, not any two.",
     "In 5NF, every join dependency follows from the candidate keys. It is also called <b>Project-Join Normal Form</b> (Fagin, 1979).",
     "Classic example: Agent–Company–Product, where an agent sells a product for a company whenever the agent works for that company, the company makes that product and the agent sells that product. Split into three two-column tables. Worked with data in section [[d-5nf]].",
     "<b>DKNF</b> (Domain-Key Normal Form): every constraint follows from domain and key constraints alone. It is the ideal form.")
+ h("The ladder")
+ p("<b>1NF ⊃ 2NF ⊃ 3NF ⊃ BCNF ⊃ 4NF ⊃ 5NF</b>. Every relation in a higher form is also in all the lower forms.")
+ table(["Form", "Removes"],
  ["1NF", "Repeating groups, non-atomic values"],
  ["2NF", "Partial dependencies"],
  ["3NF", "Transitive dependencies (of non-prime attributes)"],
  ["BCNF", "Any FD whose left side is not a super key"],
  ["4NF", "Non-trivial multivalued dependencies"],
  ["5NF", "Join dependencies not implied by keys"])
+ trap("4NF is about <b>MVDs</b>; 5NF is about <b>join dependencies</b>. A relation can be in BCNF and still not be in 4NF. Normalisation makes writes safe; denormalisation (section [[d-denorm]]) makes reads fast.")
)),

S("d-mvd", "MVD Rules and the 4NF Decomposition Algorithm", (
plain("An MVD is easiest to test with the <b>swap rule</b>: if two rows have the same X, then swapping their Y parts must give rows that are also in the table. If even one swapped row is missing, X →→ Y does not hold.")
+ h("Formal definition")
+ p("X →→ Y holds in R if, for any two rows t1 and t2 with t1[X] = t2[X], there is a row t3 with t3[X] = t1[X], t3[Y] = t1[Y] and t3[rest] = t2[rest] (rest = R − X − Y). By symmetry the 'other swap' t4 also exists.")
+ example("Table (Sid, Course, Hobby) with rows (S1, DBMS, Chess), (S1, DBMS, Music), (S1, OS, Chess). Does Sid →→ Course hold? "
          "Take t1 = (S1, OS, Chess) and t2 = (S1, DBMS, Music). Swap: course from t1, hobby from t2 → (S1, OS, Music). It is <b>missing</b>, so Sid →→ Course <b>does not hold</b>. "
          "Add the row (S1, OS, Music) and every swap is present: now it holds (S1's courses {DBMS, OS} × hobbies {Chess, Music}).", "Worked example: the swap test")
+ h("Inference rules for MVDs")
+ table(["Rule", "Statement"],
  ["<b>Complementation</b>", "If X →→ Y, then X →→ R − X − Y"],
  ["<b>Augmentation</b>", "If X →→ Y and Z ⊆ W, then WX →→ YZ"],
  ["<b>Transitivity</b>", "If X →→ Y and Y →→ Z, then X →→ Z − Y"],
  ["<b>Replication</b>", "If X → Y, then X →→ Y (every FD is an MVD)"],
  ["<b>Coalescence</b>", "If X →→ Y, Z ⊆ Y, W ∩ Y = ∅ and W → Z, then X → Z"],
  ["Union (derived)", "If X →→ Y and X →→ Z, then X →→ YZ"],
  ["Intersection and difference (derived)", "If X →→ Y and X →→ Z, then X →→ Y ∩ Z, X →→ Y − Z and X →→ Z − Y"])
+ ul("These rules, together with Armstrong's three axioms, are <b>sound and complete</b> for FDs and MVDs taken together.",
     "Unlike FDs, you <b>cannot split the right side</b> of an MVD: X →→ YZ does not give X →→ Y.")
+ example("R(A, B, C, D, E). Given A →→ BC. Complementation: <b>A →→ DE</b>. "
          "Given also D → C. Coalescence with X = A, Y = BC, Z = C, W = D (D is not in BC): <b>A → C</b>. "
          "Given A →→ B and B →→ C: transitivity gives A →→ C − B = <b>A →→ C</b>.", "Worked example: using the rules")
+ h("Lossless split with MVDs")
+ p("R → R1, R2 is lossless <b>if and only if</b> (R1 ∩ R2) →→ (R1 − R2) holds (or, equally, (R1 ∩ R2) →→ (R2 − R1)). This is more general than the FD test, because every FD is an MVD.")
+ h("4NF decomposition algorithm")
+ ol("Find a non-trivial MVD X →→ Y in R where X is <b>not</b> a super key. (A BCNF violation X → Y also counts, because every FD is an MVD.)",
     "Split R into R1 = X ∪ Y and R2 = R − (Y − X). This is lossless by the MVD test above.",
     "In each piece, X →→ (Y ∩ piece) still holds. Repeat until no piece has a bad MVD.",
     "The result is always lossless. Like BCNF, it may not preserve dependencies.")
+ example("Employee(E, P, S, D): an employee works on several projects (P), has several skills (S), and belongs to one department (D). So E → D and E →→ P (projects are independent of skills). Key: EPS. "
          "<b>Step 1</b>: E → D violates BCNF (E is not a super key). Split into <b>(E, D)</b> and <b>(E, P, S)</b>. "
          "<b>Step 2</b>: in EPS, E →→ P still holds, it is non-trivial (E ∪ P ≠ EPS), and E is not a super key. Split into <b>(E, P)</b> and <b>(E, S)</b>. "
          "<b>Result: ED, EP, ES</b>, all in 4NF. Data like (Asha, P1, Java, IT), (Asha, P1, SQL, IT), (Asha, P2, Java, IT), (Asha, P2, SQL, IT) shrinks to (Asha, IT), (Asha, P1), (Asha, P2), (Asha, Java), (Asha, SQL).", "Worked example: 4NF decomposition")
+ trap("A table with only <b>two</b> attributes, or one where X ∪ Y covers all attributes, has only trivial MVDs, so it is automatically in 4NF. MVDs need at least <b>three</b> attributes to cause trouble.")
)),

S("d-5nf", "Join Dependencies, 5NF and DKNF with Data", (
plain("A <b>join dependency</b> (JD) *(R1, R2, …, Rn) says: R is always equal to the join of its projections on R1, R2, …, Rn. An MVD is the special case with <b>two</b> pieces: X →→ Y is the same as *(XY, X(R − Y)). 5NF handles the case where a table splits losslessly into <b>three</b> pieces but <b>not</b> into any two.",
      analogy="Three friends' notes (who works where, which company makes what, who sells what) together tell the full story. Any two of the notes alone invent sales that never happened.")
+ h("The business rule")
+ p("Agent–Company–Product: <i>if an agent works for a company, the company makes a product, and the agent sells that product, then the agent sells that product for that company.</i>")
+ table(["Agent", "Company", "Product"],
  ["Ravi", "Tata", "Truck"],
  ["Ravi", "Mahindra", "Car"],
  ["Sita", "Tata", "Car"],
  ["Ravi", "Tata", "Car"])
+ p("The last row is forced by the rule: Ravi works for Tata (row 1), Tata makes cars (row 3), Ravi sells cars (row 2).")
+ h("The three projections")
+ table(["Agent–Company", "Company–Product", "Product–Agent"],
  ["Ravi–Mahindra", "Mahindra–Car", "Car–Ravi"],
  ["Ravi–Tata", "Tata–Car", "Car–Sita"],
  ["Sita–Tata", "Tata–Truck", "Truck–Ravi"])
+ h("Two-way joins give spurious rows")
+ table(["Join", "Rows", "Spurious row"],
  ["Agent–Company ⋈ Company–Product", "5", "(Sita, Tata, Truck)"],
  ["Company–Product ⋈ Product–Agent", "5", "(Sita, Mahindra, Car)"],
  ["Product–Agent ⋈ Agent–Company", "5", "(Ravi, Mahindra, Truck)"])
+ example("Join all three: start with Agent–Company ⋈ Company–Product (5 rows). Keep a row only if its (Product, Agent) pair is in the third table. "
          "(Sita, Tata, Truck) needs Truck–Sita: not there, so it is removed. The other 4 rows survive. "
          "<b>The three-way join gives exactly the original 4 rows.</b> So the JD *(Agent–Company, Company–Product, Product–Agent) holds, but no two-way split is lossless.", "Worked example: the three-way join")
+ h("Why the 3-column table is bad")
+ ul("The table's only key is all three columns, so it is in BCNF, and it has no non-trivial MVD, so it is in 4NF.",
     "But the JD is not implied by the key, so it is <b>not in 5NF</b>.",
     "Anomaly: if Sita starts working for Mahindra, the rule forces the row (Sita, Mahindra, Car) too, because Mahindra makes cars and Sita sells cars. In the 3-column table you must remember to add it by hand. In the 3-table design you add just one row (Sita, Mahindra) to Agent–Company, and the join produces (Sita, Mahindra, Car) by itself.",
     "Fix: store the three two-column tables. Each is in 5NF.")
+ trap("You cannot spot a join dependency from FDs. A 5NF question will always describe a <b>cyclic business rule</b> like the one above. Without such a rule, the three-way split is <b>lossy</b>, not lossless.")
+ h("Domain-Key Normal Form (DKNF)")
+ ul("Proposed by Fagin (1981). A relation is in DKNF if every constraint on it follows from <b>domain constraints</b> (allowed values of each column) and <b>key constraints</b>.",
     "Example: Account(AccNo, Type) with the rule 'savings account numbers start with 9'. This rule is neither a domain nor a key rule, so the table is not in DKNF. Fix: SavingsAcc(AccNo) whose domain is 'numbers starting with 9', and CurrentAcc(AccNo) with its own domain.",
     "DKNF ⇒ 5NF. There is no general algorithm that always reaches DKNF, so it is mainly a theoretical ideal.",
     "<b>6NF</b> (Date): a relation with no non-trivial join dependencies at all, so each table holds a key plus at most one other column. It is used for temporal (time-stamped) data.")
)),

S("d-denorm", "Denormalisation: Techniques and When to Use It", (
plain("<b>Denormalisation</b> means adding controlled redundancy back on purpose, for example storing the department name inside the employee table, to avoid joins and make <b>reads faster</b>. It is common in data warehouses and reporting. The cost is extra storage and update anomalies.",
      "The rule of thumb: <b>normalise first, then denormalise only where measurements show a slow query</b>. Denormalising a design that was never normalised is just a bad design.",
      analogy="A shop keeps the day's total sales written on a board instead of adding up every bill whenever someone asks. It is faster to read, but someone must update the board after every sale.")
+ h("Common techniques")
+ table(["Technique", "Example", "Cost"],
  ["<b>Duplicate a column</b> from a parent table", "Store DeptName in Employee", "Rename a department → update many employee rows"],
  ["<b>Store derived or summary values</b>", "OrderTotal in Orders, or a monthly sales table", "Must recompute when order lines change"],
  ["<b>Pre-joined (merged) tables</b>", "One table for Order + Customer details", "Customer data repeated on every order"],
  ["<b>Repeating groups</b> as columns", "Sales_Jan … Sales_Dec in one row", "Hard to query across months; breaks 1NF spirit"],
  ["<b>Materialised views</b>", "A stored, refreshed copy of a join or aggregate", "Refresh time; data can be slightly stale"],
  ["<b>Star schema</b> dimension tables", "Product dimension holds category and brand together", "Redundant category names"])
+ h("When to denormalise")
+ ul("Read-heavy systems where the same joins run millions of times (reports, dashboards, product pages).",
     "Data warehouses and OLAP: the <b>star schema</b> keeps dimension tables denormalised; the <b>snowflake schema</b> normalises them (section [[d-dw]]).",
     "When data changes rarely (historical facts), so update anomalies hardly matter.",
     "Avoid it in write-heavy OLTP systems such as banking transactions, where correctness of every update matters most.")
+ h("Keeping denormalised data correct")
+ ul("Use <b>triggers</b> or application code to update the copies together.",
     "Use <b>materialised views</b> so the database itself refreshes the copy.",
     "Document which column is the master copy and which are copies.")
+ trap("Denormalisation is a <b>physical design</b> (performance) decision, not a logical one. It trades <b>faster reads</b> for <b>slower, riskier writes</b> and more storage. 'Denormalisation removes redundancy' is false: it adds redundancy.")
)),
]
