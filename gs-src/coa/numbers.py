from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 1 — Number Systems and Data Representation"
NAV = "Number Systems"

WHEEL_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 350" role="img" aria-label="The sixteen 4-bit patterns arranged in a circle. Going clockwise from the top: 0000 is 0, 0001 is +1 up to 0111 is +7 on the right half; then 1000 is −8, 1001 is −7 up to 1111 is −1 on the left half. Adding 1 moves one step clockwise. Crossing the bottom, from +7 to −8, is signed overflow. Crossing the top, from 1111 to 0000, produces a carry out but the signed answer is still correct.">
  <circle class="d-line" cx="190" cy="175" r="108"/>
  <text class="d-sub" x="190" y="22" text-anchor="middle">carry out here (1111 → 0000): signed answer still right</text>
  <path class="d-dash" d="M190 32V112"/>
  <path class="d-line-accent" d="M190 240V320"/>
  <text class="d-accent-text" x="190" y="340" text-anchor="middle">OVERFLOW here (+7 → −8)</text>
  <text class="d-mono" x="215" y="53" text-anchor="middle">0000</text><text class="d-label" x="207" y="93" text-anchor="middle">0</text>
  <text class="d-mono" x="261" y="73" text-anchor="middle">0001</text><text class="d-label" x="239" y="106" text-anchor="middle">+1</text>
  <text class="d-mono" x="296" y="108" text-anchor="middle">0010</text><text class="d-label" x="263" y="130" text-anchor="middle">+2</text>
  <text class="d-mono" x="316" y="154" text-anchor="middle">0011</text><text class="d-label" x="276" y="162" text-anchor="middle">+3</text>
  <text class="d-mono" x="316" y="204" text-anchor="middle">0100</text><text class="d-label" x="276" y="196" text-anchor="middle">+4</text>
  <text class="d-mono" x="296" y="250" text-anchor="middle">0101</text><text class="d-label" x="263" y="228" text-anchor="middle">+5</text>
  <text class="d-mono" x="261" y="285" text-anchor="middle">0110</text><text class="d-label" x="239" y="252" text-anchor="middle">+6</text>
  <text class="d-mono" x="215" y="305" text-anchor="middle">0111</text><text class="d-accent-text" x="207" y="265" text-anchor="middle">+7</text>
  <text class="d-mono" x="165" y="305" text-anchor="middle">1000</text><text class="d-accent-text" x="173" y="265" text-anchor="middle">−8</text>
  <text class="d-mono" x="119" y="285" text-anchor="middle">1001</text><text class="d-label" x="141" y="252" text-anchor="middle">−7</text>
  <text class="d-mono" x="84" y="250" text-anchor="middle">1010</text><text class="d-label" x="117" y="228" text-anchor="middle">−6</text>
  <text class="d-mono" x="64" y="204" text-anchor="middle">1011</text><text class="d-label" x="104" y="196" text-anchor="middle">−5</text>
  <text class="d-mono" x="64" y="154" text-anchor="middle">1100</text><text class="d-label" x="104" y="162" text-anchor="middle">−4</text>
  <text class="d-mono" x="84" y="108" text-anchor="middle">1101</text><text class="d-label" x="117" y="130" text-anchor="middle">−3</text>
  <text class="d-mono" x="119" y="73" text-anchor="middle">1110</text><text class="d-label" x="141" y="106" text-anchor="middle">−2</text>
  <text class="d-mono" x="165" y="53" text-anchor="middle">1111</text><text class="d-label" x="173" y="93" text-anchor="middle">−1</text>
  <text class="d-sub" x="190" y="172" text-anchor="middle">clockwise = add 1</text>
  <text class="d-sub" x="190" y="188" text-anchor="middle">anticlockwise = subtract 1</text>
  <text class="d-label" x="400" y="70">Right half: 0000 to 0111 = 0 to +7 (sign bit 0)</text>
  <text class="d-label" x="400" y="94">Left half: 1000 to 1111 = −8 to −1 (sign bit 1)</text>
  <text class="d-sub" x="400" y="126">Adding a number = moving that many steps clockwise.</text>
  <text class="d-accent-text" x="400" y="158">Example: +5 + 4 in 4 bits</text>
  <text class="d-sub" x="400" y="178">start at 0101 (+5), move 4 steps clockwise:</text>
  <text class="d-sub" x="400" y="194">you cross the bottom line and land on 1001 = −7.</text>
  <text class="d-sub" x="400" y="210">The true answer +9 does not fit in 4 bits: overflow.</text>
  <text class="d-accent-text" x="400" y="242">Example: +7 + (−3) in 4 bits</text>
  <text class="d-sub" x="400" y="262">start at 0111, move 13 steps clockwise (−3 = 1101 = 13):</text>
  <text class="d-sub" x="400" y="278">you cross the top (a carry out) and land on 0100 = +4.</text>
  <text class="d-sub" x="400" y="294">The carry is thrown away; the answer is right.</text>
</svg>
<figcaption>The 4-bit two's complement "number wheel". There is one zero, and one more negative number (−8) than positive (+7). Signed overflow happens only when you cross the boundary between the largest positive and the most negative number.</figcaption>
</figure>
"""

IEEE_SVG = """<figure class="diagram">
<svg viewBox="0 0 760 290" role="img" aria-label="IEEE 754 single precision layout using −12.375 as the example. Bit 31 is the sign bit, 1. Bits 30 to 23 are the 8-bit biased exponent, 10000010, which is 130; 130 minus 127 gives 3. Bits 22 to 0 are the 23-bit fraction 10001100000000000000000; the leading 1 of the significand is hidden. Value is minus 1.100011 binary times 2 to the power 3, which is minus 12.375, stored as hex C1460000. Below, double precision uses 1 sign bit, 11 exponent bits with bias 1023 and 52 fraction bits.">
  <text class="d-label" x="380" y="20" text-anchor="middle">IEEE 754 single precision (32 bits) — example −12.375 = C1460000 (hex)</text>
  <text class="d-accent-text" x="70" y="48" text-anchor="middle">S</text>
  <text class="d-label" x="160" y="48" text-anchor="middle">Exponent E (8 bits)</text>
  <text class="d-label" x="470" y="48" text-anchor="middle">Fraction F (23 bits) — also called mantissa</text>
  <rect class="d-fill-accent" x="60" y="58" width="20" height="30"/><rect class="d-box-accent" x="60" y="58" width="20" height="30"/><text class="d-mono" x="70" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="80" y="58" width="20" height="30"/><text class="d-mono" x="90" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="100" y="58" width="20" height="30"/><text class="d-mono" x="110" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="120" y="58" width="20" height="30"/><text class="d-mono" x="130" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="140" y="58" width="20" height="30"/><text class="d-mono" x="150" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="160" y="58" width="20" height="30"/><text class="d-mono" x="170" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="180" y="58" width="20" height="30"/><text class="d-mono" x="190" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="200" y="58" width="20" height="30"/><text class="d-mono" x="210" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="220" y="58" width="20" height="30"/><text class="d-mono" x="230" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="240" y="58" width="20" height="30"/><text class="d-mono" x="250" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="260" y="58" width="20" height="30"/><text class="d-mono" x="270" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="280" y="58" width="20" height="30"/><text class="d-mono" x="290" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="300" y="58" width="20" height="30"/><text class="d-mono" x="310" y="78" text-anchor="middle">0</text>
  <rect class="d-box" x="320" y="58" width="20" height="30"/><text class="d-mono" x="330" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="340" y="58" width="20" height="30"/><text class="d-mono" x="350" y="78" text-anchor="middle">1</text>
  <rect class="d-box" x="360" y="58" width="340" height="30"/><text class="d-mono" x="530" y="78" text-anchor="middle">0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0</text>
  <text class="d-sub" x="70" y="104" text-anchor="middle">31</text><text class="d-sub" x="90" y="104" text-anchor="middle">30</text>
  <text class="d-sub" x="230" y="104" text-anchor="middle">23</text><text class="d-sub" x="250" y="104" text-anchor="middle">22</text>
  <text class="d-sub" x="690" y="104" text-anchor="middle">0</text>
  <path class="d-line" d="M80 112V118H240V112"/><path class="d-line" d="M240 112V118H700V112"/>
  <text class="d-accent-text" x="40" y="136">S = 1</text><text class="d-sub" x="40" y="152">negative</text>
  <text class="d-mono" x="168" y="136" text-anchor="middle">E = 10000010 = 130</text>
  <text class="d-sub" x="168" y="152" text-anchor="middle">e = 130 − 127 = 3</text>
  <text class="d-mono" x="470" y="136" text-anchor="middle">F = 100011 followed by seventeen 0s</text>
  <text class="d-sub" x="470" y="152" text-anchor="middle">significand = 1.100011 (the leading 1 is hidden, not stored)</text>
  <text class="d-label" x="380" y="184" text-anchor="middle">Value = (−1)¹ × 1.100011₂ × 2³ = −1100.011₂ = −12.375</text>
  <text class="d-sub" x="380" y="216" text-anchor="middle">Double precision (64 bits) — same plan, wider fields:</text>
  <rect class="d-fill-accent" x="60" y="226" width="12" height="30"/><rect class="d-box-accent" x="60" y="226" width="12" height="30"/>
  <rect class="d-box" x="72" y="226" width="118" height="30"/><text class="d-sub" x="131" y="245" text-anchor="middle">exponent: 11 bits</text>
  <rect class="d-box" x="190" y="226" width="510" height="30"/><text class="d-sub" x="445" y="245" text-anchor="middle">fraction: 52 bits</text>
  <text class="d-sub" x="380" y="280" text-anchor="middle">single: bias 127, about 7 decimal digits, up to about 3.4 × 10³⁸ · double: bias 1023, about 16 digits, up to about 1.8 × 10³⁰⁸</text>
