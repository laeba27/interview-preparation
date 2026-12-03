"""PYQs — Programming (C output, C++/Java OOP) and Software Engineering.

Sources: GATE Overflow previous-year books (GATE CSE, ISRO CSE, UGC NET CSE, NIELIT) with the official keys.
Every code question was compiled and run (Apple clang / g++ / javac 21) before writing the solution.
"""
import html

from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 5 — Programming, OOP and Software Engineering"
NAV = "Programming &amp; SE"


def pre(src):
    """Code inside a question: escaped and kept as written."""
    return "<pre>" + html.escape(src.strip("\n")) + "</pre>"


E = html.escape

C_NOTES = 'Revise: <a href="govt-it-officer.html#s12">Programming &amp; OOP (C facts)</a>'
SE_NOTES = 'Revise: <a href="govt-it-officer.html#s11">Software Engineering</a>'


SECTIONS = [

    # ------------------------------------------------------------------ 1
    S("p-prog-ops", "C — operators, precedence and increment",
      plain("These questions give one line of C with many operators and ask for the value. "
            "Add brackets by precedence first, then evaluate. In C every comparison (<code>&lt;</code>, <code>==</code>) and "
            "every logical operator (<code>&amp;&amp;</code>, <code>||</code>) gives an <b>int 0 or 1</b>.")

      + q("GATE CS 2017 (Set 2)",
          "Consider the following C program. The output of the program is ______"
          + pre(r'''
#include<stdio.h>
int main () {
   int m=10;
   int n, n1;
   n=++m;
   n1=m++;
   n--;
   --n1;
   n-=n1;
   printf("%d", n);
   return 0;
}'''),
          None, "0",
          p("Key idea: <b>++m</b> (pre-increment) adds 1 first and then gives the value; "
            "<b>m++</b> (post-increment) gives the old value and adds 1 afterwards.")
          + table(["Statement", "m", "n", "n1"],
                  ["start", "10", "?", "?"],
                  ["n = ++m;", "11", "11", "?"],
                  ["n1 = m++;", "12", "11", "11"],
                  ["n--;", "12", "10", "11"],
                  ["--n1;", "12", "10", "10"],
                  ["n -= n1;", "12", "0", "10"])
          + p("So <code>n = 10 − 10 = 0</code>. Checked with gcc: prints <code>0</code>.")
          + note(C_NOTES), level="b")

      + q("UGC NET CS July 2016 (Paper II)",
          "Given i=0, j=1, k=-1, x=0.5, y=0.0, what is the output of the following expression in C language?"
          + pre("x*y < i+j || k"),
          ["-1", "0", "1", "2"], "(c) 1",
          p("Step 1 — precedence: <code>*</code> and <code>+</code> first, then <code>&lt;</code>, and <code>||</code> last. "
            "So the expression is <code>((x*y) &lt; (i+j)) || k</code>.")
          + p("Step 2 — <code>x*y = 0.0</code> and <code>i+j = 1</code>. <code>0.0 &lt; 1</code> is true, so it gives <b>1</b>.")
          + p("Step 3 — <code>1 || k</code>: the left side is already true, so <code>||</code> stops (short-circuit) and gives <b>1</b>.")
          + trap("Option (a) −1 is the trap: <code>||</code> never returns the value of k. It returns only 0 or 1.")
          + note(C_NOTES), level="b")

      + q("UGC NET CS June 2015 (Paper II)",
          "Given that x=7.5, j=−1.0, n=1.0, m=2.0 the value of <code>--x+j == x&gt;n&gt;=m</code> is:",
          ["0", "1", "2", "3"], "(a) 0",
          p("Step 1 — put brackets by precedence. Prefix <code>--</code> is highest, then <code>+</code>, then the relational "
            "operators <code>&gt;</code> and <code>&gt;=</code> (same level, left to right), and <code>==</code> is lower than them:")
          + code("(--x + j) == ((x > n) >= m)")
          + p("Step 2 — left side: <code>--x</code> makes x = 6.5, so <code>6.5 + (−1.0) = 5.5</code>.")
          + p("Step 3 — right side: <code>x &gt; n</code> is <code>6.5 &gt; 1.0</code> = <b>1</b>; then <code>1 &gt;= 2.0</code> = <b>0</b>.")
          + p("Step 4 — <code>5.5 == 0</code> is false, so the value is <b>0</b>. Checked with gcc: prints 0.")
          + trap("Do not read <code>x&gt;n&gt;=m</code> like maths (\"x is between\"). C does it in two steps and the first step "
                 "already turns the value into 0 or 1.")
          + note(C_NOTES), level="i")

      + q("ISRO 2014",
          "What is the output of the following C program?"
          + pre(r'''
#include<stdio.h>
void main(void){
   int shifty;
   shifty=0570;
   shifty=shifty>>4;
   shifty=shifty<<6;
   printf("The value of shifty is %o \n",shifty);
}'''),
          ["The value of shifty is 15c0", "The value of shifty is 4300",
           "The value of shifty is 5700", "The value of shifty is 2700"],
          "(d) The value of shifty is 2700",
          p("Key idea: a number that starts with <b>0</b> is <b>octal</b>, and <code>%o</code> prints in octal. "
            "One octal digit = 3 bits.")
          + p("Step 1 — <code>0570</code> in binary: 5 = 101, 7 = 111, 0 = 000 → <code>101 111 000</code> (= 376 decimal).")
          + p("Step 2 — <code>&gt;&gt; 4</code> drops the last 4 bits: <code>10111</code> = 23 decimal = octal <b>27</b>.")
          + p("Step 3 — <code>&lt;&lt; 6</code> adds 6 zero bits = two octal zeros: octal <b>2700</b> (= 1472 decimal).")
          + p("Checked with gcc: <code>The value of shifty is 2700</code>.")
          + trap("Shifting right by 4 and left by 6 is <b>not</b> the same as shifting left by 2: the right shift throws away bits first. "
                 "5700 is what you get if you forget that.")
          + note(C_NOTES), level="i")

      + key("Pattern: one expression, many operators. Order to remember: unary (<code>++ -- !</code>) → <code>* / %</code> → "
            "<code>+ -</code> → shifts → <code>&lt; &gt; &lt;= &gt;=</code> → <code>== !=</code> → <code>&amp;</code> → <code>^</code> → "
            "<code>|</code> → <code>&amp;&amp;</code> → <code>||</code> → <code>?:</code> → assignment. Post-increment gives the old value.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-prog-flow", "C — switch, loops, scope, static and macros",
      plain("Here the trick is in the control flow: a <code>switch</code> without <code>break</code> falls through, "
            "a <code>for</code> loop runs its three parts in a fixed order, a <code>static</code> local keeps its value between calls, "
            "and a macro is plain text replacement.")

      + q("GATE CS 2012",
          "What will be the output of the following C program segment?"
          + pre(r'''
char inChar = 'A';
switch ( inChar ) {
   case 'A' : printf ("Choice A \n");
   case 'B' :
   case 'C' : printf ("Choice B");
   case 'D' :
   case 'E' :
   default : printf ("No Choice");
}'''),
          ["No Choice", "Choice A",
           "Choice A<br>Choice B No Choice", "Program gives no output as it is erroneous"],
          "(c) Choice A / Choice B No Choice (official key: marks to all)",
          p("Step 1 — <code>inChar</code> is 'A', so control jumps to <code>case 'A'</code> and prints <code>Choice A</code> and a new line.")
          + p("Step 2 — there is no <code>break</code>, so control <b>falls through</b> to the next lines: "
              "<code>case 'C'</code> prints <code>Choice B</code>, and then <code>default</code> prints <code>No Choice</code>.")
          + p("Output: <code>Choice A</code> on the first line, <code>Choice BNo Choice</code> on the second. Checked with gcc.")
          + note("Disputed key: in the printed paper the escape was <code>\\ n</code> (with a space), so the exact output was unclear and "
                 "GATE gave <b>marks to all</b>. The technically correct choice is (c)."), level="b")

      + q("GATE CS 2015 (Set 3)",
          "Consider the following C program. The number of times printf statement is executed is _______."
          + pre(r'''
#include<stdio.h>
int main()
{
   int i, j, k = 0;
   j=2 * 3 / 4 + 2.0 / 5 + 8 / 5;
   k-=--j;
   for (i=0; i<5; i++)
   {
      switch(i+k)
      {
           case 1:
           case 2: printf("\n%d", i+k);
           case 3: printf("\n%d", i+k);
           default: printf("\n%d", i+k);
      }
   }
   return 0;
}'''),
          None, "10",
          p("Step 1 — find j. <code>2*3/4</code> is integer maths: 6/4 = <b>1</b>. <code>2.0/5</code> = <b>0.4</b> (double). "
            "<code>8/5</code> = <b>1</b>. Sum = 2.4, stored in an int, so <b>j = 2</b>.")
          + p("Step 2 — <code>k -= --j</code>: j becomes 1, so k = 0 − 1 = <b>−1</b>.")
          + p("Step 3 — the loop runs i = 0..4, so <code>i+k</code> = −1, 0, 1, 2, 3. Count the printf calls (no <code>break</code>, so fall-through):")
          + table(["i+k", "Enters at", "printf calls"],
                  ["−1", "default", "1"], ["0", "default", "1"], ["1", "case 1 → 2 → 3 → default", "3"],
                  ["2", "case 2 → 3 → default", "3"], ["3", "case 3 → default", "2"])
          + p("Total = 1 + 1 + 3 + 3 + 2 = <b>10</b>. Checked with gcc (a counter after each printf gives 10).")
          + note(C_NOTES), level="a")

      + q("ISRO 2014",
          "What is the output of the following C program?"
          + pre(r'''
#include<stdio.h>
#define SQR(x) (x*x)
int main()
{
   int a;
   int b=4;
   a=SQR(b+2);
   printf("%d\n",a);
   return 0;
}'''),
          ["14", "36", "18", "20"], "(a) 14",
          p("Key idea: a macro is <b>text replacement</b> done before compiling. No brackets are added around x.")
          + p("<code>SQR(b+2)</code> becomes <code>(b+2*b+2)</code>. Multiplication first: <code>4 + 2*4 + 2 = 4 + 8 + 2 = 14</code>. "
              "Checked with gcc: prints 14.")
          + trap("36 is what a function would give. To get 36 from a macro, write <code>#define SQR(x) ((x)*(x))</code>.")
          + note(C_NOTES), level="b")

      + q("ISRO 2017",
          "What is the output of the following program?"
          + pre(r'''
#include<stdio.h>
int tmp=20;
main()
{
  printf("%d", tmp);
  func();
  printf("%d", tmp);
}
func()
{
 static int tmp=10;
 printf("%d", tmp);
}'''),
          ["20 10 10", "20 10 20", "20 20 20", "10 10 10"], "(b) 20 10 20",
          p("Key idea: a local variable with the same name <b>hides</b> the global one only inside its own block.")
          + p("Step 1 — in <code>main</code> there is no local <code>tmp</code>, so it prints the global <b>20</b>.")
          + p("Step 2 — inside <code>func</code>, the local <code>static int tmp = 10</code> hides the global, so it prints <b>10</b>.")
          + p("Step 3 — back in <code>main</code>, the global is unchanged: <b>20</b>. Checked with gcc: <code>20 10 20</code>.")
          + p("(<code>main()</code> and <code>func()</code> without a return type is old C89 style — the type defaults to int.)")
          + note(C_NOTES), level="b")

      + q("GATE CS 2019",
          "Consider the following C program. Which one of the following values will be displayed on execution of the programs?"
          + pre(r'''
#include <stdio.h>
int r() {
      static int num=7;
      return num--;
}
int main() {
      for (r();r();r())
           printf("%d",r());
      return 0;
}'''),
          ["41", "52", "63", "630"], "(b) 52",
          p("Key ideas: (1) <code>static num</code> is set to 7 only once and keeps its value. "
            "(2) <code>return num--</code> returns the <b>old</b> value, then decreases num. "
            "(3) A <code>for</code> loop runs: init once → test → body → update → test → …")
          + table(["Step", "Call returns", "num after", "Printed"],
                  ["init r()", "7", "6", ""], ["test r()", "6 (true)", "5", ""], ["body r()", "5", "4", "5"],
                  ["update r()", "4", "3", ""], ["test r()", "3 (true)", "2", ""], ["body r()", "2", "1", "2"],
                  ["update r()", "1", "0", ""], ["test r()", "0 (false) → stop", "−1", ""])
          + p("Output: <code>52</code>. Checked with gcc.")
          + note(C_NOTES), level="a")

      + key("Pattern: (1) <code>switch</code> without <code>break</code> runs every case below the match, including default. "
            "(2) Integer division throws away the fraction before anything else. (3) <code>static</code> locals are initialised once. "
            "(4) Macros are text — expand them on paper, then apply precedence.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-prog-ptr", "C — pointers, arrays, strings, sizeof and parameter passing",
      plain("C passes every argument <b>by value</b>. A function can change the caller's variable only if it gets the "
            "variable's <b>address</b> and writes through it (<code>*p = …</code>). Changing the pointer itself changes only the local copy.")

      + q("GATE CS 2005",
          "What does the following C-statement declare? <code>int (*f) (int * );</code> "
          "<i>(Also asked in ISRO 2017.)</i>",
          ["A function that takes an integer pointer as argument and returns an integer",
           "A function that takes an integer as argument and returns an integer pointer",
           "A pointer to a function that takes an integer pointer as argument and returns an integer",
           "A function that takes an integer pointer as argument and returns a function pointer"],
          "(c) A pointer to a function that takes an integer pointer as argument and returns an integer",
          p("Read a declaration from the name outwards: <code>(*f)</code> → f is a <b>pointer</b>; "
            "<code>(int *)</code> after it → to a <b>function</b> taking an int pointer; <code>int</code> in front → that returns an int.")
          + p("Compare: <code>int *f(int *);</code> (no brackets around *f) is a <b>function</b> that returns <code>int *</code>. "
              "The brackets make the difference.")
          + note(C_NOTES), level="b")

      + q("GATE CS 2016 (Set 1)",
          "Consider the following C program. The output of the program is _________."
          + pre(r'''
# include <stdio.h>
void mystery (int *ptra, int *ptrb) {
    int *temp;
    temp = ptrb;
    ptrb =ptra;
    ptra = temp;
}
int main () {
   int a = 2016, b=0, c= 4, d = 42;
   mystery (&a, &b);
   if (a < c)
        mystery (&c, &a);
   mystery (&a, &d);
   printf("%d\n", a);
}'''),
          None, "2016",
          p("Key idea: <code>mystery</code> swaps its two <b>local pointer copies</b>. It never writes <code>*ptra</code> or "
            "<code>*ptrb</code>, so no variable in <code>main</code> changes.")
          + p("So a stays 2016. <code>a &lt; c</code> is <code>2016 &lt; 4</code> = false, and the last call changes nothing. "
              "Output: <b>2016</b>. Checked with gcc.")
          + trap("If you think the function swaps a and b you get a = 0, then the if is true … and a wrong answer. "
                 "To really swap, the function must do <code>t = *ptra; *ptra = *ptrb; *ptrb = t;</code>.")
          + note(C_NOTES), level="i")

      + q("GATE CS 2015 (Set 3)",
          "Consider the following C program. The output of the program is _______."
          + pre(r'''
#include<stdio.h>
int main() {
   static int a[] = {10, 20, 30, 40, 50};
   static int *p[] = {a, a+3, a+4, a+1, a+2};
   int **ptr = p;
   ptr++;
   printf("%d%d", ptr-p, **ptr);
}'''),
          None, "140",
          p("Step 1 — <code>p</code> is an array of 5 pointers; <code>ptr</code> starts at <code>p[0]</code>.")
          + p("Step 2 — <code>ptr++</code> moves it to <code>p[1]</code>. So <code>ptr - p</code> = <b>1</b> "
              "(pointer subtraction counts <i>elements</i>, not bytes).")
          + p("Step 3 — <code>*ptr</code> = <code>p[1]</code> = <code>a+3</code>, so <code>**ptr</code> = <code>a[3]</code> = <b>40</b>.")
          + p("Step 4 — the format <code>\"%d%d\"</code> has no space, so it prints <code>1</code> then <code>40</code> → <b>140</b>. "
              "Checked with gcc.")
          + note(C_NOTES), level="i")

      + q("ISRO 2016",
          "What will be output of the following program? Assume that you are running this program in little-endian processor."
          + pre(r'''
#include<stdio.h>
int main()
{
   short a=320;
   char *ptr;
   ptr=(char *)&a;
   printf("%d",*ptr);
   return 0;
}'''),
          ["1", "320", "64", "Compilation error"], "(c) 64",
          p("Step 1 — 320 in hex (2 bytes) is <code>0x0140</code>: high byte <code>0x01</code>, low byte <code>0x40</code>.")
          + p("Step 2 — <b>little-endian</b> stores the <b>low byte first</b> (at the lower address). "
              "A <code>char *</code> reads just that first byte: <code>0x40</code> = <b>64</b>.")
          + p("Checked with gcc on a little-endian machine: prints 64. On a big-endian machine it would print 1 (option a).")
          + note(C_NOTES), level="i")

      + q("GATE CS 2017 (Set 1)",
          "Consider the following C program."
          + pre(r'''
#include<stdio.h>
#include<string.h>
void printlength(char *s, char *t) {
  unsigned int c=0;
  int len = ((strlen(s) - strlen(t)) > c) ? strlen(s) : strlen(t);
  printf("%d\n", len);
}
void main() {
  char *x = "abc";
  char *y = "defgh";
  printlength(x,y);
}''')
          + "Recall that <code>strlen</code> is defined in <code>string.h</code> as returning a value of type <code>size_t</code>, "
            "which is an unsigned int. The output of the program is __________ .",
          None, "3",
          p("Step 1 — <code>strlen(s) = 3</code>, <code>strlen(t) = 5</code>.")
          + p("Step 2 — both are <b>unsigned</b>, so <code>3 − 5</code> does not give −2. It wraps around to a huge positive "
              "number (2<sup>32</sup> − 2 or 2<sup>64</sup> − 2).")
          + p("Step 3 — that huge number <code>&gt; 0</code> is true, so <code>len = strlen(s) = 3</code>. Checked with gcc: prints 3.")
          + trap("The natural answer 5 (\"print the longer string\") is wrong. Unsigned subtraction never goes negative.")
          + note(C_NOTES), level="a")

      + q("UGC NET CS Oct 2020 (Paper II)",
          "Suppose you are compiling on a machine with 1-byte chars, 2-byte shorts, 4-byte ints, and 8-byte doubles, and with alignment "
          "rules that require the address of every primitive data element to be an integer multiple of the element's size. Suppose "
          "further that the compiler is not permitted to reorder fields; padding is used to ensure alignment. How much space will be "
          "consumed by the following array?"
          + pre(r'''
struct {
    short s;
    char c;
    short t;
    char d;
    double r;
    int i;
} A[10]; /*10 element array of structs */'''),
          ["150 bytes", "320 bytes", "240 bytes", "200 bytes"], "(c) 240 bytes",
          p("Place each field at the next address that is a multiple of its own size:")
          + table(["Field", "Size", "Offset", "Note"],
                  ["short s", "2", "0–1", ""], ["char c", "1", "2", ""], ["short t", "2", "4–5", "1 byte padding at 3"],
                  ["char d", "1", "6", ""], ["double r", "8", "8–15", "1 byte padding at 7"], ["int i", "4", "16–19", ""])
          + p("Fields end at byte 20. In an array every element must start at a multiple of 8 (the largest field), "
              "so the struct is rounded up to <b>24</b> bytes. 10 × 24 = <b>240</b>.")
          + p("Checked with gcc and <code>offsetof</code>: offsets 0, 2, 4, 6, 8, 16 and <code>sizeof(A) = 240</code>.")
          + trap("200 bytes forgets the tail padding (20 × 10). 150 bytes ignores padding altogether.")
          + note(C_NOTES), level="a")

      + key("Pattern: (1) a function changes the caller only through <code>*p</code>; (2) <code>ptr − p</code> counts elements; "
            "(3) <code>size_t</code> is unsigned, so <code>a − b</code> never goes below 0; (4) little-endian keeps the low byte first; "
            "(5) struct size = fields + padding, rounded up to the largest field's alignment.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-prog-rec", "Recursion and static variables in recursive calls",
      plain("Trace recursion with a small table: one row per call, with the parameter values and any static variable. "
            "Remember that a <code>static</code> local is <b>shared by all calls</b>, while ordinary locals are new in each call.")

      + q("GATE CS 2004",
          "Consider the following C function. The value returned by f(1) is: <i>(Also asked in ISRO 2008.)</i>"
          + pre(r'''
int f(int n)
{
   static int i = 1;
   if(n >= 5) return n;
   n = n+i;
   i++;
   return f(n);
}'''),
          ["5", "6", "7", "8"], "(c) 7",
          table(["Call", "n on entry", "i on entry", "n after n = n+i", "i after i++"],
                ["f(1)", "1", "1", "2", "2"], ["f(2)", "2", "2", "4", "3"], ["f(4)", "4", "3", "7", "4"],
                ["f(7)", "7", "4", "— (7 ≥ 5, return 7)", ""])
          + p("Because i is static it keeps growing (1, 2, 3 …) across calls. Answer <b>7</b>. Checked with gcc.")
          + trap("If you reset i to 1 in every call you get 1→2→3→4→5 and pick 5.")
          + note(C_NOTES), level="i")

      + q("GATE CS 2016 (Set 1)",
          "What will be the output of the following C program?"
          + pre(r'''
void count (int n) {
  static int d=1;
  printf ("%d",n);
  printf ("%d",d);
  d++;
  if (n>1) count (n-1);
  printf ("%d",d);
}
void main(){
  count (3);
}'''),
          ["3 1 2 2 1 3 4 4 4", "3 1 2 1 1 1 2 2 2", "3 1 2 2 1 3 4", "3 1 2 1 1 1 2"], "(a) 3 1 2 2 1 3 4 4 4",
          p("Step 1 — going <b>down</b> (before the recursive call) each call prints n and d, then increases d:")
          + ul("count(3): prints 3, 1 → d = 2", "count(2): prints 2, 2 → d = 3", "count(1): prints 1, 3 → d = 4 (no further call)")
          + p("Step 2 — coming <b>back up</b>, each of the 3 calls prints d once. d is static, so all of them see the same d = 4: "
              "prints 4, 4, 4.")
          + p("Output: <code>312213444</code>. Checked with gcc.")
          + trap("Options (c) and (d) have only 7 numbers. Count the prints: 3 calls × 2 on the way down + 3 on the way up = 9.")
          + note(C_NOTES), level="a")

      + q("GATE CS 2018",
          "Consider the following C program. The output of this program is ______."
          + pre(r'''
#include<stdio.h>
int counter=0;
int calc (int a, int b) {
      int c;
      counter++;
      if(b==3) return (a*a*a);
      else {
             c = calc(a, b/3);
             return (c*c*c);
      }
}
int main() {
     calc(4, 81);
     printf("%d", counter);
}'''),
          None, "4",
          p("The question only asks how many times <code>calc</code> runs. b is divided by 3 on each call and stops at 3:")
          + p("calc(4, 81) → calc(4, 27) → calc(4, 9) → calc(4, 3) stops. That is <b>4</b> calls, so counter = 4.")
          + p("(The returned value is 4<sup>81</sup>, which overflows int — but it is never printed.) Checked with gcc: prints 4.")
          + note(C_NOTES), level="i")

      + q("UGC NET CS Jan 2017 (Paper III)",
          "Consider the following JAVA program. What does this program print?"
          + pre(r'''
public class First {
    public static int CBSE (int x) {
            if (x < 100)x = CBSE (x+10);
            return (x-1);
           }
     public static void main(String[]args){
            System.out.print(First.CBSE(60));
     }
}'''),
          ["59", "95", "69", "99"], "(b) 95",
          p("Step 1 — calls go down: CBSE(60) → CBSE(70) → CBSE(80) → CBSE(90) → CBSE(100). At 100 the <code>if</code> is false, "
            "so it returns 100 − 1 = <b>99</b>.")
          + p("Step 2 — each caller sets its x to the returned value and returns x − 1 again:")
          + table(["Call", "x after the inner call", "Returns"],
                  ["CBSE(100)", "100 (no call)", "99"], ["CBSE(90)", "99", "98"], ["CBSE(80)", "98", "97"],
                  ["CBSE(70)", "97", "96"], ["CBSE(60)", "96", "95"])
          + p("Answer <b>95</b>. Checked with javac/java.")
          + trap("99 is the value at the bottom only. Every level on the way back subtracts 1 more (5 levels → 100 − 5).")
          + note('Revise: <a href="java.html#s7">Java methods</a>'), level="i")

      + key("Pattern: write a call table (going down, then coming back). Prints before the recursive call appear in calling order; "
            "prints after it appear in reverse order. A static variable has one copy for all calls.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-prog-oop", "C++ OOP — abstract classes, overloading, overriding, constructors",
      plain("C++ OOP questions in ISRO, UGC NET and NIELIT are mostly definitions (abstract class, overloading vs overriding, which "
            "operators cannot be overloaded) plus a few short programs on constructors and destructors.")

      + q("ISRO 2008",
          "We can make a class abstract by",
          ["Declaring it abstract using the virtual keyword", "Making at least one member function as virtual function",
           "Making at least one member function as pure virtual function", "Making all member function const."],
          "(c) Making at least one member function as pure virtual function",
          p("In C++ there is no <code>abstract</code> keyword. A class becomes abstract when it has at least one "
            "<b>pure virtual function</b>, written with <code>= 0</code>:")
          + code("class Shape { public: virtual double area() = 0; };")
          + p("Now <code>Shape s;</code> is a compile error (\"variable type 'Shape' is an abstract class\" — checked with g++). "
              "A plain virtual function (option b) only enables run-time binding; the class can still have objects.")
          + note('Revise: <a href="oops-fun.html#s5">Abstraction</a>'), level="b")

      + q("UGC NET CS Dec 2014 (Paper II)",
          "Which of the following differentiates between overloaded functions and overridden functions?",
          ["Overloading is a dynamic or runtime binding and overridden is a static or compile time binding.",
           "Overloading is a static or compile time binding and overriding is dynamic or runtime binding.",
           "Redefining a function in a friend class is called overloading, while redefining a function in a derived class is called as overridden function.",
           "Redefining a function in a derived class is called function overloading, while redefining a function in a friend class is called function overriding."],
          "(b) Overloading is static (compile-time) binding; overriding is dynamic (run-time) binding",
          table(["", "Overloading", "Overriding"],
                ["Where", "Same class (same scope)", "Base class and derived class"],
                ["Signature", "Same name, <b>different</b> parameters", "Same name, <b>same</b> parameters"],
                ["Chosen", "At compile time, from the argument types", "At run time, from the actual object (needs <code>virtual</code> in C++)"],
                ["Polymorphism type", "Compile-time (ad-hoc)", "Run-time"])
          + note('Revise: <a href="oops-fun.html#s7">Polymorphism</a> · <a href="java.html#s11">Java polymorphism</a>'), level="b")

      + q("ISRO 2017",
          "Which of the following operator(s) cannot be overloaded?",
          [".(member Access or Dot operator)", "?: (ternary or Conditional Operator)", ":: ( Scope Resolution Operator)",
           "All of the above"],
          "(d) All of the above",
          p("C++ does not allow overloading of: <code>.</code> (member access), <code>.*</code> (pointer-to-member), "
            "<code>::</code> (scope resolution), <code>?:</code> (conditional), <code>sizeof</code>, <code>typeid</code>.")
          + p("Memory hook: the ones that work on <b>names and types</b> at compile time, not on values. "
              "By contrast <code>-&gt;</code>, <code>[]</code>, <code>()</code>, <code>new</code>, <code>&lt;&lt;</code> <i>can</i> be overloaded.")
          + note('Revise: <a href="govt-it-officer.html#s12">Programming &amp; OOP</a>'), level="b")

      + q("ISRO 2013",
          "What is the right way to declare a copy constructor of a class if the name of the class is MyClass?",
          ["MyClass (constant MyClass * arg)", "MyClass (constant MyClass &amp; arg)", "MyClass (MyClass arg)",
           "MyClass (MyClass * arg)"],
          "(b) MyClass (constant MyClass &amp; arg)",
          p("(The paper writes \"constant\" for the keyword <code>const</code>.) A copy constructor takes the source object "
            "<b>by reference</b>, usually const: <code>MyClass(const MyClass &amp;arg)</code>.")
          + p("Why not by value (option c)? Passing by value needs a copy — which would call the copy constructor again, "
              "forever. So C++ rejects it at compile time. A pointer (a, d) makes an ordinary constructor, not a copy constructor.")
          + p("Checked with g++: <code>MyClass b = a;</code> calls <code>MyClass(const MyClass &amp;)</code>.")
          + note('Revise: <a href="oops-fun.html#s3">Class, constructor &amp; new</a>'), level="i")

      + q("NIELIT Scientist B (IT) July 2017",
          "Give the output"
          + pre(r'''
#include<iostream>
using namespace std;
class Base
{
public:
     int x,y;
public:
     Base(int i, int j){x=i;y=j;}
};
class Derived:public Base
{
public:
     Derived(int i,int j):x(i),y(j){}
     void print(){cout<< x << ""<<y ;}
};
int main(void)
{
     Derived q(10,10);
     q.print();
     return 0;
}'''),
          ["10 10", "Compiler Error", "0 0", "None of the option"], "(b) Compiler Error",
          p("Two problems, both caught by the compiler:")
          + ol("A constructor's initializer list may name only <b>its own</b> data members or its <b>base class</b>. "
               "x and y belong to Base, so <code>:x(i), y(j)</code> is illegal.",
               "Base has no default constructor, so Derived must call <code>Base(i, j)</code> explicitly.")
          + p("Fix: <code>Derived(int i, int j) : Base(i, j) {}</code> — then it prints <code>1010</code>. "
              "Checked with g++: \"member initializer 'x' does not name a non-static data member or base class\".")
          + note('Revise: <a href="oops-fun.html#s6">Inheritance</a>'), level="i")

      + q("NIELIT Scientist B (IT) July 2017",
          "Give the output"
          + pre(r'''
#include<iostream>
using namespace std;
class Base1{
public:
~Base1() {cout<<"Base1's destructor"<<endl;}
};
class Base2
{
public:
~Base2(){cout<<"Base2's destructor"<<endl;}
};
class Derived : public Base1,public Base2{
public:
~Derived(){cout<<"Derived's destructor"<<endl; }
};
int main()
{
Derived d;
return 0;
}'''),
          ["Base1's destructor<br>Base2's destructor<br>Derived's Destructor",
           "Derived's Destructor<br>Base2's destructor<br>Base1's destructor",
           "Derived's Destructor", "Compiler Dependent"],
          "(b) Derived, then Base2, then Base1",
          p("Rule: constructors run <b>base first</b>, in the order the bases are listed "
            "(<code>Base1</code>, <code>Base2</code>, then <code>Derived</code>). Destructors run in the <b>exact reverse</b> order.")
          + p("So: <code>Derived's destructor</code> → <code>Base2's destructor</code> → <code>Base1's destructor</code>. "
              "This is fixed by the language, not compiler dependent. Checked with g++.")
          + note('Revise: <a href="oops-fun.html#s6">Inheritance</a>'), level="i")

      + key("Pattern: abstract class = at least one pure virtual function (<code>= 0</code>); overloading = compile time, overriding = "
            "run time; <code>. .* :: ?: sizeof</code> cannot be overloaded; copy constructor takes <code>const T&amp;</code>; "
            "constructors run base → derived, destructors derived → base.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-prog-java", "Java — output questions, references, overloading, abstract classes",
      plain("Java questions in ISRO and UGC NET test small language rules: what <code>Math.floor</code> returns, short-circuit "
            "<code>||</code>, that <code>while</code> needs a boolean, that arrays are objects shared by reference, and how Java picks "
            "an overloaded method by the <b>declared</b> type.")

      + q("ISRO 2011",
          "Find the output of the following Java code line <code>System.out.println(Math.floor(-7.4))</code> "
          "<i>(paper printed \"printIn\" and \"math\" — typos fixed)</i>",
          ["-7", "-8", "-7.4", "-7.0"], "(b) -8",
          p("<code>Math.floor(x)</code> gives the largest whole number <b>≤ x</b>. On the number line, the whole number just below "
            "−7.4 is <b>−8</b> (not −7, because −7 is bigger than −7.4).")
          + p("Note: <code>floor</code> returns a <code>double</code>, so Java actually prints <code>-8.0</code> (checked with javac/java). "
              "Of the options, −8 is the right value.")
          + trap("−7.0 is <code>Math.ceil(-7.4)</code>. For negative numbers floor moves <i>away</i> from zero.")
          + note('Revise: <a href="java.html#tricky">Java tricky outputs</a>'), level="i")

      + q("ISRO 2013",
          "What is the output of the following program? <i>(missing semicolon and \"printIn\" in the paper fixed)</i>"
          + pre(r'''
class Test
{
  public static void main (String [] args)
  {
    int x = 0;
    int y = 0;
    for (int z = 0; z < 5; z++)
    {
       if((++x >2)||(++y > 2))
       {
           x++;
       }
    }
  System.out.println (x+ "" + y);
  }
}'''),
          ["8 2", "8 5", "8 3", "5 3"], "(a) 8 2",
          p("Key idea: with <code>||</code>, if the left side is true the right side (<code>++y</code>) is <b>not run</b>.")
          + table(["z", "++x", "x &gt; 2?", "++y runs?", "x++?", "x, y after"],
                  ["0", "1", "no", "yes → y = 1, 1 &gt; 2 no", "no", "1, 1"],
                  ["1", "2", "no", "yes → y = 2, 2 &gt; 2 no", "no", "2, 2"],
                  ["2", "3", "yes", "skipped", "yes", "4, 2"],
                  ["3", "5", "yes", "skipped", "yes", "6, 2"],
                  ["4", "7", "yes", "skipped", "yes", "8, 2"])
          + p("Prints <code>82</code> (x = 8, y = 2). Checked with javac/java.")
          + note('Revise: <a href="java.html#s4">Operators &amp; control flow</a>'), level="i")

      + q("ISRO 2014",
          "Consider the following Java code fragment:"
          + pre(r'''
public class While
{
  public void loop()
  {
     int x = 0;
     while(1)
     {
        System.out.println("x plus one is" +(x+1));
     }
  }
}'''),
          ["There is syntax error in line no. 1", "There is syntax errors in line nos. 1 &amp; 6",
           "There is syntax error in line no. 8", "There is syntax error in line no. 6"],
          "(d) There is syntax error in line no. 6",
          p("Line 6 is <code>while(1)</code>. In Java a condition must be <code>boolean</code>; an int is not converted to true/false "
            "as in C. javac says: \"incompatible types: int cannot be converted to boolean\" (checked).")
          + p("Line 1 is fine: <code>While</code> with a capital W is a legal class name — Java keywords are lower case.")
          + note('Revise: <a href="java.html#s4">Operators &amp; control flow</a>'), level="b")

      + q("UGC NET CS Jan 2017 (Paper III)",
          "Given the array of integers 'array' shown below: 13, 7, 27, 2, 18, 33, 9, 11, 22, 8. "
          "What is the output of the following JAVA statements?"
          + pre(r'''
int[] p = new int [10];
int[] q = new int [10];
for (int k=0; k< 10; k++)
    p[k]=array [k];
q=p;
p[4]=20;
System.out.println(array[4]+":"+q[4]);'''),
          ["20:20", "18:18", "18:20", "20:18"], "(c) 18:20",
          p("Step 1 — the loop copies the <b>values</b> of <code>array</code> into p. p is a separate array, so changing p later "
            "does not touch <code>array</code>. <code>array[4]</code> stays <b>18</b>.")
          + p("Step 2 — <code>q = p</code> copies the <b>reference</b>: q and p now point to the same array object.")
          + p("Step 3 — <code>p[4] = 20</code> is therefore seen through q too: <code>q[4] = 20</code>. Output <code>18:20</code> (checked).")
          + note('Revise: <a href="java.html#s6">Arrays</a> · <a href="java.html#s7">Pass-by-value</a>'), level="i")

      + q("UGC NET CS June 2019 (Paper II)",
          "What is the output of the following JAVA program?"
          + pre(r'''
public class Good {
    private int m;
    public Good (int m){this.m=m;}
    public Boolean equals (Good n) {return n.m==m;}
    public static void main (string args[]){
        Good m1 = new Good(22);
        Good m2 = new Good(22);
        Object s1 = new Good(22);
        Object s2 = new Good(22);
        System.out.println(m1.equals(m2));
        System.out.println(s1.equals(s2));
        System.out.println(m1.equals(s2));
        System.out.println(s1.equals(m2));
    }
}'''),
          ["True, True, False, False", "True, False, True, False", "True, True, False, True", "True, False, False, False"],
          "(d) True, False, False, False — key disputed (see note)",
          p("Key idea: <code>equals(Good n)</code> does <b>not override</b> <code>Object.equals(Object o)</code> — the parameter type "
            "is different, so it is an <b>overload</b>. Java picks an overload at compile time from the <b>declared</b> types.")
          + table(["Call", "Declared types", "Method chosen", "Result"],
                  ["m1.equals(m2)", "Good, Good", "equals(Good) — compares m", "true"],
                  ["s1.equals(s2)", "Object, Object", "Object.equals — same object?", "false"],
                  ["m1.equals(s2)", "Good, Object", "Object.equals (argument is Object)", "false"],
                  ["s1.equals(m2)", "Object, Good", "Object.equals (Object has no equals(Good))", "false"])
          + p("Checked with javac/java after fixing <code>string</code> → <code>String</code>: prints true, false, false, false.")
          + note("Disputed key: as printed, <code>main(string args[])</code> does not compile (javac: \"cannot find symbol: string\"), "
                 "and GATE Overflow lists this question with no valid key (X). Read as <code>String</code>, the correct answer is (d). "
                 'Revise: <a href="java.html#s11">Polymorphism</a> · <a href="java.html#s13">The Object class</a>'), level="a")

      + q("NIELIT Scientist B (IT) July 2017",
          "Which of the following is false about abstract classes in Java?",
          ["If we derive an abstract class and do not implement all the abstract methods, then the derived class should also be marked as abstract using 'abstract' keyword.",
           "Abstract classes can have constructors.", "A class can be made abstract without any abstract method.",
           "A class can inherit from multiple abstract classes."],
          "(d) A class can inherit from multiple abstract classes",
          p("(a) True — a subclass that leaves any abstract method unimplemented must itself be <code>abstract</code>.")
          + p("(b) True — an abstract class can have a constructor; it runs when a subclass object is created "
              "(checked: <code>new C()</code> prints the abstract parent's constructor message).")
          + p("(c) True — <code>abstract class A {}</code> is legal even with no abstract method; it just cannot be instantiated.")
          + p("(d) <b>False</b> — a Java class can <code>extends</code> only <b>one</b> class (abstract or not). Multiple inheritance of type "
              "is done with <code>implements</code> on several interfaces.")
          + note('Revise: <a href="java.html#s12">Abstract vs interface</a>'), level="b")

      + key("Pattern: <code>floor</code> goes down (−7.4 → −8.0); <code>||</code>/<code>&amp;&amp;</code> short-circuit; Java conditions "
            "must be boolean; array assignment copies the reference; overloads are chosen by declared type, overrides by the real "
            "object; one <code>extends</code>, many <code>implements</code>.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-prog-se-design", "Software engineering — SDLC models, CMM, cohesion and coupling",
      plain("These are one-line fact questions. Learn three lists in order: the five CMM levels, the seven types of cohesion "
            "(best to worst) and the types of coupling (best to worst). Good design = <b>high cohesion, low coupling</b>.")

      + q("GATE IT 2007",
          "In the Spiral model of software development, the primary determinant in selecting activities in each iteration is "
          "<i>(also asked in ISRO 2016)</i>",
          ["Iteration size", "Cost", "Adopted process such as Rational Unified Process or Extreme Programming", "Risk"],
          "(d) Risk",
          p("Boehm's spiral model is <b>risk-driven</b>. Each loop has four quadrants: set objectives → identify and resolve "
            "<b>risks</b> (often with a prototype) → develop and test → plan the next loop. What to do next is decided by the "
            "biggest remaining risk.")
          + note(SE_NOTES), level="b")

      + q("UGC NET CS Oct 2020 (Paper II)",
          "Match List I with List II, with reference to CMM developed by Software Engineering Institute (SEI)."
          + table(["List I", "List II"], ["(A) INITIAL", "(I) Process measurement"], ["(B) REPEATABLE", "(II) Process definition"],
                  ["(C) DEFINED", "(III) Project management"], ["(D) MANAGED", "(IV) ADHOC"]),
          ["A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"],
          "(c) A-IV, B-III, C-II, D-I",
          table(["Level", "Name", "Focus"],
                ["1", "Initial", "Ad hoc, success depends on individuals"],
                ["2", "Repeatable", "Basic project management (cost, schedule, tracking)"],
                ["3", "Defined", "Organisation-wide standard process is defined"],
                ["4", "Managed", "Process and product are measured (quantitative)"],
                ["5", "Optimizing", "Continuous process improvement, defect prevention"])
          + p("So Initial–Adhoc, Repeatable–Project management, Defined–Process definition, Managed–Process measurement.")
          + trap("ISRO 2014 asked \"which is <b>not</b> a CMM level?\" with \"Measurable\" as the answer — the real word is <b>Managed</b>.")
          + note(SE_NOTES), level="i")

      + q("GATE CS 2014 (Set 3)",
          "In the context of modular software design, which one of the following combinations is desirable? "
          "<i>(also asked in ISRO 2017)</i>",
          ["High cohesion and high coupling", "High cohesion and low coupling", "Low cohesion and high coupling",
           "Low cohesion and low coupling"],
          "(b) High cohesion and low coupling",
          p("<b>Cohesion</b> = how closely the parts <i>inside</i> one module belong together. We want it high: each module does one job.")
          + p("<b>Coupling</b> = how much one module depends on <i>other</i> modules. We want it low: a change in one module "
              "should not break the others.")
          + note(SE_NOTES), level="b")

      + q("UGC NET CS Oct 2020 (Paper II)",
          "Arrange the following types of Cohesion from the best to worst type. "
          "(a) Logical Cohesion (b) Sequential Cohesion (c) Communication Cohesion (d) Temporal Cohesion (e) Procedural Cohesion",
          ["a → d → e → c → b", "a → e → d → c → b", "b → e → c → d → a", "b → c → e → d → a"],
          "(d) b → c → e → d → a",
          p("Full order, best to worst (memory hook <b>\"Fun Sunday Comes, People Take Long Coffee\"</b>):")
          + ol("<b>F</b>unctional — does exactly one task", "<b>S</b>equential — output of one part is input to the next",
               "<b>C</b>ommunicational — parts work on the same data", "<b>P</b>rocedural — parts follow a fixed order of steps",
               "<b>T</b>emporal — parts run at the same time (e.g. start-up code)",
               "<b>L</b>ogical — similar kind of jobs, chosen by a flag", "<b>C</b>oincidental — no real relation (worst)")
          + p("From the given five: Sequential → Communicational → Procedural → Temporal → Logical = b → c → e → d → a.")
          + note(SE_NOTES), level="i")

      + q("ISRO 2013",
          "Which of the following types of coupling has the weakest coupling?",
          ["Pathological coupling", "Control coupling", "Data coupling", "Message coupling"], "(d) Message coupling",
          p("Coupling from <b>weakest (best)</b> to <b>strongest (worst)</b>:")
          + p("No coupling → <b>Message</b> → Data → Stamp → Control → External → Common → Content (pathological).")
          + p("Message coupling (modules talk only by passing messages, as objects do) is the weakest of the four options. "
              "Data coupling is the weakest in the classic Pressman list that stops at data — that is why (c) tempts.")
          + note(SE_NOTES), level="i")

      + q("ISRO 2017",
          "In software maintenance tackling the changes in the hardware or software environment where the software works, is",
          ["Corrective maintenance", "Perfective maintenance", "Adaptive maintenance", "Preventive maintenance"],
          "(c) Adaptive maintenance",
          table(["Type", "Why we change the software"],
                ["Corrective", "Fix bugs found in use"],
                ["Adaptive", "Make it work in a new environment — new OS, hardware, database, platform"],
                ["Perfective", "Add or improve features users ask for"],
                ["Preventive", "Restructure / clean up to avoid future problems"])
          + note(SE_NOTES), level="b")

      + key("Pattern: spiral = risk; waterfall = no going back, no risk analysis; prototype = unclear requirements. "
            "CMM: Initial → Repeatable → Defined → Managed → Optimizing. Cohesion high (Functional best, Coincidental worst), "
            "coupling low (Data/Message best, Content worst).",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 8
    S("p-prog-se-test", "Software engineering — testing, cyclomatic complexity, COCOMO and function points",
      plain("This is where the numericals are. Know four formulas: cyclomatic complexity <b>V(G) = E − N + 2 = P + 1</b>; "
            "basic COCOMO <b>E = a(KLOC)<sup>b</sup></b> and <b>D = c(E)<sup>d</sup></b>; function points "
            "<b>FP = UFP × (0.65 + 0.01 × ΣF<sub>i</sub>)</b>; availability <b>MTBF / (MTBF + MTTR)</b>.")

      + q("ISRO 2014",
          "Consider the following pseudo-code. What is cyclomatic complexity of the above pseudo-code?"
          + pre(r'''
while (m<n)
  if (x>y ) and (a<b) then
      a=a+1
      y=y-1
  end if
m=m+1 end while'''),
          ["2", "3", "4", "5"], "(c) 4",
          p("Shortcut: <b>V(G) = number of simple decisions (predicates) + 1</b>.")
          + p("Decisions: <code>m &lt; n</code> (loop test) is 1. The <code>if</code> has a compound condition "
              "<code>(x&gt;y) and (a&lt;b)</code>, which is <b>2</b> simple conditions in the flow graph. So P = 3 and V(G) = 3 + 1 = <b>4</b>.")
          + p("Check with the graph: nodes = loop test, x&gt;y, a&lt;b, the assignment block, m=m+1, exit = 6; edges = 8; "
              "V = 8 − 6 + 2 = 4.")
          + trap("Counting the <code>if</code> as one decision gives 3. A compound condition with <code>and</code>/<code>or</code> counts "
                 "one per simple condition.")
          + note(SE_NOTES), level="i")

      + q("ISRO 2020",
          "Regression testing is primarily related to <i>(same question in UGC NET June 2014 Paper II)</i>",
          ["Functional testing", "Development testing", "Data flow testing", "Maintenance testing"], "(d) Maintenance testing",
          p("Regression testing = re-running old tests after a <b>change</b> to check that nothing that used to work is now broken. "
            "Changes happen mainly during <b>maintenance</b> (bug fixes, new features), so it is maintenance testing.")
          + note(SE_NOTES), level="b")

      + q("UGC NET CS Dec 2015 (Paper II)",
          "In software testing, how the error, fault and failure are related to each other?",
          ["Error leads to failure but fault is not related to error and failure",
           "Fault leads to failure but error is not related to fault and failure",
           "Error leads to fault and fault leads to failure", "Fault leads to error and error leads to failure"],
          "(c) Error leads to fault and fault leads to failure",
          p("<b>Error</b> = a human mistake (the programmer types <code>&lt;</code> instead of <code>&lt;=</code>) → it puts a "
            "<b>fault</b> (bug/defect) in the code → when that code runs with certain input, the program gives a wrong result: a <b>failure</b>.")
          + p("Chain: <b>error → fault → failure</b>. A fault may stay hidden (no failure) if that code path is never run.")
          + note(SE_NOTES), level="b")

      + q("ISRO 2016",
          "A company needs to develop a digital signal processing software for one of its newest inventions. The software is expected "
          "to have 20000 lines of code. The company needs to determine the effort in person-months needed to develop this software "
          "using the basic COCOMO model. The multiplicative factor for this model is given as 2.2 for the software development on "
          "embedded systems, while the exponentiation factor is given as 1.5. What is the estimated effort in person-months?",
          ["196.77", "206.56", "199.56", "210.68"], "(a) 196.77",
          p("Basic COCOMO: <b>Effort E = a × (KLOC)<sup>b</sup></b>, with KLOC in thousands of lines.")
          + p("KLOC = 20000 / 1000 = <b>20</b>. E = 2.2 × 20<sup>1.5</sup> = 2.2 × 89.443 = <b>196.77</b> person-months "
              "(checked in Python).")
          + p("20<sup>1.5</sup> = 20 × √20 = 20 × 4.472 = 89.44.")
          + trap("Do not put 20000 in the formula. COCOMO always uses <b>K</b>LOC.")
          + note(SE_NOTES), level="i")

      + q("UGC NET CS Jan 2017 (Paper III)",
          "A software company needs to develop a project that is estimated as 1000 function points and is planning to use JAVA as "
          "the programming language whose approximate lines of code per function point is accepted as 50. Considering a=1.4 as "
          "multiplicative factor, b=1.0 as exponention factor for the basic COCOMO effort equation and c=3.0 as multiplicative "
          "factor, d=0.33 as exponention factor for the basic COCOMO duration equation, approximately how long does project take to complete?",
          ["11.2 months", "12.2 months", "13.2 months", "10.2 months"], "(b) 12.2 months",
          p("Step 1 — size: 1000 FP × 50 LOC/FP = 50,000 LOC = <b>50 KLOC</b>.")
          + p("Step 2 — effort: E = 1.4 × 50<sup>1.0</sup> = <b>70 person-months</b>.")
          + p("Step 3 — duration: D = 3.0 × 70<sup>0.33</sup>. 70<sup>0.33</sup> ≈ 4.063, so D ≈ 3 × 4.063 = <b>12.19 ≈ 12.2 months</b> "
              "(checked in Python).")
          + trap("70 is the <i>effort</i> in person-months. The question asks for <i>duration</i> (calendar months), so you must "
                 "apply the second formula.")
          + note(SE_NOTES), level="a")

      + q("UGC NET CS June 2014 (Paper III)",
          "Consider a project with the following functional units: Number of user inputs = 50, Number of user outputs = 40, "
          "Number of user enquiries = 35, Number of user files = 06, Number of external interfaces = 04. Assuming all complexity "
          "adjustment factors and weighing factors as average, the function points for the project will be",
          ["135", "722", "675", "672"], "(d) 672",
          p("Step 1 — average weights: inputs 4, outputs 5, enquiries 4, files (internal logical files) 10, external interfaces 7.")
          + table(["Item", "Count × weight", "Value"],
                  ["Inputs", "50 × 4", "200"], ["Outputs", "40 × 5", "200"], ["Enquiries", "35 × 4", "140"],
                  ["Files", "6 × 10", "60"], ["Interfaces", "4 × 7", "28"], ["<b>UFP</b>", "", "<b>628</b>"])
          + p("Step 2 — there are <b>14</b> complexity adjustment factors; \"average\" means each is rated 3, so ΣF = 14 × 3 = 42.")
          + p("Step 3 — FP = 628 × (0.65 + 0.01 × 42) = 628 × 1.07 = 671.96 ≈ <b>672</b> (checked in Python).")
          + note(SE_NOTES), level="a")

      + q("UGC NET CS July 2016 (Paper III)",
          "A server crashes on the average once in 30 days, that is, the Mean Time Between Failures (MTBF) is 30 days. When it "
          "happens it takes 12 hours to reboot it, that is, Mean Time To Repair (MTTR) is 12 hours. The availability of server with "
          "these reliability data values is approximately.",
          ["96.3 %", "97.3 %", "98.3%", "99.3%"], "(c) 98.3%",
          p("Availability = time it works / total time = <b>MTBF / (MTBF + MTTR)</b>. Use the same unit for both.")
          + p("MTBF = 30 days = 720 hours. Availability = 720 / (720 + 12) = 720 / 732 = 0.9836 ≈ <b>98.3%</b> (checked in Python).")
          + trap("Convert both to the same unit first (days → hours). Using 30 and 12 directly gives a meaningless result.")
          + note(SE_NOTES), level="i")

      + q("GATE CS 2011",
          "A company needs to develop a strategy for software product development for which it has a choice of two programming "
          "languages L1 and L2. The number of lines of code (LOC) developed using L2 is estimated to be twice of the LOC developed "
          "with L1. The product will have to be maintained for five years. Various parameters for the company are given in the table below."
          + table(["Parameter", "Language L1", "Language L2"],
                  ["Man years needed for development", "LOC/10000", "LOC/10000"],
                  ["Development cost per man year", "Rs 10,00,000", "Rs 7,50,000"],
                  ["Maintenance time", "5 years", "5 years"],
                  ["Cost of maintenance per year", "Rs 1,00,000", "Rs 50,000"])
          + "Total cost of the project includes cost of development and maintenance. What is the LOC for L1 for which the cost of "
            "the project using L1 is equal to the cost of the project using L2? <i>(also asked in ISRO 2016)</i>",
          ["4000", "5000", "4333", "4667"], "(b) 5000",
          p("Let L1 need <b>x</b> LOC, so L2 needs <b>2x</b> LOC.")
          + p("Cost with L1 = (x / 10000) × 10,00,000 + 5 × 1,00,000 = <b>100x + 5,00,000</b>.")
          + p("Cost with L2 = (2x / 10000) × 7,50,000 + 5 × 50,000 = <b>150x + 2,50,000</b>.")
          + p("Set equal: 100x + 5,00,000 = 150x + 2,50,000 → 50x = 2,50,000 → <b>x = 5000</b>. "
              "Check: both cost Rs 10,00,000 (Python check of all four options).")
          + note(SE_NOTES), level="a")

      + key("Pattern: cyclomatic = E − N + 2 = P + 1 (count each simple condition); regression = after change (maintenance); "
            "error → fault → failure; COCOMO uses KLOC, effort first then duration; FP uses average weights 4-5-4-10-7 and 14 factors; "
            "availability = MTBF/(MTBF+MTTR) in the same unit.",
            "What these PYQs test")),
]
