from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 2 — Boolean Algebra, Gates and Minimisation"
NAV = "Boolean &amp; Gates"

GATES_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 320" role="img" aria-label="Symbols and truth tables of the eight basic gates. NOT: a triangle with a bubble, output is the inverse of A. Buffer: a triangle, output equals A. AND: flat back and round front, output 1 only for AB = 11. OR: curved back and pointed front, output 0 only for AB = 00. NAND: AND with an output bubble, output 0 only for AB = 11. NOR: OR with an output bubble, output 1 only for AB = 00. XOR: OR with an extra curved line at the back, output 1 when the inputs differ. XNOR: XOR with an output bubble, output 1 when the inputs are equal. NAND and NOR are marked as universal gates.">
  <g transform="translate(22 18)">
    <path class="d-line" d="M12 22H44"/><text class="d-sub" x="4" y="26" text-anchor="middle">A</text><path class="d-box" d="M44 0L44 44L88 22Z"/><circle class="d-box" cx="93" cy="22" r="5"/><path class="d-line" d="M98 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">NOT</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = A′</text>
    <text class="d-sub" x="0" y="106">A</text><text class="d-mono" x="60" y="106" text-anchor="middle">0</text><text class="d-mono" x="100" y="106" text-anchor="middle">1</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-accent-text" x="60" y="126" text-anchor="middle">1</text><text class="d-mono" x="100" y="126" text-anchor="middle">0</text>
  </g>
  <g transform="translate(212 18)">
    <path class="d-line" d="M12 22H44"/><text class="d-sub" x="4" y="26" text-anchor="middle">A</text><path class="d-box" d="M44 0L44 44L88 22Z"/><path class="d-line" d="M88 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">Buffer</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = A</text>
    <text class="d-sub" x="0" y="106">A</text><text class="d-mono" x="60" y="106" text-anchor="middle">0</text><text class="d-mono" x="100" y="106" text-anchor="middle">1</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-mono" x="60" y="126" text-anchor="middle">0</text><text class="d-accent-text" x="100" y="126" text-anchor="middle">1</text>
  </g>
  <g transform="translate(402 18)">
    <path class="d-line" d="M12 12H40M12 32H40"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-box" d="M40 0H68A22 22 0 0 1 68 44H40Z"/><path class="d-line" d="M90 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">AND</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = AB</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-mono" x="40" y="126" text-anchor="middle">0</text><text class="d-mono" x="70" y="126" text-anchor="middle">0</text><text class="d-mono" x="100" y="126" text-anchor="middle">0</text><text class="d-accent-text" x="130" y="126" text-anchor="middle">1</text>
  </g>
  <g transform="translate(592 18)">
    <path class="d-line" d="M12 12H42M12 32H42"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-box" d="M36 0Q76 0 96 22Q76 44 36 44Q50 22 36 0Z"/><path class="d-line" d="M96 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">OR</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = A + B</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-mono" x="40" y="126" text-anchor="middle">0</text><text class="d-accent-text" x="70" y="126" text-anchor="middle">1</text><text class="d-accent-text" x="100" y="126" text-anchor="middle">1</text><text class="d-accent-text" x="130" y="126" text-anchor="middle">1</text>
  </g>
  <g transform="translate(22 183)">
    <path class="d-line" d="M12 12H40M12 32H40"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-box" d="M40 0H68A22 22 0 0 1 68 44H40Z"/><circle class="d-box" cx="95" cy="22" r="5"/><path class="d-line" d="M100 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-accent-text" x="70" y="66" text-anchor="middle">NAND (universal)</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = (AB)′</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-accent-text" x="40" y="126" text-anchor="middle">1</text><text class="d-accent-text" x="70" y="126" text-anchor="middle">1</text><text class="d-accent-text" x="100" y="126" text-anchor="middle">1</text><text class="d-mono" x="130" y="126" text-anchor="middle">0</text>
  </g>
  <g transform="translate(212 183)">
    <path class="d-line" d="M12 12H42M12 32H42"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-box" d="M36 0Q76 0 96 22Q76 44 36 44Q50 22 36 0Z"/><circle class="d-box" cx="101" cy="22" r="5"/><path class="d-line" d="M106 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-accent-text" x="70" y="66" text-anchor="middle">NOR (universal)</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = (A + B)′</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-accent-text" x="40" y="126" text-anchor="middle">1</text><text class="d-mono" x="70" y="126" text-anchor="middle">0</text><text class="d-mono" x="100" y="126" text-anchor="middle">0</text><text class="d-mono" x="130" y="126" text-anchor="middle">0</text>
  </g>
  <g transform="translate(402 183)">
    <path class="d-line" d="M12 12H34M12 32H34"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-line" d="M28 0Q42 22 28 44"/><path class="d-box" d="M38 0Q78 0 98 22Q78 44 38 44Q52 22 38 0Z"/><path class="d-line" d="M98 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">XOR</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = A ⊕ B</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-mono" x="40" y="126" text-anchor="middle">0</text><text class="d-accent-text" x="70" y="126" text-anchor="middle">1</text><text class="d-accent-text" x="100" y="126" text-anchor="middle">1</text><text class="d-mono" x="130" y="126" text-anchor="middle">0</text>
  </g>
  <g transform="translate(592 183)">
    <path class="d-line" d="M12 12H34M12 32H34"/><text class="d-sub" x="4" y="16" text-anchor="middle">A</text><text class="d-sub" x="4" y="36" text-anchor="middle">B</text><path class="d-line" d="M28 0Q42 22 28 44"/><path class="d-box" d="M38 0Q78 0 98 22Q78 44 38 44Q52 22 38 0Z"/><circle class="d-box" cx="103" cy="22" r="5"/><path class="d-line" d="M108 22H128"/><text class="d-sub" x="136" y="26" text-anchor="middle">Y</text>
    <text class="d-label" x="70" y="66" text-anchor="middle">XNOR</text><text class="d-mono" x="70" y="84" text-anchor="middle">Y = A ⊙ B</text>
    <text class="d-sub" x="0" y="106">AB</text><text class="d-mono" x="40" y="106" text-anchor="middle">00</text><text class="d-mono" x="70" y="106" text-anchor="middle">01</text><text class="d-mono" x="100" y="106" text-anchor="middle">10</text><text class="d-mono" x="130" y="106" text-anchor="middle">11</text>
    <text class="d-sub" x="0" y="126">Y</text><text class="d-accent-text" x="40" y="126" text-anchor="middle">1</text><text class="d-mono" x="70" y="126" text-anchor="middle">0</text><text class="d-mono" x="100" y="126" text-anchor="middle">0</text><text class="d-accent-text" x="130" y="126" text-anchor="middle">1</text>
  </g>