</svg>
<figcaption>How IEEE 754 stores a real number: sign, biased exponent, fraction. Because a normalised binary number always starts with "1.", that 1 is not stored (the <b>hidden bit</b>), giving 24 bits of precision from 23 stored bits.</figcaption>
</figure>
"""

SECTIONS = [

S("co-numsys", "Number Systems and Base Conversion", (
plain("A <b>number system</b> is a way of writing numbers with a fixed set of symbols called <b>digits</b>. The number of digits is the <b>base</b> (or <b>radix</b>), written r. "
      "Base r uses the digits 0 to r − 1, and each place is worth r times the place on its right. Decimal (base 10) uses 0–9; <b>binary</b> (base 2) uses only 0 and 1.",
      "Computers use binary because an electronic switch has two steady states (off/on, low/high voltage). Long binary strings are hard to read, so we write them in "
      "<b>octal</b> (base 8: one digit = 3 bits) or <b>hexadecimal</b> (base 16: one digit = 4 bits) as a shorthand.",
      analogy="Think of paying with coins. In decimal you have ₹1, ₹10, ₹100 coins and may use up to nine of each. In binary you only have coins of ₹1, ₹2, ₹4, ₹8, ₹16 … "
              "and you may use each coin at most once. ₹13 = ₹8 + ₹4 + ₹1, so 13 = 1101 in binary.")
+ h("The common bases")
+ table(["System", "Base r", "Digits used", "Bits per digit", "Example", "Also written"],
  ["Binary", "2", "0, 1", "1", "1101", "(1101)<sub>2</sub>, 1101b, 0b1101"],
  ["Octal", "8", "0–7", "3", "15", "(15)<sub>8</sub>, 015 (C language), 15o"],
  ["Decimal", "10", "0–9", "about 3.32", "13", "(13)<sub>10</sub>"],
  ["Hexadecimal", "16", "0–9, A=10, B=11, C=12, D=13, E=14, F=15", "4", "D", "(D)<sub>16</sub>, 0xD, Dh, $D"])
+ h("Place values: the one formula behind every conversion")
+ p("A number d<sub>n−1</sub> … d<sub>1</sub> d<sub>0</sub> . d<sub>−1</sub> d<sub>−2</sub> … in base r has the value "
    "<b>Σ d<sub>i</sub> × r<sup>i</sup></b>: digits left of the point get powers r<sup>0</sup>, r<sup>1</sup>, r<sup>2</sup> …; digits right of the point get r<sup>−1</sup>, r<sup>−2</sup> …")
+ ul("Largest n-digit number in base r = <b>r<sup>n</sup> − 1</b> (for example, the largest 8-bit number is 2<sup>8</sup> − 1 = 255).",
     "Number of different values with n digits = <b>r<sup>n</sup></b> (8 bits → 256 values, 0 to 255).",
     "Bits needed to write a number N = ⌊log<sub>2</sub> N⌋ + 1. Bits needed to give K different codes = ⌈log<sub>2</sub> K⌉.")
+ table(["Power", "Value", "Power", "Value", "Name"],
  ["2<sup>0</sup>", "1", "2<sup>10</sup>", "1,024", "1 K (kibi)"],
  ["2<sup>1</sup>", "2", "2<sup>16</sup>", "65,536", "64 K"],
  ["2<sup>4</sup>", "16", "2<sup>20</sup>", "1,048,576", "1 M (mebi)"],
  ["2<sup>7</sup>", "128", "2<sup>24</sup>", "16,777,216", "16 M"],
  ["2<sup>8</sup>", "256", "2<sup>30</sup>", "about 1.07 × 10<sup>9</sup>", "1 G (gibi)"],
  ["2<sup>−1</sup>, 2<sup>−2</sup>, 2<sup>−3</sup>, 2<sup>−4</sup>", "0.5, 0.25, 0.125, 0.0625", "2<sup>32</sup>", "4,294,967,296", "4 G"])
+ table(["Decimal", "Binary", "Octal", "Hex", "Decimal", "Binary", "Octal", "Hex"],
  ["0", "0000", "0", "0", "8", "1000", "10", "8"],
  ["1", "0001", "1", "1", "9", "1001", "11", "9"],
  ["2", "0010", "2", "2", "10", "1010", "12", "A"],
  ["3", "0011", "3", "3", "11", "1011", "13", "B"],
  ["4", "0100", "4", "4", "12", "1100", "14", "C"],
  ["5", "0101", "5", "5", "13", "1101", "15", "D"],
  ["6", "0110", "6", "6", "14", "1110", "16", "E"],
  ["7", "0111", "7", "7", "15", "1111", "17", "F"])
+ h("1. Any base → decimal: multiply by place values and add")
+ example("(1011.01)<sub>2</sub> = 1×8 + 0×4 + 1×2 + 1×1 + 0×0.5 + 1×0.25 = <b>11.25</b>.<br>"
          "(3A.8)<sub>16</sub> = 3×16 + 10×1 + 8×(1/16) = 48 + 10 + 0.5 = <b>58.5</b>.<br>"
          "(231.2)<sub>4</sub> = 2×16 + 3×4 + 1×1 + 2×(1/4) = 32 + 12 + 1 + 0.5 = <b>45.5</b>.<br>"
          "(7B.C)<sub>16</sub> = 7×16 + 11 + 12/16 = 112 + 11 + 0.75 = <b>123.75</b>.", "Worked example: to decimal")
+ h("2. Decimal → base r: divide the whole part, multiply the fraction part")
+ ol("<b>Whole part</b>: divide by r again and again. Write down each remainder. Stop when the quotient is 0. Read the remainders from the <b>last to the first</b> (bottom to top).",
     "<b>Fraction part</b>: multiply by r again and again. Each time, the whole-number part (0 or 1 for binary) is the next digit; keep only the fraction for the next step. "
     "Read the digits from the <b>first to the last</b> (top to bottom). Stop when the fraction becomes 0 or you have enough digits.")
+ code("""
156 to binary                       156 to octal          156 to hex
156 / 2 = 78  remainder 0   (LSB)   156 / 8 = 19  r 4     156 / 16 = 9  r 12 (C)
 78 / 2 = 39  remainder 0            19 / 8 =  2  r 3       9 / 16 = 0  r 9
 39 / 2 = 19  remainder 1             2 / 8 =  0  r 2
 19 / 2 =  9  remainder 1
  9 / 2 =  4  remainder 1           read upwards: 234     read upwards: 9C
  4 / 2 =  2  remainder 0
  2 / 2 =  1  remainder 0
  1 / 2 =  0  remainder 1   (MSB)   read upwards: 10011100
