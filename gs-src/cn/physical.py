from math import sin, cos, pi

from h import S, plain, key, trap, note, h, p, ul, ol, table, code, example

PART = "Part 2 — Physical Layer"
NAV = "Physical Layer"


# ---------------------------------------------------------------- diagrams

def _sine_svg():
    def wave(shift):
        pts = []
        for x in range(60, 661, 5):
            y = 120 - 70 * sin(2 * pi * (x - 60 - shift) / 300)
            pts.append(f"{x} {y:.1f}")
        return "M" + "L".join(pts)
    return f"""<figure class="diagram">
<svg viewBox="0 0 760 250" role="img" aria-label="A sine wave drawn over two cycles, with the peak amplitude, one period and a second copy of the wave shifted by a quarter cycle to show phase">
  <path class="d-line" d="M50 120H690"/><path class="d-arrow" d="M694 120l-8-4v8z"/>
  <text class="d-sub" x="700" y="124">time</text>
  <path class="d-dash" d="{wave(75)}"/>
  <path class="d-line-accent" d="{wave(0)}"/>
  <path class="d-line" d="M135 120V54"/><path class="d-arrow" d="M135 50l-4 8h8z"/>
  <text class="d-label" x="142" y="32">peak amplitude A</text>
  <path class="d-line" d="M60 205H360"/><path class="d-line" d="M60 198V212"/><path class="d-line" d="M360 198V212"/>
  <text class="d-label" x="210" y="230" text-anchor="middle">one period T = 1/f (one full cycle)</text>
  <text class="d-sub" x="430" y="24">dashed: the same wave shifted by a quarter cycle</text>
  <text class="d-sub" x="430" y="40">= phase difference of 90°</text>
  <text class="d-sub" x="430" y="230">wavelength λ = speed × T = c/f</text>
</svg>
<figcaption>The three numbers that describe a sine wave: <b>peak amplitude</b> (height), <b>frequency</b> f (cycles per second; period T = 1/f) and <b>phase</b> (where the wave starts, in degrees). Wavelength is the distance one cycle covers while travelling.</figcaption>
</figure>
"""


BITS = "01001110"


def _levels():
    """Half-bit levels (+1, 0, -1) for each scheme, using Forouzan's conventions."""
    out = {}
    out["NRZ-L"] = sum(([1, 1] if b == "0" else [-1, -1] for b in BITS), [])
    lvl, seq = 1, []                      # NRZ-I: line is high before the first bit
    for b in BITS:
        if b == "1":
            lvl = -lvl
        seq += [lvl, lvl]
    out["NRZ-I"] = seq
    out["Manchester"] = sum(([1, -1] if b == "0" else [-1, 1] for b in BITS), [])
    lvl, seq = -1, []                     # differential Manchester: line is low before the first bit
    for b in BITS:
        if b == "0":
            lvl = -lvl
        seq += [lvl, -lvl]
        lvl = -lvl
    out["Diff. Manchester"] = seq
    last, seq = -1, []
    for b in BITS:
        if b == "1":
            last = -last
            seq += [last, last]
        else:
            seq += [0, 0]
    out["AMI (bipolar)"] = seq
    return out


