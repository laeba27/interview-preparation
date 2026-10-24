LEVEL = {
    "key": "l2",
    "tab": "L2",
    "title": "Conditions (if-else, switch)",
    "heading": "Level 2 — Conditions (if-else, switch)",
    "time": "4–5 days",
    "intro": "Decision-making is the first step toward real algorithms. Every if-else problem trains your brain to think about <b>all</b> possible cases, including the edge cases. Never forget the <code>else</code>!",
    "parts": [
        {"title": "Part A — Core Problems", "problems": [
            {
                "n": 26, "title": "Even or Odd", "d": "e",
                "q": "<p>Read a number and print whether it is even or odd.</p><p><b>Example:</b> <code>7</code> → <code>7 is Odd</code></p>",
                "hint": None,
                "idea": """<p>A number is <b>even</b> if it splits into two equal groups with nothing left over. The remainder operator <code>%</code> tells you what is left over.</p>
<ol>
<li>Work out <code>n % 2</code>.</li>
<li>If it is <code>0</code>, the number is even. Otherwise it is odd.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        if (n % 2 == 0) {
            System.out.println(n + " is Even");
        } else {
            System.out.println(n + " is Odd");
        }
    }
}''',
                "stdin": "7\n",
                "cx": None,
                "key": "<code>n % 2 == 0</code> means even. This check appears in hundreds of problems.",
                "trap": "Don't write <code>n % 2 == 1</code> for odd. For negative numbers Java gives <code>-7 % 2 == -1</code>, so the check fails. Test <code>== 0</code> or <code>!= 0</code> instead.",
            },
            {
                "n": 27, "title": "Positive, Negative, or Zero", "d": "e",
                "q": "<p>Read a number and say whether it is positive, negative or zero.</p><p><b>Example:</b> <code>-5</code> → <code>Negative</code></p>",
                "hint": None,
                "idea": """<p>There are <b>three</b> possible answers, so you need three branches: <code>if</code>, <code>else if</code> and <code>else</code>.</p>
<ol>
<li>If <code>n &gt; 0</code> → positive.</li>
<li>Else if <code>n &lt; 0</code> → negative.</li>
<li>Else → the only number left is zero.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        if (n > 0) {
            System.out.println("Positive");
        } else if (n < 0) {
            System.out.println("Negative");
        } else {
            System.out.println("Zero");
        }
    }
}''',
                "stdin": "-5\n",
                "cx": None,
                "key": "In an <code>if / else if / else</code> chain, only the <b>first</b> branch that matches runs. The final <code>else</code> catches everything left over.",
                "trap": None,
            },
            {
                "n": 28, "title": "Largest of Two", "d": "e",
                "q": "<p>Read two numbers and print the larger one, without using <code>Math.max()</code>.</p><p><b>Example:</b> <code>12 30</code> → <code>30</code></p>",
                "hint": None,
                "idea": "<p>Compare them once. If <code>a</code> is bigger than or equal to <code>b</code>, the answer is <code>a</code>; otherwise it is <code>b</code>. Using <code>&gt;=</code> means equal numbers are handled too.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int larger;
        if (a >= b) {
            larger = a;
        } else {
            larger = b;
        }
        System.out.println("Larger = " + larger);

        int larger2 = (a >= b) ? a : b;   // the same thing in one line
        System.out.println("Using ?: " + larger2);
    }
}''',
                "stdin": "12 30\n",
                "cx": None,
                "key": "The <b>ternary operator</b> <code>condition ? valueIfTrue : valueIfFalse</code> is a short <code>if / else</code> that gives back a value.",
                "trap": None,
            },
            {
                "n": 29, "title": "Largest of Three", "d": "e",
                "q": "<p>Read three numbers and print the largest, using only if-else (no arrays, no <code>Math.max</code>).</p><p><b>Example:</b> <code>15 42 27</code> → <code>42</code></p>",
                "hint": None,
                "idea": """<p>A number is the largest if it is bigger than or equal to <b>both</b> of the others. Join the two checks with <code>&amp;&amp;</code> (AND).</p>
<ol>
<li>If <code>a &gt;= b &amp;&amp; a &gt;= c</code> → a is the largest.</li>
<li>Else if <code>b &gt;= c</code> → b (we already know a is not the largest).</li>
<li>Else → c.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();
        int largest;
        if (a >= b && a >= c) {
            largest = a;
        } else if (b >= c) {
            largest = b;
        } else {
            largest = c;
        }
        System.out.println("Largest = " + largest);
    }
}''',
                "stdin": "15 42 27\n",
                "cx": None,
                "key": "Each <code>else if</code> already knows the earlier checks failed. Use that to keep later conditions short.",
                "trap": "Use <code>&gt;=</code>, not <code>&gt;</code>. With <code>a &gt; b &amp;&amp; a &gt; c</code>, the input <code>5 5 3</code> falls through to the end and wrongly prints 3.",
            },
            {
                "n": 30, "title": "Leap Year", "d": "e",
                "q": "<p>Read a year and say whether it is a leap year. Rule: divisible by 4 <b>and</b> (not divisible by 100 <b>or</b> divisible by 400).</p><p><b>Test with:</b> 2000 (leap), 1900 (not leap), 2024 (leap), 2023 (not leap).</p>",
                "hint": None,
                "idea": """<p>The Earth takes about 365.24 days to go round the Sun, so we add a day every 4 years. But that adds slightly too much, so century years skip it, except every 400 years.</p>
<ul>
<li>2024: divisible by 4, not a century → <b>leap</b>.</li>
<li>1900: a century, not divisible by 400 → <b>not leap</b>.</li>
<li>2000: a century, but divisible by 400 → <b>leap</b>.</li>
</ul>
<p>Write the rule exactly as it reads in English, using <code>&amp;&amp;</code>, <code>||</code> and brackets.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int year = sc.nextInt();
        boolean leap = year % 4 == 0 && (year % 100 != 0 || year % 400 == 0);
        if (leap) {
            System.out.println(year + " is a leap year");
        } else {
            System.out.println(year + " is not a leap year");
        }
    }
}''',
                "stdin": "1900\n",
                "cx": None,
                "key": "Store a long condition in a <code>boolean</code> with a clear name like <code>leap</code>. The <code>if</code> then reads like English.",
                "trap": "The brackets matter. Without them, <code>&amp;&amp;</code> is done before <code>||</code>, and the rule changes meaning.",
            },
            {
                "n": 31, "title": "Voting Eligibility", "d": "e",
                "q": "<p>Read an age and whether the person is a citizen (<code>yes</code> / <code>no</code>). They can vote only if age ≥ 18 <b>and</b> they are a citizen.</p><p><b>Example:</b> <code>20 yes</code> → <code>Eligible to vote</code></p>",
                "hint": None,
                "idea": """<p>Both conditions must be true, so join them with <code>&amp;&amp;</code>. If either one fails, the person can't vote.</p>
<p>To compare the text answer, use <code>.equals()</code>, not <code>==</code>. <code>equalsIgnoreCase</code> also accepts <code>Yes</code> or <code>YES</code>.</p>
<p>A good program also tells the user <b>why</b> they can't vote, so check each reason separately in the <code>else</code> part.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int age = sc.nextInt();
        String answer = sc.next();
        boolean citizen = answer.equalsIgnoreCase("yes");

        if (age >= 18 && citizen) {
            System.out.println("Eligible to vote");
        } else if (!citizen) {
            System.out.println("Not eligible: must be a citizen");
        } else {
            System.out.println("Not eligible: must be 18 or older");
        }
    }
}''',
                "stdin": "20 yes\n",
                "cx": None,
                "key": "Compare Strings with <code>.equals()</code>. <code>==</code> checks whether they are the <b>same object</b> in memory, not whether they have the same letters.",
                "trap": "<code>answer == \"yes\"</code> compiles, but it is often <code>false</code> for text typed by the user, even when they typed <code>yes</code>.",
            },
            {
                "n": 32, "title": "Uppercase, Lowercase, Digit or Special", "d": "e",
                "q": "<p>Read one character and say whether it is an uppercase letter, a lowercase letter, a digit or a special character.</p><p><b>Example:</b> <code>g</code> → <code>Lowercase letter</code></p>",
                "hint": None,
                "idea": """<p>Characters are stored as numbers, and the letters and digits sit in blocks next to each other: <code>'A'</code> to <code>'Z'</code>, then <code>'a'</code> to <code>'z'</code>, and <code>'0'</code> to <code>'9'</code>. So you can compare a <code>char</code> with <code>&gt;=</code> and <code>&lt;=</code>, like checking if a house number is on a street.</p>
<ol>
<li>Between <code>'A'</code> and <code>'Z'</code> → uppercase.</li>
<li>Between <code>'a'</code> and <code>'z'</code> → lowercase.</li>
<li>Between <code>'0'</code> and <code>'9'</code> → digit.</li>
<li>Anything else → special character.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        char ch = sc.next().charAt(0);

        if (ch >= 'A' && ch <= 'Z') {
            System.out.println("Uppercase letter");
        } else if (ch >= 'a' && ch <= 'z') {
            System.out.println("Lowercase letter");
        } else if (ch >= '0' && ch <= '9') {
            System.out.println("Digit");
        } else {
            System.out.println("Special character");
        }
    }
}''',
                "stdin": "g\n",
                "cx": None,
                "key": "Java also has ready-made checks: <code>Character.isUpperCase(ch)</code>, <code>isLowerCase</code>, <code>isDigit</code> and <code>isLetter</code>.",
                "trap": "<code>'7'</code> (a character) is not the number <code>7</code>. Its code is 55. Use single quotes when you compare characters.",
            },
            {
                "n": 33, "title": "Absolute Value", "d": "e",
                "q": "<p>Without <code>Math.abs()</code>, print the absolute value |n| (the distance from zero).</p><p><b>Example:</b> <code>-42</code> → <code>42</code></p>",
                "hint": None,
                "idea": "<p>The absolute value is the number without its minus sign. If <code>n</code> is negative, flip its sign with <code>-n</code>. If it is zero or positive, leave it alone.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int abs = n;
        if (n < 0) {
            abs = -n;
        }
        System.out.println("|" + n + "| = " + abs);
    }
}''',
                "stdin": "-42\n",
                "cx": None,
                "key": "Sometimes you need only an <code>if</code> with no <code>else</code>: start with a default value and change it only when needed.",
                "trap": "<code>Integer.MIN_VALUE</code> (−2,147,483,648) has no positive partner in an <code>int</code>, so <code>-n</code> gives back the same negative number. <code>Math.abs</code> has the same problem.",
            },
            {
                "n": 34, "title": "Grade Calculator", "d": "e",
                "q": "<p>Read marks (0–100). Print the grade: 90+ = A, 80+ = B, 70+ = C, 60+ = D, below 60 = F.</p><p><b>Example:</b> <code>85</code> → <code>Grade B</code></p>",
                "hint": None,
                "idea": """<p>Check from the <b>top band down</b>. Once a check passes, the rest are skipped, so each check needs only a lower limit: 85 fails <code>&gt;= 90</code>, then passes <code>&gt;= 80</code> → B.</p>
<p>Also reject impossible marks (below 0 or above 100) first. Good programs check the input before using it.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int marks = sc.nextInt();

        if (marks < 0 || marks > 100) {
            System.out.println("Invalid marks");
        } else if (marks >= 90) {
            System.out.println("Grade A");
        } else if (marks >= 80) {
            System.out.println("Grade B");
        } else if (marks >= 70) {
            System.out.println("Grade C");
        } else if (marks >= 60) {
            System.out.println("Grade D");
        } else {
            System.out.println("Grade F");
        }
    }
}''',
                "stdin": "85\n",
                "cx": None,
                "key": "For ranges, order your checks from the highest band to the lowest (or the other way round), so each check needs only one limit.",
                "trap": "If you check <code>marks &gt;= 60</code> first, everyone from 60 to 100 gets a D. Order matters.",
            },
            {
                "n": 35, "title": "Divisible by 5 and 11", "d": "e",
                "q": "<p>Read a number and check whether it is divisible by <b>both</b> 5 and 11.</p><p><b>Example:</b> <code>55</code> → yes, <code>25</code> → no</p>",
                "hint": None,
                "idea": "<p>“Divisible by 5” means <code>n % 5 == 0</code>. “Divisible by 11” means <code>n % 11 == 0</code>. “Both” means join them with <code>&amp;&amp;</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        if (n % 5 == 0 && n % 11 == 0) {
            System.out.println(n + " is divisible by both 5 and 11");
        } else {
            System.out.println(n + " is NOT divisible by both 5 and 11");
        }
    }
}''',
                "stdin": "55\n",
                "cx": None,
                "key": "Because 5 and 11 share no factors, “divisible by both” is the same as <code>n % 55 == 0</code>.",
                "trap": None,
            },
            {
                "n": 36, "title": "Smallest of Three", "d": "e",
                "q": "<p>Read three numbers and print the smallest, without <code>Math.min()</code>.</p><p><b>Example:</b> <code>15 4 9</code> → <code>4</code></p>",
                "hint": None,
                "idea": "<p>The mirror image of problem 29: a number is the smallest if it is less than or equal to both of the others. Just flip <code>&gt;=</code> to <code>&lt;=</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();
        int smallest;
        if (a <= b && a <= c) {
            smallest = a;
        } else if (b <= c) {
            smallest = b;
        } else {
            smallest = c;
        }
        System.out.println("Smallest = " + smallest);
    }
}''',
                "stdin": "15 4 9\n",
                "cx": None,
                "key": None,
                "trap": None,
            },
            {
                "n": 37, "title": "Century Year", "d": "e",
                "q": "<p>Read a year and say whether it is a century year (exactly divisible by 100).</p><p><b>Example:</b> <code>1900</code> → century year, <code>1950</code> → not</p>",
                "hint": None,
                "idea": "<p>A century year ends in <code>00</code>, which is the same as saying <code>year % 100 == 0</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int year = sc.nextInt();
        if (year % 100 == 0) {
            System.out.println(year + " is a century year");
        } else {
            System.out.println(year + " is not a century year");
        }
    }
}''',
                "stdin": "1900\n",
                "cx": None,
                "key": "“Ends in 00” = <code>% 100 == 0</code>. In the same way, the last digit of any number is <code>n % 10</code>.",
                "trap": None,
            },
            {
                "n": 38, "title": "Electricity Bill (Slabs)", "d": "m",
                "q": "<p>Read the units used. Charge them in slabs: units 1–100 at ₹2, 101–200 at ₹3, 201–300 at ₹5, and above 300 at ₹7. Print the bill.</p><p><b>Example:</b> <code>350</code> units → 100×2 + 100×3 + 100×5 + 50×7 = <code>₹1350</code></p>",
                "hint": None,
                "idea": """<p>Slabs are like a staircase of prices: the first 100 units are always cheap, and only the units <b>above</b> each step cost more.</p>
<p>Work out the full cost of the lower slabs once:</p>
<ul>
<li>First 100 units: 100 × 2 = 200</li>
<li>First 200 units: 200 + 100 × 3 = 500</li>
<li>First 300 units: 500 + 100 × 5 = 1000</li>
</ul>
<p>Then for each range, add the fixed amount for the slabs below, plus the extra units at the current rate. For 350 units: 1000 + (350 − 300) × 7 = 1350.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int units = sc.nextInt();
        int bill;

        if (units <= 100) {
            bill = units * 2;
        } else if (units <= 200) {
            bill = 200 + (units - 100) * 3;
        } else if (units <= 300) {
            bill = 500 + (units - 200) * 5;
        } else {
            bill = 1000 + (units - 300) * 7;
        }
        System.out.println("Units: " + units);
        System.out.println("Bill: Rs " + bill);
    }
}''',
                "stdin": "350\n",
                "cx": None,
                "key": "Slab pricing: each rate applies only to the units <b>inside</b> its slab. Income tax (problem 40) works the same way.",
                "trap": "A common mistake is <code>bill = units * 7</code> for 350 units, charging every unit at the top rate (₹2450 instead of ₹1350).",
            },
            {
                "n": 39, "title": "Profit or Loss", "d": "e",
                "q": "<p>Read the cost price (CP) and selling price (SP). If SP &gt; CP, print the profit and profit %. If SP &lt; CP, print the loss and loss %. If they are equal, say so.</p><p><b>Example:</b> CP <code>800</code>, SP <code>1000</code> → profit 200, 25.00%</p>",
                "hint": None,
                "idea": """<p>Profit or loss is the difference between the two prices. The percentage is always measured against what you <b>paid</b> (the cost price):</p>
<ul>
<li>Profit % = (SP − CP) / CP × 100</li>
<li>Loss % = (CP − SP) / CP × 100</li>
</ul>
<p>Don't forget the third case: SP equal to CP means no profit and no loss.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double cp = sc.nextDouble();
        double sp = sc.nextDouble();

        if (sp > cp) {
            double profit = sp - cp;
            System.out.printf("Profit = %.2f (%.2f%%)%n", profit, profit / cp * 100);
        } else if (sp < cp) {
            double loss = cp - sp;
            System.out.printf("Loss = %.2f (%.2f%%)%n", loss, loss / cp * 100);
        } else {
            System.out.println("No profit, no loss");
        }
    }
}''',
                "stdin": "800 1000\n",
                "cx": None,
                "key": "Profit and loss percentages are always taken on the <b>cost price</b>, not the selling price.",
                "trap": None,
            },
            {
                "n": 40, "title": "Income Tax Calculator", "d": "m",
                "q": "<p>Read a yearly income. Tax slabs: up to ₹2.5 lakh = 0%, ₹2.5–5 lakh = 5%, ₹5–10 lakh = 20%, above ₹10 lakh = 30%. Each rate applies only to the part of the income inside its slab.</p><p><b>Example:</b> ₹12,00,000 → 0 + 12,500 + 1,00,000 + 60,000 = <code>₹1,72,500</code></p>",
                "hint": None,
                "idea": """<p>Imagine slicing the income from the <b>top</b> down, like cutting layers off a cake:</p>
<ol>
<li>Anything above 10 lakh is taxed at 30%. Then pretend the income is exactly 10 lakh.</li>
<li>Anything above 5 lakh (up to 10 lakh) is taxed at 20%. Then pretend it is 5 lakh.</li>
<li>Anything above 2.5 lakh (up to 5 lakh) is taxed at 5%.</li>
<li>The first 2.5 lakh is free.</li>
</ol>
<p>These are separate <code>if</code>s (not <code>else if</code>), because a big income falls into <b>several</b> slabs at once.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double income = sc.nextDouble();
        double rest = income;     // the part not taxed yet
        double tax = 0;

        if (rest > 1000000) {
            tax += (rest - 1000000) * 0.30;
            rest = 1000000;
        }
        if (rest > 500000) {
            tax += (rest - 500000) * 0.20;
            rest = 500000;
        }
        if (rest > 250000) {
            tax += (rest - 250000) * 0.05;
        }
        System.out.printf("Income: %.0f%n", income);
        System.out.printf("Tax: %.0f%n", tax);
    }
}''',
                "stdin": "1200000\n",
                "cx": None,
                "key": "Use separate <code>if</code>s when <b>more than one</b> case can apply. Use <code>else if</code> when <b>only one</b> can.",
                "trap": "Keep the original income in its own variable before you start cutting it down, or you'll print the wrong income at the end.",
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 41, "title": "Triangle Validity", "d": "e",
                "q": "<p>Read three sides. Check whether they can form a triangle: the sum of any two sides must be <b>greater</b> than the third.</p><p><b>Example:</b> <code>3 4 5</code> → valid, <code>1 2 3</code> → not valid</p>",
                "hint": None,
                "idea": """<p>Picture three sticks. If two of them together are shorter than (or exactly as long as) the third, they can't meet at a point: they lie flat.</p>
<p>So all <b>three</b> checks must pass: <code>a + b &gt; c</code>, <code>a + c &gt; b</code> and <code>b + c &gt; a</code>. Join them with <code>&amp;&amp;</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        if (a + b > c && a + c > b && b + c > a) {
            System.out.println("Valid triangle");
        } else {
            System.out.println("Not a valid triangle");
        }
    }
}''',
                "stdin": "1 2 3\n",
                "cx": None,
                "key": "Faster check: only the two smaller sides matter. If they add up to more than the longest side, the triangle is valid.",
                "trap": "Use <code>&gt;</code>, not <code>&gt;=</code>. With 1, 2, 3 the sticks lie flat on a line, so they don't make a triangle.",
            },
            {
                "n": 42, "title": "Triangle Type", "d": "m",
                "q": "<p>Read three sides. If they form a valid triangle, say whether it is Equilateral (all sides equal), Isosceles (two equal) or Scalene (all different).</p><p><b>Example:</b> <code>5 5 8</code> → <code>Isosceles</code></p>",
                "hint": None,
                "idea": """<p>First check validity (problem 41). Only a real triangle has a type.</p>
