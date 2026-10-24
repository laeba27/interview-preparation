LEVEL = {
    "key": "l1",
    "tab": "L1",
    "title": "Input, Output & Variables",
    "heading": "Level 1 — Input, Output & Variables",
    "time": "3–4 days",
    "intro": "The goal is zero friction with Java syntax. By the end you should type a Java program without thinking about where <code>Scanner</code> goes, what to import, or how to format output.",
    "parts": [
        {"title": "Part A — Core Basics", "problems": [
            {
                "n": 1, "title": "Hello World", "d": "e",
                "q": "<p>Print <code>Hello, World!</code> to the console.</p>",
                "hint": None,
                "idea": """<p>Every Java program starts running from the <code>main</code> method. <code>System.out.println</code> prints text and then moves to a new line.</p>
<ol>
<li>Make a class called <code>Main</code>.</li>
<li>Inside it, write the <code>main</code> method.</li>
<li>Print the text inside double quotes.</li>
</ol>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}''',
                "stdin": "",
                "cx": None,
                "key": "Learn this skeleton by heart: <code>public class Main { public static void main(String[] args) { ... } }</code>. Every program in this book starts from it.",
                "trap": "Java is case-sensitive. <code>system.out.println</code> or <code>String[] Args</code> in the wrong case will not compile. Every statement ends with <code>;</code>.",
            },
            {
                "n": 2, "title": "Greet by Name", "d": "e",
                "q": "<p>Read a name from the user and print <code>Hello, &lt;Name&gt;!</code></p><p><b>Example:</b> input <code>Ada</code> → <code>Hello, Ada!</code></p>",
                "hint": "Import <code>java.util.Scanner</code>; create <code>Scanner sc = new Scanner(System.in);</code> then use <code>sc.next()</code> or <code>sc.nextLine()</code>.",
                "idea": """<p>A <b>Scanner</b> reads what the user types. Think of it as a pair of ears for your program.</p>
<ol>
<li>Import the Scanner class at the top of the file.</li>
<li>Create one Scanner that listens to <code>System.in</code> (the keyboard).</li>
<li>Read the name, then join it into the message with <code>+</code>.</li>
</ol>
<p><code>sc.next()</code> reads one word. <code>sc.nextLine()</code> reads the whole line, so it also works for full names like "Ada Lovelace".</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String name = sc.nextLine();
        System.out.println("Hello, " + name + "!");
    }
}''',
                "stdin": "Ada Lovelace\n",
                "cx": None,
                "key": "<code>next()</code> = one word. <code>nextLine()</code> = the whole line.",
                "trap": "If you read a number with <code>nextInt()</code> and then call <code>nextLine()</code>, you get an empty string: the Enter key after the number is still waiting. Call an extra <code>sc.nextLine()</code> to throw it away first.",
            },
            {
                "n": 3, "title": "Add Two Numbers", "d": "e",
                "q": "<p>Read two integers and print their sum.</p><p><b>Example:</b> <code>5 7</code> → <code>Sum = 12</code></p>",
                "hint": None,
                "idea": """<p>Read each number with <code>sc.nextInt()</code>, store them in <code>int</code> variables, and add them.</p>
<p>Put the sum in brackets when printing: <code>"Sum = " + (a + b)</code>. Without brackets, Java would join the text and the numbers one by one (see problem 23).</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int sum = a + b;
        System.out.println("Sum = " + sum);
    }
}''',
                "stdin": "5 7\n",
                "cx": None,
                "key": "<code>nextInt()</code> skips spaces and new lines, so the two numbers can be on one line or on two lines.",
                "trap": None,
            },
            {
                "n": 4, "title": "Average of Three", "d": "e",
                "q": "<p>Read three numbers and print their average as a decimal.</p><p><b>Example:</b> <code>4 5 7</code> → <code>5.333333333333333</code></p>",
                "hint": "Cast to double before dividing: <code>(double)(a + b + c) / 3</code>.",
                "idea": """<p>In Java, <b>int ÷ int gives an int</b>: the decimal part is cut off. <code>16 / 3</code> is <code>5</code>, not <code>5.33</code>.</p>
<p>So turn the sum into a <code>double</code> <b>before</b> dividing. Then Java does decimal division.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        double wrong = (a + b + c) / 3;          // int division happens first
        double avg = (double) (a + b + c) / 3;   // decimal division

        System.out.println("Wrong average: " + wrong);
        System.out.println("Average: " + avg);
    }
}''',
                "stdin": "4 5 7\n",
                "cx": None,
                "key": "To get a decimal answer, make at least one side of <code>/</code> a <code>double</code>: <code>(double) sum / 3</code> or <code>sum / 3.0</code>.",
                "trap": "<code>(double) ((a + b + c) / 3)</code> is still wrong: the brackets make the int division happen first, and only then is the cut-off result turned into a double.",
            },
            {
                "n": 5, "title": "Swap (With Third Variable)", "d": "e",
                "q": "<p>Read two integers, swap them using a temporary variable, and print both.</p><p><b>Example:</b> <code>a=3, b=8</code> → <code>a=8, b=3</code></p>",
                "hint": None,
                "idea": """<p>Think of two glasses: one with juice, one with milk. To swap them you need a third, empty glass.</p>
<ol>
<li>Pour <code>a</code> into <code>temp</code>.</li>
<li>Pour <code>b</code> into <code>a</code>.</li>
<li>Pour <code>temp</code> (the old <code>a</code>) into <code>b</code>.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        System.out.println("Before: a=" + a + ", b=" + b);

        int temp = a;
        a = b;
        b = temp;

        System.out.println("After:  a=" + a + ", b=" + b);
    }
}''',
                "stdin": "3 8\n",
                "cx": None,
                "key": "This is the safest swap. It works for every type, not just numbers, and it's the one you'll use inside sorting algorithms.",
                "trap": None,
            },
            {
                "n": 6, "title": "Swap (Without Third Variable)", "d": "e",
                "q": "<p>Swap two integers using arithmetic only: <code>a = a + b; b = a - b; a = a - b;</code></p>",
                "hint": None,
                "idea": """<p>Store the <b>total</b> in <code>a</code>. Then each original value can be recovered by taking the other one away from the total.</p>
<p>With a=3, b=8:</p>
<ol>
<li><code>a = a + b</code> → a = 11 (the total)</li>
<li><code>b = a - b</code> → b = 11 − 8 = 3 (old a)</li>
<li><code>a = a - b</code> → a = 11 − 3 = 8 (old b)</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        System.out.println("Before: a=" + a + ", b=" + b);

        a = a + b;   // a holds the total
        b = a - b;   // total - old b = old a
        a = a - b;   // total - old a = old b

        System.out.println("After:  a=" + a + ", b=" + b);
    }
}''',
                "stdin": "3 8\n",
                "cx": None,
                "key": "Another trick with the same idea uses XOR: <code>a ^= b; b ^= a; a ^= b;</code>",
                "trap": "<code>a + b</code> can overflow if both numbers are very large. In real code, use the temp-variable swap. This version is an interview puzzle.",
            },
            {
                "n": 7, "title": "Celsius to Fahrenheit", "d": "e",
                "q": "<p>Read a temperature in Celsius and print it in Fahrenheit. Formula: <code>F = C × 9/5 + 32</code>.</p><p><b>Example:</b> <code>37</code> → <code>98.6</code></p>",
                "hint": None,
                "idea": """<p>Just type the formula, but watch the division. In Java, <code>9 / 5</code> is <code>1</code> (int division), which gives wrong answers.</p>
<p>Write <code>9.0 / 5</code> so Java uses decimals, and store C and F as <code>double</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double c = sc.nextDouble();
        double f = c * 9.0 / 5 + 32;
        System.out.println(c + " C = " + f + " F");
    }
}''',
                "stdin": "37\n",
                "cx": None,
                "key": "<code>9 / 5</code> is 1, but <code>9.0 / 5</code> is 1.8. One <code>.0</code> changes the answer.",
                "trap": None,
            },
            {
                "n": 8, "title": "Fahrenheit to Celsius", "d": "e",
                "q": "<p>Read Fahrenheit and print Celsius. Formula: <code>C = (F − 32) × 5/9</code>. Check that it undoes problem 7.</p><p><b>Example:</b> <code>98.6</code> → <code>37.0</code></p>",
                "hint": None,
                "idea": """<p>This is problem 7 run backwards: first take away 32, then multiply by 5/9.</p>
<p>To check it is the inverse, convert F to C, then convert the result back to F. You should get the starting value again.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double f = sc.nextDouble();
        double c = (f - 32) * 5.0 / 9;
        System.out.printf("%.1f F = %.1f C%n", f, c);

        double back = c * 9.0 / 5 + 32;          // formula from problem 7
        System.out.printf("Back to F: %.1f%n", back);
    }
}''',
                "stdin": "98.6\n",
                "cx": None,
                "key": "<code>printf(\"%.1f\", x)</code> prints a double with 1 decimal place. It hides tiny float errors like <code>36.99999999</code>.",
                "trap": "The brackets matter: <code>f - 32 * 5.0 / 9</code> would do the multiplication first.",
            },
            {
                "n": 9, "title": "Square and Cube", "d": "e",
                "q": "<p>Read a number and print its square (<code>n × n</code>) and cube (<code>n × n × n</code>).</p><p><b>Example:</b> <code>4</code> → square 16, cube 64</p>",
                "hint": None,
                "idea": "<p>Multiply the number by itself: twice for the square, three times for the cube. Use <code>long</code> for the cube, because it grows fast: the cube of 2,000 is already 8 billion, which is too big for an <code>int</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long n = sc.nextLong();
        long square = n * n;
        long cube = n * n * n;
        System.out.println("Square = " + square);
        System.out.println("Cube = " + cube);
    }
}''',
                "stdin": "4\n",
                "cx": None,
                "key": "An <code>int</code> holds up to about 2.1 billion. A <code>long</code> holds up to about 9.2 × 10<sup>18</sup>.",
                "trap": "Overflow is silent. If an <code>int</code> gets too big, Java does not complain; it just wraps around to a wrong (often negative) number.",
            },
            {
                "n": 10, "title": "Simple Interest", "d": "e",
                "q": "<p>Read principal P, rate R (% per year) and time T (years). Print <code>SI = P × R × T / 100</code>.</p><p><b>Example:</b> <code>10000 5 2</code> → <code>1000.0</code></p>",
                "hint": None,
                "idea": "<p>Read the three values as <code>double</code> (rates are often decimals like 7.5), then type the formula.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double p = sc.nextDouble();
        double r = sc.nextDouble();
        double t = sc.nextDouble();
        double si = p * r * t / 100;
        System.out.println("Simple Interest = " + si);
        System.out.println("Total Amount = " + (p + si));
    }
}''',
                "stdin": "10000 5 2\n",
                "cx": None,
                "key": None,
                "trap": None,
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 11, "title": "Area of Rectangle", "d": "e",
                "q": "<p>Read length and width. Print the area and the perimeter.</p><p><b>Example:</b> <code>5 3</code> → area 15, perimeter 16</p>",
                "hint": None,
                "idea": "<p>Area is the space inside: <code>length × width</code>. Perimeter is the distance around the edge: <code>2 × (length + width)</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double length = sc.nextDouble();
        double width = sc.nextDouble();
        System.out.println("Area = " + (length * width));
        System.out.println("Perimeter = " + (2 * (length + width)));
    }
}''',
                "stdin": "5 3\n",
                "cx": None,
                "key": None,
                "trap": None,
            },
            {
                "n": 12, "title": "Area of Circle", "d": "e",
                "q": "<p>Read the radius. Print the area (<code>π × r²</code>) and circumference (<code>2 × π × r</code>). Use <code>Math.PI</code>.</p>",
                "hint": None,
                "idea": "<p>Java already stores π for you as <code>Math.PI</code> (3.14159…), which is more accurate than typing 3.14. Square the radius with <code>r * r</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double r = sc.nextDouble();
        double area = Math.PI * r * r;
        double circumference = 2 * Math.PI * r;
        System.out.printf("Area = %.2f%n", area);
        System.out.printf("Circumference = %.2f%n", circumference);
    }
}''',
                "stdin": "7\n",
                "cx": None,
                "key": "<code>r * r</code> is faster and clearer than <code>Math.pow(r, 2)</code> for a square.",
                "trap": None,
            },
            {
                "n": 13, "title": "Area of Triangle", "d": "e",
                "q": "<p>Read base and height. Print <code>area = 0.5 × base × height</code>.</p>",
                "hint": None,
                "idea": "<p>A triangle is half of a rectangle with the same base and height, so its area is half of <code>base × height</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double base = sc.nextDouble();
        double height = sc.nextDouble();
        double area = 0.5 * base * height;
        System.out.println("Area = " + area);
    }
}''',
                "stdin": "10 5\n",
                "cx": None,
                "key": None,
                "trap": "<code>1 / 2 * base * height</code> gives 0, because <code>1 / 2</code> is int division. Use <code>0.5</code> or <code>1.0 / 2</code>.",
            },
            {
                "n": 14, "title": "Hypotenuse", "d": "e",
                "q": "<p>Read the two shorter sides of a right triangle and find the longest side (the hypotenuse). Use <code>Math.sqrt()</code> and <code>Math.pow()</code>.</p><p><b>Example:</b> <code>3 4</code> → <code>5.0</code></p>",
                "hint": None,
                "idea": "<p>Pythagoras: <code>c² = a² + b²</code>, so <code>c = √(a² + b²)</code>. <code>Math.pow(a, 2)</code> squares a, and <code>Math.sqrt</code> takes the square root.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double a = sc.nextDouble();
        double b = sc.nextDouble();
        double c = Math.sqrt(Math.pow(a, 2) + Math.pow(b, 2));
        System.out.println("Hypotenuse = " + c);
    }
}''',
                "stdin": "3 4\n",
                "cx": None,
                "key": "<code>Math.pow</code> and <code>Math.sqrt</code> always return a <code>double</code>. Java also has <code>Math.hypot(a, b)</code>, which does exactly this.",
                "trap": None,
            },
            {
                "n": 15, "title": "Distance Between Two Points", "d": "e",
                "q": "<p>Read two points (x1, y1) and (x2, y2). Print the straight-line (Euclidean) distance between them.</p><p><b>Example:</b> (1, 2) and (4, 6) → <code>5.0</code></p>",
                "hint": None,
                "idea": "<p>This is problem 14 in disguise. The horizontal gap <code>dx = x2 − x1</code> and the vertical gap <code>dy = y2 − y1</code> are the two short sides of a right triangle. The distance is its hypotenuse: <code>√(dx² + dy²)</code>.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double x1 = sc.nextDouble(), y1 = sc.nextDouble();
        double x2 = sc.nextDouble(), y2 = sc.nextDouble();
        double dx = x2 - x1;
        double dy = y2 - y1;
        double distance = Math.sqrt(dx * dx + dy * dy);
        System.out.println("Distance = " + distance);
    }
}''',
                "stdin": "1 2\n4 6\n",
                "cx": None,
                "key": "Big problems are often small ones you have already solved. Spot the pattern (here: Pythagoras) before writing code.",
                "trap": None,
            },
            {
                "n": 16, "title": "Rupees to Coins", "d": "m",
                "q": "<p>Read an amount in rupees. Print how many 50, 20, 10, 5, 2 and 1 rupee coins make it up, using the biggest coins first.</p><p><b>Example:</b> <code>188</code> → 3×50, 1×20, 1×10, 1×5, 1×2, 1×1</p>",
                "hint": "Start with the largest coin: <code>coins = amount / 50</code>, <code>remainder = amount % 50</code>. Repeat for the next coin.",
                "idea": """<p>This is how a shopkeeper gives change: use as many big coins as possible, then move to the next size. This "take the biggest first" idea is called a <b>greedy</b> method.</p>
<ul>
<li><code>/</code> (int division) tells you <b>how many</b> coins fit.</li>
<li><code>%</code> (remainder) tells you <b>what is left</b> for the smaller coins.</li>
</ul>
<p>Keep the coin values in an array, so one loop handles every coin.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int amount = sc.nextInt();
        int[] coins = {50, 20, 10, 5, 2, 1};

        for (int coin : coins) {
            int count = amount / coin;   // how many of this coin fit
            amount = amount % coin;      // what is left over
            if (count > 0) {
                System.out.println(coin + " x " + count);
            }
        }
    }
}''',
                "stdin": "188\n",
                "cx": None,
                "key": "<code>/</code> and <code>%</code> work as a pair: <code>/</code> = how many whole times, <code>%</code> = what's left over.",
                "trap": "Greedy works for Indian coins, but not for every coin system. With coins {1, 3, 4} and amount 6, greedy gives 4+1+1 (3 coins), while 3+3 (2 coins) is better.",
            },
            {
                "n": 17, "title": "BMI Calculator", "d": "e",
                "q": "<p>Read weight (kg) and height (m). Print <code>BMI = weight / (height × height)</code>, rounded to 2 decimals.</p><p><b>Example:</b> <code>70 1.75</code> → <code>22.86</code></p>",
                "hint": None,
                "idea": "<p>Compute the formula with <code>double</code> values, then let <code>printf(\"%.2f\")</code> round the output to 2 decimal places.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double weight = sc.nextDouble();
        double height = sc.nextDouble();
        double bmi = weight / (height * height);
        System.out.printf("BMI = %.2f%n", bmi);

        double rounded = Math.round(bmi * 100) / 100.0;   // if you need the number itself
        System.out.println("Rounded value: " + rounded);
    }
}''',
                "stdin": "70 1.75\n",
                "cx": None,
                "key": "<code>printf(\"%.2f\")</code> rounds for <b>display</b>. <code>Math.round(x * 100) / 100.0</code> rounds the <b>value</b>.",
                "trap": "<code>Math.round(x * 100) / 100</code> (without <code>.0</code>) does int division and loses the decimals.",
            },
            {
                "n": 18, "title": "Speed, Distance, Time", "d": "e",
                "q": "<p>Given any two of speed, distance and time, compute the third. (The book says three programs; here one program asks which one you want.)</p><p><b>Example:</b> find time, distance 150 km, speed 60 km/h → <code>2.5 hours</code></p>",
                "hint": None,
                "idea": """<p>All three come from one formula: <code>distance = speed × time</code>. Rearrange it:</p>
<ul>
<li>speed = distance ÷ time</li>
<li>time = distance ÷ speed</li>
</ul>
<p>First read a letter that says which one to find (<code>s</code>, <code>d</code> or <code>t</code>), then the two known values. Use <code>if / else</code> to pick the formula.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        char choice = sc.next().charAt(0);

        if (choice == 's') {
            double distance = sc.nextDouble(), time = sc.nextDouble();
            System.out.println("Speed = " + distance / time + " km/h");
        } else if (choice == 'd') {
            double speed = sc.nextDouble(), time = sc.nextDouble();
            System.out.println("Distance = " + speed * time + " km");
        } else {
            double distance = sc.nextDouble(), speed = sc.nextDouble();
            System.out.println("Time = " + distance / speed + " hours");
        }
    }
}''',
                "stdin": "t\n150 60\n",
                "cx": None,
                "key": "Scanner has no <code>nextChar()</code>. Read a word and take its first letter: <code>sc.next().charAt(0)</code>.",
                "trap": None,
            },
            {
                "n": 19, "title": "Percentage Calculator", "d": "e",
                "q": "<p>Read marks obtained and total marks. Print the percentage and a grade: A (90+), B (80+), C (70+), D (60+), else F.</p><p><b>Example:</b> <code>412 500</code> → <code>82.40%</code>, grade B</p>",
                "hint": None,
                "idea": """<p>Percentage = <code>marks × 100 / total</code>. Use a <code>double</code> so 82.4 doesn't become 82.</p>
<p>For the grade, check from the <b>highest</b> band down. The first <code>if</code> that matches wins, so each later check only needs a lower limit.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double marks = sc.nextDouble();
        double total = sc.nextDouble();
        double percent = marks * 100 / total;

        char grade;
        if (percent >= 90) grade = 'A';
        else if (percent >= 80) grade = 'B';
        else if (percent >= 70) grade = 'C';
        else if (percent >= 60) grade = 'D';
        else grade = 'F';

        System.out.printf("Percentage = %.2f%%%n", percent);
        System.out.println("Grade = " + grade);
    }
}''',
                "stdin": "412 500\n",
                "cx": None,
                "key": "In <code>printf</code>, write <code>%%</code> to print a real <code>%</code> sign.",
                "trap": None,
            },
            {
                "n": 20, "title": "Electricity Bill", "d": "e",
                "q": "<p>Read units used and rate per unit. Bill = units × rate. Add 10% tax and print the final bill.</p><p><b>Example:</b> 250 units at ₹6.5 → bill 1625.00, tax 162.50, total 1787.50</p>",
                "hint": None,
                "idea": "<p>Work it out in small named steps: <code>bill</code>, then <code>tax = bill × 10 / 100</code>, then <code>total = bill + tax</code>. Named steps are easier to read and to check than one long formula.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int units = sc.nextInt();
        double rate = sc.nextDouble();

        double bill = units * rate;
        double tax = bill * 10 / 100;
        double total = bill + tax;

        System.out.printf("Bill  = %.2f%n", bill);
        System.out.printf("Tax   = %.2f%n", tax);
        System.out.printf("Total = %.2f%n", total);
    }
}''',
                "stdin": "250 6.5\n",
                "cx": None,
                "key": "Adding 10% is the same as multiplying by 1.10: <code>total = bill * 1.10</code>.",
                "trap": "Real billing software never uses <code>double</code> for money, because of tiny rounding errors. It uses <code>BigDecimal</code> or counts in paise (an <code>int</code> or <code>long</code>).",
            },
            {
                "n": 21, "title": "Type Casting Demo", "d": "e",
                "q": "<p>Declare <code>int i = 10; double d = 3.14;</code>. Show int → double and double → int conversions, and what data is lost.</p>",
                "hint": None,
                "idea": """<p>Think of pouring water between cups.</p>
<ul>
<li><b>int → double</b> (small cup into big cup): always safe, so Java does it automatically. This is <b>implicit</b> (widening) casting.</li>
<li><b>double → int</b> (big cup into small cup): some data may spill, so Java makes you say it on purpose with <code>(int)</code>. This is <b>explicit</b> (narrowing) casting. The decimal part is <b>cut off</b>, not rounded.</li>
</ul>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int i = 10;
        double d = 3.14;

        double fromInt = i;           // implicit: int -> double, nothing lost
        int fromDouble = (int) d;     // explicit: double -> int, .14 is lost

        System.out.println("int " + i + " -> double " + fromInt);
        System.out.println("double " + d + " -> int " + fromDouble);
        System.out.println("(int) 9.99 = " + (int) 9.99 + "  (cut off, not rounded)");
        System.out.println("(int) -9.99 = " + (int) -9.99);
        System.out.println("Math.round(9.99) = " + Math.round(9.99));

        char c = 'A';
        int code = c;                 // char -> int gives the character code
        System.out.println("'A' as int = " + code);
        System.out.println("(char) 66 = " + (char) 66);
    }
}''',
                "stdin": "",
                "cx": None,
                "key": "Widening order: <code>byte → short → int → long → float → double</code>. Going right is automatic. Going left needs a cast.",
                "trap": "<code>(int) 9.99</code> is 9, not 10. If you want rounding, use <code>Math.round()</code>.",
            },
            {
                "n": 22, "title": "Math Class Methods", "d": "e",
                "q": "<p>Print the results of <code>Math.abs(-7)</code>, <code>Math.max(4, 9)</code>, <code>Math.min(4, 9)</code>, <code>Math.pow(2, 8)</code> and <code>Math.sqrt(144)</code>.</p>",
                "hint": None,
                "idea": """<p>The <code>Math</code> class is a built-in toolbox. You don't need to import it or create it; call the methods directly on <code>Math</code>.</p>
<p>Notice the result types: <code>abs</code>, <code>max</code> and <code>min</code> keep the int type, but <code>pow</code> and <code>sqrt</code> always give a <code>double</code> (that is why you see <code>256.0</code>).</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        System.out.println("Math.abs(-7)    = " + Math.abs(-7));
        System.out.println("Math.max(4, 9)  = " + Math.max(4, 9));
        System.out.println("Math.min(4, 9)  = " + Math.min(4, 9));
        System.out.println("Math.pow(2, 8)  = " + Math.pow(2, 8));
        System.out.println("Math.sqrt(144)  = " + Math.sqrt(144));
        System.out.println("Math.ceil(4.2)  = " + Math.ceil(4.2));
        System.out.println("Math.floor(4.8) = " + Math.floor(4.8));
        System.out.println("Math.round(4.5) = " + Math.round(4.5));
    }
}''',
                "stdin": "",
                "cx": None,
                "key": "<code>ceil</code> rounds up, <code>floor</code> rounds down, <code>round</code> goes to the nearest whole number.",
                "trap": "To get an <code>int</code> from <code>Math.pow</code>, cast it: <code>(int) Math.pow(2, 8)</code>.",
            },
            {
                "n": 23, "title": "String + Number", "d": "e",
                "q": "<p>What is the difference between <code>System.out.println(\"Result: \" + 5 + 3)</code> and <code>System.out.println((5 + 3) + \" Result\")</code>? Explain.</p>",
                "hint": None,
                "idea": """<p>Java reads <code>+</code> from <b>left to right</b>. The rule:</p>
<ul>
<li>number + number = <b>addition</b></li>
<li>text + anything = <b>joining</b> (the number becomes text)</li>
</ul>
<p><code>"Result: " + 5</code> becomes the text <code>"Result: 5"</code>. Then <code>"Result: 5" + 3</code> is text + number, so it joins again: <code>"Result: 53"</code>.</p>
<p>In the second line, the brackets run first: <code>5 + 3 = 8</code>, then <code>8 + " Result"</code> joins to <code>"8 Result"</code>.</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        System.out.println("Result: " + 5 + 3);     // joins: Result: 53
        System.out.println((5 + 3) + " Result");    // adds first: 8 Result
        System.out.println(5 + 3 + " Result");      // left to right: 8 Result
        System.out.println("Result: " + (5 + 3));   // brackets fix it: Result: 8
        System.out.println('a' + 1);                // char + int = number: 98
        System.out.println("" + 'a' + 1);           // text first: a1
    }
}''',
                "stdin": "",
                "cx": None,
                "key": "Once Java has met a String in a <code>+</code> chain, everything after it is joined as text. Use brackets around any maths you want done first.",
                "trap": "<code>'a' + 1</code> is <code>98</code>, not <code>\"a1\"</code>: a <code>char</code> with single quotes is a number, not text.",
            },
            {
                "n": 24, "title": "Formatted Output with printf", "d": "m",
                "q": "<p>Print a table of 5 items: the name left-aligned in 15 characters, and the price right-aligned in 8 characters with 2 decimals.</p>",
                "hint": "Use <code>System.out.printf(\"%-15s %8.2f%n\", name, price);</code>",
                "idea": """<p><code>printf</code> uses <b>placeholders</b> that start with <code>%</code>. Each one is filled by the next value after the comma.</p>
<ul>
<li><code>%s</code> text, <code>%d</code> whole number, <code>%f</code> decimal, <code>%n</code> new line.</li>
<li>A number sets the <b>width</b>: <code>%8.2f</code> = 8 characters wide, 2 decimals, lined up on the right.</li>
<li>A minus lines up on the <b>left</b>: <code>%-15s</code>.</li>
</ul>
<p>Keep the names and prices in two arrays and loop over them.</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        String[] items = {"Notebook", "Pen", "Backpack", "Water Bottle", "Eraser"};
        double[] prices = {45.5, 10, 899.99, 249, 5.25};

        System.out.printf("%-15s %8s%n", "Item", "Price");
        System.out.println("------------------------");
        for (int i = 0; i < items.length; i++) {
            System.out.printf("%-15s %8.2f%n", items[i], prices[i]);
        }
    }
}''',
                "stdin": "",
                "cx": None,
                "key": "<code>String.format(...)</code> uses the same placeholders but returns the text instead of printing it.",
                "trap": "Use <code>%n</code>, not <code>\\n</code>, in <code>printf</code>. <code>%n</code> uses the right line ending for the operating system.",
            },
            {
                "n": 25, "title": "Compound Interest", "d": "m",
                "q": "<p>Read P, R and T. Print both simple interest and compound interest. <code>CI = P × (1 + R/100)<sup>T</sup> − P</code>. Use <code>Math.pow()</code>.</p><p><b>Example:</b> 10000, 10%, 3 years → SI 3000.00, CI 3310.00</p>",
                "hint": None,
                "idea": """<p>With <b>simple</b> interest, you earn interest only on the starting money. With <b>compound</b> interest, you also earn interest on last year's interest, so the money grows faster.</p>
<p>Each year the amount is multiplied by <code>(1 + R/100)</code>. After T years that is <code>(1 + R/100)<sup>T</sup></code>, which <code>Math.pow</code> calculates. Take P away to get just the interest.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double p = sc.nextDouble();
        double r = sc.nextDouble();
        double t = sc.nextDouble();

        double si = p * r * t / 100;
        double amount = p * Math.pow(1 + r / 100, t);
        double ci = amount - p;

        System.out.printf("Simple Interest   = %.2f%n", si);
        System.out.printf("Compound Interest = %.2f%n", ci);
        System.out.printf("Extra from compounding = %.2f%n", ci - si);
    }
}''',
                "stdin": "10000 10 3\n",
                "cx": None,
                "key": "Compound growth = multiply by the same factor every period: <code>start × factor<sup>periods</sup></code>.",
                "trap": "Write <code>r / 100</code> with <code>r</code> as a <code>double</code>. If <code>r</code> were an <code>int</code>, <code>10 / 100</code> would be 0 and CI would be 0.",
            },
        ]},
    ],
    "concepts": [
        "<code>Scanner</code> reading from <code>System.in</code>: <code>nextInt()</code>, <code>nextDouble()</code>, <code>next()</code>, <code>nextLine()</code>",
        "Variables and data types: <code>int</code>, <code>long</code>, <code>double</code>, <code>char</code>, <code>String</code>",
        "Arithmetic operators: <code>+ - * / %</code>, and int division",
        "<code>Math</code> class methods: <code>abs</code>, <code>max</code>, <code>min</code>, <code>pow</code>, <code>sqrt</code>, <code>round</code>, <code>PI</code>",
        "<code>System.out.println()</code>, <code>print()</code> and <code>printf()</code>",
        "Type casting: implicit (widening) and explicit (narrowing)",
    ],
    "tip": None,
}
