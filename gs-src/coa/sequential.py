from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 4 — Sequential Circuits and Memory Devices"
NAV = "Sequential Circuits"

LATCH_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 250" role="img" aria-label="SR latch made of two cross-coupled NOR gates. R goes into the upper NOR gate, whose output is Q. S goes into the lower NOR gate, whose output is Q bar. Each output is fed back to the other gate's second input. Table: S R = 0 0 holds Q, 0 1 resets Q to 0, 1 0 sets Q to 1, 1 1 is invalid.">
  <text class="d-label" x="40" y="64">R</text><path class="d-line" d="M60 60H200"/>
  <text class="d-label" x="40" y="214">S</text><path class="d-line" d="M60 210H200"/>
  <path class="d-box" d="M195 40Q245 40 275 75Q245 110 195 110Q213 75 195 40Z"/>
  <circle class="d-box" cx="281" cy="75" r="6"/>
  <text class="d-sub" x="232" y="79" text-anchor="middle">NOR</text>
  <path class="d-box" d="M195 160Q245 160 275 195Q245 230 195 230Q213 195 195 160Z"/>
  <circle class="d-box" cx="281" cy="195" r="6"/>
  <text class="d-sub" x="232" y="199" text-anchor="middle">NOR</text>
  <path class="d-line-accent" d="M287 75H440"/><text class="d-accent-text" x="450" y="80">Q</text>
  <path class="d-line" d="M287 195H440"/><text class="d-label" x="450" y="200">Q′</text>
  <path class="d-line" d="M200 90H170V110L380 165V195"/>
  <path class="d-line-accent" d="M350 75V105L160 160V180H200"/>
  <circle class="d-arrow-accent" cx="350" cy="75" r="3.5"/><circle class="d-arrow" cx="380" cy="195" r="3.5"/>
  <rect class="d-box" x="500" y="40" width="200" height="170" rx="6"/>
  <text class="d-label" x="530" y="64" text-anchor="middle">S R</text><text class="d-label" x="630" y="64" text-anchor="middle">Q next</text>
  <path class="d-line" d="M500 74H700"/>
  <text class="d-mono" x="530" y="98" text-anchor="middle">0 0</text><text class="d-mono" x="630" y="98" text-anchor="middle">Q (hold)</text>
  <text class="d-mono" x="530" y="128" text-anchor="middle">0 1</text><text class="d-mono" x="630" y="128" text-anchor="middle">0 (reset)</text>
  <text class="d-mono" x="530" y="158" text-anchor="middle">1 0</text><text class="d-mono" x="630" y="158" text-anchor="middle">1 (set)</text>
  <text class="d-accent-text" x="530" y="188" text-anchor="middle">1 1</text><text class="d-accent-text" x="630" y="188" text-anchor="middle">invalid</text>
</svg>
<figcaption>The NOR SR latch: two NOR gates, each output fed back into the other gate. The feedback loop is the memory — with S = R = 0 the circuit keeps whatever value it had. With the NAND version the inputs are active-low and the invalid input is S = R = 0.</figcaption>
</figure>
"""

RIPPLE_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 325" role="img" aria-label="Timing diagram of a 3-bit ripple up counter made of negative-edge-triggered toggle flip-flops. Q0 toggles at every falling clock edge, so it has half the clock frequency. Q1 toggles whenever Q0 falls (one quarter of the clock frequency), and Q2 whenever Q1 falls (one eighth). The count reads 0, 1, 2, 3, 4, 5, 6, 7 and then returns to 0.">
  <text class="d-label" x="10" y="58">CLK</text>
  <path class="d-line" d="M90 66H110V40H140V66H170V40H200V66H230V40H260V66H290V40H320V66H350V40H380V66H410V40H440V66H470V40H500V66H530V40H560V66H610"/>
  <text class="d-mono" x="624" y="58">f</text>
  <text class="d-label" x="10" y="118">Q0 (LSB)</text>
  <path class="d-line-accent" d="M90 126H140V100H200V126H260V100H320V126H380V100H440V126H500V100H560V126H610"/>
  <text class="d-mono" x="624" y="118">f/2</text>
  <text class="d-label" x="10" y="178">Q1</text>
  <path class="d-line-accent" d="M90 186H200V160H320V186H440V160H560V186H610"/>
  <text class="d-mono" x="624" y="178">f/4</text>
  <text class="d-label" x="10" y="238">Q2 (MSB)</text>
  <path class="d-line-accent" d="M90 246H320V220H560V246H610"/>
  <text class="d-mono" x="624" y="238">f/8</text>
  <path class="d-dash" d="M140 70V256"/>
  <path class="d-dash" d="M200 70V256"/>
  <path class="d-dash" d="M260 70V256"/>
  <path class="d-dash" d="M320 70V256"/>
  <path class="d-dash" d="M380 70V256"/>
  <path class="d-dash" d="M440 70V256"/>
  <path class="d-dash" d="M500 70V256"/>
  <path class="d-dash" d="M560 70V256"/>
  <text class="d-label" x="10" y="285">Count</text>
  <text class="d-mono" x="125" y="285" text-anchor="middle">0</text>
  <text class="d-mono" x="170" y="285" text-anchor="middle">1</text>
  <text class="d-mono" x="230" y="285" text-anchor="middle">2</text>
  <text class="d-mono" x="290" y="285" text-anchor="middle">3</text>
  <text class="d-mono" x="350" y="285" text-anchor="middle">4</text>
  <text class="d-mono" x="410" y="285" text-anchor="middle">5</text>
  <text class="d-mono" x="470" y="285" text-anchor="middle">6</text>
  <text class="d-accent-text" x="530" y="285" text-anchor="middle">7</text>
  <text class="d-mono" x="590" y="285" text-anchor="middle">0</text>
  <text class="d-sub" x="360" y="312" text-anchor="middle">every falling clock edge (dashed) adds 1: 0, 1, 2 … 7, then back to 0 — a mod-8 up counter</text>
</svg>
<figcaption>A 3-bit ripple (asynchronous) up counter: three negative-edge-triggered T flip-flops with T = 1; the clock drives only Q0, and each Q drives the clock of the next flip-flop. Each stage halves the frequency. The drawing is ideal; in a real ripple counter each stage changes one flip-flop delay after the one before it.</figcaption>
</figure>
"""

