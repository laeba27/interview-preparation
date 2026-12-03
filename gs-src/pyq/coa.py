"""PYQs: Computer Organisation and Digital Logic.

Sources: ISRO Scientist/Engineer 'SC' (CS) 2023 and 2025 papers with the official ISRO final keys (isro.gov.in);
UGC NET CS Paper II (June 2013, Sept 2013 re-test, Dec 2013); GATE CS / GATE IT papers (GATE Overflow compilation,
including questions repeated in ISRO and UGC NET papers); IBPS SO IT Mains memory-based papers (Adda247).
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 6 — Computer Organisation and Digital Logic"
NAV = "COA &amp; Digital Logic"

def rev(sid, label):
    return note(f'Revise: <a href="coa-competitive.html#{sid}">{label}</a> (COA &amp; Digital Logic notes)')


def kmap(cols, rows):
    """Small K-map table for an option: cols = header cells, rows = [(label, [cells])]."""
    head = "<tr><th></th>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    body = "".join("<tr><th>" + lab + "</th>" + "".join(f"<td>{v}</td>" for v in vals) + "</tr>" for lab, vals in rows)
    return ('<table style="border-collapse:collapse;font-size:.9em;margin-top:4px" border="1" cellpadding="3">'
            + head + body + "</table>")


SECTIONS = [
    # ------------------------------------------------------------------ 1
    S("p-coa-number", "Number Systems, Complements and Floating Point",
      plain("These PYQs test quick base conversion, 2's complement (range, sign, overflow, multiplication) and the "
            "IEEE 754 layout. The one idea: in 2's complement the top bit has weight −2<sup>n−1</sup>; in IEEE 754 "
            "single precision the value is (−1)<sup>S</sup> × 1.M × 2<sup>E−127</sup>.")
      + q("IBPS SO IT 2022 (memory-based)", "What is the binary equivalent of 726?",
          ["1011010110", "1101101010", "1110010110", "1010110110", "1110101010"], "(a) 1011010110",
          p("Break 726 into powers of 2: 726 = 512 + 128 + 64 + 16 + 4 + 2.")
          + p("Put a 1 at positions 9, 7, 6, 4, 2, 1 and 0 elsewhere: 10 1101 0110 → <b>1011010110</b>.")
          + p("Fast elimination: 726 is less than 768 (= 512 + 256), so the 10-bit answer must start with 10. Only (a) "
              "and (d) do, and (d) works out to 694. So (a).") + rev("co-numsys", "number systems, complements and IEEE 754"), level="b")
      + q("UGC NET CS Dec 2013", "Given that (292)<sub>10</sub> = (1204)<sub>x</sub> in some number system x. "
          "The base x of that number system is", ["2", "8", "10", "None of the above"], "(D) None of the above",
          p("Write the right side in base x: 1·x³ + 2·x² + 0·x + 4 = 292, so x³ + 2x² = 288.")
          + p("Try x = 6: 216 + 72 = 288. It works. So the base is 6.")
          + p("6 is not among (A)–(C), so the answer is <b>None of the above</b>. Note base 2 is impossible anyway "
              "because the digits 2 and 4 cannot appear in base 2.") + rev("co-numsys", "number systems, complements and IEEE 754"), level="i")
      + q("UGC NET CS June 2013", "Which one of the following is decimal value of a signed binary number 1101010, "
          "if it is in 2's complement form?", ["−42", "−22", "−21", "−106"], "(B) −22",
          p("The number has 7 bits and the top bit is 1, so it is negative.")
          + p("Method 1 (weights): −64 + 32 + 8 + 2 = −22.")
          + p("Method 2 (take 2's complement): invert 1101010 → 0010101, add 1 → 0010110 = 22. So the value is −22.")
          + p("Trap: −106 is the plain unsigned value 106 with a minus sign; −42 comes from reading it as 8 bits.")
          + rev("co-numsys", "number systems, complements and IEEE 754"), level="b")
      + q("ISRO 2025", "If x and y are two decimal numbers such as (0.11101)<sub>2</sub> = (0.90xy5)<sub>10</sub>, "
          "what are the values of x and y?", ["x = 2, y = 6", "x = 6, y = 2", "x = 9, y = 8", "none of the above"],
          "(b) x = 6, y = 2",
          p("Each bit after the point has weight 1/2, 1/4, 1/8, 1/16, 1/32.")
          + p("0.11101 = 0.5 + 0.25 + 0.125 + 0 + 0.03125 = 0.90625.")
          + p("Match 0.90625 with 0.90xy5: x = 6 and y = 2.") + rev("co-numsys", "number systems, complements and IEEE 754"), level="b")
      + q("ISRO 2025", "Let A = (11111010)<sub>2</sub> and B = (00001010)<sub>2</sub> represent numbers in "
          "2's complement and stored as 1 byte. The product of A and B in 2's complement is",
          ["(1001 1100)<sub>2</sub>", "(1010 0101)<sub>2</sub>", "(1100 0100)<sub>2</sub>", "(1101 0101)<sub>2</sub>"],
          "(c) (1100 0100)<sub>2</sub>",
          p("Decode A: top bit 1, so negative. Invert 11111010 → 00000101, add 1 → 00000110 = 6. So A = −6.")
          + p("B = 00001010 = +10.")
          + p("A × B = −60. It fits in one byte (range −128 to 127).")
          + p("Write −60 in 2's complement: 60 = 0011 1100 → invert 1100 0011 → add 1 → <b>1100 0100</b>.")
          + rev("co-numsys", "number systems, complements and IEEE 754"), level="i")
      + q("GATE CS 2005 / ISRO 2009 / ISRO 2015",
          "The range of integers that can be represented by an n bit 2's complement number system is:",
          ["−2<sup>n−1</sup> to (2<sup>n−1</sup> − 1)", "−(2<sup>n−1</sup> − 1) to (2<sup>n−1</sup> − 1)",
           "−2<sup>n−1</sup> to 2<sup>n−1</sup>", "−(2<sup>n−1</sup> + 1) to (2<sup>n−1</sup> − 1)"],
          "(A) −2<sup>n−1</sup> to (2<sup>n−1</sup> − 1)",
          p("n bits give 2<sup>n</sup> patterns. In 2's complement there is only one zero, so one extra pattern goes "
            "to the negative side.")
          + p("Example n = 8: −128 to +127, that is −2<sup>7</sup> to 2<sup>7</sup> − 1.")
          + p("Trap: (B) is the range of 1's complement and sign-magnitude, which have two zeros (+0 and −0).")
          + rev("co-numsys", "number systems, complements and IEEE 754"), level="b")
      + q("GATE CS 2014 (Set 2)", "The value of a float type variable is represented using the single-precision 32-bit "
          "floating point format of IEEE-754 standard that uses 1 bit for sign, 8 bits for biased exponent and 23 bits "
          "for the mantissa. A float type variable X is assigned the decimal value of −14.25. The representation of X in "
          "hexadecimal notation is", ["C1640000H", "416C0000H", "41640000H", "C16C0000H"], "(A) C1640000H",
          p("Step 1, sign: the number is negative, so S = 1.")
          + p("Step 2, binary: 14 = 1110 and 0.25 = 0.01, so 14.25 = 1110.01.")
          + p("Step 3, normalise: 1110.01 = 1.11001 × 2<sup>3</sup>. Mantissa bits = 11001 followed by zeros.")
          + p("Step 4, biased exponent: 3 + 127 = 130 = 1000 0010.")
          + p("Step 5, join: 1 | 10000010 | 11001000… → 1100 0001 0110 0100 0000… = <b>C1640000</b>.")
          + p("Trap: (C) 41640000 is +14.25 (sign bit 0).") + rev("co-numsys", "number systems, complements and IEEE 754"), level="i")
      + q("GATE CS 2014 (Set 1)", "The base (or radix) of the number system such that the following equation holds is "
          "____. &nbsp; (312) / (20) = (13.1)", None, "5",
          p("Let the base be r. Then 312 = 3r² + r + 2, 20 = 2r and 13.1 = r + 3 + 1/r.")
          + p("Multiply out: (r + 3 + 1/r) × 2r = 2r² + 6r + 2.")
          + p("Set equal to 3r² + r + 2: r² − 5r = 0, so r = 5 (r = 0 is not a base).")
          + p("Check in base 5: 312 = 82, 20 = 10, 13.1 = 8.2 and 82 / 10 = 8.2. Correct.") + rev("co-numsys", "number systems, complements and IEEE 754"), level="i")
      + key("Pattern: binary/hex conversion and 2's complement (range, decoding a negative number, overflow) come "
            "every year; IEEE 754 questions only ask you to build or read the 1 + 8 + 23 bit pattern with bias 127.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-coa-logic", "Boolean Algebra, Logic Gates and K-Maps",
      plain("These PYQs test gate truth tables, universal gates (NAND, NOR), counting Boolean functions and reading a "
            "K-map. The one idea: NAND and NOR alone can build every circuit; XOR/XNOR are the 'equal / not equal' gates.")
      + q("UGC NET CS June 2013", "How many different Boolean functions of degree 4 are there?",
          ["2<sup>4</sup>", "2<sup>8</sup>", "2<sup>12</sup>", "2<sup>16</sup>"], "(D) 2<sup>16</sup>",
          p("A function of 4 variables has a truth table with 2<sup>4</sup> = 16 rows.")
          + p("Each row can be 0 or 1 on its own, so the number of different functions is 2<sup>16</sup> = 65,536.")
          + p("General rule: n variables give 2<sup>2<sup>n</sup></sup> functions. Trap: 2<sup>4</sup> is only the number of rows.")
          + rev("co-kmap", "Boolean algebra, gates and K-maps"), level="b")
      + q("UGC NET CS June 2013", "A Boolean operator s is defined as follows: 1 s 1 = 1, 1 s 0 = 0, 0 s 1 = 0 and "
          "0 s 0 = 1. What will be the truth value of the expression (x s y) s z = x s (y s z)?",
          ["Always false", "Always true", "Sometimes true", "True when x, y, z are all true"], "(B) Always true",
          p("The table gives 1 when both inputs are equal. That is XNOR (equivalence).")
          + p("XNOR is associative: (x ⊙ y) ⊙ z and x ⊙ (y ⊙ z) both equal 1 exactly when the number of 0s among x, y, z "
              "is even. So the two sides are equal for all 8 input rows.")
          + p("So the equation is always true.") + rev("co-kmap", "Boolean algebra, gates and K-maps"), level="i")
      + q("ISRO 2023", "A logic circuit that provides a LOW output when both inputs are HIGH or both inputs are LOW is",
          ["AND", "NAND", "XNOR", "XOR"], "(d) XOR",
          p("Output is 0 when inputs are equal (00 or 11) and 1 when they differ.")
          + p("That is exactly XOR. XNOR is the opposite: HIGH when the inputs are equal.") + rev("co-kmap", "Boolean algebra, gates and K-maps"), level="b")
      + q("ISRO 2023", "The resulting logic circuit obtained when both inputs of NOR and NAND gates are connected "
          "together is:", ["AND", "XOR", "OR", "NOT"], "(d) NOT",
          p("Tie both inputs to A. NAND gives (A·A)′ = A′. NOR gives (A + A)′ = A′.")
          + p("Both become an inverter. This is the first step in showing NAND and NOR are universal gates.") + rev("co-kmap", "Boolean algebra, gates and K-maps"),
          level="b")
      + q("ISRO 2025", "The given Boolean expression is: X′Y′Z′ + X′YZ′. Which of the following represents the "
          "Karnaugh map for the above expression?",
          [kmap(["Z′", "Z"], [("X′Y′", [1, 0]), ("X′Y", [1, 0]), ("XY", [0, 0]), ("XY′", [0, 0])]),
           kmap(["Z", "Z′"], [("X′Y′", [1, 0]), ("X′Y", [1, 0]), ("XY", [0, 0]), ("XY′", [0, 0])]),
           kmap(["Y′Z′", "Y′Z", "YZ", "YZ′"], [("X′", [0, 0, 1, 0]), ("X", [1, 0, 0, 0])]),
           kmap(["Y′Z′", "Y′Z", "YZ", "YZ′"], [("X′", [0, 1, 1, 0]), ("X", [0, 0, 0, 0])])],
          "(a)",
          p("The two terms are minterms m0 (X′Y′Z′) and m2 (X′YZ′). Both have X = 0 and Z = 0.")
          + p("In map (a) the 1s sit in the Z′ column, rows X′Y′ and X′Y. That is m0 and m2. Correct.")
          + p("Map (b) has the same pattern but the column is labelled Z, so it shows X′Y′Z + X′YZ. Map (c) puts 1s "
              "at X′YZ and XY′Z′; map (d) at X′Y′Z and X′YZ. Both wrong.")
          + p("Bonus: the two cells are adjacent, so the expression simplifies to X′Z′.") + rev("co-kmap", "Boolean algebra, gates and K-maps"), level="b")
      + q("GATE IT 2004", "What is the minimum number of NAND gates required to implement a 2-input EXCLUSIVE-OR "
          "function without using any other logic gate?", ["2", "4", "5", "6"], "(B) 4",
          p("Standard 4-NAND XOR: G1 = (AB)′. G2 = (A·G1)′. G3 = (B·G1)′. Output = (G2·G3)′.")
          + p("Check: G2 = A′ + B, G3 = A + B′. (G2·G3)′ = G2′ + G3′ = AB′ + A′B = A ⊕ B.")
          + p("Trap: 5 is the count if you build A′ and B′ separately first; sharing G1 saves a gate. "
              "With NOR gates alone, XOR needs 5.") + rev("co-kmap", "Boolean algebra, gates and K-maps"), level="i")
      + key("Pattern: name the gate from its truth table, use NAND/NOR as universal gates (tie inputs → NOT; XOR = 4 NAND), "
            "count functions as 2<sup>2<sup>n</sup></sup>, and place minterms on a Gray-code K-map.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-coa-comb", "Combinational Circuits: Adders, MUX, Decoders",
      plain("Combinational circuits have no memory: the output depends only on the present inputs. These PYQs test "
            "half/full adder definitions, select lines of a MUX/DEMUX and building big decoders from small ones.")
      + q("UGC NET CS Dec 2013", "Which of the following statements are true?<br>"
          "I. A circuit that adds two bits, producing a sum bit and a carry bit is called half adder.<br>"
          "II. A circuit that adds two bits, producing a sum bit and a carry bit is called full adder.<br>"
          "III. A circuit that adds two bits and a carry bit producing a sum bit and a carry bit is called full adder.<br>"
          "IV. A device that accepts the value of a Boolean variable as input and produces its complement is called an inverter.",
          ["I &amp; II", "II &amp; III", "I, II, III", "I, III &amp; IV"], "(D) I, III &amp; IV",
          p("Half adder: 2 inputs (A, B) → Sum and Carry. So I is true and II is false.")
          + p("Full adder: 3 inputs (A, B, carry-in) → Sum and Carry. So III is true.")
          + p("An inverter (NOT gate) outputs the complement. IV is true.") + rev("co-mux", "combinational circuits"), level="b")
      + q("ISRO 2023", "A full adder circuit requires",
          ["two inputs and two outputs", "two inputs and three outputs", "three inputs and two outputs",
           "three inputs and one output"], "(c) three inputs and two outputs",
          p("Inputs: A, B and carry-in. Outputs: Sum = A ⊕ B ⊕ C<sub>in</sub> and Carry = AB + C<sub>in</sub>(A ⊕ B).")
          + p("Two inputs and two outputs is the half adder.") + rev("co-mux", "combinational circuits"), level="b")
      + q("ISRO 2023", "Which of the following definitions is true<br>(i) A digital multiplexer takes one input from many "
          "inputs and outputs the selected one<br>(ii) Four select lines are required for 1-16 demultiplexer<br>"
          "(iii) Eight OR gates are required to implement an octal to binary encoder",
          ["(i) and (ii)", "(ii) and (iii)", "(i) alone", "none of the above"], "(a) (i) and (ii)",
          p("(i) True. A MUX picks one of many inputs, chosen by the select lines, and sends it to one output.")
          + p("(ii) True. A 1-to-16 DEMUX needs log<sub>2</sub>16 = 4 select lines.")
          + p("(iii) False. An octal-to-binary (8-to-3) encoder has 3 outputs, so it needs only <b>3</b> OR gates, one per output bit.")
          + rev("co-mux", "combinational circuits"), level="b")
      + q("GATE CS 2007 / ISRO 2011", "How many 3-to-8 line decoders with an enable input are needed to construct a "
          "6-to-64 line decoder without using any other logic gates?", ["7", "8", "9", "10"], "(C) 9",
          p("64 outputs ÷ 8 outputs per decoder = 8 decoders for the output stage. They use the 3 low address bits.")
          + p("Only one of these 8 must be on at a time. The 3 high address bits choose it, so one more 3-to-8 decoder "
              "drives the 8 enable inputs.")
          + p("Total = 8 + 1 = 9.") + rev("co-mux", "combinational circuits"), level="i")
      + q("ISRO 2025", "How many 3 to 8 line decoders are required for a 1 of 32 decoder?", ["1", "2", "4", "8"],
          "Excluded for evaluation (provisional key was (c) 4)",
          p("Output stage: 32 ÷ 8 = 4 decoders, using the 3 low address bits.")
          + p("But 32 outputs need 5 address bits. The 2 high bits must enable exactly one of the 4 decoders, which needs "
              "a 2-to-4 decoder (or a fifth 3-to-8 decoder used as one). So 4 alone is not enough without extra logic.")
          + p("ISRO's provisional key said (c) 4, but the final key (after objections) <b>excluded the question</b>. "
              "In an exam, mark 4 only if the options leave no other choice; the strict answer with decoders only is 5.")
          + rev("co-mux", "combinational circuits"), level="i")
      + key("Pattern: half adder = 2 in / 2 out, full adder = 3 in / 2 out; a 2<sup>n</sup>-input MUX or DEMUX has n select "
            "lines; decoder trees = (outputs ÷ 8) + decoders for the enable stage.", "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-coa-seq", "Sequential Circuits: Latches, Flip-Flops, Counters",
      plain("Sequential circuits have memory, so the output depends on the past too. These PYQs test latch states, "
            "level vs edge triggering, mod-N counters and shift-register (Johnson) sequences.")
      + q("GATE CS 2004 / ISRO 2007", "In an SR latch made by cross-coupling two NAND gates, if both S and R inputs "
          "are set to 0, then it will result in", ["Q = 0, Q′ = 1", "Q = 1, Q′ = 0", "Q = 1, Q′ = 1",
                                                   "Indeterminate states"], "(C) Q = 1, Q′ = 1",
          p("A NAND gate outputs 1 whenever any input is 0.")
          + p("With S = 0 and R = 0, each NAND has a 0 input, so both outputs are forced to 1: Q = 1 and Q′ = 1.")
          + p("This is the 'forbidden' input of a NAND latch because Q and Q′ are no longer complements.")
          + trap("'Indeterminate' describes what happens <i>after</i> S and R both go back to 1 together (the latch "
                 "may settle either way). While S = R = 0, the outputs are definitely 1 and 1.") + rev("co-counters", "flip-flops and counters"), level="i")
      + q("ISRO 2025", "Which of the following options is not true for a gated D-type flip-flop?",
          ["when clock is high, allows the input data (D) to pass through to the output (Q)",
           "stores a single bit of data",
           "uses a clock signal to control when the input data (D) is transferred to the output (Q)",
           "when clock is low, allows the input data (D) to pass through to the output (Q)"],
          "(a) or (d) — final ISRO key accepts both",
          p("A gated D latch (positive level) is transparent while the clock is HIGH: Q follows D. "
            "While the clock is LOW it holds the old value. So (d) is false.")
          + p("(b) and (c) are true for any D flip-flop.")
          + p("Why (a) is also accepted: the question says 'flip-flop'. A true edge-triggered D flip-flop copies D "
              "only at the clock edge, not during the whole HIGH level, so (a) is not true for it either. ISRO's final "
              "key therefore gives marks for (a) or (d).") + rev("co-counters", "flip-flops and counters"), level="i")
      + q("ISRO 2025", "A MOD-16 ripple counter using J-K flip-flop has a current state 1001. How many clock pulses are "
          "required to get the state 0000?", ["8", "6", "7", "5"], "(c) 7",
          p("1001 = 9. A MOD-16 up counter goes 9 → 10 → … → 15 → 0.")
          + p("Pulses needed = 16 − 9 = 7.") + rev("co-counters", "flip-flops and counters"), level="b")
      + q("ISRO 2023", "The time delay obtained through an 8 bit serial register with 400 MHz clock is :",
          ["20 ns", "2.5 µs", "20 µs", "2.5 ns"], "(a) 20 ns",
          p("One clock period = 1 / 400 MHz = 2.5 ns.")
          + p("A bit needs 8 clock pulses to shift through 8 stages, so the delay = 8 × 2.5 ns = 20 ns.")
          + p("Trap: 2.5 ns is just one clock period.") + rev("co-counters", "flip-flops and counters"), level="b")
      + q("GATE CS 2015 (Set 1)", "Consider a 4-bit Johnson counter with an initial value of 0000. The counting sequence "
          "of this counter is", ["0, 1, 3, 7, 15, 14, 12, 8, 0", "0, 1, 3, 5, 7, 9, 11, 13, 15, 0",
                                 "0, 2, 4, 6, 8, 10, 12, 14, 0", "0, 8, 12, 14, 15, 7, 3, 1, 0"],
          "(D) 0, 8, 12, 14, 15, 7, 3, 1, 0",
          p("A Johnson (twisted-ring) counter feeds the <i>complement</i> of the last bit back into the first bit and "
            "shifts right.")
          + p("0000 → 1000 (8) → 1100 (12) → 1110 (14) → 1111 (15) → 0111 (7) → 0011 (3) → 0001 (1) → 0000.")
          + p("An n-bit Johnson counter has 2n states (here 8). Trap: (A) is the same idea shifting left.") + rev("co-counters", "flip-flops and counters"),
          level="i")
      + key("Pattern: NAND latch S = R = 0 → both outputs 1; latches are level-triggered, flip-flops edge-triggered; "
            "mod-N needs ⌈log<sub>2</sub>N⌉ flip-flops; ring counter has n states, Johnson 2n.", "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-coa-cpu", "Instructions, Addressing Modes, CPU and Control Unit",
      plain("These PYQs test what each addressing mode stores in the address field, instruction-format bit counting, "
            "CPU registers, micro-operations, microprogrammed control and RISC vs CISC. The one idea: an instruction "
            "word = opcode bits + operand bits, and each field needs ⌈log<sub>2</sub>(choices)⌉ bits.")
      + q("IBPS SO IT 2023 (memory-based)", "In indirect addressing mode, what does the address field of an instruction contain?",
          ["The effective address of the operand directly", "The operand value itself",
           "The address of a memory location that stores the effective address", "The address stored in the program counter",
           "The register number containing the operand"], "(c)",
          p("Indirect mode: the instruction holds address A. Memory[A] holds the effective address. The operand is at "
            "Memory[Memory[A]]. So two memory reads are needed to reach the operand.")
          + p("(a) is direct mode, (b) is immediate mode, (e) is register mode.") + rev("co-addressing", "instructions, addressing modes and control"), level="b")
      + q("GATE CS 1996 / ISRO 2016", "Relative mode of addressing is most relevant to writing:",
          ["Co-routines", "Position-independent code", "Shareable code", "Interrupt Handlers"],
          "(B) Position-independent code",
          p("In PC-relative mode, effective address = PC + offset. The offset stays correct wherever the program is loaded.")
          + p("So the code can be placed anywhere in memory without changing it. That is position-independent code.")
          + rev("co-addressing", "instructions, addressing modes and control"), level="b")
      + q("GATE CS 2014 (Set 1)", "A machine has a 32-bit architecture, with 1-word long instructions. It has 64 registers, "
          "each of which is 32 bits long. It needs to support 45 instructions, which have an immediate operand in addition "
          "to two register operands. Assuming that the immediate operand is an unsigned integer, the maximum value of the "
          "immediate operand is ____", None, "16383",
          p("Opcode: 45 instructions need ⌈log<sub>2</sub>45⌉ = 6 bits.")
          + p("Registers: 64 registers need 6 bits each; two operands = 12 bits.")
          + p("Immediate field = 32 − 6 − 12 = 14 bits.")
          + p("Largest unsigned 14-bit value = 2<sup>14</sup> − 1 = <b>16383</b>.") + rev("co-addressing", "instructions, addressing modes and control"), level="i")
      + q("IBPS SO IT 2022 (memory-based)", "Which CPU register stores the address of the next instruction before it is "
          "fetched from memory?", ["Instruction Register (IR)", "Memory Address Register (MAR)", "Program Counter (PC)",
                                   "Accumulator (AC)", "Stack Pointer (SP)"], "(c) Program Counter (PC)",
          p("The PC always points to the next instruction. In the fetch cycle its value is copied to the MAR, then the PC "
            "is incremented.")
          + p("Trap: MAR holds the address being accessed <i>right now</i> (for any memory access), not specifically the "
              "next instruction. IR holds the instruction already fetched.") + rev("co-addressing", "instructions, addressing modes and control"), level="b")
      + q("GATE CS 1996", "A micro program control unit is required to generate a total of 25 control signals. Assume "
          "that during any micro instruction, at most two control signals are active. Minimum number of bits required in "
          "the control word to generate the required control signals will be:", ["2", "2.5", "10", "12"], "(C) 10",
          p("Use vertical (encoded) microprogramming: since at most 2 signals are active together, keep 2 fields, each "
            "able to name any one of the 25 signals or 'none'.")
          + p("Each field needs ⌈log<sub>2</sub>26⌉ = 5 bits. Two fields = 10 bits.")
          + p("Compare: horizontal microprogramming (one bit per signal) would need 25 bits.") + rev("co-addressing", "instructions, addressing modes and control"), level="a")
      + q("IBPS SO IT 2022 (memory-based)", "Consider the following statements about CISC (Complex Instruction Set "
          "Computing):<br>1. CISC instructions are more complex and can execute multiple tasks in a single instruction.<br>"
          "2. CISC processors require fewer instructions to complete a task, resulting in simpler control units.<br>"
          "3. CISC architecture prioritizes hardware over software complexity.<br>"
          "Which of the following options correctly classifies the statements as true or false?",
          ["1: True, 2: True, 3: False", "1: True, 2: False, 3: True", "1: False, 2: True, 3: True",
           "1: False, 2: False, 3: True", "1: True, 2: False, 3: False"], "(b) 1: True, 2: False, 3: True",
          p("1 True: one CISC instruction (e.g. x86 with a memory operand) can load, compute and store.")
          + p("2 False: fewer instructions per program, yes, but the control unit becomes <i>more</i> complex (usually "
              "microprogrammed), not simpler.")
          + p("3 True: CISC moves complexity into hardware; RISC moves it into the compiler.") + rev("co-addressing", "instructions, addressing modes and control"), level="i")
      + q("GATE CS 2018", "Consider the following processor design characteristics:<br>"
          "I. Register-to-register arithmetic operations only<br>II. Fixed-length instruction format<br>"
          "III. Hardwired control unit<br>Which of the characteristics above are used in the design of a RISC processor?",
          ["I and II only", "II and III only", "I and III only", "I, II and III"], "(D) I, II and III",
          p("RISC is load/store: only LOAD and STORE touch memory, arithmetic works on registers (I).")
          + p("Fixed-length instructions make decoding and pipelining easy (II).")
          + p("Few, simple instructions can be decoded by fast hardwired control (III). Microprogrammed control is the "
              "CISC choice.") + rev("co-addressing", "instructions, addressing modes and control"), level="b")
      + key("Pattern: immediate = operand in instruction, direct = address, indirect = address of address, PC-relative = "
            "relocatable code; field width = ⌈log<sub>2</sub>(count)⌉; RISC = load/store + fixed length + hardwired; "
            "CISC = complex + microprogrammed.", "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-coa-pipe", "Pipelining: Hazards, Speedup and Cycle Counts",
      plain("These PYQs test the three hazard types and simple numericals. The formulas: k-stage pipeline, n "
            "instructions → (k + n − 1) cycles; cycle time = slowest stage; ideal speedup = k; with stalls, "
            "speedup = k ÷ (1 + stalls per instruction).")
      + q("ISRO 2023", "An instruction pipeline can be implemented by means of", ["LIFO buffer", "FIFO buffer", "Stack",
                                                                               "None of the above"], "(b) FIFO buffer",
          p("Instructions must leave the pipeline in the same order they enter: first in, first out.")
          + p("The instruction prefetch queue (for example in the 8086) is a FIFO buffer. LIFO and stack would reverse "
              "the order.") + rev("co-pipeline", "pipelining"), level="b")
      + q("GATE CS 2003 / ISRO Dec 2017", "For a pipelined CPU with a single ALU, consider the following situations<br>"
          "I. The j + 1st instruction uses the result of the jth instruction as an operand<br>"
          "II. The execution of a conditional jump instruction<br>"
          "III. The jth and j + 1st instructions require the ALU at the same time.<br>Which of the above can cause a hazard",
          ["I and II only", "II and III only", "III only", "All the three"], "(D) All the three",
          p("I is a <b>data hazard</b> (read after write).")
          + p("II is a <b>control hazard</b>: the next instruction is not known until the branch is decided.")
          + p("III is a <b>structural hazard</b>: two instructions need the one ALU in the same cycle.") + rev("co-pipeline", "pipelining"), level="b")
      + q("GATE CS 2007 / ISRO 2009", "Consider a pipelined processor with the following four stages:<br>"
          "IF: Instruction Fetch; ID: Instruction Decode and Operand Fetch; EX: Execute; WB: Write Back<br>"
          "The IF, ID and WB stages take one clock cycle each to complete the operation. The number of clock cycles for the "
          "EX stage depends on the instruction. The ADD and SUB instructions need 1 clock cycle and the MUL instruction "
          "needs 3 clock cycles in the EX stage. Operand forwarding is used in the pipelined processor. What is the number "
          "of clock cycles taken to complete the following sequence of instructions?"
          "<pre>ADD R2, R1, R0    R2 &lt;- R1 + R0\nMUL R4, R3, R2    R4 &lt;- R3 * R2\nSUB R6, R5, R4    R6 &lt;- R5 - R4</pre>",
          ["7", "8", "10", "14"], "(B) 8",
          table(["Instr", "1", "2", "3", "4", "5", "6", "7", "8"],
                ["ADD", "IF", "ID", "EX", "WB", "", "", "", ""],
                ["MUL", "", "IF", "ID", "EX", "EX", "EX", "WB", ""],
                ["SUB", "", "", "IF", "ID", "–", "–", "EX", "WB"])
          + p("ADD's result is forwarded at the end of cycle 3, so MUL can execute in cycle 4 (no stall).")
          + p("MUL's EX takes cycles 4–6. SUB needs R4, which is forwarded at the end of cycle 6, so SUB executes in "
              "cycle 7 and writes back in cycle 8.")
          + p("Total = 8 cycles. Trap: 7 ignores the wait for MUL; 10 ignores forwarding.") + rev("co-pipeline", "pipelining"), level="i")
      + q("GATE IT 2007 / ISRO 2011", "A processor takes 12 cycles to complete an instruction I. The corresponding "
          "pipelined processor uses 6 stages with the execution times of 3, 2, 5, 4, 6 and 2 cycles respectively. What is "
          "the asymptotic speedup assuming that a very large number of instructions are to be executed?",
          ["1.83", "2", "3", "6"], "(B) 2",
          p("In a pipeline the clock must suit the slowest stage: 6 cycles.")
          + p("For a very large number of instructions, one instruction completes every 6 cycles.")
          + p("Speedup = 12 ÷ 6 = 2. Trap: 6 is the ideal speedup only if all stages were equal.") + rev("co-pipeline", "pipelining"), level="i")
      + q("GATE CS 2014 (Set 1)", "Consider a 6-stage instruction pipeline, where all stages are perfectly balanced. "
          "Assume that there is no cycle-time overhead of pipelining. When an application is executing on this 6-stage "
          "pipeline, the speedup achieved with respect to non-pipelined execution if 25% of the instructions incur 2 "
          "pipeline stall cycles is ____", None, "4",
          p("Non-pipelined: each instruction takes 6 cycles (one per stage).")
          + p("Pipelined CPI = 1 + (0.25 × 2) = 1.5 cycles per instruction.")
          + p("Speedup = 6 ÷ 1.5 = <b>4</b>.") + rev("co-pipeline", "pipelining"), level="i")
      + key("Pattern: name the hazard (data / control / structural); cycle time = slowest stage; speedup = "
            "old time ÷ new time, using CPI = 1 + stall cycles per instruction.", "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-coa-mem", "Memory Hierarchy and Cache",
      plain("These PYQs test locality, average (effective) access time and splitting an address into tag / index / "
            "offset. The one idea: offset bits = log<sub>2</sub>(block size), index bits = log<sub>2</sub>(number of "
            "sets), tag = the rest.")
      + q("IBPS SO IT 2023 (memory-based)", "What happens during a cache hit in a computer system?",
          ["Data is transferred directly to the hard drive", "Data is fetched from main memory into the cache",
           "Requested data is retrieved directly from the cache memory", "Data is permanently stored in the cache",
           "The cache memory is cleared"], "(c)",
          p("A hit means the requested word is already in the cache, so it is read from the cache without going to main memory.")
          + p("(b) describes a miss: the block is brought from main memory into the cache.") + rev("co-cachemap", "cache and memory"), level="b")
      + q("GATE CS 2001 / ISRO 2008", "More than one word are put in one cache block to:",
          ["exploit the temporal locality of reference in a program",
           "exploit the spatial locality of reference in a program", "reduce the miss penalty", "none of the above"],
          "(B) exploit the spatial locality of reference",
          p("Spatial locality: if a word is used, nearby words are likely to be used soon (arrays, sequential code).")
          + p("Bringing a whole multi-word block on a miss means those neighbours are already in the cache.")
          + p("Temporal locality (the same word reused soon) is served by keeping data in the cache at all, not by block "
              "size. A bigger block actually <i>increases</i> the miss penalty.") + rev("co-cachemap", "cache and memory"), level="b")
      + q("GATE IT 2004 / ISRO 2016", "Consider a system with 2 level cache. Access times of Level 1 cache, Level 2 cache "
          "and main memory are 1 ns, 10 ns, and 500 ns respectively. The hit rates of Level 1 and Level 2 caches are 0.8 "
          "and 0.9, respectively. What is the average access time of the system ignoring the search time within the cache?",
          ["13.0", "12.8", "12.6", "12.4"], "(A) 13.0 (GATE key)",
          p("Use hierarchical access: on an L1 miss you have already spent 1 ns, then you go to L2, and so on.")
          + ul("Hit in L1: 0.8 × 1 = 0.8",
               "Miss L1, hit L2: 0.2 × 0.9 × (1 + 10) = 1.98",
               "Miss both: 0.2 × 0.1 × (1 + 10 + 500) = 10.22")
          + p("Total = 0.8 + 1.98 + 10.22 = <b>13.0 ns</b>.")
          + trap("If you assume the levels are searched in parallel (do not add the earlier access times) you get "
                 "0.8 + 0.18 × 10 + 0.02 × 500 = 12.6 ns, option (C). The GATE key uses the hierarchical model.") + rev("co-cachemap", "cache and memory"),
          level="i")
      + q("UGC NET CS Sep 2013", "The hit ratio of a Translation Look Aside Buffer (TLAB) is 80%. It takes 20 nanoseconds "
          "(ns) to search TLAB and 100 ns to access main memory. The effective memory access time is ______.",
          ["36 ns", "140 ns", "122 ns", "40 ns"], "(B) 140 ns",
          p("TLB hit (80%): search TLB 20 + read data 100 = 120 ns.")
          + p("TLB miss (20%): search TLB 20 + read page table 100 + read data 100 = 220 ns.")
          + p("EMAT = 0.8 × 120 + 0.2 × 220 = 96 + 44 = <b>140 ns</b>.") + rev("co-cachemap", "cache and memory"), level="i")
      + q("GATE CS 2012", "A computer has a 256-KByte, 4-way set associative, write back data cache with block size of "
          "32-Bytes. The processor sends 32-bit addresses to the cache controller. Each cache tag directory entry contains, "
          "in addition to address tag, 2 valid bits, 1 modified bit and 1 replacement bit. The number of bits in the tag "
          "field of an address is", ["11", "14", "16", "27"], "(C) 16",
          p("Offset: block = 32 B = 2<sup>5</sup>, so 5 bits.")
          + p("Lines = 256 KB ÷ 32 B = 8192. Sets = 8192 ÷ 4 = 2048 = 2<sup>11</sup>, so index = 11 bits.")
          + p("Tag = 32 − 11 − 5 = <b>16</b> bits.")
          + p("Trap: 14 comes from using the number of lines (13 bits) instead of the number of sets.") + rev("co-cachemap", "cache and memory"), level="i")
      + key("Pattern: block size → offset, number of sets → index, rest → tag; EAT = Σ (probability × time of that "
            "path); read the question to see whether a miss time already includes the cache lookup.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 8
    S("p-coa-io", "I/O: Interrupts, DMA and Programmed I/O",
      plain("These PYQs test when the CPU services an interrupt, vectored interrupts, synchronous vs asynchronous I/O "
            "and DMA transfer counts. The one idea: the CPU checks for interrupts only at the end of an instruction; "
            "DMA moves data without the CPU, one block (count register size) per bus grant.")
      + q("ISRO 2023 (also GATE CS 1995)", "In a vectored interrupt",
          ["The branch address is assigned to a fixed location in memory",
           "The interrupting source supplies the branch information to the processor",
           "The branch address is obtained from a register in the processor", "None of the above"],
          "(b)",
          p("In a vectored interrupt, the device sends a vector (an address or an index into the interrupt vector table) "
            "so the CPU jumps straight to that device's service routine.")
          + p("(a) describes a non-vectored interrupt: every interrupt goes to one fixed address and software then polls "
              "the devices.") + rev("co-io", "I/O, interrupts and DMA"), level="b")
      + q("GATE CS 2009 / UGC NET CS June 2012 (Paper III)", "A CPU generally handles an interrupt by executing an "
          "interrupt service routine:", ["As soon as an interrupt is raised.",
                                         "By checking the interrupt register at the end of fetch cycle.",
                                         "By checking the interrupt register after finishing the execution of the current instruction.",
                                         "By checking the interrupt register at fixed time intervals."], "(C)",
          p("The CPU does not stop in the middle of an instruction. At the end of each instruction cycle it checks the "
            "interrupt line/register. If an interrupt is pending, it saves the PC and jumps to the ISR.")
          + p("(A) is wrong because a half-finished instruction would leave the machine in an inconsistent state.") + rev("co-io", "I/O, interrupts and DMA"),
          level="b")
      + q("GATE CS 2008 / ISRO 2009", "Which of the following statements about synchronous and asynchronous I/O is NOT true?",
          ["An ISR is invoked on completion of I/O in synchronous I/O but not in asynchronous I/O",
           "In both synchronous and asynchronous I/O, an ISR (Interrupt Service Routine) is invoked after completion of the I/O",
           "A process making a synchronous I/O call waits until I/O is complete, but a process making an asynchronous I/O "
           "call does not wait for completion of the I/O",
           "In the case of synchronous I/O, the process waiting for the completion of I/O is woken up by the ISR that is "
           "invoked after the completion of I/O"], "(A)",
          p("The device raises an interrupt when it finishes, whatever kind of call started the I/O. So an ISR runs in "
            "both cases (B is true).")
          + p("The difference is only in the process: synchronous blocks and is woken by the ISR (C and D true); "
              "asynchronous carries on and is told later.")
          + p("So (A), which says there is no ISR for asynchronous I/O, is the false statement.") + rev("co-io", "I/O, interrupts and DMA"), level="i")
      + q("GATE CS 2016 (Set 1)", "The size of the data count register of a DMA controller is 16 bits. The processor "
          "needs to transfer a file of 29,154 kilobytes from disk to main memory. The memory is byte addressable. The "
          "minimum number of times the DMA controller needs to get the control of the system bus from the processor to "
          "transfer the file from the disk to main memory is ____", None, "456",
          p("A 16-bit count register can count up to 2<sup>16</sup> bytes = 64 KB per transfer (one bus grant).")
          + p("Number of grants = 29,154 KB ÷ 64 KB = 455.53.")
          + p("A part transfer still needs its own grant, so round up: <b>456</b>.") + rev("co-io", "I/O, interrupts and DMA"), level="i")
      + key("Pattern: interrupts are checked after the current instruction; vectored = device supplies the address; "
            "DMA grants = ⌈data size ÷ 2<sup>count bits</sup>⌉.", "What these PYQs test")),
]
