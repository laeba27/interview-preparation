LEVEL = {
    "key": "l3",
    "tab": "L3",
    "title": "Loops",
    "heading": "Level 3 — Loops",
    "time": "5–7 days",
    "intro": "Loops are the engine of every algorithm. You need to feel 100% comfortable with <code>for</code>, <code>while</code> and <code>do-while</code> before touching any data structure. The nested loop problems here are training for matrix and pattern logic later.",
    "parts": [
        {"title": "Part A — Core Problems", "problems": [
            {
                "n": 56, "title": "Print 1 to N", "d": "e",
                "q": "<p>Read N and print the numbers 1 to N using a <code>for</code> loop.</p><p><b>Example:</b> <code>5</code> → <code>1 2 3 4 5</code></p>",
                "hint": None,
                "idea": """<p>A <code>for</code> loop has three parts: <b>start</b>, <b>keep going while</b>, and <b>step</b>.</p>
<ol>
<li>Start: <code>int i = 1</code></li>
<li>Keep going while: <code>i &lt;= n</code></li>
<li>Step: <code>i++</code> (add 1 each round)</li>
</ol>
<p>Each round, print <code>i</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= n; i++) {
            System.out.print(i + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>for (start; condition; step)</code>. Read it as: start here, keep going while this is true, do this after each round.",
                "trap": "<code>i &lt; n</code> stops at N−1. To include N, write <code>i &lt;= n</code>. This off-by-one mistake is the most common loop bug.",
            },
            {
                "n": 57, "title": "Print N to 1", "d": "e",
                "q": "<p>Read N and print N down to 1 using a <code>for</code> loop.</p><p><b>Example:</b> <code>5</code> → <code>5 4 3 2 1</code></p>",
                "hint": None,
                "idea": "<p>Same loop as problem 56, turned around: start at <code>n</code>, keep going while <code>i &gt;= 1</code>, and step <b>down</b> with <code>i--</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = n; i >= 1; i--) {
            System.out.print(i + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "If you write <code>i++</code> by mistake, <code>i</code> keeps growing and <code>i &gt;= 1</code> is always true: an infinite loop.",
            },
            {
                "n": 58, "title": "Print Even Numbers", "d": "e",
                "q": "<p>Print all even numbers from 1 to N.</p><p><b>Example:</b> <code>10</code> → <code>2 4 6 8 10</code></p>",
                "hint": None,
                "idea": """<p>Two ways:</p>
<ul>
<li>Check every number: if <code>i % 2 == 0</code>, it is even, so print it.</li>
<li>Smarter: start at 2 and jump by 2 (<code>i += 2</code>). No checking needed, and half the rounds.</li>
</ul>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 2; i <= n; i += 2) {
            System.out.print(i + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": "The step does not have to be <code>i++</code>. <code>i += 2</code>, <code>i *= 2</code> or <code>i--</code> are all fine.",
                "trap": None,
            },
            {
                "n": 59, "title": "Print Odd Numbers", "d": "e",
                "q": "<p>Print all odd numbers from 1 to N.</p><p><b>Example:</b> <code>10</code> → <code>1 3 5 7 9</code></p>",
                "hint": None,
                "idea": "<p>Start at 1 and jump by 2. Every number you land on is odd. (Or check <code>i % 2 != 0</code> for every number.)</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= n; i += 2) {
            System.out.print(i + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "To test for odd, write <code>i % 2 != 0</code>, not <code>i % 2 == 1</code>. For negative numbers, <code>-3 % 2</code> is <code>-1</code> in Java.",
            },
            {
                "n": 60, "title": "Sum of First N Numbers", "d": "e",
                "q": "<p>Find 1 + 2 + 3 + … + N with a loop. Then check the answer with the formula <code>N × (N + 1) / 2</code>.</p><p><b>Example:</b> <code>10</code> → <code>55</code></p>",
                "hint": None,
                "idea": """<p>Keep a running total, like a shop till. Start <code>sum</code> at 0, and each round add the next number to it.</p>
<p>The formula comes from pairing: 1 + 10, 2 + 9, 3 + 8 … each pair makes 11, and there are 5 pairs, so 5 × 11 = 55.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = 0;
        for (int i = 1; i <= n; i++) {
            sum += i;
        }
        long formula = (long) n * (n + 1) / 2;
        System.out.println("Loop sum = " + sum);
        System.out.println("Formula  = " + formula);
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": "The running-total pattern: <b>start at 0, add inside the loop, use after the loop</b>. You will use it hundreds of times.",
                "trap": "Declare <code>sum</code> <b>before</b> the loop. If you declare it inside, it resets to 0 every round.",
            },
            {
                "n": 61, "title": "Sum of Even Numbers", "d": "e",
                "q": "<p>Find the sum of all even numbers from 1 to N.</p><p><b>Example:</b> <code>10</code> → 2 + 4 + 6 + 8 + 10 = <code>30</code></p>",
                "hint": None,
                "idea": "<p>Combine problem 58 (jump by 2 from 2) with problem 60 (running total).</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = 0;
        for (int i = 2; i <= n; i += 2) {
            sum += i;
        }
        System.out.println("Sum of even numbers = " + sum);
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 62, "title": "Multiplication Table", "d": "e",
                "q": "<p>Print the multiplication table of N from 1 to 10.</p><p><b>Example:</b> <code>7</code> → <code>7 x 1 = 7</code> … <code>7 x 10 = 70</code></p>",
                "hint": None,
                "idea": "<p>Loop <code>i</code> from 1 to 10. Each round print <code>n x i = n*i</code>. Use <code>printf</code> so the columns line up.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= 10; i++) {
            System.out.printf("%d x %2d = %3d%n", n, i, n * i);
        }
    }
}''',
                "stdin": "7\n",
                "cx": ("O(1)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 63, "title": "Reverse Multiplication Table", "d": "e",
                "q": "<p>Print the table of N from 10 down to 1.</p>",
                "hint": None,
                "idea": "<p>Same as problem 62, but the loop counts down: start <code>i</code> at 10, keep going while <code>i &gt;= 1</code>, step <code>i--</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 10; i >= 1; i--) {
            System.out.printf("%d x %2d = %3d%n", n, i, n * i);
        }
    }
}''',
                "stdin": "7\n",
                "cx": ("O(1)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 64, "title": "Factorial", "d": "e",
                "q": "<p>Find N! = 1 × 2 × 3 × … × N using a loop. Use <code>long</code> for large values. Note: 0! = 1.</p><p><b>Example:</b> <code>5</code> → <code>120</code></p>",
                "hint": None,
                "idea": """<p>This is a running total, but for <b>multiplying</b>. So start at <b>1</b>, not 0 (anything times 0 is 0).</p>
<p>For N = 0 the loop never runs, so the answer stays 1. That matches 0! = 1 with no extra code.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long fact = 1;
        for (int i = 2; i <= n; i++) {
            fact *= i;
        }
        System.out.println(n + "! = " + fact);
    }
}''',
                "stdin": "15\n",
                "cx": ("O(n)", "O(1)"),
                "key": "Running sum starts at 0. Running product starts at 1.",
                "trap": "Factorials grow very fast. <code>int</code> overflows after 12!, and <code>long</code> overflows after 20!. For bigger N use <code>BigInteger</code>.",
            },
            {
                "n": 65, "title": "Power of a Number", "d": "e",
                "q": "<p>Find base<sup>exp</sup> using a loop. Don't use <code>Math.pow()</code>.</p><p><b>Example:</b> <code>2 10</code> → <code>1024</code></p>",
                "hint": None,
                "idea": "<p>Power is repeated multiplication: 2<sup>10</sup> = 2 × 2 × … (10 times). Start <code>result</code> at 1 and multiply by <code>base</code>, <code>exp</code> times.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int base = sc.nextInt();
        int exp = sc.nextInt();
        long result = 1;
        for (int i = 1; i <= exp; i++) {
            result *= base;
        }
        System.out.println(base + "^" + exp + " = " + result);
    }
}''',
                "stdin": "2 10\n",
                "cx": ("O(exp)", "O(1)"),
                "key": "Any number to the power 0 is 1. Starting at 1 handles that: the loop runs zero times.",
                "trap": None,
            },
            {
                "n": 66, "title": "Reverse a Number", "d": "e",
                "q": "<p>Reverse a number using <code>%</code> and <code>/</code> in a <code>while</code> loop.</p><p><b>Example:</b> <code>12345</code> → <code>54321</code></p>",
                "hint": None,
                "idea": """<p>Two tools take a number apart:</p>
<ul>
<li><code>n % 10</code> gives the <b>last digit</b> (12345 % 10 = 5).</li>
<li><code>n / 10</code> <b>removes</b> the last digit (12345 / 10 = 1234).</li>
</ul>
<p>Each round, take the last digit and stick it on the end of <code>rev</code> with <code>rev = rev * 10 + digit</code>. Stop when <code>n</code> becomes 0.</p>
<p>It loops once per digit, and a number N has about log₁₀ N digits, so the time is O(log n).</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int rev = 0;
        while (n > 0) {
            int digit = n % 10;      // last digit
            rev = rev * 10 + digit;  // push it onto rev
            n = n / 10;              // drop the last digit
        }
        System.out.println("Reversed = " + rev);
    }
}''',
                "stdin": "12345\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "<code>% 10</code> = last digit, <code>/ 10</code> = drop last digit. These two tools power every digit problem in this level.",
                "trap": "Use <code>while</code>, not <code>for</code>, when you don't know in advance how many rounds you need. Here it depends on how many digits there are.",
            },
            {
                "n": 67, "title": "Count Digits", "d": "e",
                "q": "<p>Count the digits in a number <b>without</b> converting it to a String.</p><p><b>Example:</b> <code>98765</code> → <code>5</code></p>",
                "hint": None,
                "idea": "<p>Keep chopping off the last digit with <code>n / 10</code> and count how many chops it takes to reach 0.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int count = 0;
        do {
            count++;
            n = n / 10;
        } while (n != 0);
        System.out.println("Digits = " + count);
    }
}''',
                "stdin": "98765\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "This uses <code>do-while</code> so that 0 counts as 1 digit. A plain <code>while (n &gt; 0)</code> would say 0 has 0 digits.",
                "trap": "With <code>while (n &gt; 0)</code>, a negative number gives 0 digits. <code>n != 0</code> works for negatives too.",
            },
            {
                "n": 68, "title": "Sum of Digits", "d": "e",
                "q": "<p>Add up all the digits of a number.</p><p><b>Example:</b> <code>123</code> → <code>6</code></p>",
                "hint": None,
                "idea": "<p>Same loop as reversing: take the last digit with <code>% 10</code>, add it to <code>sum</code>, drop it with <code>/ 10</code>, repeat until 0.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int sum = 0;
        while (n > 0) {
            sum += n % 10;
            n /= 10;
        }
        System.out.println("Sum of digits = " + sum);
    }
}''',
                "stdin": "123\n",
                "cx": ("O(log n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 69, "title": "Product of Digits", "d": "e",
                "q": "<p>Multiply all the digits of a number.</p><p><b>Example:</b> <code>234</code> → <code>24</code></p>",
                "hint": None,
                "idea": "<p>Exactly like the sum of digits, but multiply instead of add, so the result starts at <b>1</b>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long product = 1;
        while (n > 0) {
            product *= n % 10;
            n /= 10;
        }
        System.out.println("Product of digits = " + product);
    }
}''',
                "stdin": "234\n",
                "cx": ("O(log n)", "O(1)"),
                "key": None,
                "trap": "If the number contains a 0 digit (like 205), the product is 0. That is correct, not a bug.",
            },
            {
                "n": 70, "title": "Check Palindrome Number", "d": "e",
                "q": "<p>A palindrome reads the same backwards. Reverse the number and compare it with the original.</p><p><b>Example:</b> <code>12321</code> → palindrome, <code>12345</code> → not</p>",
                "hint": None,
                "idea": """<p>Reuse problem 66. The loop destroys <code>n</code> (it ends at 0), so <b>save a copy first</b>. Then compare the reversed number with the copy.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int original = n;          // keep a copy, the loop changes n
        int rev = 0;
        while (n > 0) {
            rev = rev * 10 + n % 10;
            n /= 10;
        }
        if (rev == original) {
            System.out.println(original + " is a palindrome");
        } else {
            System.out.println(original + " is not a palindrome");
        }
    }
}''',
                "stdin": "12321\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "If a loop changes a variable you still need later, copy it before the loop.",
                "trap": "Comparing <code>rev == n</code> after the loop is a classic bug: <code>n</code> is 0 by then.",
            },
            {
                "n": 71, "title": "Check Armstrong Number", "d": "m",
                "q": "<p>An Armstrong number equals the sum of its digits, each raised to the power of the number of digits. 153 = 1³ + 5³ + 3³.</p><p><b>Example:</b> <code>153</code> → Armstrong, <code>9474</code> → Armstrong (4 digits, 9⁴+4⁴+7⁴+4⁴), <code>123</code> → not</p>",
                "hint": "Count digits first, then raise each digit to that power.",
                "idea": """<p>Two passes over the digits:</p>
<ol>
<li><b>Pass 1:</b> count the digits (problem 67). Call it <code>k</code>.</li>
<li><b>Pass 2:</b> for each digit, work out digit<sup>k</sup> with a small inner loop (problem 65) and add it to <code>sum</code>.</li>
</ol>
<p>At the end, compare <code>sum</code> with the original number.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        int k = 0;                          // pass 1: count digits
        for (int t = n; t > 0; t /= 10) k++;

        int sum = 0;                        // pass 2: add digit^k
        for (int t = n; t > 0; t /= 10) {
            int digit = t % 10;
            int power = 1;
            for (int i = 0; i < k; i++) power *= digit;
            sum += power;
        }

        if (sum == n) System.out.println(n + " is an Armstrong number");
        else System.out.println(n + " is not an Armstrong number (sum = " + sum + ")");
    }
}''',
                "stdin": "9474\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "Using a temp variable <code>t</code> in the loop keeps the original <code>n</code> safe, so no extra copy is needed.",
                "trap": "The power is the <b>number of digits</b>, not always 3. 153 uses cubes only because it has 3 digits.",
            },
            {
                "n": 72, "title": "Check Prime Number", "d": "m",
                "q": "<p>A prime number has exactly two divisors: 1 and itself. Check if N is prime by trying divisors from 2 up to √N.</p><p><b>Example:</b> <code>29</code> → prime, <code>91</code> → not prime (7 × 13)</p>",
                "hint": None,
                "idea": """<p>Try dividing N by 2, 3, 4… If any of them divides evenly (<code>n % i == 0</code>), N is not prime. Stop early as soon as you find one.</p>
<p><b>Why stop at √N?</b> Divisors come in pairs: 36 = 4 × 9 = 6 × 6. In every pair, one number is ≤ √N. So if there is no divisor up to √N, there is none at all.</p>
<p>Write the condition as <code>i * i &lt;= n</code> to avoid square roots.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        boolean isPrime = n >= 2;          // 0 and 1 are not prime
        for (int i = 2; (long) i * i <= n; i++) {
            if (n % i == 0) {
                isPrime = false;
                break;                     // found a divisor, stop
            }
        }
        System.out.println(n + (isPrime ? " is prime" : " is not prime"));
    }
}''',
                "stdin": "91\n",
                "cx": ("O(√n)", "O(1)"),
                "key": "Checking up to √N instead of N makes a huge difference: for N = 1,000,000 that is 1,000 checks instead of a million.",
                "trap": "1 is <b>not</b> prime, and neither are 0 or negative numbers. Handle them before the loop.",
            },
            {
                "n": 73, "title": "Print Primes 1 to N", "d": "m",
                "q": "<p>Print all prime numbers from 1 to N, using the prime check inside a loop.</p><p><b>Example:</b> <code>30</code> → <code>2 3 5 7 11 13 17 19 23 29</code></p>",
                "hint": None,
                "idea": """<p>Put problem 72 inside an outer loop: for each number from 2 to N, run the prime check, and print it if it passes.</p>
<p>This is a <b>nested loop</b>: the outer loop picks the number, the inner loop tests it. Reset <code>isPrime</code> to <code>true</code> for every new number.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int num = 2; num <= n; num++) {
            boolean isPrime = true;               // reset for each number
            for (int i = 2; i * i <= num; i++) {
                if (num % i == 0) {
                    isPrime = false;
                    break;
                }
            }
            if (isPrime) System.out.print(num + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "30\n",
                "cx": ("O(n√n)", "O(1)"),
                "key": "Once you learn methods (Level 5), you'll write <code>isPrime(n)</code> once and call it here. For very large N, the Sieve of Eratosthenes is faster.",
                "trap": "<code>break</code> only leaves the <b>inner</b> loop. The outer loop carries on with the next number, which is what we want.",
            },
            {
                "n": 74, "title": "Fibonacci Series", "d": "e",
                "q": "<p>Print the first N Fibonacci numbers: 0, 1, 1, 2, 3, 5, 8, 13… Each number is the sum of the two before it.</p><p><b>Example:</b> <code>10</code> → <code>0 1 1 2 3 5 8 13 21 34</code></p>",
                "hint": None,
                "idea": """<p>You only need to remember the <b>last two</b> numbers, like walking with two feet.</p>
<ol>
<li>Start with <code>a = 0</code>, <code>b = 1</code>.</li>
<li>Print <code>a</code>.</li>
<li>Step forward: the next number is <code>a + b</code>. Move <code>a</code> to <code>b</code>, and <code>b</code> to the new number.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long a = 0, b = 1;
        for (int i = 1; i <= n; i++) {
            System.out.print(a + " ");
            long next = a + b;
            a = b;
            b = next;
        }
        System.out.println();
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Keep only the last two values and slide forward\" is the same trick dynamic programming uses later.",
                "trap": "Order matters when sliding: save <code>a + b</code> in <code>next</code> before you overwrite <code>a</code>.",
            },
            {
                "n": 75, "title": "GCD and LCM", "d": "m",
                "q": "<p>Find the GCD (greatest common divisor) with the Euclidean algorithm. Then LCM = a × b / GCD.</p><p><b>Example:</b> <code>12 18</code> → GCD 6, LCM 36</p>",
                "hint": None,
                "idea": """<p>The <b>Euclidean algorithm</b> rests on one fact: the GCD of a and b is the same as the GCD of b and <code>a % b</code>. The numbers shrink fast, and when the remainder hits 0, the other number is the GCD.</p>
<p>12, 18 → 18, 12 → 12, 6 → 6, 0 → GCD = 6.</p>
<p>Then LCM = 12 × 18 / 6 = 36. The numbers shrink at least by half every two steps, so the time is O(log(min(a, b))).</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();

        int x = a, y = b;
        while (y != 0) {
            int r = x % y;
            x = y;
            y = r;
        }
        int gcd = x;
        long lcm = (long) a / gcd * b;    // divide first to avoid overflow

        System.out.println("GCD = " + gcd);
        System.out.println("LCM = " + lcm);
    }
}''',
                "stdin": "12 18\n",
                "cx": ("O(log(min(a, b)))", "O(1)"),
                "key": "<code>gcd(a, b) = gcd(b, a % b)</code>, stop when b is 0. Memorise this; it shows up everywhere.",
                "trap": "<code>a * b</code> can overflow before you divide. Divide first: <code>a / gcd * b</code>.",
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 76, "title": "Sum of Odd Numbers", "d": "e",
                "q": "<p>Add up all odd numbers from 1 to N.</p><p><b>Example:</b> <code>10</code> → 1 + 3 + 5 + 7 + 9 = <code>25</code></p>",
                "hint": None,
                "idea": "<p>Start at 1, jump by 2, and keep a running total. Fun fact: the sum of the first k odd numbers is always k² (here 5² = 25).</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = 0;
        for (int i = 1; i <= n; i += 2) {
            sum += i;
        }
        System.out.println("Sum of odd numbers = " + sum);
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 77, "title": "Perfect Number", "d": "m",
                "q": "<p>A perfect number equals the sum of its proper divisors (all divisors except itself). 6 = 1 + 2 + 3. Check if N is perfect.</p><p><b>Example:</b> <code>28</code> → perfect (1 + 2 + 4 + 7 + 14)</p>",
                "hint": None,
                "idea": """<p>Loop <code>i</code> from 1 to N/2 (no proper divisor is bigger than half of N). If <code>i</code> divides N, add it to the sum. Compare the sum with N at the end.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int sum = 0;
        for (int i = 1; i <= n / 2; i++) {
            if (n % i == 0) sum += i;
        }
        if (sum == n && n > 0) System.out.println(n + " is a perfect number");
        else System.out.println(n + " is not a perfect number (divisor sum = " + sum + ")");
    }
}''',
                "stdin": "28\n",
                "cx": ("O(n)", "O(1)"),
                "key": "Faster version: loop only to √N and add both <code>i</code> and <code>n / i</code> for each divisor pair.",
                "trap": "Don't include N itself in the sum, or every number's sum would be bigger than N.",
            },
            {
                "n": 78, "title": "Harshad Number", "d": "e",
                "q": "<p>A Harshad number is divisible by the sum of its digits. 18: 1 + 8 = 9, and 18 % 9 = 0, so 18 is Harshad.</p><p><b>Example:</b> <code>18</code> → Harshad, <code>19</code> → not</p>",
                "hint": None,
                "idea": "<p>Find the digit sum (problem 68) using a copy of N, then check <code>n % sum == 0</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int sum = 0;
        for (int t = n; t > 0; t /= 10) {
            sum += t % 10;
        }
        if (n % sum == 0) System.out.println(n + " is a Harshad number (digit sum " + sum + ")");
        else System.out.println(n + " is not a Harshad number (digit sum " + sum + ")");
    }
}''',
                "stdin": "18\n",
                "cx": ("O(log n)", "O(1)"),
                "key": None,
                "trap": "For N = 0 the digit sum is 0, and <code>n % 0</code> crashes with <code>ArithmeticException</code>. Only test positive numbers.",
            },
            {
                "n": 79, "title": "Digital Root", "d": "m",
                "q": "<p>Keep adding the digits until only one digit is left.</p><p><b>Example:</b> <code>493</code> → 4+9+3 = 16 → 1+6 = <code>7</code></p>",
                "hint": None,
                "idea": """<p>Two loops, one inside the other:</p>
<ul>
<li>The <b>outer</b> loop repeats while the number still has 2 or more digits (<code>n &gt; 9</code>).</li>
<li>The <b>inner</b> loop replaces <code>n</code> with its digit sum.</li>
</ul>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        System.out.print(n);
        while (n > 9) {
            int sum = 0;
            while (n > 0) {
                sum += n % 10;
                n /= 10;
            }
            n = sum;
            System.out.print(" -> " + n);
        }
        System.out.println();
        System.out.println("Digital root = " + n);
    }
}''',
                "stdin": "493\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "Shortcut from maths: for N &gt; 0, the digital root is <code>1 + (n - 1) % 9</code>.",
                "trap": None,
            },
            {
                "n": 80, "title": "Count Even Digits in a Number", "d": "e",
                "q": "<p>Count how many digits of a number are even.</p><p><b>Example:</b> <code>12345</code> → <code>2</code> (the digits 2 and 4)</p>",
                "hint": None,
                "idea": "<p>Walk through the digits with <code>% 10</code> and <code>/ 10</code>. For each digit, if <code>digit % 2 == 0</code>, add 1 to the count.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int count = 0;
        while (n > 0) {
            int digit = n % 10;
            if (digit % 2 == 0) count++;
            n /= 10;
        }
        System.out.println("Even digits = " + count);
    }
}''',
                "stdin": "12345\n",
                "cx": ("O(log n)", "O(1)"),
                "key": "Counting pattern: start at 0, add 1 each time the condition is true.",
                "trap": "0 is an even digit, so 1020 has 3 even digits.",
            },
            {
                "n": 81, "title": "Sum of Squares", "d": "e",
                "q": "<p>Find 1² + 2² + 3² + … + N².</p><p><b>Example:</b> <code>5</code> → 1 + 4 + 9 + 16 + 25 = <code>55</code></p>",
                "hint": None,
                "idea": "<p>Running total again, but add <code>i * i</code> each round. Check: the formula is <code>N(N+1)(2N+1)/6</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = 0;
        for (int i = 1; i <= n; i++) {
            sum += (long) i * i;
        }
        System.out.println("Sum of squares = " + sum);
        System.out.println("Formula        = " + (long) n * (n + 1) * (2 * n + 1) / 6);
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 82, "title": "Sum of Cubes", "d": "e",
                "q": "<p>Find 1³ + 2³ + … + N³ and check that it equals (N(N+1)/2)².</p><p><b>Example:</b> <code>4</code> → 1 + 8 + 27 + 64 = <code>100</code> = 10²</p>",
                "hint": None,
                "idea": "<p>Add <code>i * i * i</code> each round. Then compute <code>N(N+1)/2</code> (problem 60) and square it. The two answers should match: a surprising fact, the sum of cubes is the square of the sum.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = 0;
        for (long i = 1; i <= n; i++) {
            sum += i * i * i;
        }
        long half = (long) n * (n + 1) / 2;
        System.out.println("Sum of cubes = " + sum);
        System.out.println("(N(N+1)/2)^2 = " + half * half);
        System.out.println(sum == half * half ? "They match!" : "They don't match");
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "<code>i * i * i</code> with an <code>int i</code> overflows past about 1290. Making <code>i</code> a <code>long</code> avoids that.",
            },
            {
                "n": 83, "title": "Nth Fibonacci", "d": "e",
                "q": "<p>Instead of printing the series, print only the Nth Fibonacci number (counting F(0) = 0, F(1) = 1).</p><p><b>Example:</b> <code>10</code> → <code>55</code></p>",
                "hint": None,
                "idea": "<p>Same sliding pair as problem 74, but don't print inside the loop. After N steps, <code>a</code> holds F(N).</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long a = 0, b = 1;
        for (int i = 0; i < n; i++) {
            long next = a + b;
            a = b;
            b = next;
        }
        System.out.println("F(" + n + ") = " + a);
    }
}''',
                "stdin": "10\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "Be clear whether the series starts at F(0) = 0 or F(1) = 1. Interviewers often mean F(0) = 0; say which one you use.",
            },
            {
                "n": 84, "title": "do-while: Input Validation", "d": "m",
                "q": "<p>Keep asking for a number until the user gives a positive one. Use <code>do-while</code>.</p><p><b>Example:</b> input <code>-5</code>, <code>0</code>, <code>42</code> → rejects the first two, accepts 42</p>",
                "hint": None,
                "idea": """<p>A <code>do-while</code> loop runs its body <b>first</b> and checks the condition <b>after</b>. So it always runs at least once.</p>
<p>That fits input checking perfectly: you must read at least one number before you can tell if it's valid. Read, then repeat <b>while</b> the number is not positive.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n;
        do {
            n = sc.nextInt();
            if (n <= 0) {
                System.out.println(n + " is not positive, try again");
            }
        } while (n <= 0);
        System.out.println("Accepted: " + n);
    }
}''',
                "stdin": "-5\n0\n42\n",
                "cx": ("O(k)", "O(1)"),
                "key": "<code>while</code> checks first (may run 0 times). <code>do-while</code> checks last (runs at least once). Note the <code>;</code> after <code>while (...)</code>.",
                "trap": "Declare <code>n</code> <b>before</b> the <code>do</code>. A variable declared inside the braces can't be seen in the <code>while</code> condition.",
            },
            {
                "n": 85, "title": "While: Print Multiples", "d": "e",
                "q": "<p>Print the multiples of 7 that are less than 100, using a <code>while</code> loop.</p><p><b>Output:</b> <code>7 14 21 … 98</code></p>",
                "hint": None,
                "idea": "<p>Start at 7 and keep adding 7 while the number is below 100. A <code>while</code> loop needs the same three parts as a <code>for</code> loop, just in different places: start before, condition at the top, step at the bottom of the body.</p>",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int m = 7;              // start
        while (m < 100) {       // condition
            System.out.print(m + " ");
            m += 7;             // step
        }
        System.out.println();
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "Forgetting the step (<code>m += 7</code>) in a <code>while</code> loop makes it run forever.",
            },
            {
                "n": 86, "title": "Count Primes in Range", "d": "m",
                "q": "<p>Count how many primes are between A and B (both included).</p><p><b>Example:</b> <code>10 50</code> → <code>11</code> (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)</p>",
                "hint": None,
                "idea": "<p>Same as problem 73, but loop from A to B and <b>count</b> instead of print. Remember that numbers below 2 are not prime, in case A is 0 or 1.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int count = 0;
        for (int num = Math.max(a, 2); num <= b; num++) {
            boolean isPrime = true;
            for (int i = 2; i * i <= num; i++) {
                if (num % i == 0) {
                    isPrime = false;
                    break;
                }
            }
            if (isPrime) count++;
        }
        System.out.println("Primes between " + a + " and " + b + ": " + count);
    }
}''',
                "stdin": "10 50\n",
                "cx": ("O((b − a)·√b)", "O(1)"),
                "key": None,
                "trap": "Starting the loop at <code>Math.max(a, 2)</code> skips 0 and 1, so they are never counted as prime.",
            },
            {
                "n": 87, "title": "Break and Continue Demo", "d": "e",
                "q": "<p>Print 1 to 20 but skip multiples of 3 (using <code>continue</code>). Then print 1 to 20 but stop at 17 (using <code>break</code>).</p>",
                "hint": None,
                "idea": """<ul>
<li><code>continue</code> = "skip the rest of <b>this</b> round, go to the next one". Like skipping a song in a playlist.</li>
<li><code>break</code> = "leave the loop completely". Like stopping the playlist.</li>
</ul>
<p>The book asks for two programs; here both parts are in one program, one loop each.</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        System.out.print("continue: ");
        for (int i = 1; i <= 20; i++) {
            if (i % 3 == 0) continue;   // skip 3, 6, 9...
            System.out.print(i + " ");
        }
        System.out.println();

        System.out.print("break:    ");
        for (int i = 1; i <= 20; i++) {
            System.out.print(i + " ");
            if (i == 17) break;         // stop the loop after 17
        }
        System.out.println();
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>continue</code> skips one round. <code>break</code> ends the whole loop.",
                "trap": "\"Stop at 17\" can mean print 17 or not. Here 17 is printed, then the loop breaks. Put the <code>if</code> before the print to stop before 17.",
            },
            {
                "n": 88, "title": "Sum Until Zero", "d": "m",
                "q": "<p>Keep reading integers until the user enters 0. Print the sum of all the numbers entered.</p><p><b>Example:</b> <code>5 10 -3 8 0</code> → <code>20</code></p>",
                "hint": None,
                "idea": """<p>You don't know how many numbers will come, so use a loop that stops on a special value (here 0). This value is called a <b>sentinel</b>.</p>
<p>Read a number; if it's 0, stop; otherwise add it and read the next one.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int sum = 0;
        int count = 0;
        int x = sc.nextInt();
        while (x != 0) {
            sum += x;
            count++;
            x = sc.nextInt();
        }
        System.out.println("Numbers read: " + count);
        System.out.println("Sum = " + sum);
    }
}''',
                "stdin": "5 10 -3 8 0\n",
                "cx": ("O(k)", "O(1)"),
                "key": "Sentinel loop shape: read once before the loop, then read again at the <b>end</b> of the loop body.",
                "trap": None,
            },
            {
                "n": 89, "title": "Reverse Digits and Check", "d": "e",
                "q": "<p>Reverse a number, print the reverse, and say whether it equals the original (a palindrome).</p><p><b>Example:</b> <code>4554</code> → reverse 4554, palindrome</p>",
                "hint": None,
                "idea": "<p>Problems 66 and 70 together: keep a copy, build the reverse with <code>% 10</code> and <code>/ 10</code>, print it, then compare with the copy.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int rev = 0;
        for (int t = n; t > 0; t /= 10) {
            rev = rev * 10 + t % 10;
        }
        System.out.println("Original: " + n);
        System.out.println("Reverse:  " + rev);
        System.out.println(rev == n ? "It is a palindrome" : "It is not a palindrome");
    }
}''',
                "stdin": "4554\n",
                "cx": ("O(log n)", "O(1)"),
                "key": None,
                "trap": "Trailing zeros disappear when reversed: 120 → 21. So no number ending in 0 (except 0) is a palindrome.",
            },
            {
                "n": 90, "title": "Print All Factors", "d": "e",
                "q": "<p>Print all factors (divisors) of N.</p><p><b>Example:</b> <code>12</code> → <code>1 2 3 4 6 12</code></p>",
                "hint": None,
                "idea": "<p>Try every <code>i</code> from 1 to N. If <code>n % i == 0</code>, <code>i</code> divides N evenly, so print it.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        for (int i = 1; i <= n; i++) {
            if (n % i == 0) System.out.print(i + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "12\n",
                "cx": ("O(n)", "O(1)"),
                "key": "Faster idea: factors come in pairs (<code>i</code> and <code>n / i</code>), so you only need to loop to √N. The order of printing changes, though.",
                "trap": None,
            },
        ]},
    ],
    "concepts": [
        "<code>for</code> loop: <code>for (start; condition; step)</code>",
        "<code>while</code> loop: checks the condition first, may run 0 times",
        "<code>do-while</code> loop: runs at least once, checks at the end",
        "<code>break</code> to leave a loop early",
        "<code>continue</code> to skip the current round",
        "Nested loops: a loop inside a loop",
        "Loop variable scope: a variable declared in the loop exists only inside it",
    ],
    "tip": None,
}