FSM_SVG = """<figure class="diagram">
<svg viewBox="0 0 720 430" role="img" aria-label="State diagrams of a 101 sequence detector with overlap. Mealy machine with three states: S0 goes to S1 on input 1 with output 0 and stays on 0; S1 stays on 1 and goes to S2 on 0; S2 goes back to S1 on input 1 with output 1 (detected) and to S0 on 0. Moore machine with four states S0, S1, S2 with output 0 and S3 with output 1: S0 to S1 on 1, S1 to S2 on 0, S2 to S3 on 1, S3 to S1 on 1 and to S2 on 0, S2 to S0 on 0, S0 stays on 0, S1 stays on 1.">
  <text class="d-label" x="20" y="30" text-anchor="start">Mealy machine — 3 states; output written on the arrow as input/output</text>
  <circle class="d-box" cx="110" cy="110" r="26"/><text class="d-label" x="110" y="115" text-anchor="middle">S0</text>
  <circle class="d-box" cx="300" cy="110" r="26"/><text class="d-label" x="300" y="115" text-anchor="middle">S1</text>
  <circle class="d-box" cx="490" cy="110" r="26"/><text class="d-label" x="490" y="115" text-anchor="middle">S2</text>
  <path class="d-line" d="M136 110L274 110"/><path class="d-arrow" d="M274.0 110.0L265.0 114.5L265.0 105.5z"/>
  <text class="d-mono" x="205" y="102" text-anchor="middle">1/0</text>
  <path class="d-line" d="M326 110L464 110"/><path class="d-arrow" d="M464.0 110.0L455.0 114.5L455.0 105.5z"/>
  <text class="d-mono" x="395" y="102" text-anchor="middle">0/0</text>
  <path class="d-line" d="M98 88C80 44 140 44 122 88"/><path class="d-arrow" d="M122.0 88.0L121.2 78.0L129.6 81.4z"/>
  <text class="d-mono" x="110" y="48" text-anchor="middle">0/0</text>
  <path class="d-line" d="M288 88C270 44 330 44 312 88"/><path class="d-arrow" d="M312.0 88.0L311.2 78.0L319.6 81.4z"/>
  <text class="d-mono" x="300" y="48" text-anchor="middle">1/0</text>
  <path class="d-line-accent" d="M472 129Q395 175 318 129"/><path class="d-arrow-accent" d="M318.0 129.0L328.0 129.8L323.4 137.5z"/>
  <text class="d-accent-text" x="395" y="145" text-anchor="middle">1/1</text>
  <path class="d-line" d="M484 135Q300 255 116 135"/><path class="d-arrow" d="M116.0 135.0L126.0 136.1L121.1 143.7z"/>
  <text class="d-mono" x="300" y="208" text-anchor="middle">0/0</text>
  <text class="d-sub" x="560" y="98" text-anchor="start">S0: nothing yet</text>
  <text class="d-sub" x="560" y="116" text-anchor="start">S1: seen “1”</text>
  <text class="d-sub" x="560" y="134" text-anchor="start">S2: seen “10”</text>
  <text class="d-accent-text" x="560" y="152" text-anchor="start">1/1 = detected</text>
  <text class="d-label" x="20" y="250" text-anchor="start">Moore machine — 4 states; output written inside the state</text>
  <circle class="d-box" cx="90" cy="330" r="28"/><text class="d-label" x="90" y="328" text-anchor="middle">S0</text><text class="d-mono" x="90" y="344" text-anchor="middle">z=0</text>
  <circle class="d-box" cx="250" cy="330" r="28"/><text class="d-label" x="250" y="328" text-anchor="middle">S1</text><text class="d-mono" x="250" y="344" text-anchor="middle">z=0</text>
  <circle class="d-box" cx="410" cy="330" r="28"/><text class="d-label" x="410" y="328" text-anchor="middle">S2</text><text class="d-mono" x="410" y="344" text-anchor="middle">z=0</text>
  <circle class="d-fill-accent" cx="570" cy="330" r="28"/><circle class="d-box-accent" cx="570" cy="330" r="28"/><text class="d-label" x="570" y="328" text-anchor="middle">S3</text><text class="d-accent-text" x="570" y="344" text-anchor="middle">z=1</text>
  <path class="d-line" d="M118 330L222 330"/><path class="d-arrow" d="M222.0 330.0L213.0 334.5L213.0 325.5z"/>
  <text class="d-mono" x="170" y="322" text-anchor="middle">1</text>
  <path class="d-line" d="M278 330L382 330"/><path class="d-arrow" d="M382.0 330.0L373.0 334.5L373.0 325.5z"/>
  <text class="d-mono" x="330" y="322" text-anchor="middle">0</text>
  <path class="d-line-accent" d="M438 330L542 330"/><path class="d-arrow-accent" d="M542.0 330.0L533.0 334.5L533.0 325.5z"/>
  <text class="d-accent-text" x="490" y="322" text-anchor="middle">1</text>
  <path class="d-line" d="M78 306C60 262 120 262 102 306"/><path class="d-arrow" d="M102.0 306.0L101.2 296.0L109.6 299.4z"/>
  <text class="d-mono" x="90" y="264" text-anchor="middle">0</text>
  <path class="d-line" d="M240 304C215 262 250 252 258 302"/><path class="d-arrow" d="M258.0 302.0L252.1 293.8L261.0 292.4z"/>
  <text class="d-mono" x="222" y="272" text-anchor="middle">1</text>
  <path class="d-line" d="M560 304Q420 230 270 307"/><path class="d-arrow" d="M270.0 307.0L276.0 298.9L280.1 306.9z"/>
  <text class="d-mono" x="420" y="258" text-anchor="middle">1</text>
  <path class="d-line" d="M392 352Q250 440 108 352"/><path class="d-arrow" d="M108.0 352.0L118.0 352.9L113.3 360.6z"/>
  <text class="d-mono" x="250" y="412" text-anchor="middle">0</text>
  <path class="d-line" d="M556 355Q490 395 428 354"/><path class="d-arrow" d="M428.0 354.0L438.0 355.2L433.0 362.7z"/>
  <text class="d-mono" x="490" y="393" text-anchor="middle">0</text>
</svg>
<figcaption>Detecting the pattern <b>101</b> (overlapping) in a serial input. The Mealy machine needs 3 states because the output sits on the arrow (it is 1 during the clock cycle in which the last 1 arrives). The Moore machine needs one extra state, S3, whose job is just to output 1 — so its output appears one clock later.</figcaption>
</figure>
"""

