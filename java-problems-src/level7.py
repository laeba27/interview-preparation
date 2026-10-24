LEVEL = {
    "key": "l7",
    "tab": "L7",
    "title": "Strings",
    "heading": "Level 7 — Strings",
    "time": "5–7 days",
    "intro": "Strings appear in almost every interview. Java Strings are <b>immutable</b>: every change creates a new object. Know when to use <code>String</code> and when to use <code>StringBuilder</code>.",
    "parts": [
        {"title": "Part A — Core Problems", "problems": [
            {
                "n": 171, "title": "Print String", "d": "e",
                "q": "<p>Read a line of text and print it.</p><p><b>Example:</b> <code>Java is fun</code> → <code>You typed: Java is fun</code></p>",
                "hint": None,
                "idea": """<p>Use <code>sc.nextLine()</code> to read the <b>whole line</b>, including spaces. <code>sc.next()</code> would stop at the first space and give only <code>Java</code>.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("You typed: " + s);
    }
}''',
                "stdin": "Java is fun\n",
                "cx": ("O(n)", "O(n)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 172, "title": "Find Length", "d": "e",
                "q": "<p>Find the length of a string <b>without</b> calling <code>.length()</code> on it.</p><p><b>Example:</b> <code>hello world</code> → <code>11</code></p>",
                "hint": None,
                "idea": """<p>Count the characters yourself, like counting beads on a string one by one.</p>
<ol>
<li>Turn the string into a <code>char[]</code> with <code>toCharArray()</code>.</li>
<li>Walk through it with a for-each loop and add 1 for every character.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static int lengthOf(String s) {
        int count = 0;
        for (char c : s.toCharArray()) {
            count++;
        }
        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("My count: " + lengthOf(s));
        System.out.println("s.length(): " + s.length());
    }
}''',
                "stdin": "hello world\n",
                "cx": ("O(n)", "O(n)"),
                "key": "Strings use <code>s.length()</code> (a method, with brackets). Arrays use <code>arr.length</code> (a field, no brackets).",
                "trap": "Spaces are characters too. <code>\"hello world\"</code> has 11 characters, not 10.",
            },
            {
                "n": 173, "title": "Convert to Uppercase", "d": "m",
                "q": "<p>Convert a string to uppercase <b>without</b> <code>.toUpperCase()</code>.</p><p><b>Example:</b> <code>Hello World 123!</code> → <code>HELLO WORLD 123!</code></p>",
                "hint": None,
                "idea": """<p>Every character is stored as a number (its code). Lowercase and uppercase letters are exactly <b>32 apart</b>: <code>'a'</code> is 97 and <code>'A'</code> is 65.</p>
<ol>
<li>Turn the string into a <code>char[]</code> (strings can't be changed, arrays can).</li>
<li>For each character between <code>'a'</code> and <code>'z'</code>, subtract 32.</li>
<li>Leave everything else (capitals, digits, spaces, symbols) alone.</li>
<li>Turn the array back into a string with <code>new String(chars)</code>.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String toUpper(String s) {
        char[] chars = s.toCharArray();
        for (int i = 0; i < chars.length; i++) {
            if (chars[i] >= 'a' && chars[i] <= 'z') {
                chars[i] = (char) (chars[i] - 32);
            }
        }
        return new String(chars);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println(toUpper(s));
    }
}''',
                "stdin": "Hello World 123!\n",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>'a' - 'A'</code> is 32. You can write <code>chars[i] - ('a' - 'A')</code> instead of the magic number 32.",
                "trap": "Check the range first. Subtracting 32 from a digit or a space turns it into a strange symbol.",
            },
            {
                "n": 174, "title": "Convert to Lowercase", "d": "m",
                "q": "<p>Convert a string to lowercase <b>without</b> <code>.toLowerCase()</code>.</p><p><b>Example:</b> <code>HeLLo JAVA 21</code> → <code>hello java 21</code></p>",
                "hint": None,
                "idea": "<p>The mirror of problem 173: for each character between <code>'A'</code> and <code>'Z'</code>, <b>add</b> 32. Everything else stays the same.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String toLower(String s) {
        char[] chars = s.toCharArray();
        for (int i = 0; i < chars.length; i++) {
            if (chars[i] >= 'A' && chars[i] <= 'Z') {
                chars[i] = (char) (chars[i] + 32);
            }
        }
        return new String(chars);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println(toLower(s));
    }
}''',
                "stdin": "HeLLo JAVA 21\n",
                "cx": ("O(n)", "O(n)"),
                "key": None,
                "trap": "<code>chars[i] + 32</code> gives an <code>int</code>. You must cast it back: <code>(char) (chars[i] + 32)</code>.",
            },
            {
                "n": 175, "title": "Reverse String", "d": "e",
                "q": "<p>Reverse a string <b>without</b> <code>StringBuilder.reverse()</code>.</p><p><b>Example:</b> <code>hello</code> → <code>olleh</code></p>",
                "hint": None,
                "idea": """<p>Read the string from the <b>last</b> character to the first, and add each one to a new string as you go.</p>
<p>Use a <code>StringBuilder</code> to collect the characters. Adding to a <code>String</code> with <code>+</code> in a loop makes a brand-new string every time, which is slow.</p>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String reverse(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; i--) {
            sb.append(s.charAt(i));
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println(reverse(s));
    }
}''',
                "stdin": "hello\n",
                "cx": ("O(n)", "O(n)"),
                "key": "Last index of a string is <code>s.length() - 1</code>, the same rule as arrays.",
                "trap": None,
            },
            {
                "n": 176, "title": "Check Palindrome", "d": "e",
                "q": "<p>Check if a string reads the same forwards and backwards. Do it two ways: compare with its reverse, and with two pointers.</p><p><b>Example:</b> <code>madam</code> → yes, <code>hello</code> → no</p>",
                "hint": None,
                "idea": """<p><b>Way 1:</b> build the reverse (problem 175) and compare with <code>equals</code>.</p>
<p><b>Way 2 (two pointers):</b> put one finger on the first letter and one on the last. If they match, move both fingers inwards. If any pair doesn't match, it's not a palindrome. If the fingers meet, it is.</p>
<p>Way 2 is better: it needs no extra string, and it stops early at the first mismatch.</p>""",
                "code": r'''
public class Main {
    static boolean byReverse(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; i--) {
            sb.append(s.charAt(i));
        }
        return s.equals(sb.toString());
    }

    static boolean byTwoPointers(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) {
                return false;
            }
            left++;
            right--;
        }
        return true;
    }

    public static void main(String[] args) {
        String[] words = {"madam", "hello", "racecar", "abba", "a"};
        for (String w : words) {
            System.out.println(w + " -> " + byReverse(w) + " / " + byTwoPointers(w));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Two pointers from both ends is one of the most used patterns in string and array problems.",
                "trap": "Compare strings with <code>equals</code>, never <code>==</code> (see problem 183). Single characters (<code>char</code>) can use <code>==</code>.",
            },
            {
                "n": 177, "title": "Count Vowels", "d": "e",
                "q": "<p>Count the vowels (a, e, i, o, u) in a string, ignoring case.</p><p><b>Example:</b> <code>Hello World Programming</code> → <code>6</code></p>",
                "hint": None,
                "idea": """<ol>
<li>Go through each character.</li>
<li>Make it lowercase with <code>Character.toLowerCase(c)</code>, so <code>'A'</code> and <code>'a'</code> are treated the same.</li>
<li>If it is one of a, e, i, o, u, add 1 to the count.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static boolean isVowel(char c) {
        c = Character.toLowerCase(c);
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    static int countVowels(String s) {
        int count = 0;
        for (char c : s.toCharArray()) {
            if (isVowel(c)) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("Vowels: " + countVowels(s));
    }
}''',
                "stdin": "Hello World Programming\n",
                "cx": ("O(n)", "O(1)"),
                "key": "A small helper like <code>isVowel</code> keeps the main loop short, and you can reuse it in problems 178 and 198.",
                "trap": None,
            },
            {
                "n": 178, "title": "Count Consonants", "d": "e",
                "q": "<p>Count the consonants: letters that are not vowels.</p><p><b>Example:</b> <code>Hello World 123!</code> → <code>7</code> (H, l, l, W, r, l, d)</p>",
                "hint": None,
                "idea": """<p>A consonant must pass two checks:</p>
<ol>
<li>It is a <b>letter</b> (<code>Character.isLetter(c)</code>), so spaces, digits and symbols like <code>!</code> are skipped.</li>
<li>It is <b>not a vowel</b>.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static boolean isVowel(char c) {
        c = Character.toLowerCase(c);
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    static int countConsonants(String s) {
        int count = 0;
        for (char c : s.toCharArray()) {
            if (Character.isLetter(c) && !isVowel(c)) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("Consonants: " + countConsonants(s));
    }
}''',
                "stdin": "Hello World 123!\n",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "\"Not a vowel, not a space, not a digit\" (the book's wording) would still count <code>!</code> and <code>,</code> as consonants. Checking <code>isLetter</code> first is safer.",
            },
            {
                "n": 179, "title": "Count Digits in String", "d": "e",
                "q": "<p>Count how many characters are digits (0–9).</p><p><b>Example:</b> <code>My pin is 4821 and code 07</code> → <code>6</code></p>",
                "hint": None,
                "idea": "<p>Check each character with <code>c &gt;= '0' &amp;&amp; c &lt;= '9'</code>. Digit characters are stored in order, from <code>'0'</code> (48) to <code>'9'</code> (57), so a range check works. <code>Character.isDigit(c)</code> does the same thing.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static int countDigits(String s) {
        int count = 0;
        for (char c : s.toCharArray()) {
            if (c >= '0' && c <= '9') count++;
        }
        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("Digits: " + countDigits(s));
    }
}''',
                "stdin": "My pin is 4821 and code 07\n",
                "cx": ("O(n)", "O(1)"),
                "key": "To turn a digit character into its number, subtract <code>'0'</code>: <code>'7' - '0'</code> is <code>7</code>.",
                "trap": None,
            },
            {
                "n": 180, "title": "Count Spaces", "d": "e",
                "q": "<p>Count the space characters in a string.</p><p><b>Example:</b> <code>Java is fun to learn</code> → <code>4</code></p>",
                "hint": None,
                "idea": "<p>Go through the string and add 1 every time <code>c == ' '</code>. Note the <b>single quotes</b>: <code>' '</code> is one character, <code>\" \"</code> would be a String.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static int countSpaces(String s) {
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == ' ') count++;
        }
        return count;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println("Spaces: " + countSpaces(s));
    }
}''',
                "stdin": "Java is fun to learn\n",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>Character.isWhitespace(c)</code> also counts tabs and new lines.",
                "trap": None,
            },
            {
                "n": 181, "title": "Count Words", "d": "m",
                "q": "<p>Count the words in a sentence. Words may have several spaces between them, and spaces at the start or end.</p><p><b>Example:</b> <code>\"  Java   is  fun  \"</code> → <code>3</code></p>",
                "hint": r'Use <code>s.trim().split("\\s+")</code> to split on any amount of whitespace.',
                "idea": """<p>Counting spaces + 1 fails when there are extra spaces. Instead, cut the sentence into words and count the pieces.</p>
<ol>
<li><code>trim()</code> removes spaces at the start and end.</li>
<li><code>split("\\\\s+")</code> cuts at every group of one or more spaces. <code>\\s</code> means "any whitespace", <code>+</code> means "one or more".</li>
<li>The number of pieces is the number of words.</li>
</ol>
<p>One special case: an empty or all-space line has 0 words.</p>""",
                "code": r'''
public class Main {
    static int countWords(String s) {
        String t = s.trim();
        if (t.isEmpty()) return 0;
        return t.split("\\s+").length;
    }

    public static void main(String[] args) {
        String[] tests = {"  Java   is  fun  ", "Hello World", "one", "    "};
        for (String t : tests) {
            System.out.println("\"" + t + "\" -> " + countWords(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>split(\"\\\\s+\")</code> after <code>trim()</code> is the standard way to break a sentence into words.",
                "trap": "<code>\"   \".trim().split(\"\\\\s+\")</code> gives an array with one empty string, so its length is 1, not 0. Check for empty first.",
            },
            {
                "n": 182, "title": "Remove Spaces", "d": "m",
                "q": "<p>Remove all spaces from a string <b>without</b> <code>.replace()</code>.</p><p><b>Example:</b> <code>J a v a  is fun</code> → <code>Javaisfun</code></p>",
                "hint": None,
                "idea": "<p>Build a new string and copy only the characters that are <b>not</b> spaces. Like picking the stones out of a bowl of rice: keep everything except what you don't want.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String removeSpaces(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c != ' ') sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println(removeSpaces(s));
    }
}''',
                "stdin": "J a v a  is fun\n",
                "cx": ("O(n)", "O(n)"),
                "key": "\"Copy only what you want to keep\" solves a whole family of problems: remove spaces, vowels (198), digits, duplicates (189).",
                "trap": None,
            },
            {
                "n": 183, "title": "Compare Strings", "d": "e",
                "q": "<p>Show the difference between <code>==</code>, <code>.equals()</code> and <code>.equalsIgnoreCase()</code> with examples.</p>",
                "hint": None,
                "idea": """<ul>
<li><code>==</code> asks: <b>are these the same object in memory?</b></li>
<li><code>equals</code> asks: <b>do they contain the same characters?</b></li>
<li><code>equalsIgnoreCase</code> asks: <b>same characters, if we ignore capital letters?</b></li>
</ul>
<p>Java keeps one shared copy of each string written in quotes (the <b>string pool</b>). So <code>\"hello\" == \"hello\"</code> happens to be true: both names point to the same pooled object. But <code>new String(\"hello\")</code> forces a brand-new object, so <code>==</code> becomes false even though the text is the same.</p>
<p>Think of two printed copies of the same book. <code>equals</code> says "same story". <code>==</code> says "same physical copy".</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        String a = "hello";
        String b = "hello";               // same pooled object as a
        String c = new String("hello");   // a new object with the same text
        String d = "HELLO";

        System.out.println("a == b               : " + (a == b));
        System.out.println("a == c               : " + (a == c));
        System.out.println("a.equals(c)          : " + a.equals(c));
        System.out.println("a.equals(d)          : " + a.equals(d));
        System.out.println("a.equalsIgnoreCase(d): " + a.equalsIgnoreCase(d));
        System.out.println("a == c.intern()      : " + (a == c.intern()));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Always compare String <b>contents</b> with <code>equals</code>. Use <code>==</code> only for numbers, chars and booleans.",
                "trap": "<code>a == b</code> being true here is a side effect of the pool, not something to rely on. Strings read from <code>Scanner</code> are new objects, so <code>input == \"yes\"</code> is false even when the user typed yes.",
            },
            {
                "n": 184, "title": "Check Anagram", "d": "m",
                "q": "<p>Two strings are anagrams if they use the same letters the same number of times. Sort both and compare.</p><p><b>Example:</b> <code>listen</code> / <code>silent</code> → yes, <code>hello</code> / <code>world</code> → no</p>",
                "hint": None,
                "idea": """<p>If two words are made of the same letters, then putting the letters of each word in alphabetical order gives the <b>same result</b>. <code>listen</code> → <code>eilnst</code> and <code>silent</code> → <code>eilnst</code>.</p>
<ol>
<li>If the lengths differ, they can't be anagrams.</li>
<li>Make both lowercase, turn them into <code>char[]</code>, and sort with <code>Arrays.sort</code>.</li>
<li>Compare the arrays with <code>Arrays.equals</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static boolean isAnagram(String a, String b) {
        if (a.length() != b.length()) return false;
        char[] x = a.toLowerCase().toCharArray();
        char[] y = b.toLowerCase().toCharArray();
        Arrays.sort(x);
        Arrays.sort(y);
        return Arrays.equals(x, y);
    }

    public static void main(String[] args) {
        System.out.println("listen / silent: " + isAnagram("listen", "silent"));
        System.out.println("hello / world: " + isAnagram("hello", "world"));
        System.out.println("Triangle / Integral: " + isAnagram("Triangle", "Integral"));
    }
}''',
                "stdin": "",
                "cx": ("O(n log n)", "O(n)"),
                "key": "Faster way (used in DSA #229): count each letter in an <code>int[26]</code>, add for one word and subtract for the other. All zeros = anagram. That is O(n).",
                "trap": "Compare arrays with <code>Arrays.equals(x, y)</code>. <code>x.equals(y)</code> on arrays checks if they are the same object, like <code>==</code>.",
            },
            {
                "n": 185, "title": "Replace Characters", "d": "e",
                "q": "<p>Replace every <code>'a'</code> with <code>'*'</code> <b>without</b> <code>.replace()</code>. Use a <code>StringBuilder</code>.</p><p><b>Example:</b> <code>banana bread</code> → <code>b*n*n* bre*d</code></p>",
                "hint": None,
                "idea": "<p>Go through the string. For each character, add <code>'*'</code> if it is <code>'a'</code>, otherwise add the character itself.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String replaceChar(String s, char from, char to) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            sb.append(c == from ? to : c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        System.out.println(replaceChar(s, 'a', '*'));
    }
}''',
                "stdin": "banana bread\n",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>StringBuilder.setCharAt(i, c)</code> can also change one character in place.",
                "trap": None,
            },
            {
                "n": 186, "title": "First Occurrence", "d": "e",
                "q": "<p>Find the index of the first occurrence of a character <b>without</b> <code>.indexOf()</code>. Return -1 if it isn't there.</p><p><b>Example:</b> <code>programming</code>, <code>'m'</code> → <code>6</code></p>",
                "hint": None,
                "idea": "<p>Walk from the <b>start</b>. The moment you see the character, return its index. If the loop ends without finding it, return -1.</p>",
                "code": r'''
public class Main {
    static int firstIndex(String s, char target) {
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == target) return i;   // stop at the first match
        }
        return -1;
    }

    public static void main(String[] args) {
        String s = "programming";
        System.out.println("first 'm': " + firstIndex(s, 'm'));
        System.out.println("first 'g': " + firstIndex(s, 'g'));
        System.out.println("first 'z': " + firstIndex(s, 'z'));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "-1 is the usual Java answer for \"not found\", because no real index is negative.",
                "trap": None,
            },
            {
                "n": 187, "title": "Last Occurrence", "d": "e",
                "q": "<p>Find the index of the last occurrence of a character <b>without</b> <code>.lastIndexOf()</code>.</p><p><b>Example:</b> <code>programming</code>, <code>'g'</code> → <code>10</code></p>",
                "hint": None,
                "idea": "<p>Same as problem 186, but walk from the <b>end</b> backwards. The first match you meet is the last one in the string.</p>",
                "code": r'''
public class Main {
    static int lastIndex(String s, char target) {
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s.charAt(i) == target) return i;
        }
        return -1;
    }

    public static void main(String[] args) {
        String s = "programming";
        System.out.println("last 'g': " + lastIndex(s, 'g'));
        System.out.println("last 'm': " + lastIndex(s, 'm'));
        System.out.println("last 'z': " + lastIndex(s, 'z'));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Walking backwards lets you stop early. Walking forwards, you'd have to check every character and remember the latest match.",
                "trap": None,
            },
            {
                "n": 188, "title": "Frequency of Characters", "d": "m",
                "q": "<p>Count how many times each character appears. Print <code>char: count</code>, in the order the characters first appear.</p><p><b>Example:</b> <code>programming</code> → p: 1, r: 2, o: 1, g: 2, a: 1, m: 2, i: 1, n: 1</p>",
                "hint": None,
                "idea": """<p>Use an <code>int[256]</code> as a row of tally boxes, one box per character code.</p>
<ol>
<li><b>First pass:</b> for each character <code>c</code>, do <code>freq[c]++</code>. A <code>char</code> can be used directly as an index.</li>
<li><b>Second pass:</b> walk the string again. When a character's box is above 0, print it, then set its box to 0 so it isn't printed twice.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static void printFrequency(String s) {
        int[] freq = new int[256];
        for (char c : s.toCharArray()) {
            freq[c]++;
        }
        for (char c : s.toCharArray()) {
            if (freq[c] > 0) {
                System.out.println(c + ": " + freq[c]);
                freq[c] = 0;   // don't print this character again
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        printFrequency(sc.nextLine());
    }
}''',
                "stdin": "programming\n",
                "cx": ("O(n)", "O(1)"),
                "key": "Counting in an array indexed by the character is the fastest frequency count. You'll use it for anagrams, first unique character and more.",
                "trap": "<code>int[256]</code> only covers basic characters. For any Unicode text (Hindi, emoji), use a <code>HashMap&lt;Character, Integer&gt;</code> instead.",
            },
            {
                "n": 189, "title": "Remove Duplicate Chars", "d": "m",
                "q": "<p>Keep only the first occurrence of each character.</p><p><b>Example:</b> <code>programming</code> → <code>progamin</code></p>",
                "hint": None,
                "idea": """<p>Keep a "seen" list, like a guest list at a door.</p>
<ol>
<li>Make a <code>boolean[256]</code>, all false.</li>
<li>For each character: if it isn't seen yet, mark it seen and add it to the result. If it was seen, skip it.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String removeDuplicates(String s) {
        boolean[] seen = new boolean[256];
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (!seen[c]) {
                seen[c] = true;
                sb.append(c);
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println(removeDuplicates(sc.nextLine()));
    }
}''',
                "stdin": "programming\n",
                "cx": ("O(n)", "O(n)"),
                "key": "\"Have I seen this before?\" → a <code>boolean[]</code> for characters, or a <code>HashSet</code> for anything else.",
                "trap": None,
            },
            {
                "n": 190, "title": "Toggle Case", "d": "e",
                "q": "<p>Turn every uppercase letter into lowercase and every lowercase letter into uppercase.</p><p><b>Example:</b> <code>Hello World</code> → <code>hELLO wORLD</code></p>",
                "hint": None,
                "idea": "<p>Check each character with <code>Character.isUpperCase</code> and <code>Character.isLowerCase</code>, and flip it. Characters that are neither (spaces, digits) stay as they are.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String toggleCase(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isUpperCase(c)) sb.append(Character.toLowerCase(c));
            else if (Character.isLowerCase(c)) sb.append(Character.toUpperCase(c));
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println(toggleCase(sc.nextLine()));
    }
}''',
                "stdin": "Hello World\n",
                "cx": ("O(n)", "O(n)"),
                "key": "For plain English letters, <code>(char) (c ^ 32)</code> flips the case in one step, because upper and lower differ only in the 32 bit.",
                "trap": None,
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 191, "title": "Check Pangram", "d": "m",
                "q": "<p>Does a sentence contain every letter from a to z at least once?</p><p><b>Example:</b> <code>The quick brown fox jumps over the lazy dog</code> → yes</p>",
                "hint": None,
                "idea": """<p>Think of a sticker album with 26 empty spots, one per letter.</p>
<ol>
<li>Make a <code>boolean[26]</code>.</li>
<li>For each letter, lowercase it and tick its spot: <code>seen[c - 'a'] = true</code>.</li>
<li>At the end, if any spot is still empty, it is not a pangram.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isPangram(String s) {
        boolean[] seen = new boolean[26];
        for (char c : s.toLowerCase().toCharArray()) {
            if (c >= 'a' && c <= 'z') {
                seen[c - 'a'] = true;
            }
        }
        for (boolean b : seen) {
            if (!b) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPangram("The quick brown fox jumps over the lazy dog"));
        System.out.println(isPangram("Hello World"));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>c - 'a'</code> turns a letter into a box number: a → 0, b → 1, … z → 25.",
                "trap": "Skip non-letters before using <code>c - 'a'</code>. A space would give a negative index and crash.",
            },
            {
                "n": 192, "title": "Reverse Words in Sentence", "d": "m",
                "q": "<p>Reverse the order of the words. Each word stays as it is.</p><p><b>Example:</b> <code>Hello World Java</code> → <code>Java World Hello</code></p>",
                "hint": None,
                "idea": """<ol>
<li>Split the sentence into words with <code>trim().split("\\\\s+")</code>.</li>
<li>Walk the word array from the <b>last</b> word to the first.</li>
<li>Add each word to a <code>StringBuilder</code>, with a space between words (but not after the last one).</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String reverseWords(String s) {
        String[] words = s.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = words.length - 1; i >= 0; i--) {
            sb.append(words[i]);
            if (i > 0) sb.append(' ');
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println(reverseWords(sc.nextLine()));
    }
}''',
                "stdin": "Hello World Java\n",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>String.join(\" \", list)</code> is a quick way to glue words back together with spaces.",
                "trap": None,
            },
            {
                "n": 193, "title": "String Compression", "d": "m",
                "q": "<p>Compress runs of repeated characters: <code>aaabbc</code> → <code>a3b2c1</code>. If the compressed string is <b>not shorter</b> than the original, return the original.</p>",
                "hint": None,
                "idea": """<p>Read the string in <b>groups</b> of the same character.</p>
<ol>
<li>Take the character at position <code>i</code>.</li>
<li>Move forward while the next characters are the same, counting them.</li>
<li>Write the character and its count, then start the next group where you stopped.</li>
<li>Finally, compare lengths and return the shorter one.</li>
</ol>
<p>Note: <code>a3b2c1</code> has 6 characters, the same as <code>aaabbc</code>. It is <b>not shorter</b>, so by the rule the answer for <code>aaabbc</code> is the original. The program prints both the encoded form and the final answer.</p>""",
                "code": r'''
public class Main {
    static String encode(String s) {
        StringBuilder sb = new StringBuilder();
        int i = 0;
        while (i < s.length()) {
            char c = s.charAt(i);
            int count = 0;
            while (i < s.length() && s.charAt(i) == c) {
                i++;
                count++;
            }
            sb.append(c).append(count);
        }
        return sb.toString();
    }

    static String compress(String s) {
        String e = encode(s);
        return e.length() < s.length() ? e : s;
    }

    public static void main(String[] args) {
        String[] tests = {"aaabbc", "aaabbbbcc", "abc"};
        for (String t : tests) {
            System.out.println(t + " -> encoded " + encode(t) + " -> answer " + compress(t));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "The \"inner while loop that eats a whole group\" pattern is useful whenever you work with runs of equal items.",
                "trap": "The inner loop must check <code>i &lt; s.length()</code> first, or the last group runs past the end of the string.",
            },
            {
                "n": 194, "title": "First Non-Repeating Char", "d": "m",
                "q": "<p>Find the first character that appears exactly once.</p><p><b>Example:</b> <code>swiss</code> → <code>w</code>. <code>aabb</code> → none.</p>",
                "hint": None,
                "idea": """<p>You can't know a character is unique until you've seen the whole string. So use <b>two passes</b>:</p>
<ol>
<li>Count every character in an <code>int[256]</code> (like problem 188).</li>
<li>Walk the string again from the start. The first character with count 1 is the answer.</li>
</ol>""",
                "code": r'''
public class Main {
    static int firstUniqueIndex(String s) {
        int[] freq = new int[256];
        for (char c : s.toCharArray()) freq[c]++;
        for (int i = 0; i < s.length(); i++) {
            if (freq[s.charAt(i)] == 1) return i;
        }
        return -1;
    }

    public static void main(String[] args) {
        String[] tests = {"swiss", "programming", "aabb"};
        for (String t : tests) {
            int i = firstUniqueIndex(t);
            System.out.println(t + " -> " + (i == -1 ? "none" : String.valueOf(t.charAt(i))));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Count first, then decide. This two-pass idea is LeetCode 387 \"First Unique Character in a String\".",
                "trap": "Walk the <b>string</b> in the second pass, not the count array. The count array is in alphabet order, not in the order the characters appear.",
            },
            {
                "n": 195, "title": "Longest Word in Sentence", "d": "e",
                "q": "<p>Split a sentence into words and find the longest one.</p><p><b>Example:</b> <code>I love programming in Java</code> → <code>programming</code></p>",
                "hint": None,
                "idea": "<p>Split into words, then do a normal \"find the maximum\" loop, but compare word <b>lengths</b>. Keep the best word so far and replace it only when you find a longer one.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String longestWord(String s) {
        String best = "";
        for (String w : s.trim().split("\\s+")) {
            if (w.length() > best.length()) {
                best = w;
            }
        }
        return best;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String w = longestWord(sc.nextLine());
        System.out.println(w + " (" + w.length() + " letters)");
    }
}''',
                "stdin": "I love programming in Java\n",
                "cx": ("O(n)", "O(n)"),
                "key": "With <code>&gt;</code>, a tie keeps the <b>first</b> longest word. With <code>&gt;=</code>, it keeps the last one.",
                "trap": None,
            },
            {
                "n": 196, "title": "Check Substring", "d": "h",
                "q": "<p>Check if <code>s2</code> appears inside <code>s1</code>, <b>without</b> <code>.contains()</code> or <code>.indexOf()</code>.</p><p><b>Example:</b> <code>hello world</code> contains <code>lo w</code> → yes; <code>low</code> → no</p>",
                "hint": None,
                "idea": """<p>Slide <code>s2</code> along <code>s1</code> like a small window, one position at a time.</p>
<ol>
<li>For each start position <code>i</code> in <code>s1</code> (only where <code>s2</code> still fits).</li>
<li>Compare characters one by one: <code>s1[i + j]</code> with <code>s2[j]</code>.</li>
<li>If all characters of <code>s2</code> matched, return true.</li>
<li>On the first mismatch, stop and try the next start position.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isSubstring(String s1, String s2) {
        int n = s1.length(), m = s2.length();
        for (int i = 0; i + m <= n; i++) {          // only starts where s2 fits
            int j = 0;
            while (j < m && s1.charAt(i + j) == s2.charAt(j)) {
                j++;
            }
            if (j == m) return true;                // every character matched
        }
        return false;
    }

    public static void main(String[] args) {
        System.out.println(isSubstring("hello world", "lo w"));
        System.out.println(isSubstring("hello world", "low"));
        System.out.println(isSubstring("abc", "abcd"));
        System.out.println(isSubstring("abc", ""));
    }
}''',
                "stdin": "",
                "cx": ("O(n·m)", "O(1)"),
                "key": "The loop condition <code>i + m &lt;= n</code> stops early when <code>s2</code> can no longer fit, so you never read past the end.",
                "trap": "An empty <code>s2</code> is inside every string, so the answer is true. Faster algorithms (KMP) exist, but this simple version is what interviewers expect first.",
            },
            {
                "n": 197, "title": "String Rotation Check", "d": "m",
                "q": "<p>Is <code>s2</code> a rotation of <code>s1</code>? A rotation moves some letters from the front to the back.</p><p><b>Example:</b> <code>cdeab</code> is a rotation of <code>abcde</code> → yes</p>",
                "hint": None,
                "idea": """<p>Write <code>s1</code> twice in a row: <code>abcde</code> + <code>abcde</code> = <code>abcdeabcde</code>. Every rotation of <code>s1</code> appears inside this doubled string: <code>ab<b>cdeab</b>cde</code>.</p>
<ol>
<li>The lengths must be equal (otherwise <code>cde</code> would wrongly pass).</li>
<li>Check if <code>s2</code> appears inside <code>s1 + s1</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isRotation(String s1, String s2) {
        return s1.length() == s2.length() && (s1 + s1).contains(s2);
    }

    public static void main(String[] args) {
        System.out.println("abcde / cdeab: " + isRotation("abcde", "cdeab"));
        System.out.println("abcde / abced: " + isRotation("abcde", "abced"));
        System.out.println("abcde / cde:   " + isRotation("abcde", "cde"));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(n)"),
                "key": "\"Rotation\" problems → think <b>doubling</b>: <code>s + s</code> for strings, <code>i % n</code> for arrays.",
                "trap": "Don't forget the length check. Without it, any piece of <code>s1</code> would count as a rotation.",
            },
            {
                "n": 198, "title": "Remove Vowels", "d": "e",
                "q": "<p>Return a new string with all vowels removed.</p><p><b>Example:</b> <code>Hello World</code> → <code>Hll Wrld</code></p>",
                "hint": None,
                "idea": "<p>The \"copy only what you keep\" pattern from problem 182: add each character to a <code>StringBuilder</code> unless it is a vowel.</p>",
                "code": r'''
import java.util.Scanner;

public class Main {
    static boolean isVowel(char c) {
        c = Character.toLowerCase(c);
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    static String removeVowels(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (!isVowel(c)) sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println(removeVowels(sc.nextLine()));
    }
}''',
                "stdin": "Hello World\n",
                "cx": ("O(n)", "O(n)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 199, "title": "Count Occurrences of Word", "d": "m",
                "q": "<p>Count how many times a given word appears in a sentence (ignoring case).</p><p><b>Example:</b> <code>the cat and the hat and THE bat</code>, word <code>the</code> → <code>3</code></p>",
                "hint": None,
                "idea": """<p>Split the sentence into words first, then compare each <b>whole word</b> with the target using <code>equalsIgnoreCase</code>.</p>
<p>Why split? If you just searched for the letters "the", you would also count them inside "<b>the</b>re" and "o<b>the</b>r".</p>""",
                "code": r'''
public class Main {
    static int countWord(String sentence, String word) {
        int count = 0;
        for (String w : sentence.trim().split("\\s+")) {
            if (w.equalsIgnoreCase(word)) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        String s = "the cat and the hat and THE bat sat there";
        System.out.println("'the': " + countWord(s, "the"));
        System.out.println("'and': " + countWord(s, "and"));
        System.out.println("'dog': " + countWord(s, "dog"));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": None,
                "trap": "Punctuation sticks to words: <code>\"the,\"</code> is not equal to <code>\"the\"</code>. For real text, remove punctuation first, e.g. <code>w.replaceAll(\"[^a-zA-Z]\", \"\")</code>.",
            },
            {
                "n": 200, "title": "Reverse Each Word", "d": "m",
                "q": "<p>Reverse every word on its own, keeping the words in the same order.</p><p><b>Example:</b> <code>Hello World</code> → <code>olleH dlroW</code></p>",
                "hint": None,
                "idea": """<p>Combine problems 175 and 192:</p>
<ol>
<li>Split the sentence into words.</li>
<li>Reverse each word (loop from its last letter to its first).</li>
<li>Join them back with spaces, in the <b>original</b> order.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    static String reverse(String w) {
        StringBuilder sb = new StringBuilder();
        for (int i = w.length() - 1; i >= 0; i--) sb.append(w.charAt(i));
        return sb.toString();
    }

    static String reverseEachWord(String s) {
        String[] words = s.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            sb.append(reverse(words[i]));
            if (i < words.length - 1) sb.append(' ');
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println(reverseEachWord(sc.nextLine()));
    }
}''',
                "stdin": "Hello World\n",
                "cx": ("O(n)", "O(n)"),
                "key": "Compare with problem 192: there the <b>order of words</b> flips; here the <b>letters inside each word</b> flip.",
                "trap": None,
            },
        ]},
    ],
    "concepts": [
        "<code>String</code> vs <code>char[]</code>",
        "<code>charAt(i)</code>, <code>length()</code>",
        "<code>substring()</code>, <code>indexOf()</code>, <code>contains()</code>",
        "<code>String.split()</code>, <code>trim()</code>",
        "<code>StringBuilder</code> for modifications",
        "<code>Character</code> class: <code>isLetter()</code>, <code>isDigit()</code>, <code>isUpperCase()</code>",
        "String is immutable: every change creates a new object",
    ],
    "tip": ("tip", "Use <code>StringBuilder</code> when building strings in a loop. <code>String + String</code> in a loop is O(N²). <code>StringBuilder.append()</code> is O(1) amortized."),
}
