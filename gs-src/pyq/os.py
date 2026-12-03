"""PYQs: Operating Systems.

Sources: ISRO Scientist/Engineer 'SC' (CS) papers 2009-2020 and UGC NET CS papers 2015-2018 (question text and keys
as compiled on GeeksforGeeks' ISRO / UGC NET quiz pages); GATE CS papers 2010-2018 (ExamSIDE compilation with the
official keys); IBPS SO IT Mains memory-based papers 2022, 2023 and 2025 (Adda247). Every computed answer was
re-checked with a small script. Disputed or loosely worded keys are noted in the solution.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 3 — Operating Systems"
NAV = "Operating Systems"


def rev(*pairs):
    """Revise links to the OS notes: rev(("s9", "fork, exec, wait"), ...)."""
    links = ", ".join(f'<a href="operating-systems.html#{sid}">{text}</a>' for sid, text in pairs)
    return note("Revise: " + links)


def qt(head, *rows):
    """Small table inside a question (the question text sits in <summary>)."""
    th = "".join(f"<th>{c}</th>" for c in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return ('<table style="border-collapse:collapse;font-size:.92em;margin:6px 0" border="1" cellpadding="4">'
            f"<tr>{th}</tr>{body}</table>")


SECTIONS = [
    # ------------------------------------------------------------------ 1
    S("p-os-process", "Processes, System Calls, fork() and Threads",
      plain("These PYQs test the process life cycle (new → ready → running → waiting → terminated), what fork() "
            "returns, how many processes a chain of fork() calls makes, and user-level versus kernel-level threads.",
            "The one idea: every fork() doubles the number of processes, so n fork() calls in a row give "
            "2<sup>n</sup> processes, that is 2<sup>n</sup> − 1 children.")
      + q("IBPS SO IT 2023 (memory-based)",
          "Which of the following statements correctly describe the return values of the fork() system call in a "
          "Unix-like operating system?",
          ["0 to the child process and a positive value (child's PID) to the parent process",
           "1 to the child process and 0 to the parent process",
           "A negative value if the fork fails",
           "Both (a) and (c)",
           "None of the above"],
          "(d) Both (a) and (c)",
          p("fork() is called once but returns twice, once in each process.")
          + ul("In the <b>child</b> it returns <b>0</b>.",
               "In the <b>parent</b> it returns the <b>child's PID</b> (a positive number), so the parent knows which "
               "child it made.",
               "If no child could be created (for example, the process table is full), it returns <b>−1</b> in the "
               "parent.")
          + p("So (a) and (c) are both true. Option (b) swaps the values and uses 1, which is wrong.")
          + rev(("s9", "fork, exec, wait")), level="b")
      + q("ISRO 2017 (May)",
          "What is the output of the following program?"
          "<pre>main( )\n{\n  int a = 10;\n  if ((fork ( ) == 0))\n    a++;\n  printf (\"%d\\n\", a );\n}</pre>",
          ["10 and 11", "10", "11", "11 and 11"], "(a) 10 and 11",
          p("After fork() there are two processes. Each has its <b>own copy</b> of the variable a, both starting at 10.")
          + ul("In the child, fork() returns 0, so the condition is true and the child's a becomes 11. It prints 11.",
               "In the parent, fork() returns the child's PID (not 0), so a stays 10. It prints 10.")
          + p("Both processes reach printf, so the output is 10 and 11 (in either order, as the scheduler decides).")
          + p("Trap: the child's a++ does not change the parent's a. They live in separate address spaces, so "
              "'11 and 11' is wrong.")
          + rev(("s9", "fork, exec, wait")), level="b")
      + q("GATE CS 2012",
          "A process executes the code<pre>fork();\nfork();\nfork();</pre>The total number of child processes "
          "created is",
          ["3", "4", "7", "8"], "(c) 7",
          p("Each fork() is run by every process that exists at that moment, so each call doubles the count.")
          + p("Start: 1 process. After the 1st fork: 2. After the 2nd: 4. After the 3rd: 8.")
          + p("One of the 8 is the original process, so the number of <b>children</b> = 8 − 1 = <b>7</b>.")
          + p("Trap: 8 is the number of processes, not children. ISRO 2015 asked the same code ('how many new "
              "processes will be created?', key 7), and ISRO 2017 (Dec) asked the loop form "
              "<code>for (i = 0; i &lt; n; i++) fork();</code>, whose answer is 2<sup>n</sup> − 1.")
          + rev(("s9", "fork, exec, wait")), level="b")
      + q("ISRO 2013", "The state of a process after it encounters an I/O instruction is",
          ["ready", "blocked", "idle", "running"], "(b) blocked",
          p("A running process that asks for I/O cannot continue until the I/O finishes. The OS takes the CPU away "
            "and puts the process in the <b>blocked</b> (waiting) state.")
          + p("When the I/O completes, the process moves to <b>ready</b>, not straight to running. It runs again only "
              "when the scheduler dispatches it.")
          + p("'Idle' is not a process state in the standard five-state model.")
          + rev(("s6", "Process states")), level="b")
      + q("ISRO 2017 (Dec)", "Which of the following is false?",
          ["User level threads are not scheduled by the kernel",
           "Context switching between user level threads is faster than context switching between kernel level threads",
           "When a user thread is blocked all other threads of its processes are blocked",
           "Kernel level threads cannot utilize multiprocessor systems by splitting threads on different processors or cores"],
          "(d)",
          p("Check each statement.")
          + ul("(a) True. User-level threads are managed by a thread library inside the process. The kernel sees only "
               "one process and does not schedule its threads.",
               "(b) True. Switching between user-level threads needs no system call and no kernel mode switch, so it "
               "is faster.",
               "(c) True (many-to-one model). If one user-level thread makes a blocking system call, the kernel "
               "blocks the whole process, so all its threads stop.",
               "(d) <b>False.</b> The kernel knows about every kernel-level thread, so it can run them on different "
               "cores at the same time. This is the main advantage of kernel-level threads.")
          + rev(("s7", "Threads")), level="i")
      + q("UGC NET CS Jul 2016 (Paper III)",
          "In UNIX, processes that have finished execution but have not yet had their status collected are known "
          "as _________.",
          ["Sleeping processes", "Stopped processes", "Zombie processes", "Orphan processes"],
          "(c) Zombie processes",
          p("When a process exits, its memory is freed, but its entry in the process table (with the exit status) "
            "stays until the parent reads it with wait(). In that state it is a <b>zombie</b>.")
          + p("Do not confuse it with an <b>orphan</b>: an orphan is still running but its parent has already died. "
              "init (PID 1) adopts orphans.")
          + rev(("s9", "Zombies &amp; orphans")), level="b")
      + key("n fork() calls in a row give 2<sup>n</sup> processes and 2<sup>n</sup> − 1 children. fork() returns 0 "
            "to the child, the child's PID to the parent and −1 on failure. An I/O request moves a process to "
            "blocked, and I/O completion moves it to ready. A blocking call by one user-level thread blocks the "
            "whole process, while kernel-level threads can run in parallel on several cores.", "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-os-sched", "CPU Scheduling Numericals",
      plain("Most scheduling PYQs are numericals: draw the Gantt chart, then read off the times. "
            "Turnaround time = completion − arrival. Waiting time = turnaround − burst.",
            "The one idea: SJF (non-preemptive) and SRTF (preemptive) give the lowest average waiting time. "
            "Round robin with a very large quantum behaves like FCFS.")
      + q("IBPS SO IT 2023 (memory-based)",
          "Consider the following processes, all arriving at time 0, with their respective burst times:"
          + qt(["Process", "Burst Time (ms)"], ["P1", "6"], ["P2", "8"], ["P3", "7"], ["P4", "3"])
          + "Using Non-Preemptive Shortest Job First (SJF) scheduling, calculate the average waiting time.",
          ["7.0 ms", "5.5 ms", "6.25 ms", "5.0 ms", "6.0 ms"], "(a) 7.0 ms",
          p("All arrive together, so SJF simply runs them in increasing order of burst: P4 (3), P1 (6), P3 (7), P2 (8).")
          + table(["Process", "Runs", "Waiting time"],
                  ["P4", "0 – 3", "0"], ["P1", "3 – 9", "3"], ["P3", "9 – 16", "9"], ["P2", "16 – 24", "16"])
          + p("Average waiting time = (0 + 3 + 9 + 16) / 4 = 28 / 4 = <b>7.0 ms</b>.")
          + rev(("s11", "FCFS, SJF &amp; SRTF")), level="b")
      + q("ISRO 2009",
          "Consider a set of 5 processes whose arrival time, CPU time needed and the priority are given below:"
          + qt(["Process", "Arrival Time (ms)", "CPU Time Needed", "Priority"],
               ["P1", "0", "10", "5"], ["P2", "0", "5", "2"], ["P3", "2", "3", "1"],
               ["P4", "5", "20", "4"], ["P5", "10", "2", "3"])
          + "(smaller the number, higher the priority) If the CPU scheduling policy is priority scheduling without "
            "preemption, the average waiting time will be",
          ["12.8 ms", "11.8 ms", "10.8 ms", "9.8 ms"], "(c) 10.8 ms",
          p("Non-preemptive: once a process starts, it runs to the end. At each finish, pick the highest-priority "
            "(smallest number) process that has arrived.")
          + ul("t = 0: P1 (5) and P2 (2) are present. P2 runs 0 – 5.",
               "t = 5: P1 (5), P3 (1), P4 (4) are present. P3 runs 5 – 8.",
               "t = 8: P1 (5), P4 (4). P4 runs 8 – 28. (P5 arrives at 10 with higher priority 3, but it cannot "
               "preempt.)",
               "t = 28: P1 (5), P5 (3). P5 runs 28 – 30, then P1 runs 30 – 40.")
          + p("Waiting time = start time − arrival (each process runs only once): P1 = 30, P2 = 0, P3 = 5 − 2 = 3, "
              "P4 = 8 − 5 = 3, P5 = 28 − 10 = 18.")
          + p("Average = (30 + 0 + 3 + 3 + 18) / 5 = 54 / 5 = <b>10.8 ms</b>.")
          + rev(("s12", "Priority &amp; Round Robin")), level="i")
      + q("ISRO 2011",
          "The following table shows the processes in the ready queue and time required for each process for "
          "completing its job."
          + qt(["Process", "Time"], ["P1", "10"], ["P2", "5"], ["P3", "20"], ["P4", "8"], ["P5", "15"])
          + "If round-robin scheduling with 5 ms is used what is the average waiting time of the processes in the "
            "queue?",
          ["27 ms", "26.2 ms", "27.5 ms", "27.2 ms"], "(b) 26.2 ms",
          p("All are in the queue at time 0, in the order P1 … P5. Each gets at most 5 ms per turn.")
          + p("Gantt chart: P1 0–5, P2 5–10 (done), P3 10–15, P4 15–20, P5 20–25, P1 25–30 (done), P3 30–35, "
              "P4 35–38 (done), P5 38–43, P3 43–48, P5 48–53 (done), P3 53–58 (done).")
          + table(["Process", "Completion", "Burst", "Waiting = completion − burst"],
                  ["P1", "30", "10", "20"], ["P2", "10", "5", "5"], ["P3", "58", "20", "38"],
                  ["P4", "38", "8", "30"], ["P5", "53", "15", "38"])
          + p("Average = (20 + 5 + 38 + 30 + 38) / 5 = 131 / 5 = <b>26.2 ms</b>.")
          + rev(("s12", "Round Robin"), ("s13", "Gantt chart practice")), level="i")
      + q("GATE CS 2014 (Set 1)",
          "Consider the following set of processes that need to be scheduled on a single CPU. All the times are "
          "given in milliseconds."
          + qt(["Process Name", "Arrival Time", "Execution Time"],
               ["A", "0", "6"], ["B", "3", "2"], ["C", "5", "4"], ["D", "7", "6"], ["E", "10", "3"])
          + "Using the shortest remaining time first scheduling algorithm, the average process turnaround time "
            "(in msec) is ____.",
          None, "7.2",
          p("SRTF looks again only when a new process arrives (or one finishes) and runs the one with the least "
            "remaining time.")
          + ul("0–3: A runs. At 3, B arrives with 2; A has 3 left, so B preempts.",
               "3–5: B runs and finishes. At 5, C arrives (4); A has 3 left, so A runs.",
               "5–8: A finishes (D arrives at 7 with 6, which is more than A's remaining 1).",
               "8–12: C (4) beats D (6). At 10, E arrives with 3, but C has only 2 left, so C continues.",
               "12–15: E (3) beats D (6). 15–21: D.")
          + table(["Process", "Completion", "Turnaround = completion − arrival"],
                  ["A", "8", "8"], ["B", "5", "2"], ["C", "12", "7"], ["D", "21", "14"], ["E", "15", "5"])
          + p("Average turnaround = (8 + 2 + 7 + 14 + 5) / 5 = 36 / 5 = <b>7.2 ms</b>.")
          + rev(("s11", "SRTF"), ("s13", "Gantt chart practice")), level="i")
      + q("ISRO 2020",
          "Three CPU-bound tasks, with execution times of 15, 12 and 5 time units respectively arrive at times 0, t "
          "and 8, respectively. If the operating system implements a shortest remaining time first scheduling "
          "algorithm, what should be the value of t to have 4 context switches? Ignore the context switches at "
          "time 0 and at the end.",
          ["0 &lt; t &lt; 3", "t = 0", "t &lt;= 3", "3 &lt; t &lt; 8"], "(a) 0 &lt; t &lt; 3 (strictly, 1 &lt; t &lt; 3)",
          p("Call the tasks T1 (15, arrives 0), T2 (12, arrives t), T3 (5, arrives 8). T1 starts at 0.")
          + p("<b>Case t ≥ 3.</b> At time t, T1 has 15 − t ≤ 12 left, so T2 does not preempt (a tie does not "
              "preempt). At 8, T3 (5) beats T1 (7 left): switch 1. T3 ends at 13 → T1: switch 2. T1 ends at 20 → "
              "T2: switch 3. Only <b>3</b> switches.")
          + p("<b>Case t &lt; 3.</b> At time t, T2 (12) beats T1 (15 − t &gt; 12): switch 1. At 8, T2 has "
              "12 − (8 − t) = 4 + t left.")
          + ul("If t &gt; 1, then 4 + t &gt; 5, so T3 preempts: switch 2. T3 ends at 13 → T2: switch 3. T2 ends → "
               "T1: switch 4. <b>4 switches.</b>",
               "If t ≤ 1, T2 keeps the CPU, then T3, then T1: only 3 switches.")
          + p("So exactly 4 switches needs <b>1 &lt; t &lt; 3</b>. Among the options, (a) is the only one that "
              "contains this range, and it is the official key. (b) t = 0 gives only 2 switches; (c) includes "
              "t = 3; (d) gives 3 switches.")
          + note("Key note: the key (a) is slightly loose — for 0 &lt; t ≤ 1 the count is 3, not 4. Choose (a) "
                 "in the exam, but remember the exact range is 1 &lt; t &lt; 3.")
          + rev(("s11", "SRTF")), level="a")
      + q("UGC NET CS Jan 2017",
          "Which of the following scheduling algorithms may cause starvation?<br>a. First-come-first-served "
          "&nbsp; b. Round Robin &nbsp; c. Priority &nbsp; d. Shortest process next &nbsp; e. Shortest remaining "
          "time first",
          ["a, c and e", "c, d and e", "b, d and e", "b, c and d"], "(b) c, d and e",
          p("Starvation means a ready process may wait forever because others keep getting chosen ahead of it.")
          + ul("FCFS: every process is served in arrival order, so each one eventually runs. No starvation.",
               "Round robin: the queue is circular, so everyone gets a turn every cycle. No starvation.",
               "Priority: a low-priority process can wait forever if higher-priority ones keep arriving. "
               "<b>Starvation.</b>",
               "Shortest process next (SJF) and SRTF: a long job can wait forever if short jobs keep arriving. "
               "<b>Starvation.</b>")
          + p("The usual cure is <b>aging</b>: slowly raise the priority of a process the longer it waits.")
          + rev(("s12", "Priority scheduling &amp; aging")), level="b")
      + q("GATE CS 2013",
          "A scheduling algorithm assigns priority proportional to the waiting time of a process. Every process "
          "starts with priority zero (the lowest priority). The scheduler re-evaluates the process priorities every "
          "T time units and decides the next process to schedule. Which one of the following is TRUE if the "
          "processes have no I/O operations and all arrive at time zero?",
          ["This algorithm is equivalent to the first-come-first-serve algorithm.",
           "This algorithm is equivalent to the round-robin algorithm.",
           "This algorithm is equivalent to the shortest-job-first algorithm.",
           "This algorithm is equivalent to the shortest-remaining-time-first algorithm."],
          "(B) round-robin",
          p("The running process is not waiting, so its priority stops growing. All the other processes keep waiting, "
            "so their priorities keep growing.")
          + p("Every T units the scheduler picks the process that has waited longest. The process that just ran now "
              "has waited least, so it goes to the back. The processes take turns, T units each: that is "
              "<b>round robin with quantum T</b>.")
          + p("It is not FCFS (no process runs to completion in one go), and burst lengths are never used, so it is "
              "not SJF or SRTF.")
          + p("UGC NET CS Jul 2016 (Paper II) repeated this question word for word, with the same answer.")
          + rev(("s12", "Round Robin")), level="i")
      + key("Draw the Gantt chart every time. Turnaround = completion − arrival; waiting = turnaround − burst "
            "(for non-preemptive, waiting = start − arrival). In SRTF, re-check only at arrivals and finishes, and "
            "a tie does not preempt. Priority, SJF and SRTF can starve (cure: aging), while FCFS and RR cannot.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-os-sync", "Synchronisation: Critical Section, Semaphores, Producer–Consumer",
      plain("These PYQs test semaphore arithmetic, race conditions on a shared variable, and the three rules for a "
            "correct critical-section solution: mutual exclusion, progress and bounded waiting.",
            "The one idea: P (wait) subtracts 1 and V (signal) adds 1, so final value = initial − (number of P) + "
            "(number of V).")
      + q("ISRO 2017 (Dec)",
          "A counting semaphore was initialized to 7. Then 20 P (wait) operations and x V (signal) operations were "
          "completed on this semaphore. If the final value of semaphore is 5, then the value x will be",
          ["0", "13", "18", "5"], "(c) 18",
          p("Each P subtracts 1 and each V adds 1.")
          + p("7 − 20 + x = 5, so x = 5 − 7 + 20 = <b>18</b>.")
          + p("ISRO 2016 asked exactly this (key 18). ISRO 2015 asked the forward version: 7 − 20 + 15 = 2.")
          + rev(("s16", "Mutexes &amp; semaphores")), level="b")
      + q("UGC NET CS Jan 2017",
          "There are three processes P1, P2 and P3 sharing a semaphore for synchronizing a variable. Initial value "
          "of semaphore is one. Assume that negative value of semaphore tells us how many processes are waiting in "
          "queue. Processes access the semaphore in following order:<br>(a) P2 needs to access (b) P1 needs to "
          "access (c) P3 needs to access (d) P2 exits critical section (e) P1 exits critical section<br>The final "
          "value of semaphore will be:",
          ["0", "1", "−1", "−2"], "(a) 0",
          table(["Step", "Operation", "Semaphore", "Effect"],
                ["(a)", "P2: wait", "1 → 0", "P2 enters"],
                ["(b)", "P1: wait", "0 → −1", "P1 blocks"],
                ["(c)", "P3: wait", "−1 → −2", "P3 blocks"],
                ["(d)", "P2: signal", "−2 → −1", "P1 wakes and enters"],
                ["(e)", "P1: signal", "−1 → 0", "P3 wakes and enters"])
          + p("Final value = <b>0</b> (P3 is still inside, nobody is waiting). Shortcut: 1 − 3 waits + 2 signals = 0.")
          + rev(("s16", "Semaphores")), level="b")
      + q("GATE CS 2013",
          "A shared variable x, initialized to zero, is operated on by four concurrent processes W, X, Y, Z as "
          "follows. Each of the processes W and X reads x from memory, increments by one, stores it to memory, and "
          "then terminates. Each of the processes Y and Z reads x from memory, decrements by two, stores it to "
          "memory, and then terminates. Each process before reading x invokes the P operation (i.e., wait) on a "
          "counting semaphore S and invokes the V operation (i.e., signal) on the semaphore S after storing x to "
          "memory. Semaphore S is initialized to two. What is the maximum possible value of x after all processes "
          "complete execution?",
          ["−2", "−1", "1", "2"], "(D) 2",
          p("S = 2 lets <b>two</b> processes be inside at the same time, so their read–modify–write steps can "
            "overlap and one update can overwrite (lose) another.")
          + p("To get the largest x, lose both decrements and keep both increments:")
          + ol("W enters (S = 1) and reads x = 0, but has not stored yet.",
               "Y enters (S = 0), reads 0, stores −2, leaves (S = 1).",
               "Z enters, reads −2, stores −4, leaves.",
               "W now stores its value 0 + 1 = <b>1</b>, wiping out both decrements, and leaves.",
               "X enters, reads 1, stores <b>2</b>.")
          + p("x can never go above 2, because there are only two +1 operations. So the maximum is 2.")
          + rev(("s15", "Race conditions"), ("s16", "Semaphores")), level="a")
      + q("GATE CS 2010",
          "Consider the methods used by processes P1 and P2 for accessing their critical sections whenever needed, "
          "as given below. The initial values of shared boolean variables S1 and S2 are randomly assigned."
          "<pre>Method used by P1          Method used by P2\nwhile (S1 == S2);          while (S1 != S2);\n"
          "Critical Section           Critical Section\nS1 = S2;                   S2 = not(S1);</pre>"
          "Which one of the following statements describes the properties achieved?",
          ["Mutual exclusion but not progress", "Progress but not mutual exclusion",
           "Neither mutual exclusion nor progress", "Both mutual exclusion and progress"],
          "(A) Mutual exclusion but not progress",
          p("P1 can enter only when S1 ≠ S2; P2 can enter only when S1 = S2. Both cannot be true at once, so the two "
            "can never be inside together. <b>Mutual exclusion holds.</b>")
          + p("P1's exit makes S1 = S2 (now only P2 may enter). P2's exit makes S2 ≠ S1 (now only P1 may enter). So "
              "they must strictly take turns.")
          + p("If P1 leaves and P2 does not want to enter, P1 cannot enter again even though the critical section is "
              "empty. A process outside the critical section is blocking another: <b>progress fails</b>.")
          + p("This is the 'strict alternation' pattern. Peterson's solution fixes it by adding a flag per process "
              "(\"I want to enter\") along with the turn variable.")
          + rev(("s15", "Critical section rules")), level="i")
      + q("GATE CS 2015 (Set 1)",
          "The following two functions P1 and P2 that share a variable B with an initial value of 2 execute "
          "concurrently.<pre>P1( ) {            P2( ) {\n  C = B - 1;          D = 2 * B;\n  B = 2 * C;          "
          "B = D - 1;\n}                   }</pre>The number of distinct values that B can possibly take after the "
          "execution is ____.",
          None, "3",
          p("Each function reads B once and writes B once. Try the possible orders.")
          + ul("P1 fully, then P2: C = 1, B = 2; then D = 4, B = 3. Final <b>3</b>.",
               "P2 fully, then P1: D = 4, B = 3; then C = 2, B = 4. Final <b>4</b>.",
               "Both read B = 2 before either writes: C = 1 and D = 4. P1 writes 2, P2 writes 3; whichever writes "
               "last wins, so final <b>2</b> or <b>3</b>.")
          + p("Possible final values: {2, 3, 4} → <b>3</b> distinct values. The value 2 comes from a lost update "
              "(race condition).")
          + rev(("s15", "Race conditions")), level="i")
      + q("ISRO 2018",
          "Processes P1 and P2 have a producer-consumer relationship, communicating by the use of a set of shared "
          "buffers.<pre>P1: repeat\n      Obtain an empty buffer\n      Fill it\n      Return a full buffer\n    "
          "forever\nP2: repeat\n      Obtain a full buffer\n      Empty it\n      Return an empty buffer\n    "
          "forever</pre>Increasing the number of buffers is likely to do which of the following?<br>I. Increase the "
          "rate at which requests are satisfied (throughput)<br>II. Decrease the likelihood of deadlock<br>III. "
          "Increase the ease of achieving a correct implementation",
          ["III only", "II only", "I only", "II and III only"], "(c) I only",
          ul("I — true. With more buffers the producer waits less often for an empty buffer, and short speed "
             "differences between producer and consumer are absorbed. More work gets done per unit time.",
             "II — false. Deadlock in this scheme comes from wrong ordering of the semaphore operations, not from the "
             "number of buffers. More buffers do not make it less likely.",
             "III — false. The code (empty/full counting semaphores plus a mutex) is the same for 5 buffers or 50.")
          + rev(("s18", "Producer–consumer")), level="i")
      + key("Final semaphore value = initial − P + V; a negative value = number of waiting processes. A counting "
            "semaphore of value k lets k processes in together, so read–modify–write updates can be lost. A correct "
            "critical-section solution needs mutual exclusion, progress and bounded waiting; strict alternation "
            "fails progress, and Peterson's solution meets all three.", "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-os-deadlock", "Deadlock, Resource Counting and Banker's Algorithm",
      plain("PYQs test the four necessary conditions, the 'how many resources so that deadlock never happens' count, "
            "and the Banker's safety check.",
            "The one idea: in the worst case every process holds one less than its maximum and waits. With maximum "
            "demands d<sub>1</sub>, d<sub>2</sub>, …, deadlock is impossible when resources ≥ Σ(d<sub>i</sub> − 1) + 1.")
      + q("ISRO 2018",
          "Consider a system having m resources of the same type. These resources are shared by 3 processes A, B, C "
          "which have peak time demands of 3, 4, 6 respectively. The minimum value of m that ensures deadlock will "
          "never occur is",
          ["11", "12", "13", "14"], "(a) 11",
          p("Worst case: each process holds one less than its peak and waits for one more. A holds 2, B holds 3, C "
            "holds 5: total 10. If m = 10, all resources are held and everyone waits: deadlock.")
          + p("Add one more resource (m = 11). Now one process can get its last unit, finish, and release everything, "
              "so the others can finish too.")
          + p("m = (3 − 1) + (4 − 1) + (6 − 1) + 1 = <b>11</b>. The same question appeared in ISRO 2007 and ISRO 2009.")
          + rev(("s19", "Deadlock conditions")), level="b")
      + q("UGC NET CS Dec 2018",
          "Suppose a system has 12 instances of some resources with n processes competing for that resource. Each "
          "process may require 4 instances of the resource. The maximum value of n for which the system never enters "
          "into deadlock is",
          ["3", "4", "5", "6"], "(a) 3",
          p("Deadlock-free condition: n × (4 − 1) + 1 ≤ 12, so 3n ≤ 11, n ≤ 3.67. The largest whole n is <b>3</b>.")
          + p("Check n = 4: each can hold 3 instances (4 × 3 = 12, all used) and wait for a 4th. Nobody can finish: "
              "deadlock. Check n = 3: at most 9 held while waiting, so 3 remain free and someone can finish.")
          + rev(("s19", "Deadlock conditions")), level="b")
      + q("GATE CS 2018",
          "Consider a system with 3 processes that share 4 instances of the same resource type. Each process can "
          "request a maximum of K instances. Resource instances can be requested and released only one at a time. "
          "The largest value of K that will always avoid deadlock is ____.",
          None, "2",
          p("Use the same rule: 3 × (K − 1) + 1 ≤ 4, so 3(K − 1) ≤ 3, K ≤ 2.")
          + p("K = 2: a waiting process holds at most 1, so at most 3 are held and 1 is always free. Someone gets it, "
              "finishes and releases.")
          + p("K = 3: two processes can hold 2 each (all 4 used) and both wait for a third: deadlock. So the answer is "
              "<b>2</b>.")
          + rev(("s19", "Deadlock conditions")), level="b")
      + q("GATE CS 2014 (Set 1)",
          "An operating system uses the Banker's algorithm for deadlock avoidance when managing the allocation of "
          "three resource types X, Y, and Z to three processes P0, P1, and P2. The table given below presents the "
          "current system state. Here, the Allocation matrix shows the current number of resources of each type "
          "allocated to each process and the Max matrix shows the maximum number of resources of each type required "
          "by each process during its execution."
          + qt(["", "Alloc X", "Alloc Y", "Alloc Z", "Max X", "Max Y", "Max Z"],
               ["P0", "0", "0", "1", "8", "4", "3"], ["P1", "3", "2", "0", "6", "2", "0"],
               ["P2", "2", "1", "1", "3", "3", "3"])
          + "There are 3 units of type X, 2 units of type Y and 2 units of type Z still available. The system is "
            "currently in a safe state. Consider the following independent requests for additional resources in the "
            "current state:<br>REQ1: P0 requests 0 units of X, 0 units of Y and 2 units of Z<br>REQ2: P1 requests 2 "
            "units of X, 0 units of Y and 0 units of Z<br>Which one of the following is TRUE?",
          ["Only REQ1 can be permitted.", "Only REQ2 can be permitted.", "Both REQ1 and REQ2 can be permitted.",
           "Neither REQ1 nor REQ2 can be permitted."],
          "(B) Only REQ2 can be permitted",
          p("Need = Max − Allocation: P0 (8, 4, 2), P1 (3, 0, 0), P2 (1, 2, 2). Available (3, 2, 2).")
          + p("<b>REQ1</b> (0, 0, 2) by P0. Pretend to grant it: Available (3, 2, 0), P0 still needs (8, 4, 0). "
              "Safety check: P1 needs (3, 0, 0) — fits, finishes, Available (6, 4, 0). Now P0 needs 8 X (only 6) "
              "and P2 needs 2 Z (0 free). Stuck → <b>unsafe</b>, so REQ1 is refused.")
          + p("<b>REQ2</b> (2, 0, 0) by P1. Pretend to grant it: Available (1, 2, 2), P1 needs (1, 0, 0). "
              "P1 finishes → Available (6, 4, 2). P2 needs (1, 2, 2) — fits, finishes → (8, 5, 3). P0 needs (8, 4, 2) — "
              "fits. Safe sequence P1, P2, P0 → REQ2 is granted.")
          + rev(("s20", "Banker's algorithm")), level="a")
      + q("IBPS SO IT 2022 (memory-based)",
          "A system has 4 processes and 3 resource types. The following matrices are given:"
          + qt(["Process", "Alloc R1", "Alloc R2", "Alloc R3", "Max R1", "Max R2", "Max R3"],
               ["P1", "0", "1", "0", "7", "5", "3"], ["P2", "2", "0", "0", "3", "2", "2"],
               ["P3", "3", "0", "2", "9", "0", "2"], ["P4", "2", "1", "1", "2", "2", "2"])
          + "Available resources: R1 = 3, R2 = 2, R3 = 1. Using Banker's Algorithm, determine the number of safe "
            "sequences possible.",
          ["0", "1", "2", "3", "4"], "(a) 0",
          p("Need = Max − Allocation: P1 (7, 4, 3), P2 (1, 2, 2), P3 (6, 0, 0), P4 (0, 1, 1).")
          + p("Try the safety check: P4 needs (0, 1, 1) ≤ (3, 2, 1) → finishes, Available (5, 3, 2). P2 needs "
              "(1, 2, 2) → finishes, Available (7, 3, 2). P3 needs (6, 0, 0) → finishes, Available (10, 3, 4).")
          + p("Now P1 needs 4 units of R2, but only 3 are free — and that is <b>all</b> the R2 in the system "
              "(allocated 1 + 0 + 0 + 1 = 2, plus 2 available = 4 total, and P1 has 1 of them already). P1's maximum "
              "of 5 R2 can never be met, so P1 can never finish in any order.")
          + p("Since every safe sequence must include P1, the number of safe sequences is <b>0</b>.")
          + p("Trap: finding P4 → P2 → P3 and answering 1. A safe sequence must finish <b>all</b> processes.")
          + rev(("s20", "Banker's algorithm")), level="i")
      + q("ISRO 2017 (Dec)",
          "Which of the following is not true with respect to deadlock prevention and deadlock avoidance schemes?",
          ["In deadlock prevention, the request for resources is always granted if resulting state is safe",
           "In deadlock avoidance, the request for resources is always granted, if the resulting state is safe",
           "Deadlock avoidance requires knowledge of resource requirements a priori",
           "Deadlock prevention is more restrictive than deadlock avoidance"],
          "(a)",
          p("<b>Prevention</b> makes deadlock impossible by design: it breaks one of the four conditions with a fixed "
            "rule (for example, request resources only in increasing order, or request everything at the start). It "
            "does not check a safe state at all. So (a) is <b>not true</b>.")
          + ul("(b) True: avoidance (Banker's) grants a request only if the state after granting is safe.",
               "(c) True: avoidance needs each process's maximum claim in advance.",
               "(d) True: prevention's fixed rules refuse many harmless requests, so it is more restrictive.")
          + rev(("s19", "Four conditions"), ("s20", "Prevention vs avoidance")), level="i")
      + key("Minimum resources for no deadlock = Σ(max − 1) + 1; with n processes each needing k out of R, "
            "deadlock-free when n(k − 1) + 1 ≤ R. For Banker's, Need = Max − Allocation; grant a request only if a "
            "safe sequence still exists after granting. Prevention breaks a condition by rule, avoidance checks for a "
            "safe state, and detection allows deadlock then finds the cycle.", "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-os-memory", "Paging, TLB, Segmentation and Fragmentation",
      plain("These are formula questions: page-table size, effective memory access time (EMAT) with a TLB, "
            "segment-limit checks and fragmentation.",
            "The one idea: number of pages = virtual address space ÷ page size, and page-table size = number of "
            "pages × entry size. A TLB miss costs one extra memory access for every level of page table.")
      + q("GATE CS 2015 (Set 1)",
          "Consider a system with byte-addressable memory, 32-bit logical addresses, 4 kilobyte page size and page "
          "table entries of 4 bytes each. The size of the page table in the system in megabytes is ____.",
          None, "4",
          p("Number of pages = 2<sup>32</sup> / 2<sup>12</sup> = 2<sup>20</sup> (4 KB = 2<sup>12</sup> bytes).")
          + p("Page-table size = 2<sup>20</sup> entries × 4 bytes = 2<sup>22</sup> bytes = <b>4 MB</b>.")
          + p("ISRO 2011 asked the same idea: '32-bit machine, 4 KB pages, size of page table?' — key 4 MB "
              "(it assumes 4-byte entries).")
          + rev(("s23", "Paging")), level="b")
      + q("UGC NET CS Jan 2017",
          "In a paging system, it takes 30 ns to search translation Look-a-side Buffer (TLB) and 90 ns to access the "
          "main memory. If the TLB hit ratio is 70%, the effective memory access time is:",
          ["48ns", "147ns", "120ns", "84ns"], "(b) 147 ns",
          p("TLB hit: search TLB + read the data = 30 + 90 = 120 ns.")
          + p("TLB miss: search TLB + read the page-table entry from memory + read the data = 30 + 90 + 90 = 210 ns.")
          + p("EMAT = 0.7 × 120 + 0.3 × 210 = 84 + 63 = <b>147 ns</b>.")
          + p("Trap: 84 ns is only the hit part. GATE CS 2014 (Set 3) asked the same with 10 and 80 and hit ratio 0.6 "
              "(answer 122).")
          + rev(("s23", "Paging &amp; the TLB")), level="b")
      + q("ISRO 2011",
          "Consider a 32-bit machine where four-level paging scheme is used. If the hit ratio to TLB is 98%, and it "
          "takes 20 nanosecond to search the TLB and 100 nanoseconds to access the main memory what is effective "
          "memory access time in nanoseconds?",
          ["126", "128", "122", "120"], "(b) 128",
          p("TLB hit: 20 + 100 = 120 ns.")
          + p("TLB miss: with four levels, the hardware reads 4 page-table entries (one per level) and then the data: "
              "20 + 4 × 100 + 100 = 520 ns.")
          + p("EMAT = 0.98 × 120 + 0.02 × 520 = 117.6 + 10.4 = <b>128 ns</b>.")
          + p("Trap: if you forget the four levels and count only one table access, you get "
              "0.98 × 120 + 0.02 × 220 = 122, which is option (c).")
          + rev(("s24", "Multi-level page tables")), level="i")
      + q("ISRO 2014",
          "Consider the following segment table in segmentation scheme:"
          + qt(["SegmentID", "Base", "Limit"], ["0", "200", "200"], ["1", "500", "12510"], ["2", "1527", "498"],
               ["3", "2500", "50"])
          + "What happens if the logical address requested is Segment Id 2 and offset 1000?",
          ["Fetches the entry at the physical address 2527 for segment Id2", "A trap is generated", "Deadlock",
           "Fetches the entry at offset 27 in Segment Id 3"],
          "(b) A trap is generated",
          p("In segmentation the hardware first checks: offset &lt; limit? Only then does it add the base.")
          + p("Segment 2 has limit 498, but the offset is 1000. 1000 ≥ 498, so the address is outside the segment. "
              "The hardware raises a <b>trap</b> (addressing error) to the OS.")
          + p("Trap: (a) blindly adds base + offset = 1527 + 1000 = 2527 without the limit check.")
          + rev(("s24", "Segmentation")), level="b")
      + q("GATE CS 2015 (Set 2)",
          "Consider six memory partitions of sizes 200 KB, 400 KB, 600 KB, 500 KB, 300 KB and 250 KB, where KB "
          "refers to kilobyte. These partitions need to be allotted to four processes of sizes 357 KB, 210 KB, "
          "468 KB and 491 KB in that order. If the best fit algorithm is used, which partitions are NOT allotted to "
          "any process?",
          ["200 KB and 300 KB", "200 KB and 250 KB", "250 KB and 300 KB", "300 KB and 400 KB"],
          "(A) 200 KB and 300 KB",
          p("Best fit gives each process the <b>smallest</b> free partition that is big enough.")
          + ul("357 KB → 400 KB.", "210 KB → 250 KB.", "468 KB → 500 KB.", "491 KB → 600 KB (the only one left that fits).")
          + p("Unused: <b>200 KB and 300 KB</b>.")
          + rev(("s22", "Memory basics &amp; fragmentation")), level="b")
      + q("IBPS SO IT 2025 (memory-based)",
          "External fragmentation is commonly associated with which memory allocation technique?",
          ["Contiguous memory allocation", "Paging", "Segmentation with paging", "Non-contiguous memory allocation",
           "Virtual memory"],
          "(a) Contiguous memory allocation",
          p("In contiguous allocation each process needs one unbroken block. As processes come and go, free memory "
            "breaks into many small holes. The total free space may be enough, but no single hole is big enough: "
            "that is <b>external fragmentation</b>. Compaction is one fix.")
          + p("Paging removes external fragmentation (any free frame can hold any page). It has only internal "
              "fragmentation, in the last page of a process.")
          + rev(("s22", "Fragmentation")), level="b")
      + key("Pages = 2<sup>VA bits</sup> ÷ page size; page table = pages × entry size. EMAT = h(TLB + m) + "
            "(1 − h)(TLB + (levels + 1)m). In segmentation the offset must be less than the limit, else a trap. "
            "Contiguous allocation gives external fragmentation (fix: compaction or paging), while paging gives "
            "internal fragmentation only.", "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-os-vm", "Virtual Memory: Page Replacement, Belady's Anomaly, Thrashing",
      plain("Most PYQs give a reference string and a number of frames and ask for page faults under FIFO, LRU or "
            "Optimal.",
            "The one idea: FIFO throws out the page loaded earliest, LRU the page used longest ago, Optimal the page "
            "that will be used farthest in the future. Only FIFO can show Belady's anomaly.")
      + q("ISRO 2017 (May)",
          "Given reference to the following pages by a program 0, 9, 0, 1, 8, 1, 8, 7, 8, 7, 1, 2, 8, 2, 7, 8, 2, "
          "3, 8, 3. How many page faults will occur if the program has three page frames available to it and uses "
          "an optimal replacement?",
          ["7", "8", "9", "None of these"], "(a) 7",
          p("Optimal: on a fault with full frames, throw out the page whose next use is farthest away (or never).")
          + table(["Reference", "Frames after", "Fault?"],
                  ["0, 9", "0, 9", "2 faults"], ["0", "0, 9", "hit"], ["1", "0, 9, 1", "fault"],
                  ["8", "8, 9, 1", "fault (0 is never used again)"], ["1, 8", "8, 9, 1", "hits"],
                  ["7", "8, 7, 1", "fault (9 is never used again)"], ["8, 7, 1", "8, 7, 1", "hits"],
                  ["2", "8, 7, 2", "fault (1 is never used again)"], ["8, 2, 7, 8, 2", "8, 7, 2", "hits"],
                  ["3", "8, 3, 2", "fault (7 is never used again)"], ["8, 3", "8, 3, 2", "hits"])
          + p("Faults: 0, 9, 1, 8, 7, 2, 3 = <b>7</b>.")
          + rev(("s26", "Page replacement")), level="i")
      + q("ISRO 2014",
          "A computer has 16 pages of virtual address space but the size of main memory is only four frames. "
          "Initially the memory is empty. A program references the virtual pages in the order 0, 2, 4, 5, 2, 4, 3, "
          "11, 2, 10. How many page faults occur if LRU page replacement algorithm is used?",
          ["3", "5", "7", "8"], "(c) 7",
          ul("0, 2, 4, 5: four faults (cold start). Frames {0, 2, 4, 5}.",
             "2, 4: hits.",
             "3: fault. Least recently used is 0 → replace it. Frames {3, 2, 4, 5}.",
             "11: fault. Last uses: 5 (ref 4), 2 (ref 5), 4 (ref 6), 3 (ref 7). LRU is 5 → frames {3, 2, 4, 11}.",
             "2: hit.",
             "10: fault. LRU is now 4 → frames {3, 2, 10, 11}.")
          + p("Faults = 4 + 1 + 1 + 1 = <b>7</b>.")
          + rev(("s26", "LRU")), level="b")
      + q("ISRO 2017 (Dec)",
          "A system uses FIFO policy for page replacement. It has 4 page frames with no pages loaded to begin with. "
          "The system first accesses 50 distinct pages in some order and then accesses the same 50 pages in reverse "
          "order. How many page faults will occur?",
          ["96", "100", "97", "92"], "(a) 96",
          p("Number the pages 1 to 50 in the order of the first pass. First pass: every page is new → 50 faults. At the "
            "end the 4 frames hold the last 4 pages accessed (47, 48, 49, 50).")
          + p("Reverse pass starts with 50, 49, 48, 47: all in memory → 4 hits.")
          + p("Every later page (46 down to 1) was thrown out long ago → 46 faults.")
          + p("Total = 50 + 46 = <b>96</b>. GATE CS 2010 asked the 100-page version (answer 196).")
          + rev(("s26", "FIFO")), level="i")
      + q("UGC NET CS Jul 2016",
          "Consider the reference string 0 1 2 3 0 1 4 0 1 2 3 4. If FIFO page replacement algorithm is used, then "
          "the number of page faults with three page frames and four page frames are _______ and ______ "
          "respectively.",
          ["10, 9", "9, 9", "10, 10", "9, 10"], "(d) 9, 10",
          p("<b>3 frames:</b> 0, 1, 2, 3 (evict 0), 0 (evict 1), 1 (evict 2), 4 (evict 3) → 7 faults; then 0, 1 hit; "
            "2 (evict 0), 3 (evict 1) → 9; 4 hit. Total <b>9</b>.")
          + p("<b>4 frames:</b> 0, 1, 2, 3 → 4 faults; 0, 1 hit; 4 (evict 0) → 5; 0 (evict 1) → 6; 1 (evict 2) → 7; "
              "2 (evict 3) → 8; 3 (evict 4) → 9; 4 (evict 0) → 10. Total <b>10</b>.")
          + p("More frames gave <b>more</b> faults. This is <b>Belady's anomaly</b>, and this string is the classic "
              "example. It happens only with FIFO-type policies; LRU and Optimal never show it.")
          + rev(("s26", "Belady's anomaly")), level="i")
      + q("GATE CS 2018",
          "Consider a process executing on an operating system that uses demand paging. The average time for a "
          "memory access in the system is M units if the corresponding memory page is available in memory, and D "
          "units if the memory access causes a page fault. It has been experimentally measured that the average "
          "time taken for a memory access in the process is X units. Which one of the following is the correct "
          "expression for the page fault rate experienced by the process?",
          ["(D − M) / (X − M)", "(X − M) / (D − M)", "(D − X) / (D − M)", "(X − M) / (D − X)"],
          "(B) (X − M) / (D − M)",
          p("Let p = page fault rate. A fraction (1 − p) of accesses take M, and a fraction p take D.")
          + p("X = (1 − p)M + pD = M + p(D − M).")
          + p("So p = <b>(X − M) / (D − M)</b>.")
          + p("Quick check: if X = M (no faults), p = 0; if X = D (every access faults), p = 1. Only (B) gives both.")
          + rev(("s25", "Virtual memory &amp; page faults")), level="b")
      + q("IBPS SO IT 2023 (memory-based)",
          "Which of the following is a condition that occurs in computer systems when the system spends more time "
          "in swapping data between RAM and the hard drive than executing actual tasks?",
          ["Deadlock", "Thrashing", "Starvation", "Fragmentation", "Bottleneck"], "(b) Thrashing",
          p("When processes have too few frames, they fault again and again. The CPU sits waiting for the disk, "
            "utilisation drops, the OS may add even more processes, and paging gets worse. This is "
            "<b>thrashing</b>.")
          + p("Cures: give each process its working set of pages, use page-fault-frequency control, or reduce the "
              "degree of multiprogramming.")
          + rev(("s27", "Thrashing &amp; working set")), level="b")
      + key("Count faults by writing the frames after every reference; the first k distinct pages are always faults. "
            "Belady's anomaly is FIFO only (LRU and Optimal are stack algorithms). Fault rate p = (X − M) / (D − M), "
            "or EAT = (1 − p) × memory time + p × fault time. Thrashing means too few frames, with paging instead "
            "of work.", "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-os-disk", "Disk Scheduling and File Systems",
      plain("Disk PYQs ask total head movement under FCFS, SSTF, SCAN, C-SCAN, LOOK or C-LOOK. File-system PYQs ask "
            "the maximum file size from direct and indirect block pointers.",
            "The one idea: addresses per block = block size ÷ address size, and each level of indirection multiplies "
            "the reach by that number.")
      + q("IBPS SO IT 2022 (memory-based)",
          "Consider the following disk request sequence for I/O operations in a disk queue: 95, 180, 34, 119, 11, "
          "123, 62, 64. The disk head is initially positioned at cylinder 50. Calculate the total head movement to "
          "satisfy all the requests using FCFS disk scheduling.",
          ["440", "620", "560", "735", "644"], "(e) 644",
          p("FCFS serves requests in the given order. Add the distance of each move.")
          + p("50→95 = 45, 95→180 = 85, 180→34 = 146, 34→119 = 85, 119→11 = 108, 11→123 = 112, 123→62 = 61, "
              "62→64 = 2.")
          + p("Total = 45 + 85 + 146 + 85 + 108 + 112 + 61 + 2 = <b>644</b> cylinders.")
          + rev(("s29", "Disk scheduling")), level="b")
      + q("ISRO 2017 (May)",
          "Consider a disk system with 100 cylinders. The request to access the cylinders occur in the following "
          "sequences 4, 37, 10, 7, 19, 73, 2, 15, 6, 20. Assuming the head is currently at cylinder 50, what is the "
          "time taken to satisfy all requests if it takes 1 ms to move from one cylinder to adjacent one and "
          "shortest seek time first algorithm is used.",
          ["95 msec", "119 msec", "233 msec", "276 msec"], "(b) 119 msec",
          p("SSTF always goes to the nearest pending cylinder.")
          + p("From 50: 37 (13 away) is nearer than 73 (23). Then keep going down, because each next lower request is "
              "nearer than 73: 37 → 20 → 19 → 15 → 10 → 7 → 6 → 4 → 2. Finally 2 → 73.")
          + p("Movement = (50 − 2) + (73 − 2) = 48 + 71 = 119 cylinders × 1 ms = <b>119 ms</b>.")
          + p("ISRO 2017 (Dec) repeated this with 34 instead of 37 and 2 ms per cylinder: same 119 cylinders × 2 = 238 ms.")
          + rev(("s29", "SSTF")), level="b")
      + q("GATE CS 2016 (Set 1)",
          "Consider a disk queue with requests for I/O to blocks on cylinders 47, 38, 121, 191, 87, 11, 92, 10. The "
          "C-LOOK scheduling algorithm is used. The head is initially at cylinder number 63, moving towards larger "
          "cylinder numbers on its servicing pass. The cylinders are numbered from 0 to 199. The total head movement "
          "(in number of cylinders) incurred while servicing these requests is ____.",
          None, "346",
          p("C-LOOK: serve requests in one direction up to the last request, jump back to the lowest pending request, "
            "and serve upwards again. (LOOK-type: it does not go to the disk end.)")
          + ul("Up from 63: 87, 92, 121, 191 → 191 − 63 = 128.",
               "Jump back from 191 to 10 → 181 (GATE counts this jump as head movement).",
               "Up again: 11, 38, 47 → 47 − 10 = 37.")
          + p("Total = 128 + 181 + 37 = <b>346</b>.")
          + rev(("s29", "C-LOOK")), level="i")
      + q("GATE CS 2015 (Set 1)",
          "Suppose the following disk request sequence (track numbers) for a disk with 100 tracks is given: 45, 20, "
          "90, 10, 50, 60, 80, 25, 70. Assume that the initial position of the R/W head is on track 50. The "
          "additional distance that will be traversed by the R/W head when the Shortest Seek Time First (SSTF) "
          "algorithm is used compared to the SCAN (Elevator) algorithm (assuming that SCAN algorithm moves towards "
          "100 when it starts execution) is ____ tracks.",
          None, "10",
          p("<b>SSTF</b> from 50 (the request at 50 costs 0): 45 (5) → 60 (15) → 70 (10) → 80 (10) → 90 (10) → "
            "25 (65) → 20 (5) → 10 (10). Total = 130.")
          + p("<b>SCAN</b> going up: 60, 70, 80, 90, then reverse and serve 45, 25, 20, 10. The official answer "
              "reverses at the last request (90): (90 − 50) + (90 − 10) = 40 + 80 = 120.")
          + p("Additional distance = 130 − 120 = <b>10</b>.")
          + note("Key note: strictly, SCAN runs to the last track (99) before reversing, which gives 138 and makes "
                 "SSTF shorter. The official key (10) treats SCAN as reversing at 90, which is really LOOK. Use the "
                 "key's reading in the exam.")
          + rev(("s29", "SCAN vs LOOK")), level="a")
      + q("ISRO 2014",
          "There are 200 tracks on a disc platter and the pending requests have come in the order - 36, 69, 167, "
          "76, 42, 51, 126, 12 and 199. Assume the arm is located at the 100 track and moving towards track 199. If "
          "sequence of disc access is 126, 167, 199, 12, 36, 42, 51, 69 and 76 then which disc access scheduling "
          "policy is used?",
          ["Elevator", "Shortest seek-time first", "C-SCAN", "First Come First Served"], "(c) C-SCAN",
          p("Look at what happens after 199: the head jumps to the low end (12) and again serves <b>upwards</b> "
            "(36, 42, 51, 69, 76). Serving in only one direction with a jump back is <b>circular</b> scanning: "
            "C-SCAN.")
          + ul("Elevator (SCAN) would reverse at the top and serve 76, 69, 51 … going <b>down</b>.",
               "SSTF from 100 would go to 76 first (24 away), not 126 (26 away).",
               "FCFS would start with 36.")
          + rev(("s29", "C-SCAN")), level="b")
      + q("GATE CS 2012",
          "A file system with 300 GByte disk uses a file descriptor with 8 direct block addresses, 1 indirect block "
          "address and 1 doubly indirect block address. The size of each disk block is 128 Bytes and the size of "
          "each disk block address is 8 Bytes. The maximum possible file size in this file system is",
          ["3 KBytes", "35 KBytes", "280 KBytes", "dependent on the size of the disk"], "(B) 35 KBytes",
          p("Addresses per block = 128 / 8 = 16.")
          + ul("Direct: 8 blocks × 128 B = 1,024 B.",
               "Single indirect: 16 blocks × 128 B = 2,048 B.",
               "Double indirect: 16 × 16 = 256 blocks × 128 B = 32,768 B.")
          + p("Total = 1,024 + 2,048 + 32,768 = 35,840 B = <b>35 KB</b>.")
          + p("Trap: (D). The 300 GB disk is much larger, so the limit comes from the pointer structure, not the disk.")
          + rev(("s28", "File systems &amp; inodes")), level="i")
      + q("UGC NET CS Dec 2015",
          "A unix file system has 1-KB blocks and 4-byte disk addresses. What is the maximum file size if i-nodes "
          "contain 10 direct entries and one single, double and triple indirect entry each?",
          ["32 GB", "64 GB", "16 GB", "1 GB"], "(c) 16 GB",
          p("Addresses per block = 1024 / 4 = 256 = 2<sup>8</sup>.")
          + ul("Direct: 10 blocks.", "Single indirect: 256 blocks.", "Double indirect: 256<sup>2</sup> = 65,536 blocks.",
               "Triple indirect: 256<sup>3</sup> = 2<sup>24</sup> blocks.")
          + p("The triple-indirect part dominates: 2<sup>24</sup> blocks × 2<sup>10</sup> B = 2<sup>34</sup> B = "
              "<b>16 GB</b>. The other parts add only about 64 MB, so the answer is ≈ 16 GB.")
          + rev(("s28", "Inodes")), level="i")
      + key("FCFS: add the distances in the given order. SSTF: always the nearest request. SCAN goes to the disk end "
            "then reverses, LOOK reverses at the last request, and C-SCAN/C-LOOK jump back and serve in one "
            "direction only. Maximum file size = (direct + n + n<sup>2</sup> + n<sup>3</sup>) × block size, where "
            "n = block size ÷ address size.", "What these PYQs test")),
]