""")
+ example("(156)<sub>10</sub> = <b>(10011100)<sub>2</sub> = (234)<sub>8</sub> = (9C)<sub>16</sub></b>. Check: 128 + 16 + 8 + 4 = 156; 2×64 + 3×8 + 4 = 156; 9×16 + 12 = 156.", "Result")
+ code("""
0.625 to binary            0.375 to binary           0.6875 to octal
0.625 x 2 = 1.25  -> 1     0.375 x 2 = 0.75 -> 0     0.6875 x 8 = 5.5 -> 5
0.25  x 2 = 0.5   -> 0     0.75  x 2 = 1.5  -> 1     0.5    x 8 = 4.0 -> 4
0.5   x 2 = 1.0   -> 1     0.5   x 2 = 1.0  -> 1
read downwards: 0.101      read downwards: 0.011     read downwards: 0.54
""")
+ example("(0.625)<sub>10</sub> = <b>(0.101)<sub>2</sub></b>. (25.375)<sub>10</sub>: 25 = 11001 and 0.375 = 0.011, so <b>(11001.011)<sub>2</sub></b>. "
          "(13.6875)<sub>10</sub>: 13 = 1101, 0.6875 = 0.1011 → <b>(1101.1011)<sub>2</sub></b>. (0.6875)<sub>10</sub> = <b>(0.54)<sub>8</sub></b>.", "Worked example: fractions")
+ example("0.1 × 2 = 0.2 → 0; 0.2 → 0.4 → 0; 0.4 → 0.8 → 0; 0.8 → 1.6 → 1; 0.6 → 1.2 → 1; 0.2 → 0 … the pattern 0011 repeats for ever: "
          "(0.1)<sub>10</sub> = <b>(0.0 0011 0011 0011 …)<sub>2</sub></b>. In hex it is 0.1999…<sub>16</sub>. "
          "Rule: a decimal fraction has an exact (finite) binary form <b>only if its denominator, in lowest terms, is a power of 2</b> (0.5, 0.25, 0.375 = 3/8 are exact; 0.1 = 1/10 and 0.2 are not). "
          "This is why 0.1 cannot be stored exactly in a computer (see [[co-float]]).", "Worked example: a fraction that never ends")
+ h("3. Binary ↔ octal ↔ hexadecimal: group the bits")
+ ul("Binary → octal: make groups of <b>3 bits</b>; binary → hex: groups of <b>4 bits</b>. Start <b>from the binary point</b> and go outwards: leftwards for the whole part, rightwards for the fraction. Add zeros at the far ends to complete a group.",
     "Octal/hex → binary: replace each digit by its 3-bit / 4-bit pattern.",
     "Octal ↔ hex: go through binary (never through decimal — that is slower).")
+ example("(1011101.1101)<sub>2</sub><br>"
          "Octal: <code>001 011 101 . 110 100</code> = <b>(135.64)<sub>8</sub></b> (a 0 was added on the right of the fraction, two 0s on the left).<br>"
          "Hex: <code>0101 1101 . 1101</code> = <b>(5D.D)<sub>16</sub></b>.<br>"
          "Decimal check: 93 + 13/16 = 93.8125 in all three.", "Worked example: grouping")
+ example("(725)<sub>8</sub> → binary <code>111 010 101</code> → regroup in fours from the right: <code>0001 1101 0101</code> → <b>(1D5)<sub>16</sub></b>. "
          "(2024)<sub>10</sub> = (7E8)<sub>16</sub> = <code>0111 1110 1000</code> = <code>011 111 101 000</code> = (3750)<sub>8</sub>.", "Worked example: octal to hex")
+ example("Two bases that are not powers of the same number: go through decimal. (212)<sub>3</sub> = 2×9 + 1×3 + 2 = 23; 23 ÷ 5 = 4 r 3, 4 ÷ 5 = 0 r 4 → <b>(43)<sub>5</sub></b>.", "Worked example: base 3 to base 5")
+ example("(3F)<sub>16</sub> + (2C)<sub>16</sub>: F + C = 15 + 12 = 27 = 16 + 11 → write B, carry 1. 3 + 2 + 1 = 6. Answer <b>(6B)<sub>16</sub></b> (63 + 44 = 107 = 6×16 + 11).", "Worked example: hex addition")
+ h("4. Finding an unknown base (very common)")
+ p("Method: expand both sides with place values, make an equation in r, solve it, and keep only the answer that is a whole number <b>larger than every digit used</b>.")
+ example("(121)<sub>r</sub> = (144)<sub>8</sub>. Right side = 1×64 + 4×8 + 4 = 100. Left side = r² + 2r + 1 = (r + 1)². So (r + 1)² = 100 → r + 1 = 10 → <b>r = 9</b> (r = −11 is rejected).", "Numerical 1")
+ example("(193)<sub>x</sub> = (623)<sub>8</sub> (GATE). Right side = 6×64 + 2×8 + 3 = 403. Left side = x² + 9x + 3. So x² + 9x − 400 = 0 → (x + 25)(x − 16) = 0 → <b>x = 16</b>. Digit 9 &lt; 16, so it is valid.", "Numerical 2")
+ example("√(224)<sub>r</sub> = (13)<sub>r</sub>. Square both sides: 2r² + 2r + 4 = (r + 3)² = r² + 6r + 9 → r² − 4r − 5 = 0 → (r − 5)(r + 1) = 0 → <b>r = 5</b>. All digits (2, 4, 1, 3) are below 5. ✓", "Numerical 3")
+ example("(312)<sub>x</sub> = (20)<sub>x</sub> × (13.1)<sub>x</sub>. Left = 3x² + x + 2. Right = 2x × (x + 3 + 1/x) = 2x² + 6x + 2. So x² − 5x = 0 → <b>x = 5</b>.", "Numerical 4")
+ example("(24)<sub>b</sub> + (17)<sub>b</sub> = (40)<sub>b</sub>. (2b + 4) + (b + 7) = 4b → 3b + 11 = 4b → <b>b = 11</b>. (Digit 7 needs b &gt; 7. ✓)", "Numerical 5")
+ example("(123)<sub>5</sub> = (x8)<sub>y</sub>: how many pairs (x, y)? Left = 25 + 10 + 3 = 38. Right = x·y + 8, so x·y = 30. Because the digit 8 appears, y ≥ 9, and a digit x &lt; y. "
          "Pairs: (x, y) = (1, 30), (2, 15), (3, 10) → <b>3 solutions</b>. (5 × 6 fails because y = 6 &lt; 9.)", "Numerical 6: counting solutions (GATE)")
+ h("5. Quick counting numericals")
+ example("Bits to write 1000: 2<sup>9</sup> = 512 ≤ 1000 &lt; 1024 = 2<sup>10</sup> → <b>10 bits</b>. Bits to write 256: 9 (100000000). But bits to give 256 <i>different</i> codes (0–255): only 8.", "Numerical 7")
+ example("How many 1s are in the binary form of 4 × 4096 + 9 × 256 + 7 × 16 + 5? Since 4096 = 16³, 256 = 16², this is simply (4975)<sub>16</sub> = "
          "<code>0100 1001 0111 0101</code> → 1 + 2 + 3 + 2 = <b>8 ones</b>. (Spot the powers of 16 and write hex directly.)", "Numerical 8 (GATE type)")
+ trap("A base must be <b>bigger than its largest digit</b>: (128)<sub>r</sub> needs r ≥ 9. When converting fractions, read the integer parts <b>downwards</b> (first one first) — the opposite of the remainders for whole numbers. Group bits for octal/hex <b>from the binary point outwards</b>, not from the left end.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-number">PYQs — number systems</a>.')
+ key("Value = Σ digit × r<sup>position</sup>. Decimal → base r: whole part by repeated <b>division</b> (remainders read bottom-up), fraction by repeated <b>multiplication</b> (integer parts read top-down). "
      "Octal = 3-bit groups, hex = 4-bit groups, grouped from the point. 0.1 has no exact binary form (denominator must be a power of 2). "
      "Base-finding: expand both sides, solve, reject roots ≤ largest digit — (121)<sub>r</sub> = (144)<sub>8</sub> → r = 9; (193)<sub>x</sub> = (623)<sub>8</sub> → x = 16; √(224)<sub>r</sub> = 13 → r = 5. "
      "n bits → 2<sup>n</sup> values, max 2<sup>n</sup> − 1.", "Most likely to be asked")
)),

S("co-complements", "Complements and Signed Numbers (Sign-Magnitude, 1's and 2's Complement)", (
plain("A computer has no minus sign — only bits. So it needs a rule for storing <b>negative numbers</b>. There are three classic rules: <b>sign-magnitude</b>, "
      "<b>1's complement</b> and <b>2's complement</b>. Almost every modern computer uses <b>2's complement</b>, because it has only one zero and the same adder circuit "
      "works for positive and negative numbers.",
      "A <b>complement</b> is 'what you must add to reach a round number'. Complements let a computer <b>subtract by adding</b>, so it needs no separate subtractor.",
      analogy="A 4-digit car odometer at 0000: roll it back by 1 and it shows 9999. So, on that meter, 9999 behaves like −1, 9998 like −2, and so on. "
              "That is the 10's complement. Two's complement is exactly the same idea with a binary meter: 1111 behaves like −1.")
+ h("r's and (r − 1)'s complement")
+ table(["Complement", "Formula (N has n whole digits)", "Quick method"],
  ["<b>(r − 1)'s</b> — diminished radix (9's, 1's, 7's, 15's)", "(r<sup>n</sup> − 1) − N", "Subtract each digit from r − 1. In binary: <b>flip every bit</b>"],
  ["<b>r's</b> — radix (10's, 2's, 8's, 16's)", "r<sup>n</sup> − N  (= (r − 1)'s + 1; the r's complement of 0 is 0)", "Add 1 to the (r − 1)'s complement. In binary: copy bits from the right up to and including the <b>first 1</b>, then flip the rest"])
+ table(["Number", "(r − 1)'s complement", "r's complement"],
  ["(2370)<sub>10</sub>, 4 digits", "9's: 7629", "10's: 7630"],
  ["(546700)<sub>10</sub>", "9's: 453299", "10's: 453300"],
  ["(012398)<sub>10</sub>", "9's: 987601", "10's: 987602"],
  ["(101100)<sub>2</sub>", "1's: 010011", "2's: 010100"],
  ["(01101000)<sub>2</sub>", "1's: 10010111", "2's: 10011000 (copy '1000', flip '0110' → '1001')"],
  ["(562)<sub>8</sub>", "7's: 215", "8's: 216"],
  ["(3A9)<sub>16</sub>", "15's: C56", "16's: C57"])
+ note("For a number with a fraction (n whole digits, m fraction digits): r's complement = r<sup>n</sup> − N and (r − 1)'s complement = r<sup>n</sup> − r<sup>−m</sup> − N. Example: 1's complement of 101.01 is 010.10; 2's complement is 010.11.")
+ h("Three ways to store a signed integer in n bits")
+ table(["Method", "How −N is written", "Range for n bits", "Zeros", "−45 in 8 bits"],
  ["<b>Sign-magnitude</b>", "Sign bit 1 + magnitude of N", "−(2<sup>n−1</sup> − 1) to +(2<sup>n−1</sup> − 1)", "Two: +0 (0000 0000) and −0 (1000 0000)", "1010 1101"],
  ["<b>1's complement</b>", "Flip every bit of +N", "−(2<sup>n−1</sup> − 1) to +(2<sup>n−1</sup> − 1)", "Two: +0 (0000 0000) and −0 (1111 1111)", "1101 0010"],
  ["<b>2's complement</b>", "Flip every bit of +N, then add 1", "<b>−2<sup>n−1</sup> to +(2<sup>n−1</sup> − 1)</b>", "<b>One</b> (0000 0000)", "1101 0011"],
  ["Excess-K (biased)", "Store N + K (usually K = 2<sup>n−1</sup>)", "−2<sup>n−1</sup> to +(2<sup>n−1</sup> − 1) for K = 2<sup>n−1</sup>", "One", "−45 + 128 = 83 = 0101 0011"])
+ p("Positive numbers look the same in the first three methods (sign bit 0, then the normal binary value). Only the negatives differ. In all three, the leftmost bit is 1 for a negative number.")
+ h("All sixteen 4-bit patterns")
+ table(["Bits", "Unsigned", "Sign-magnitude", "1's complement", "2's complement", "Excess-8"],
  ["0000", "0", "+0", "+0", "0", "−8"],
  ["0001", "1", "+1", "+1", "+1", "−7"],
  ["0010", "2", "+2", "+2", "+2", "−6"],
  ["0011", "3", "+3", "+3", "+3", "−5"],
  ["0100", "4", "+4", "+4", "+4", "−4"],
  ["0101", "5", "+5", "+5", "+5", "−3"],
  ["0110", "6", "+6", "+6", "+6", "−2"],
  ["0111", "7", "+7", "+7", "+7", "−1"],
  ["1000", "8", "−0", "−7", "<b>−8</b>", "0"],
  ["1001", "9", "−1", "−6", "−7", "+1"],
  ["1010", "10", "−2", "−5", "−6", "+2"],
  ["1011", "11", "−3", "−4", "−5", "+3"],
  ["1100", "12", "−4", "−3", "−4", "+4"],
  ["1101", "13", "−5", "−2", "−3", "+5"],
  ["1110", "14", "−6", "−1", "−2", "+6"],
  ["1111", "15", "−7", "−0", "<b>−1</b>", "+7"])
+ h("Ranges to learn by heart")
+ table(["Bits n", "Unsigned", "Sign-magnitude and 1's complement", "2's complement"],
  ["4", "0 to 15", "−7 to +7", "−8 to +7"],
  ["8", "0 to 255", "−127 to +127", "<b>−128 to +127</b>"],
  ["16", "0 to 65,535", "−32,767 to +32,767", "−32,768 to +32,767"],
  ["32", "0 to 4,294,967,295", "−2,147,483,647 to +2,147,483,647", "−2,147,483,648 to +2,147,483,647"],
  ["n", "0 to 2<sup>n</sup> − 1", "±(2<sup>n−1</sup> − 1)", "−2<sup>n−1</sup> to 2<sup>n−1</sup> − 1"])
+ h("Reading a 2's complement number directly")
+ p("Give the leftmost bit a <b>negative</b> weight: value = −b<sub>n−1</sub>·2<sup>n−1</sup> + (the rest as usual). Or: if the sign bit is 1, take the 2's complement to get the size and put a minus sign.")
+ example("Pattern <code>11101100</code>:<br>"
          "As <b>unsigned</b>: 128 + 64 + 32 + 8 + 4 = <b>236</b>.<br>"
          "As <b>2's complement</b>: −128 + 64 + 32 + 8 + 4 = <b>−20</b> (check: 2's complement of 11101100 is 00010100 = 20).<br>"
          "As <b>sign-magnitude</b>: sign 1, magnitude 1101100 = 108 → <b>−108</b>.<br>"
          "As <b>1's complement</b>: flip → 00010011 = 19 → <b>−19</b>.", "Worked example: one pattern, four meanings")
+ example("+45 = 0010 1101. Sign-magnitude −45 = <b>1010 1101</b>. 1's complement −45 = <b>1101 0010</b>. 2's complement −45 = 1101 0010 + 1 = <b>1101 0011</b>.", "Worked example: writing −45 in 8 bits")
+ example("16-bit hex <code>FF9C</code> as a 2's complement number: sign bit is 1 (F = 1111), so it is negative. FFFF − FF9C = 0063, plus 1 = 0064 = 100 → <b>−100</b>.", "Worked example: hex 2's complement")
+ example("What is the smallest number of bits to store every integer from −100 to +100 in 2's complement? 7 bits give −64 to +63 (too small); 8 bits give −128 to +127 → <b>8 bits</b>. "
          "To store −129 you need 9 bits (range −256 to +255). In sign-magnitude, ±100 also needs 8 bits (±127).", "Numerical: bits needed")
+ h("Sign extension")
+ p("To widen a 2's complement number (say 4 bits → 8 bits) without changing its value, <b>copy the sign bit</b> into all the new places on the left.")
+ example("−5 in 4 bits = <code>1011</code> → 8 bits <b><code>1111 1011</code></b>. +5 = <code>0101</code> → <b><code>0000 0101</code></b>. "
          "In <b>sign-magnitude</b> you instead keep the sign bit at the left and fill zeros after it: −5 = <code>1101</code> → <code>1000 0101</code>.", "Worked example: sign extension")
+ trap("2's complement range is <b>not symmetric</b>: 8 bits give −128 to +127. The 2's complement of the most negative number (1000 0000 = −128) is <b>itself</b>, so −(−128) overflows. "
       "All 1s means −1 in 2's complement, −0 in 1's complement, and −(2<sup>n−1</sup> − 1) in sign-magnitude. Sign-magnitude and 1's complement have <b>two zeros</b>; 2's complement has one.")
+ key("(r − 1)'s complement = r<sup>n</sup> − 1 − N (flip bits); r's complement = r<sup>n</sup> − N = (r − 1)'s + 1 (copy up to first 1, flip the rest). "
      "n-bit ranges: unsigned 0 to 2<sup>n</sup> − 1; sign-magnitude and 1's ±(2<sup>n−1</sup> − 1) with two zeros; <b>2's −2<sup>n−1</sup> to 2<sup>n−1</sup> − 1</b>, one zero, 8-bit −128 to +127. "
      "Value of a 2's complement pattern: MSB weight −2<sup>n−1</sup>. Sign extension: copy the sign bit. Excess-2<sup>n−1</sup> (biased) is used for floating-point exponents.", "Most likely to be asked")
)),

S("co-arith", "Binary Arithmetic, Overflow and Shifts", (
plain("Binary arithmetic follows the same rules as school arithmetic, just with two digits. 1 + 1 = 10 (write 0, carry 1). "
      "Computers <b>subtract by adding the complement</b>: A − B = A + (2's complement of B).",
      "<b>Overflow</b> means the true answer is too big (or too small) to fit in the n bits available, so the stored answer is wrong. "
      "For unsigned numbers this shows up as a <b>carry out</b>; for signed (2's complement) numbers it shows up as a <b>wrong sign</b>.",
      analogy="A 3-digit odometer reading 998 plus 5 km shows 003. The extra '1' fell off the left end — that is a carry out. "
              "If the meter only had room for 'signed' values, jumping from the biggest positive number into the negatives would be overflow.")
+ h("Rules")
+ table(["Addition", "Sum", "Carry", "Subtraction", "Difference", "Borrow"],
  ["0 + 0", "0", "0", "0 − 0", "0", "0"],
  ["0 + 1", "1", "0", "1 − 0", "1", "0"],
  ["1 + 0", "1", "0", "1 − 1", "0", "0"],
  ["1 + 1", "0", "1", "0 − 1", "1", "1"],
  ["1 + 1 + 1", "1", "1", "", "", ""])
+ example("1011 + 0111 (11 + 7) = <b>10010</b> (18). 1101 − 0110 (13 − 6) = <b>0111</b> (7).", "Worked example")
+ h("Subtraction with complements (unsigned numbers, Morris Mano method)")
+ ol("To find M − N, add M to the <b>r's complement</b> of N.",
     "If there is an <b>end carry</b> (M ≥ N), throw it away. The rest is the answer (positive).",
     "If there is <b>no end carry</b> (M &lt; N), the answer is negative: take the r's complement of the sum and put a minus sign.")
+ example("X = 1010100 (84), Y = 1000011 (67).<br>"
          "<b>X − Y</b>: 2's complement of Y = 0111101. 1010100 + 0111101 = <b>1</b> 0010001. End carry → discard it → <b>0010001 = 17</b>.<br>"
          "<b>Y − X</b>: 2's complement of X = 0101100. 1000011 + 0101100 = 1101111, no end carry → answer = −(2's complement of 1101111) = <b>−0010001 = −17</b>.", "Worked example: 2's complement subtraction")
+ example("Same numbers with <b>1's complement</b>: X − Y: 1010100 + 0111100 = <b>1</b> 0010000. The end carry is <b>added back</b> to the lowest bit (end-around carry): 0010000 + 1 = <b>0010001 = 17</b>. "
          "Y − X: 1000011 + 0101011 = 1101110, no carry → −(1's complement of 1101110) = <b>−0010001</b>.", "Worked example: 1's complement subtraction")
+ example("72532 − 3250: 10's complement of 03250 is 96750. 72532 + 96750 = <b>1</b>69282 → discard carry → <b>69282</b>. "
          "3250 − 72532: 03250 + 27468 = 30718, no carry → −(10's complement of 30718) = <b>−69282</b>.", "Worked example: 10's complement (decimal)")
+ h("Adding signed 2's complement numbers")
+ p("Just add all the bits, <b>including the sign bits</b>, and ignore any carry out of the leftmost bit. The answer is correct unless overflow occurs.")
+ table(["Decimal", "8-bit working", "Result", "Carry out", "Correct?"],
  ["+6 + (−13)", "00000110 + 11110011", "11111001 = −7", "0", "Yes"],
  ["−6 + (+13)", "11111010 + 00001101", "00000111 = +7", "1 (ignore)", "Yes"],
  ["−6 + (−13)", "11111010 + 11110011", "11101101 = −19", "1 (ignore)", "Yes"],
  ["+45 + (−20)", "00101101 + 11101100", "00011001 = +25", "1 (ignore)", "Yes"],
  ["+100 + 27", "01100100 + 00011011", "01111111 = +127", "0", "Yes (just fits)"],
  ["<b>+70 + 80</b>", "01000110 + 01010000", "10010110 = −106", "0", "<b>No — overflow</b> (150 &gt; 127)"],
  ["<b>−70 + (−80)</b>", "10111010 + 10110000", "01101010 = +106", "1", "<b>No — overflow</b> (−150 &lt; −128)"])
+ h("Detecting overflow")
+ ul("Overflow can happen <b>only when both numbers have the same sign</b>. Adding a positive and a negative number never overflows.",
     "<b>Sign rule</b>: overflow if two positives give a negative, or two negatives give a positive.",
     "<b>Carry rule</b> (what hardware uses): <b>V = C<sub>in</sub> ⊕ C<sub>out</sub></b> of the sign (MSB) position. If the carry <i>into</i> the MSB differs from the carry <i>out of</i> the MSB, there is overflow — one XOR gate.",
     "For <b>unsigned</b> addition, overflow = carry out of the MSB (C = 1). For unsigned subtraction, it is a borrow.")
+ example("4-bit: <b>+5 + 4</b>: 0101 + 0100 = 1001 (−7). Carry into MSB = 1, carry out = 0 → V = 1 → <b>overflow</b> (+9 does not fit in −8…+7).<br>"
          "<b>−8 + (−1)</b>: 1000 + 1111 = 1 0111 (+7). Carry in = 0, carry out = 1 → V = 1 → <b>overflow</b>.<br>"
          "<b>+7 + (−3)</b>: 0111 + 1101 = 1 0100 (+4). Carry in = 1, carry out = 1 → V = 0 → correct, even though there is a carry out.<br>"
          "8-bit: <b>100 + 28</b>: 01100100 + 00011100 = 10000000 (−128) → carry in 1, carry out 0 → <b>overflow</b>.", "Worked example: overflow")
+ h("Carry flag vs overflow flag")
+ table(["8-bit addition (hex)", "Result", "As unsigned", "As signed", "C (carry)", "V (overflow)"],
  ["7F + 01", "80", "127 + 1 = 128 ✓", "+127 + 1 = −128 ✗", "0", "<b>1</b>"],
  ["FF + 01", "00", "255 + 1 = 0 ✗", "−1 + 1 = 0 ✓", "<b>1</b>", "0"],
  ["80 + 80", "00", "128 + 128 = 0 ✗", "−128 + −128 = 0 ✗", "<b>1</b>", "<b>1</b>"],
  ["01 + 01", "02", "1 + 1 = 2 ✓", "+1 + 1 = +2 ✓", "0", "0"])
+ p("The adder does not know whether you mean signed or unsigned. It sets <b>both</b> flags; the program checks C for unsigned numbers and V for signed numbers.")
+ table(["Status flag", "Set to 1 when"],
  ["C — carry", "Carry out of the MSB (unsigned overflow), or a borrow in subtraction"],
  ["Z — zero", "Result is all 0s"],
  ["S or N — sign/negative", "MSB of the result is 1"],
  ["V or O — overflow", "Signed overflow (C<sub>in</sub> ⊕ C<sub>out</sub> of MSB = 1)"],
  ["P — parity", "Result has an even number of 1s (8085/x86 convention)"],
  ["AC — auxiliary carry", "Carry from bit 3 to bit 4 (needed for BCD correction, see [[co-codes]])"])
+ h("Multiplying and dividing by shifting")
+ table(["Shift", "What happens", "Effect"],
  ["Logical left", "All bits move left; 0 enters on the right; the MSB falls into the carry", "× 2 (unsigned). Overflow if a 1 falls out"],
  ["Arithmetic left", "Same as logical left", "× 2 (signed). Overflow if the <b>sign bit changes</b>"],
  ["Logical right", "Bits move right; <b>0</b> enters on the left", "÷ 2 for unsigned numbers (remainder lost)"],
  ["<b>Arithmetic right</b>", "Bits move right; the <b>sign bit is copied</b> into the left", "÷ 2 for signed numbers, rounding <b>down</b> (towards −∞)"],
  ["Circular (rotate)", "The bit that falls out re-enters at the other end", "No bits lost; used in bit tests and encryption"],
  ["Rotate through carry", "The carry flag is part of the circle (n + 1 bits)", "Used for multi-word shifts"])
+ example("22 = 00010110 → shift left 1 → 00101100 = <b>44</b>.<br>"
          "−20 = 11101100 → arithmetic right 1 → 11110110 = <b>−10</b>.<br>"
          "−7 = 11111001 → arithmetic right 1 → 11111100 = <b>−4</b> (not −3: arithmetic right shift rounds towards −∞).<br>"
          "+96 = 01100000 → shift left 1 → 11000000 = −64 as a signed number: the sign bit changed, so <b>overflow</b> (192 &gt; 127).<br>"
          "13 × 10 = 13 × 8 + 13 × 2 = (13 &lt;&lt; 3) + (13 &lt;&lt; 1) = 104 + 26 = <b>130</b> — multiplying by a constant with shifts and adds.", "Worked example: shifts")
+ h("Long multiplication and division in binary")
+ code("""
Multiply 1011 (11) x 1101 (13)
        1011
      x 1101
      ------
        1011      (1011 x 1)
       0000       (1011 x 0, shifted one place)
      1011        (1011 x 1, shifted two places)
     1011         (1011 x 1, shifted three places)
    --------
    10001111      = 143