SECTIONS = [

S("co-latch", "Latches: SR (NOR and NAND), Gated SR and D Latch; Level vs Edge Triggering", (
plain("A <b>sequential circuit</b> is a circuit whose output depends on the present inputs <b>and on what happened before</b>. It has <b>memory</b>. The stored past is called the <b>state</b>. Counters, registers and the whole CPU are sequential. (Combinational circuits, with no memory, are in [[co-adders]].)",
      "The simplest memory element is a <b>latch</b>: two gates wired in a loop so that each keeps the other in place. A latch stores <b>one bit</b>. It has two stable states (Q = 0 or Q = 1), which is why it is called a <b>bistable multivibrator</b>.",
      analogy="A latch is like a light switch with a spring-free toggle: press 'ON' (set) and the light stays on after you take your finger off; press 'OFF' (reset) and it stays off. Not pressing anything keeps the last choice — that is memory. Pressing both buttons at once is the 'invalid' case: the switch is jammed and nobody knows where it will land.")
+ h("Combinational vs sequential")
+ table(["", "Combinational", "Sequential"],
  ["Output depends on", "Present inputs only", "Present inputs <b>and</b> past state"],
  ["Memory", "No", "Yes (latches/flip-flops)"],
  ["Feedback path", "No", "Yes"],
  ["Clock", "Not needed", "Usually (synchronous); none in asynchronous circuits"],
  ["Examples", "Adder, MUX, decoder, encoder, comparator", "Latch, flip-flop, counter, register, FSM, RAM"])
+ ul("<b>Synchronous</b> sequential circuit: state changes only at clock edges (all flip-flops share one clock). Easy to design; most digital systems.",
     "<b>Asynchronous</b> sequential circuit: state changes whenever inputs change (latches, ripple counters). Faster but harder; prone to races and hazards ([[co-comb-hazards]]).",
     "<b>Clock</b>: a square wave. Period T = 1/f (1 GHz → 1 ns). <b>Duty cycle</b> = time high ÷ period × 100% (a 'square' clock has 50%).")
+ h("SR latch with NOR gates (active-high inputs)")
+ LATCH_SVG
+ table(["S", "R", "Q next", "Q′ next", "Action"],
  ["0", "0", "Q", "Q′", "<b>Hold</b> (no change, memory)"],
  ["0", "1", "0", "1", "<b>Reset</b> (clear)"],
  ["1", "0", "1", "0", "<b>Set</b>"],
  ["1", "1", "0", "0", "<b>Invalid / forbidden</b>: Q and Q′ both 0 (not complements). If S and R then return to 0 together, the final state is unpredictable (a <b>race</b>)"])
+ h("SR latch with NAND gates (active-low inputs, the S′R′ latch)")
+ table(["S′", "R′", "Q next", "Action"],
  ["1", "1", "Q", "<b>Hold</b>"],
  ["1", "0", "0", "Reset"],
  ["0", "1", "1", "Set"],
  ["0", "0", "1 (and Q′ = 1)", "<b>Invalid</b>: both outputs 1"])
+ trap("NOR latch: invalid input is <b>S = R = 1</b> (outputs both 0), hold is 00. NAND latch: invalid input is <b>S′ = R′ = 0</b> (outputs both 1), hold is 11. The NAND latch's inputs are active-low.")
+ example("NOR latch, start Q = 0. Apply SR = 10 → Q = <b>1</b> (set). SR = 00 → Q stays <b>1</b> (memory). SR = 01 → Q = <b>0</b> (reset). SR = 00 → stays <b>0</b>. SR = 11 → Q = Q′ = <b>0</b> (invalid). Then SR = 00 → unpredictable (whichever gate is faster wins). "
          "NAND latch, start Q = 0: S′R′ = 01 → Q = 1; 11 → holds 1; 10 → Q = 0; 11 → holds 0; 00 → Q = Q′ = 1 (invalid). (Checked by simulating the gates.)", "Worked example: driving a latch")
+ h("Gated (clocked) SR latch and D latch")
+ ul("<b>Gated SR latch</b>: add an <b>enable</b> (clock) input C with two steering NAND gates in front of a NAND latch — <b>4 NAND gates</b> in all. C = 0: inputs ignored, the latch holds. C = 1: behaves as an SR latch (S = R = 1 is still invalid).",
     "<b>D latch</b> (data latch): connect D to S and D′ to R (one inverter added: 4 NAND + 1 NOT). S and R can never both be 1, so <b>no invalid state</b>. When C = 1, <b>Q = D</b> (Q follows D); when C = 0, Q holds the last value.",
     "Because the output follows the input while enabled, the D latch is called a <b>transparent latch</b>. IC 7475 (quad bistable latch). Latches are used as temporary storage, for example between pipeline stages or on a multiplexed address/data bus (8085 uses a latch to separate A0–A7, see [[co-micro]]).")
+ table(["C", "D", "Q next"],
  ["0", "x", "Q (hold)"], ["1", "0", "0"], ["1", "1", "1"])
+ h("Level triggering vs edge triggering")
+ table(["Type", "Responds", "Symbol on the clock input", "Example"],
  ["Positive (high) level", "All the time the clock is <b>1</b>", "Plain C input", "Gated latch"],
  ["Negative (low) level", "All the time the clock is <b>0</b>", "Bubble on C", "Latch with active-low enable"],
  ["<b>Positive edge</b> (rising)", "Only at the instant the clock goes <b>0 → 1</b>", "Small triangle ▷ (dynamic indicator)", "7474 D flip-flop"],
  ["<b>Negative edge</b> (falling)", "Only at the instant the clock goes <b>1 → 0</b>", "Bubble + triangle", "74LS73/76 JK flip-flops"])
+ p("A <b>latch</b> is <b>level-sensitive</b>; a <b>flip-flop</b> is <b>edge-triggered</b> (see [[co-ff]]). Edge triggering lets the output change only once per clock period, which is what counters and registers need.")
+ example("Same inputs to a D latch (enable = CLK) and a positive-edge D flip-flop, both starting at 0. Each column is a short time slot.<br>"
          "CLK: 0, ↑1, 1, 1, 0, 0, ↑1, 1, 0<br>D:   1, 1, 0, 1, 0, 1, 1, 0, 0<br>"
          "<b>Latch Q</b>: 0, 1, 0, 1, 1, 1, 1, 0, 0 — copies D whenever CLK = 1, holds when CLK = 0.<br>"
          "<b>Flip-flop Q</b>: 0, 1, 1, 1, 1, 1, 1, 1, 1 — copies D only at the two rising edges (both times D = 1) and ignores D otherwise.", "Worked example: latch vs flip-flop")
+ trap("A latch with its enable held at 1 is <b>transparent</b>: changes on D pass straight through. That is why a latch cannot be used for a counter or a shift register — data would race through several stages in one clock pulse. Use edge-triggered flip-flops.")
+ note("<b>Metastability</b>: if the inputs of a latch or flip-flop change too close to the moment it samples them, the output can hang between 0 and 1 for an unpredictable time before settling. Synchronisers (two flip-flops in series) reduce the risk when an asynchronous signal enters a clocked system.")
+ key("Sequential = memory (state) + feedback; synchronous (clocked) vs asynchronous. Latch = 1-bit bistable, level-sensitive. NOR SR latch: 00 hold, 01 reset, 10 set, <b>11 invalid</b> (Q = Q′ = 0). NAND S′R′ latch: active-low, 11 hold, <b>00 invalid</b> (Q = Q′ = 1). Q+ = S + R′Q (SR = 0). "
      "Gated SR latch = 4 NAND; D latch = gated SR with D, D′ → no invalid state, transparent while enabled. Level-triggered = latch; edge-triggered (▷ symbol; bubble = negative edge) = flip-flop.", "Most likely to be asked")
)),

S("co-ff", "Flip-Flops: SR, JK, D, T; Race-Around, Master–Slave, Conversions and Timing", (
plain("A <b>flip-flop</b> is a 1-bit memory that changes only at a <b>clock edge</b>. Between edges it ignores its inputs. There are four types, named after their inputs: <b>SR</b> (set–reset), <b>JK</b> (an SR with the invalid case turned into 'toggle'), <b>D</b> (data/delay: copies D) and <b>T</b> (toggle: flips when T = 1).",
      "For each type learn two tables: the <b>characteristic table</b> (given the inputs, what is the next state Q<sub>n+1</sub>?) — used to <b>analyse</b> circuits — and the <b>excitation table</b> (given the change Q → Q<sub>n+1</sub> I want, what inputs do I need?) — used to <b>design</b> counters and converters.",
      analogy="A flip-flop is a photographer who takes one photo only when the bell rings (the clock edge). Whatever happens between bells is not recorded. D = photograph exactly what you see; T = if told 'flip', swap the picture for its opposite; JK = 'set', 'reset', 'keep' or 'flip' on command.")
+ h("Characteristic tables and equations")
+ table(["Type", "Inputs → Q<sub>n+1</sub>", "Characteristic equation"],
  ["<b>SR</b>", "00 → Q (hold); 01 → 0; 10 → 1; 11 → <b>invalid</b>", "<b>Q<sub>n+1</sub> = S + R′Q</b> (with SR = 0)"],
  ["<b>JK</b>", "00 → Q (hold); 01 → 0 (reset); 10 → 1 (set); <b>11 → Q′ (toggle)</b>", "<b>Q<sub>n+1</sub> = JQ′ + K′Q</b>"],
  ["<b>D</b>", "0 → 0; 1 → 1", "<b>Q<sub>n+1</sub> = D</b>"],
  ["<b>T</b>", "0 → Q (hold); 1 → Q′ (toggle)", "<b>Q<sub>n+1</sub> = T ⊕ Q = TQ′ + T′Q</b>"])
+ h("Excitation tables (x = don't care)")
+ table(["Q → Q<sub>n+1</sub>", "S R", "J K", "D", "T"],
  ["0 → 0", "0 x", "0 x", "0", "0"],
  ["0 → 1", "1 0", "1 x", "1", "1"],
  ["1 → 0", "0 1", "x 1", "0", "1"],
  ["1 → 1", "x 0", "x 0", "1", "0"])
+ p("How to read the JK row 0 → 1: J must be 1, K may be anything (J = 1, K = 0 sets; J = 1, K = 1 toggles 0 to 1 — both work). The many don't-cares make <b>JK counters need the fewest gates</b>. For D, the input simply equals the next state; for T, T = Q ⊕ Q<sub>n+1</sub> (1 when the bit must change).")
+ table(["Flip-flop", "Invalid input?", "Typical use"],
  ["SR", "Yes (S = R = 1)", "Simple set/clear control"],
  ["JK", "No (11 = toggle)", "Counters; most versatile ('universal' flip-flop)"],
  ["D", "No", "<b>Registers</b>, data storage, delay by one clock; 7474"],
  ["T", "No", "<b>Counters</b>, frequency division by 2"])
+ h("Race-around condition and the master–slave JK")
+ ul("In a <b>level-triggered</b> JK flip-flop with <b>J = K = 1</b>, the output toggles. If the clock stays high <b>longer than the flip-flop's propagation delay</b>, the new output feeds back and toggles it again, and again — the output oscillates and the final value is unknown. This is the <b>race-around condition</b>.",
     "It happens when <b>t<sub>p</sub> (clock pulse width) &gt; t<sub>pd</sub> (propagation delay)</b>. To avoid it: <b>t<sub>p</sub> &lt; t<sub>pd</sub> &lt; T</b> (hard to guarantee), or use <b>edge triggering</b>, or use a <b>master–slave</b> flip-flop.",
     "<b>Master–slave JK</b>: two latches in series. The <b>master</b> is enabled while CLK = 1 and accepts J, K; the <b>slave</b> gets the inverted clock and copies the master when CLK goes to 0. The output changes only once, at the <b>falling edge</b>, so the loop is broken. (Weakness: '1s catching' — a short glitch on J or K while CLK = 1 is caught by the master.) IC 7476.",
     "A master–slave D flip-flop = two D latches with opposite enables; it behaves as an edge-triggered D flip-flop.",
     "Race-around affects the JK (and the T, which is a JK with J = K = T) when level-triggered with the toggle input on. The SR has the invalid state instead; the D never toggles, so it simply follows D.")
+ h("Asynchronous inputs: preset and clear")
+ p("Most flip-flops also have <b>PRESET</b> (PR, forces Q = 1) and <b>CLEAR</b> (CLR, forces Q = 0) inputs, usually <b>active-low</b>. They act <b>immediately, without waiting for the clock</b>, and override J, K, D or T. They are used to start a counter at a known state or to reset it early (mod-N counters, see [[co-counters]]). PR = CLR = 0 together is not allowed.")
+ h("Analysis numericals")
+ example("JK flip-flop, Q starts at 0. Inputs at successive clock edges (J, K) = (1,0), (0,0), (1,1), (0,1), (1,1). "
          "Edge 1: set → 1. Edge 2: hold → 1. Edge 3: toggle → 0. Edge 4: reset → 0. Edge 5: toggle → 1. Sequence of Q = <b>1, 1, 0, 0, 1</b>.", "Numerical 1: JK sequence")
+ example("A JK flip-flop has J = Q′ and K = 1. Q = 0: J = 1, K = 1 → toggle → 1. Q = 1: J = 0, K = 1 → reset → 0. So Q goes 0, 1, 0, 1 …: it <b>toggles on every clock</b> — output frequency = f/2. "
          "In the same way, a <b>D flip-flop with D = Q′</b> and a <b>T flip-flop with T = 1</b> divide the clock by 2.", "Numerical 2: feedback")
+ h("Flip-flop conversion (making one type from another)")
+ ol("Write the characteristic table of the <b>required</b> flip-flop (its inputs and Q → Q<sub>n+1</sub>).",
     "For each row, use the <b>excitation table</b> of the <b>available</b> flip-flop to find what its inputs must be.",
     "Simplify each input as a function of the new inputs and Q (K-map), and build that logic in front of the available flip-flop.")
+ example("Make a JK flip-flop from an SR flip-flop. For each (J, K, Q) find Q<sub>n+1</sub> = JQ′ + K′Q, then S, R from the SR excitation table:<br>"
          "J K Q → Q<sub>n+1</sub>, S R: 000 → 0, 0x; 001 → 1, x0; 010 → 0, 0x; 011 → 0, 01; 100 → 1, 10; 101 → 1, x0; 110 → 1, 10; 111 → 0, 01.<br>"
          "S = 1 at JKQ = 100, 110 (x at 001, 101) → <b>S = JQ′</b>. R = 1 at 011, 111 (x at 000, 010) → <b>R = KQ</b>. "
          "So feed S = J·Q′ and R = K·Q (two AND gates). S and R can never both be 1, so the invalid case is gone.", "Worked example: SR → JK")
+ table(["Want", "Have", "Connect"],
  ["T", "JK", "<b>J = K = T</b>"],
  ["D", "JK", "<b>J = D, K = D′</b>"],
  ["SR", "JK", "J = S, K = R"],
  ["D", "SR", "<b>S = D, R = D′</b>"],
  ["JK", "SR", "<b>S = JQ′, R = KQ</b>"],
  ["T", "SR", "S = TQ′, R = TQ"],
  ["T", "D", "<b>D = T ⊕ Q</b> (one XOR gate)"],
  ["JK", "D", "<b>D = JQ′ + K′Q</b>"],
  ["SR", "D", "D = S + R′Q"],
  ["D", "T", "<b>T = D ⊕ Q</b>"],
  ["JK", "T", "T = JQ′ + KQ"],
  ["SR", "T", "T = SQ′ + RQ"])
+ p("Every row above was checked by trying all input and state combinations.")
+ h("Timing: setup time, hold time, clock-to-Q and maximum clock frequency")
+ table(["Parameter", "Meaning"],
  ["<b>Setup time</b> t<sub>su</sub>", "Input must be <b>stable before</b> the clock edge for at least this long"],
  ["<b>Hold time</b> t<sub>h</sub>", "Input must <b>stay stable after</b> the clock edge for at least this long"],
  ["<b>Clock-to-Q</b> t<sub>cq</sub> (t<sub>pd</sub> of the FF)", "Time from the clock edge until Q changes"],
  ["Clock skew", "Difference in arrival time of the clock at two flip-flops"])
+ p("In a synchronous circuit (flip-flop → logic → flip-flop) the data launched at one edge must arrive before the next edge:")
+ code("""T_min = t_cq + t_comb(max) + t_setup   (+ clock skew, if it works against you)
f_max = 1 / T_min
Hold check: t_cq + t_comb(min) >= t_hold""")
+ example("t<sub>cq</sub> = 2 ns, longest combinational path = 6 ns, setup = 1.5 ns. T<sub>min</sub> = 2 + 6 + 1.5 = <b>9.5 ns</b>; f<sub>max</sub> = 1 / 9.5 ns ≈ <b>105.3 MHz</b>. "
          "With t<sub>cq</sub> = 3, logic = 10, setup = 2 and 1 ns of harmful skew: T<sub>min</sub> = 16 ns → f<sub>max</sub> = <b>62.5 MHz</b>.", "Numerical 3: maximum clock frequency")
+ example("Shortest path: t<sub>cq</sub> = 1 ns + logic 0.5 ns = 1.5 ns, but hold time = 2 ns. 1.5 &lt; 2 → <b>hold violation</b>: the new data arrives so fast it corrupts the value being captured. A slower clock does <b>not</b> fix it; adding delay (buffers) to the short path does.", "Numerical 4: hold check")
+ trap("JK with J = K = 1 <b>toggles</b> (not invalid). SR with S = R = 1 is invalid. The D flip-flop is the 'delay' flip-flop (output = input delayed by one clock); T is the 'toggle' flip-flop. Race-around is cured by <b>master–slave or edge triggering</b>, and it needs t<sub>p</sub> &gt; t<sub>pd</sub> to occur.")
+ trap("Do not mix up the tables: the characteristic table goes <b>inputs → next state</b>; the excitation table goes <b>present → next state ⇒ inputs</b>. Counter design uses the excitation table.")
+ key("SR: Q+ = S + R′Q (SR = 0). JK: <b>Q+ = JQ′ + K′Q</b>, 11 toggles. D: Q+ = D. T: Q+ = T ⊕ Q. Excitation JK: 0→0 = 0x, 0→1 = 1x, 1→0 = x1, 1→1 = x0; SR: 0x, 10, 01, x0; T = Q ⊕ Q+. "
      "Race-around: level-triggered JK, J = K = 1, t<sub>p</sub> &gt; t<sub>pd</sub>; fix with master–slave (output at falling edge) or edge triggering (or t<sub>p</sub> &lt; t<sub>pd</sub> &lt; T). Preset/clear are asynchronous, usually active-low. "
      "Conversions: JK→T: J = K = T; JK→D: J = D, K = D′; SR→D: S = D, R = D′; SR→JK: S = JQ′, R = KQ; D→T: D = T⊕Q; D→JK: D = JQ′ + K′Q; T→D: T = D⊕Q. "
      "T<sub>min</sub> = t<sub>cq</sub> + t<sub>comb</sub> + t<sub>setup</sub>; f<sub>max</sub> = 1/T<sub>min</sub>; hold: t<sub>cq</sub> + t<sub>comb,min</sub> ≥ t<sub>h</sub>.", "Most likely to be asked")
)),

S("co-counters", "Counters: Ripple, Synchronous, Mod-N, Ring and Johnson", (
plain("A <b>counter</b> is a group of flip-flops that steps through a fixed sequence of states, one step per clock pulse. The number of different states it goes through before repeating is its <b>modulus</b> (mod). A counter made of <b>n flip-flops</b> can have at most <b>2<sup>n</sup></b> states, so a 3-bit binary counter is mod-8 (0 to 7). Counters count events, divide frequencies, generate timing signals and address memory.",
      "In a <b>ripple</b> (asynchronous) counter only the first flip-flop gets the clock; each next flip-flop is clocked by the output of the one before. In a <b>synchronous</b> counter all flip-flops share the same clock, so they change together.",
      analogy="A ripple counter is like the odometer of an old car: the units wheel turns, and only when it rolls over from 9 to 0 does it kick the tens wheel, which then kicks the hundreds wheel — the change ripples along with a delay. A synchronous counter is a digital stopwatch: every digit updates at the same tick.")
+ h("Asynchronous (ripple) counter")
+ ul("Each stage is a T flip-flop with T = 1 (or a JK with J = K = 1), so it <b>toggles</b> on each active clock edge and divides the frequency by 2.",
     "Clock goes to the LSB flip-flop only; the output of stage i drives the clock of stage i + 1.",
     "<b>n flip-flops → mod 2<sup>n</sup></b>; last output frequency = f / 2<sup>n</sup>.",
     "Simple and cheap, but <b>slow</b>: the delays add up stage by stage, and while the change ripples the outputs briefly show <b>wrong intermediate states</b> (for example 0111 → 0110 → 0100 → 0000 → 1000 on the way from 7 to 8). Decoding these outputs with gates gives glitches ([[co-comb-hazards]]).")
+ RIPPLE_SVG
+ h("Up or down? It depends on the edge and the output used")
+ table(["Flip-flops triggered on", "Next clock taken from Q", "Next clock taken from Q′"],
  ["<b>Negative (falling) edge</b>", "<b>UP</b> counter", "DOWN counter"],
  ["<b>Positive (rising) edge</b>", "DOWN counter", "<b>UP</b> counter"])
+ p("(Checked by simulation: a 3-bit negative-edge counter clocked from Q counts 0, 1, 2, … 7, 0; clocked from Q′ it counts 7, 6, … 0.) An up/down ripple counter uses a MUX or AND-OR gates to choose Q or Q′ for each next stage.")
+ h("Maximum clock frequency")
+ table(["Counter", "Worst-case settling time", "f<sub>max</sub>"],
  ["n-bit ripple", "<b>n × t<sub>pd</sub></b> (every stage toggles in turn)", "<b>1 / (n·t<sub>pd</sub>)</b>"],
  ["Ripple, with a strobe/decoding time t<sub>s</sub>", "n·t<sub>pd</sub> + t<sub>s</sub>", "1 / (n·t<sub>pd</sub> + t<sub>s</sub>)"],
  ["n-bit synchronous (parallel AND gates)", "t<sub>pd</sub>(FF) + t<sub>AND</sub>", "<b>1 / (t<sub>pd</sub> + t<sub>AND</sub>)</b> — independent of n"])
+ example("4-bit ripple counter, each flip-flop t<sub>pd</sub> = 50 ns. Total delay = 4 × 50 = <b>200 ns</b>; f<sub>max</sub> = 1 / 200 ns = <b>5 MHz</b>.", "Numerical 1: ripple f<sub>max</sub>")
+ example("8-bit ripple counter, t<sub>pd</sub> = 10 ns: 80 ns → f<sub>max</sub> = <b>12.5 MHz</b>. A 4-bit ripple counter with t<sub>pd</sub> = 25 ns whose outputs are strobed by a gate needing 10 ns: 4 × 25 + 10 = 110 ns → <b>≈ 9.09 MHz</b>.", "Numerical 2: more ripple cases")
+ example("Flip-flop t<sub>pd</sub> = 20 ns, AND gate 10 ns, 4 bits. Synchronous: 20 + 10 = 30 ns → <b>33.3 MHz</b>. Ripple: 4 × 20 = 80 ns → <b>12.5 MHz</b>. The synchronous counter is faster and its speed does not fall as bits are added.", "Numerical 3: synchronous vs ripple")
+ h("Synchronous binary counter")
+ ul("All flip-flops get the same clock. A bit must toggle when <b>all lower bits are 1</b>: <b>T0 = 1, T1 = Q0, T2 = Q0Q1, T3 = Q0Q1Q2</b> (with JK: J = K = the same expressions).",
     "Up/down synchronous counter with mode M (1 = up): T<sub>i</sub> = M·(Q0…Q<sub>i−1</sub>) + M′·(Q0′…Q<sub>i−1</sub>′). ICs: 74161/74163 (4-bit binary), 74160 (decade), 74190/74191 and 74192/74193 (up/down).",
     "Advantages: no ripple delay, no false intermediate states, higher speed. Cost: more gates.")
+ table(["", "Asynchronous (ripple)", "Synchronous"],
  ["Clock", "Only to the first flip-flop", "To all flip-flops"],
  ["Speed", "Slow; delay = n·t<sub>pd</sub>", "Fast; delay = t<sub>pd</sub> + gate delay"],
  ["Glitches / false states", "Yes, while rippling", "No"],
  ["Hardware", "Fewest gates", "Extra AND gates"],
  ["Design of any sequence", "Hard (mostly binary or mod-N by reset)", "Easy with excitation tables"])
+ h("Number of flip-flops and frequency division")
+ ul("Minimum flip-flops for a mod-N counter = <b>⌈log<sub>2</sub> N⌉</b>. Mod-10 → 4; mod-6 → 3; mod-60 → 6; mod-100 → 7.",
     "Unused states = 2<sup>n</sup> − N (mod-10 with 4 flip-flops: 6 unused, 1010 to 1111).",
     "Output frequency of a mod-N counter = <b>f / N</b>. Counters in cascade multiply: mod-M followed by mod-N = <b>mod M × N</b>.",
     "Count after k pulses = (start + k) mod N.")
+ example("A 10 MHz clock into a 4-bit binary counter: the MSB output = 10 MHz / 16 = <b>625 kHz</b>. A 1 MHz clock into a decade (mod-10) counter: <b>100 kHz</b>. "
          "Counters mod-5, mod-8 and mod-10 in cascade: modulus = 5 × 8 × 10 = <b>400</b>; a 2 MHz input gives 2 MHz / 400 = <b>5 kHz</b>.", "Numerical 4: frequency division")
+ example("A 5-bit ripple counter starts at 0. After 100 clock pulses it shows 100 mod 32 = <b>4</b> (00100). A decade counter showing 7 receives 25 pulses: (7 + 25) mod 10 = <b>2</b>.", "Numerical 5: count after k pulses")
+ example("A 'seconds' display: a mod-10 counter followed by a mod-6 counter is a <b>mod-60</b> counter. From a 50 Hz mains signal, a ÷50 counter (mod-5 × mod-10) makes 1 Hz, then mod-60 makes 1 pulse per minute.", "Numerical 6: digital clock")
+ h("Mod-N ripple counter by resetting (clear logic)")
+ p("Take an n-bit ripple counter and <b>clear all flip-flops the moment the count reaches N</b>. Feed the bits that are 1 in N into a NAND gate whose output drives the active-low CLR inputs.")
+ table(["Counter", "Flip-flops", "Reset at (binary)", "NAND inputs"],
  ["Mod-5", "3", "101", "Q2, Q0"],
  ["Mod-6", "3", "110", "Q2, Q1"],
  ["<b>Mod-10 (decade, BCD)</b>", "4", "1010", "<b>Q3, Q1</b>"],
  ["Mod-12", "4", "1100", "Q3, Q2"])
+ ul("The counter does reach state N, but only for a few nanoseconds before it clears — a brief false state (a glitch).",
     "ICs: <b>7490</b> decade counter (÷2 and ÷5 sections), <b>7493</b> 4-bit binary (÷2 and ÷8), <b>7492</b> divide-by-12 (÷2 and ÷6).")
+ h("Designing a synchronous counter (any sequence)")
+ ol("Decide the number of flip-flops (⌈log<sub>2</sub> N⌉) and write the state table: present state → next state.",
     "Using the <b>excitation table</b> of the chosen flip-flop ([[co-ff]]), write the required inputs for each flip-flop in each row.",
     "Treat unused states as <b>don't cares</b> and simplify each input with a K-map.",
     "Check what the unused states do: if each reaches the main sequence, the counter is <b>self-starting</b>; if some unused states loop among themselves, the counter can get stuck (<b>lock-out</b>).")
+ example("Mod-5 synchronous counter 000 → 001 → 010 → 011 → 100 → 000 with JK flip-flops (Q2Q1Q0; 101, 110, 111 are don't cares). "
          "Q0 changes 0→1 at 000, 010; 1→0 at 001, 011; stays 0 at 100 → <b>J0 = Q2′, K0 = 1</b>. "
          "Q1 changes 0→1 at 001; 1→0 at 011; holds at 000, 010, 100 → <b>J1 = Q0, K1 = Q0</b>. "
          "Q2 changes 0→1 only at 011; 1→0 at 100 → <b>J2 = Q1Q0, K2 = 1</b>. "
          "Unused states: 101 → 010, 110 → 010, 111 → 000 — all return to the sequence, so it is <b>self-starting</b>. (Verified by simulation.)", "Worked example 1: mod-5 counter design")
+ example("Synchronous BCD (decade) counter with JK flip-flops (Q3 = MSB): <b>J0 = K0 = 1; J1 = Q3′Q0, K1 = Q0; J2 = K2 = Q1Q0; J3 = Q2Q1Q0, K3 = Q0</b>. "
          "It counts 0 → 9 → 0. Its unused states lead back: 10 → 11 → 4, 12 → 13 → 4, 14 → 15 → 0, so it is self-starting.", "Worked example 2: decade counter")
+ h("Finding the sequence of a given counter (analysis)")
+ example("Three T flip-flops, all on one clock, with <b>T0 = 1, T1 = Q0, T2 = Q1</b> (note: not Q1Q0). Start at Q2Q1Q0 = 000. "
          "000: T = (0, 0, 1) → <b>001</b>. 001: T = (0, 1, 1) → <b>010</b>. 010: T = (1, 0, 1) → <b>111</b>. 111: T = (1, 1, 1) → <b>000</b>. "
          "Sequence 0, 1, 2, 7, 0 … — a <b>mod-4</b> counter. Method: for each state, find every input, apply the flip-flop rule, get the next state.", "Worked example 3: T flip-flop circuit")
+ example("Two JK flip-flops A and B on a common clock: <b>J<sub>A</sub> = B′, K<sub>A</sub> = 1; J<sub>B</sub> = A, K<sub>B</sub> = 1</b>. Start AB = 00. "
          "00: A gets J=1, K=1 → toggles to 1; B gets J=0, K=1 → 0 → <b>10</b>. 10: A: J=1, K=1 → 0; B: J=1, K=1 → 1 → <b>01</b>. 01: A: J=0, K=1 → 0; B: J=0, K=1 → 0 → <b>00</b>. "
          "Sequence 00 → 10 → 01 → 00: a <b>mod-3</b> counter.", "Worked example 4: JK circuit")
+ h("Ring counter and Johnson counter (shift-register counters)")
+ table(["", "Ring counter", "Johnson (twisted-ring, switch-tail, Möbius) counter"],
  ["Feedback", "Q of the last flip-flop → D of the first", "<b>Q′</b> of the last flip-flop → D of the first"],
  ["States with n flip-flops", "<b>n</b>", "<b>2n</b>"],
  ["Flip-flops for mod-N", "N", "N/2"],
  ["Unused states", "2<sup>n</sup> − n", "2<sup>n</sup> − 2n"],
  ["Start-up", "Must be preset to 1000…0 (one 1)", "Cleared to 000…0"],
  ["Decoding a state", "No gates (one flip-flop is 1 in each state)", "One 2-input AND gate per state"],
  ["Each output's frequency", "f/n, duty cycle 1/n", "f/(2n), duty cycle 50%"],
  ["4-bit sequence", "1000, 0100, 0010, 0001", "0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001"])
+ ul("Neither is self-starting by default: a 4-bit Johnson counter that wakes up in an unused state (for example 0100) cycles through the other 8 unused states (0100 → 1010 → 1101 → 0110 → 1011 → 0101 → 0010 → 1001 → 0100) and never returns — <b>lock-out</b>. Extra correction logic fixes this.",
     "Uses: ring — sequence generators, stepper-motor control, one-hot state machines; Johnson — multi-phase clocks, divide-by-2n with 50% duty cycle.")
+ example("Mod-10 counter: binary counter needs ⌈log<sub>2</sub> 10⌉ = <b>4</b> flip-flops; Johnson needs 10/2 = <b>5</b>; ring needs <b>10</b>. "
          "A 12 MHz clock drives a 4-bit ring counter: each output runs at 12/4 = <b>3 MHz</b>. A 4-bit Johnson counter: 12/8 = <b>1.5 MHz</b>. "
          "A 5-bit Johnson counter has 10 states and 2<sup>5</sup> − 10 = <b>22</b> unused states; a 5-bit ring has 5 states and 27 unused.", "Numerical 7: ring and Johnson")
+ trap("Johnson counter with n flip-flops = <b>2n</b> states; ring counter = <b>n</b> states; binary counter = 2<sup>n</sup> states. For mod-N: binary needs ⌈log<sub>2</sub>N⌉, Johnson N/2, ring N flip-flops.")
+ trap("Ripple counter f<sub>max</sub> uses <b>n × t<sub>pd</sub></b>; a synchronous counter uses <b>one</b> flip-flop delay + one gate delay. Do not multiply by n for a synchronous counter.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-seq">PYQs on sequential circuits</a>.')
+ key("n flip-flops → max mod 2<sup>n</sup>; mod-N needs ⌈log<sub>2</sub>N⌉ FFs; output f/N; cascaded counters multiply (mod-10 × mod-6 = mod-60). Ripple: clock to first FF only, f<sub>max</sub> = 1/(n·t<sub>pd</sub>), false intermediate states; neg-edge + Q = up, neg-edge + Q′ = down (reverse for pos-edge). "
      "Synchronous: common clock, T<sub>i</sub> = AND of lower Qs, f<sub>max</sub> = 1/(t<sub>pd</sub> + t<sub>gate</sub>). Mod-N ripple by clear: decade resets at 1010 (NAND of Q3, Q1). 7490 = decade, 7493 = 4-bit binary. "
      "Ring: n states, needs preset, no decoding gates. Johnson: Q′ fed back, 2n states, 2-input AND decoding, 50% duty; both can lock out. Self-starting = all unused states lead into the main cycle.", "Most likely to be asked")
)),

S("co-registers", "Registers and Shift Registers", (
plain("A <b>register</b> is a group of flip-flops that stores a binary word — <b>n flip-flops store n bits</b>. A <b>shift register</b> can also move its bits one place left or right at every clock pulse. Data can enter one bit at a time (<b>serial</b>) or all bits at once (<b>parallel</b>), and leave the same two ways, which gives four basic types.",
      analogy="A shift register is a queue of people passing buckets along a line: at each whistle (clock) every person hands their bucket to the next one. Filling the line one bucket at a time from one end is 'serial in'; everyone receiving a bucket at the same whistle is 'parallel in'.")
+ h("The four types")
+ table(["Type", "Data in", "Data out", "Clock pulses for n bits", "Use"],
  ["<b>SISO</b> (serial in, serial out)", "1 bit per clock", "1 bit per clock", "n to load; the first bit reaches the output after n; n − 1 more to see all (2n − 1 total)", "Time delay line"],
  ["<b>SIPO</b> (serial in, parallel out)", "1 bit per clock", "All bits at once", "n", "<b>Serial-to-parallel</b> (receiver of a UART)"],
  ["<b>PISO</b> (parallel in, serial out)", "All bits at once", "1 bit per clock", "1 to load + n − 1 to shift out", "<b>Parallel-to-serial</b> (transmitter)"],
  ["<b>PIPO</b> (parallel in, parallel out)", "All bits at once", "All bits at once", "<b>1</b>", "Storage/buffer register"])
+ note("Books differ on SISO counting: to load n bits takes <b>n</b> pulses in every book; to <b>read</b> them all out, some count n − 1 more pulses (the first bit is already at the output, total 2n − 1) and some count n more (until the register is empty, total 2n). These notes use n to load and n − 1 more to read; check the options in the question.")
+ ul("ICs: 7491 (8-bit SISO), <b>74164</b> (8-bit SIPO), <b>74165</b> (8-bit PISO), 74195 (4-bit parallel-access), <b>74194</b> (4-bit universal).",
     "Shifting an unsigned binary number <b>left</b> by one place <b>multiplies by 2</b>; shifting <b>right divides by 2</b> (dropping the remainder). An <b>arithmetic</b> right shift copies the sign bit so negative numbers stay negative ([[co-arith]]).",
     "A <b>rotate</b> (circular shift) feeds the bit leaving one end back in at the other end.")
+ example("4-bit SISO (shift right), cleared to 0000, serial input bits 1, 0, 1, 1 (first bit first). "
          "Clock 1: <b>1000</b>. Clock 2: <b>0100</b>. Clock 3: <b>1010</b>. Clock 4: <b>1101</b>. After 4 pulses the first bit (1) has reached the rightmost flip-flop (the serial output).", "Worked example 1: shifting in")
+ example("Register holds 1011. Shift right three times with serial input 0: <b>0101 → 0010 → 0001</b>. "
          "Rotate right once: 1011 → <b>1101</b>; rotate left once: 1011 → <b>0111</b>. Shift left of 00110 (6) gives 01100 (12).", "Worked example 2: shift and rotate")
+ example("8-bit SISO with a 1 MHz clock (1 µs per pulse). Loading 8 bits serially: 8 × 1 µs = <b>8 µs</b>. Reading them all out serially needs 7 more pulses: <b>7 µs</b> (total 15 µs; 16 µs if the register must be completely emptied). "
          "The same 8 bits in a PIPO register load in <b>1 µs</b> (one pulse).", "Numerical 1: shift time")
+ example("A 16-stage SISO register clocked at 2 MHz (period 0.5 µs) used as a delay line: each bit leaves 16 periods after it enters → delay = 16 × 0.5 µs = <b>8 µs</b>. To get a 20 µs delay at 2 MHz you need 20 / 0.5 = <b>40</b> stages.", "Numerical 2: delay line")
+ example("Sending a 32-bit word: serially at 10 Mbit/s (100 ns per bit) takes 32 × 100 ns = <b>3.2 µs</b>; in parallel over 32 wires with one 100 ns clock it takes <b>0.1 µs</b>. Serial uses 1 data wire instead of 32.", "Numerical 3: serial vs parallel transfer")
+ h("Bidirectional and universal shift registers")
+ ul("<b>Bidirectional</b> shift register: a mode line chooses shift left or shift right (each flip-flop's D comes from a 2:1 MUX choosing its left or right neighbour).",
     "<b>Universal shift register</b> (Mano; IC 74194): can <b>hold, shift right, shift left and parallel load</b>. Each stage = one D flip-flop + one <b>4:1 MUX</b> ([[co-mux]]). A 4-bit universal shift register = 4 flip-flops + 4 MUXes.")
+ table(["S1", "S0", "Operation (74194)"],
  ["0", "0", "No change (hold)"],
  ["0", "1", "Shift right"],
  ["1", "0", "Shift left"],
  ["1", "1", "Parallel load"])
+ h("Shift-register counters and LFSR")
+ ul("<b>Ring counter</b> and <b>Johnson counter</b> are shift registers with feedback (see [[co-counters]]).",
     "<b>LFSR</b> (linear feedback shift register): the input bit is the XOR of some flip-flop outputs (taps). With the right taps an n-bit LFSR runs through <b>2<sup>n</sup> − 1</b> states (all except 000…0, which locks it). Uses: pseudo-random number generation, <b>CRC</b> calculation, scramblers, built-in self-test.")
+ example("3-bit LFSR Q2Q1Q0, shifting right, new Q2 = Q1 ⊕ Q0. From 100: 100 → 010 → 101 → 110 → 111 → 011 → 001 → back to 100. That is <b>7 = 2<sup>3</sup> − 1</b> states (maximal length). A 4-bit LFSR with suitable taps gives 15.", "Worked example 3: LFSR")
+ trap("A <b>PIPO</b> register needs only <b>one</b> clock pulse to load all n bits; SIPO and SISO need <b>n</b>. SIPO = serial-to-parallel (a receiver); PISO = parallel-to-serial (a transmitter) — easy to swap by mistake.")
+ key("n-bit register = n flip-flops (usually D). SISO: n pulses to load, 2n − 1 to read all out (some books 2n); SIPO: n (serial-to-parallel); PISO: 1 load + shifts (parallel-to-serial); PIPO: 1 pulse. Shift left = ×2, right = ÷2. "
      "Delay of an n-stage SISO = n × clock period. Universal shift register (74194): S1S0 = 00 hold, 01 right, 10 left, 11 load; built from D FFs + 4:1 MUXes. LFSR: 2<sup>n</sup> − 1 states, used for CRC and random numbers. Ring and Johnson counters are shift registers with feedback.", "Most likely to be asked")
)),

S("co-fsm", "Finite State Machines: Mealy vs Moore and Sequence Detectors", (
plain("A <b>finite state machine (FSM)</b> is the general model of a synchronous sequential circuit. It has a finite set of <b>states</b> (stored in flip-flops), <b>inputs</b>, <b>outputs</b>, a rule for the <b>next state</b> (next state = f(present state, input)) and a rule for the <b>output</b>. Every counter and every controller in a CPU is an FSM.",
      "There are two kinds. In a <b>Moore machine</b> the output depends <b>only on the present state</b>. In a <b>Mealy machine</b> the output depends on the <b>present state and the present input</b>.",
      analogy="A Moore machine is a traffic light: its colour depends only on which phase it is in. A Mealy machine is a vending machine's 'return change' lamp: it reacts to the coin you are inserting right now as well as how much you had already put in.")
+ h("Mealy vs Moore")
+ table(["", "Mealy", "Moore"],
  ["Output depends on", "Present state <b>and</b> present input", "Present state <b>only</b>"],
  ["Where output is written", "On the arrows (input/output, for example 1/0)", "Inside the state circle (S/output)"],
  ["Number of states", "Fewer (usually)", "More (often one extra, for example a 'detected' state)"],
  ["Output timing", "Reacts in the <b>same</b> clock cycle as the input", "Changes only after the next clock edge (one cycle later)"],
  ["Glitches", "Output can glitch if the input glitches (it is connected through logic)", "Output is stable for a whole clock period (synchronised)"],
  ["Conversion", "Mealy → Moore: states may increase (up to states × outputs)", "Moore → Mealy: same number of states (or fewer)"])
+ h("Design steps for a synchronous sequential circuit")
+ ol("Understand the problem and draw the <b>state diagram</b>.",
     "Make the <b>state table</b> (present state, input → next state, output).",
     "<b>State reduction</b>: merge equivalent states.",
     "<b>State assignment</b>: give each state a binary code. Flip-flops needed = ⌈log<sub>2</sub>(number of states)⌉ (binary or Gray code); <b>one-hot</b> uses one flip-flop per state (more flip-flops, simpler logic — common in FPGAs).",
     "Choose the flip-flop type and write the <b>excitation table</b> ([[co-ff]]).",
     "Simplify the flip-flop input equations and the output equation with K-maps (unused codes are don't cares), then draw the circuit.")
+ h("Sequence detector: detect 101 in a serial input")
+ p("The input x arrives one bit per clock. The output z should be 1 when the last three bits were 1, 0, 1. <b>Overlapping</b> means the end of one match can start the next (in 10101 the pattern is found twice); <b>non-overlapping</b> means after a match we start again from scratch (10101 contains one match, then '01' is not enough).")
+ FSM_SVG
+ table(["Present state", "x = 0: next / z", "x = 1: next / z"],
  ["S0 (nothing useful)", "S0 / 0", "S1 / 0"],
  ["S1 (seen 1)", "S2 / 0", "S1 / 0"],
  ["S2 (seen 10)", "S0 / 0", "<b>S1 / 1</b> (overlapping); S0 / 1 for non-overlapping"])
+ example("Assign S0 = 00, S1 = 01, S2 = 10 (code 11 unused, a don't care), use D flip-flops Q1Q0. From the table: "
          "Q0 is 1 in the next state exactly when x = 1 → <b>D0 = x</b>. Q1 is 1 in the next state only from S1 with x = 0 → <b>D1 = Q0·x′</b>. Output 1 only in S2 with x = 1 → <b>z = Q1·x</b> (it uses the input, so it is Mealy). "
          "Hardware: 2 D flip-flops, 2 AND gates and an inverter.", "Worked example 1: the 101 Mealy detector as a circuit")
+ example("Input 1 0 1 0 1 (one bit per clock). Overlapping detectors (Mealy and Moore) give z = 0 0 1 0 1 — <b>two</b> detections. A non-overlapping detector gives 0 0 1 0 0 — <b>one</b>. "
          "For input 0 1 0 1 1 0 1 all versions give 0 0 0 1 0 0 1 (two detections, which do not overlap). The Mealy 1 appears while the last bit is on the input; the Moore 1 appears in the next clock period, when the machine is in S3. (Traced by simulation.)", "Worked example 2: tracing the detector")
+ table(["Sequence length k", "Minimum states (Mealy)", "Minimum states (Moore)"],
  ["k (for example 101 → k = 3)", "<b>k</b>", "<b>k + 1</b>"],
  ["1011 (k = 4)", "4", "5"],
  ["11011 (k = 5)", "5", "6"])
+ p("This holds for both overlapping and non-overlapping detectors (they differ only in where the arrows go after a match). Flip-flops needed = ⌈log<sub>2</sub>(states)⌉: a 1011 Moore detector has 5 states → 3 flip-flops; the Mealy one has 4 → 2 flip-flops.")
+ h("Other classic FSMs")
+ example("Read a binary number MSB first and output 1 if the number so far is <b>divisible by 3</b>. State = remainder r (0, 1, 2). Reading bit x makes the number 2N + x, so the next remainder = (2r + x) mod 3. "
          "Table: r = 0: x=0 → 0, x=1 → 1. r = 1: x=0 → 2, x=1 → 0. r = 2: x=0 → 1, x=1 → 2. <b>3 states</b> (2 flip-flops); output 1 in state 0 (Moore). "
          "Trace 1101 (13): 1 → 0 → 0 → <b>1</b> (13 mod 3 = 1, not divisible). Trace 1111 (15): 1 → 0 → 1 → <b>0</b> (divisible). In general 'divisible by n' needs n states.", "Worked example 3: divisible-by-3 machine")
+ ul("Parity checker (is the number of 1s so far even?): <b>2 states</b>.",
     "A mod-N counter is an FSM with N states and no input (or just an enable).",
     "A serial adder is a Mealy machine with 2 states (carry 0, carry 1).")
+ h("State reduction (equivalent states)")
+ p("Two states are <b>equivalent</b> when, for every input, they give the <b>same output</b> and go to the <b>same (or equivalent) next states</b>. Merge them and redirect arrows. Fewer states may mean fewer flip-flops and gates.")
+ example("Mano's table (x = 0 / x = 1; next state and output):<br>"
          "a: a, b / 0, 0 · b: c, d / 0, 0 · c: a, d / 0, 0 · d: e, f / 0, 1 · e: a, f / 0, 1 · f: g, f / 0, 1 · g: a, f / 0, 1.<br>"
          "e and g have identical rows (a, f / 0, 1) → <b>g = e</b>; remove g and change f's next state to e. Now d (e, f / 0, 1) and f (e, f / 0, 1) are identical → <b>f = d</b>. "
          "Result: 7 states → <b>5 states</b> (a, b, c, d, e) — still 3 flip-flops, but more don't cares, so simpler logic. (Checked by partition refinement.)", "Worked example 4: state reduction")
+ trap("In a Moore state diagram the output is <b>inside the circle</b>; in a Mealy diagram it is <b>on the arrow</b> after the slash (x/z). A Moore machine usually needs <b>one more state</b> than the equivalent Mealy machine, and its output comes <b>one clock later</b>.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-seq">PYQs on sequential circuits</a>.')
+ key("FSM = states + next-state function + output function. Moore: output = f(state), written in the state, synchronous, more states. Mealy: output = f(state, input), on arrows, fewer states, reacts in the same cycle, can glitch. Mealy → Moore may add states; Moore → Mealy keeps the count. "
      "Sequence detector of length k: Mealy k states, Moore k + 1 (101: 3 vs 4; 1011: 4 vs 5). 101 Mealy with D FFs: D0 = x, D1 = Q0x′, z = Q1x. Overlapping vs non-overlapping changes only the arrow after a match. "
      "FFs = ⌈log<sub>2</sub> states⌉ (one-hot: one per state). Equivalent states = same outputs and equivalent next states → merge. Divisible-by-n detector: n states.", "Most likely to be asked")
)),

S("co-memdevices", "Memory Devices: ROM, RAM, PLDs and Memory Chip Expansion", (
plain("Memory chips store many words, each with an <b>address</b>. A chip with <b>k address lines</b> and <b>n data lines</b> holds <b>2<sup>k</sup> words of n bits</b>, written <b>2<sup>k</sup> × n</b>. <b>ROM</b> (read-only memory) keeps its contents without power (<b>non-volatile</b>); <b>RAM</b> (random-access memory) can be read and written but loses its contents when power is off (<b>volatile</b>).",
      "<b>Programmable logic devices</b> (PLA, PAL, CPLD, FPGA) are chips whose internal connections the user programs to make any logic circuit. When one chip is too small, several chips are joined (<b>memory expansion</b>) — a favourite numerical.",
      analogy="A memory chip is a building of numbered lockers. The address is the locker number, the data lines are the width of each locker. ROM lockers were filled at the factory and are sealed; RAM lockers you can open and refill, but a power cut empties them. Joining chips is like putting more buildings side by side (wider lockers) or one behind the other (more lockers), with a security desk (the decoder) sending you to the right building.")
+ h("ROM and its family")
+ table(["Type", "Programmed by", "Erasing", "Notes"],
  ["<b>Mask ROM</b>", "Manufacturer, during fabrication", "Cannot be erased", "Cheapest in huge volumes"],
  ["<b>PROM</b>", "User, once (blows fuses / antifuses)", "Cannot be erased (<b>one-time programmable</b>, OTP)", "Programmed with a PROM programmer"],
  ["<b>EPROM</b> (UV-EPROM)", "User, electrically", "<b>Ultraviolet light</b> through a quartz window, whole chip, about 15–20 minutes", "Must be removed from the circuit to erase"],
  ["<b>EEPROM</b> (E²PROM)", "User, electrically, in the circuit", "<b>Electrically, byte by byte</b>", "Slow writes; limited write cycles (about 10<sup>5</sup>–10<sup>6</sup>); stores settings"],
  ["<b>Flash</b>", "User, electrically, in the circuit", "<b>Electrically, in blocks</b> (sectors), fast", "NAND flash: dense, page access — SSDs, pen drives, memory cards. NOR flash: byte read, execute-in-place — firmware/BIOS"])
+ ul("A ROM is a combinational circuit: inside it is a <b>k : 2<sup>k</sup> decoder</b> (fixed AND array giving every minterm) followed by <b>n OR gates</b> (the programmable OR array). A 2<sup>k</sup> × n ROM has 2<sup>k</sup> × n programmable connections. Example: a 32 × 8 ROM = 5 address inputs, a 5 : 32 decoder, 8 OR gates, 32 × 8 = <b>256</b> connections.",
     "So <b>any</b> set of n functions of k variables fits in a 2<sup>k</sup> × n ROM (store the truth table).")
+ example("Size of ROM needed: a <b>4-bit × 4-bit multiplier</b> has 8 input bits and an 8-bit product → 2<sup>8</sup> × 8 = 256 × 8 = <b>2048 bits</b>. A <b>BCD-to-7-segment</b> converter: 4 inputs, 7 outputs → 16 × 7 = <b>112 bits</b>. A <b>full adder</b>: 3 inputs, 2 outputs → <b>8 × 2</b>.", "Numerical 1: ROM size for a function")
+ h("RAM: SRAM vs DRAM")
+ table(["", "SRAM (static)", "DRAM (dynamic)"],
  ["Stores a bit in", "A <b>flip-flop</b> (latch) — usually <b>6 transistors</b> (6T)", "A <b>capacitor</b> + <b>1 transistor</b> (1T1C)"],
  ["Refresh", "<b>Not needed</b> while powered", "<b>Needed</b> (charge leaks; every row refreshed every few ms, typically 64 ms)"],
  ["Speed", "<b>Faster</b>", "Slower"],
  ["Density / cost per bit", "Low density, <b>costly</b>", "<b>High density, cheap</b>"],
  ["Power", "Low when idle", "Refresh uses power"],
  ["Used for", "<b>Cache memory</b>, register files ([[co-cachemap]])", "<b>Main memory</b> ([[co-mainmem]])"],
  ["Addressing", "Full address at once", "Row and column addresses <b>multiplexed</b> on the same pins (RAS, CAS) — halves the address pins"])
+ ul("Both are volatile. Types of DRAM: SDRAM (synchronous with the bus clock), DDR SDRAM (transfers on both clock edges; DDR2, DDR3, DDR4, DDR5), LPDDR (low power, phones).",
     "Non-volatile RAMs exist (NVRAM, FRAM, MRAM) but are rare in exams.")
+ example("A 4M × 1 DRAM: 4M = 2<sup>22</sup> words → 22 address bits. With row/column multiplexing the chip needs only 22 / 2 = <b>11 address pins</b> (row address first with RAS, then column address with CAS).", "Numerical 2: DRAM address pins")
+ h("Programmable logic devices (PLDs)")
+ table(["Device", "AND array", "OR array", "Notes"],
  ["<b>PROM</b>", "Fixed (full decoder: all minterms)", "<b>Programmable</b>", "Good for full truth tables; wasteful when few minterms are used"],
  ["<b>PLA</b> (programmable logic array)", "<b>Programmable</b>", "<b>Programmable</b>", "Most flexible; product terms can be shared between outputs; slower and costlier"],
  ["<b>PAL</b> (programmable array logic)", "<b>Programmable</b>", "<b>Fixed</b>", "Each output gets a fixed number of product terms; faster, cheaper; very common. GAL = erasable (EEPROM) PAL"],
  ["<b>CPLD</b> (complex PLD)", "Many PAL-like blocks (macrocells) joined by a programmable interconnect", "", "Usually non-volatile (EEPROM/flash), predictable timing, moderate size"],
  ["<b>FPGA</b> (field-programmable gate array)", "Array of configurable logic blocks (CLBs) with <b>look-up tables (LUTs)</b> and flip-flops, programmable routing", "", "Largest capacity; configuration usually in <b>SRAM</b> (volatile, reloaded from flash at power-up). A k-input LUT is a 2<sup>k</sup>-bit memory that can make any k-input function"])
+ ul("PLA size is given as <b>n inputs × k product terms × m outputs</b>. Programmable fuses (Mano) = <b>2n·k</b> (each input and its complement to each AND gate) + <b>k·m</b> (AND outputs to OR gates) + <b>m</b> (output XOR gates for true/complement output).",
     "A PLA with 3 inputs, 4 product terms and 2 outputs: 2·3·4 + 4·2 + 2 = <b>34</b> fuses. A typical PLA with 16 inputs, 48 product terms and 8 outputs: 1536 + 384 + 8 = <b>1928</b> fuses.",
     "To fit a function in a PLA, minimise all outputs together so they <b>share product terms</b>; the number of distinct product terms must not exceed k.")
+ trap("<b>PAL</b> = programmable AND, <b>fixed OR</b>. <b>PROM</b> = fixed AND, programmable OR. <b>PLA</b> = both programmable. (Memory aid: PAL fixes the OR; PROM fixes the AND.)")
+ h("Memory chip organisation")
+ ul("A 2<sup>k</sup> × n chip has <b>k address lines</b> and <b>n data lines</b>, plus control lines: chip select (CS or CE), read/write (R/W or WE), output enable (OE), and power (V<sub>CC</sub>, GND).",
     "Capacity = 2<sup>k</sup> × n bits. 1K = 2<sup>10</sup>, 1M = 2<sup>20</sup>, 1G = 2<sup>30</sup>.",
     "Example: a 32K × 8 chip has log<sub>2</sub>(32K) = <b>15</b> address lines and <b>8</b> data lines; with CS, OE, WE, V<sub>CC</sub> and GND that is 15 + 8 + 3 + 2 = 28 pins.")
+ h("Memory expansion: wider words and more words")
+ table(["Need", "Method", "How"],
  ["<b>More bits per word</b> (width expansion)", "Chips side by side (in parallel)", "All chips get the <b>same address lines and the same chip select</b>; each supplies part of the word"],
  ["<b>More words</b> (depth / word expansion)", "Chips stacked in rows", "Low address bits go to every chip; the <b>high address bits go to a decoder</b> whose outputs drive the chip selects — one row per decoder output"])
+ code("""Chips needed        = (total words x total width) / (chip words x chip width)
Columns (width)     = total width / chip width
Rows (depth)        = total words / chip words
Total address lines = log2(total words)
Lines to each chip  = log2(chip words)
Decoder             = (log2 rows) : rows      (no decoder when rows = 1)""")
+ example("Build a <b>2K × 8</b> memory from <b>1K × 4</b> chips. Chips = (2K × 8)/(1K × 4) = <b>4</b>: 8/4 = 2 columns, 2K/1K = 2 rows. "
          "Address lines = log<sub>2</sub> 2K = <b>11</b>; 10 (A0–A9) go to every chip; 1 (A10) goes to a <b>1 : 2 decoder</b> (or just A10 and its inverse) to choose the row.", "Numerical 3: memory expansion (basic)")
+ example("Build <b>64K × 16</b> from <b>16K × 8</b> chips. Chips = (64K × 16)/(16K × 8) = <b>8</b>, as 4 rows × 2 columns. Address lines = log<sub>2</sub> 64K = <b>16</b>: 14 to each chip, 2 to a <b>2 : 4 decoder</b>.", "Numerical 4")
+ example("Build <b>1M × 8</b> (1 MB) from <b>256K × 1</b> chips. Chips = 2<sup>20</sup> × 8 / (2<sup>18</sup> × 1) = <b>32</b>, as 4 rows × 8 columns. Address lines = <b>20</b>: 18 to each chip, 2 to a <b>2 : 4 decoder</b>.", "Numerical 5")
+ example("Build <b>32K × 8</b> from <b>4K × 4</b> chips: (32K × 8)/(4K × 4) = <b>16</b> chips, 8 rows × 2 columns; 15 address lines: 12 to each chip, 3 to a <b>3 : 8 decoder</b>. "
          "And <b>4K × 16</b> from <b>1K × 8</b>: <b>8</b> chips (4 rows × 2), 12 address lines, 10 to each chip, <b>2 : 4 decoder</b>.", "Numerical 6: two more")
+ example("An 8 KB memory made of four <b>2K × 8</b> chips starts at address 4000H. Each chip covers 2K = 800H addresses: chip 0: <b>4000H–47FFH</b>, chip 1: <b>4800H–4FFFH</b>, chip 2: <b>5000H–57FFH</b>, chip 3: <b>5800H–5FFFH</b>. "
          "A11 and A12 drive the 2 : 4 decoder (on a 16-bit address bus, A15 = 0, A14 = 1 and A13 = 0 must also be checked, through the decoder's enable, to place the block at 4000H).", "Numerical 7: address map")
+ trap("Width expansion needs <b>no decoder</b> (all chips selected together). The decoder size depends only on the number of <b>rows</b>: 4 rows → 2 : 4 decoder, 8 rows → 3 : 8. Count rows from words, columns from bits.")
+ trap("EPROM is erased by <b>UV light</b> (whole chip); EEPROM <b>electrically, byte by byte</b>; flash electrically <b>in blocks</b>. SRAM uses flip-flops and needs no refresh; DRAM uses capacitors and must be refreshed.")
+ note('Real exam questions on this: <a href="cs-pyq.html#p-coa-mem">PYQs on memory</a>.')
+ key("2<sup>k</sup> × n chip: k address lines, n data lines. ROM = decoder (fixed AND) + programmable OR; 2<sup>k</sup> × n ROM holds any n functions of k variables (4×4 multiplier = 256 × 8). Mask ROM → PROM (OTP, fuses) → EPROM (UV erase) → EEPROM (electrical, byte) → flash (electrical, block; NAND = SSD). "
      "SRAM: 6T flip-flop, fast, no refresh, cache. DRAM: 1T1C, refresh, dense, cheap, main memory, RAS/CAS multiplexed address. PROM fixed AND/programmable OR; PAL programmable AND/fixed OR; PLA both programmable (fuses = 2nk + km + m); FPGA = LUTs + flip-flops, SRAM-configured; CPLD = PAL blocks, non-volatile. "
      "Expansion: chips = total bits / chip bits; rows → decoder (log<sub>2</sub> rows : rows); columns share the select; e.g. 2K×8 from 1K×4 = 4 chips, 11 lines, 1:2 decoder; 1M×8 from 256K×1 = 32 chips, 2:4 decoder.", "Most likely to be asked")
)),
]
