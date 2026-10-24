LEVEL = {
    "key": "l5",
    "tab": "L5",
    "title": "Methods (Functions)",
    "heading": "Level 5 — Methods (Functions)",
    "time": "3–4 days",
    "intro": "Methods are how you stop writing spaghetti code. In DSA, every solution is a function with a clear input and output. From this level on, write <b>every</b> solution as a method, never in <code>main()</code> alone.",
    "parts": [
        {"title": "Part A — Core Methods", "problems": [
            {
                "n": 111, "title": "add(int a, int b)", "d": "e",
                "q": "<p>Write a method that takes two ints and returns their sum. Call it from <code>main()</code>.</p><p><b>Example:</b> <code>add(3, 4)</code> → <code>7</code></p>",
                "hint": None,
                "idea": """<p>A method is like a small machine: you put values <b>in</b> (parameters), it gives one value <b>back</b> (the return value).</p>
<ol>
<li>The first line says what goes in and what comes out: <code>static int add(int a, int b)</code> — two ints in, one int out.</li>
<li><code>return a + b;</code> sends the answer back to whoever called it.</li>
<li>In <code>main</code>, call it and use the result: <code>int s = add(3, 4);</code></li>
</ol>
<p>This answer also shows <b>overloading</b>: more methods with the same name but different parameters. Java picks the right one by looking at the arguments.</p>""",
                "code": r'''
public class Main {
    static int add(int a, int b) {
        return a + b;
    }

    static int add(int a, int b, int c) {      // overload: three ints
        return a + b + c;
    }

    static double add(double a, double b) {    // overload: two doubles
        return a + b;
    }

    public static void main(String[] args) {
        int sum = add(3, 4);
        System.out.println("add(3, 4) = " + sum);
        System.out.println("add(1, 2, 3) = " + add(1, 2, 3));
        System.out.println("add(2.5, 0.25) = " + add(2.5, 0.25));
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "Method shape: <code>static returnType name(type param, ...) { ... return value; }</code>. <code>static</code> lets <code>main</code> call it without creating an object.",
                "trap": "Overloads must differ in their <b>parameters</b>. Two methods that differ only in return type (<code>int add(int, int)</code> and <code>long add(int, int)</code>) will not compile.",
            },
            {
                "n": 112, "title": "findMax(int a, int b)", "d": "e",
                "q": "<p>Write <code>findMax(a, b)</code> that returns the larger of two numbers.</p>",
                "hint": None,
                "idea": "<p>Compare the two. If <code>a</code> is bigger, return <code>a</code>; otherwise return <code>b</code>. When they are equal, either is correct. A method can have more than one <code>return</code> — the first one reached ends the method.</p>",
                "code": r'''
public class Main {
    static int findMax(int a, int b) {
        if (a > b) {
            return a;
        }
        return b;
    }

    public static void main(String[] args) {
        System.out.println("findMax(7, 3) = " + findMax(7, 3));
        System.out.println("findMax(-2, 5) = " + findMax(-2, 5));
        System.out.println("findMax(4, 4) = " + findMax(4, 4));
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "Short version with the ternary operator: <code>return a &gt; b ? a : b;</code>",
                "trap": None,
            },
            {
                "n": 113, "title": "factorial(int n)", "d": "e",
                "q": "<p>Write <code>factorial(n)</code> that returns <code>n!</code> as a <code>long</code>. Remember <code>0! = 1</code>.</p><p><b>Example:</b> <code>factorial(5)</code> → <code>120</code></p>",
                "hint": None,
                "idea": """<p><code>n! = 1 × 2 × 3 × … × n</code>. Start a <b>product</b> at 1 and multiply it by every number from 2 to n.</p>
<p>For n = 0 the loop doesn't run at all, so the method returns 1 — exactly what <code>0!</code> should be. No special case needed.</p>""",
                "code": r'''
public class Main {
    static long factorial(int n) {
        long result = 1;              // start at 1, not 0, for a product
        for (int i = 2; i <= n; i++) {
            result *= i;
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println("0! = " + factorial(0));
        System.out.println("5! = " + factorial(5));
        System.out.println("20! = " + factorial(20));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Sums start at 0. Products start at 1.",
                "trap": "<code>20!</code> is the biggest factorial that fits in a <code>long</code>. <code>21!</code> overflows silently; use <code>BigInteger</code> for bigger values.",
            },
            {
                "n": 114, "title": "isPrime(int n)", "d": "m",
                "q": "<p>Write <code>isPrime(n)</code> that returns <code>true</code> if n is prime.</p><p><b>Example:</b> <code>isPrime(29)</code> → <code>true</code>, <code>isPrime(21)</code> → <code>false</code></p>",
                "hint": None,
                "idea": """<p>A prime has exactly two divisors: 1 and itself. So try dividing by 2, 3, 4… and if anything divides evenly, it's not prime.</p>
<ol>
<li>Numbers below 2 are not prime.</li>
<li>Only test divisors up to <code>√n</code>. Divisors come in pairs (for 36: 2×18, 3×12, 4×9, 6×6), and one of each pair is always ≤ √n.</li>
<li>Write the loop condition as <code>i * i &lt;= n</code> — same meaning as <code>i &lt;= √n</code>, but no decimals.</li>
<li>If nothing divided, return <code>true</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isPrime(int n) {
        if (n < 2) {
            return false;
        }
        for (int i = 2; (long) i * i <= n; i++) {
            if (n % i == 0) {
                return false;        // found a divisor: stop right away
            }
        }
        return true;
    }

    public static void main(String[] args) {
        int[] tests = {1, 2, 17, 21, 29, 97, 100};
        for (int t : tests) {
            System.out.println(t + " -> " + isPrime(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(√n)", "O(1)"),
                "key": "Returning <code>boolean</code> lets you write <code>if (isPrime(x))</code> elsewhere, which reads like English.",
                "trap": "Don't return <code>true</code> inside the loop's <code>else</code>. One divisor that fails doesn't prove the number is prime; you only know after the loop finishes.",
            },
            {
                "n": 115, "title": "reverseNumber(int n)", "d": "e",
                "q": "<p>Write <code>reverseNumber(n)</code> that returns the number with its digits reversed.</p><p><b>Example:</b> <code>reverseNumber(12345)</code> → <code>54321</code></p>",
                "hint": None,
                "idea": """<p>Peel digits off the <b>end</b> of n and stick them onto the end of a new number.</p>
<ol>
<li><code>n % 10</code> gives the last digit.</li>
<li><code>rev = rev * 10 + digit</code> shifts rev one place left and adds the digit.</li>
<li><code>n = n / 10</code> removes the last digit from n.</li>
<li>Repeat while <code>n &gt; 0</code>.</li>
</ol>
<p>For 123: rev = 3, then 32, then 321.</p>""",
                "code": r'''
public class Main {
    static int reverseNumber(int n) {
        int rev = 0;
        while (n > 0) {
            int digit = n % 10;
            rev = rev * 10 + digit;
            n = n / 10;
        }
        return rev;
    }

    public static void main(String[] args) {
        System.out.println(reverseNumber(12345));
        System.out.println(reverseNumber(1200));   // trailing zeros disappear
        System.out.println(reverseNumber(7));
    }
}''',
                "stdin": "",
                "cx": ("O(d)", "O(1)"),
                "key": "<code>% 10</code> = last digit, <code>/ 10</code> = drop last digit. This pair appears in every digit problem.",
                "trap": "Reversing 1200 gives 21, because numbers can't start with zeros. If you need \"0021\", work with a String instead.",
            },
            {
                "n": 116, "title": "isPalindrome(int n)", "d": "e",
                "q": "<p>Write <code>isPalindrome(n)</code> that returns <code>true</code> if n reads the same backwards. Reuse <code>reverseNumber()</code>.</p><p><b>Example:</b> <code>121</code> → true, <code>123</code> → false</p>",
                "hint": None,
                "idea": "<p>A palindrome is equal to its own reverse. You already have a method that reverses a number, so this one is a single line: compare <code>n</code> with <code>reverseNumber(n)</code>. That's the whole point of methods: solve a problem once, reuse it everywhere.</p>",
                "code": r'''
public class Main {
    static int reverseNumber(int n) {
        int rev = 0;
        while (n > 0) {
            rev = rev * 10 + n % 10;
            n /= 10;
        }
        return rev;
    }

    static boolean isPalindrome(int n) {
        return n == reverseNumber(n);       // reuse, don't rewrite
    }

    public static void main(String[] args) {
        int[] tests = {121, 123, 1221, 7, 10};
        for (int t : tests) {
            System.out.println(t + " -> " + isPalindrome(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(d)", "O(1)"),
                "key": "<code>return a == b;</code> is cleaner than <code>if (a == b) return true; else return false;</code>",
                "trap": "Negative numbers: <code>reverseNumber(-121)</code> returns 0 here (the loop never runs), so <code>-121</code> is reported as not a palindrome, which is the usual rule anyway.",
            },
            {
                "n": 117, "title": "power(int base, int exp)", "d": "e",
                "q": "<p>Write <code>power(base, exp)</code> that returns <code>base<sup>exp</sup></code> using a loop. No <code>Math.pow()</code>.</p><p><b>Example:</b> <code>power(2, 10)</code> → <code>1024</code></p>",
                "hint": None,
                "idea": "<p><code>base<sup>exp</sup></code> means multiplying <code>base</code> by itself <code>exp</code> times. Start at 1 and multiply <code>exp</code> times. Return a <code>long</code>, since powers grow very fast. Any number to the power 0 is 1, and the loop handles that by not running.</p>",
                "code": r'''
public class Main {
    static long power(int base, int exp) {
        long result = 1;
        for (int i = 1; i <= exp; i++) {
            result *= base;
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println("2^10 = " + power(2, 10));
        System.out.println("3^4 = " + power(3, 4));
        System.out.println("5^0 = " + power(5, 0));
        System.out.println("-2^3 = " + power(-2, 3));
    }
}''',
                "stdin": "",
                "cx": ("O(exp)", "O(1)"),
                "key": "There's a faster way called <b>fast exponentiation</b> that squares the base and halves exp each step: O(log exp). You'll meet it in DSA.",
                "trap": None,
            },
            {
                "n": 118, "title": "circleArea(double r)", "d": "e",
                "q": "<p>Write <code>circleArea(r)</code> that returns the area of a circle with radius r.</p>",
                "hint": None,
                "idea": "<p>Area = <code>π × r²</code>. The parameter and return type are both <code>double</code>, because radius and area can have decimals. The method <b>returns</b> the value; it doesn't print it, so the caller decides how to show it.</p>",
                "code": r'''
public class Main {
    static double circleArea(double r) {
        return Math.PI * r * r;
    }

    public static void main(String[] args) {
        System.out.printf("r = 1   -> %.2f%n", circleArea(1));
        System.out.printf("r = 7   -> %.2f%n", circleArea(7));
        System.out.printf("r = 2.5 -> %.2f%n", circleArea(2.5));
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "Prefer methods that <b>return</b> a value over methods that print it. A returned value can be printed, saved, compared or used in more maths.",
                "trap": None,
            },
            {
                "n": 119, "title": "average(int[] arr)", "d": "e",
                "q": "<p>Write <code>average(arr)</code> that returns the average of the array's elements as a <code>double</code>.</p><p><b>Example:</b> <code>{4, 8, 15, 16, 23, 42}</code> → <code>18.0</code></p>",
                "hint": None,
                "idea": """<p>Average = sum ÷ count.</p>
<ol>
<li>Add every element into <code>sum</code> with a for-each loop.</li>
<li>Divide by <code>arr.length</code>, casting to <code>double</code> so the decimals are kept.</li>
<li>An empty array has no average; return 0 so you never divide by zero.</li>
</ol>""",
                "code": r'''
public class Main {
    static double average(int[] arr) {
        if (arr.length == 0) {
            return 0;
        }
        long sum = 0;
        for (int x : arr) {
            sum += x;
        }
        return (double) sum / arr.length;
    }

    public static void main(String[] args) {
        System.out.println(average(new int[]{4, 8, 15, 16, 23, 42}));
        System.out.println(average(new int[]{1, 2}));
        System.out.println(average(new int[]{}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Arrays are passed to methods by reference: the method sees the same array, not a copy. Here we only read it, so that doesn't matter yet.",
                "trap": "<code>sum / arr.length</code> without the cast is int division: <code>{1, 2}</code> would give 1.0 instead of 1.5.",
            },
            {
                "n": 120, "title": "printTable(int n)", "d": "e",
                "q": "<p>Write <code>printTable(n)</code> that prints the multiplication table of n from 1 to 10. It returns nothing (<code>void</code>).</p>",
                "hint": None,
                "idea": "<p>Not every method gives a value back. A <code>void</code> method just <b>does</b> something, here printing 10 lines. It has no <code>return value;</code> line and you can't store its result in a variable.</p>",
                "code": r'''
public class Main {
    static void printTable(int n) {
        for (int i = 1; i <= 10; i++) {
            System.out.println(n + " x " + i + " = " + (n * i));
        }
    }

    public static void main(String[] args) {
        printTable(7);
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "<code>void</code> = does a job, returns nothing. You can still use a bare <code>return;</code> to leave a void method early.",
                "trap": "<code>int x = printTable(7);</code> won't compile: there is no value to store.",
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 121, "title": "isEven(int n) and isOdd(int n)", "d": "e",
                "q": "<p>Write <code>isEven(n)</code>. Then write <code>isOdd(n)</code> by <b>using</b> <code>isEven()</code>.</p>",
                "hint": None,
                "idea": "<p>Even means the remainder after dividing by 2 is 0. Odd is simply \"not even\", so <code>isOdd</code> just flips the answer of <code>isEven</code> with <code>!</code>. The rule lives in one place; if it ever had a bug, you'd fix it once.</p>",
                "code": r'''
public class Main {
    static boolean isEven(int n) {
        return n % 2 == 0;
    }

    static boolean isOdd(int n) {
        return !isEven(n);        // reuse instead of repeating the rule
    }

    public static void main(String[] args) {
        int[] tests = {4, 7, 0, -3, -8};
        for (int t : tests) {
            System.out.println(t + ": even=" + isEven(t) + ", odd=" + isOdd(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "Build methods on top of other methods. Small methods that call each other are easier to test and change.",
                "trap": "<code>n % 2 == 1</code> is a wrong odd check: for <code>-3</code>, <code>-3 % 2</code> is <code>-1</code>, not 1. Using <code>!isEven(n)</code> avoids this bug.",
            },
            {
                "n": 122, "title": "minOfThree(int a, int b, int c)", "d": "e",
                "q": "<p>Write <code>minOfThree(a, b, c)</code> that returns the smallest of three numbers. No <code>Math.min()</code>.</p>",
                "hint": None,
                "idea": "<p>Keep a \"smallest so far\". Start with <code>a</code>. If <code>b</code> is smaller, it becomes the smallest. Then the same check for <code>c</code>. Two comparisons, and it extends easily to more numbers.</p>",
                "code": r'''
public class Main {
    static int minOfThree(int a, int b, int c) {
        int min = a;
        if (b < min) min = b;
        if (c < min) min = c;
        return min;
    }

    public static void main(String[] args) {
        System.out.println(minOfThree(5, 2, 9));
        System.out.println(minOfThree(-1, 0, -7));
        System.out.println(minOfThree(3, 3, 3));
    }
}''',
                "stdin": "",
                "cx": ("O(1)", "O(1)"),
                "key": "The \"best so far\" variable is the same idea you'll use to find the minimum of a whole array in Level 6.",
                "trap": None,
            },
            {
                "n": 123, "title": "sumDigits(int n)", "d": "e",
                "q": "<p>Write <code>sumDigits(n)</code> that returns the sum of the digits of n.</p><p><b>Example:</b> <code>sumDigits(4096)</code> → <code>19</code></p>",
                "hint": None,
                "idea": "<p>Same digit-peeling loop as <code>reverseNumber</code>: take the last digit with <code>% 10</code>, add it to a running sum, drop it with <code>/ 10</code>. Use <code>Math.abs</code> first so negative numbers work too.</p>",
                "code": r'''
public class Main {
    static int sumDigits(int n) {
        n = Math.abs(n);
        int sum = 0;
        while (n > 0) {
            sum += n % 10;
            n /= 10;
        }
        return sum;
    }

    public static void main(String[] args) {
        System.out.println(sumDigits(4096));
        System.out.println(sumDigits(-123));
        System.out.println(sumDigits(0));
    }
}''',
                "stdin": "",
                "cx": ("O(d)", "O(1)"),
                "key": "Changing a parameter (<code>n = Math.abs(n)</code>) inside a method does not change the caller's variable. The method works on its own copy of an <code>int</code>.",
                "trap": None,
            },
            {
                "n": 124, "title": "countDigits(int n)", "d": "e",
                "q": "<p>Write <code>countDigits(n)</code> that returns how many digits n has.</p><p><b>Example:</b> <code>countDigits(90210)</code> → <code>5</code></p>",
                "hint": None,
                "idea": "<p>Count how many times you can chop off the last digit (<code>/ 10</code>) before the number becomes 0. Zero is a special case: it has 1 digit, but the loop would count 0, so handle it first.</p>",
                "code": r'''
public class Main {
    static int countDigits(int n) {
        if (n == 0) {
            return 1;
        }
        n = Math.abs(n);
        int count = 0;
        while (n > 0) {
            count++;
            n /= 10;
        }
        return count;
    }

    public static void main(String[] args) {
        System.out.println(countDigits(90210));
        System.out.println(countDigits(7));
        System.out.println(countDigits(0));
        System.out.println(countDigits(-450));
    }
}''',
                "stdin": "",
                "cx": ("O(d)", "O(1)"),
                "key": "Always test edge cases: 0, a single digit, and a negative number.",
                "trap": "Without the <code>n == 0</code> check, <code>countDigits(0)</code> returns 0.",
            },
            {
                "n": 125, "title": "isArmstrong(int n)", "d": "m",
                "q": "<p>Write <code>isArmstrong(n)</code>. A number is Armstrong if the sum of its digits, each raised to the power of the number of digits, equals the number.</p><p><b>Example:</b> <code>153 = 1³ + 5³ + 3³</code> → true. <code>9474 = 9⁴ + 4⁴ + 7⁴ + 4⁴</code> → true.</p>",
                "hint": None,
                "idea": """<p>This is where methods pay off: the problem is made of pieces you already wrote.</p>
<ol>
<li><code>countDigits(n)</code> gives the power to use.</li>
<li>Peel each digit and add <code>power(digit, k)</code> to a sum.</li>
<li>Compare the sum with the original n.</li>
</ol>
<p>Keep a copy of n before the loop, because the loop changes it.</p>""",
                "code": r'''
public class Main {
    static int countDigits(int n) {
        if (n == 0) return 1;
        int count = 0;
        while (n > 0) {
            count++;
            n /= 10;
        }
        return count;
    }

    static long power(int base, int exp) {
        long result = 1;
        for (int i = 1; i <= exp; i++) result *= base;
        return result;
    }

    static boolean isArmstrong(int n) {
        int k = countDigits(n);
        long sum = 0;
        int temp = n;                   // keep n safe for the final check
        while (temp > 0) {
            sum += power(temp % 10, k);
            temp /= 10;
        }
        return sum == n;
    }

    public static void main(String[] args) {
        int[] tests = {153, 370, 9474, 123, 9475};
        for (int t : tests) {
            System.out.println(t + " -> " + isArmstrong(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(d²)", "O(1)"),
                "key": "Big problem → list the small steps → each step becomes a method. <code>isArmstrong</code> is short because its helpers do the work.",
                "trap": "If you loop on <code>n</code> itself, n is 0 at the end and <code>sum == n</code> is always false.",
            },
            {
                "n": 126, "title": "gcd(int a, int b)", "d": "m",
                "q": "<p>Write <code>gcd(a, b)</code> that returns the greatest common divisor using the Euclidean algorithm.</p><p><b>Example:</b> <code>gcd(48, 18)</code> → <code>6</code></p>",
                "hint": None,
                "idea": """<p>Euclid's rule: <b>gcd(a, b) = gcd(b, a % b)</b>, and when the second number becomes 0, the first one is the answer.</p>
<p>Trace for 48 and 18:</p>
<ol>
<li>(48, 18) → 48 % 18 = 12 → (18, 12)</li>
<li>(18, 12) → 18 % 12 = 6 → (12, 6)</li>
<li>(12, 6) → 12 % 6 = 0 → (6, 0) → answer <b>6</b></li>
</ol>
<p>Picture tiling a 48 × 18 floor with the biggest square tiles that fit exactly: you keep cutting off squares until nothing is left.</p>""",
                "code": r'''
public class Main {
    static int gcd(int a, int b) {
        while (b != 0) {
            int r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        System.out.println("gcd(48, 18) = " + gcd(48, 18));
        System.out.println("gcd(17, 5) = " + gcd(17, 5));
        System.out.println("gcd(100, 75) = " + gcd(100, 75));
        System.out.println("gcd(7, 0) = " + gcd(7, 0));
    }
}''',
                "stdin": "",
                "cx": ("O(log min(a, b))", "O(1)"),
                "key": "The recursive version is one line: <code>return b == 0 ? a : gcd(b, a % b);</code>",
                "trap": None,
            },
            {
                "n": 127, "title": "lcm(int a, int b)", "d": "e",
                "q": "<p>Write <code>lcm(a, b)</code> that returns the least common multiple. It must call <code>gcd()</code> inside.</p><p><b>Example:</b> <code>lcm(4, 6)</code> → <code>12</code></p>",
                "hint": None,
                "idea": "<p>There's a neat link between the two: <code>gcd × lcm = a × b</code>. So <code>lcm = a × b / gcd(a, b)</code>. Divide <b>before</b> multiplying (<code>a / gcd * b</code>) to keep the numbers small.</p>",
                "code": r'''
public class Main {
    static int gcd(int a, int b) {
        while (b != 0) {
            int r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    static long lcm(int a, int b) {
        return (long) a / gcd(a, b) * b;    // divide first to avoid overflow
    }

    public static void main(String[] args) {
        System.out.println("lcm(4, 6) = " + lcm(4, 6));
        System.out.println("lcm(21, 6) = " + lcm(21, 6));
        System.out.println("lcm(100000, 99999) = " + lcm(100000, 99999));
    }
}''',
                "stdin": "",
                "cx": ("O(log min(a, b))", "O(1)"),
                "key": "gcd and lcm always come as a pair: write gcd, and lcm is one line on top of it.",
                "trap": "<code>a * b / gcd</code> with ints overflows for big inputs: 100000 × 99999 is about 10 billion, too big for an <code>int</code>.",
            },
            {
                "n": 128, "title": "isPerfect(int n)", "d": "m",
                "q": "<p>Write <code>isPerfect(n)</code>. A number is perfect if the sum of its proper divisors (all divisors except itself) equals the number.</p><p><b>Example:</b> <code>28 = 1 + 2 + 4 + 7 + 14</code> → true</p>",
                "hint": None,
                "idea": """<p>Add up every number that divides n evenly, not counting n itself, and compare the total with n.</p>
<p>No proper divisor can be bigger than <code>n / 2</code>, so the loop only needs to go that far. Numbers below 2 are not perfect.</p>""",
                "code": r'''
public class Main {
    static boolean isPerfect(int n) {
        if (n < 2) {
            return false;
        }
        int sum = 0;
        for (int i = 1; i <= n / 2; i++) {
            if (n % i == 0) {
                sum += i;
            }
        }
        return sum == n;
    }

    public static void main(String[] args) {
        int[] tests = {6, 28, 12, 496, 1};
        for (int t : tests) {
            System.out.println(t + " -> " + isPerfect(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Faster version: loop <code>i</code> only up to √n and add both <code>i</code> and <code>n / i</code> for each divisor pair. That's O(√n).",
                "trap": None,
            },
            {
                "n": 129, "title": "toBinary(int n)", "d": "m",
                "q": "<p>Write <code>toBinary(n)</code> that returns the binary form of n as a String, without <code>Integer.toBinaryString()</code>.</p><p><b>Example:</b> <code>toBinary(13)</code> → <code>\"1101\"</code></p>",
                "hint": "Collect the remainders of dividing by 2.",
                "idea": """<p>Keep dividing by 2. Each remainder (0 or 1) is one binary digit, but they come out <b>last digit first</b>, so put each new digit at the <b>front</b>.</p>
<p>For 13:</p>
<ol>
<li>13 % 2 = 1, 13 / 2 = 6 → "1"</li>
<li>6 % 2 = 0, 6 / 2 = 3 → "01"</li>
<li>3 % 2 = 1, 3 / 2 = 1 → "101"</li>
<li>1 % 2 = 1, 1 / 2 = 0 → "1101"</li>
</ol>
<p>Zero is a special case: its binary form is "0".</p>""",
                "code": r'''
public class Main {
    static String toBinary(int n) {
        if (n == 0) {
            return "0";
        }
        String result = "";
        while (n > 0) {
            result = (n % 2) + result;     // new digit goes in front
            n /= 2;
        }
        return result;
    }

    public static void main(String[] args) {
        int[] tests = {13, 0, 1, 8, 255};
        for (int t : tests) {
            System.out.println(t + " -> " + toBinary(t)
                    + "  (check: " + Integer.toBinaryString(t) + ")");
        }
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(log n)"),
                "key": "The same loop converts to any base: use <code>% base</code> and <code>/ base</code>.",
                "trap": "Adding to the end (<code>result + (n % 2)</code>) gives the digits backwards: 13 becomes \"1011\".",
            },
            {
                "n": 130, "title": "fibonacci(int n)", "d": "e",
                "q": "<p>Write <code>fibonacci(n)</code> that returns only the Nth Fibonacci number, counting from <code>fibonacci(0) = 0</code>, <code>fibonacci(1) = 1</code>.</p><p><b>Example:</b> <code>fibonacci(10)</code> → <code>55</code></p>",
                "hint": None,
                "idea": """<p>Each Fibonacci number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8…</p>
<p>You don't need to store the whole series. Keep just the <b>last two</b> numbers, <code>a</code> and <code>b</code>, and slide them forward n times: the new pair is <code>(b, a + b)</code>. Like walking up stairs remembering only the last two steps.</p>""",
                "code": r'''
public class Main {
    static long fibonacci(int n) {
        long a = 0, b = 1;            // fib(0), fib(1)
        for (int i = 0; i < n; i++) {
            long next = a + b;
            a = b;
            b = next;
        }
        return a;                     // after n steps, a = fib(n)
    }

    public static void main(String[] args) {
        for (int n : new int[]{0, 1, 2, 10, 50}) {
            System.out.println("fibonacci(" + n + ") = " + fibonacci(n));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "The textbook recursive version (<code>fib(n-1) + fib(n-2)</code>) is O(2<sup>n</sup>): <code>fibonacci(50)</code> would take minutes. The loop is instant.",
                "trap": "Check where the series starts. Some books count fib(1) = 0; here fib(0) = 0. Say which one you use in an interview.",
            },
        ]},
    ],
    "concepts": [
        "Method declaration: <code>public static returnType methodName(params)</code>",
        "The <code>return</code> statement",
        "<code>void</code> (no return value)",
        "Calling a method from <code>main()</code>",
        "Method parameters vs local variables",
        "Method reuse — calling one method inside another",
        "Overloading (same name, different parameters)",
    ],
    "tip": ("warn", "Never copy-paste code between methods. If two methods do similar things, make one call the other, or move the shared logic into a helper method."),
}