<p>Then check the most specific case first:</p>
<ol>
<li>All three equal → equilateral.</li>
<li>Else any two equal → isosceles.</li>
<li>Else → scalene.</li>
</ol>
<p>If you checked “two equal” first, an equilateral triangle would be called isosceles, because it also has two equal sides.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        if (!(a + b > c && a + c > b && b + c > a)) {
            System.out.println("Not a valid triangle");
        } else if (a == b && b == c) {
            System.out.println("Equilateral");
        } else if (a == b || b == c || a == c) {
            System.out.println("Isosceles");
        } else {
            System.out.println("Scalene");
        }
    }
}''',
                "stdin": "5 5 8\n",
                "cx": None,
                "key": "When one case is a special form of another, check the <b>most specific</b> case first.",
                "trap": "<code>a == b == c</code> does not compile in Java. Write <code>a == b &amp;&amp; b == c</code>.",
            },
            {
                "n": 43, "title": "Quadrant of a Point", "d": "e",
                "q": "<p>Read a point (x, y). Print which quadrant it is in: I (+,+), II (−,+), III (−,−), IV (+,−), or whether it is on an axis or at the origin.</p><p><b>Example:</b> <code>-3 4</code> → <code>Quadrant II</code></p>",
                "hint": None,
                "idea": """<p>The two axes cut the page into four corners. The <b>signs</b> of x and y tell you which corner you are in.</p>
<ol>
<li>Handle the special points first: both zero → origin; x zero → on the Y-axis; y zero → on the X-axis.</li>
<li>Now neither is zero, so each is just positive or negative. Check the four sign combinations.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int x = sc.nextInt();
        int y = sc.nextInt();

        if (x == 0 && y == 0) {
            System.out.println("Origin");
        } else if (x == 0) {
            System.out.println("On the Y-axis");
        } else if (y == 0) {
            System.out.println("On the X-axis");
        } else if (x > 0 && y > 0) {
            System.out.println("Quadrant I");
        } else if (x < 0 && y > 0) {
            System.out.println("Quadrant II");
        } else if (x < 0) {
            System.out.println("Quadrant III");
        } else {
            System.out.println("Quadrant IV");
        }
    }
}''',
                "stdin": "-3 4\n",
                "cx": None,
                "key": "Deal with the <b>edge cases</b> (zero, empty, equal) first. The main checks after them become simpler.",
                "trap": "Points on an axis belong to no quadrant. Forgetting them is the most common mistake here.",
            },
            {
                "n": 44, "title": "Calculator using switch", "d": "e",
                "q": "<p>Read two numbers and an operator (<code>+ - * /</code>). Use <code>switch</code> to do the right operation.</p><p><b>Example:</b> <code>12 / 5</code> → <code>12.0 / 5.0 = 2.4</code></p>",
                "hint": None,
                "idea": """<p>A <code>switch</code> is like a lift: you press a floor number (the operator), and it goes straight to that floor (the matching <code>case</code>).</p>
<ol>
<li>Read the first number, the operator as a <code>char</code>, then the second number.</li>
<li>Write one <code>case</code> per operator, ending each with <code>break</code>.</li>
<li>Use <code>default</code> for an unknown operator.</li>
<li>Inside the <code>/</code> case, refuse to divide by zero.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double a = sc.nextDouble();
        char op = sc.next().charAt(0);
        double b = sc.nextDouble();

        switch (op) {
            case '+':
                System.out.println(a + " + " + b + " = " + (a + b));
                break;
            case '-':
                System.out.println(a + " - " + b + " = " + (a - b));
                break;
            case '*':
                System.out.println(a + " * " + b + " = " + (a * b));
                break;
            case '/':
                if (b == 0) {
                    System.out.println("Cannot divide by zero");
                } else {
                    System.out.println(a + " / " + b + " = " + (a / b));
                }
                break;
            default:
                System.out.println("Unknown operator: " + op);
        }
    }
}''',
                "stdin": "12 / 5\n",
                "cx": None,
                "key": "<code>switch</code> works on <code>int</code>, <code>char</code>, <code>String</code> and enums. It does <b>not</b> work on <code>double</code> or <code>boolean</code>.",
                "trap": "Forget a <code>break</code> and Java keeps going into the next case (“fall-through”). Here, a missing break after <code>+</code> would also print the subtraction.",
            },
            {
                "n": 45, "title": "Day Name using switch", "d": "e",
                "q": "<p>Read a number from 1 to 7 and print the day name (1 = Monday … 7 = Sunday). For anything else, print <code>Invalid</code>.</p><p><b>Example:</b> <code>5</code> → <code>Friday</code></p>",
                "hint": None,
                "idea": "<p>One <code>case</code> per day, and <code>default</code> catches every number that isn't 1 to 7. Store the name in a variable and print it once at the end, instead of printing inside every case.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int day = sc.nextInt();
        String name;

        switch (day) {
            case 1: name = "Monday"; break;
            case 2: name = "Tuesday"; break;
            case 3: name = "Wednesday"; break;
            case 4: name = "Thursday"; break;
            case 5: name = "Friday"; break;
            case 6: name = "Saturday"; break;
            case 7: name = "Sunday"; break;
            default: name = "Invalid";
        }
        System.out.println(name);
    }
}''',
                "stdin": "5\n",
                "cx": None,
                "key": "Modern Java (14+) has a shorter <b>switch expression</b> with arrows and no <code>break</code>: <code>String name = switch (day) { case 1 -&gt; \"Monday\"; ... default -&gt; \"Invalid\"; };</code>",
                "trap": None,
            },
            {
                "n": 46, "title": "Month Name and Days", "d": "m",
                "q": "<p>Read a month number (1–12) and a year. Print the month name and how many days it has. February has 29 days in a leap year.</p><p><b>Example:</b> <code>2 2024</code> → <code>February 2024 has 29 days</code></p>",
                "hint": None,
                "idea": """<p>Split the job into two small <code>switch</code>es:</p>
<ol>
<li>The first gives the <b>name</b>: one case per month.</li>
<li>The second gives the <b>days</b>. Most months have 31, so that is the <code>default</code>. April, June, September and November share one block (30 days) by stacking their cases. February uses the leap-year rule from problem 30.</li>
</ol>
<p>Stacking cases with no <code>break</code> between them is called <b>fall-through</b>: all those cases run the same code.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int month = sc.nextInt();
        int year = sc.nextInt();

        String name;
        switch (month) {
            case 1: name = "January"; break;
            case 2: name = "February"; break;
            case 3: name = "March"; break;
            case 4: name = "April"; break;
            case 5: name = "May"; break;
            case 6: name = "June"; break;
            case 7: name = "July"; break;
            case 8: name = "August"; break;
            case 9: name = "September"; break;
            case 10: name = "October"; break;
            case 11: name = "November"; break;
            case 12: name = "December"; break;
            default:
                System.out.println("Invalid month");
                return;              // stop the program here
        }

        int days;
        switch (month) {
            case 4: case 6: case 9: case 11:
                days = 30;
                break;
            case 2:
                boolean leap = year % 4 == 0 && (year % 100 != 0 || year % 400 == 0);
                days = leap ? 29 : 28;
                break;
            default:
                days = 31;
        }
        System.out.println(name + " " + year + " has " + days + " days");
    }
}''',
                "stdin": "2 2024\n",
                "cx": None,
                "key": "“Thirty days hath September, April, June and November.” Group cases that share an answer instead of repeating the same code.",
                "trap": "<code>return</code> inside <code>main</code> ends the program. Use it to stop early on bad input, so the rest of the code can assume the month is valid.",
            },
            {
                "n": 47, "title": "Season Finder", "d": "e",
                "q": "<p>Read a month number and print the season, using <code>switch</code> with fall-through (several cases sharing one block). Seasons used here: Winter (Dec–Feb), Summer (Mar–May), Monsoon (Jun–Sep), Autumn (Oct–Nov).</p><p><b>Example:</b> <code>7</code> → <code>Monsoon</code></p>",
                "hint": None,
                "idea": "<p>Several months give the same answer, so list their cases one after another with no <code>break</code> in between. Java falls through the empty cases into the shared block, then the <code>break</code> at the end of the block stops it.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int month = sc.nextInt();
        String season;

        switch (month) {
            case 12: case 1: case 2:
                season = "Winter";
                break;
            case 3: case 4: case 5:
                season = "Summer";
                break;
            case 6: case 7: case 8: case 9:
                season = "Monsoon";
                break;
            case 10: case 11:
                season = "Autumn";
                break;
            default:
                season = "Invalid month";
        }
        System.out.println(season);
    }
}''',
                "stdin": "7\n",
                "cx": None,
                "key": "In modern Java you can list cases with commas: <code>case 12, 1, 2 -&gt; \"Winter\";</code>",
                "trap": "Fall-through is useful when it's on purpose, and a bug when you just forgot a <code>break</code>. Add a comment when you use it on purpose in bigger blocks.",
            },
            {
                "n": 48, "title": "Number Sign without if", "d": "m",
                "q": "<p>Find the sign of a number (−1 for negative, 0 for zero, 1 for positive) <b>without</b> using if-else.</p><p><b>Example:</b> <code>-17</code> → sign <code>-1</code>, <code>Negative</code></p>",
                "hint": None,
                "idea": """<p>Let Java's built-in methods make the decision for you:</p>
<ul>
<li><code>Math.signum(x)</code> gives <code>-1.0</code>, <code>0.0</code> or <code>1.0</code> for a <code>double</code>.</li>
<li><code>Integer.signum(n)</code> does the same for an <code>int</code> and gives back an <code>int</code>.</li>
</ul>
<p>To print a word with no <code>if</code>, use the sign as a position in a list: add 1 so −1, 0, 1 becomes 0, 1, 2, then pick that word from an array. (Arrays come in Level 6; for now, think of it as a numbered list of words.)</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        int sign = Integer.signum(n);                 // -1, 0 or 1
        double signD = Math.signum((double) n);       // -1.0, 0.0 or 1.0

        String[] words = {"Negative", "Zero", "Positive"};
        System.out.println("Integer.signum = " + sign);
        System.out.println("Math.signum    = " + signD);
        System.out.println(words[sign + 1]);          // -1 -> 0, 0 -> 1, 1 -> 2
    }
}''',
                "stdin": "-17\n",
                "cx": None,
                "key": "A bit trick does it with no method at all: <code>(n &gt;&gt; 31) | (-n &gt;&gt;&gt; 31)</code>. <code>n &gt;&gt; 31</code> is −1 for negatives and 0 otherwise; <code>-n &gt;&gt;&gt; 31</code> is 1 for positives and 0 otherwise.",
                "trap": "The ternary <code>n &gt; 0 ? 1 : ...</code> is still an if-else in disguise, so it doesn't count here.",
            },
            {
                "n": 49, "title": "Largest of Four", "d": "m",
                "q": "<p>Read four numbers and print the largest, using <b>nested</b> if-else (an if inside an if). No arrays, no <code>Math.max</code>.</p><p><b>Example:</b> <code>12 45 7 30</code> → <code>45</code></p>",
                "hint": None,
                "idea": """<p>Run it like a sports knockout: two pairs play first, then the winners play.</p>
<ol>
<li>Compare <code>a</code> and <code>b</code>. The winner moves on.</li>
<li>Inside that branch, compare the winner with <code>c</code>.</li>
<li>Inside again, compare the new winner with <code>d</code>.</li>
</ol>
<p>Every path through the nested ifs ends with exactly one champion.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(), b = sc.nextInt(), c = sc.nextInt(), d = sc.nextInt();
        int max;

        if (a >= b) {
            if (a >= c) {
                if (a >= d) max = a; else max = d;
            } else {
                if (c >= d) max = c; else max = d;
            }
        } else {
            if (b >= c) {
                if (b >= d) max = b; else max = d;
            } else {
                if (c >= d) max = c; else max = d;
            }
        }
        System.out.println("Largest = " + max);

        // A simpler way: keep a "best so far" and update it
        int best = a;
        if (b > best) best = b;
        if (c > best) best = c;
        if (d > best) best = d;
        System.out.println("Running max = " + best);
    }
}''',
                "stdin": "12 45 7 30\n",
                "cx": None,
                "key": "The <b>running max</b> (start with the first value, then update it when you see a bigger one) works for any number of values. It's the idea behind “find max in an array” in Level 6.",
                "trap": "Deep nesting gets hard to read fast. Indent carefully, and prefer the running-max style in real code.",
            },
            {
                "n": 50, "title": "ATM Simulation", "d": "m",
                "q": "<p>The balance is ₹10,000. Read a withdrawal amount. It is allowed only if it is a multiple of 100, does not exceed the balance, and does not exceed the daily limit of ₹20,000. Print the result and the new balance.</p><p><b>Example:</b> <code>2500</code> → success, new balance ₹7,500</p>",
                "hint": None,
                "idea": """<p>Like a real ATM, check every rule one by one and stop at the <b>first</b> rule that fails, with a clear message. Only when every check passes do you take the money out.</p>
<ol>
<li>Amount must be more than 0.</li>
<li>Amount must be a multiple of 100: <code>amount % 100 == 0</code>.</li>
<li>Amount must not be above the daily limit.</li>
<li>Amount must not be above the balance.</li>
<li>All good → subtract it and show the new balance.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int balance = 10000;
        int dailyLimit = 20000;
        int amount = sc.nextInt();

        if (amount <= 0) {
            System.out.println("Invalid amount");
        } else if (amount % 100 != 0) {
            System.out.println("Amount must be a multiple of 100");
        } else if (amount > dailyLimit) {
            System.out.println("Daily limit of Rs " + dailyLimit + " exceeded");
        } else if (amount > balance) {
            System.out.println("Insufficient balance");
        } else {
            balance = balance - amount;
            System.out.println("Please collect Rs " + amount);
            System.out.println("New balance: Rs " + balance);
        }
    }
}''',
                "stdin": "2500\n",
                "cx": None,
                "key": "Put the “happy path” (the success case) in the final <code>else</code>, after all the error checks. Each rule then reads as one clear line.",
                "trap": "Put rules in named variables like <code>dailyLimit</code> instead of typing <code>20000</code> in the middle of a condition. Numbers without names are called “magic numbers”.",
            },
            {
                "n": 51, "title": "FizzBuzz", "d": "e",
                "q": "<p>Read a number N. If it is divisible by 3, print <code>Fizz</code>; by 5, print <code>Buzz</code>; by both, print <code>FizzBuzz</code>; otherwise print N.</p><p><b>Example:</b> <code>30</code> → <code>FizzBuzz</code>, <code>9</code> → <code>Fizz</code></p>",
                "hint": None,
                "idea": """<p>The trick is the <b>order</b>. A number divisible by both 3 and 5 is also divisible by 3, so if you check 3 first, you print Fizz and never reach FizzBuzz.</p>
<ol>
<li>Check “both” first: <code>n % 15 == 0</code> (same as divisible by 3 and 5).</li>
<li>Then 3, then 5.</li>
<li>Else print the number.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        if (n % 15 == 0) {
            System.out.println("FizzBuzz");
        } else if (n % 3 == 0) {
            System.out.println("Fizz");
        } else if (n % 5 == 0) {
            System.out.println("Buzz");
        } else {
            System.out.println(n);
        }
    }
}''',
                "stdin": "30\n",
                "cx": None,
                "key": "FizzBuzz is a famous interview warm-up. After Level 3 (loops), do it for every number from 1 to 100.",
                "trap": "Checking <code>n % 3 == 0</code> before the “both” case is the classic FizzBuzz bug.",
            },
            {
                "n": 52, "title": "Body Weight Category", "d": "e",
                "q": "<p>Read weight (kg) and height (m), work out the BMI, and print the category: below 18.5 = Underweight, 18.5–24.9 = Normal, 25–29.9 = Overweight, 30+ = Obese.</p><p><b>Example:</b> <code>85 1.75</code> → BMI 27.76, <code>Overweight</code></p>",
                "hint": None,
                "idea": """<p>First calculate the BMI exactly as in problem 17. Then sort it into a band with an <code>else if</code> chain, going up from the lowest band.</p>
<p>Use the <b>start</b> of the next band as the limit (<code>&lt; 25</code>, not <code>&lt;= 24.9</code>). Otherwise a BMI of 24.95 would fall into a gap between the bands.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double weight = sc.nextDouble();
        double height = sc.nextDouble();
        double bmi = weight / (height * height);

        String category;
        if (bmi < 18.5) {
            category = "Underweight";
        } else if (bmi < 25) {
            category = "Normal";
        } else if (bmi < 30) {
            category = "Overweight";
        } else {
            category = "Obese";
        }
        System.out.printf("BMI = %.2f%n", bmi);
        System.out.println("Category: " + category);
    }
}''',
                "stdin": "85 1.75\n",
                "cx": None,
                "key": None,
                "trap": "With decimals, bands like “18.5–24.9” leave gaps (24.95 fits nowhere). Use <code>&lt;</code> with the next band's start so every value lands somewhere.",
            },
            {
                "n": 53, "title": "Ticket Price Calculator", "d": "e",
                "q": "<p>Read an age and print the ticket price: under 5 = free, 5–12 = ₹50, 13–59 = ₹100, 60 and over = ₹60 (senior discount).</p><p><b>Example:</b> <code>65</code> → <code>Rs 60</code></p>",
                "hint": None,
                "idea": """<p>Four bands, so four branches. Go up from the youngest; each <code>else if</code> only needs an upper limit.</p>
<p>The book lists both “13–60” and “60+”, which overlap at exactly 60. Here, 60 counts as a senior, so the adult band is 13–59.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int age = sc.nextInt();
        int price;

        if (age < 0) {
            System.out.println("Invalid age");
            return;
        } else if (age < 5) {
            price = 0;
        } else if (age <= 12) {
            price = 50;
        } else if (age < 60) {
            price = 100;
        } else {
            price = 60;
        }
        System.out.println(price == 0 ? "Free entry" : "Ticket: Rs " + price);
    }
}''',
                "stdin": "65\n",
                "cx": None,
                "key": "When a problem's ranges overlap or leave gaps, decide where the boundary goes and say it clearly. Interviewers love to ask “what about exactly 60?”",
                "trap": None,
            },
            {
                "n": 54, "title": "Weekday or Weekend", "d": "e",
                "q": "<p>Read a day number (1 = Monday … 7 = Sunday). Days 6 and 7 are the weekend; 1–5 are weekdays. Anything else is invalid.</p><p><b>Example:</b> <code>6</code> → <code>Weekend</code></p>",
                "hint": None,
                "idea": "<p>Check for invalid input first (less than 1 or more than 7). Then one condition is enough: <code>day == 6 || day == 7</code> means weekend, and everything else left is a weekday.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int day = sc.nextInt();

        if (day < 1 || day > 7) {
            System.out.println("Invalid day");
        } else if (day == 6 || day == 7) {
            System.out.println("Weekend");
        } else {
            System.out.println("Weekday");
        }
    }
}''',
                "stdin": "6\n",
                "cx": None,
                "key": "<code>||</code> (OR) is true if <b>at least one</b> side is true. <code>&amp;&amp;</code> (AND) needs <b>both</b>.",
                "trap": "<code>day == 6 || 7</code> does not compile in Java. Repeat the variable: <code>day == 6 || day == 7</code>.",
            },
            {
                "n": 55, "title": "Internet Bill", "d": "m",
                "q": "<p>Read the data used in MB. Under 150 MB = ₹500 flat. 150–250 MB = ₹500 + ₹1 for every MB above 150. Over 250 MB = ₹1000 flat.</p><p><b>Example:</b> <code>200</code> MB → 500 + 50 = <code>Rs 550</code></p>",
                "hint": None,
                "idea": """<p>Three bands, three branches. The middle band is the only one with a calculation: the extra MB is <code>usage − 150</code>, charged at ₹1 each, on top of the ₹500 base.</p>
<p>Read the boundaries carefully: “under 150” means <code>&lt; 150</code>, and “150–250” includes 250, so it is <code>&lt;= 250</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int mb = sc.nextInt();
        int bill;

        if (mb < 150) {
            bill = 500;
        } else if (mb <= 250) {
            bill = 500 + (mb - 150);   // Rs 1 per extra MB
        } else {
            bill = 1000;
        }
        System.out.println("Data used: " + mb + " MB");
        System.out.println("Bill: Rs " + bill);
    }
}''',
                "stdin": "200\n",
                "cx": None,
                "key": "Always test the boundary values: 149, 150, 250 and 251. That's where most if-else bugs hide.",
                "trap": "Here 250 MB costs ₹600 but 251 MB jumps to ₹1000. Real pricing rules can be odd; code them exactly as given, and test the edges.",
            },
        ]},
    ],
    "concepts": [
        "<code>if</code>, <code>else</code>, <code>else if</code>",
        "<code>switch</code>, <code>case</code>, <code>default</code>, <code>break</code> and fall-through",
        "Comparison operators: <code>==</code>, <code>!=</code>, <code>&lt;</code>, <code>&gt;</code>, <code>&lt;=</code>, <code>&gt;=</code>",
        "Logical operators: <code>&amp;&amp;</code> (AND), <code>||</code> (OR), <code>!</code> (NOT)",
        "Nested conditions (an if inside an if) and the ternary operator <code>? :</code>",
        "String comparison with <code>.equals()</code> and <code>.equalsIgnoreCase()</code>",
    ],
    "tip": None,
}