Divide 100111 (39) by 101 (5)
           111    quotient = 7
       --------
  101 ) 100111
        1001      first 3 bits 100 < 101, so take 4 bits: 1001 >= 101 -> quotient bit 1
       - 101
        ----
         1001     100 left, bring down the next 1 -> 1001 -> quotient bit 1
        - 101
         ----
          1001    100 left, bring down the last 1 -> 1001 -> quotient bit 1
         - 101
          ----
           100    remainder = 4
""")
+ p("An n-bit × n-bit multiplication needs up to <b>2n bits</b> for the product. Faster signed multiplication (Booth's algorithm) and restoring / non-restoring division are in [[co-alualgo]].")
+ trap("A carry out does <b>not</b> always mean overflow: in signed addition, −6 + 13 gives a carry out but the answer +7 is correct. Overflow in 2's complement = carry into MSB ≠ carry out of MSB. "
       "Adding numbers of <b>opposite</b> signs can never overflow. In 1's complement subtraction the end carry is <b>added back</b>; in 2's complement it is <b>discarded</b>.")
+ key("A − B = A + 2's complement of B. Unsigned (Mano): end carry → discard, positive; no end carry → negative, take r's complement of the sum. 1's complement: end-around carry. "
      "Signed overflow only when same signs give a different sign; hardware test <b>V = C<sub>in</sub> ⊕ C<sub>out</sub></b> of MSB; unsigned overflow = carry flag. "
      "Left shift = ×2; arithmetic right shift = ÷2 keeping the sign (−7 → −4). n × n bits → 2n-bit product.", "Most likely to be asked")
)),

S("co-codes", "Binary Codes: BCD, Excess-3, Gray, ASCII, Unicode and Parity", (
plain("A <b>code</b> is an agreed bit pattern for each symbol. It is not the same as converting a number to binary. For example, in <b>BCD</b> each decimal digit gets its own 4 bits, "
      "so 39 is <code>0011 1001</code>, while the binary value of 39 is <code>100111</code>.",
      "Codes are designed for a purpose: BCD for showing decimal digits, <b>Gray code</b> so that only one bit changes at a time, <b>ASCII/Unicode</b> for letters, and <b>parity</b> to catch errors.",
      analogy="Your mobile keypad: the key '2' also stands for A, B, C. The keypad does not do arithmetic; it is just an agreed mapping from keys to letters. A binary code is the same — an agreed table, not a calculation.")
+ h("Weighted and non-weighted codes")
+ ul("<b>Weighted code</b>: each bit position has a fixed weight, and the digit = sum of the weights of the 1 bits. Examples: 8421 (BCD), 2421, 5211, 84-2-1 (negative weights).",
     "<b>Non-weighted code</b>: the positions have no fixed weights. Examples: <b>excess-3</b>, <b>Gray code</b>.",
     "<b>Self-complementing code</b>: the 9's complement of a digit is obtained just by <b>flipping all its bits</b>. Excess-3, 2421, 5211 and 84-2-1 are self-complementing; 8421 BCD is not. "
     "For a weighted code to be self-complementing, its weights must add up to 9 (2+4+2+1 = 9, 8+4−2−1 = 9, 5+2+1+1 = 9).")
+ table(["Decimal", "8421 BCD", "Excess-3", "2421 (Aiken)", "84-2-1", "Gray (4-bit)"],
  ["0", "0000", "0011", "0000", "0000", "0000"],
  ["1", "0001", "0100", "0001", "0111", "0001"],
  ["2", "0010", "0101", "0010", "0110", "0011"],
  ["3", "0011", "0110", "0011", "0101", "0010"],
  ["4", "0100", "0111", "0100", "0100", "0110"],
  ["5", "0101", "1000", "1011", "1011", "0111"],
  ["6", "0110", "1001", "1100", "1010", "0101"],
  ["7", "0111", "1010", "1101", "1001", "0100"],
  ["8", "1000", "1011", "1110", "1000", "1100"],
  ["9", "1001", "1100", "1111", "1111", "1101"])
+ example("Excess-3: 2 = 0101; flip all bits → 1010 = excess-3 of <b>7</b>, and 9 − 2 = 7. ✓ 2421: 3 = 0011; flip → 1100 = <b>6</b> = 9 − 3. ✓ "
          "8421 BCD: 2 = 0010; flip → 1101, which is not even a valid BCD digit — so BCD is not self-complementing.", "Worked example: self-complementing")
+ h("BCD (Binary-Coded Decimal, 8421 code)")
+ ul("Each decimal digit → its own 4-bit binary pattern. Only 10 of the 16 patterns are used; the 6 patterns <b>1010 to 1111 are invalid</b> in BCD.",
     "<b>Packed BCD</b>: two digits per byte (39 = 0011 1001). <b>Unpacked BCD</b>: one digit per byte (39 = 00000011 00001001).",
     "BCD needs more bits than pure binary, but converts easily to and from decimal displays — used in calculators, digital clocks, meters and financial (COBOL) data.",
     "An n-digit decimal number needs <b>4n bits</b> in BCD.")
+ example("(395)<sub>10</sub> in BCD = <b>0011 1001 0101</b> (12 bits). In binary it is 1 1000 1011 (9 bits). The two are completely different patterns.", "Worked example: BCD vs binary")
+ h("BCD addition: add 6 to correct")
+ p("Add two BCD digits as ordinary binary numbers. If the 4-bit sum is <b>more than 9</b> (1010–1111) <b>or a carry came out</b>, add <b>6 (0110)</b>. The +6 skips the six invalid patterns, and produces the correct decimal carry.")
+ example("4 + 5: 0100 + 0101 = 1001 = 9 — valid, no correction.<br>"
          "8 + 7: 1000 + 0111 = 1111 (15 &gt; 9, invalid) → + 0110 = <b>1 0101</b> → carry 1, digit 5 → BCD <b>0001 0101</b> = 15.<br>"
          "9 + 9: 1001 + 1001 = 1 0010 (a carry came out) → + 0110 = <b>1 1000</b> → <b>0001 1000</b> = 18.", "Worked example: BCD addition of digits")
+ table(["Digit position", "Add", "Binary sum", "Correction", "Result digit, carry"],
  ["Units", "5 + 7 + 0", "01100 (12)", "+ 0110 → 10010", "2, carry 1"],
  ["Tens", "8 + 6 + 1", "01111 (15)", "+ 0110 → 10101", "5, carry 1"],
  ["Hundreds", "4 + 3 + 1", "01000 (8)", "none", "8, carry 0"])
+ example("485 + 367 = <b>1000 0101 0010</b> (BCD) = 852. Each digit is corrected separately, from right to left.", "Result: multi-digit BCD addition")
+ h("Excess-3 (XS-3)")
+ ul("Excess-3 code of a digit = its BCD value <b>+ 3 (0011)</b>. Example: 47 → 0111 1010.",
     "Non-weighted and self-complementing; no code word is 0000 (useful to tell 'zero' from 'no signal').",
     "Used in old decimal arithmetic units because 9's complement is just a bit flip.")
+ h("Gray code (reflected binary code)")
+ ul("Consecutive numbers differ in <b>exactly one bit</b> (unit-distance code). It is also <b>cyclic</b>: the last value (1000 for 15) differs from 0000 in one bit.",
     "Called <b>reflected</b> because the n-bit list is the (n − 1)-bit list followed by the same list in reverse (mirror image), with 0 and 1 put in front.",
     "Non-weighted, so it is not used for arithmetic.",
     "Uses: <b>rotary/shaft position encoders</b> (no false readings when several bits would change at once), <b>K-map ordering</b> (see [[co-kmap]]), analogue-to-digital converters, low-power counters, and passing counter values between clock domains.")
+ table(["Dec", "Binary", "Gray", "Dec", "Binary", "Gray"],
  ["0", "0000", "0000", "8", "1000", "1100"],
  ["1", "0001", "0001", "9", "1001", "1101"],
  ["2", "0010", "0011", "10", "1010", "1111"],
  ["3", "0011", "0010", "11", "1011", "1110"],
  ["4", "0100", "0110", "12", "1100", "1010"],
  ["5", "0101", "0111", "13", "1101", "1011"],
  ["6", "0110", "0101", "14", "1110", "1001"],
  ["7", "0111", "0100", "15", "1111", "1000"])
+ h("Binary → Gray and Gray → binary")
+ ol("<b>Binary → Gray</b>: the first (MSB) Gray bit = the first binary bit. Every next Gray bit = <b>XOR of two neighbouring binary bits</b> (g<sub>i</sub> = b<sub>i+1</sub> ⊕ b<sub>i</sub>). Short form: G = B ⊕ (B shifted right by 1).",
     "<b>Gray → binary</b>: the first binary bit = the first Gray bit. Every next binary bit = <b>the binary bit you just wrote ⊕ the next Gray bit</b> (b<sub>i</sub> = b<sub>i+1</sub> ⊕ g<sub>i</sub>).")
+ example("Binary 1011 → Gray: 1, 1⊕0 = 1, 0⊕1 = 1, 1⊕1 = 0 → <b>1110</b>.<br>"
          "Binary 10110 → Gray: 1, 1⊕0=1, 0⊕1=1, 1⊕1=0, 1⊕0=1 → <b>11101</b>.<br>"
          "Decimal 13 = 1101 → Gray <b>1011</b>.", "Worked example: binary to Gray")
+ example("Gray 1101 → binary: b3 = 1; b2 = 1⊕1 = 0; b1 = 0⊕0 = 0; b0 = 0⊕1 = 1 → <b>1001</b> (9).<br>"
          "Gray 10110 → binary: 1; 1⊕0 = 1; 1⊕1 = 0; 0⊕1 = 1; 1⊕0 = 1 → <b>11011</b> (27).<br>"
          "Gray 1110 → binary <b>1011</b> (11) — the reverse of the first example above.", "Worked example: Gray to binary")
+ h("Alphanumeric codes: ASCII, EBCDIC, Unicode")
+ table(["Code", "Bits", "Characters", "Notes"],
  ["<b>ASCII</b> (American Standard Code for Information Interchange)", "<b>7</b>", "128", "33 control characters (0–31 and 127) + 95 printable (32–126, including space). Usually stored in a byte with the 8th bit 0 or used for parity"],
  ["Extended ASCII (ISO 8859-1 / code pages)", "8", "256", "Upper 128 for accented letters and symbols; not one single standard"],
  ["<b>EBCDIC</b> (Extended Binary Coded Decimal Interchange Code)", "8", "256", "IBM mainframes; letters are not in one continuous block"],
  ["ISCII", "8", "256", "Indian Script Code for Information Interchange (1991); replaced by Unicode"],
  ["<b>Unicode</b>", "Code points U+0000 to U+10FFFF", "1,114,112 code points (17 planes × 65,536)", "One number for every character of every script; stored using UTF-8, UTF-16 or UTF-32"],
  ["Baudot / Hollerith", "5 / 12", "", "Old teleprinter code / punched-card code"])
+ table(["Character", "Decimal", "Hex", "Character", "Decimal", "Hex"],
  ["NUL", "0", "00", "'0'", "48", "30"],
  ["LF (line feed)", "10", "0A", "'9'", "57", "39"],
  ["CR (carriage return)", "13", "0D", "'A'", "<b>65</b>", "41"],
  ["ESC", "27", "1B", "'Z'", "90", "5A"],
  ["Space", "32", "20", "'a'", "<b>97</b>", "61"],
  ["DEL", "127", "7F", "'z'", "122", "7A"])
+ ul("Lower case = upper case + <b>32</b> (only bit 5 differs: 'A' = 100 0001, 'a' = 110 0001).",
     "Digit character → number: subtract 48 (0x30). '7' = 55 → 7.")
+ table(["UTF-8 byte pattern", "Code points", "Bytes"],
  ["0xxxxxxx", "U+0000 to U+007F (same as ASCII)", "1"],
  ["110xxxxx 10xxxxxx", "U+0080 to U+07FF", "2"],
  ["1110xxxx 10xxxxxx 10xxxxxx", "U+0800 to U+FFFF (includes Devanagari and ₹)", "3"],
  ["11110xxx 10xxxxxx 10xxxxxx 10xxxxxx", "U+10000 to U+10FFFF (emoji, rare scripts)", "4"])
+ example("₹ is U+20B9 = <code>0010 0000 1011 1001</code>. It needs 3 bytes: put the 16 bits into 1110<b>xxxx</b> 10<b>xxxxxx</b> 10<b>xxxxxx</b> → "
          "1110<b>0010</b> 10<b>000010</b> 10<b>111001</b> = <b>E2 82 B9</b>.<br>"
          "Other examples: 'A' (U+0041) → 41 (1 byte); 'é' (U+00E9) → C3 A9; 'क' (U+0915) → E0 A4 95; 😀 (U+1F600) → F0 9F 98 80 in UTF-8, D83D DE00 (a surrogate pair) in UTF-16.", "Worked example: UTF-8 encoding")
+ table(["Encoding", "Size per character", "Note"],
  ["UTF-8", "1 to 4 bytes", "ASCII-compatible; most used on the web"],
  ["UTF-16", "2 or 4 bytes", "Characters above U+FFFF use two 16-bit 'surrogate' units; Java and Windows strings"],
  ["UTF-32", "Always 4 bytes", "Fixed width, wastes space"])
+ h("Parity bits and Hamming code")
+ ul("A <b>parity bit</b> is one extra bit that makes the total number of 1s <b>even</b> (even parity) or <b>odd</b> (odd parity).",
     "It detects any <b>odd number</b> of flipped bits but misses an even number. It cannot say which bit is wrong.",
     "Parity generators and checkers are built from XOR gates (see [[co-gates]]).")
+ example("Data 1011001 has four 1s. Even parity bit = <b>0</b> (1011001<b>0</b>); odd parity bit = <b>1</b> (1011001<b>1</b>).", "Worked example: parity")
+ p("<b>Hamming code</b> adds several parity bits so that a single wrong bit can be <b>found and corrected</b>. With m data bits, the number of check bits p is the smallest p with <b>2<sup>p</sup> ≥ m + p + 1</b>. Check bits sit at positions 1, 2, 4, 8 … (powers of 2).")
+ table(["Data bits m", "4", "7", "8", "11", "16", "32", "64"],
  ["Check bits p", "3", "4", "4", "4", "5", "6", "7"])
+ example("Data 1011 into a (7,4) Hamming code, even parity. Positions 1–7 = p1 p2 d3 p4 d5 d6 d7 with d3 = 1, d5 = 0, d6 = 1, d7 = 1.<br>"
          "p1 checks positions 1, 3, 5, 7: p1 = 1 ⊕ 0 ⊕ 1 = 0. p2 checks 2, 3, 6, 7: p2 = 1 ⊕ 1 ⊕ 1 = 1. p4 checks 4, 5, 6, 7: p4 = 0 ⊕ 1 ⊕ 1 = 0.<br>"
          "Code word = <b>0110011</b>. Suppose bit 5 flips: 0110<b>1</b>11. Re-check each group on the received word: c1 = bits 1, 3, 5, 7 = 0 ⊕ 1 ⊕ 1 ⊕ 1 = 1; c2 = bits 2, 3, 6, 7 = 1 ⊕ 1 ⊕ 1 ⊕ 1 = 0; c4 = bits 4, 5, 6, 7 = 0 ⊕ 1 ⊕ 1 ⊕ 1 = 1. Syndrome c4 c2 c1 = <b>101 = 5</b> → bit 5 is wrong; flip it back.", "Worked example: Hamming code")
+ p("Other error-detecting codes: <b>2-out-of-5</b> (every code word has exactly two 1s) and biquinary; minimum Hamming distance 3 corrects 1 error, distance 4 corrects 1 and detects 2 (SECDED, used in ECC memory).")
+ trap("BCD of a number ≠ binary of the number. Gray code is <b>not weighted</b> and has no arithmetic use. ASCII is a <b>7-bit</b> code (128 characters), not 8-bit. "
       "In BCD addition you add 6 when the sum exceeds 9 <b>or</b> a carry comes out (9 + 9 = 10010 looks 'valid' in the low 4 bits but still needs +6). Excess-3 = BCD + 3, not binary + 3 of the whole number.")
+ key("BCD (8421): 4 bits per digit, 6 invalid codes 1010–1111, add 6 to correct sums &gt; 9 or with a carry. Excess-3 = BCD + 0011: non-weighted, self-complementing. "
      "Self-complementing: excess-3, 2421, 5211, 84-2-1 (weights sum to 9). Gray: unit distance, cyclic, reflected; binary→Gray g<sub>i</sub> = b<sub>i+1</sub> ⊕ b<sub>i</sub>; Gray→binary b<sub>i</sub> = b<sub>i+1</sub> ⊕ g<sub>i</sub>; 1011 ↔ 1110. "
      "ASCII 7-bit: 'A' 65 (41h), 'a' 97 (61h), '0' 48 (30h), space 32; EBCDIC 8-bit (IBM); Unicode up to U+10FFFF; UTF-8 1–4 bytes, UTF-16 2/4, UTF-32 4. "
      "Parity detects odd errors; Hamming 2<sup>p</sup> ≥ m + p + 1 (4 data → 3 check, 8 → 4).", "Most likely to be asked")
)),

S("co-float", "Fixed-Point and Floating-Point Numbers (IEEE 754)", (
plain("Integers are not enough: we also need numbers like 3.14 or 6.02 × 10<sup>23</sup>. There are two ways to store them. "
      "<b>Fixed point</b> puts the binary point at one fixed place — simple, but the range is small. "
      "<b>Floating point</b> stores a number like scientific notation: a <b>sign</b>, a <b>significand</b> (also called mantissa) and an <b>exponent</b>, so the point can 'float'. "
      "The standard used by almost every computer is <b>IEEE 754</b> (1985; revised 2008 and 2019).",
      analogy="Scientists write the mass of the Earth as 5.97 × 10<sup>24</sup> kg instead of writing 24 zeros. A float does the same in binary: a few significant bits "
              "plus a power of 2 that says where the point goes. You get a huge range, but only a fixed number of significant digits.")
+ h("Fixed point")
+ ul("With n bits of which f are after the binary point, the smallest step (resolution) is <b>2<sup>−f</sup></b>.",
     "Fast and simple (it is integer arithmetic underneath), used in DSPs, microcontrollers and money calculations. The weakness is range: very large and very small numbers cannot both be held.")
+ example("8-bit unsigned format with 4 integer and 4 fraction bits: <code>0101.1010</code> = 5 + 0.5 + 0.125 = <b>5.625</b>. "
          "Range = 0 to 1111.1111 = <b>15.9375</b>; step = 2<sup>−4</sup> = <b>0.0625</b>.", "Worked example: fixed point")
+ h("Floating point: the idea")
+ ul("Value = (−1)<sup>S</sup> × significand × 2<sup>exponent</sup>.",
     "<b>Normalised</b> form: shift the point until exactly one non-zero digit is before it. In binary that digit is always <b>1</b>, so IEEE 754 does not store it: this is the <b>hidden (implicit) bit</b>. 23 stored bits give 24 bits of precision.",
     "The exponent is stored with a <b>bias</b> added (excess code), so the stored field is never negative and two floats can be compared like integers. Bias = 2<sup>k−1</sup> − 1 for a k-bit exponent: 127 for single, 1023 for double.")
+ IEEE_SVG
+ table(["Format", "Total bits", "Sign", "Exponent", "Fraction (stored)", "Bias", "Normal exponent range", "About … decimal digits"],
  ["Half (binary16)", "16", "1", "5", "10", "15", "−14 to +15", "3.3"],
  ["<b>Single</b> (binary32, float)", "<b>32</b>", "1", "<b>8</b>", "<b>23</b>", "<b>127</b>", "−126 to +127", "7.2"],
  ["<b>Double</b> (binary64, double)", "<b>64</b>", "1", "<b>11</b>", "<b>52</b>", "<b>1023</b>", "−1022 to +1023", "15.9"],
  ["Quadruple (binary128)", "128", "1", "15", "112", "16383", "−16382 to +16383", "34"])
+ p("<b>Normal number</b> (single): value = (−1)<sup>S</sup> × <b>1.F</b> × 2<sup>(E − 127)</sup>, where the stored exponent E is 1 to 254. E = 0 and E = 255 are kept for special values.")
+ h("Decimal → IEEE 754 single: six steps")
+ ol("Sign bit: 0 for positive, 1 for negative.",
     "Write the size of the number in binary (whole part and fraction, see [[co-numsys]]).",
     "Normalise: move the point to just after the first 1 → 1.xxxx × 2<sup>e</sup>.",
     "Stored exponent E = e + 127, written in 8 bits.",
     "Fraction = the bits after the point, padded with 0s to 23 bits (the leading 1 is dropped).",
     "Write S | E | F and group into 4-bit nibbles for hex.")
+ example("<b>−12.375</b>: S = 1. 12 = 1100, 0.375 = 0.011 → 1100.011 = 1.100011 × 2<sup>3</sup>. E = 3 + 127 = 130 = 10000010. F = 10001100000000000000000.<br>"
          "Bits: <code>1 10000010 10001100000000000000000</code> → <code>1100 0001 0100 0110 0000 …</code> = <b>C1460000</b>.", "Numerical 1")
+ example("<b>0.15625</b> = 5/32 = 0.00101<sub>2</sub> = 1.01 × 2<sup>−3</sup>. S = 0, E = −3 + 127 = 124 = 01111100, F = 0100…0.<br>"
          "<code>0 01111100 01000000000000000000000</code> = <b>3E200000</b>.", "Numerical 2")
+ example("<b>85.125</b> = 1010101.001 = 1.010101001 × 2<sup>6</sup>. E = 133 = 10000101. F = 010101001 then zeros.<br>"
          "<code>0 10000101 01010100100000000000000</code> = <b>42AA4000</b>.", "Numerical 3")
+ example("<b>−0.75</b> = −0.11<sub>2</sub> = −1.1 × 2<sup>−1</sup>. E = 126 = 01111110 → <b>BF400000</b>. "
          "<b>1.0</b> = 1.0 × 2<sup>0</sup>, E = 127 → <b>3F800000</b>. <b>2.0</b> → E = 128 → <b>40000000</b>. <b>0.5</b> → <b>3F000000</b>. <b>100</b> = 1.5625 × 2<sup>6</sup> → <b>42C80000</b>.", "Numerical 4: quick ones to remember")
+ example("<b>0.1</b> = 1.1001 1001 1001 … × 2<sup>−4</sup>. E = 123 = 01111011. The fraction 1001 1001 … never ends, so it is cut at 23 bits and <b>rounded</b>: "
          "<code>10011001100110011001101</code> (the last bit rounds up). Result <b>3DCCCCCD</b>, which is about 0.100000001 — not exactly 0.1. "
          "This is why 0.1 + 0.2 gives 0.30000000000000004 in most programming languages.", "Numerical 5: a number that cannot be exact")
+ example("<b>−12.375</b> in double: e = 3, E = 3 + 1023 = 1026 = 100 0000 0010 (11 bits). Fraction 100011 then 46 zeros. "
          "Bits: 1 10000000010 1000110… → <b>C028C00000000000</b>. (1.0 in double = 3FF0000000000000.)", "Numerical 6: double precision")
+ h("IEEE 754 single → decimal")
+ ol("Write the 8 hex digits as 32 bits.", "Split into S (1), E (8), F (23).", "e = E − 127; significand = 1.F.", "Value = (−1)<sup>S</sup> × 1.F × 2<sup>e</sup>.")
+ example("<b>41C80000</b> = <code>0 10000011 1001000…</code>. E = 131 → e = 4. Value = 1.1001<sub>2</sub> × 2<sup>4</sup> = 11001<sub>2</sub> = <b>25</b>.", "Numerical 7")
+ example("<b>C0B00000</b> = <code>1 10000001 0110000…</code>. E = 129 → e = 2. Value = −1.011<sub>2</sub> × 4 = −101.1<sub>2</sub> = <b>−5.5</b>.", "Numerical 8")
+ example("<b>C2ED4000</b> = <code>1 10000101 1101101010000…</code>. E = 133 → e = 6. Value = −1.110110101 × 2<sup>6</sup> = −1110110.101<sub>2</sub> = −(118 + 0.625) = <b>−118.625</b>.", "Numerical 9")
+ example("<b>BE200000</b> = <code>1 01111100 01000…</code>: E = 124 → e = −3 → −1.01 × 2<sup>−3</sup> = <b>−0.15625</b>. "
          "<b>3F400000</b> → 0.75. <b>42F00000</b> → 1.111 × 2<sup>6</sup> = <b>120</b>. "
          "<b>3F800001</b> → 1 + 2<sup>−23</sup> ≈ <b>1.00000012</b>, the next float after 1.", "Numerical 10: quick ones")
+ h("Special values")
+ table(["Exponent field E", "Fraction F", "Meaning", "Value (single)", "Hex example"],
  ["0", "0", "<b>Zero</b> (+0 or −0, decided by S)", "±0", "00000000, 80000000"],
  ["0", "≠ 0", "<b>Denormal</b> (subnormal) — no hidden 1", "(−1)<sup>S</sup> × <b>0.F</b> × 2<sup>−126</sup>", "00000001 (smallest)"],
  ["1 to 254", "anything", "<b>Normal</b> number", "(−1)<sup>S</sup> × 1.F × 2<sup>E−127</sup>", "3F800000 = 1.0"],
  ["255 (all 1s)", "0", "<b>Infinity</b> (±∞)", "±∞", "7F800000, FF800000"],
  ["255 (all 1s)", "≠ 0", "<b>NaN</b> (Not a Number)", "—", "7FC00000 (quiet NaN)"])
+ ul("1/0 = +∞, −1/0 = −∞, 0/0 = NaN, ∞ − ∞ = NaN, √(−1) = NaN. Any operation with NaN gives NaN, and <b>NaN ≠ NaN</b> (it is not equal even to itself). +0 and −0 compare as equal.",
     "<b>Denormals</b> fill the gap between 0 and the smallest normal number (<b>gradual underflow</b>). Example: 00400000 = 0.1<sub>2</sub> × 2<sup>−126</sup> = 2<sup>−127</sup> ≈ 5.88 × 10<sup>−39</sup>.",
     "Number of NaN bit patterns in single precision = 2 × (2<sup>23</sup> − 1) = <b>16,777,214</b> (either sign, any non-zero fraction).",
     "NaNs come in two kinds: <b>quiet</b> (first fraction bit 1, passes silently through calculations) and <b>signalling</b> (first fraction bit 0, raises an exception).")
+ h("Range and precision")
+ table(["Quantity", "Single", "Double"],
  ["Largest normal", "(2 − 2<sup>−23</sup>) × 2<sup>127</sup> ≈ <b>3.40 × 10<sup>38</sup></b> (7F7FFFFF)", "(2 − 2<sup>−52</sup>) × 2<sup>1023</sup> ≈ <b>1.80 × 10<sup>308</sup></b>"],
  ["Smallest positive normal", "2<sup>−126</sup> ≈ 1.18 × 10<sup>−38</sup> (00800000)", "2<sup>−1022</sup> ≈ 2.23 × 10<sup>−308</sup>"],
  ["Smallest positive denormal", "2<sup>−149</sup> ≈ 1.40 × 10<sup>−45</sup> (00000001)", "2<sup>−1074</sup> ≈ 4.94 × 10<sup>−324</sup>"],
  ["Precision (with hidden bit)", "24 bits ≈ 7 decimal digits", "53 bits ≈ 15–16 decimal digits"],
  ["Machine epsilon (gap after 1.0)", "2<sup>−23</sup> ≈ 1.19 × 10<sup>−7</sup>", "2<sup>−52</sup> ≈ 2.22 × 10<sup>−16</sup>"],
  ["Every integer exact up to", "2<sup>24</sup> = 16,777,216", "2<sup>53</sup> ≈ 9.0 × 10<sup>15</sup>"])
+ example("In single precision, 16,777,217 (= 2<sup>24</sup> + 1) needs 25 significant bits but only 24 are available, so it is stored as <b>16,777,216</b>. "
          "Floats are <b>dense near 0 and sparse for big numbers</b>: the gap between neighbours doubles every time the exponent goes up by 1.", "Worked example: precision runs out")
+ h("Rounding")
+ table(["IEEE rounding mode", "What it does", "2.5 → / −2.5 →"],
  ["<b>Round to nearest, ties to even</b> (default)", "Nearest value; on an exact tie, choose the one whose last bit is 0", "2 / −2"],
  ["Round toward zero (truncate, chop)", "Drop the extra bits", "2 / −2"],
  ["Round toward +∞ (ceiling)", "Always up", "3 / −2"],
  ["Round toward −∞ (floor)", "Always down", "2 / −3"])
+ ul("During an operation the hardware keeps three extra bits — <b>guard, round and sticky</b> — so that the final rounding is correct.",
     "Floating-point addition is <b>not associative</b>: (10<sup>20</sup> + (−10<sup>20</sup>)) + 1 = 1, but 10<sup>20</sup> + (−10<sup>20</sup> + 1) = 0 because the 1 is lost when added to −10<sup>20</sup>.",
     "The steps for adding and multiplying floats (align exponents, add significands, normalise, round) are in [[co-alualgo]].")
+ h("Textbook formats that are not IEEE")
+ p("Older textbooks (and many exam questions) use other layouts: the significand stored as a normalised <b>fraction 0.1xxx</b> with <b>no hidden bit</b>, or the exponent in 2's complement or excess-64. "
    "Always use the format the question gives. Morris Mano mostly uses the fraction form; Hamacher, Stallings and Patterson–Hennessy use IEEE 754.")
+ example("A 12-bit format: 1 sign bit, 4-bit exponent in excess-8, 7-bit normalised fraction 0.1xxxxxx (the first 1 <b>is</b> stored). "
          "+5.5 = 101.1 = 0.1011 × 2<sup>3</sup>. Exponent = 3 + 8 = 11 = 1011. Fraction = 1011000. Word = <b>0 1011 1011000</b>. "
          "Same number in IEEE <b>half precision</b> (1-5-10, bias 15): 5.5 = 1.011 × 2<sup>2</sup>, E = 17 = 10001 → 0 10001 0110000000 = 4580. (1.5 = 3E00, −2.75 = C180, largest half = 65504.)", "Worked example: a non-IEEE format")
+ trap("Single precision bias is <b>127</b> (not 128); double is <b>1023</b>. The usable exponent range is −126 to +127, because E = 0 and E = 255 are reserved. "
       "The hidden 1 is <b>not stored</b>: 23 stored bits but 24-bit precision. Exponent all 1s with fraction 0 is ∞, with fraction ≠ 0 is NaN. Denormals use 2<sup>−126</sup>, not 2<sup>−127</sup>. "
       "Don't forget to subtract the bias when decoding.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-number">PYQs — data representation</a>.')
+ key("IEEE 754 single = 1 + 8 + 23, bias 127; double = 1 + 11 + 52, bias 1023; half = 1 + 5 + 10, bias 15. Normal value = (−1)<sup>S</sup> × 1.F × 2<sup>E − bias</sup>; hidden bit gives 24/53-bit precision (≈7/16 digits). "
      "Must-know patterns: 1.0 = 3F800000, −12.375 = C1460000, 0.15625 = 3E200000, 41C80000 = 25, C0B00000 = −5.5. "
      "Special: E = 0, F = 0 → ±0; E = 0, F ≠ 0 → denormal 0.F × 2<sup>−126</sup>; E = 255, F = 0 → ±∞; E = 255, F ≠ 0 → NaN. "
      "Single range ≈ 1.18 × 10<sup>−38</sup> to 3.4 × 10<sup>38</sup>; default rounding = nearest, ties to even; float addition is not associative.", "Most likely to be asked")
)),
]
