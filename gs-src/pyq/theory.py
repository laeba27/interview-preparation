"""PYQs: theory of computation, compiler design and discrete maths (ISRO, UGC NET, GATE CS)."""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 7 — Theory of Computation, Compilers and Discrete Maths"
NAV = "TOC, Compilers &amp; Maths"

R14 = note('Revise: <a href="govt-it-officer.html#s14">Compiler &amp; theory of computation notes</a>')

SECTIONS = [
  # ------------------------------------------------------------------ finite automata
  S("p-th-fa", "Regular Expressions and Finite Automata",
    plain("These questions ask for the number of states in the smallest DFA, which regular expression matches a description, "
          "and what subset construction does to the state count.",
          "Main idea: a DFA state stores only what it must remember about the input so far, such as a remainder or the part of a pattern matched so far. "
          "Count those things and you have the number of states.")
    + q("ISRO 2020", "Minimum number of states required in DFA accepting binary strings not ending in “101” is",
        ["3", "4", "5", "6"], "(b) 4",
        p("<b>Step 1 — build the DFA for strings that end in 101.</b> Each state records the longest end of the input that is also a "
          "start of 101: nothing, “1”, “10” or “101”. That gives 4 states, and only the “101” state is final.")
        + p("<b>Step 2 — complement it.</b> “Not ending in 101” is the complement. Swap final and non-final states. "
            "The number of states does not change, so the answer is 4.")
        + p("<b>Why not 3?</b> The 4 states are all different: from “nothing”, “1” or “10” you need different endings "
            "(101, 01, 1) to reach 101, and the “101” state is already there. A pattern of length k needs k + 1 states.")
        + R14, level="b")
    + q("ISRO 2014", "How many states are there in a minimum state deterministic finite automaton accepting the language "
        "L = {w | w ∈ {0,1}*, number of 0's is divisible by 2 and number of 1's is divisible by 5, respectively}?",
        ["7", "9", "10", "11"], "(c) 10",
        p("Track two counters together: (number of 0s mod 2, number of 1s mod 5). There are 2 × 5 = 10 pairs.")
        + p("Every pair can be reached, and no two pairs act the same: two states with different counters need different "
            "numbers of 0s or 1s added to reach (0, 0). So the smallest DFA has <b>10</b> states, and only (0, 0) is final.")
        + trap("7 = 2 + 5 is the trap. When both conditions must hold at once (AND), multiply the counts (product automaton). Do not add them.")
        + R14, level="i")
    + q("ISRO 2016", "Let L = {w ∈ (0+1)* | w has even number of 1's}, i.e. L is the set of all bit strings with even number of 1's. "
        "Which one of the regular expressions below represents L?",
        ["(0*10*1)*", "0*(10*10*)*", "0*(10*1*)*0*", "0*1(10*1)10*"], "(b) 0*(10*10*)*",
        p("<b>(b)</b> 0* allows any leading 0s. Each block 10*10* holds exactly two 1s, with any 0s between and after them. "
          "Repeating the block gives any even number of 1s, with 0s anywhere. Correct.")
        + p("<b>(a)</b> Every string ends in 1 (or is empty), so “0” and “110” are missing.")
        + p("<b>(c)</b> One block 10*1* with no extra 1s gives “1”, which has an odd number of 1s. Wrong.")
        + p("<b>(d)</b> Always has exactly four 1s, so “” and “11” are missing.")
        + p("Checked by listing every string up to length 8: only (b) matches L exactly.")
        + R14, level="i")
    + q("UGC NET CS Dec 2018", "Let r = a(a + b)*, s = aa*b and t = a*b be three regular expressions. Consider the following:<br>"
        "(i) L(s) ⊆ L(r) and L(s) ⊆ L(t)<br>(ii) L(r) ⊆ L(s) and L(s) ⊆ L(t)",
        ["Only (i) is correct", "Both (i) and (ii) are correct", "Only (ii) is correct", "Neither (i) nor (ii) is correct"],
        "(a) Only (i) is correct",
        p("Write each language in words. r = strings that start with a. s = a<sup>n</sup>b with n ≥ 1. t = a<sup>n</sup>b with n ≥ 0.")
        + p("(i) Every string in s starts with a, so it is in r. Every string in s is also some a's followed by one b, so it is in t. True.")
        + p("(ii) L(r) ⊆ L(s) is false: “a” is in r but not in s, because every string in s ends with b. So (ii) is false.")
        + R14, level="b")
    + q("GATE CS 2016 (Set 2)", "The number of states in the minimum sized DFA that accepts the language defined by the regular expression "
        "(0+1)*(0+1)(0+1)* is ______.", None, "2",
        p("Read the expression: anything, then <b>one</b> symbol, then anything. So the language is every binary string of length ≥ 1 (Σ<sup>+</sup>).")
        + p("DFA: a start state that is not final. On 0 or 1 it moves to a final state, which loops on 0 and 1.")
        + p("One state is not enough, because the empty string is rejected while “0” is accepted. Answer: <b>2</b>.")
        + R14, level="b")
    + q("GATE CS 2018", "Let N be an NFA with n states. Let k be the number of states of a minimal DFA which is equivalent to N. "
        "Which one of the following is necessarily true?",
        ["k ≥ 2<sup>n</sup>", "k ≥ n", "k ≤ n<sup>2</sup>", "k ≤ 2<sup>n</sup>"], "(d) k ≤ 2<sup>n</sup>",
        p("Subset construction makes one DFA state for each set of NFA states. An n-state NFA has 2<sup>n</sup> subsets, so the DFA "
          "never needs more than 2<sup>n</sup> states, and the minimal DFA has no more than that.")
        + p("The other options do not always hold. An NFA with many states can accept Σ*, whose DFA has 1 state, so k ≥ n and "
            "k ≥ 2<sup>n</sup> fail. Some languages, such as “the n-th symbol from the right is 1”, really need about 2<sup>n</sup> "
            "states, so k ≤ n<sup>2</sup> fails.")
        + R14, level="i")
    + key("Number of states = number of things to remember: pattern length + 1, product of the moduli when conditions are joined by AND, "
          "and at most 2<sup>n</sup> after NFA→DFA. Complementing a DFA keeps the state count.", "What these PYQs test")),

  # ------------------------------------------------------------------ CFG / PDA
  S("p-th-cfl", "Grammars, Context-Free Languages and PDA",
    plain("These questions ask which languages are context-free, what a grammar generates, and how grammars are classified (linear, CNF).",
          "Main idea: one stack can check matches that are <b>nested</b>, like a<sup>n</sup>b<sup>n</sup> or w w<sup>R</sup>. "
          "It cannot check matches that <b>cross</b>, like a<sup>m</sup>b<sup>n</sup>a<sup>m</sup>b<sup>n</sup>, "
          "or a three-way equality, like a<sup>n</sup>b<sup>n</sup>c<sup>n</sup>.")
    + q("ISRO 2017 (Dec)", "Consider the grammar with productions S → aSb | SS | ε. This grammar is",
        ["not context-free, not linear", "not context-free, linear", "context-free, not linear", "context-free, linear"],
        "(c) context-free, not linear",
        p("<b>Context-free:</b> every production has a single non-terminal on the left. So the grammar is context-free.")
        + p("<b>Linear:</b> a linear grammar has at most one non-terminal on the right of every production. "
            "S → SS has two, so the grammar is not linear.")
        + R14, level="b")
    + q("ISRO 2017 (Dec)", "Which of the following are context free?<br>A = {a<sup>n</sup>b<sup>n</sup>a<sup>m</sup>b<sup>m</sup> | m, n ≥ 0}<br>"
        "B = {a<sup>m</sup>b<sup>n</sup>a<sup>m</sup>b<sup>n</sup> | m, n ≥ 0}<br>C = {a<sup>m</sup>b<sup>n</sup> | m ≠ 2n, m, n ≥ 0}",
        ["A and B only", "A and C only", "B and C only", "C only"], "(b) A and C only",
        p("<b>A:</b> the two matches come one after the other. Push the a's and pop one for each b, so the stack is empty again. Then do the same for the second a's and b's. A PDA can do this, so A is context-free.")
        + p("<b>B:</b> the first block must match the third and the second must match the fourth. The matches cross. "
            "After the b's are pushed on top of the a's, the stack cannot reach the a's first. B is not context-free (pumping lemma).")
        + p("<b>C:</b> push the a's and pop two for every b, then accept if the counts do not balance. "
            "Another way to see it: C = {m &gt; 2n} ∪ {m &lt; 2n}, and each part is context-free. So C is context-free.")
        + R14, level="i")
    + q("ISRO 2018", "A CFG (Context Free Grammar) is said to be in Chomsky Normal Form (CNF), if all the productions are of the form "
        "A → BC or A → a. Let G be a CFG in CNF. To derive a string of terminals of length x, the number of productions to be used is",
        ["2x − 1", "2x", "2x + 1", "2<sup>x</sup>"], "(a) 2x − 1",
        p("Start with one symbol, S. Each A → BC step adds one non-terminal, so going from 1 to x non-terminals takes <b>x − 1</b> steps.")
        + p("Each A → a step turns one non-terminal into a terminal, which takes <b>x</b> steps.")
        + p("Total = (x − 1) + x = <b>2x − 1</b>. Example: x = 2 gives S → AB, A → a, B → b, which is 3 steps.")
        + R14, level="i")
    + q("UGC NET CS Dec 2018", "Consider the following languages:<br>L<sub>1</sub> = {a<sup>n+m</sup>b<sup>n</sup>a<sup>m</sup> | n, m ≥ 0}<br>"
        "L<sub>2</sub> = {a<sup>n+m</sup>b<sup>n+m</sup>a<sup>n+m</sup> | n, m ≥ 0}<br>Which one of the following is correct?",
        ["Only L<sub>1</sub> is Context Free Language", "Both L<sub>1</sub> and L<sub>2</sub> are not Context Free Language",
         "Only L<sub>2</sub> is Context Free Language", "Both L<sub>1</sub> and L<sub>2</sub> are Context Free Language"],
        "(a) Only L<sub>1</sub> is Context Free Language",
        p("<b>L<sub>1</sub>:</b> write a<sup>n+m</sup> as a<sup>m</sup>a<sup>n</sup>. The string becomes a<sup>m</sup> (a<sup>n</sup> b<sup>n</sup>) a<sup>m</sup>, "
          "which is nested matching. PDA: push every a, pop one for each b, then pop one for each a at the end, "
          "and accept when the stack is empty. So L<sub>1</sub> is context-free.")
        + p("<b>L<sub>2</sub>:</b> with k = n + m, it is a<sup>k</sup>b<sup>k</sup>a<sup>k</sup>. Three blocks must be equal, which is the classic "
            "language that is not context-free (pumping lemma). So only L<sub>1</sub> is context-free.")
        + R14, level="i")
    + q("GATE CS 2019", "Which one of the following languages over Σ = {a, b} is NOT context-free?",
        ["{a<sup>n</sup>b<sup>i</sup> | i ∈ {n, 3n, 5n}, n ≥ 0}", "{w a<sup>n</sup> w<sup>R</sup> b<sup>n</sup> | w ∈ {a, b}*, n ≥ 0}",
         "{w w<sup>R</sup> | w ∈ {a, b}*}", "{w a<sup>n</sup> b<sup>n</sup> w<sup>R</sup> | w ∈ {a, b}*, n ≥ 0}"],
        "(b) {w a<sup>n</sup> w<sup>R</sup> b<sup>n</sup>}",
        p("<b>(a)</b> It is the union of a<sup>n</sup>b<sup>n</sup>, a<sup>n</sup>b<sup>3n</sup> and a<sup>n</sup>b<sup>5n</sup>. Each one is context-free, and context-free languages are closed under union.")
        + p("<b>(c)</b> Even-length palindromes. Push w and pop it against w<sup>R</sup>. Context-free.")
        + p("<b>(d)</b> w ( a<sup>n</sup> b<sup>n</sup> ) w<sup>R</sup>: the a/b match sits inside the w/w<sup>R</sup> match, so it is nested. Context-free.")
        + p("<b>(b)</b> w … a<sup>n</sup> … w<sup>R</sup> … b<sup>n</sup>: the w/w<sup>R</sup> match and the a<sup>n</sup>/b<sup>n</sup> match "
            "overlap like crossed brackets. When the stack has to check w<sup>R</sup>, the a's are on top of w. "
            "So one stack cannot do it, and the language is not context-free.")
        + R14, level="a")
    + key("Matches that come one after another or one inside another are context-free. Crossed matches (abab type) and three equal blocks "
          "(a<sup>n</sup>b<sup>n</sup>c<sup>n</sup> type) are not. CNF always needs 2x − 1 steps for a string of length x.", "What these PYQs test")),

  # ------------------------------------------------------------------ TM / decidability
  S("p-th-tm", "Turing Machines and Decidability",
    plain("PSU and ISRO papers ask only the basics here: the Chomsky hierarchy (regular ⊂ CFL ⊂ CSL ⊂ recursive ⊂ RE), "
          "the rule “L and its complement both RE means L is recursive”, and which standard problems are undecidable.")
    + q("ISRO 2016", "If L and L' are recursively enumerable then L is",
        ["Regular", "Context free", "Context Sensitive", "Recursive"], "(d) Recursive",
        p("Take a TM M<sub>1</sub> for L and a TM M<sub>2</sub> for L'. On input w, run them step by step, taking turns. "
          "Every w is in L or in L', so one of the two machines must accept.")
        + p("If M<sub>1</sub> accepts, say yes. If M<sub>2</sub> accepts, say no. This procedure always halts, so L is <b>recursive</b> (decidable).")
        + p("Nothing more can be said. L could be any recursive language, so regular, context-free or context-sensitive are not guaranteed.")
        + R14, level="i")
    + q("ISRO 2017 (May)", "Given the following statements:<br>S1: Every context-sensitive language L is recursive<br>"
        "S2: There exists a recursive language that is not context-sensitive<br>Which statements are true?",
        ["Only S1 is correct", "Only S2 is correct", "Both S1 and S2 are not correct", "Both S1 and S2 are correct"],
        "(d) Both S1 and S2 are correct",
        p("<b>S1:</b> a CSL is accepted by a linear bounded automaton. It uses only the tape space of the input, so it has a finite number of "
          "configurations, and membership can always be decided. True.")
        + p("<b>S2:</b> the inclusion CSL ⊂ recursive is proper, because a diagonal argument builds a recursive language that is not context-sensitive. True.")
        + R14, level="i")
    + q("UGC NET CS Dec 2018", "Consider the following problems:<br>(i) Whether a finite automaton halts on all inputs?<br>"
        "(ii) Whether a given Context Free Language is Regular?<br>(iii) Whether a Turing Machine computes the product of two numbers?<br>"
        "Which one of the following is correct?",
        ["Only (ii) and (iii) are undecidable problems", "(i), (ii) and (iii) are undecidable problems",
         "Only (i) and (ii) are undecidable problems", "Only (i) and (iii) are undecidable problems"],
        "(a) Only (ii) and (iii) are undecidable problems",
        p("<b>(i)</b> A finite automaton reads one symbol per move and stops at the end of the input. It always halts, so the answer is always "
          "“yes”. Decidable.")
        + p("<b>(ii)</b> Whether a CFL is regular is a standard undecidable problem for CFGs, like ambiguity, equivalence and “is L = Σ*”.")
        + p("<b>(iii)</b> “Computes the product” is a non-trivial property of what a TM computes, so it is undecidable by <b>Rice's theorem</b>.")
        + R14, level="i")
    + key("L and L' both RE → L recursive. Every CSL is recursive. For FAs almost every question is decidable. For CFGs, membership, "
          "emptiness and finiteness are decidable, while ambiguity, equivalence and “is it regular” are not. "
          "For a property of what a TM computes, use Rice's theorem.", "What these PYQs test")),

  # ------------------------------------------------------------------ phases / lexical
  S("p-th-lex", "Compiler Phases and Lexical Analysis",
    plain("These questions ask you to count tokens in a C statement, to apply longest-match tokenising, and to say which phase does which job.",
          "Main idea: a string literal is <b>one</b> token, and the scanner always takes the <b>longest</b> prefix that matches a pattern.")
    + q("ISRO 2015", "The number of tokens in the following C statement is<br><code>printf(\"i=%d, &amp;i=%x\", i, &amp;i);</code>",
        ["13", "6", "10", "9"], "(c) 10",
        p("Split it: <code>printf</code> | <code>(</code> | <code>\"i=%d, &amp;i=%x\"</code> | <code>,</code> | <code>i</code> | <code>,</code> | "
          "<code>&amp;</code> | <code>i</code> | <code>)</code> | <code>;</code> = <b>10</b> tokens.")
        + trap("The comma and &amp; <i>inside</i> the quotes are part of the string literal. The whole literal is a single token, "
               "so do not count those symbols separately.")
        + R14, level="b")
    + q("GATE CS 2018", "A lexical analyzer uses the following patterns to recognize three tokens T<sub>1</sub>, T<sub>2</sub>, and T<sub>3</sub> over the alphabet {a, b, c}.<br>"
        "T<sub>1</sub>: a?(b|c)*a<br>T<sub>2</sub>: b?(a|c)*b<br>T<sub>3</sub>: c?(b|a)*c<br>"
        "Note that ‘x?’ means 0 or 1 occurrence of the symbol x. Note also that the analyzer outputs the token that matches the longest "
        "possible prefix. If the string bbaacabc is processed by the analyzer, which one of the following is the sequence of tokens it outputs?",
        ["T<sub>1</sub>T<sub>2</sub>T<sub>3</sub>", "T<sub>1</sub>T<sub>1</sub>T<sub>3</sub>", "T<sub>2</sub>T<sub>1</sub>T<sub>3</sub>", "T<sub>3</sub>T<sub>3</sub>"],
        "(d) T<sub>3</sub>T<sub>3</sub>",
        p("<b>Input bbaacabc.</b> Longest match for each pattern: T<sub>1</sub> gets “bba” (bb, then a), length 3. "
          "T<sub>2</sub> gets “bb”, length 2. T<sub>3</sub> gets “bbaac” (c? empty, then bbaa, then c), length 5. The longest is T<sub>3</sub>, which consumes bbaac.")
        + p("<b>Left: abc.</b> T<sub>1</sub> gets “a”, T<sub>2</sub> gets “ab”, and T<sub>3</sub> gets “abc” (ab, then c). The longest is T<sub>3</sub> again.")
        + p("Output: <b>T<sub>3</sub> T<sub>3</sub></b>. Checked with a small script using the same longest-match rule.")
        + R14, level="i")
    + q("GATE CS 2020", "Consider the following statements.<br>I. Symbol table is accessed only during lexical analysis and syntax analysis.<br>"
        "II. Compilers for programming languages that support recursion necessarily need heap storage for memory allocation in the run-time environment.<br>"
        "III. Errors violating the condition ‘any variable must be declared before its use’ are detected during syntax analysis.<br>"
        "Which of the above statements is/are TRUE?",
        ["I only", "I and III only", "II only", "None of I, II and III"], "(d) None of I, II and III",
        p("<b>I is false.</b> Every phase uses the symbol table. Semantic analysis reads types from it, and code generation reads addresses.")
        + p("<b>II is false.</b> Recursion needs a <b>stack</b> of activation records, one per call. It does not need a heap.")
        + p("<b>III is false.</b> “Declared before use” cannot be expressed in a context-free grammar. "
            "Semantic analysis checks it, using the symbol table.")
        + R14, level="i")
    + q("NTA UGC NET CS June 2019", "Which data structure is used by the compiler for managing variables and their attributes?",
        ["Binary tree", "Link list", "Symbol table", "Parse table"], "(c) Symbol table",
        p("The symbol table stores each identifier with its attributes: type, scope, size and memory location. All phases use it. "
          "It is often built as a hash table so that lookups are fast.")
        + p("A parse table is different. It drives an LL or LR parser and holds no information about variables.")
        + R14, level="b")
    + key("Count tokens one by one, with a whole string literal as 1 token. The scanner takes the longest match. "
          "Type checks and declare-before-use are semantic analysis. The symbol table is used by every phase. Recursion needs a stack.", "What these PYQs test")),

  # ------------------------------------------------------------------ parsing
  S("p-th-parse", "Parsing — FIRST/FOLLOW, LL(1) and LR",
    plain("These questions ask you to compute FOLLOW sets, remove left recursion, explain why an ambiguous grammar breaks LL(1) and LR(1), "
          "and know the power order of LR parsers and how they work.",
          "Main idea: top-down = leftmost derivation. Bottom-up (LR) = rightmost derivation in reverse. "
          "Power order: LR(0) &lt; SLR &lt; LALR &lt; CLR.")
    + q("ISRO 2013", "Which of the following productions eliminate left recursion in the productions given below:<br>S → Aa | b<br>A → Ac | Sd | ε",
        ["S → Aa | b, A → bdA', A' → A'c | A'ba | A | ε", "S → Aa | b, A → A' | bdA', A' → cA' | adA' | ε",
         "S → Aa | b, A → A'c | A'd, A' → bdA' | cA | ε", "S → Aa | b, A → cA' | adA' | bdA', A' → A | ε"],
        "(b) S → Aa | b, A → A' | bdA', A' → cA' | adA' | ε",
        p("<b>Step 1 — expose the hidden recursion.</b> A → Sd hides left recursion through S. Replace S with its right sides: "
          "A → Ac | Aad | bd | ε.")
        + p("<b>Step 2 — apply the rule.</b> For A → Aα | β, write A → βA' and A' → αA' | ε. "
            "Here α is c or ad, and β is bd or ε.")
        + p("Result: A → bdA' | A' and A' → cA' | adA' | ε, which is option (b).")
        + R14, level="i")
    + q("UGC NET CS Dec 2018", "Consider the following Grammar G:<br>S → A | B<br>A → a | c<br>B → b | c<br>"
        "where {S, A, B} is the set of non-terminals, {a, b, c} is the set of terminals. Which of the following statement(s) is/are correct?<br>"
        "S<sub>1</sub>: LR(1) can parse all strings that are generated using grammar G.<br>S<sub>2</sub>: LL(1) can parse all strings that are generated using grammar G.",
        ["Both S<sub>1</sub> and S<sub>2</sub>", "Only S<sub>2</sub>", "Neither S<sub>1</sub> nor S<sub>2</sub>", "Only S<sub>1</sub>"],
        "(c) Neither S<sub>1</sub> nor S<sub>2</sub>",
        p("The string <b>c</b> has two parse trees, S → A → c and S → B → c, so G is <b>ambiguous</b>.")
        + p("<b>LL(1):</b> c is in FIRST(A) and in FIRST(B), so the cell [S, c] gets two entries. That is a conflict.")
        + p("<b>LR(1):</b> after shifting c with lookahead $, the parser can reduce by A → c or by B → c. That is a reduce-reduce conflict.")
        + p("No ambiguous grammar is LL(1) or LR(1), so neither statement holds for G.")
        + R14, level="i")
    + q("GATE CS 2019", "Consider the following grammar:<br>S → Aa<br>A → BD<br>B → b | ε<br>D → d | ε<br>"
        "Let a, b, d, and $ be indexed as follows: a = 3, b = 2, d = 1, $ = 0. Compute the FOLLOW set of the non-terminal B and write the "
        "index values for the symbols in the FOLLOW set in the descending order. (For example, if the FOLLOW set is {a, b, d, $}, "
        "then the answer should be 3210.)", None, "31",
        p("<b>Step 1.</b> In A → BD, D comes after B, so FIRST(D) − {ε} = {d} goes into FOLLOW(B).")
        + p("<b>Step 2.</b> D can be ε, so whatever follows A also follows B. From S → Aa, FOLLOW(A) = {a}.")
        + p("FOLLOW(B) = {a, d}, with indices 3 and 1, so the answer is <b>31</b>.")
        + trap("$ is not included. A is always followed by a, so B can never be at the end of the input. Checked with a small FIRST/FOLLOW script.")
        + R14, level="i")
    + q("GATE CS 2015 (Set 3)", "Among simple LR (SLR), canonical LR, and look-ahead LR (LALR), which of the following pairs identify the method "
        "that is very easy to implement and the method that is the most powerful, in that order?",
        ["SLR, LALR", "Canonical LR, LALR", "SLR, canonical LR", "LALR, canonical LR"], "(c) SLR, canonical LR",
        p("SLR uses LR(0) items and decides reductions with FOLLOW sets, so it is the simplest to build.")
        + p("Canonical LR(1) keeps the exact lookahead in every item, so it is the most powerful. LALR merges LR(1) states that have the "
            "same core. This keeps the table small but can add reduce-reduce conflicts, so LALR sits between the two.")
        + p("Power: LR(0) &lt; SLR &lt; LALR &lt; CLR. YACC builds LALR parsers.")
        + R14, level="b")
    + q("GATE CS 2019", "Which one of the following kinds of derivation is used by LR parsers?",
        ["Leftmost", "Leftmost in reverse", "Rightmost", "Rightmost in reverse"], "(d) Rightmost in reverse",
        p("An LR parser is bottom-up. Each reduction undoes one step of a rightmost derivation, so it traces that derivation backwards. "
          "The L means the input is scanned left to right, and the R means a rightmost derivation is built.")
        + p("Top-down (LL) parsers produce a leftmost derivation in the forward direction.")
        + R14, level="b")
    + q("GATE CS 2020", "Consider the following grammar.<br>S → aSB | d<br>B → b<br>"
        "The number of reduction steps taken by a bottom-up parser while accepting the string aaadbbb is ______.", None, "7",
        p("Bottom-up order: shift a, a, a, d. Reduce d → S (1). Then repeat 3 times: shift b, reduce b → B, reduce aSB → S.")
        + p("Reductions = 1 (d → S) + 3 (b → B) + 3 (aSB → S) = <b>7</b>.")
        + p("Quick check: the number of reductions equals the number of production uses in the derivation of aaadbbb, "
            "which is 3 aSB + 1 d + 3 b = 7.")
        + R14, level="i")
    + key("FOLLOW: add FIRST of what comes next, and if that can vanish, add FOLLOW of the parent. Left recursion: substitute first, then use "
          "A → βA', A' → αA' | ε. An ambiguous grammar is never LL(1) or LR(1). LR = rightmost derivation in reverse. "
          "SLR is easiest and CLR is strongest.", "What these PYQs test")),

  # ------------------------------------------------------------------ SDT / ICG / optimisation
  S("p-th-opt", "Syntax-Directed Translation, Intermediate Code and Optimisation",
    plain("These questions ask you to name an optimisation from an example, to count DAG nodes and SSA variables, and to check whether an SDT is L-attributed.",
          "Main idea: constant folding works at compile time, strength reduction swaps a costly operation for a cheaper one, and peephole "
          "optimisation looks at a small window of code. In SSA, every assignment gets a fresh name.")
    + q("ISRO 2011", "In compiler terminology reduction in strength means",
        ["Replacing run time computation by compile time computation", "Removing loop invariant computation",
         "Removing common subexpressions", "Replacing a costly operation by a relatively cheaper one"],
        "(d) Replacing a costly operation by a relatively cheaper one",
        p("Examples: x * 2 → x + x or x &lt;&lt; 1. Inside a loop, i * 4 → add 4 to a running value on each pass.")
        + p("The other options name different optimisations: (a) is constant folding, (b) is code motion (moving loop-invariant code), "
            "and (c) is common-subexpression elimination.")
        + R14, level="b")
    + q("NTA UGC NET CS June 2019", "Replacing the expression 4*2.14 by 8.56 is known as",
        ["Constant folding", "Induction variable", "Strength reduction", "Code reduction"], "(a) Constant folding",
        p("Both operands are constants, so the compiler works out 4 × 2.14 = 8.56 at compile time and stores the result. That is <b>constant folding</b>.")
        + p("Strength reduction would keep the computation but make it cheaper, for example 4 * x → x &lt;&lt; 2.")
        + R14, level="b")
    + q("ISRO 2016", "Peephole optimization is form of",
        ["Loop optimization", "Local optimization", "Constant folding", "Data flow analysis"], "(b) Local optimization",
        p("A peephole optimiser slides a small window over a few consecutive instructions and improves them. Examples: removing a "
          "redundant load or store, removing unreachable code, replacing a jump to a jump, and simple algebra such as x + 0 → x.")
        + p("It looks only at a small local window, so it is a <b>local</b> optimisation. Loop optimisation and data-flow analysis "
            "work on the whole control-flow graph.")
        + R14, level="b")
    + q("GATE CS 2020", "Consider the productions A → PQ and A → XY. Each of the five non-terminals A, P, Q, X, and Y has two attributes: "
        "s is a synthesized attribute, and i is an inherited attribute. Consider the following rules.<br>"
        "Rule 1: P.i = A.i + 2, Q.i = P.i + A.i, and A.s = P.s + Q.s<br>Rule 2: X.i = A.i + Y.s and Y.i = X.s + A.i<br>"
        "Which one of the following is TRUE?",
        ["Both Rule 1 and Rule 2 are L-attributed", "Only Rule 1 is L-attributed", "Only Rule 2 is L-attributed",
         "Neither Rule 1 nor Rule 2 is L-attributed"], "(b) Only Rule 1 is L-attributed",
        p("<b>L-attributed rule:</b> an inherited attribute of a symbol on the right side may use only the parent's inherited attributes and "
          "the attributes of symbols to its <b>left</b>. Synthesized attributes of the parent are always allowed.")
        + p("<b>Rule 1:</b> P.i uses A.i, which is allowed. Q.i uses P.i, from the left sibling, and A.i, which is allowed. A.s is synthesized. So Rule 1 is L-attributed.")
        + p("<b>Rule 2:</b> X.i uses Y.s, and Y is to the <b>right</b> of X. A left-to-right, depth-first pass has not visited Y yet, so Rule 2 is not L-attributed.")
        + R14, level="i")
    + q("GATE CS 2014 (Set 3)", "Consider the basic block given below.<br>a = b + c<br>c = a + d<br>d = b + c<br>e = d − b<br>a = e + b<br>"
        "The minimum number of nodes and edges present in the DAG representation of the above basic block respectively are",
        ["6 and 6", "8 and 10", "9 and 12", "4 and 4"], "(a) 6 and 6",
        p("Leaves: b, c<sub>0</sub>, d<sub>0</sub> (the starting values), which is 3 nodes.")
        + p("a = b + c<sub>0</sub> is node 4. c = a + d<sub>0</sub> is node 5. d = b + c is node 6.")
        + p("e = d − b = (b + c) − b = c, so e is node 5 again. a = e + b = c + b = d, so a is node 6 again. No new nodes.")
        + p("Nodes = 3 + 3 = <b>6</b>. Each of the 3 operator nodes has 2 edges, so edges = <b>6</b>.")
        + trap("Without the algebra (d − b = c) you get 8 nodes and 10 edges, which is option (b). The key wants the <i>minimum</i> DAG, so it uses the identity.")
        + R14, level="a")
    + q("GATE CS 2016 (Set 1)", "Consider the following code segment.<br>x = u − t;<br>y = x * v;<br>x = y + w;<br>y = t − z;<br>y = x * y;<br>"
        "The minimum number of total variables required to convert the above code segment to static single assignment form is ______.",
        None, "10",
        p("In SSA form every assignment writes a <b>new</b> variable:")
        + code("x1 = u - t\ny1 = x1 * v\nx2 = y1 + w\ny2 = t - z\ny3 = x2 * y2")
        + p("New names: x1, y1, x2, y2, y3, which is 5. Inputs used but never assigned: u, t, v, w, z, which is 5. Total = <b>10</b>.")
        + R14, level="i")
    + key("Know each optimisation by its example: compile-time arithmetic is folding, a cheaper operator is strength reduction, and a small "
          "window is peephole. For a DAG, reuse a node when the same value appears again. For SSA, count one new name per assignment plus the inputs. "
          "In an L-attributed SDT, inherited attributes come only from the left.", "What these PYQs test")),

  # ------------------------------------------------------------------ sets, relations, logic
  S("p-th-sets", "Sets, Relations and Logic",
    plain("These questions ask you to count relations and partitions, test whether a formula is a tautology, and translate English or predicate logic.",
          "Main idea: an equivalence relation is the same thing as a partition. To test a tautology, look for one assignment that makes it false. "
          "“Unless Z” means “if not Z”.")
    + q("ISRO 2017 (Dec)", "Suppose A is a finite set with n elements. The number of elements and the rank of the largest equivalence relation on A are",
        ["{n, 1}", "{n, n}", "{n<sup>2</sup>, 1}", "{1, n<sup>2</sup>}"], "(c) {n<sup>2</sup>, 1}",
        p("The largest equivalence relation relates every element to every element, so it is A × A, with <b>n<sup>2</sup></b> ordered pairs.")
        + p("The rank of an equivalence relation is its number of equivalence classes. Here everything is in one class, so the rank is <b>1</b>.")
        + p("For contrast, the smallest equivalence relation is the identity: n pairs and n classes, which is option (b)."), level="b")
    + q("UGC NET CS July 2016", "How many different equivalence relations with exactly three different equivalence classes are there on a set with five elements?",
        ["10", "15", "25", "30"], "(c) 25",
        p("An equivalence relation with 3 classes is the same as splitting the 5 elements into 3 non-empty groups. "
          "This count is the Stirling number S(5, 3).")
        + p("Group sizes 3 + 1 + 1: choose the group of 3, C(5, 3) = 10 ways.")
        + p("Group sizes 2 + 2 + 1: choose the single element in 5 ways, then split the other 4 into two pairs in 3 ways, giving 15.")
        + p("Total = 10 + 15 = <b>25</b>. Checked with the recurrence S(n, k) = k·S(n−1, k) + S(n−1, k−1)."), level="i")
    + q("ISRO 2017 (May)", "Which one of the following Boolean expressions is NOT a tautology?",
        ["((a → b) ∧ (b → c)) → (a → c)", "(a ↔ c) → (¬b → (a ∧ c))", "(a ∧ b ∧ c) → (c ∨ a)", "a → (b → a)"],
        "(b) (a ↔ c) → (¬b → (a ∧ c))",
        p("Look for an assignment that makes (b) false. Take a = b = c = false. Then a ↔ c is true and ¬b is true, but a ∧ c is false. "
          "So ¬b → (a ∧ c) is false, and the whole formula is true → false = <b>false</b>. It is not a tautology.")
        + p("The others are always true. (a) is the chain rule (hypothetical syllogism). (c) holds because if all three are true, then c is true. "
            "(d) holds because if a is true, then b → a is true. Checked over all 8 assignments."), level="i")
    + q("UGC NET CS Nov 2017 (Paper III)", "“If X, then Y unless Z” is represented by which of the following formulae in propositional logic?",
        ["(X ∧ Y) → ¬Z", "(X ∧ ¬Z) → Y", "X → (Y ∧ ¬Z)", "Y → (X ∧ ¬Z)"], "(b) (X ∧ ¬Z) → Y",
        p("“Unless Z” means “if Z is not true”. So the sentence says: if X is true and Z is not true, then Y. That is (X ∧ ¬Z) → Y.")
        + p("Option (c) is too strong. It would force Z to be false whenever X is true, but the sentence says nothing about what happens when Z is true."), level="i")
    + q("ISRO 2020", "Given that B(a) means “a is a bear”, F(a) means “a is a fish” and E(a, b) means “a eats b”. "
        "Then what is the best meaning of ∀x[F(x) ⇒ ∀y(E(y, x) ⇒ B(y))]?",
        ["Every fish is eaten by some bear", "Bears eat only fish", "Every bear eats fish", "Only bears eat fish"], "(d) Only bears eat fish",
        p("Read it left to right: for every x, if x is a fish, then for every y, if y eats x, then y is a bear. "
          "In short, anything that eats a fish is a bear, so <b>only bears eat fish</b>.")
        + p("(a) needs “∃ a bear that eats it”. (b) would be ∀x∀y (B(x) ∧ E(x, y) ⇒ F(y)). (c) would be ∀x (B(x) ⇒ ∃y (F(y) ∧ E(x, y))).")
        , level="i")
    + key("Equivalence relations = partitions, so count with Stirling numbers. Largest = A × A (1 class), smallest = identity (n classes). "
          "To show a formula is not a tautology, find one assignment that makes it false. “Unless Z” = “if ¬Z”. "
          "“Only P do Q” = “if Q then P”.", "What these PYQs test")),

  # ------------------------------------------------------------------ counting, probability, graphs
  S("p-th-count", "Counting, Probability and Graph Theory",
    plain("These questions test Bayes' rule, choosing balls with nCr, onto functions by inclusion–exclusion, combinations with repetition, "
          "and the handshake lemma for trees.",
          "Main idea: when order does not matter, use nCr. In any graph, the sum of degrees = 2 × the number of edges, "
          "and a tree has n − 1 edges.")
    + q("ISRO 2007", "Company X shipped 5 computer chips, 1 of which was defective and company Y shipped 4 computer chips, 2 of which were defective. "
        "One computer chip is to be chosen uniformly at random from the 9 chips shipped by the companies. If the chosen chip is found to be "
        "defective, what is the probability that the chip came from the company Y?",
        ["2/9", "4/9", "2/3", "1/2"], "(c) 2/3",
        p("There are 9 chips in total and 3 of them are defective: 1 from X and 2 from Y.")
        + p("We know the chip is defective, so it is one of those 3, each equally likely. P(Y | defective) = 2/3.")
        + p("The same result from Bayes' rule: (4/9 · 2/4) / (5/9 · 1/5 + 4/9 · 2/4) = (2/9)/(3/9) = <b>2/3</b>."), level="i")
    + q("UGC NET CS Dec 2018", "A box contains six red balls and four green balls. Four balls are selected at random from the box. "
        "What is the probability that two of the selected balls will be red and two will be green?",
        ["1/35", "1/14", "1/9", "3/7"], "(d) 3/7",
        p("Favourable ways: C(6, 2) · C(4, 2) = 15 · 6 = 90. Total ways: C(10, 4) = 210.")
        + p("Probability = 90/210 = <b>3/7</b>."), level="b")
    + q("GATE CS 2015 (Set 2)", "The number of onto functions (surjective functions) from set X = {1, 2, 3, 4} to set Y = {a, b, c} is ______.",
        None, "36",
        p("<b>Inclusion–exclusion:</b> all functions number 3<sup>4</sup> = 81. Subtract those that miss at least one value: 3 · 2<sup>4</sup> = 48. "
          "Add back those that miss two values: 3 · 1<sup>4</sup> = 3. Result: 81 − 48 + 3 = <b>36</b>.")
        + p("<b>Direct count:</b> exactly one value is hit twice. Choose the pair that shares a value, C(4, 2) = 6 ways, then assign the 3 groups to a, b, c in 3! = 6 ways. 6 × 6 = 36."),
        level="i")
    + q("GATE CS 2015 (Set 3)", "The number of 4 digit numbers having their digits in non-decreasing order (from left to right) constructed by "
        "using the digits belonging to the set {1, 2, 3} is ______.", None, "15",
        p("Once you choose which digits appear and how often, the non-decreasing order fixes the number. "
          "So count multisets of size 4 from 3 kinds: C(3 + 4 − 1, 4) = C(6, 4) = <b>15</b>.")
        + p("Checked by listing all 81 four-digit strings over {1, 2, 3}: exactly 15 are non-decreasing."), level="i")
    + q("UGC NET CS Dec 2014", "A certain tree has two vertices of degree 4, one vertex of degree 3 and one vertex of degree 2. "
        "If the other vertices have degree 1, how many vertices are there in the graph?",
        ["5", "n − 3", "20", "11"], "(d) 11",
        p("Let L be the number of leaves (degree 1). Then the tree has n = 4 + L vertices.")
        + p("A tree has n − 1 edges, so the sum of degrees = 2(n − 1). The degrees add up to 4 + 4 + 3 + 2 + L = 13 + L.")
        + p("13 + L = 2(3 + L), which gives L = 7, so n = 4 + 7 = <b>11</b>."), level="b")
    + key("Probability: favourable ÷ total, using nCr when order does not matter. Onto functions: inclusion–exclusion. "
          "Non-decreasing sequences: C(n + r − 1, r). Trees: sum of degrees = 2(n − 1).", "What these PYQs test")),
]