</svg>
<figcaption>The eight basic gates (ANSI/IEEE distinctive shapes). A small circle (<b>bubble</b>) means NOT. The two rows under each gate are its truth table; the 1s in the output row are highlighted. NAND and NOR are the <b>universal</b> gates.</figcaption>
</figure>
"""

KMAP_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 290" role="img" aria-label="A 4-variable Karnaugh map with rows AB = 00, 01, 11, 10 and columns CD = 00, 01, 11, 10. Each cell shows its minterm number. The function is 1 in cells 0, 2, 5, 7, 8, 10, 13 and 15. A solid box groups the middle four cells 5, 7, 13 and 15, giving BD. Dashed boxes mark the four corner cells 0, 2, 8 and 10, which are adjacent because the map wraps around, giving B prime D prime. So F = BD + B prime D prime.">
  <text class="d-label" x="260" y="30" text-anchor="middle">CD</text>
  <text class="d-label" x="58" y="170" text-anchor="middle">AB</text>
  <text class="d-mono" x="155" y="56" text-anchor="middle">00</text>
  <text class="d-mono" x="225" y="56" text-anchor="middle">01</text>
  <text class="d-mono" x="295" y="56" text-anchor="middle">11</text>
  <text class="d-mono" x="365" y="56" text-anchor="middle">10</text>
  <text class="d-mono" x="108" y="99" text-anchor="end">00</text>
  <text class="d-mono" x="108" y="147" text-anchor="end">01</text>
  <text class="d-mono" x="108" y="195" text-anchor="end">11</text>
  <text class="d-mono" x="108" y="243" text-anchor="end">10</text>
  <rect class="d-box" x="120" y="70" width="70" height="48"/><text class="d-sub" x="126" y="84">0</text><text class="d-label" x="155" y="101" text-anchor="middle">1</text>
  <rect class="d-box" x="190" y="70" width="70" height="48"/><text class="d-sub" x="196" y="84">1</text><text class="d-sub" x="225" y="101" text-anchor="middle">0</text>
  <rect class="d-box" x="260" y="70" width="70" height="48"/><text class="d-sub" x="266" y="84">3</text><text class="d-sub" x="295" y="101" text-anchor="middle">0</text>
  <rect class="d-box" x="330" y="70" width="70" height="48"/><text class="d-sub" x="336" y="84">2</text><text class="d-label" x="365" y="101" text-anchor="middle">1</text>
  <rect class="d-box" x="120" y="118" width="70" height="48"/><text class="d-sub" x="126" y="132">4</text><text class="d-sub" x="155" y="149" text-anchor="middle">0</text>
  <rect class="d-box" x="190" y="118" width="70" height="48"/><text class="d-sub" x="196" y="132">5</text><text class="d-label" x="225" y="149" text-anchor="middle">1</text>
  <rect class="d-box" x="260" y="118" width="70" height="48"/><text class="d-sub" x="266" y="132">7</text><text class="d-label" x="295" y="149" text-anchor="middle">1</text>
  <rect class="d-box" x="330" y="118" width="70" height="48"/><text class="d-sub" x="336" y="132">6</text><text class="d-sub" x="365" y="149" text-anchor="middle">0</text>
  <rect class="d-box" x="120" y="166" width="70" height="48"/><text class="d-sub" x="126" y="180">12</text><text class="d-sub" x="155" y="197" text-anchor="middle">0</text>
  <rect class="d-box" x="190" y="166" width="70" height="48"/><text class="d-sub" x="196" y="180">13</text><text class="d-label" x="225" y="197" text-anchor="middle">1</text>
  <rect class="d-box" x="260" y="166" width="70" height="48"/><text class="d-sub" x="266" y="180">15</text><text class="d-label" x="295" y="197" text-anchor="middle">1</text>
  <rect class="d-box" x="330" y="166" width="70" height="48"/><text class="d-sub" x="336" y="180">14</text><text class="d-sub" x="365" y="197" text-anchor="middle">0</text>
  <rect class="d-box" x="120" y="214" width="70" height="48"/><text class="d-sub" x="126" y="228">8</text><text class="d-label" x="155" y="245" text-anchor="middle">1</text>
  <rect class="d-box" x="190" y="214" width="70" height="48"/><text class="d-sub" x="196" y="228">9</text><text class="d-sub" x="225" y="245" text-anchor="middle">0</text>
  <rect class="d-box" x="260" y="214" width="70" height="48"/><text class="d-sub" x="266" y="228">11</text><text class="d-sub" x="295" y="245" text-anchor="middle">0</text>
  <rect class="d-box" x="330" y="214" width="70" height="48"/><text class="d-sub" x="336" y="228">10</text><text class="d-label" x="365" y="245" text-anchor="middle">1</text>
  <rect class="d-fill-accent" x="213" y="135" width="111" height="73" rx="14"/><rect class="d-box-accent" x="213" y="135" width="111" height="73" rx="14"/>
  <rect class="d-dash" x="140" y="76" width="44" height="36" rx="10"/>
  <rect class="d-dash" x="350" y="76" width="44" height="36" rx="10"/>
  <rect class="d-dash" x="140" y="220" width="44" height="36" rx="10"/>
  <rect class="d-dash" x="350" y="220" width="44" height="36" rx="10"/>
  <text class="d-accent-text" x="460" y="80">BD = cells 5, 7, 13, 15 (solid box)</text>
  <text class="d-sub" x="460" y="100">B = 1 and D = 1 in all four cells;</text>
  <text class="d-sub" x="460" y="116">A and C change, so they drop out</text>
  <text class="d-label" x="460" y="148">B′D′ = the four corners 0, 2, 8, 10 (dashed)</text>
  <text class="d-sub" x="460" y="168">the top row touches the bottom row and</text>
  <text class="d-sub" x="460" y="184">the left column touches the right column</text>
  <text class="d-label" x="460" y="218">F = BD + B′D′  (= B XNOR D)</text>
  <text class="d-sub" x="460" y="238">group of 4 cells in a 4-variable map</text>
  <text class="d-sub" x="460" y="254">→ 4 − 2 = 2 literals per term</text>
</svg>
<figcaption>A 4-variable K-map for F = Σm(0, 2, 5, 7, 8, 10, 13, 15). Rows and columns follow Gray order (00, 01, 11, 10), so neighbouring cells differ in one bit — and the map <b>wraps around</b>, which makes the four corners one group. Result: <b>F = BD + B′D′</b>.</figcaption>
</figure>
"""

