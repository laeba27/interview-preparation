def tbl(head, rows):
    """Small row-formula table for the 'idea' text."""
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>" for row in rows)
    return f'<div style="overflow-x:auto"><table><tr>{h}</tr>{r}</table></div>'


LEVEL = {
    "key": "l4",
    "tab": "L4",
    "title": "Pattern Printing",
    "heading": "Level 4 — Pattern Printing",
    "time": "4–5 days",
    "intro": "Pattern problems look simple, but they train nested-loop thinking better than almost anything else. Once you can print any pattern without help, arrays and matrices feel easy. For each pattern, work out the row/column rule <b>before</b> you write code.",
    "parts": [
        {"title": "Part A — Basic Patterns",
         "intro": """<b>How to approach any pattern.</b> <b>Step 1:</b> draw the pattern on paper and number each row from 1.
<b>Step 2:</b> find the rule: how many characters are in row <code>i</code>, and where do the spaces go?
<b>Step 3:</b> write the outer loop for rows and the inner loop(s) for columns. Test with N = 4.""",
         "problems": [
            {
                "n": 91, "title": "Right Triangle (Stars)", "d": "e",
                "q": "<p>Read N and print a right triangle of stars. Row <code>i</code> has <code>i</code> stars.</p><p><b>Example:</b> N = 4 → <code>*</code>, <code>**</code>, <code>***</code>, <code>****</code></p>",
                "hint": None,
                "idea": """<p>Every pattern is a grid: the <b>outer loop</b> picks the row, the <b>inner loop</b> prints the characters in that row. After each row, <code>println()</code> moves to the next line.</p>
""" + tbl(["Row i", "Stars"], [[1, 1], [2, 2], [3, 3], [4, 4]]) + """
<p>Rule: row <code>i</code> prints <code>i</code> stars, so the inner loop runs from 1 to <code>i</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {          // one pass per row
            for (int j = 1; j <= i; j++) {      // i stars in row i
                System.out.print("*");
            }
            System.out.println();               // end of the row
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Outer loop = rows, inner loop = what goes in one row, <code>println()</code> after the inner loop. Every pattern in this level uses this shape.",
                "trap": "If you put <code>println()</code> inside the inner loop, every star goes on its own line.",
            },
            {
                "n": 92, "title": "Inverted Triangle", "d": "e",
                "q": "<p>Read N and print the triangle upside down: the longest row first.</p><p><b>Example:</b> N = 4 → <code>****</code>, <code>***</code>, <code>**</code>, <code>*</code></p>",
                "hint": None,
                "idea": tbl(["Row i", "Stars"], [[1, 4], [2, 3], [3, 2], [4, 1]]) + """
<p>Row 1 has N stars and each row has one less. Rule: row <code>i</code> prints <code>N − i + 1</code> stars.</p>
<p>Check it: row 1 → 4 − 1 + 1 = 4. Row 4 → 4 − 4 + 1 = 1. Both match.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n - i + 1; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Always test your rule on the <b>first</b> and <b>last</b> row. If both match, the rule is almost always right.",
                "trap": None,
            },
            {
                "n": 93, "title": "Number Triangle", "d": "e",
                "q": "<p>Read N. Row <code>i</code> prints the numbers <code>1 2 3 … i</code>.</p><p><b>Example:</b> N = 4 → <code>1</code>, <code>1 2</code>, <code>1 2 3</code>, <code>1 2 3 4</code></p>",
                "hint": None,
                "idea": """<p>Same shape as problem 91, but instead of a star, print the <b>column number</b> <code>j</code>.</p>
""" + tbl(["Row i", "Prints"], [[1, "1"], [2, "1 2"], [3, "1 2 3"], [4, "1 2 3 4"]]) + """
<p>The inner loop counter <code>j</code> already goes 1, 2, 3 … i, so just print it.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print(j + " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Print <code>j</code> (the column) for 1 2 3, and print <code>i</code> (the row) for 1, 2 2, 3 3 3. Choosing the right counter is half of number patterns.",
                "trap": None,
            },
            {
                "n": 94, "title": "Alphabet Triangle", "d": "e",
                "q": "<p>Read N. Row <code>i</code> prints the letters <code>A B C …</code> up to the i-th letter.</p><p><b>Example:</b> N = 4 → <code>A</code>, <code>A B</code>, <code>A B C</code>, <code>A B C D</code></p>",
                "hint": "<code>char c = 'A';</code> and <code>c + i</code> gives you the right letter.",
                "idea": """<p>Letters are stored as numbers: <code>'A'</code> is 65, <code>'B'</code> is 66, and so on. So <code>'A' + 1</code> is the code for <code>'B'</code>.</p>
""" + tbl(["Column j", "'A' + (j − 1)", "Letter"], [[1, "65", "A"], [2, "66", "B"], [3, "67", "C"], [4, "68", "D"]]) + """
<p>It's problem 93 again, but each number <code>j</code> is turned into a letter with <code>(char) ('A' + j - 1)</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                char letter = (char) ('A' + j - 1);
                System.out.print(letter + " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "<code>char + int</code> gives an <code>int</code>. Cast it back with <code>(char)</code> to get a letter.",
                "trap": "Without the cast, <code>System.out.print('A' + j - 1)</code> prints numbers like 65 66 67 instead of letters.",
            },
            {
                "n": 95, "title": "Pyramid", "d": "m",
                "q": "<p>Read N and print a centred pyramid of stars.</p><p><b>Example:</b> N = 4 → row 1 has 1 star in the middle, row 4 has 7 stars.</p>",
                "hint": None,
                "idea": """<p>Each row has two parts: <b>spaces</b> to push the stars to the middle, then the <b>stars</b>. Find a rule for each part.</p>
""" + tbl(["Row i", "Spaces", "Stars"], [[1, 3, 1], [2, 2, 3], [3, 1, 5], [4, 0, 7]]) + """
<ul>
<li>Spaces go down by 1 each row: <code>N − i</code>.</li>
<li>Stars go up by 2 each row (1, 3, 5, 7 — the odd numbers): <code>2i − 1</code>.</li>
</ul>
<p>So the row needs <b>two</b> inner loops, one after the other: first spaces, then stars.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= n - i; s++) {      // spaces: N - i
                System.out.print(" ");
            }
            for (int j = 1; j <= 2 * i - 1; j++) {  // stars: 2i - 1
                System.out.print("*");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Centred patterns = <b>spaces loop, then stars loop</b>, inside the same row. <code>2i − 1</code> is the formula for the odd numbers 1, 3, 5, 7…",
                "trap": None,
            },
            {
                "n": 96, "title": "Inverted Pyramid", "d": "m",
                "q": "<p>Read N and print the pyramid upside down: the widest row first, narrowing to a single star.</p>",
                "hint": None,
                "idea": tbl(["Row i", "Spaces", "Stars"], [[1, 0, 7], [2, 1, 5], [3, 2, 3], [4, 3, 1]]) + """
<ul>
<li>Spaces grow by 1: <code>i − 1</code>.</li>
<li>Stars shrink by 2, starting at <code>2N − 1</code>: <code>2(N − i) + 1</code>.</li>
</ul>
<p>Check row 4: spaces 4 − 1 = 3, stars 2(4 − 4) + 1 = 1. Correct.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= i - 1; s++) {
                System.out.print(" ");
            }
            for (int j = 1; j <= 2 * (n - i) + 1; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Another way: run the pyramid's row loop backwards, <code>for (int i = n; i &gt;= 1; i--)</code>, and keep its formulas. Same output.",
                "trap": None,
            },
            {
                "n": 97, "title": "Hollow Square", "d": "m",
                "q": "<p>Read N and print an N × N square where only the border is <code>*</code> and the inside is spaces.</p><p><b>Example:</b> N = 5 → a 5 × 5 frame of stars.</p>",
                "hint": "Print <code>*</code> if <code>row == 1 || row == N || col == 1 || col == N</code>.",
                "idea": """<p>Think of a picture frame: the edges are wood, the middle is empty. Visit every cell of the grid and ask one question: <b>"am I on an edge?"</b></p>
<ul>
<li>First row or last row → star.</li>
<li>First column or last column → star.</li>
<li>Anything else is inside → space.</li>
</ul>
<p>Here the inner loop always runs N times; an <code>if</code> decides what each cell shows.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int row = 1; row <= n; row++) {
            for (int col = 1; col <= n; col++) {
                if (row == 1 || row == n || col == 1 || col == n) {
                    System.out.print("*");
                } else {
                    System.out.print(" ");
                }
            }
            System.out.println();
        }
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Hollow shapes: loop over <b>every</b> cell and use an <code>if</code> to decide star or space. Count-based loops (problems 91–96) can't make holes.",
                "trap": "Forgetting the <code>else</code> that prints a space makes the right edge slide left into the middle.",
            },
            {
                "n": 98, "title": "Hollow Rectangle", "d": "m",
                "q": "<p>Read the number of rows M and columns N. Print an M × N rectangle with only the border as <code>*</code>.</p><p><b>Example:</b> M = 4, N = 7.</p>",
                "hint": None,
                "idea": """<p>Exactly problem 97, but the rows and columns now have different limits.</p>
<ul>
<li>Outer loop: <code>row</code> from 1 to <b>M</b>.</li>
<li>Inner loop: <code>col</code> from 1 to <b>N</b>.</li>
<li>Star if <code>row == 1 || row == M || col == 1 || col == N</code>.</li>
</ul>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int m = sc.nextInt();   // rows
        int n = sc.nextInt();   // columns

        for (int row = 1; row <= m; row++) {
            for (int col = 1; col <= n; col++) {
                boolean border = row == 1 || row == m || col == 1 || col == n;
                System.out.print(border ? "*" : " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4 7\n",
                "cx": ("O(m·n)", "O(1)"),
                "key": "Rows go with the <b>outer</b> loop, columns with the <b>inner</b> loop. Mixing up M and N here prints the rectangle on its side.",
                "trap": None,
            },
            {
                "n": 99, "title": "Right Triangle (Numbers)", "d": "m",
                "q": "<p>Read N. Print a right triangle where row <code>i</code> repeats the number <code>i</code>, <code>i</code> times. (The consecutive-numbers version is Floyd's triangle, problem 104.)</p><p><b>Example:</b> N = 4 → <code>1</code>, <code>2 2</code>, <code>3 3 3</code>, <code>4 4 4 4</code></p>",
                "hint": None,
                "idea": tbl(["Row i", "Prints"], [[1, "1"], [2, "2 2"], [3, "3 3 3"], [4, "4 4 4 4"]]) + """
<p>Same shape as problem 91. The only change: print the <b>row</b> counter <code>i</code> instead of a star. The inner loop still runs <code>i</code> times.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print(i + " ");   // the row number, not the column
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Compare with problem 93: printing <code>j</code> gives 1 2 3, printing <code>i</code> gives 3 3 3.",
                "trap": None,
            },
            {
                "n": 100, "title": "Left Triangle", "d": "m",
                "q": "<p>Read N and print a right-aligned triangle: the stars line up on the right side.</p><p><b>Example:</b> N = 4 → <code>&nbsp;&nbsp;&nbsp;*</code>, <code>&nbsp;&nbsp;**</code>, <code>&nbsp;***</code>, <code>****</code></p>",
                "hint": "Row <code>i</code>: print <code>N − i</code> spaces, then <code>i</code> stars.",
                "idea": tbl(["Row i", "Spaces", "Stars"], [[1, 3, 1], [2, 2, 2], [3, 1, 3], [4, 0, 4]]) + """
<p>Every row is exactly N characters wide: <code>(N − i)</code> spaces + <code>i</code> stars = N. The spaces push the stars to the right edge.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= n - i; s++) {
                System.out.print(" ");
            }
            for (int j = 1; j <= i; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Right alignment = fill each row up to a fixed width with spaces first.",
                "trap": None,
            },
            {
                "n": 101, "title": "Diamond", "d": "h",
                "q": "<p>Read N and print a full diamond: a pyramid of N rows on top, and an inverted pyramid below it.</p><p><b>Example:</b> N = 4 → 7 rows, widest row (7 stars) in the middle.</p>",
                "hint": None,
                "idea": """<p>Break the big shape into shapes you already know: the <b>top half</b> is the pyramid from problem 95, and the <b>bottom half</b> is the same pyramid printed backwards, <b>without</b> repeating the middle row.</p>
""" + tbl(["Row", "i", "Spaces (N − i)", "Stars (2i − 1)"],
          [["1", 1, 3, 1], ["2", 2, 2, 3], ["3", 3, 1, 5], ["4 (middle)", 4, 0, 7], ["5", 3, 1, 5], ["6", 2, 2, 3], ["7", 1, 3, 1]]) + """
<ol>
<li>Top: <code>i</code> goes 1 → N.</li>
<li>Bottom: <code>i</code> goes N − 1 → 1, with the very same two formulas.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {          // top half, including the middle
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= 2 * i - 1; j++) System.out.print("*");
            System.out.println();
        }
        for (int i = n - 1; i >= 1; i--) {      // bottom half, middle not repeated
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= 2 * i - 1; j++) System.out.print("*");
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Hard patterns are two easy patterns glued together. Split the shape at its widest row.",
                "trap": "Starting the bottom loop at <code>i = n</code> prints the widest row twice.",
            },
            {
                "n": 102, "title": "Butterfly Pattern", "d": "h",
                "q": "<p>Read N and print a butterfly: two triangles pointing outward with a gap between them, then the same mirrored below.</p><p><b>Example:</b> N = 4 → 8 rows, each 8 characters wide.</p>",
                "hint": None,
                "idea": """<p>Look at one row of the top half. It has three parts: <b>left stars</b>, a <b>gap</b>, <b>right stars</b>. The total width is always 2N.</p>
""" + tbl(["Row i", "Left stars", "Gap (spaces)", "Right stars"], [[1, 1, 6, 1], [2, 2, 4, 2], [3, 3, 2, 3], [4, 4, 0, 4]]) + """
<ul>
<li>Left and right: <code>i</code> stars each.</li>
<li>Gap: whatever is left of 2N, which is <code>2(N − i)</code>.</li>
</ul>
<p>The bottom half is the same rows with <code>i</code> going from N back down to 1.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {          // top wings
            for (int j = 1; j <= i; j++) System.out.print("*");
            for (int s = 1; s <= 2 * (n - i); s++) System.out.print(" ");
            for (int j = 1; j <= i; j++) System.out.print("*");
            System.out.println();
        }
        for (int i = n; i >= 1; i--) {          // bottom wings
            for (int j = 1; j <= i; j++) System.out.print("*");
            for (int s = 1; s <= 2 * (n - i); s++) System.out.print(" ");
            for (int j = 1; j <= i; j++) System.out.print("*");
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "When a row has several parts, write one loop per part and make sure the parts add up to the full width.",
                "trap": None,
            },
            {
                "n": 103, "title": "Pascal's Triangle", "d": "h",
                "q": "<p>Read N and print the first N rows of Pascal's triangle. Every number is the sum of the two numbers just above it, and every row starts and ends with 1.</p><p><b>Example:</b> N = 5 → last row <code>1 4 6 4 1</code></p>",
                "hint": "Each value = left parent + right parent. First build it as a 2D array, then print.",
                "idea": """<p>Each row is built from the row above it, so store the rows in a <b>2D array</b> (row <code>i</code> has <code>i + 1</code> numbers; rows count from 0).</p>
<ol>
<li>The first and last number of every row is 1.</li>
<li>Every other number: <code>t[i][j] = t[i-1][j-1] + t[i-1][j]</code> — the two numbers above it.</li>
<li>To print it centred, put <code>N − i − 1</code> spaces before row <code>i</code>, and a space after each number.</li>
</ol>""" + tbl(["Row i", "Leading spaces", "Numbers"], [[0, 4, "1"], [1, 3, "1 1"], [2, 2, "1 2 1"], [3, 1, "1 3 3 1"], [4, 0, "1 4 6 4 1"]]),
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        int[][] t = new int[n][];
        for (int i = 0; i < n; i++) {
            t[i] = new int[i + 1];                    // row i has i + 1 numbers
            t[i][0] = 1;
            t[i][i] = 1;
            for (int j = 1; j < i; j++) {
                t[i][j] = t[i - 1][j - 1] + t[i - 1][j];
            }
        }

        for (int i = 0; i < n; i++) {
            for (int s = 0; s < n - i - 1; s++) System.out.print(" ");
            for (int j = 0; j <= i; j++) System.out.print(t[i][j] + " ");
            System.out.println();
        }
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n²)", "O(n²)"),
                "key": "A 2D array can be <b>jagged</b>: each row can have its own length (<code>new int[n][]</code>, then <code>t[i] = new int[i + 1]</code>).",
                "trap": "From about N = 6 the numbers get two digits (10, 15, 20…) and the centring goes slightly crooked. That's fine for practice; use <code>printf</code> with a fixed width if you want it perfect.",
            },
            {
                "n": 104, "title": "Floyd's Triangle", "d": "m",
                "q": "<p>Read N. Fill a right triangle with consecutive numbers: row 1 has <code>1</code>, row 2 has <code>2 3</code>, row 3 has <code>4 5 6</code>, and so on.</p>",
                "hint": None,
                "idea": """<p>The shape is the right triangle from problem 91 (row <code>i</code> has <code>i</code> items). The new part is the <b>counter</b> that keeps going across rows.</p>
<ol>
<li>Make <code>int num = 1</code> <b>before</b> the loops.</li>
<li>Each time you print a cell, print <code>num</code> and then add 1 to it.</li>
<li>Because <code>num</code> lives outside the loops, it never resets between rows.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        int num = 1;                          // keeps counting across all rows
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print(num + " ");
                num++;
            }
            System.out.println();
        }
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "A variable declared <b>outside</b> the loops keeps its value across rows. One declared <b>inside</b> starts fresh every row.",
                "trap": "Declaring <code>num</code> inside the outer loop restarts every row at 1 and gives problem 93's pattern instead.",
            },
            {
                "n": 105, "title": "Number Pyramid", "d": "h",
                "q": "<p>Read N. Print a centred pyramid where row <code>i</code> counts up from 1 to <code>i</code> and back down to 1.</p><p><b>Example:</b> row 3 is <code>1 2 3 2 1</code></p>",
                "hint": None,
                "idea": """<p>Each row has three parts: <b>spaces</b>, numbers going <b>up</b>, numbers going <b>down</b>.</p>
""" + tbl(["Row i", "Spaces", "Up", "Down"], [[1, 6, "1", "—"], [2, 4, "1 2", "1"], [3, 2, "1 2 3", "2 1"], [4, 0, "1 2 3 4", "3 2 1"]]) + """
<ul>
<li>Every number is printed with a space after it, so it takes <b>2</b> characters. That's why the spaces drop by 2 per row: <code>2(N − i)</code>.</li>
<li>Up: <code>j</code> from 1 to <code>i</code>.</li>
<li>Down: <code>j</code> from <code>i − 1</code> to 1 (the peak <code>i</code> is not printed twice).</li>
</ul>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= 2 * (n - i); s++) System.out.print(" ");
            for (int j = 1; j <= i; j++) System.out.print(j + " ");      // going up
            for (int j = i - 1; j >= 1; j--) System.out.print(j + " ");  // coming down
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "If each item is printed as 2 characters (<code>\"1 \"</code>), the leading spaces must also step by 2 to keep it centred.",
                "trap": "Starting the down loop at <code>j = i</code> prints the peak twice: <code>1 2 3 3 2 1</code>.",
            },
        ]},
        {"title": "Part B — More Patterns", "problems": [
            {
                "n": 106, "title": "Hollow Diamond", "d": "h",
                "q": "<p>Read N and print a diamond (like problem 101) where only the border is <code>*</code>.</p>",
                "hint": None,
                "idea": """<p>Combine two ideas you already have: the <b>diamond's row widths</b> (problem 101) and the <b>"am I on the edge?"</b> check (problem 97).</p>
<p>Row <code>i</code> still has <code>N − i</code> spaces and a slot of width <code>2i − 1</code>. Inside that slot, only the <b>first</b> and <b>last</b> positions get a star.</p>
""" + tbl(["Row i", "Spaces", "Slot width", "Stars at positions"], [[1, 3, 1, "1"], [2, 2, 3, "1 and 3"], [3, 1, 5, "1 and 5"], [4, 0, 7, "1 and 7"]]) + """
<p>The bottom half uses the same rows with <code>i</code> going N − 1 down to 1.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = 1; i <= n; i++) {          // top half
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            int width = 2 * i - 1;
            for (int k = 1; k <= width; k++) {
                System.out.print(k == 1 || k == width ? "*" : " ");   // edges only
            }
            System.out.println();
        }
        for (int i = n - 1; i >= 1; i--) {      // bottom half
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            int width = 2 * i - 1;
            for (int k = 1; k <= width; k++) {
                System.out.print(k == 1 || k == width ? "*" : " ");   // edges only
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Hollow version of any shape = keep the solid shape's loops, and print a star only at the first and last position of each row.",
                "trap": None,
            },
            {
                "n": 107, "title": "Zigzag Pattern", "d": "m",
                "q": "<p>Read N (the width) and print a 3-row zigzag line of stars across N columns, like a wave: <code>/\\/\\/\\</code>.</p><p><b>Example:</b> N = 13.</p>",
                "hint": None,
                "idea": """<p>The book's description is loose; the classic version is a 3-row wave. Look at which columns get a star in each row (columns count from 1):</p>
""" + tbl(["Row r", "Star in columns", "Rule"], [[1, "3, 7, 11 …", "(r + c) % 4 == 0"], [2, "2, 4, 6, 8 …", "(r + c) % 4 == 0, or c % 4 == 0"], [3, "1, 5, 9, 13 …", "(r + c) % 4 == 0"]]) + """
<p>The wave repeats every 4 columns, so <code>% 4</code> describes it. The top and bottom rows are hit once per wave; the middle row is hit twice (going up and going down), which is why it has the extra rule.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int r = 1; r <= 3; r++) {
            for (int c = 1; c <= n; c++) {
                boolean star = (r + c) % 4 == 0 || (r == 2 && c % 4 == 0);
                System.out.print(star ? "*" : " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "13\n",
                "cx": ("O(n)", "O(1)"),
                "key": "When a pattern repeats every k columns, <code>% k</code> is usually the key to its rule.",
                "trap": None,
            },
            {
                "n": 108, "title": "Sandglass Pattern", "d": "h",
                "q": "<p>Read N and print a sandglass: an inverted pyramid on top and a pyramid below, touching at one centre star.</p><p><b>Example:</b> N = 4 → 7 rows: 7, 5, 3, 1, 3, 5, 7 stars.</p>",
                "hint": None,
                "idea": """<p>This is the diamond (problem 101) turned inside out: start wide, narrow to one star, then widen again.</p>
""" + tbl(["Row", "i", "Spaces (N − i)", "Stars (2i − 1)"],
          [["1", 4, 0, 7], ["2", 3, 1, 5], ["3", 2, 2, 3], ["4 (centre)", 1, 3, 1], ["5", 2, 2, 3], ["6", 3, 1, 5], ["7", 4, 0, 7]]) + """
<ol>
<li>Top: <code>i</code> goes N → 1, using the pyramid formulas.</li>
<li>Bottom: <code>i</code> goes 2 → N (start at 2 so the centre star is not printed twice).</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int i = n; i >= 1; i--) {          // narrowing top
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= 2 * i - 1; j++) System.out.print("*");
            System.out.println();
        }
        for (int i = 2; i <= n; i++) {          // widening bottom
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= 2 * i - 1; j++) System.out.print("*");
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Diamond and sandglass use the same row formula. Only the order of <code>i</code> changes: both halves use the same two inner loops.",
                "trap": None,
            },
            {
                "n": 109, "title": "Right Triangle (Reversed Numbers)", "d": "h",
                "q": "<p>Read N. Row 1 prints <code>N</code>, row 2 prints <code>N−1 N</code>, row 3 prints <code>N−2 N−1 N</code>, and so on. Numbers go up left to right, and each row starts one lower.</p><p><b>Example:</b> N = 4 → <code>4</code>, <code>3 4</code>, <code>2 3 4</code>, <code>1 2 3 4</code></p>",
                "hint": None,
                "idea": """<p>Every row <b>ends</b> at N. Only the starting number changes.</p>
""" + tbl(["Row r", "Starts at", "Ends at", "Prints"], [[1, 4, 4, "4"], [2, 3, 4, "3 4"], [3, 2, 4, "2 3 4"], [4, 1, 4, "1 2 3 4"]]) + """
<p>Start of row <code>r</code> = <code>N − r + 1</code>. So the inner loop runs <code>k</code> from <code>N − r + 1</code> up to <code>N</code> and prints <code>k</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        for (int r = 1; r <= n; r++) {
            for (int k = n - r + 1; k <= n; k++) {
                System.out.print(k + " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "4\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "The inner loop doesn't have to start at 1. Make its <b>start</b> depend on the row when the first value changes per row.",
                "trap": None,
            },
            {
                "n": 110, "title": "Cross / Plus Pattern", "d": "m",
                "q": "<p>Read an odd number N. Print a <code>+</code> shape in the centre of an N × N grid.</p><p><b>Example:</b> N = 5 → the middle row is 5 stars, and the middle column has a star in every row.</p>",
                "hint": "Print <code>*</code> if <code>row == N/2</code> or <code>col == N/2</code>.",
                "idea": """<p>Like the hollow square, visit every cell and ask a question. Here the question is: <b>"am I on the middle row or the middle column?"</b></p>
<p>Count rows and columns from <b>0</b> here. Then for N = 5 the middle is <code>5 / 2 = 2</code> (int division), which is exactly the centre index (0, 1, <b>2</b>, 3, 4).</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int mid = n / 2;

        for (int row = 0; row < n; row++) {
            for (int col = 0; col < n; col++) {
                System.out.print(row == mid || col == mid ? "*" : " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "5\n",
                "cx": ("O(n²)", "O(1)"),
                "key": "Change the condition and the same grid loop draws other shapes: <code>row == col</code> is a diagonal, <code>row == col || row + col == n - 1</code> is an X.",
                "trap": "With an even N there is no single middle row, so the plus looks off-centre. That's why the book asks for odd N.",
            },
        ]},
    ],
    "concepts": [
        "Nested <code>for</code> loops",
        "Outer loop = rows, inner loop = columns",
        "Spaces before stars (alignment)",
        "Character arithmetic (<code>char + int</code>, then cast back with <code>(char)</code>)",
        "Pattern decomposition — find the formula before coding",
    ],
    "tip": ("tip", "The golden rule of patterns: how many in row 1? How many in row 2? Find the formula, then code. Never trial-and-error your way through."),
}