def _linecode_svg():
    notes = {"NRZ-L": ("0 = high", "1 = low"),
             "NRZ-I": ("1 = invert", "0 = no change"),
             "Manchester": ("0: high→low mid-bit", "1: low→high mid-bit"),
             "Diff. Manchester": ("0: change at start", "1: no change at start"),
             "AMI (bipolar)": ("0 = zero volts", "1s alternate + and −")}
    x0 = 150
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 370" role="img" aria-label="The bit pattern 0 1 0 0 1 1 1 0 drawn in five line codes: NRZ-L, NRZ-I, Manchester, differential Manchester and AMI">']
    for i, b in enumerate(BITS):
        out.append(f'  <text class="d-mono" x="{x0 + 30 + 60 * i}" y="26" text-anchor="middle">{b}</text>')
    for i in range(9):
        out.append(f'  <path class="d-dash" d="M{x0 + 60 * i} 34V356"/>')
    for r, (name, seq) in enumerate(_levels().items()):
        top = 40 + r * 64
        ymap = {1: top + 8, 0: top + 28, -1: top + 48}
        out.append(f'  <text class="d-label" x="10" y="{top + 16}">{name}</text>')
        out.append(f'  <text class="d-sub" x="10" y="{top + 34}">{notes[name][0]}</text>')
        out.append(f'  <text class="d-sub" x="10" y="{top + 50}">{notes[name][1]}</text>')
        out.append(f'  <path class="d-line" d="M{x0} {top + 28}H{x0 + 480}"/>')
        d = f"M{x0} {ymap[seq[0]]}"
        for k, lv in enumerate(seq):
            if k and seq[k - 1] != lv:
                d += f"V{ymap[lv]}"
            d += f"H{x0 + 30 * (k + 1)}"
        out.append(f'  <path class="d-line-accent" d="{d}"/>')
    out.append('  <text class="d-sub" x="645" y="52">top = +V</text><text class="d-sub" x="645" y="72">middle line = 0 V</text><text class="d-sub" x="645" y="92">bottom = −V</text>')
    out.append('</svg>')
    out.append('<figcaption>One bit pattern, five codes (Forouzan\'s conventions; NRZ-I starts high, differential Manchester starts low). Manchester and differential Manchester change level in the <b>middle of every bit</b>, which gives the receiver a clock — at the cost of twice the signal rate.</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


def _constellation_svg():
    out = ['<figure class="diagram">',
           '<svg viewBox="0 0 760 250" role="img" aria-label="Constellation diagrams: QPSK with four points carrying two bits each, 8-PSK with eight points on a circle carrying three bits each, and 16-QAM with a four by four grid carrying four bits each">']
    panels = [(130, "QPSK (4-PSK): 2 bits"), (380, "8-PSK: 3 bits"), (630, "16-QAM: 4 bits")]
    for cx, title in panels:
        out.append(f'  <text class="d-label" x="{cx}" y="22" text-anchor="middle">{title}</text>')
        out.append(f'  <path class="d-line" d="M{cx - 95} 130H{cx + 95}M{cx} 40V220"/>')
        out.append(f'  <text class="d-sub" x="{cx + 92}" y="146" text-anchor="end">I</text><text class="d-sub" x="{cx + 6}" y="48">Q</text>')
    for (dx, dy), lab in zip([(45, -45), (-45, -45), (-45, 45), (45, 45)], ["11", "01", "00", "10"]):
        out.append(f'  <circle class="d-fill-accent" cx="{130 + dx}" cy="{130 + dy}" r="6"/><circle class="d-box-accent" cx="{130 + dx}" cy="{130 + dy}" r="6"/>')
        out.append(f'  <text class="d-mono" x="{130 + dx + (12 if dx > 0 else -12)}" y="{130 + dy - 10}" text-anchor="{"start" if dx > 0 else "end"}">{lab}</text>')
    gray = ["000", "001", "011", "010", "110", "111", "101", "100"]
    out.append('  <circle class="d-dash" cx="380" cy="130" r="65"/>')
    for k in range(8):
        a = k * pi / 4 + pi / 8
        x, y = 380 + 65 * cos(a), 130 - 65 * sin(a)
        out.append(f'  <circle class="d-fill-accent" cx="{x:.0f}" cy="{y:.0f}" r="6"/><circle class="d-box-accent" cx="{x:.0f}" cy="{y:.0f}" r="6"/>')
        lx, ly = 380 + 88 * cos(a), 130 - 88 * sin(a) + 4
        out.append(f'  <text class="d-mono" x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle">{gray[k]}</text>')
    for i in (-60, -20, 20, 60):
        for j in (-60, -20, 20, 60):
            out.append(f'  <circle class="d-fill-accent" cx="{630 + i}" cy="{130 + j}" r="5"/><circle class="d-box-accent" cx="{630 + i}" cy="{130 + j}" r="5"/>')
    out.append('  <text class="d-sub" x="380" y="244" text-anchor="middle">one point = one symbol; bits per symbol = log₂(number of points)</text>')
    out.append('</svg>')
    out.append('<figcaption>Constellation diagrams. Distance from the centre = amplitude, angle = phase. PSK keeps every point on one circle (same amplitude); QAM uses several amplitudes and phases. Labels shown are one common Gray code (neighbours differ in one bit).</figcaption>')
    out.append('</figure>\n')
    return "\n".join(out)


SECTIONS = [

S("n-signals", "Analog and Digital Signals; Bit Rate, Baud Rate and Bit Length", (
plain("To send data over a wire or through the air, it must be turned into a <b>signal</b>: a voltage, light or radio wave that changes with time. <b>Data</b> is the information (a song, a file); the <b>signal</b> is its physical form on the medium.",
      "An <b>analog</b> signal can take <b>any value</b> in a range and changes smoothly. A <b>digital</b> signal can take only a <b>limited number of values</b> (often just two, for 0 and 1) and jumps between them.",
      analogy="A dimmer switch is analog: the light can be at any brightness. An ordinary on/off switch is digital: the light is either on or off. Both can carry a message (Morse code works with the on/off switch).")
+ h("Data and signals: four combinations")
+ table(["", "Analog signal", "Digital signal"],
  ["<b>Analog data</b> (voice, temperature)", "Telephone, AM/FM radio (analog-to-analog: AM, FM, PM)", "Voice in digital phone networks (analog-to-digital: <b>PCM</b>)"],
  ["<b>Digital data</b> (files, text)", "Modem, Wi-Fi, DSL (digital-to-analog: ASK, FSK, PSK, QAM)", "Ethernet LAN (digital-to-digital: line coding)"])
+ ul("<b>Periodic</b> signal: repeats a pattern again and again (a sine wave). <b>Non-periodic</b> (aperiodic): no repeating pattern.",
     "In data communication we usually use <b>periodic analog</b> signals (they need less bandwidth) and <b>non-periodic digital</b> signals (they represent changing data). Section [[n-encoding]] covers digital signals, [[n-modulation]] analog ones.")
+ _sine_svg()
+ h("Describing a sine wave")
+ table(["Property", "Meaning", "Unit", "Example"],
  ["<b>Peak amplitude</b>", "Highest strength of the signal (proportional to energy)", "Volts", "Indian household supply: 230 V RMS, about 325 V peak"],
  ["<b>Frequency</b> (f)", "Number of cycles per second; how fast it changes", "Hertz (Hz)", "Indian power supply 50 Hz; FM radio about 100 MHz"],
  ["<b>Period</b> (T)", "Time for one cycle. <b>T = 1/f</b>", "Seconds", "50 Hz → T = 1/50 = 20 ms"],
  ["<b>Phase</b>", "Position of the wave relative to time zero", "Degrees or radians (360° = 2π rad)", "A shift of 1/4 cycle = 90°; 1/6 cycle = 60° = π/3 rad"],
  ["<b>Wavelength</b> (λ)", "Distance a wave travels in one period. <b>λ = speed × T = c/f</b>", "Metres", "1 MHz in air: 3 × 10<sup>8</sup> / 10<sup>6</sup> = 300 m; 100 MHz: 3 m"])
+ table(["Period unit", "Equals", "Frequency unit", "Equals"],
  ["second (s)", "1 s", "hertz (Hz)", "1 Hz"], ["millisecond (ms)", "10<sup>−3</sup> s", "kilohertz (kHz)", "10<sup>3</sup> Hz"],
  ["microsecond (μs)", "10<sup>−6</sup> s", "megahertz (MHz)", "10<sup>6</sup> Hz"], ["nanosecond (ns)", "10<sup>−9</sup> s", "gigahertz (GHz)", "10<sup>9</sup> Hz"],
  ["picosecond (ps)", "10<sup>−12</sup> s", "terahertz (THz)", "10<sup>12</sup> Hz"])
+ ul("Frequency 0: the signal never changes (a constant DC voltage). Infinite frequency: it jumps instantly. Faster change = higher frequency.",
     "<b>Time-domain</b> plot: amplitude against time. <b>Frequency-domain</b> plot: peak amplitude against frequency; a single sine wave is one spike.")
+ h("Composite signals and bandwidth")
+ ul("A single sine wave carries no information by itself. Real signals are <b>composite</b>: by <b>Fourier analysis</b>, any composite signal is a sum of sine waves of different frequencies, amplitudes and phases.",
     "A <b>periodic</b> composite signal contains <b>discrete</b> frequencies (a fundamental f and its <b>harmonics</b> 3f, 5f …). A <b>non-periodic</b> one contains a <b>continuous</b> range of frequencies.",
     "<b>Bandwidth of a signal</b> = highest frequency − lowest frequency in it.")
+ example("A periodic signal is made of five sine waves of 100, 300, 500, 700 and 900 Hz. Bandwidth = 900 − 100 = <b>800 Hz</b>. "
          "A signal has bandwidth 20 Hz and its highest frequency is 60 Hz: lowest = 60 − 20 = <b>40 Hz</b>. "
          "A signal with bandwidth 200 kHz centred on 140 kHz spans <b>40 kHz to 240 kHz</b>.", "Numerical: bandwidth of a signal")
+ h("Digital signals")
+ ul("A digital signal can have <b>L levels</b>. Each level then carries <b>log<sub>2</sub> L bits</b>. Two levels → 1 bit; 4 levels → 2 bits; 8 levels → 3 bits.",
     "<b>Bit rate</b> (N) = number of bits sent per second (bps). <b>Bit interval</b> (bit duration) = 1 / bit rate.",
     "A digital signal is a composite analog signal with, in theory, <b>infinite bandwidth</b> (a perfect square edge needs every harmonic).",
     "<b>Baseband</b> transmission sends the digital signal as it is; it needs a <b>low-pass</b> channel (one starting at 0 Hz), e.g. a LAN cable. <b>Broadband</b> (modulated) transmission first converts it to an analog signal so that it fits a <b>band-pass</b> channel (one not starting at 0), e.g. a radio band.",
     "Rough rule (Forouzan): to send N bps by baseband, the channel needs a bandwidth of at least about <b>N/2 Hz</b> (the first harmonic of the worst-case pattern 0101…).")
+ h("Bit rate vs baud rate")
+ plain("<b>Bit rate</b> (data rate, N) = data elements (bits) per second. <b>Baud rate</b> (signal rate, modulation rate, symbol rate, pulse rate, S) = <b>signal elements</b> (symbols, level changes) per second. "
        "If each signal element carries r bits, then <b>N = S × r</b>, i.e. <b>bit rate = baud rate × log<sub>2</sub> L</b>. Bandwidth depends on the <b>baud</b> rate, not on the bit rate.",
        analogy="Bit rate is the number of people carried per hour; baud rate is the number of cars per hour. Put more people in each car (more bits per symbol) and you carry more people without more cars on the road.")
+ example("A signal has <b>16 levels</b> and runs at <b>1000 baud</b>. Bits per symbol = log<sub>2</sub> 16 = 4. Bit rate = 1000 × 4 = <b>4000 bps</b>. "
          "An analog signal carries 4 bits per signal element and sends 1000 signal elements per second → <b>4 kbps</b>. "
          "To send 8 kbps at 1000 baud you need 8 bits per symbol → 2<sup>8</sup> = <b>256 levels</b>.", "Numerical: bit rate and baud rate")
+ example("A text document of 100 pages per minute; each page 24 lines × 80 characters × 8 bits. Bit rate = 100 × 24 × 80 × 8 / 60 = <b>25,600 bps</b> (25.6 kbps). "
          "High-definition video: 1920 × 1080 pixels × 30 frames/s × 24 bits per pixel = <b>1,492,992,000 bps ≈ 1.5 Gbps</b> (before compression).", "Numerical: required bit rate (Forouzan)")
+ h("Bit length")
+ p("<b>Bit length</b> = propagation speed × bit duration = s / N. It is the distance one bit occupies on the medium.")
+ example("At 1 Mbps on a cable where s = 2 × 10<sup>8</sup> m/s, bit duration = 1 μs and bit length = 2 × 10<sup>8</sup> × 10<sup>−6</sup> = <b>200 m</b>.", "Numerical: bit length")
+ trap("<b>Baud rate ≤ bit rate</b> whenever a symbol carries at least one bit. They are equal only for 2-level signals (r = 1). With Manchester (r = 1/2), the baud rate is <b>higher</b> than the bit rate. Bandwidth needed depends on the <b>baud rate</b>.")
+ trap("<b>Frequency and period are inverses</b> (T = 1/f). Wavelength uses the propagation speed: λ = c/f. 'Bandwidth of a signal' = f<sub>max</sub> − f<sub>min</sub>, not f<sub>max</sub>.")
+ key("Analog = any value in a range; digital = limited values. Sine wave: amplitude, frequency (Hz), period T = 1/f, phase (360° = 1 cycle), wavelength λ = c/f. 50 Hz → 20 ms. "
      "Fourier: composite = sum of sines; periodic → discrete harmonics; aperiodic → continuous spectrum. Bandwidth = f<sub>max</sub> − f<sub>min</sub>. "
      "L levels → log<sub>2</sub> L bits per level. <b>Bit rate = baud × log<sub>2</sub> L</b> (16 levels at 1000 baud = 4 kbps). Bandwidth depends on baud. Baseband needs low-pass channel; broadband uses modulation. Bit length = s/N (200 m at 1 Mbps).", "Most likely to be asked")
)),

S("n-impair", "Transmission Impairments, Decibels and Signal-to-Noise Ratio", (
plain("A signal never arrives exactly as it was sent. Three things spoil it: <b>attenuation</b> (it gets weaker), <b>distortion</b> (its shape changes) and <b>noise</b> (unwanted energy gets added). Engineers measure gains and losses in <b>decibels (dB)</b> because dB values simply <b>add up</b> along a path.",
      analogy="Shouting to a friend across a playground: your voice gets fainter with distance (attenuation), echoes off walls blur the words (distortion), and other children's noise drowns you out (noise).")
+ h("The three impairments")
+ table(["Impairment", "What happens", "Cause", "Remedy"],
  ["<b>Attenuation</b>", "Loss of energy; signal becomes weaker", "Resistance of the medium turns some energy into heat; spreading of radio waves", "<b>Amplifiers</b> (analog) or <b>repeaters</b> (digital: regenerate the bits)"],
  ["<b>Distortion</b>", "Shape of the signal changes", "Each frequency component of a composite signal travels at a slightly different speed, so they arrive out of step (<b>delay distortion</b>); in fibre this is called <b>dispersion</b>", "Equalisers; single-mode fibre; lower data rate"],
  ["<b>Noise</b>", "Unwanted signals add to the real one", "See the four types below", "Shielding, twisting, filters, error-correcting codes"])
+ table(["Type of noise", "Meaning"],
  ["<b>Thermal</b> (white) noise", "Random movement of electrons in the wire; present in all electronics; cannot be removed. Power N = kTB (k = 1.38 × 10<sup>−23</sup> J/K, T in kelvin, B in Hz)"],
  ["<b>Induced</b> noise", "From outside sources such as motors and appliances acting like antennas"],
  ["<b>Crosstalk</b>", "One wire picks up the signal of a neighbouring wire (you hear another call on the phone). Reduced by <b>twisting</b> pairs"],
  ["<b>Impulse</b> noise", "Sudden short spikes of high energy: lightning, power-line switching. The main cause of <b>burst errors</b> in digital data"])
+ example("Thermal noise in a 1 MHz channel at room temperature (290 K): N = 1.38 × 10<sup>−23</sup> × 290 × 10<sup>6</sup> ≈ <b>4.0 × 10<sup>−15</sup> W</b> ≈ −144 dBW (−114 dBm).", "Numerical: thermal noise")
+ h("Decibels")
+ plain("<b>dB = 10 log<sub>10</sub>(P<sub>2</sub> / P<sub>1</sub>)</b> for power (P<sub>1</sub> = input, P<sub>2</sub> = output). Positive dB = <b>gain</b> (amplified); negative dB = <b>loss</b> (attenuated). For voltages: dB = 20 log<sub>10</sub>(V<sub>2</sub>/V<sub>1</sub>), because power ∝ V<sup>2</sup>.")
+ table(["Power ratio P<sub>2</sub>/P<sub>1</sub>", "dB", "Remember"],
  ["2 (doubled)", "+3 dB", "every doubling ≈ +3 dB"],
  ["1/2 (halved)", "<b>−3 dB</b>", "the '3 dB point' defines bandwidth edges"],
  ["10", "+10 dB", ""], ["100", "+20 dB", "each factor of 10 = +10 dB"], ["1000", "+30 dB", ""],
  ["1/10", "−10 dB", ""], ["1", "0 dB", "no change"])
+ example("A signal passes through a cable that halves its power: 10 log(0.5) = <b>−3 dB</b>. "
          "Then an amplifier raises the power 10 times: <b>+10 dB</b>. "
          "A path of a −3 dB cable, a +7 dB amplifier and another −3 dB cable gives a total of −3 + 7 − 3 = <b>+1 dB</b>. Decibels just add.", "Numerical: adding dB")
+ example("A cable loses <b>0.3 dB per km</b>. The signal starts at <b>2 mW</b>. After 5 km the loss is 5 × 0.3 = 1.5 dB, i.e. −1.5 = 10 log(P<sub>2</sub>/2) → P<sub>2</sub> = 2 × 10<sup>−0.15</sup> = <b>1.4 mW</b>.", "Numerical: dB per km (Forouzan)")
+ ul("<b>dBm</b> = power relative to 1 milliwatt: P<sub>dBm</sub> = 10 log<sub>10</sub>(P / 1 mW). So 0 dBm = 1 mW, 30 dBm = 1 W, <b>−30 dBm = 1 μW</b> (0.001 mW).",
     "<b>dBW</b> = power relative to 1 watt; 0 dBW = 30 dBm.",
     "Voltage halved → 20 log(0.5) = <b>−6 dB</b> (because power drops to a quarter).")
+ h("Signal-to-noise ratio (SNR)")
+ plain("<b>SNR = average signal power / average noise power</b>. It is a plain ratio (no unit). Usually quoted in decibels: <b>SNR<sub>dB</sub> = 10 log<sub>10</sub> SNR</b>. High SNR = clean signal; low SNR = signal buried in noise. A noiseless channel has infinite SNR.")
+ example("Signal power 10 mW, noise power 1 μW. SNR = 10 × 10<sup>−3</sup> / 10<sup>−6</sup> = <b>10,000</b>. SNR<sub>dB</sub> = 10 log 10,000 = <b>40 dB</b>. "
          "Going back: SNR<sub>dB</sub> = 30 → SNR = 10<sup>3</sup> = 1000; SNR<sub>dB</sub> = 36 → SNR = 10<sup>3.6</sup> ≈ 3981.", "Numerical: SNR and dB")
+ trap("Use <b>10 log</b> for <b>power</b> ratios and <b>20 log</b> for <b>voltage</b> ratios. Before putting SNR into Shannon's formula, convert dB to a plain ratio: 30 dB means 1000, <b>not 30</b>. Halving power is −3 dB; halving voltage is −6 dB.")
+ trap("<b>Amplifiers</b> boost the signal <b>and the noise</b> together; <b>repeaters</b> (digital) regenerate clean bits, so noise does not build up. Crosstalk is reduced by <b>twisting</b>; impulse noise causes <b>burst</b> errors.")
+ key("Impairments: attenuation (energy loss → amplifier/repeater), distortion (components arrive at different times; dispersion in fibre), noise (thermal, induced, crosstalk, impulse). Thermal noise N = kTB. "
      "dB = 10 log(P<sub>2</sub>/P<sub>1</sub>); half power = −3 dB; ×10 = +10 dB; ×100 = +20 dB; dB values add along a path. Voltage: 20 log. dBm relative to 1 mW (0 dBm = 1 mW, 30 dBm = 1 W). "
      "SNR = signal/noise power; SNR<sub>dB</sub> = 10 log SNR (10 mW / 1 μW = 10<sup>4</sup> = 40 dB). Crosstalk reduced by twisting; impulse noise → burst errors.", "Most likely to be asked")
)),

S("n-capacity", "Channel Capacity: Nyquist and Shannon", (
plain("How fast can we send data over a channel? Two formulas answer this. <b>Nyquist</b> works for an imaginary <b>noiseless</b> channel: the rate grows with bandwidth and with the number of signal levels. <b>Shannon</b> works for a real <b>noisy</b> channel: it gives the absolute upper limit, no matter how clever the coding.",
      analogy="Nyquist asks: on a perfectly quiet road, how many cars can pass if each car can be one of L colours? Shannon asks: on a real road with fog (noise), what is the most information you can possibly get through? Fog limits you even if you have a thousand colours, because you can no longer tell similar colours apart.")
+ h("The two formulas")
+ table(["", "<b>Nyquist bit rate</b> (noiseless)", "<b>Shannon capacity</b> (noisy)"],
  ["Formula", "<b>BitRate = 2 × B × log<sub>2</sub> L</b>", "<b>C = B × log<sub>2</sub>(1 + SNR)</b>"],
  ["Symbols", "B = bandwidth (Hz), L = number of signal levels", "B = bandwidth (Hz), SNR = plain power ratio (not dB)"],
  ["Meaning", "Maximum bit rate for a given number of levels", "Theoretical maximum for <b>any</b> number of levels (the true ceiling)"],
  ["Limit", "Raising L raises the rate, but the receiver must tell levels apart; noise makes this unreliable", "Cannot be beaten. Real systems get close with good codes (turbo, LDPC)"],
  ["Max symbol rate", "2B symbols per second", "—"])
+ ul("For 2 levels, Nyquist gives BitRate = 2B. So a channel of bandwidth B Hz can carry at most <b>2B baud</b>.",
     "If SNR = 0 (signal as weak as… nothing), log<sub>2</sub>(1) = 0, so <b>C = 0</b>: no data can be sent, whatever the bandwidth.",
     "Quick estimate when SNR is large: log<sub>2</sub>(1 + SNR) ≈ SNR<sub>dB</sub> / 3, so <b>C ≈ B × SNR<sub>dB</sub> / 3</b>.")
+ h("Nyquist numericals")
+ example("A noiseless channel of bandwidth 3000 Hz sends a 2-level signal: BitRate = 2 × 3000 × log<sub>2</sub> 2 = <b>6000 bps</b>. "
          "With 4 levels: 2 × 3000 × 2 = <b>12,000 bps</b>. Doubling the levels from 2 to 4 doubles the rate (adds one bit per symbol).", "Numerical: Nyquist")
+ example("We need 265 kbps over a noiseless 20 kHz channel. How many levels? "
          "265,000 = 2 × 20,000 × log<sub>2</sub> L → log<sub>2</sub> L = 6.625 → L = 2<sup>6.625</sup> ≈ 98.7. "
          "Levels must be a power of 2: use <b>128 levels</b> (gives 280 kbps) or settle for <b>64 levels</b> (240 kbps).", "Numerical: levels needed (Forouzan)")
+ h("Shannon numericals")
+ example("A telephone line has B = 3000 Hz and SNR = 3162 (about 35 dB). C = 3000 × log<sub>2</sub>(3163) = 3000 × 11.63 ≈ <b>34,881 bps ≈ 34.86 kbps</b>. "
          "This is why analog modems topped out near 33.6 kbps.", "Numerical: Shannon on a phone line")
+ example("B = 4 kHz, SNR = 30 dB → SNR = 1000. C = 4000 × log<sub>2</sub> 1001 ≈ <b>39.87 kbps</b>. (Quick estimate 4000 × 30/3 = 40 kbps.)", "Numerical: SNR given in dB")
+ h("Using both together (the standard two-step question)")
+ example("A channel has <b>B = 1 MHz</b> and <b>SNR = 63</b>. Find a suitable bit rate and number of levels. "
          "<br>Step 1 (Shannon, upper limit): C = 10<sup>6</sup> × log<sub>2</sub> 64 = <b>6 Mbps</b>. "
          "<br>Step 2: choose something lower for safety, say <b>4 Mbps</b>. "
          "<br>Step 3 (Nyquist, levels): 4 × 10<sup>6</sup> = 2 × 10<sup>6</sup> × log<sub>2</sub> L → log<sub>2</sub> L = 2 → <b>L = 4 levels</b>.", "Numerical: Shannon then Nyquist (Forouzan)")
+ example("A channel of 4 kHz with SNR 30 dB uses a <b>16-level</b> signal. Maximum data rate? "
          "Nyquist: 2 × 4000 × log<sub>2</sub> 16 = <b>32 kbps</b>. Shannon: ≈ 39.87 kbps. The actual maximum is the <b>smaller</b>: <b>32 kbps</b> (the levels are the bottleneck).", "Numerical: take the minimum (GATE style)")
+ example("What SNR is needed to send 10 Mbps over a 1 MHz channel? 10 = log<sub>2</sub>(1 + SNR) → SNR = 2<sup>10</sup> − 1 = <b>1023</b> ≈ <b>30.1 dB</b>.", "Numerical: required SNR")
+ note("Why did 56k modems beat Shannon's 34.86 kbps? They did not. In V.90 the ISP side is fully digital, so the downstream signal suffers no analog-to-digital quantisation noise at that end. The downstream rate is set by the phone network's PCM: 8000 samples/s × 7 usable bits = <b>56 kbps</b>. Upstream stayed at 33.6 kbps.")
+ trap("Do not confuse the <b>Nyquist bit-rate formula</b> (2B log<sub>2</sub> L, for capacity) with the <b>Nyquist sampling theorem</b> (sample at ≥ 2 × the highest frequency, for PCM, section [[n-modulation]]). In Shannon, SNR must be a <b>ratio</b>, not dB. Shannon's limit does not depend on the number of levels.")
+ key("Nyquist (noiseless): <b>BitRate = 2B log<sub>2</sub> L</b>; max 2B baud. Shannon (noisy): <b>C = B log<sub>2</sub>(1 + SNR)</b>, SNR as a ratio; C ≈ B × SNR<sub>dB</sub>/3. "
      "3000 Hz, 2 levels → 6 kbps; 4 levels → 12 kbps. Phone line 3000 Hz, SNR 3162 → ≈34.86 kbps. B = 1 MHz, SNR 63 → 6 Mbps; pick 4 Mbps → 4 levels. "
      "When both apply, the answer is the <b>smaller</b> value. SNR = 0 → C = 0. Levels must be a power of 2 (round up). 56k downstream = 8000 × 7 bits.", "Most likely to be asked")
)),

S("n-encoding", "Line Coding, Block Coding and Scrambling", (
plain("<b>Line coding</b> turns a sequence of bits into a digital signal: it decides which voltage stands for 0 and which for 1. A good line code helps the receiver keep its <b>clock</b> in step with the sender, avoids a steady DC voltage, and uses little bandwidth. <b>Block coding</b> (4B/5B, 8B/10B) and <b>scrambling</b> (B8ZS, HDB3) are extra steps that fix long runs of zeros.",
      analogy="Line coding is like agreeing how to flash a torch to send a message: 'long flash = 1, short flash = 0', or 'change the light whenever there is a 1'. If you send a long run of the same thing, the other person may lose count — so some codes make sure the light changes regularly.")
+ h("Words used to judge a line code")
+ table(["Term", "Meaning"],
  ["<b>Signal element vs data element</b>", "Data element = bit; signal element = shortest piece of signal (a level). r = bits per signal element"],
  ["<b>Baseline wandering</b>", "The receiver averages the signal to decide 0 or 1. A long run of the same level shifts that average and causes errors"],
  ["<b>DC component</b>", "A steady (zero-frequency) part of the signal. Some media and transformers cannot pass it; it also wastes power"],
  ["<b>Self-synchronisation</b>", "The signal has enough transitions for the receiver to recover the sender's clock. Without it, a slightly faster or slower receiver miscounts bits"],
  ["Built-in error detection", "Some codes have patterns that should never occur (e.g. two +V pulses in a row in AMI), so a violation shows an error"],
  ["Signal rate formula (Forouzan)", "Average baud S = c × N × (1/r), with case factor c (worst 1, best 0, average 1/2). Minimum bandwidth B<sub>min</sub> ≈ S"])
+ _linecode_svg()
+ h("Main line coding schemes")
+ table(["Scheme", "Type", "Rule (Forouzan)", "r", "Baud (avg)", "Self-sync?", "DC?", "Used in"],
  ["<b>Unipolar NRZ</b>", "Unipolar", "1 = +V, 0 = 0 V (one polarity only)", "1", "N/2", "No", "Yes (costly in power)", "Rarely used; idea of on-off"],
  ["<b>NRZ-L</b> (level)", "Polar", "Level decides the bit: 0 = +V, 1 = −V (Forouzan, Stallings; others use 1 = high)", "1", "N/2", "No (long runs of 0s <b>or</b> 1s)", "Yes", "<b>RS-232</b> serial ports"],
  ["<b>NRZ-I</b> (invert)", "Polar", "<b>1 = invert</b> the level at the start of the bit; 0 = no change", "1", "N/2", "No for long 0s; 1s are fine", "Yes", "<b>USB</b> (with bit stuffing), FDDI, 100Base-FX (after 4B/5B)"],
  ["<b>RZ</b> (return to zero)", "Polar, 3 levels", "+V or −V for first half, back to 0 in the middle", "1/2", "N", "Yes", "No", "Not used now (needs 3 levels and 2× bandwidth)"],
  ["<b>Manchester</b>", "Polar biphase", "Transition in the <b>middle of every bit</b>: 0 = high→low, 1 = low→high (IEEE 802.3)", "1/2", "N (max 2N)", "<b>Yes</b>", "No", "<b>10 Mbps Ethernet</b> (10Base-T, 10Base2, 10Base5)"],
  ["<b>Differential Manchester</b>", "Polar biphase", "Always a mid-bit transition (clock); <b>0 = extra transition at the start</b>, 1 = no transition at the start", "1/2", "N (max 2N)", "<b>Yes</b>", "No", "<b>IEEE 802.5 Token Ring</b>"],
  ["<b>AMI</b> (bipolar)", "Bipolar, 3 levels", "0 = 0 V; 1s alternate +V and −V", "1", "N/2", "No for long 0s (fixed by B8ZS/HDB3)", "<b>No</b>", "<b>T1</b> (with B8ZS), E1 (with HDB3)"],
  ["<b>Pseudoternary</b>", "Bipolar", "Opposite of AMI: 1 = 0 V; 0s alternate + and −", "1", "N/2", "No for long 1s", "No", "ISDN BRI S/T interface"],
  ["<b>2B1Q</b>", "Multilevel, 4 levels", "Every 2 bits → one of 4 voltage levels", "2", "N/4", "No", "Yes (small)", "<b>ISDN BRI</b> U-interface, HDSL"],
  ["<b>8B6T</b>", "Multilevel, ternary", "8 bits → 6 ternary symbols", "4/3", "3N/8", "Mostly", "No", "100Base-T4"],
  ["<b>4D-PAM5</b>", "Multilevel, 5 levels, 4 pairs", "8 bits sent in parallel over 4 pairs per symbol", "8 (over 4 wires)", "N/8", "—", "—", "<b>1000Base-T</b> (1 Gbps → 125 Mbaud per pair)"],
  ["<b>MLT-3</b>", "Multi-line, 3 levels", "Levels cycle +V, 0, −V, 0 …; 1 = move to next level, 0 = stay", "1", "N/4 (worst case)", "No (needs 4B/5B)", "—", "<b>100Base-TX</b> (with 4B/5B), FDDI over copper"])
+ example("Encode <b>0 1 0 0 1 1 1 0</b> (levels written + / − / 0; '+−' means high then low within the bit). "
          "<br><b>NRZ-L</b> (0 = +, 1 = −): + − + + − − − +. "
          "<br><b>NRZ-I</b> (line high before the first bit; invert on 1): + − − − + − + +. "
          "<br><b>Manchester</b> (0 = +−, 1 = −+): +− −+ +− +− −+ −+ −+ +−. "
          "<br><b>Differential Manchester</b> (line low before the first bit): +− −+ −+ −+ +− −+ +− +−. "
          "<br><b>AMI</b> (first 1 positive): 0 + 0 0 − + − 0. "
          "The diagram above shows the same pattern.", "Worked example: one pattern, five codes")
+ h("Bit rate vs baud rate for line codes")
+ example("<b>10 Mbps Ethernet</b> uses Manchester: two signal elements per bit, so the line changes up to <b>20 million times per second (20 Mbaud)</b> in the worst case (all 0s or all 1s). Forouzan's 'average' signal rate (c = 1/2) is S = N = 10 Mbaud. "
          "<b>2B1Q</b> at 128 kbps: 2 bits per symbol → <b>64 kbaud</b>. "
          "An NRZ signal at 1 Mbps: average S = ½ × 1 Mbps = 500 kbaud, so B<sub>min</sub> ≈ <b>500 kHz</b>.", "Numerical: baud rate")
+ trap("MCQs usually say Manchester's baud rate is <b>twice</b> the bit rate (10 Mbps → 20 Mbaud), because every bit has two halves. Forouzan's average-case figure is S = N. If options contain only one of these, pick it; if both, the 'twice' answer is the usual key.")
+ trap("Manchester polarity differs between books: <b>IEEE 802.3 and Forouzan</b>: 0 = high-to-low, 1 = low-to-high. <b>G. E. Thomas / Tanenbaum's figure</b>: the opposite. NRZ-L: Forouzan and Stallings use 0 = high; many others use 1 = high. Always read the convention given in the question.")
+ h("Block coding: mBnB")
+ ul("Replace each group of m bits with an n-bit code (n &gt; m) chosen so that there are never long runs of 0s. The spare codes can also signal control (idle, start, end) and spot errors (an unused code arriving = error).",
     "<b>4B/5B</b>: every 4 bits → 5 bits. Codes are chosen with at most one leading 0 and at most two trailing 0s, so there are never more than <b>three 0s in a row</b>. Overhead 25%. Combined with NRZ-I (100Base-FX, FDDI) or MLT-3 (100Base-TX). <b>100 Mbps data → 125 Mbps on the line.</b>",
     "<b>8B/10B</b>: 8 bits → 10 bits; also balances 0s and 1s (DC balance). Overhead 25%. Used in <b>Gigabit Ethernet over fibre (1000Base-X)</b>, Fibre Channel, PCIe 1.0/2.0, SATA, USB 3.0. <b>1 Gbps → 1.25 Gbaud.</b>",
     "<b>64B/66B</b>: 10 Gigabit Ethernet; overhead only about 3%.")
+ example("100Base-TX: 100 Mbps of data → 4B/5B → 125 Mbps of coded bits → MLT-3, whose fastest pattern repeats every 4 bits, so the main frequency is 125/4 = <b>31.25 MHz</b>. This is why 100 Mbps fits on Cat 5 cable (rated 100 MHz).", "Numerical: 4B/5B + MLT-3")
+ h("Scrambling (for AMI on long-distance lines)")
+ table(["Scheme", "Where", "Rule"],
  ["<b>B8ZS</b> (bipolar with 8-zero substitution)", "North America (<b>T1</b>)", "Every <b>8 consecutive 0s</b> → <b>000VB0VB</b>. V = violation (same polarity as the previous pulse); B = normal bipolar pulse (opposite to the previous one)"],
  ["<b>HDB3</b> (high-density bipolar 3-zero)", "Europe, India, Japan (<b>E1</b>)", "Every <b>4 consecutive 0s</b> → <b>000V</b> if the number of non-zero pulses since the last substitution is <b>odd</b>, or <b>B00V</b> if it is <b>even</b> (so that the violations alternate and keep DC balance)"])
+ example("<b>B8ZS</b>: data 1 00000000 1, previous pulse before the first 1 was −. First 1 → +. Eight 0s, previous pulse + → <b>0 0 0 + − 0 − +</b>. Last 1 → − (opposite of the final +). Output: + 0 0 0 + − 0 − + −. "
          "<br><b>HDB3</b>: data 1 0000 1 0000, previous pulse −, count 0 at start. 1 → + (count 1, odd) → four 0s become <b>0 0 0 +</b> (V same as previous +). Next 1 → − (count 1, odd) → <b>0 0 0 −</b>. Output: + 000+ − 000−. "
          "With an even count, e.g. data 11 0000 11 (start −): + − then <b>B00V = + 0 0 +</b>, then − +.", "Worked example: scrambling")
+ h("Transmission modes: parallel and serial")
+ table(["Mode", "How", "Example"],
  ["<b>Parallel</b>", "n bits at once on n wires, one clock tick", "Old printer (Centronics) ports, buses inside a computer; fast but costly and only short distances"],
  ["<b>Serial asynchronous</b>", "One bit at a time; each byte framed by a <b>start bit (0)</b> and one or more <b>stop bits (1)</b>; gaps of any length between bytes. 'Asynchronous at byte level, synchronised within a byte'", "Keyboard, RS-232"],
  ["<b>Serial synchronous</b>", "Continuous bit stream, no start/stop bits; bytes grouped into frames; receiver counts bits using a shared timing", "HDLC links, Ethernet"],
  ["<b>Isochronous</b>", "Synchronous with a guaranteed fixed rate for real-time data", "Audio/video streams, USB audio"])
+ example("Asynchronous serial link, 8 data bits, 1 start bit, 1 stop bit (8N1): efficiency = 8/10 = <b>80%</b>. At 1200 bps it carries 1200/10 = <b>120 characters per second</b>. With a parity bit and 2 stop bits: 8/12 = <b>66.7%</b>.", "Numerical: asynchronous overhead")
+ key("Polar NRZ-L (RS-232), NRZ-I (1 = invert; USB, FDDI), RZ (3 levels, r = 1/2), <b>Manchester</b> (mid-bit transition, self-clocking, no DC, 2× baud; <b>10 Mbps Ethernet</b>), <b>differential Manchester</b> (0 = transition at start; <b>Token Ring 802.5</b>), "
      "<b>AMI</b> (0 = 0 V, 1s alternate; T1/E1; no DC), pseudoternary (opposite), <b>2B1Q</b> (2 bits/4 levels; ISDN), <b>MLT-3</b> (100Base-TX), 8B6T (100Base-T4), 4D-PAM5 (1000Base-T). "
      "4B/5B (≤ 3 zeros in a row, 100 → 125 Mbps), 8B/10B (1 → 1.25 Gbps; GigE fibre, PCIe, SATA, USB 3.0), 64B/66B (10GbE). <b>B8ZS</b> 8 zeros → 000VB0VB (T1, USA); <b>HDB3</b> 4 zeros → 000V (odd) / B00V (even) (E1, Europe/India). "
      "Async: start bit 0, stop bit 1; 8N1 = 80% efficient.", "Most likely to be asked")
)),

S("n-modulation", "Modulation: Digital-to-Analog, Analog-to-Analog and Analog-to-Digital (PCM)", (
plain("Many channels (telephone lines, radio bands) can only carry signals in a certain frequency range. <b>Modulation</b> puts the data onto a high-frequency <b>carrier</b> wave by changing one of its three properties: <b>amplitude</b>, <b>frequency</b> or <b>phase</b>. The reverse, analog-to-digital conversion (<b>PCM</b>), turns voice into bits.",
      analogy="The carrier is like a steady train. Modulation is how you load your message onto it: change the number of coaches (amplitude), the speed (frequency) or the departure time (phase). At the destination, the station master reads off the change to recover the message.")
+ h("Digital-to-analog: shift keying")
+ table(["Technique", "What changes", "Bits per symbol", "Bandwidth (Forouzan)", "Notes / use"],
  ["<b>ASK</b> (amplitude shift keying)", "Amplitude (e.g. 1 = carrier on, 0 = off: <b>OOK</b>, on-off keying)", "1 (binary)", "B = (1 + d) × S", "Simple; <b>most affected by noise</b>; used for light in <b>optical fibre</b>"],
  ["<b>FSK</b> (frequency shift keying)", "Frequency: one frequency for 0, another for 1", "1 (BFSK)", "B = (1 + d) × S + 2Δf", "Resists noise better than ASK but needs <b>most bandwidth</b>; early 300 bps modems (Bell 103), caller ID"],
  ["<b>PSK</b> (phase shift keying)", "Phase: BPSK 0° and 180°; QPSK four phases; 8-PSK eight", "BPSK 1, <b>QPSK 2</b>, 8-PSK 3", "Same as ASK", "<b>Least affected by noise</b>; Wi-Fi, satellites"],
  ["<b>QAM</b> (quadrature amplitude modulation)", "<b>Both amplitude and phase</b>", "16-QAM 4, 64-QAM 6, 256-QAM 8, 1024-QAM 10", "Same as ASK", "Highest data rate per hertz: DSL, cable modems, Wi-Fi 5/6, 4G/5G"])
+ ul("<b>d</b> is a factor between 0 and 1 that depends on filtering. With d = 0, the bandwidth equals the baud rate S.",
     "For M points (symbols), bits per symbol = <b>log<sub>2</sub> M</b>; bit rate = baud × log<sub>2</sub> M.",
     "Order of noise resistance: <b>PSK &gt; FSK &gt; ASK</b>. Order of bandwidth needed: FSK highest.",
     "QAM is ASK + PSK combined. Its <b>constellation diagram</b> plots each symbol as a point: distance from the centre = amplitude, angle = phase.")
+ _constellation_svg()
+ example("Available bandwidth 100 kHz, ASK with d = 1. Baud S = B/(1 + d) = 100,000/2 = <b>50 kbaud</b>; with 1 bit per symbol, <b>N = 50 kbps</b>. "
          "BFSK on the same 100 kHz with carriers 50 kHz apart (2Δf = 50 kHz), d = 1: S = (100 − 50)/2 = <b>25 kbaud</b> = 25 kbps.", "Numerical: ASK and FSK (Forouzan)")
+ example("A modem sends <b>1000 baud</b> using 16-QAM. Bits per symbol = log<sub>2</sub> 16 = 4. Bit rate = <b>4000 bps</b>. "
          "QPSK at 12 Mbps: 2 bits per symbol → <b>6 Mbaud</b>, and with d = 0 a bandwidth of 6 MHz. "
          "A constellation of 64 points carries <b>6 bits</b>; 256-QAM carries <b>8 bits</b>; 1024-QAM (Wi-Fi 6) carries <b>10 bits</b>.", "Numerical: bits per symbol")
+ h("Modems")
+ ul("<b>Modem</b> = <b>mo</b>dulator + <b>dem</b>odulator. It turns the computer's digital signal into an analog signal for the telephone line and back. Works at the <b>physical layer</b>.",
     "ITU-T standards: <b>V.32</b> 9.6 kbps (32-QAM with trellis coding), V.32bis 14.4 kbps, <b>V.34bis 33.6 kbps</b>, <b>V.90 56 kbps down / 33.6 up</b>, <b>V.92 56 down / 48 up</b>.",
     "A <b>DSL modem</b>, <b>cable modem</b> and <b>optical ONT</b> do the same job for other access lines (section [[n-wireless-media]]).")
+ h("Analog-to-analog: AM, FM, PM")
+ table(["Method", "What changes", "Bandwidth", "Broadcast band (India/ITU)"],
  ["<b>AM</b> (amplitude modulation)", "Carrier amplitude follows the audio", "<b>B<sub>AM</sub> = 2B</b> (B = audio bandwidth)", "<b>530–1700 kHz</b>; audio about 5 kHz → <b>10 kHz</b> per station (MF band, ground wave)"],
  ["<b>FM</b> (frequency modulation)", "Carrier frequency follows the audio", "<b>B<sub>FM</sub> = 2(1 + β)B</b> (Carson's rule; β often 4)", "<b>88–108 MHz</b>; audio 15 kHz; <b>200 kHz</b> per station (VHF, line of sight)"],
  ["<b>PM</b> (phase modulation)", "Carrier phase follows the audio", "B<sub>PM</sub> = 2(1 + β)B", "Used in some systems; simpler hardware than FM"])
+ example("AM radio band 530–1700 kHz with 10 kHz per station: (1700 − 530)/10 = <b>117</b> channels in theory. FM 88–108 MHz with 200 kHz per station: 20 MHz / 0.2 MHz = <b>100</b> channels (in practice alternate channels are left empty). "
          "FM with audio bandwidth 15 kHz and β = 5: B = 2 × 6 × 15 = <b>180 kHz</b>.", "Numerical: AM and FM")
+ trap("FM is <b>less affected by noise</b> than AM (noise mainly changes amplitude), but FM needs much <b>more bandwidth</b> (200 kHz vs 10 kHz per station). AM bandwidth is <b>twice</b> the audio bandwidth.")
+ h("Analog-to-digital: Pulse Code Modulation (PCM)")
+ ol("<b>Sampling</b>: measure the analog signal at regular intervals. <b>Nyquist sampling theorem</b>: sample at least at <b>twice the highest frequency</b> (f<sub>s</sub> ≥ 2 f<sub>max</sub>). Sampling types: ideal (impulse), natural, <b>flat-top</b> (sample-and-hold, most common). Result: PAM (pulse amplitude modulation) samples.",
     "<b>Quantisation</b>: round each sample to the nearest of <b>L levels</b>. Step size Δ = (V<sub>max</sub> − V<sub>min</sub>)/L. The rounding causes <b>quantisation error</b>; SNR<sub>dB</sub> = <b>6.02 n<sub>b</sub> + 1.76</b> (n<sub>b</sub> = bits per sample). Each extra bit adds about 6 dB. <b>Companding</b> (non-uniform quantisation) uses finer steps for quiet sounds: <b>μ-law</b> (North America, Japan) and <b>A-law</b> (Europe, India).",
     "<b>Encoding</b>: write each level as n<sub>b</sub> = log<sub>2</sub> L bits.",
     "<b>Bit rate</b> = sampling rate × bits per sample = f<sub>s</sub> × n<sub>b</sub>. Minimum bandwidth of the PCM signal ≈ n<sub>b</sub> × B<sub>analog</sub>.")
+ example("Telephone voice is limited to about <b>4 kHz</b>. Sampling rate = 2 × 4000 = <b>8000 samples/s</b> (one sample every 125 μs). With <b>8 bits</b> per sample: bit rate = 8000 × 8 = <b>64 kbps</b> — this is <b>DS0</b>, the basic channel of T1/E1 and ISDN (ITU-T G.711). Minimum bandwidth of this PCM signal ≈ 8 × 4 = 32 kHz.", "Numerical: telephone PCM")
+ example("Audio CD: 44.1 kHz sampling × 16 bits × 2 channels = <b>1,411,200 bps ≈ 1.41 Mbps</b>. "
          "A signal up to 20 kHz must be sampled at least at <b>40 kHz</b>. "
          "SQNR for 8 bits = 6.02 × 8 + 1.76 = <b>49.92 dB</b>; for 16 bits ≈ <b>98.08 dB</b>. "
          "A signal from −20 V to +20 V with 8 levels: Δ = 40/8 = <b>5 V</b>.", "Numerical: PCM variants")
+ h("Delta modulation (DM)")
+ ul("Sends only <b>1 bit per sample</b>: 1 = signal went up by one step δ, 0 = went down. Much simpler than PCM, but needs a much higher sampling rate.",
     "<b>Slope overload</b>: signal rises faster than the steps can follow (step too small). <b>Granular noise</b>: the output jitters around a flat signal (step too big).",
     "<b>Adaptive DM</b> changes the step size to reduce both problems.")
+ trap("Nyquist <b>sampling</b> rate = 2 × the <b>highest frequency</b> of a low-pass signal (4 kHz voice → 8000 samples/s), <b>not</b> 2 × the bandwidth. (For band-pass signals the rule is different; exams use the low-pass case.) The 64 kbps voice channel = 8000 × 8.")
+ key("Shift keying: ASK (amplitude; OOK in fibre; most noise-prone), FSK (frequency; most bandwidth), PSK (phase; most noise-resistant; BPSK 1, QPSK 2, 8-PSK 3 bits), QAM (amplitude + phase; 16 → 4, 64 → 6, 256 → 8 bits). Bits/symbol = log<sub>2</sub> M; ASK/PSK bandwidth = (1 + d)S. "
      "Modem standards: V.32 9.6k, V.34 33.6k, V.90 56k down/33.6k up, V.92. AM bandwidth 2B (530–1700 kHz, 10 kHz/station); FM 2(1 + β)B (88–108 MHz, 200 kHz/station). "
      "PCM: sample (≥ 2f<sub>max</sub>), quantise, encode; voice 8000 × 8 = <b>64 kbps</b>; SQNR = 6.02n + 1.76 dB; companding μ-law (USA) / A-law (Europe, India). Delta modulation: 1 bit/sample; slope overload and granular noise.", "Most likely to be asked")
)),

S("n-mux", "Multiplexing: FDM, WDM, TDM; T1/E1 and SONET/SDH", (
plain("<b>Multiplexing</b> lets several signals share one link. A <b>multiplexer (MUX)</b> combines them at one end; a <b>demultiplexer (DEMUX)</b> separates them at the other. <b>FDM</b> gives each signal its own frequency band; <b>WDM</b> its own colour of light; <b>TDM</b> its own time slot.",
      analogy="FDM is a highway with separate lanes: every car drives at the same time in its own lane. TDM is a single-lane bridge where cars from different roads take turns. WDM is FDM with light: different colours share one glass fibre like a rainbow.")
+ h("The three basic methods")
+ table(["Method", "Shares", "Signal type", "Key points", "Examples"],
  ["<b>FDM</b> (frequency division)", "Bandwidth: each channel gets a frequency band, all send at the same time", "Analog", "<b>Guard bands</b> (unused strips) between channels prevent overlap", "AM/FM radio, broadcast and cable TV, 1G cellular (AMPS, 30 kHz channels), ADSL (voice and data bands)"],
  ["<b>WDM</b> (wavelength division)", "Light wavelengths (colours) on one fibre", "Analog (optical)", "Combined and separated with a <b>prism</b> or diffraction grating. <b>DWDM</b> = dense (many closely spaced wavelengths, 40–160 channels); <b>CWDM</b> = coarse (fewer, cheaper)", "Long-haul and undersea fibre, metro rings"],
  ["<b>TDM</b> (time division)", "Time: each input gets a slot in turn on a high-rate link", "Digital (can carry digitised analog)", "<b>Synchronous</b> or <b>statistical</b>", "T1/E1, SONET/SDH, GSM (8 slots per carrier)"])
+ h("FDM numericals")
+ example("Five channels, each 100 kHz wide, are multiplexed with <b>10 kHz guard bands</b> between them. Guard bands = 5 − 1 = 4. Minimum link bandwidth = 5 × 100 + 4 × 10 = <b>540 kHz</b>. "
          "Without guard bands, 12 voice channels of 4 kHz need 12 × 4 = <b>48 kHz</b> (this is the analog 'group').", "Numerical: FDM bandwidth (Forouzan)")
+ table(["Analog hierarchy (AT&amp;T)", "Voice channels", "Bandwidth"],
  ["Group", "12", "48 kHz"], ["Supergroup (5 groups)", "60", "240 kHz"], ["Master group (10 supergroups)", "600", "2.52 MHz"], ["Jumbo group (6 master groups)", "3600", "16.984 MHz"])
+ h("Synchronous TDM")
+ ul("Each input gets <b>one fixed slot in every frame</b>, whether it has data or not; empty slots are <b>wasted</b>.",
     "If n inputs each send at R bps: output rate = <b>n × R</b> (plus framing bits); frame duration = duration of one input slot; each output slot is <b>n times shorter</b> than an input slot.",
     "<b>Interleaving</b>: the MUX takes one unit (bit, byte) from each input in turn. Slots carry <b>no address</b>; position tells whose data it is.",
     "<b>Framing bits</b> (e.g. alternating 1, 0) keep MUX and DEMUX in step. Inputs at different rates are handled by <b>multilevel multiplexing</b>, <b>multiple-slot allocation</b> or <b>pulse stuffing</b> (adding dummy bits).")
+ example("Four inputs of <b>1 kbps</b> each, 1 bit per slot. Input bit duration = 1 ms; <b>frame duration = 1 ms</b>; output rate = 4 × 1 kbps = <b>4 kbps</b>; output bit (slot) duration = 1/4000 s = <b>250 μs</b>. "
          "With one framing bit per frame: each frame = 5 bits, 1000 frames/s → <b>5 kbps</b>.", "Numerical: synchronous TDM")
+ example("Four sources each send <b>250 characters per second</b>; one character (8 bits) per slot; 1 framing bit per frame. "
          "Each source = 250 × 8 = 2000 bps. Duration of a character = 1/250 = 4 ms. Frame rate = 250 frames/s; frame duration = <b>4 ms</b>. "
          "Bits per frame = 4 × 8 + 1 = <b>33</b>. Link rate = 250 × 33 = <b>8250 bps</b>.", "Numerical: character-interleaved TDM (Forouzan)")
+ h("Statistical TDM")
+ ul("Slots are given <b>only to inputs that have data</b>, so no slot is wasted.",
     "Each slot must carry an <b>address</b> (and sometimes a length) because position no longer identifies the owner.",
     "The output link rate can be <b>less than the sum</b> of input rates (it is sized for the average, not the peak). Frames need no synchronisation bits.",
     "Synchronous TDM wastes slots but is simple; statistical TDM is efficient but needs addressing and buffers. Packet switching is statistical multiplexing.")
+ h("Digital hierarchy: T-lines (North America, Japan) and E-lines (Europe, India)")
+ table(["Service", "Rate", "Voice channels", "Made of"],
  ["<b>DS-0</b>", "64 kbps", "1", "8000 samples × 8 bits"],
  ["<b>DS-1 / T1</b>", "<b>1.544 Mbps</b>", "<b>24</b>", "24 × 64 kbps = 1.536 Mbps + 8 kbps framing"],
  ["DS-2 / T2", "6.312 Mbps", "96", "4 T1 + overhead"],
  ["<b>DS-3 / T3</b>", "<b>44.736 Mbps</b>", "672", "7 T2 + overhead"],
  ["DS-4 / T4", "274.176 Mbps", "4032", "6 T3 + overhead"],
  ["<b>E1</b>", "<b>2.048 Mbps</b>", "<b>30</b> (+2 for framing and signalling = 32 slots)", "32 × 64 kbps"],
  ["E2", "8.448 Mbps", "120", "4 E1 + overhead"], ["E3", "34.368 Mbps", "480", "4 E2 + overhead"], ["E4", "139.264 Mbps", "1920", "4 E3 + overhead"])
+ example("T1 frame: 24 channels × 8 bits + <b>1 framing bit</b> = <b>193 bits</b>. Frames per second = 8000 (one every 125 μs). Line rate = 193 × 8000 = <b>1.544 Mbps</b>; framing overhead = 8 kbps. "
          "E1: 32 × 8 = 256 bits per frame × 8000 = <b>2.048 Mbps</b>. "
          "Note T2 = 6.312 Mbps, not 4 × 1.544 = 6.176 Mbps: higher levels add their own overhead.", "Numerical: T1 and E1 frames")
+ h("SONET / SDH (optical TDM)")
+ table(["SONET (ANSI, USA)", "SDH (ITU-T)", "Rate (Mbps)"],
  ["STS-1 / OC-1", "—", "<b>51.84</b>"], ["STS-3 / <b>OC-3</b>", "<b>STM-1</b>", "<b>155.52</b>"], ["STS-12 / OC-12", "STM-4", "622.08"],
  ["STS-48 / OC-48", "STM-16", "2488.32 (≈ 2.5 Gbps)"], ["STS-192 / OC-192", "STM-64", "9953.28 (≈ 10 Gbps)"], ["STS-768 / OC-768", "STM-256", "39,813.12 (≈ 40 Gbps)"])
+ ul("STS = Synchronous Transport Signal (electrical); OC = Optical Carrier; STM = Synchronous Transport Module. STS-n = n × 51.84 Mbps; STM-n = STS-3n.",
     "An STS-1 frame is <b>9 rows × 90 columns</b> of bytes = 810 bytes, sent <b>8000 times a second</b> (every 125 μs): 810 × 8 × 8000 = <b>51.84 Mbps</b>. Three columns are transport overhead; the 87-column payload envelope carries 50.112 Mbps; user data (86 columns) 49.536 Mbps.",
     "Devices: STS multiplexer, regenerator, add/drop multiplexer. Usually built as self-healing <b>rings</b>.")
+ trap("T1 = <b>1.544 Mbps, 24 channels</b>; E1 = <b>2.048 Mbps, 32 slots (30 voice)</b>. India uses the <b>E</b> hierarchy. OC-3 = STM-1 = 155.52 Mbps (STM-1 is <b>not</b> OC-1). Synchronous TDM wastes empty slots; statistical TDM needs an address in each slot.")
+ key("FDM (analog; guard bands; radio, TV, AMPS), WDM (light; prism; DWDM), TDM (digital; synchronous = fixed slots, wasted if idle; statistical = on demand, address per slot, link &lt; sum of inputs). "
      "FDM: 5 × 100 kHz + 4 × 10 kHz guard = 540 kHz. Sync TDM: n inputs of R → nR; slot n times shorter. "
      "DS-0 64 kbps; <b>T1 1.544 Mbps</b> (24 ch, 193-bit frame × 8000); T3 44.736 Mbps (672 ch); <b>E1 2.048 Mbps</b> (32 slots, 30 voice); E3 34.368 Mbps. "
      "SONET STS-1/OC-1 51.84 Mbps (9 × 90 bytes × 8000/s); OC-3 = STM-1 = 155.52; OC-12 = STM-4 = 622.08; OC-48 ≈ 2.5 G; OC-192 ≈ 10 G.", "Most likely to be asked")
)),

S("n-spread", "Spread Spectrum: FHSS, DSSS and CDMA Codes", (
plain("<b>Spread spectrum</b> deliberately spreads a signal over a <b>much wider bandwidth</b> than it needs. This sounds wasteful, but it makes the signal hard to jam, hard to eavesdrop on, and lets many users share the same band. It started in the military; Wi-Fi, Bluetooth, GPS and 3G CDMA all use it.",
      analogy="Whispering a secret by hopping between many rooms in a fixed order that only your friend knows (FHSS), or by saying every word as a long, agreed pattern of syllables that your friend can pick out of a crowded hall (DSSS/CDMA).")
+ h("Two principles")
+ ul("The spread bandwidth B<sub>SS</sub> is much greater than the original bandwidth B.",
     "The spreading is done by a code (pseudorandom noise, <b>PN</b>) that is independent of the data and known only to sender and receiver.")
+ h("FHSS vs DSSS")
+ table(["Feature", "<b>FHSS</b> (frequency hopping)", "<b>DSSS</b> (direct sequence)"],
  ["Idea", "Carrier <b>jumps</b> between M frequencies in a pseudorandom order; stays at each for a short dwell time", "Each data bit is replaced by <b>n chips</b> (a spreading code); chip rate = n × bit rate"],
  ["Bandwidth", "M × B (only one narrow channel used at any instant)", "n × B (whole band used all the time)"],
  ["Resistance", "Interference hits only some hops; hard to follow without the hop pattern", "Narrow-band interference is spread thin and ignored by the receiver"],
  ["Examples", "<b>Bluetooth</b>: 79 channels of 1 MHz in 2.4 GHz, <b>1600 hops/s</b> (625 μs per slot); original 802.11 (1–2 Mbps)", "<b>802.11b</b>: 11-chip <b>Barker</b> code (1 Mbps → 11 Mchips/s); GPS; 3G W-CDMA"],
  ["History", "Patented in 1942 by actress <b>Hedy Lamarr</b> and George Antheil for torpedo guidance", "Developed for military radio"])
+ ul("<b>Processing gain</b> = spread bandwidth / data bandwidth (≈ chips per bit). For 802.11b's 11-chip code: 10 log 11 ≈ <b>10.4 dB</b>.",
     "Bluetooth slot time = 1/1600 s = <b>625 μs</b>.")
+ h("CDMA: code division multiple access")
+ plain("In CDMA, every station sends <b>at the same time on the same frequency</b>, but each uses its own code (chip sequence). The codes are <b>orthogonal</b>: the inner product of two different codes is 0, and of a code with itself is N (the code length). The receiver multiplies the combined signal by the wanted station's code, adds up, and divides by N: everybody else's data cancels out.",
        analogy="A room where pairs of people talk at once in different languages. You hear everything, but you only understand your own language; the rest is background noise.")
+ ul("Data encoding: bit <b>0 → −1</b>, bit <b>1 → +1</b>, <b>silent → 0</b>.",
     "Walsh tables: W<sub>1</sub> = [+1]; W<sub>2N</sub> = [[W<sub>N</sub>, W<sub>N</sub>], [W<sub>N</sub>, −W<sub>N</sub>]]. Each row is one station's code. Number of stations must be a power of 2.",
     "Properties: c<sub>i</sub> · c<sub>i</sub> = N; c<sub>i</sub> · c<sub>j</sub> = 0 for i ≠ j; c<sub>i</sub> · (−c<sub>i</sub>) = −N.")
+ table(["Station", "Walsh code (W<sub>4</sub> row)"],
  ["1", "+1 +1 +1 +1"], ["2", "+1 −1 +1 −1"], ["3", "+1 +1 −1 −1"], ["4", "+1 −1 −1 +1"])
+ example("Station 1 sends 0 (d = −1), station 2 sends 1 (+1), station 3 is silent (0), station 4 sends 1 (+1). "
          "<br>Channel signal = −1·[+1 +1 +1 +1] + 1·[+1 −1 +1 −1] + 0 + 1·[+1 −1 −1 +1] = <b>[+1, −3, −1, −1]</b>. "
          "<br>Decode station 1: [+1, −3, −1, −1] · [+1 +1 +1 +1] = 1 − 3 − 1 − 1 = −4; ÷ 4 = <b>−1 → bit 0</b>. "
          "<br>Station 2: (1 + 3 − 1 + 1)/4 = 4/4 = <b>+1 → bit 1</b>. Station 3: (1 − 3 + 1 + 1)/4 = <b>0 → silent</b>. Station 4: (1 + 3 + 1 − 1)/4 = <b>+1 → bit 1</b>.", "Worked example: CDMA decoding")
+ trap("In CDMA all stations use the <b>same frequency at the same time</b>; separation is by <b>code</b>, not by frequency (FDMA) or time (TDMA). Bit 0 is sent as <b>−1</b>, not 0; 0 means 'silent'. Bluetooth uses <b>FHSS</b>; 802.11b uses <b>DSSS</b> (Barker code); later Wi-Fi uses OFDM.")
+ key("Spread spectrum: B<sub>SS</sub> ≫ B, spreading by a PN code; resists jamming and eavesdropping. FHSS: hop between frequencies (Bluetooth 79 × 1 MHz, 1600 hops/s, 625 μs; Hedy Lamarr 1942). DSSS: each bit → n chips (802.11b 11-chip Barker; processing gain ≈ 10.4 dB). "
      "CDMA: same time, same band, orthogonal Walsh codes; 0 → −1, 1 → +1, silent → 0; decode = (signal · code)/N. Walsh: W<sub>2N</sub> = [[W, W], [W, −W]]. Channelisation methods FDMA/TDMA/CDMA: section [[n-mac]].", "Most likely to be asked")
)),

S("n-media", "Guided Media: Twisted Pair, Coaxial Cable and Optical Fibre", (
plain("<b>Transmission media</b> are the physical paths that carry signals. <b>Guided</b> (wired) media keep the signal inside a cable: twisted pair, coaxial cable and optical fibre. <b>Unguided</b> media send it through the air (section [[n-wireless-media]]). The media are sometimes called 'layer 0', below the physical layer.",
      analogy="Guided media are like water pipes: the water (signal) stays inside and goes only where the pipe goes. Copper pipes are cheap but leak a bit (interference); glass fibre is like a perfectly smooth tube that carries water far with almost no loss.")
+ h("Twisted-pair cable")
+ ul("Two insulated copper wires twisted together. <b>Twisting</b> makes both wires pick up the same noise, which cancels at the receiver; it also reduces <b>crosstalk</b> between pairs. More twists per metre = better quality.",
     "<b>UTP</b> (unshielded twisted pair): cheap, flexible, most common in LANs and telephone lines. <b>STP</b> (shielded): has a metal foil or braid around the pairs; less noise, costlier, bulkier (IBM Token Ring used STP). Modern names: U/UTP, F/UTP, S/FTP.",
     "Connector: <b>RJ-45</b> (8P8C, 8 pins) for Ethernet; <b>RJ-11</b> (6 positions, 2 or 4 wires) for telephones. Maximum Ethernet segment on twisted pair: <b>100 m</b>.")
+ table(["Category", "Bandwidth", "Typical speed / use"],
  ["Cat 1", "—", "Telephone voice only"], ["Cat 2", "4 MHz", "4 Mbps (old token ring)"],
  ["<b>Cat 3</b>", "16 MHz", "<b>10 Mbps</b> (10Base-T), telephone"], ["Cat 4", "20 MHz", "16 Mbps token ring"],
  ["<b>Cat 5</b>", "100 MHz", "<b>100 Mbps</b> (100Base-TX)"], ["<b>Cat 5e</b> (enhanced)", "100 MHz", "<b>1 Gbps</b> (1000Base-T), most common in offices"],
  ["<b>Cat 6</b>", "250 MHz", "1 Gbps; 10 Gbps up to about 55 m"], ["<b>Cat 6a</b>", "500 MHz", "<b>10 Gbps to 100 m</b> (10GBase-T)"],
  ["Cat 7 / 7a", "600 / 1000 MHz", "10 Gbps+, fully shielded (S/FTP); ISO class F, not a TIA standard"],
  ["<b>Cat 8</b>", "2000 MHz", "<b>25/40 Gbps up to 30 m</b> (data-centre links)"])
+ h("RJ-45 wiring: T568A and T568B")
+ table(["Pin", "T568A", "T568B"],
  ["1", "White-green", "<b>White-orange</b>"], ["2", "Green", "<b>Orange</b>"], ["3", "White-orange", "<b>White-green</b>"], ["4", "Blue", "Blue"],
  ["5", "White-blue", "White-blue"], ["6", "Orange", "<b>Green</b>"], ["7", "White-brown", "White-brown"], ["8", "Brown", "Brown"])
+ ul("The two standards just <b>swap the orange and green pairs</b> (pins 1–2 with 3–6). 10/100 Mbps Ethernet uses only pins <b>1, 2 (transmit)</b> and <b>3, 6 (receive)</b>; Gigabit uses all four pairs.",
     "<b>Straight-through</b> cable: same standard at both ends (B–B or A–A). Joins <b>unlike</b> devices: PC–switch, PC–hub, switch–router.",
     "<b>Crossover</b> cable: T568A at one end, T568B at the other (transmit pins meet receive pins). Joins <b>like</b> devices: PC–PC, switch–switch, hub–hub, router–router, and also <b>PC–router</b> directly (both use the same pin roles).",
     "<b>Rollover</b> (console) cable: pin order fully reversed (1↔8); joins a PC's serial port to a router's or switch's console port.",
     "<b>Auto-MDIX</b> on modern ports detects the cable type and swaps pairs automatically, so either cable works.")
+ h("Coaxial cable")
+ ul("Built from the centre out: <b>copper core</b>, insulating layer (dielectric), <b>braided metal shield</b> (outer conductor), plastic jacket. The shield makes coax far better than twisted pair against noise, and it carries higher frequencies.",
     "Connectors: <b>BNC</b> (Bayonet Neill–Concelman) connector, BNC <b>T-connector</b> (to tap a device onto a bus), BNC <b>terminator</b> (50 Ω, at both ends of a bus); <b>F-type</b> screw connector for cable TV; <b>vampire tap</b> for thick Ethernet.",
     "Uses: cable TV, older Ethernet (bus), CCTV, the coax part of HFC cable-Internet networks.")
+ table(["RG rating", "Impedance", "Use"],
  ["<b>RG-59</b>", "<b>75 Ω</b>", "Cable TV, CCTV (older)"], ["RG-6", "75 Ω", "Modern cable TV, satellite dish, cable Internet"],
  ["<b>RG-58</b>", "<b>50 Ω</b>", "<b>Thin Ethernet</b> (10Base2, 'thinnet', 185 m)"], ["<b>RG-11</b> (and RG-8)", "50 Ω", "<b>Thick Ethernet</b> (10Base5, 'thicknet', 500 m)"])
+ h("Optical fibre")
+ ul("Carries data as <b>pulses of light</b> in a thin glass (or plastic) strand. Structure: <b>core</b> (higher refractive index) surrounded by <b>cladding</b> (lower refractive index), then a buffer coating and jacket.",
     "Light stays inside by <b>total internal reflection (TIR)</b>: when light in the denser core hits the cladding at an angle greater than the <b>critical angle</b> (sin θ<sub>c</sub> = n<sub>2</sub>/n<sub>1</sub>), it reflects back completely.",
     "Light in glass travels at about c/n = 3 × 10<sup>8</sup>/1.5 = <b>2 × 10<sup>8</sup> m/s</b>.",
     "Each fibre carries light one way, so a link normally uses a <b>pair</b> of fibres (or WDM on one fibre).")
+ table(["Mode", "Core diameter", "Light source", "How light travels", "Distance / use"],
  ["<b>Multimode step-index</b>", "50–100 μm (e.g. 62.5 μm)", "LED", "Many paths (modes) zig-zag; sharp core/cladding boundary; different paths arrive at different times (<b>modal dispersion</b>)", "Shortest; least bandwidth"],
  ["<b>Multimode graded-index</b>", "50 or 62.5 μm", "LED / VCSEL laser", "Refractive index falls gradually from centre to edge, so outer rays speed up and paths arrive together; light curves smoothly", "LANs, inside buildings, up to a few hundred metres at high speed (850 nm)"],
  ["<b>Single-mode</b> (monomode)", "<b>8–10 μm</b> (cladding 125 μm)", "<b>Laser</b>", "Only one path, almost straight; no modal dispersion", "<b>Longest distance, highest bandwidth</b>: long-haul, undersea, FTTH (1310 and 1550 nm windows)"])
+ ul("Wavelength windows: <b>850 nm</b> (multimode), <b>1310 nm</b>, <b>1550 nm</b> (lowest loss, about 0.2 dB/km). Sizes written as core/cladding: 62.5/125, 50/125, 9/125 μm.",
     "Connectors: <b>SC</b> (subscriber / square, push-pull), <b>ST</b> (straight tip, bayonet twist), <b>LC</b> (Lucent / little connector, small form factor, common in SFP modules), MT-RJ (duplex), FC (screw-on).",
     "<b>Advantages</b>: very high bandwidth, very low attenuation (repeaters every 50+ km vs 5 km for copper), <b>immune to electromagnetic interference</b>, light weight, hard to tap (secure), no sparks or ground loops.",
     "<b>Disadvantages</b>: installation and splicing need skill, one-way light (needs two fibres), costlier interfaces, fragile (bending breaks it).")
+ example("Core index n<sub>1</sub> = 1.50, cladding n<sub>2</sub> = 1.46. Critical angle θ<sub>c</sub> = sin<sup>−1</sup>(1.46/1.50) ≈ <b>76.7°</b> (measured from the normal). Light hitting the boundary at more than this stays in the core. Speed of light in the core = 3 × 10<sup>8</sup>/1.5 = <b>2 × 10<sup>8</sup> m/s</b>.", "Numerical: critical angle")
+ h("Comparison of guided media")
+ table(["Feature", "Twisted pair", "Coaxial", "Optical fibre"],
  ["Signal", "Electrical", "Electrical", "<b>Light</b>"],
  ["Bandwidth", "Lowest", "Medium", "<b>Highest</b>"],
  ["Noise immunity", "Low (twisting helps)", "Good (shield)", "<b>Excellent</b> (no EMI)"],
  ["Attenuation", "Highest", "Medium", "<b>Lowest</b>"],
  ["Cost", "<b>Cheapest</b>", "Medium", "Highest (interfaces)"],
  ["Use", "LAN, telephone", "Cable TV, old Ethernet", "Backbones, long-haul, FTTH"])
+ h("Ethernet media names")
+ p("Read '10Base-T' as: <b>10</b> = speed in Mbps; <b>Base</b> = baseband; <b>T</b> = twisted pair (a number like 5 or 2 instead means about 500 m or 200 m of coax; <b>F</b> = fibre; <b>X</b> = uses block coding 4B/5B or 8B/10B). Full list of Ethernet generations: section [[n-ethernet]].")
+ table(["Name", "Medium", "Max segment", "Topology / coding"],
  ["<b>10Base5</b>", "Thick coax (RG-8/11), vampire taps", "<b>500 m</b>", "Bus; Manchester"],
  ["<b>10Base2</b>", "Thin coax (RG-58), BNC", "<b>185 m</b>", "Bus; Manchester"],
  ["<b>10Base-T</b>", "UTP Cat 3, 2 pairs", "<b>100 m</b>", "Star (hub); Manchester"],
  ["10Base-F", "Fibre (pair)", "2000 m", "Star; Manchester"],
  ["<b>100Base-TX</b>", "UTP Cat 5, 2 pairs", "100 m", "4B/5B + MLT-3"],
  ["100Base-FX", "Fibre (pair)", "412 m (half-duplex) / 2 km (full-duplex, multimode)", "4B/5B + NRZ-I"],
  ["100Base-T4", "UTP Cat 3, 4 pairs", "100 m", "8B6T"],
  ["<b>1000Base-T</b>", "UTP Cat 5e, 4 pairs", "100 m", "4D-PAM5"],
  ["1000Base-SX", "Multimode fibre, short-wave 850 nm", "≈ 550 m", "8B/10B"],
  ["1000Base-LX", "Single-mode (or multimode), long-wave 1310 nm", "≈ 5 km", "8B/10B"],
  ["1000Base-CX", "Shielded copper (twinax)", "25 m", "8B/10B"],
  ["10GBase-T", "Cat 6a", "100 m", "PAM-16 (LDPC)"],
  ["10GBase-SR / LR / ER", "MM fibre / SM fibre / SM fibre", "≈ 300 m / 10 km / 40 km", "64B/66B"])
+ trap("<b>Straight-through</b> for <b>unlike</b> devices (PC–switch, switch–router); <b>crossover</b> for <b>like</b> devices (PC–PC, switch–switch, router–router) <b>and PC–router</b>. T568A and T568B differ only in the <b>orange and green</b> pairs.")
+ trap("<b>RG-59 = 75 Ω (cable TV)</b>; RG-58 = 50 Ω (thin Ethernet). Single-mode fibre uses a <b>laser</b> and a <b>thin core (≈ 9 μm)</b> and goes farthest; multimode uses an LED and a thicker core. In graded-index fibre the refractive index <b>decreases</b> from the centre outwards. 10Base2 reaches <b>185 m</b>, not 200 m.")
+ key("Twisted pair: twisting cuts crosstalk/EMI; UTP vs STP; RJ-45 (8P8C) for LAN, RJ-11 for phone; 100 m limit. Cat 3 = 10 Mbps, Cat 5 = 100 Mbps, Cat 5e = 1 Gbps, Cat 6 = 1 G (10 G to 55 m, 250 MHz), Cat 6a = 10 G at 100 m (500 MHz), Cat 8 = 25/40 G at 30 m. "
      "T568B pin 1 = white-orange; straight for unlike, crossover for like (and PC–router), rollover for console. Coax: core, insulator, braid, jacket; RG-59/RG-6 75 Ω TV; RG-58 50 Ω thinnet; BNC, T, terminator. "
      "Fibre: TIR, core n &gt; cladding n; multimode step / graded (LED, 50/62.5 μm), single-mode (laser, 8–10 μm, longest); 850/1310/1550 nm; SC/ST/LC; immune to EMI. 10Base5 500 m, 10Base2 185 m, 10Base-T 100 m.", "Most likely to be asked")
)),

S("n-wireless-media", "Unguided Media, Satellites and Access Networks", (
plain("<b>Unguided</b> (wireless) media carry electromagnetic waves through air, vacuum or water, without a conductor. They are grouped by frequency: <b>radio waves</b> spread in all directions, <b>microwaves</b> travel in narrow straight beams, and <b>infrared</b> works only over short distances in a room. The second half of this section covers <b>access networks</b>: how a home or office connects to an ISP.",
      analogy="Radio waves are like a public announcement over loudspeakers: anyone nearby hears it, even through walls. Microwaves are like a torch beam: they go far but only straight, so the two ends must 'see' each other. Infrared is like a TV remote: it works only in the same room and is blocked by walls.")
+ h("Radio, microwave and infrared (Forouzan's ranges)")
+ table(["Type", "Frequency range", "Direction", "Properties", "Uses"],
  ["<b>Radio waves</b>", "<b>3 kHz – 1 GHz</b>", "<b>Omnidirectional</b>", "Pass through walls; long range at low frequencies; prone to interference; antennas need no alignment", "AM/FM radio, TV, maritime radio, paging, cordless phones"],
  ["<b>Microwaves</b>", "<b>1 – 300 GHz</b>", "<b>Unidirectional</b> (narrow beam)", "Line of sight; antennas must be <b>aligned</b> (parabolic dish, horn); do not pass through walls well; higher frequencies absorbed by rain", "Mobile phones, satellite links, terrestrial microwave towers, Wi-Fi, wireless LANs"],
  ["<b>Infrared</b>", "<b>300 GHz – 400 THz</b>", "Short range, line of sight", "Cannot pass walls (so no interference between rooms); blocked by sunlight outdoors", "TV remote, IrDA between devices (old phones, laptops), short-range sensors"])
+ h("ITU radio bands")
+ table(["Band", "Range", "Propagation", "Typical use"],
  ["VLF (very low)", "3–30 kHz", "Ground", "Long-range navigation, submarine communication"],
  ["LF (low)", "30–300 kHz", "Ground", "Radio beacons, navigation"],
  ["<b>MF</b> (medium)", "300 kHz–3 MHz", "<b>Sky</b> (and ground)", "<b>AM radio</b> (530–1700 kHz)"],
  ["<b>HF</b> (high)", "3–30 MHz", "<b>Sky</b>", "<b>Shortwave radio</b>, amateur (ham) radio, aircraft and ship communication"],
  ["<b>VHF</b> (very high)", "30–300 MHz", "Sky and <b>line of sight</b>", "<b>FM radio</b> (88–108 MHz), VHF TV, aircraft AM"],
  ["<b>UHF</b> (ultra high)", "300 MHz–3 GHz", "Line of sight", "UHF TV, <b>mobile phones</b>, paging, cellular, GPS (1.2–1.6 GHz), Wi-Fi 2.4 GHz"],
  ["<b>SHF</b> (super high)", "3–30 GHz", "Line of sight", "<b>Satellite</b>, terrestrial microwave, Wi-Fi 5 GHz, radar"],
  ["EHF (extremely high)", "30–300 GHz", "Line of sight", "Radar, 5G mmWave, experimental satellite links"])
+ h("Three ways radio waves travel")
+ table(["Propagation", "Frequency", "How", "Example"],
  ["<b>Ground</b> (surface wave)", "Below about <b>2 MHz</b>", "Low-frequency waves hug the Earth's curved surface; range depends on power", "AM radio, navigation"],
  ["<b>Sky</b> (ionospheric)", "About <b>2–30 MHz</b>", "Waves go up and are <b>reflected by the ionosphere</b> back to Earth; can cover very long distances with little power", "Shortwave, ham radio, CB radio"],
  ["<b>Line-of-sight</b> (space)", "Above about <b>30 MHz</b>", "Straight from antenna to antenna; antennas must be high or close because of the Earth's curve", "FM, TV, mobile, microwave, satellite"])
+ example("Radio horizon of an antenna of height h metres ≈ 3.57 √h km (geometric); with normal atmospheric bending (k = 4/3), ≈ 4.12 √h km. For a <b>100 m</b> tower: 3.57 × 10 = <b>35.7 km</b> (or 41.2 km with bending). Two 100 m towers can see each other at up to about 2 × 35.7 = <b>71.4 km</b>.", "Numerical: line-of-sight distance")
+ ul("Unlicensed <b>ISM bands</b> (industrial, scientific, medical): 902–928 MHz (Americas), <b>2.400–2.4835 GHz</b> (Wi-Fi, Bluetooth, microwave ovens), <b>5.725–5.875 GHz</b>; Wi-Fi also uses the 5 GHz U-NII band and 6 GHz (Wi-Fi 6E/7).")
+ h("Satellites")
+ table(["Orbit", "Altitude", "Period", "Delay (one way, ground → satellite → ground)", "Examples"],
  ["<b>GEO</b> (geostationary)", "<b>35,786 km</b> (≈ 36,000 km) above the equator", "<b>24 h</b> (one sidereal day, 23 h 56 min): appears fixed in the sky", "≈ <b>240 ms</b> (2 × 35,786 / 3 × 10<sup>5</sup>); round trip ≈ 480 ms (about half a second)", "TV broadcast (DTH), INSAT/GSAT, VSAT, weather satellites"],
  ["<b>MEO</b> (medium)", "≈ 5000–20,000 km (between the two Van Allen belts)", "≈ 6–12 h", "Tens of ms", "<b>GPS</b> (≈ 20,200 km, 12 h period, 24+ satellites), Galileo, O3b"],
  ["<b>LEO</b> (low)", "≈ <b>500–2000 km</b>", "≈ 90–120 minutes", "A few ms (550 km: ≈ 3.7 ms)", "Iridium (66 satellites, 780 km), Globalstar, <b>Starlink</b> (≈ 550 km), OneWeb, ISS"])
+ ul("<b>Three GEO satellites</b> spaced 120° apart can cover almost the whole Earth (not the poles) — Arthur C. Clarke's idea (1945).",
     "A satellite receives on the <b>uplink</b> frequency and re-sends on a different <b>downlink</b> frequency using a <b>transponder</b>. The area it covers is its <b>footprint</b>.",
     "Bands: <b>L</b> (1–2 GHz, GPS, mobile satellite), S (2–4), <b>C</b> (≈ 4 GHz down / 6 GHz up, TV distribution), X (military), <b>Ku</b> (≈ 12 down / 14 up, DTH TV, VSAT), <b>Ka</b> (≈ 20 down / 30 up, satellite broadband). Uplink is always the <b>higher</b> frequency.",
     "<b>VSAT</b> (very small aperture terminal): small dish linking remote sites (ATMs, oil rigs, rural offices) through a GEO satellite to a hub. India's NavIC (IRNSS) uses 7 satellites (3 GEO + 4 inclined geosynchronous). More on satellite Internet: section [[n-short]].")
+ trap("GEO altitude ≈ <b>36,000 km</b> (35,786 km), period <b>24 h</b>, one-way delay ≈ <b>0.24 s</b> (round trip ≈ 0.5 s). GPS is <b>MEO</b>, not GEO. LEO needs many satellites and handovers, but its delay is tiny. Radio waves (low frequency) are omnidirectional; microwaves are unidirectional and need line of sight.")
+ h("Access networks")
+ table(["Technology", "Medium", "Speeds", "Key facts"],
  ["<b>Dial-up</b>", "Telephone line", "Up to <b>56 kbps</b> (V.90/V.92)", "Uses voice band; phone is busy while online"],
  ["<b>ISDN</b> (Integrated Services Digital Network)", "Telephone copper, fully digital", "<b>BRI = 2B + D = 2 × 64 + 16 = 144 kbps</b> (192 kbps with framing); <b>PRI = 23B + D = 1.544 Mbps</b> (USA, on T1) or <b>30B + D = 2.048 Mbps</b> (Europe, India, on E1)", "B (bearer) channel 64 kbps carries data/voice; D (delta) channel carries signalling (16 kbps in BRI, 64 kbps in PRI). Narrowband ISDN; B-ISDN was based on ATM"],
  ["<b>DSL</b> (Digital Subscriber Line)", "Existing telephone copper, higher frequencies", "<b>ADSL</b> (asymmetric) ≈ 8 Mbps down / 1 Mbps up (ADSL2+ ≈ 24 down); <b>VDSL2</b> up to ≈ 100 Mbps over short loops", "Voice and data at the same time; a <b>splitter</b>/filter at home; <b>DSLAM</b> at the telephone exchange; speed falls with distance (ADSL ≈ 5.5 km max)"],
  ["<b>Cable</b>", "<b>HFC</b> (hybrid fibre-coax): fibre to a neighbourhood node, coax to homes", "DOCSIS 3.0 ≈ 1 Gbps (channel bonding); <b>DOCSIS 3.1 ≈ 10 Gbps down</b>; DOCSIS 4.0 ≈ 10 down / 6 up", "<b>CMTS</b> (cable modem termination system) at the head end, cable modem at home; <b>shared</b> medium among neighbours; standard by CableLabs"],
  ["<b>FTTH / PON</b>", "Optical fibre to the home through passive splitters", "<b>GPON</b> (ITU-T G.984) 2.488 Gbps down / 1.244 up; EPON (IEEE 802.3ah) ≈ 1 Gbps; XGS-PON 10 Gbps symmetric", "<b>OLT</b> (optical line terminal) at the exchange, unpowered splitters (1:32 or 1:64), <b>ONT/ONU</b> at the home. Variants: FTTH, FTTB (building), FTTC (curb), FTTN (node). JioFiber, BSNL Bharat Fibre, Airtel Xstream are GPON-based"],
  ["<b>Leased line</b>", "Dedicated copper or fibre circuit", "64 kbps to many Gbps (T1/E1 and higher)", "Dedicated point-to-point, <b>symmetric</b>, guaranteed bandwidth, fixed monthly rent; used by banks and companies to link offices"],
  ["Wireless access", "4G/5G, fixed wireless, Wi-Fi hotspots, satellite", "Varies", "See [[n-cellular]] and [[n-short]]"])
+ h("ADSL in detail (Forouzan)")
+ ul("<b>Asymmetric</b>: more bandwidth downstream (to the user) than upstream, because users download more than they upload.",
     "Uses <b>DMT</b> (discrete multitone, a form of OFDM with QAM in each tone). The 1.104 MHz band is split into <b>256 channels of 4.3125 kHz</b> (256 × 4.3125 = 1104).",
     "Channel 0: voice (0–4 kHz). Channels 1–5: guard (unused). Channels 6–30 (25): upstream (24 data + 1 control). Channels 31–255 (225): downstream (224 data + 1 control).",
     "Other DSLs: <b>SDSL</b> (symmetric), <b>HDSL</b> (high bit rate, 2B1Q, T1 speed over 2 pairs), <b>VDSL</b> (very high, short distance).")
+ trap("ISDN BRI = <b>2B + D</b> = 144 kbps (B = 64, D = 16); PRI = <b>23B + D</b> (USA, T1) or <b>30B + D</b> (Europe/India, E1). ADSL is <b>asymmetric</b> (download &gt; upload) and lets voice and data share the line. Cable Internet bandwidth is <b>shared</b> among neighbours; PON splitters are <b>passive</b> (unpowered).")
+ key("Radio 3 kHz–1 GHz (omnidirectional), microwave 1–300 GHz (unidirectional, line of sight, aligned dishes), infrared 300 GHz–400 THz (short range, no walls; TV remote). "
      "Propagation: ground &lt; 2 MHz (AM), sky 2–30 MHz (ionosphere; shortwave), line of sight &gt; 30 MHz (FM, TV, mobile, satellite). Bands: MF = AM, HF = shortwave, VHF = FM, UHF = mobile/TV, SHF = satellite. ISM 2.4 GHz. "
      "GEO 35,786 km, 24 h, 3 cover Earth, ≈ 240 ms one way; MEO (GPS ≈ 20,200 km, 12 h); LEO 500–2000 km (Starlink ≈ 550 km). Uplink frequency &gt; downlink; C, Ku, Ka bands; VSAT. "
      "Dial-up 56k; ISDN BRI 2B+D = 144 kbps, PRI 23B+D (1.544) / 30B+D (2.048); ADSL: DMT, 256 × 4.3125 kHz, DSLAM, splitter; cable: HFC, CMTS, DOCSIS; FTTH: PON, OLT, ONT, GPON 2.488/1.244 Gbps; leased line = dedicated, symmetric.", "Most likely to be asked")
)),

]