SECTIONS = [

S("co-boolean", "Boolean Algebra: Laws, Theorems and Simplification", (
plain("<b>Boolean algebra</b> is algebra with only two values, <b>0</b> (false) and <b>1</b> (true), and three basic operations: <b>AND</b> (written ·, or just AB), <b>OR</b> (written +) and <b>NOT</b> (written A′ or Ā, the complement). "
      "George Boole described it in 1854; Claude Shannon showed in 1938 that it describes switching circuits.",
      "Every Boolean expression becomes a circuit of gates. A <b>simpler expression means fewer gates</b> — cheaper, faster and less power. So exam questions ask you to simplify expressions using a small set of laws.",
      analogy="Think of light switches wired to a bulb. Two switches <b>in series</b> light the bulb only if both are on — that is AND. Two switches <b>in parallel</b> light it if either is on — that is OR. "
              "A switch that turns the bulb off when you press it is NOT.")
+ table(["A", "B", "A · B (AND)", "A + B (OR)", "A′ (NOT A)"],
  ["0", "0", "0", "0", "1"], ["0", "1", "0", "1", "1"], ["1", "0", "0", "1", "0"], ["1", "1", "1", "1", "0"])
+ p("Order of operations: brackets first, then NOT, then AND, then OR. So A + BC means A + (B·C).")
+ h("Huntington's postulates (the starting rules)")
+ ul("<b>Closure</b>: AND and OR of 0s and 1s give 0 or 1.",
     "<b>Identity</b>: x + 0 = x and x · 1 = x.",
     "<b>Commutative</b>: x + y = y + x and xy = yx.",
     "<b>Distributive</b>: x(y + z) = xy + xz <b>and also</b> x + yz = (x + y)(x + z).",
     "<b>Complement</b>: x + x′ = 1 and x · x′ = 0.",
     "There are at least two different elements (0 ≠ 1).")
+ p("Everything else (associative law, De Morgan, absorption …) can be proved from these. Morris Mano lists associativity as a theorem, not a postulate.")
+ h("Laws and theorems (each line has a dual)")
+ table(["Name", "OR form", "AND form (the dual)"],
  ["Identity", "x + 0 = x", "x · 1 = x"],
  ["Null (dominance, annulment)", "x + 1 = 1", "x · 0 = 0"],
  ["Idempotent", "x + x = x", "x · x = x"],
  ["Complement", "x + x′ = 1", "x · x′ = 0"],
  ["Involution (double complement)", "(x′)′ = x", "—"],
  ["Commutative", "x + y = y + x", "xy = yx"],
  ["Associative", "x + (y + z) = (x + y) + z", "x(yz) = (xy)z"],
  ["Distributive", "x + yz = (x + y)(x + z)", "x(y + z) = xy + xz"],
  ["<b>Absorption</b>", "x + xy = x", "x(x + y) = x"],
  ["<b>Redundant literal</b> (simplification)", "x + x′y = x + y", "x(x′ + y) = xy"],
  ["<b>De Morgan</b>", "(x + y)′ = x′ y′", "(xy)′ = x′ + y′"],
  ["<b>Consensus</b>", "xy + x′z + yz = xy + x′z", "(x + y)(x′ + z)(y + z) = (x + y)(x′ + z)"],
  ["Combining (adjacency)", "xy + xy′ = x", "(x + y)(x + y′) = x"],
  ["Transposition", "(x + y)(x′ + z) = xz + x′y", "xy + x′z = (x + z)(x′ + y)"])
+ h("Short proofs worth knowing")
+ ul("Absorption: x + xy = x(1 + y) = x · 1 = <b>x</b>.",
     "Redundant literal: x + x′y = (x + x′)(x + y) = 1 · (x + y) = <b>x + y</b> (distributive law, second form).",
     "Consensus: yz = yz(x + x′) = xyz + x′yz. Now xyz is absorbed by xy and x′yz by x′z, so the term yz adds nothing. The 'consensus term' of xy and x′z is <b>yz</b>: drop the variable that appears plain in one term and primed in the other, AND what is left.",
     "De Morgan for more variables: (A + B + C)′ = A′B′C′ and (ABC)′ = A′ + B′ + C′. Memory aid: <b>break the bar, change the sign</b>.")
+ h("Duality, dual and complement")
+ ul("<b>Duality principle</b>: if an identity is true, the identity you get by swapping <b>+ ↔ ·</b> and <b>0 ↔ 1</b> (variables left unchanged) is also true. That is why every law above comes in pairs.",
     "The <b>dual</b> of a function: swap + and ·, swap 0 and 1, but do <b>not</b> complement the variables. Dual of A + BC is A(B + C). Dual of xy′ + x′y (XOR) is (x + y′)(x′ + y) = xy + x′y′ (XNOR).",
     "The <b>complement</b>: swap + and ·, swap 0 and 1, <b>and</b> complement every variable (De Morgan). Complement of A + BC is A′(B′ + C′).",
     "A function is <b>self-dual</b> if its dual equals itself. Examples: the majority function AB + BC + CA, and A ⊕ B ⊕ C. Counting self-dual functions is in [[co-canonical]].",
     "<b>Shannon's expansion</b>: F = x · F(x = 1) + x′ · F(x = 0). This is the basis of building any function with a multiplexer (see [[co-mux]]).")
+ example("F = x′yz′ + x′y′z. Complement each term and swap operators: F′ = (x + y′ + z)(x + y + z′).", "Worked example: complement by De Morgan")
+ h("Simplification worked examples")
+ example("AB + AB′ = A(B + B′) = A · 1 = <b>A</b>.", "Simplify 1")
+ example("A′B′C + A′BC + AB′C + ABC = A′C(B′ + B) + AC(B′ + B) = A′C + AC = <b>C</b>.", "Simplify 2")
+ example("AB + A(B + C) + B(B + C) = AB + AB + AC + BB + BC = AB + AC + B + BC. Now B + BC = B and B + AB = B, so the answer is <b>B + AC</b>.", "Simplify 3 (classic)")
+ example("(A + B)(A + C) = AA + AC + AB + BC = A + AC + AB + BC = A(1 + C + B) + BC = <b>A + BC</b>. (This is the second distributive law.)", "Simplify 4")
+ example("xy + x′z + yz = <b>xy + x′z</b> (yz is the consensus term). Its dual: (x + y)(x′ + z)(y + z) = (x + y)(x′ + z) = <b>xz + x′y</b>.", "Simplify 5 (consensus)")
+ example("A′BC + AB′C′ + AB′C + ABC′ + ABC. The last four terms = A(B′C′ + B′C + BC′ + BC) = A. So F = A + A′BC = <b>A + BC</b>.", "Simplify 6")
+ example("AB + A′B′ + A′B = AB + A′(B′ + B) = AB + A′ = <b>A′ + B</b> (redundant literal law).", "Simplify 7")
+ example("((A + B)′ + (A′ + B′)′)′ = (A + B) · (A′ + B′) (De Morgan, then involution) = AA′ + AB′ + A′B + BB′ = <b>AB′ + A′B = A ⊕ B</b>.", "Simplify 8")
+ example("(A + C)(AD + AD′) + AC + C = (A + C) · A + AC + C = A + AC + AC + C = <b>A + C</b>.", "Simplify 9")
+ example("A′(A + B) + (B + AA)(A + B′) = A′B + (A + B)(A + B′) = A′B + A = <b>A + B</b>.", "Simplify 10")
+ example("xy + xy′z + x′yz. First xy + xy′z = x(y + y′z) = x(y + z) = xy + xz. Then xy + x′yz = y(x + x′z) = y(x + z). Together: <b>xy + xz + yz</b> (the majority function).", "Simplify 11")
+ example("AB′C + A′BC + ABC = C(AB′ + A′B + AB) = C(A + B) = <b>AC + BC</b> (6 literals instead of 9).", "Simplify 12: count the literals")
+ trap("x + yz = (x + y)(x + z) is true in Boolean algebra but <b>false in ordinary algebra</b>. There is no subtraction or division: from x + y = x + z you <b>cannot</b> conclude y = z. "
       "x + x = x (not 2x) and x · x = x (not x²). (AB)′ is A′ + B′, <b>not</b> A′B′. The <b>dual is not the complement</b>: the dual keeps the variables as they are.")
+ key("Postulates: identity, commutative, distributive (both forms), complement. Key theorems: absorption x + xy = x; redundant literal x + x′y = x + y; De Morgan (x + y)′ = x′y′, (xy)′ = x′ + y′; consensus xy + x′z + yz = xy + x′z; x + yz = (x + y)(x + z). "
      "Duality: swap + ↔ ·, 0 ↔ 1 (variables unchanged); complement = dual + complement each literal. Self-dual examples: majority AB + BC + CA, A ⊕ B ⊕ C. "
      "Classic answers: AB + A(B + C) + B(B + C) = B + AC; AB + A′B′ + A′B = A′ + B.", "Most likely to be asked")
)),

S("co-gates", "Logic Gates, Universal Gates and XOR", (
plain("A <b>logic gate</b> is a tiny electronic circuit with one or more binary inputs and one binary output. Each gate follows one fixed rule (AND, OR, NOT …). "
      "Every digital circuit — an adder, a memory, a whole processor — is built from gates.",
      "<b>NAND</b> and <b>NOR</b> are called <b>universal gates</b>: using only one of them you can build every other gate, and therefore any circuit. Chips are often made mostly of NAND gates for this reason.",
      analogy="A building's security desk. AND = you need your ID card <b>and</b> the visitor pass. OR = either one is enough. NOT = a guard who always does the opposite of what you ask. "
              "XOR = a staircase light with two switches: flipping either switch changes the light.")
+ GATES_SVG
+ table(["Gate", "Expression", "Output is 1 when …", "IEC (rectangle) symbol mark", "Notes"],
  ["Buffer", "Y = A", "A = 1", "1", "Boosts drive current, adds delay; tri-state buffer adds an enable (see [[co-logicfam]])"],
  ["NOT (inverter)", "Y = A′", "A = 0", "1 with a bubble", "Only one input"],
  ["AND", "Y = AB", "<b>all</b> inputs are 1", "&amp;", ""],
  ["OR", "Y = A + B", "<b>at least one</b> input is 1", "≥1", ""],
  ["<b>NAND</b>", "Y = (AB)′", "<b>at least one</b> input is 0", "&amp; with a bubble", "Universal"],
  ["<b>NOR</b>", "Y = (A + B)′", "<b>all</b> inputs are 0", "≥1 with a bubble", "Universal"],
  ["XOR (exclusive-OR)", "Y = A ⊕ B = AB′ + A′B", "inputs are <b>different</b> (odd number of 1s)", "=1", "'Inequality detector'"],
  ["XNOR (equivalence)", "Y = A ⊙ B = AB + A′B′", "inputs are <b>equal</b> (even number of 1s)", "= (or =1 with a bubble)", "'Equality detector'"])
+ table(["A", "B", "AND", "OR", "NAND", "NOR", "XOR", "XNOR"],
  ["0", "0", "0", "0", "1", "1", "0", "1"],
  ["0", "1", "0", "1", "1", "0", "1", "0"],
  ["1", "0", "0", "1", "1", "0", "1", "0"],
  ["1", "1", "1", "1", "0", "0", "0", "1"])
+ h("Gates with many inputs")
+ ul("n-input AND gives 1 in only <b>1</b> of the 2<sup>n</sup> rows; n-input OR gives 0 in only 1 row; n-input NAND gives 1 in 2<sup>n</sup> − 1 rows.",
     "n-input XOR = 1 when an <b>odd</b> number of inputs are 1 (odd-parity function); it is used as a parity generator.",
     "To build an n-input AND (or OR, or XOR) from 2-input gates you need <b>n − 1</b> gates. Example: an 8-input AND needs 7 two-input ANDs (a tree 3 levels deep).")
+ trap("A '3-input XNOR' is ambiguous. If you chain 2-input XNOR gates, (A ⊙ B) ⊙ C = <b>A ⊕ B ⊕ C</b> — the same as XOR for an odd number of inputs. If the question means the complement of 3-input XOR (an even-parity detector), the answer is (A ⊕ B ⊕ C)′. Read the wording carefully.")
+ h("A gate as a switch: enable and disable")
+ table(["Gate", "Control = 0", "Control = 1"],
  ["AND", "Output stuck at 0 (blocked)", "Other input passes through"],
  ["OR", "Other input passes through", "Output stuck at 1"],
  ["NAND", "Output stuck at 1", "Other input passes, inverted"],
  ["NOR", "Other input passes, inverted", "Output stuck at 0"],
  ["XOR", "Passes unchanged", "Passes <b>inverted</b> (controlled inverter)"],
  ["XNOR", "Passes inverted", "Passes unchanged"])
+ h("Bubbles and De Morgan: equivalent symbols")
+ ul("AND with both inputs inverted = <b>NOR</b> (A′B′ = (A + B)′). OR with both inputs inverted = <b>NAND</b> (A′ + B′ = (AB)′).",
     "So a NAND can be drawn as an <b>OR with bubbles on the inputs</b> ('negative-OR'), and a NOR as an <b>AND with bubbled inputs</b> ('negative-AND'). This helps when converting circuits to NAND-only or NOR-only form.")
+ h("Universal gates: building everything from NAND or NOR")
+ table(["Function", "NAND gates needed", "How (NAND)", "NOR gates needed", "How (NOR)"],
  ["NOT", "<b>1</b>", "Tie both inputs together: (AA)′ = A′", "<b>1</b>", "(A + A)′ = A′"],
  ["AND", "<b>2</b>", "NAND, then NOT", "<b>3</b>", "Invert A and B, then NOR: (A′ + B′)′ = AB"],
  ["OR", "<b>3</b>", "Invert A and B, then NAND: (A′B′)′ = A + B", "<b>2</b>", "NOR, then NOT"],
  ["NAND", "1", "—", "<b>4</b>", "AND from 3 NORs, then NOT"],
  ["NOR", "<b>4</b>", "OR from 3 NANDs, then NOT", "1", "—"],
  ["XOR", "<b>4</b>", "See below", "<b>5</b>", "XNOR (4) + NOT"],
  ["XNOR", "<b>5</b>", "XOR (4) + NOT", "<b>4</b>", "Mirror of the NAND XOR"],
  ["Half adder (sum + carry)", "<b>5</b>", "XOR (4); carry = NOT of the first NAND", "<b>5</b>", ""],
  ["Full adder", "<b>9</b>", "Two half adders sharing gates", "<b>9</b>", ""])
+ note("These are minimum counts for 2-input gates when only the true (uncomplemented) inputs are available. I checked the 2-input entries by an exhaustive computer search. If complemented inputs (A′, B′) are given for free, fewer gates are needed — always read what the question allows.")
+ example("G1 = (AB)′. G2 = (A · G1)′. G3 = (B · G1)′. Y = (G2 · G3)′.<br>"
          "Y = A · G1 + B · G1 (De Morgan) = (A + B)(AB)′ = (A + B)(A′ + B′) = AB′ + A′B = <b>A ⊕ B</b>. Four NAND gates. "
          "For a half adder, the carry AB = (G1)′ needs one more NAND as an inverter → <b>5 gates</b>.", "Worked example: XOR from 4 NAND gates")
+ h("Two-level circuits: SOP → NAND–NAND, POS → NOR–NOR")
+ ol("<b>Sum of products (SOP)</b> such as AB + CD is an AND–OR circuit. Replace every AND and the OR by <b>NAND</b> gates — the circuit is unchanged, because the bubbles cancel in pairs: ((AB)′(CD)′)′ = AB + CD.",
     "A single literal that goes straight into the OR level must be <b>inverted</b> in the NAND version.",
     "<b>Product of sums (POS)</b> such as (A + B)(C + D) becomes a <b>NOR–NOR</b> circuit: ((A + B)′ + (C + D)′)′.")
+ example("F = AB + CD → <b>3 NAND gates</b> (two at the first level, one at the output). F = (A + B)(C + D) → <b>3 NOR gates</b>.", "Gate count 1")
+ example("F = AB + C′: NAND–NAND gives ((AB)′ · C)′ = AB + C′. The single literal C′ enters the output NAND as <b>C</b>, so only <b>2 NAND gates</b>. "
          "But F = AB + C needs C′ at that point → one extra NAND as an inverter → <b>3 gates</b>.", "Gate count 2: single literals")
+ example("F = AB′ + A′B with only A and B available: the direct NAND–NAND form needs 2 inverters + 2 + 1 = 5 gates, but the clever circuit above uses <b>4</b>. "
          "F = xy + x′z: 2 first-level NANDs + 1 output NAND + 1 inverter for x′ = <b>4 NAND gates</b>.", "Gate count 3")
+ h("The eight useful two-level forms (Mano)")
+ table(["Form", "Gives", "Same as"],
  ["AND–OR", "SOP", "NAND–NAND"],
  ["NAND–NAND", "SOP", "AND–OR"],
  ["OR–NAND", "SOP", "NOR–OR (both = OR–AND–INVERT)"],
  ["NOR–OR", "SOP", "OR–NAND"],
  ["OR–AND", "POS", "NOR–NOR"],
  ["NOR–NOR", "POS", "OR–AND"],
  ["AND–NOR", "POS (of F′)", "NAND–AND (both = AND–OR–INVERT, AOI)"],
  ["NAND–AND", "POS (of F′)", "AND–NOR"])
+ p("The other eight pairs are <b>degenerate</b> — they collapse into a single gate: AND–AND, OR–OR, AND–NAND, OR–NOR, NAND–OR (= one big NAND), NOR–AND (= one big NOR), NAND–NOR (= AND), NOR–NAND (= OR).")
+ h("XOR properties (asked very often)")
+ table(["Property", "Rule"],
  ["With 0 and 1", "A ⊕ 0 = A, A ⊕ 1 = A′"],
  ["With itself", "A ⊕ A = 0, A ⊕ A′ = 1"],
  ["Order does not matter", "Commutative and associative: A ⊕ B ⊕ C in any order"],
  ["Complements", "A′ ⊕ B′ = A ⊕ B; (A ⊕ B)′ = A′ ⊕ B = A ⊕ B′ = A ⊙ B"],
  ["Undo", "If A ⊕ B = C then A ⊕ C = B and B ⊕ C = A (used in swapping, simple ciphers, RAID parity)"],
  ["Repeated", "A ⊕ A ⊕ … (n times) = 0 if n is even, A if n is odd"],
  ["Link to OR", "A ⊕ B ⊕ AB = A + B; A + B = A ⊕ B when AB = 0"],
  ["Distributive", "A(B ⊕ C) = AB ⊕ AC holds; A + (B ⊕ C) = (A + B) ⊕ (A + C) does <b>not</b> hold"])
+ example("A ⊕ A′ ⊕ A ⊕ 1: A ⊕ A′ = 1, then 1 ⊕ A = A′, then A′ ⊕ 1 = <b>A</b>.<br>"
          "1 ⊕ 0 ⊕ 1 ⊕ 1 ⊕ 0 ⊕ 1: four 1s (even) → <b>0</b>.<br>"
          "A chain of n XOR gates, each with one input tied to 1, fed with A: the output is A if n is even and A′ if n is odd.", "Worked example: XOR")
+ p("XOR/XNOR are used in adders (sum bit, see [[co-adders]]), parity generators and checkers, equality comparators (see [[co-comparator]]), the add/subtract control of an adder-subtractor, and binary ↔ Gray converters (see [[co-codes]]).")
+ trap("NAND gives OR with <b>3</b> gates but AND with <b>2</b>; NOR is the mirror (OR 2, AND 3). XOR needs 4 NANDs but 5 NORs; XNOR needs 5 NANDs but 4 NORs. "
       "SOP maps to NAND–NAND; POS maps to NOR–NOR — not the other way round. AND, OR, NOT, XOR are <b>not</b> universal on their own.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-logic">PYQs — Boolean algebra and gates</a>.')
+ key("AND: 1 only if all inputs 1; OR: 0 only if all 0; NAND: 0 only if all 1; NOR: 1 only if all 0; XOR: 1 if odd number of 1s; XNOR: 1 if inputs equal. "
      "Universal gates: <b>NAND and NOR</b>. NAND counts: NOT 1, AND 2, OR 3, NOR 4, XOR 4, XNOR 5, half adder 5, full adder 9. NOR counts: NOT 1, OR 2, AND 3, NAND 4, XNOR 4, XOR 5, HA 5, FA 9. "
      "SOP → NAND–NAND; POS → NOR–NOR. Bubbled-input AND = NOR, bubbled-input OR = NAND. XOR: A ⊕ 1 = A′, A ⊕ A = 0, controlled inverter, parity.", "Most likely to be asked")
)),

S("co-canonical", "SOP, POS, Minterms, Maxterms and Counting Functions", (
plain("Any truth table can be written as a Boolean expression in standard ways. A <b>minterm</b> is an AND of all the variables (each plain or primed) that is 1 in <b>exactly one row</b>. "
      "A <b>maxterm</b> is an OR of all the variables that is 0 in <b>exactly one row</b>.",
      "<b>Canonical SOP</b> = OR of the minterms of the rows where F = 1. <b>Canonical POS</b> = AND of the maxterms of the rows where F = 0. Both describe the same function completely.",
      analogy="A class register. You can describe attendance by listing everyone who is <b>present</b> (that is the minterm list, F = 1) or everyone who is <b>absent</b> (the maxterm list, F = 0). "
              "Either list tells the full story, and one list is just 'everyone else' compared with the other.")
+ table(["Term", "Meaning", "Example"],
  ["Literal", "A variable or its complement", "A, B′"],
  ["Product term", "AND of literals", "AB′C"],
  ["Sum term", "OR of literals", "A + B′ + C"],
  ["SOP (sum of products)", "OR of product terms (also called DNF)", "AB + B′C"],
  ["POS (product of sums)", "AND of sum terms (also called CNF)", "(A + B)(B′ + C)"],
  ["Canonical / standard SOP", "Every product term contains <b>every</b> variable (all minterms)", "A′BC + AB′C"],
  ["Canonical / standard POS", "Every sum term contains every variable (all maxterms)", "(A + B + C′)(A′ + B + C)"],
  ["Minimal SOP / POS", "Fewest terms, then fewest literals", "Found by K-map, see [[co-kmap]]"])
+ h("Minterms and maxterms for three variables")
+ table(["Row", "x y z", "Minterm", "Name", "Maxterm", "Name"],
  ["0", "0 0 0", "x′y′z′", "m<sub>0</sub>", "x + y + z", "M<sub>0</sub>"],
  ["1", "0 0 1", "x′y′z", "m<sub>1</sub>", "x + y + z′", "M<sub>1</sub>"],
  ["2", "0 1 0", "x′yz′", "m<sub>2</sub>", "x + y′ + z", "M<sub>2</sub>"],
  ["3", "0 1 1", "x′yz", "m<sub>3</sub>", "x + y′ + z′", "M<sub>3</sub>"],
  ["4", "1 0 0", "xy′z′", "m<sub>4</sub>", "x′ + y + z", "M<sub>4</sub>"],
  ["5", "1 0 1", "xy′z", "m<sub>5</sub>", "x′ + y + z′", "M<sub>5</sub>"],
  ["6", "1 1 0", "xyz′", "m<sub>6</sub>", "x′ + y′ + z", "M<sub>6</sub>"],
  ["7", "1 1 1", "xyz", "m<sub>7</sub>", "x′ + y′ + z′", "M<sub>7</sub>"])
+ ul("<b>Minterm</b>: a 0 bit → primed variable, a 1 bit → plain. <b>Maxterm</b>: the opposite — a 0 bit → plain, a 1 bit → primed.",
     "<b>M<sub>i</sub> = (m<sub>i</sub>)′</b>. Example: m<sub>5</sub> = xy′z, so M<sub>5</sub> = (xy′z)′ = x′ + y + z′.",
     "F = Σm(list) = ΠM(all the other row numbers). F′ = Σm(the other numbers) = ΠM(list).",
     "A function of n variables has 2<sup>n</sup> rows. A canonical SOP with k minterms has k × n literals.")
+ example("F(A, B, C) = Σm(1, 3, 5, 7). The missing rows are 0, 2, 4, 6, so F = <b>ΠM(0, 2, 4, 6)</b> and F′ = Σm(0, 2, 4, 6). (In fact F = C: it is 1 exactly in the odd rows.)", "Worked example: switching between forms")
+ h("Expanding an expression into canonical form")
+ p("For SOP: multiply each product term by (x + x′) for every missing variable x. For POS: add xx′ to each sum term for every missing variable and use x + yz = (x + y)(x + z).")
+ example("F = A + B′C.<br>"
          "A = A(B + B′)(C + C′) = ABC + ABC′ + AB′C + AB′C′ → m<sub>7</sub>, m<sub>6</sub>, m<sub>5</sub>, m<sub>4</sub>.<br>"
          "B′C = (A + A′)B′C = AB′C + A′B′C → m<sub>5</sub>, m<sub>1</sub>.<br>"
          "Remove the repeated m<sub>5</sub>: F = <b>Σm(1, 4, 5, 6, 7)</b> = <b>ΠM(0, 2, 3)</b>.", "Worked example: to canonical SOP")
+ example("F = (A + B′)(B + C).<br>"
          "A + B′ = A + B′ + CC′ = (A + B′ + C)(A + B′ + C′) → M<sub>2</sub>, M<sub>3</sub>.<br>"
          "B + C = B + C + AA′ = (A + B + C)(A′ + B + C) → M<sub>0</sub>, M<sub>4</sub>.<br>"
          "F = <b>ΠM(0, 2, 3, 4)</b> = <b>Σm(1, 5, 6, 7)</b>.", "Worked example: to canonical POS")
+ example("F = xy + x′z is 1 in rows 001, 011 (from x′z) and 110, 111 (from xy): F = <b>Σm(1, 3, 6, 7) = ΠM(0, 2, 4, 5)</b>.", "Worked example: from a truth table")
+ example("Dual of F = Σm(S) in n variables = ΠM(2<sup>n</sup> − 1 − i, for each i in S). For F = Σm(1, 4, 5, 6, 7) (= A + B′C): 7 − i gives 6, 3, 2, 1, 0, so "
          "F<sup>d</sup> = ΠM(0, 1, 2, 3, 6) = Σm(4, 5, 7). Check directly: dual of A + B′C is A(B′ + C) = AB′ + AC = m<sub>4</sub>, m<sub>5</sub>, m<sub>7</sub>. ✓", "Worked example: dual of a minterm list (shortcut)")
+ h("The 16 functions of two variables")
+ table(["Name", "Expression", "Output for xy = 00, 01, 10, 11", "Name", "Expression", "Output for xy = 00, 01, 10, 11"],
  ["F0 Null", "0", "0 0 0 0", "F8 NOR", "(x + y)′", "1 0 0 0"],
  ["F1 AND", "xy", "0 0 0 1", "F9 XNOR (equivalence)", "xy + x′y′", "1 0 0 1"],
  ["F2 Inhibition (x but not y)", "xy′", "0 0 1 0", "F10 Complement of y", "y′", "1 0 1 0"],
  ["F3 Transfer x", "x", "0 0 1 1", "F11 Implication (y → x)", "x + y′", "1 0 1 1"],
  ["F4 Inhibition (y but not x)", "x′y", "0 1 0 0", "F12 Complement of x", "x′", "1 1 0 0"],
  ["F5 Transfer y", "y", "0 1 0 1", "F13 Implication (x → y)", "x′ + y", "1 1 0 1"],
  ["F6 XOR", "xy′ + x′y", "0 1 1 0", "F14 NAND", "(xy)′", "1 1 1 0"],
  ["F7 OR", "x + y", "0 1 1 1", "F15 Identity", "1", "1 1 1 1"])
+ p("Of these 16, 2 are constants and 4 depend on just one variable (x, y, x′, y′), so <b>10</b> depend on both variables.")
+ h("Counting Boolean functions")
+ table(["Kind of function of n variables", "Formula", "n = 2", "n = 3", "n = 4"],
  ["<b>All</b> functions", "<b>2<sup>2<sup>n</sup></sup></b>", "16", "256", "65,536"],
  ["<b>Self-dual</b> (F<sup>d</sup> = F)", "<b>2<sup>2<sup>n−1</sup></sup></b>", "4", "16", "256"],
  ["<b>Neutral</b> (as many 0s as 1s)", "C(2<sup>n</sup>, 2<sup>n−1</sup>)", "6", "70", "12,870"],
  ["<b>Symmetric</b> (output depends only on how many inputs are 1)", "2<sup>n+1</sup>", "8", "16", "32"],
  ["Linear / affine (XOR of some inputs, maybe inverted)", "2<sup>n+1</sup>", "8", "16", "32"],
  ["With exactly k minterms", "C(2<sup>n</sup>, k)", "C(4, k)", "C(8, k)", "C(16, k)"],
  ["With F(0, 0, …, 0) = 0", "2<sup>2<sup>n</sup> − 1</sup>", "8", "128", "32,768"],
  ["Monotone (never 1 → 0 when an input goes 0 → 1), incl. constants", "Dedekind numbers", "6", "20", "168"],
  ["Depending on all n variables", "—", "10", "218", "—"])
+ ul("<b>Why 2<sup>2<sup>n</sup></sup></b>: the truth table has 2<sup>n</sup> rows and each row's output can be 0 or 1 independently.",
     "<b>Why self-dual = 2<sup>2<sup>n−1</sup></sup></b>: F is self-dual exactly when F(x′) = (F(x))′ for every row. Rows pair up with their complement rows (000 with 111, 001 with 110 …), giving 2<sup>n−1</sup> pairs; choosing the output of one row in each pair fixes the other. Every self-dual function is therefore also neutral.",
     "<b>Why symmetric = 2<sup>n+1</sup></b>: the number of 1s among the inputs can be 0, 1, …, n (n + 1 cases), and each case's output is 0 or 1.")
+ example("Functions of 3 variables that are 1 for exactly two input combinations: C(8, 2) = <b>28</b>. Self-dual functions of 3 variables: 2<sup>4</sup> = <b>16</b>. Neutral functions of 3 variables: C(8, 4) = <b>70</b>.", "Numerical: counting")
+ h("Functional completeness")
+ p("A set of operations is <b>functionally complete</b> if every Boolean function can be built using only those operations. "
    "<b>Post's theorem</b>: a set is complete if and only if, for each of these five classes, it has at least one operation <b>outside</b> that class: "
    "0-preserving (F(0…0) = 0), 1-preserving (F(1…1) = 1), self-dual, monotone, linear.")
+ table(["Set", "Complete?", "Reason"],
  ["{AND, OR, NOT}", "Yes", "Any SOP can be written"],
  ["{AND, NOT}, {OR, NOT}", "Yes", "De Morgan gives the missing one"],
  ["<b>{NAND}</b>, <b>{NOR}</b>", "<b>Yes</b>", "Universal gates"],
  ["{AND, OR}", "No", "Both are monotone (and 0- and 1-preserving): NOT cannot be made"],
  ["{XOR, NOT}, {XOR, XNOR}", "No", "All linear: AND cannot be made"],
  ["{implication →} alone (x′ + y)", "No", "1-preserving (1 → 1 = 1)"],
  ["{→, constant 0}", "Yes", "x → 0 = x′, then x′ → y = x + y"],
  ["{AND, XOR, constant 1}", "Yes", "x ⊕ 1 = x′ (this is the Zhegalkin / ring-sum form)"],
  ["{inhibition x′y, constant 1}", "Yes", "f(x, 1) = x′, f(f(x, 1), y) = xy"],
  ["{2-to-1 MUX} with constants 0 and 1", "Yes", "MUX(s; 1, 0) = s′, MUX(s; 0, y) = sy (see [[co-mux]])"])
+ trap("Minterm: 0 → primed variable; maxterm: 0 → <b>plain</b> variable. The same row number gives m<sub>i</sub> and M<sub>i</sub> that are complements, not the same term. "
       "The number of functions is 2<sup>2<sup>n</sup></sup>, not 2<sup>n</sup> (that is the number of rows). Self-dual = 2<sup>2<sup>n−1</sup></sup>; symmetric = 2<sup>n+1</sup>.")
+ key("Minterm m<sub>i</sub> (1 in one row; 0 bit → primed); maxterm M<sub>i</sub> = m<sub>i</sub>′ (0 in one row). F = Σm(S) = ΠM(rest); F′ = Σm(rest). "
      "A + B′C = Σm(1, 4, 5, 6, 7). Counts: all functions 2<sup>2<sup>n</sup></sup> (16, 256, 65,536); self-dual 2<sup>2<sup>n−1</sup></sup>; neutral C(2<sup>n</sup>, 2<sup>n−1</sup>) (6, 70); symmetric 2<sup>n+1</sup>; 10 of the 16 two-variable functions use both inputs. "
      "Complete sets: {NAND}, {NOR}, {AND, NOT}, {OR, NOT}, {→, 0}, {AND, XOR, 1}; not complete: {AND, OR}, {XOR, NOT}.", "Most likely to be asked")
)),

S("co-kmap", "Karnaugh Maps, Prime Implicants and Quine–McCluskey", (
plain("A <b>Karnaugh map</b> (K-map) is the truth table drawn as a grid, arranged so that <b>neighbouring cells differ in only one variable</b>. "
      "Then neighbouring 1s can be merged by the rule AB + AB′ = A: two neighbours drop one variable, a block of four drops two, a block of eight drops three.",
      "You draw rectangles ('groups') around the 1s — as big as possible and as few as possible — and read one product term from each group. The result is the <b>minimal SOP</b>.",
      analogy="Packing for a move: you want the fewest boxes, so you fill the biggest boxes first (8, then 4, then 2) and only use a small box for something that fits nowhere else. Every item must go in some box, and one item may share boxes if that helps.")
+ h("Map layouts")
+ p("Rows and columns are labelled in <b>Gray order</b> 00, 01, 11, 10 (not 00, 01, 10, 11), so that moving one cell changes one bit (see [[co-codes]]). The number in each cell is its minterm number.")
+ table(["3 variables: A \\ BC", "00", "01", "11", "10"],
  ["A = 0", "m0", "m1", "m3", "m2"],
  ["A = 1", "m4", "m5", "m7", "m6"])
+ table(["4 variables: AB \\ CD", "00", "01", "11", "10"],
  ["AB = 00", "0", "1", "3", "2"],
  ["AB = 01", "4", "5", "7", "6"],
  ["AB = 11", "12", "13", "15", "14"],
  ["AB = 10", "8", "9", "11", "10"])
+ ul("The map <b>wraps around</b>: the left column is next to the right column, and the top row is next to the bottom row (like a doughnut). In a 4-variable map the <b>four corners</b> are one group.",
     "Cells that touch only diagonally are <b>not</b> neighbours.")
+ h("Grouping rules")
+ ol("Group only 1s (and don't-cares, see below).",
     "Each group is a rectangle of <b>1, 2, 4, 8 or 16</b> cells (a power of 2). Groups of 3, 6 … are not allowed.",
     "Make every group <b>as large as possible</b>.",
     "Use <b>as few groups as possible</b>; groups may overlap.",
     "Every 1 must be in at least one group.",
     "Read each group: keep the variables that stay <b>constant</b> across the group (plain if 1, primed if 0); drop the ones that change.")
+ table(["Group size (4-variable map)", "1", "2", "4", "8", "16"],
  ["Literals in the term", "4", "3", "2", "1", "0 (F = 1)"])
+ p("In general, in an n-variable map a group of 2<sup>k</sup> cells gives a term with <b>n − k</b> literals.")
+ KMAP_SVG
+ h("Worked examples (SOP)")
+ example("F(A, B, C) = Σm(0, 2, 4, 5, 6). Cells 0, 2, 4, 6 (columns BC = 00 and 10 in both rows, joined by wrap-around) form a group of four → <b>C′</b>. Cells 4, 5 → <b>AB′</b>. "
          "F = <b>C′ + AB′</b>.", "K-map 1 (3 variables)")
+ example("F(A, B, C, D) = Σm(0, 1, 2, 4, 5, 6, 8, 9, 12, 13, 14).<br>"
          "The two left columns (CD = 00, 01) are all 1s: cells 0, 1, 4, 5, 12, 13, 8, 9 → group of 8 → <b>C′</b>.<br>"
          "Cells 0, 2, 4, 6 (rows 00 and 01, columns 00 and 10, joined by wrap-around) → <b>A′D′</b>.<br>"
          "Cells 4, 6, 12, 14 (rows 01 and 11, columns 00 and 10) → <b>BD′</b>.<br>"
          "F = <b>C′ + A′D′ + BD′</b> (Morris Mano's example).", "K-map 2 (4 variables)")
+ example("Σm(0, 2, 8, 10) = the four corners = <b>B′D′</b>. Σm(0, 2, 5, 7, 8, 10, 13, 15) = <b>BD + B′D′</b> (the figure above).", "K-map 3: corners")
+ h("POS minimisation: group the 0s")
+ p("Group the <b>0s</b> to get a minimal SOP for F′, then apply De Morgan to get F as a product of sums.")
+ example("F = Σm(0, 1, 2, 5, 8, 9, 10).<br>"
          "<b>SOP</b> (group the 1s): B′C′ (0, 1, 8, 9) + B′D′ (0, 2, 8, 10) + A′C′D (1, 5) → F = <b>B′C′ + B′D′ + A′C′D</b>.<br>"
          "<b>POS</b> (group the 0s at 3, 4, 6, 7, 11, 12, 13, 14, 15): F′ = AB + CD + BD′ → F = <b>(A′ + B′)(C′ + D′)(B′ + D)</b>.", "K-map 4: SOP and POS of the same function")
+ h("Don't-care conditions")
+ p("A <b>don't-care</b> (written d, X or φ) is an input combination that never happens, or whose output does not matter — for example the codes 1010–1111 in a BCD circuit. "
    "Mark them X on the map. Treat an X as 1 if it helps make a bigger group; otherwise treat it as 0. You never <i>have</i> to cover an X.")
+ example("F = Σm(1, 3, 7, 11, 15) + d(0, 2, 5).<br>"
          "Column CD = 11 (cells 3, 7, 15, 11) → <b>CD</b>. That leaves minterm 1. Using don't-cares 0 and 2, cells 0, 1, 3, 2 make the top row → <b>A′B′</b>; or using 5, cells 1, 3, 5, 7 → <b>A′D</b>.<br>"
          "F = <b>CD + A′B′</b> or <b>CD + A′D</b> — both are correct minimal answers (Mano).", "K-map 5: with don't-cares")
+ example("A circuit gets a BCD digit ABCD and outputs 1 when the digit is 5 or more: F = Σm(5, 6, 7, 8, 9) + d(10, 11, 12, 13, 14, 15). "
          "Using the don't-cares: A (8–15), BD (5, 7, 13, 15), BC (6, 7, 14, 15) → F = <b>A + BD + BC</b>. Without the don't-cares it would need far more literals.", "K-map 6: a BCD circuit")
+ h("Prime implicants (PI) and essential prime implicants (EPI)")
+ table(["Word", "Meaning on the map"],
  ["Implicant", "Any valid group of 1s (or Xs) — a product term that makes F = 1"],
  ["<b>Prime implicant</b>", "A group that <b>cannot be made any bigger</b> (it is not inside a larger valid group)"],
  ["<b>Essential prime implicant</b>", "A prime implicant that covers at least one 1 that <b>no other</b> prime implicant covers. It must appear in every minimal answer"],
  ["Redundant PI", "A PI whose 1s are all covered by the EPIs — never needed"],
  ["Selective PI", "Neither essential nor redundant; you choose some of them to cover the leftover 1s"])
+ ol("Find <b>all</b> prime implicants.", "Pick every <b>essential</b> one.", "Cover the remaining 1s with the fewest extra PIs (choose among the selective ones).")
+ p("Only true minterms (1s) decide whether a PI is essential — a 1 covered by only one PI makes it essential; don't-cares do not count.")
+ table(["Function (4 variables unless stated)", "PIs", "EPIs", "Minimal SOP"],
  ["Σm(0, 2, 5, 7, 8, 10, 13, 15)", "2", "2", "BD + B′D′"],
  ["Σm(3, 4, 6, 7, 11, 12, 13, 14, 15)", "4 (CD, BD′, BC, AB)", "3", "CD + BD′ + AB (BC is redundant)"],
  ["Σm(1, 5, 6, 7, 11, 12, 13, 15)", "5", "4", "A′C′D + A′BC + ACD + ABC′"],
  ["Σm(0, 4, 5, 7, 8, 9, 13, 15)", "6", "1 (BD)", "BD + A′C′D′ + AB′C′"],
  ["Σm(0, 2, 3, 5, 7, 8, 9, 10, 11, 13, 15)", "6", "2 (B′D′, BD)", "4 terms; 4 different minimal answers, e.g. B′D′ + BD + B′C + AB′"],
  ["Σm(0, 5, 7, 8, 9, 10, 11, 13) + d(2, 6, 15)", "6", "2 (B′D′, BD)", "B′D′ + BD + AB′ (or + AD)"],
  ["3 variables: Σm(0, 1, 2, 5, 6, 7)", "6", "<b>0</b>", "A′B′ + BC′ + AC, or A′C′ + B′C + AB"])
+ example("F = Σm(1, 5, 6, 7, 11, 12, 13, 15). The centre block BD (5, 7, 13, 15) is a prime implicant and the biggest group on the map. "
          "But each of 1, 6, 11, 12 is covered by exactly one pair: A′C′D (1, 5), A′BC (6, 7), ACD (11, 15), ABC′ (12, 13). These four are essential, and together they already cover 5, 7, 13 and 15. "
          "So BD is a PI but <b>redundant</b>: F = <b>A′C′D + A′BC + ACD + ABC′</b>. 5 PIs, 4 EPIs.", "Worked example: the biggest group is not always needed")
+ example("F(A, B, C) = Σm(0, 1, 2, 5, 6, 7). Each 1 can be paired with two different neighbours, giving 6 PIs (A′B′, A′C′, B′C, BC′, AC, AB), and every 1 is covered by two PIs, so there are <b>no EPIs</b>. "
          "This is a <b>cyclic</b> map: there are two minimal answers with 3 terms each. In the tabular method such charts are solved by Petrick's method.", "Worked example: a map with no essential PI")
+ h("Five- and six-variable maps")
+ p("A 5-variable map is two 4-variable maps side by side, one for A = 0 (cells 0–15) and one for A = 1 (cells 16–31). A cell is also next to the cell <b>in the same position</b> on the other map. "
    "A group that appears in the same place on both maps drops A. A 6-variable map uses four 4-variable maps. Beyond that, use the Quine–McCluskey method.")
+ example("F(A, B, C, D, E) = Σm(0, 2, 4, 6, 9, 13, 21, 23, 25, 29, 31).<br>"
          "On the A = 0 map, cells 0, 2, 4, 6 → <b>A′B′E′</b>.<br>"
          "Cells 9, 13 (A = 0) and 25, 29 (A = 1) are in the same positions on both maps → <b>BD′E</b>.<br>"
          "Cells 21, 23, 29, 31 on the A = 1 map → <b>ACE</b>.<br>"
          "F = <b>A′B′E′ + BD′E + ACE</b> (Mano). All three are essential.", "K-map 7: five variables")
+ h("Quine–McCluskey (tabulation) method")
+ p("The same idea as a K-map, done as tables — easy to program and works for any number of variables.")
+ ol("Write each minterm (and don't-care) in binary and <b>group them by the number of 1s</b>.",
     "Compare every term in a group with every term in the next group. If two differ in <b>exactly one bit</b>, combine them, writing − for that bit, and tick (✓) both.",
     "Repeat with the new list (terms combine only if their dashes are in the same places).",
     "Terms never ticked are the <b>prime implicants</b>.",
     "Draw the <b>PI chart</b> (PIs against minterms; don't-cares are left out). A column with a single × marks an essential PI. Choose the EPIs, then cover what is left with the fewest extra PIs.")
+ p("Worked example: F(A, B, C, D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14).")
+ table(["Number of 1s", "Column I (minterms)", "Column II (pairs)", "Column III (fours)"],
  ["0", "0 = 0000 ✓", "0,1 = 000− ✓<br>0,2 = 00−0 ✓<br>0,8 = −000 ✓", "0,1,8,9 = −00− (B′C′)<br>0,2,8,10 = −0−0 (B′D′)"],
  ["1", "1 = 0001 ✓<br>2 = 0010 ✓<br>8 = 1000 ✓", "1,5 = 0−01 <b>PI</b><br>1,9 = −001 ✓<br>2,6 = 0−10 ✓<br>2,10 = −010 ✓<br>8,9 = 100− ✓<br>8,10 = 10−0 ✓", "2,6,10,14 = −−10 (CD′)"],
  ["2", "5 = 0101 ✓<br>6 = 0110 ✓<br>9 = 1001 ✓<br>10 = 1010 ✓", "5,7 = 01−1 <b>PI</b><br>6,7 = 011− <b>PI</b><br>6,14 = −110 ✓<br>10,14 = 1−10 ✓", ""],
  ["3", "7 = 0111 ✓<br>14 = 1110 ✓", "", ""])
+ p("(Each group of four is found twice, e.g. 0,1 + 8,9 and 0,8 + 1,9; it is written once.) Prime implicants: B′C′, B′D′, CD′, A′C′D (1, 5), A′BD (5, 7), A′BC (6, 7).")
+ table(["PI", "0", "1", "2", "5", "6", "7", "8", "9", "10", "14"],
  ["<b>B′C′</b> (0,1,8,9) — essential", "×", "×", "", "", "", "", "×", "<b>⊗</b>", "", ""],
  ["B′D′ (0,2,8,10)", "×", "", "×", "", "", "", "×", "", "×", ""],
  ["<b>CD′</b> (2,6,10,14) — essential", "", "", "×", "", "×", "", "", "", "×", "<b>⊗</b>"],
  ["A′C′D (1,5)", "", "×", "", "×", "", "", "", "", "", ""],
  ["<b>A′BD</b> (5,7)", "", "", "", "×", "", "×", "", "", "", ""],
  ["A′BC (6,7)", "", "", "", "", "×", "×", "", "", "", ""])
+ example("Minterm 9 is covered only by B′C′ and minterm 14 only by CD′, so these two are <b>essential</b>. They cover 0, 1, 2, 6, 8, 9, 10, 14. "
          "Left over: 5 and 7. A′BD covers both in one term. "
          "F = <b>B′C′ + CD′ + A′BD</b> (6 PIs, 2 EPIs).", "Result of Quine–McCluskey")
+ table(["", "K-map", "Quine–McCluskey"],
  ["Method", "Visual, by hand", "Tabular, step by step"],
  ["Practical size", "Up to 4–5 (at most 6) variables", "Any number of variables"],
  ["Computer-friendly", "No", "Yes (but the work grows very fast — the problem is NP-hard)"],
  ["Mistakes", "Easy to miss a group or wrap-around", "Systematic, but long"],
  ["Also called", "Veitch diagram (similar)", "Tabulation method; Petrick's method for the last step"])
+ trap("Rows/columns go <b>00, 01, 11, 10</b>. Groups must be powers of 2 and rectangular; the corners of a 4-variable map are one group; diagonal cells are not adjacent. "
       "The biggest group is not always needed (a PI can be redundant). Don't-cares never <b>have</b> to be covered, and do not make a PI essential. "
       "When asked for 'number of PIs', count <b>all</b> prime implicants, not just the ones in the final answer.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-logic">PYQs — K-maps and minimisation</a>.')
+ key("Gray order 00, 01, 11, 10; wrap-around; corners adjacent. Group sizes 1, 2, 4, 8, 16; a group of 2<sup>k</sup> in n variables → n − k literals. "
      "PI = group that cannot grow; EPI = PI covering a 1 no other PI covers; redundant PIs are dropped; cyclic maps have no EPI. "
      "Mano's examples: Σm(0,1,2,4,5,6,8,9,12,13,14) = C′ + A′D′ + BD′; Σm(1,3,7,11,15) + d(0,2,5) = CD + A′B′ (or CD + A′D). "
      "POS = group the 0s, then De Morgan. Don't-cares used only when they help. QM: group by number of 1s, combine pairs differing in one bit, unticked = PIs, then PI chart.", "Most likely to be asked")
)),

S("co-logicfam", "Logic Families and IC Characteristics", (
plain("A <b>logic family</b> is a group of chips built with the same kind of transistors and circuit design, so they share the same voltage levels, speed and power use. "
      "The main families are <b>RTL, DTL, TTL, ECL</b> (built with bipolar transistors) and <b>MOS / CMOS</b> (built with field-effect transistors).",
      "Exams ask simple comparisons: <b>ECL is the fastest</b>, <b>CMOS uses the least power</b>, <b>TTL's basic gate is NAND</b>, and short numericals on fan-out, noise margin, delay and power.",
      analogy="Think of different car makers. All cars do the same job, but one brand is the fastest and burns the most fuel (ECL), one is very fuel-efficient (CMOS), and one is the dependable all-rounder everybody used for years (TTL). "
              "You should not mix parts between brands without an adapter — likewise, mixing families needs care with voltage levels.")
+ h("Integration scale")
+ table(["Scale", "Gates per chip (usual exam figures)", "Example"],
  ["SSI — Small-scale integration", "Fewer than 12", "7400 quad NAND"],
  ["MSI — Medium-scale", "12 to 99", "Multiplexers, decoders, counters"],
  ["LSI — Large-scale", "100 to 9,999", "Early microprocessors (8085), small memories"],
  ["VLSI — Very large-scale", "10,000 to 99,999 (and beyond)", "Microprocessors, memory chips"],
  ["ULSI — Ultra large-scale", "100,000 and more", "Modern CPUs (billions of transistors)"])
+ note("Books give different limits (Morris Mano: SSI under about 10 gates, MSI about 10 to 1,000, LSI thousands, VLSI hundreds of thousands and more; some books count transistors instead). The order SSI &lt; MSI &lt; LSI &lt; VLSI &lt; ULSI is what matters.")
+ h("Key characteristics and their formulas")
+ table(["Term", "Meaning", "Formula / note"],
  ["<b>Fan-in</b>", "Number of inputs a gate has", "—"],
  ["<b>Fan-out</b>", "Number of gate inputs (of the same family) that one output can drive safely", "min(I<sub>OL</sub> / I<sub>IL</sub>, I<sub>OH</sub> / I<sub>IH</sub>)"],
  ["<b>Propagation delay</b> t<sub>pd</sub>", "Time from an input change to the output change", "t<sub>pd</sub> = (t<sub>PHL</sub> + t<sub>PLH</sub>) / 2"],
  ["<b>Noise margin</b>", "How much unwanted voltage (noise) can be added before a 0 or 1 is misread", "NM<sub>H</sub> = V<sub>OH(min)</sub> − V<sub>IH(min)</sub>; NM<sub>L</sub> = V<sub>IL(max)</sub> − V<sub>OL(max)</sub>; the noise margin is the smaller one"],
  ["<b>Power dissipation</b>", "Power drawn by a gate", "P = V<sub>CC</sub> × I<sub>CC(avg)</sub>, I<sub>CC(avg)</sub> = (I<sub>CCH</sub> + I<sub>CCL</sub>) / 2"],
  ["<b>Speed–power product</b> (figure of merit)", "Delay × power; smaller is better", "In picojoules: ns × mW = pJ"],
  ["CMOS dynamic power", "Power used to charge and discharge load capacitance at each switch", "P = C V<sup>2</sup> f (some books multiply by an activity factor α)"])
+ example("A standard TTL gate: I<sub>OL</sub> = 16 mA, I<sub>IL</sub> = 1.6 mA → 16 / 1.6 = 10. I<sub>OH</sub> = 0.4 mA, I<sub>IH</sub> = 0.04 mA → 10. Fan-out = <b>10</b>.<br>"
          "74LS: I<sub>OL</sub> = 8 mA, I<sub>IL</sub> = 0.4 mA → 20; I<sub>OH</sub> = 0.4 mA, I<sub>IH</sub> = 0.02 mA → 20. Fan-out = <b>20</b>.<br>"
          "A 74LS output driving standard 74 inputs: 8 / 1.6 = 5 and 0.4 / 0.04 = 10 → fan-out = the smaller = <b>5</b>.", "Numerical 1: fan-out")
+ example("TTL: V<sub>OH(min)</sub> = 2.4 V, V<sub>IH(min)</sub> = 2.0 V, V<sub>IL(max)</sub> = 0.8 V, V<sub>OL(max)</sub> = 0.4 V. NM<sub>H</sub> = 2.4 − 2.0 = 0.4 V; NM<sub>L</sub> = 0.8 − 0.4 = 0.4 V → noise margin <b>0.4 V</b>.<br>"
          "74LS: V<sub>OH</sub> = 2.7, V<sub>IH</sub> = 2.0, V<sub>IL</sub> = 0.8, V<sub>OL</sub> = 0.5 → NM<sub>H</sub> = 0.7 V, NM<sub>L</sub> = 0.3 V → noise margin <b>0.3 V</b>.", "Numerical 2: noise margin")
+ example("t<sub>PHL</sub> = 7 ns, t<sub>PLH</sub> = 11 ns → t<sub>pd</sub> = (7 + 11) / 2 = <b>9 ns</b>. A signal passing through 5 such gates in series is delayed about 5 × 9 = <b>45 ns</b>.", "Numerical 3: propagation delay")
+ example("A quad NAND chip with V<sub>CC</sub> = 5 V draws I<sub>CCH</sub> = 1 mA (outputs high) and I<sub>CCL</sub> = 3 mA (outputs low). I<sub>CC(avg)</sub> = 2 mA → P = 5 × 2 = <b>10 mW per chip</b>, or 2.5 mW per gate.<br>"
          "Speed–power product of a gate with 10 ns delay and 10 mW power = <b>100 pJ</b>.<br>"
          "CMOS dynamic power: C = 50 pF, V = 5 V, f = 1 MHz → P = 50 × 10<sup>−12</sup> × 25 × 10<sup>6</sup> = <b>1.25 mW</b>. Double the frequency → double the power; halve the voltage → a quarter of the power.", "Numerical 4: power")
+ h("The families compared")
+ table(["Family", "Basic gate", "Typical delay", "Power per gate", "Fan-out", "Noise margin", "Notes"],
  ["RTL (resistor–transistor)", "<b>NOR</b>", "≈ 12 ns", "≈ 12 mW", "5", "Poor (≈ 0.2 V)", "Oldest, obsolete"],
  ["DTL (diode–transistor)", "<b>NAND</b>", "≈ 30 ns", "≈ 8–12 mW", "8", "≈ 0.7 V", "Slow"],
  ["<b>TTL</b> (transistor–transistor), 74 series", "<b>NAND</b>", "≈ 10 ns", "≈ 10 mW", "<b>10</b>", "0.4 V", "Multi-emitter input transistor; 5 V supply; most popular bipolar family"],
  ["74LS (low-power Schottky TTL)", "NAND", "≈ 9.5 ns", "≈ 2 mW", "20", "0.3 V", "Schottky diodes stop deep saturation → faster"],
  ["<b>ECL</b> (emitter-coupled)", "<b>OR / NOR</b> (both outputs)", "<b>≈ 1 ns (fastest)</b>", "<b>≈ 25–40 mW (highest)</b>", "25", "<b>Lowest</b> (≈ 0.2–0.3 V)", "Transistors never saturate (current-mode logic); negative supply (−5.2 V); levels ≈ −0.9 V and −1.7 V"],
  ["<b>CMOS</b> (complementary MOS)", "NAND / NOR", "4000 series: 25–100 ns; 74HC: ≈ 10 ns", "<b>Lowest</b> (nanowatts when idle)", "<b>&gt; 50 (highest)</b>", "<b>High</b> (≈ 30–45% of V<sub>DD</sub>)", "3–15 V supply (4000 series); dominant in VLSI"],
  ["NMOS / PMOS", "NOR / NAND", "Slow", "Low", "High", "", "High density; used before CMOS took over"],
  ["I<sup>2</sup>L (integrated injection logic)", "—", "Medium", "Very low", "", "", "Very high density bipolar, used in LSI"])
+ ul("<b>Fastest</b>: ECL. <b>Lowest power</b>: CMOS. <b>Highest fan-out</b>: CMOS. <b>Best noise immunity</b>: CMOS among the common families (HTL — high-threshold logic for noisy factories — is even higher). <b>Poorest noise margin</b>: ECL.",
     "<b>Saturated</b> families (transistors go fully ON): RTL, DTL, TTL — slower because a saturated transistor takes time to come out of saturation. <b>Non-saturated</b>: ECL and Schottky TTL.",
     "Approximate speed order: ECL &gt; Schottky TTL &gt; TTL ≈ 74HC CMOS &gt; DTL &gt; 4000-series CMOS. Power order (most to least): ECL &gt; TTL &gt; CMOS.",
     "A floating (unconnected) <b>TTL input behaves as logic 1</b>. Unused <b>CMOS inputs must never float</b> — tie them to V<sub>DD</sub> or ground. CMOS is also sensitive to static electricity.")
+ h("TTL output stages")
+ table(["Output type", "How it works", "Can outputs be wired together?", "Used for"],
  ["<b>Totem pole</b>", "Two transistors stacked: one pulls the output up, one pulls it down (active pull-up)", "<b>No</b> — a HIGH and a LOW output would short", "Normal gates: fast switching, low output resistance"],
  ["<b>Open collector</b>", "Only the pull-down transistor; needs an <b>external pull-up resistor</b>", "<b>Yes</b> → <b>wired-AND</b>", "Shared interrupt/bus lines, driving LEDs, relays, lamps, higher-voltage loads"],
  ["<b>Tri-state</b> (three-state)", "An enable input: when disabled, both transistors are off → <b>high impedance (Hi-Z)</b>, as if disconnected", "Yes, if only one is enabled at a time", "<b>Buses</b> — many devices share one wire (see [[co-bus]])"])
+ ul("Wired logic: open-collector NAND outputs tied together give AND of the NANDs = <b>AND–OR–INVERT</b>. ECL outputs tied together give <b>wired-OR</b>. (The CMOS equivalent of open collector is <b>open drain</b>.)",
     "Tri-state outputs: 0, 1 and Z. A tri-state buffer with enable E: if E = 1, Y = A; if E = 0, Y = Z.")
+ h("CMOS gates in transistors")
+ ul("A CMOS gate has a <b>PMOS pull-up network</b> (to V<sub>DD</sub>) and an <b>NMOS pull-down network</b> (to ground). In a steady state one network is OFF, so almost no current flows → <b>near-zero static power</b>. Power is used mainly while switching.",
     "NOT = <b>2</b> transistors. 2-input NAND = <b>4</b> (2 PMOS in parallel, 2 NMOS in series). 2-input NOR = 4 (2 PMOS in series, 2 NMOS in parallel). An n-input NAND or NOR = <b>2n</b> transistors.",
     "AND = NAND + NOT → 2-input AND = 6 transistors; 3-input NAND = 6.",
     "NAND is preferred over NOR in CMOS: NOR puts the slower <b>PMOS</b> transistors in series, while NAND puts the faster NMOS in series.",
     "A <b>transmission gate</b> (an NMOS and a PMOS in parallel) is a 2-transistor switch that passes both 0 and 1 well.")
+ h("Positive and negative logic")
+ p("In <b>positive logic</b>, the higher voltage means 1 (the usual choice). In <b>negative logic</b>, the higher voltage means 0. The same physical gate does a different job under each convention:")
+ table(["Positive-logic gate", "Same circuit in negative logic"],
  ["AND", "OR"], ["OR", "AND"], ["NAND", "NOR"], ["NOR", "NAND"], ["XOR", "XNOR"], ["XNOR", "XOR"], ["NOT", "NOT"])
+ example("A gate's output is HIGH only when both inputs are HIGH. In positive logic (H = 1) that is AND. In negative logic (H = 0) it reads: output is 0 only when both inputs are 0 — that is <b>OR</b>.", "Worked example: positive vs negative logic")
+ trap("ECL = fastest but highest power and lowest noise margin; CMOS = lowest power, highest fan-out, best noise margin, but power rises with frequency. RTL's basic gate is NOR; DTL and TTL use NAND; ECL gives OR and NOR. "
       "Fan-out is the <b>smaller</b> of the two current ratios; noise margin is the <b>smaller</b> of NM<sub>H</sub> and NM<sub>L</sub>. Totem-pole outputs must not be wired together; open collector needs a pull-up resistor.")
+ key("Fastest ECL (non-saturating, ≈ 1 ns, OR/NOR); lowest power CMOS (also highest fan-out, best noise immunity); TTL basic gate NAND, fan-out 10, 10 ns, 10 mW, 100 pJ, noise margin 0.4 V, 5 V; RTL NOR; DTL NAND. "
      "Fan-out = min(I<sub>OL</sub>/I<sub>IL</sub>, I<sub>OH</sub>/I<sub>IH</sub>); t<sub>pd</sub> = (t<sub>PHL</sub> + t<sub>PLH</sub>)/2; NM<sub>H</sub> = V<sub>OH</sub> − V<sub>IH</sub>, NM<sub>L</sub> = V<sub>IL</sub> − V<sub>OL</sub>; speed–power product = delay × power; CMOS P = CV<sup>2</sup>f. "
      "TTL outputs: totem pole (no wiring together), open collector (wired-AND, pull-up), tri-state (Hi-Z, buses). Floating TTL input = 1. CMOS NAND/NOR = 2n transistors, NOT = 2. Positive AND = negative OR; NAND ↔ NOR; XOR ↔ XNOR. SSI &lt; MSI &lt; LSI &lt; VLSI &lt; ULSI.", "Most likely to be asked")
)),
]
