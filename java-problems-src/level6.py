LEVEL = {
    "key": "l6",
    "tab": "L6",
    "title": "Arrays",
    "heading": "Level 6 — Arrays",
    "time": "7–10 days",
    "intro": "Arrays are the most important topic before DSA. About 40% of all interview problems involve arrays. Go <b>deep</b> here. Don't rush.",
    "parts": [
        {"title": "Part A — Core Problems", "problems": [
            {
                "n": 131, "title": "Print Array", "d": "e",
                "q": "<p>Declare <code>int[] arr = {5, 3, 8, 1, 9};</code> and print each element.</p>",
                "hint": None,
                "idea": """<p>An array is a row of numbered boxes. The numbers (the <b>index</b>) start at <b>0</b>, and the last box is <code>arr.length - 1</code>.</p>
<ol>
<li>Loop <code>i</code> from 0 while <code>i &lt; arr.length</code>.</li>
<li>Print <code>arr[i]</code> each time.</li>
</ol>
<p>When you don't need the index, the <b>for-each</b> loop is shorter: <code>for (int x : arr)</code> means "for each value x in arr".</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9};

        // 1. Normal for loop: you get the index too
        for (int i = 0; i < arr.length; i++) {
            System.out.println("arr[" + i + "] = " + arr[i]);
        }

        // 2. for-each loop: just the values
        for (int x : arr) {
            System.out.print(x + " ");
        }
        System.out.println();

        // 3. Quick way to print the whole array
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>Arrays.toString(arr)</code> prints the whole array as <code>[5, 3, 8, 1, 9]</code>. Use it to check your answers quickly.",
                "trap": "<code>System.out.println(arr)</code> does not print the values. It prints something like <code>[I@1b6d3586</code>, the array's type and memory id.",
            },
            {
                "n": 132, "title": "Input Array", "d": "e",
                "q": "<p>Read N, then read N integers into an array and print them.</p><p><b>Example:</b> <code>5</code> then <code>4 9 2 7 1</code> → <code>[4, 9, 2, 7, 1]</code></p>",
                "hint": None,
                "idea": """<p>An array's size is fixed when you create it, so read the size <b>first</b>.</p>
<ol>
<li>Read <code>n</code>.</li>
<li>Create <code>new int[n]</code>, n empty boxes, all 0 at the start.</li>
<li>Loop n times and fill box <code>i</code> with <code>sc.nextInt()</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;
import java.util.Scanner;

public class Main {
    static int[] readArray(Scanner sc) {
        int n = sc.nextInt();
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = sc.nextInt();
        }
        return arr;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] arr = readArray(sc);
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "5\n4 9 2 7 1\n",
                "cx": ("O(n)", "O(n)"),
                "key": "A new <code>int[]</code> is filled with 0s. A new <code>String[]</code> is filled with <code>null</code>, and a <code>boolean[]</code> with <code>false</code>.",
                "trap": None,
            },
            {
                "n": 133, "title": "Find Maximum", "d": "e",
                "q": "<p>Find the largest element in one pass, without <code>Arrays.sort()</code>.</p><p><b>Example:</b> <code>[5, 3, 8, 1, 9, 2]</code> → <code>9</code></p>",
                "hint": None,
                "idea": """<p>Imagine walking past a line of people and remembering the tallest one so far.</p>
<ol>
<li>Start with <code>max = arr[0]</code>, the first person.</li>
<li>For every other element, if it is bigger than <code>max</code>, it becomes the new <code>max</code>.</li>
<li>At the end, <code>max</code> is the biggest of all.</li>
</ol>""",
                "code": r'''
public class Main {
    static int findMax(int[] arr) {
        int max = arr[0];
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] > max) {
                max = arr[i];
            }
        }
        return max;
    }

    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9, 2};
        System.out.println("Max = " + findMax(arr));
        System.out.println("Max of negatives = " + findMax(new int[]{-4, -2, -9}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Start <code>max</code> from <code>arr[0]</code>, not from 0. Then it works for all-negative arrays too.",
                "trap": "If you start with <code>max = 0</code>, the array <code>{-4, -2, -9}</code> gives 0, a value that isn't even in the array. Sorting just to find the max is O(n log n), which is slower than this one pass.",
            },
            {
                "n": 134, "title": "Find Minimum", "d": "e",
                "q": "<p>Find the smallest element in one pass, without sorting.</p><p><b>Example:</b> <code>[5, 3, 8, 1, 9, 2]</code> → <code>1</code></p>",
                "hint": None,
                "idea": "<p>Exactly like problem 133, but flip the comparison: start with <code>min = arr[0]</code> and replace it whenever you see something <b>smaller</b>.</p>",
                "code": r'''
public class Main {
    static int findMin(int[] arr) {
        int min = arr[0];
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < min) {
                min = arr[i];
            }
        }
        return min;
    }

    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9, 2};
        System.out.println("Min = " + findMin(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 135, "title": "Sum of Elements", "d": "e",
                "q": "<p>Add up all the elements.</p><p><b>Example:</b> <code>[5, 3, 8, 1, 9]</code> → <code>26</code></p>",
                "hint": None,
                "idea": "<p>Keep a running total, like a shop till. Start at 0 and add each element as you pass it.</p>",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9};
        int sum = 0;
        for (int x : arr) {
            sum += x;
        }
        System.out.println("Sum = " + sum);
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "For big arrays with big numbers the total can pass the <code>int</code> limit (about 2.1 billion). Use <code>long sum</code> to be safe.",
            },
            {
                "n": 136, "title": "Average of Elements", "d": "e",
                "q": "<p>Calculate the average and print it as a <code>double</code>.</p><p><b>Example:</b> <code>[5, 3, 8, 1, 9, 2]</code> → <code>4.666666666666667</code></p>",
                "hint": None,
                "idea": "<p>Average = sum ÷ count. The count is <code>arr.length</code>. Remember from Level 1: int ÷ int cuts off the decimals, so cast the sum to <code>double</code> first.</p>",
                "code": r'''
public class Main {
    static double average(int[] arr) {
        long sum = 0;
        for (int x : arr) {
            sum += x;
        }
        return (double) sum / arr.length;
    }

    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9, 2};
        System.out.println("Average = " + average(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "<code>sum / arr.length</code> with both as integers gives 4, not 4.67.",
            },
            {
                "n": 137, "title": "Count Even Numbers", "d": "e",
                "q": "<p>Count how many elements are even.</p><p><b>Example:</b> <code>[5, 2, 8, 1, 6, 3]</code> → <code>3</code></p>",
                "hint": None,
                "idea": "<p>Walk through the array with a counter. A number is even when <code>x % 2 == 0</code>; add 1 to the counter each time that is true.</p>",
                "code": r'''
public class Main {
    static int countEven(int[] arr) {
        int count = 0;
        for (int x : arr) {
            if (x % 2 == 0) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        int[] arr = {5, 2, 8, 1, 6, 3};
        System.out.println("Even numbers: " + countEven(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 138, "title": "Count Odd Numbers", "d": "e",
                "q": "<p>Count how many elements are odd.</p><p><b>Example:</b> <code>[5, 2, 8, 1, 6, -3]</code> → <code>3</code></p>",
                "hint": None,
                "idea": "<p>Same as problem 137, but count the numbers where <code>x % 2 != 0</code>.</p>",
                "code": r'''
public class Main {
    static int countOdd(int[] arr) {
        int count = 0;
        for (int x : arr) {
            if (x % 2 != 0) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        int[] arr = {5, 2, 8, 1, 6, -3};
        System.out.println("Odd numbers: " + countOdd(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "Don't test odd with <code>x % 2 == 1</code>. In Java, <code>-3 % 2</code> is <code>-1</code>, so negative odd numbers would be missed. <code>x % 2 != 0</code> works for both signs.",
            },
            {
                "n": 139, "title": "Linear Search", "d": "e",
                "q": "<p>Search for a target value. Return its index, or <code>-1</code> if it isn't there.</p><p><b>Example:</b> <code>[5, 3, 8, 1, 9]</code>, target 8 → <code>2</code>; target 7 → <code>-1</code></p>",
                "hint": None,
                "idea": """<p>Like looking for your friend in a queue: check each person from the front until you find them.</p>
<ol>
<li>Loop over every index.</li>
<li>If <code>arr[i] == target</code>, return <code>i</code> straight away.</li>
<li>If the loop ends, the target isn't there: return <code>-1</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                return i;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9};
        System.out.println("Index of 8: " + linearSearch(arr, 8));
        System.out.println("Index of 7: " + linearSearch(arr, 7));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>-1</code> is the usual \"not found\" answer, because it can never be a real index.",
                "trap": "Put <code>return -1</code> <b>after</b> the loop, not inside an <code>else</code>. Otherwise you give up after checking only the first element.",
            },
            {
                "n": 140, "title": "Reverse Array", "d": "e",
                "q": "<p>Reverse the array in place (no second array) using two pointers.</p><p><b>Example:</b> <code>[1, 2, 3, 4, 5]</code> → <code>[5, 4, 3, 2, 1]</code></p>",
                "hint": None,
                "idea": """<p>Put one finger on the first element and one on the last. Swap them, then move both fingers one step towards the middle. Stop when they meet.</p>
<ol>
<li><code>left = 0</code>, <code>right = arr.length - 1</code>.</li>
<li>While <code>left &lt; right</code>: swap <code>arr[left]</code> and <code>arr[right]</code>, then <code>left++</code>, <code>right--</code>.</li>
</ol>
<p>This is the <b>two pointers</b> pattern. You'll use it again and again in DSA.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void reverse(int[] arr) {
        int left = 0, right = arr.length - 1;
        while (left < right) {
            int temp = arr[left];
            arr[left] = arr[right];
            arr[right] = temp;
            left++;
            right--;
        }
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};
        reverse(arr);
        System.out.println(Arrays.toString(arr));

        int[] even = {10, 20, 30, 40};
        reverse(even);
        System.out.println(Arrays.toString(even));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "A method can change the array you pass in: the method gets a reference to the <b>same</b> array, not a copy.",
                "trap": "If you loop over the whole array swapping <code>arr[i]</code> with <code>arr[n-1-i]</code>, each pair is swapped twice and you end up with the original array. Stop at the middle.",
            },
            {
                "n": 141, "title": "Copy Array", "d": "e",
                "q": "<p>Copy an array into a new array using a loop (not <code>Arrays.copyOf</code>).</p>",
                "hint": None,
                "idea": """<p>Create a new array of the same length, then copy each box across: <code>copy[i] = arr[i]</code>.</p>
<p>To prove it's a real copy, change the copy and print both. The original stays the same.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] copyArray(int[] arr) {
        int[] copy = new int[arr.length];
        for (int i = 0; i < arr.length; i++) {
            copy[i] = arr[i];
        }
        return copy;
    }

    public static void main(String[] args) {
        int[] arr = {5, 3, 8, 1, 9};

        int[] copy = copyArray(arr);
        copy[0] = 100;
        System.out.println("Original: " + Arrays.toString(arr));
        System.out.println("Copy:     " + Arrays.toString(copy));

        int[] sameArray = arr;     // NOT a copy: a second name for the same array
        sameArray[0] = 100;
        System.out.println("Original after 'sameArray[0] = 100': " + Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "Built-in ways to copy: <code>Arrays.copyOf(arr, arr.length)</code>, <code>arr.clone()</code> and <code>System.arraycopy(...)</code>.",
                "trap": "<code>int[] b = a;</code> does <b>not</b> copy. Both names point to the same array, so changing <code>b</code> changes <code>a</code>.",
            },
            {
                "n": 142, "title": "Second Largest", "d": "m",
                "q": "<p>Find the second largest element in <b>one pass</b>. Handle duplicates: in <code>[12, 35, 1, 10, 34, 1, 35]</code> the answer is <code>34</code>, not 35.</p>",
                "hint": "Track both largest and second largest at the same time.",
                "idea": """<p>Think of a race with gold and silver medals. Each new runner is compared with the gold holder first.</p>
<ol>
<li>Start with <code>largest</code> and <code>second</code> both at <code>Integer.MIN_VALUE</code> (smaller than any real number).</li>
<li>If <code>x &gt; largest</code>: the old gold drops to silver (<code>second = largest</code>), and <code>x</code> takes gold.</li>
<li>Else if <code>x &gt; second</code> <b>and</b> <code>x != largest</code>: <code>x</code> takes silver.</li>
<li>If <code>second</code> never changed, there is no second largest (e.g. all elements equal).</li>
</ol>""",
                "code": r'''
public class Main {
    // Returns Integer.MIN_VALUE if there is no second largest
    static int secondLargest(int[] arr) {
        int largest = Integer.MIN_VALUE;
        int second = Integer.MIN_VALUE;
        for (int x : arr) {
            if (x > largest) {
                second = largest;   // old largest becomes second
                largest = x;
            } else if (x > second && x != largest) {
                second = x;
            }
        }
        return second;
    }

    static void show(int[] arr) {
        int s = secondLargest(arr);
        System.out.println(s == Integer.MIN_VALUE ? "No second largest" : "Second largest = " + s);
    }

    public static void main(String[] args) {
        show(new int[]{12, 35, 1, 10, 34, 1, 35});
        show(new int[]{5, 9});
        show(new int[]{7, 7, 7});
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Top 2 in one pass\" = keep two variables and update them in the right order: when the leader changes, the old leader moves down.",
                "trap": "Without the <code>x != largest</code> check, the second 35 in the example would become \"second largest\", and the answer would be 35.",
            },
            {
                "n": 143, "title": "Second Smallest", "d": "m",
                "q": "<p>Find the second smallest element in one pass. Handle duplicates.</p><p><b>Example:</b> <code>[12, 3, 1, 10, 1, 34]</code> → <code>3</code></p>",
                "hint": None,
                "idea": "<p>Problem 142 turned upside down. Start both trackers at <code>Integer.MAX_VALUE</code>. If <code>x</code> is smaller than <code>smallest</code>, the old smallest moves to second. Else if <code>x</code> is smaller than <code>second</code> and not equal to <code>smallest</code>, it becomes second.</p>",
                "code": r'''
public class Main {
    // Returns Integer.MAX_VALUE if there is no second smallest
    static int secondSmallest(int[] arr) {
        int smallest = Integer.MAX_VALUE;
        int second = Integer.MAX_VALUE;
        for (int x : arr) {
            if (x < smallest) {
                second = smallest;
                smallest = x;
            } else if (x < second && x != smallest) {
                second = x;
            }
        }
        return second;
    }

    public static void main(String[] args) {
        int[] arr = {12, 3, 1, 10, 1, 34};
        int s = secondSmallest(arr);
        System.out.println(s == Integer.MAX_VALUE ? "No second smallest" : "Second smallest = " + s);
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 144, "title": "Remove Duplicates (Basic)", "d": "m",
                "q": "<p>The array is <b>sorted</b>. Print each value only once.</p><p><b>Example:</b> <code>[1, 1, 2, 3, 3, 3, 4]</code> → <code>1 2 3 4</code></p>",
                "hint": None,
                "idea": """<p>Because the array is sorted, equal values sit <b>next to each other</b>. So a value is new exactly when it differs from the one just before it.</p>
<ol>
<li>Always print the first element.</li>
<li>For every other index <code>i</code>, print <code>arr[i]</code> only if <code>arr[i] != arr[i - 1]</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static void printUnique(int[] sorted) {
        if (sorted.length == 0) return;
        System.out.print(sorted[0]);
        for (int i = 1; i < sorted.length; i++) {
            if (sorted[i] != sorted[i - 1]) {
                System.out.print(" " + sorted[i]);
            }
        }
        System.out.println();
    }

    public static void main(String[] args) {
        printUnique(new int[]{1, 1, 2, 3, 3, 3, 4});
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Sorted data makes many problems easy: duplicates are neighbours, so you only compare with the previous element.",
                "trap": "This trick needs a sorted array. On <code>[1, 2, 1]</code> it would print 1 twice.",
            },
            {
                "n": 145, "title": "Rotate by One (Right)", "d": "e",
                "q": "<p>Move the last element to the front and shift all the others one step right.</p><p><b>Example:</b> <code>[1, 2, 3, 4, 5]</code> → <code>[5, 1, 2, 3, 4]</code></p>",
                "hint": None,
                "idea": """<p>Like people on a bench all moving one seat right, and the person at the end walking round to the first seat.</p>
<ol>
<li>Save the last element in <code>last</code>, because its box will be overwritten.</li>
<li>Go from the <b>end</b> towards the start: <code>arr[i] = arr[i - 1]</code>.</li>
<li>Put <code>last</code> into <code>arr[0]</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void rotateRightByOne(int[] arr) {
        int last = arr[arr.length - 1];
        for (int i = arr.length - 1; i > 0; i--) {
            arr[i] = arr[i - 1];
        }
        arr[0] = last;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};
        rotateRightByOne(arr);
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "Shift from the <b>right end</b>. If you go left to right with <code>arr[i + 1] = arr[i]</code>, you copy <code>arr[0]</code> into every box.",
            },
            {
                "n": 146, "title": "Left Rotate by K", "d": "m",
                "q": "<p>Rotate the array left by K places using an extra array.</p><p><b>Example:</b> <code>[1, 2, 3, 4, 5]</code>, K = 2 → <code>[3, 4, 5, 1, 2]</code></p>",
                "hint": None,
                "idea": """<p>After a left rotation by K, the element that ends up in box <code>i</code> is the one that was K places to its right, wrapping round the end.</p>
<ol>
<li>First do <code>k = k % n</code>: rotating 7 times on 5 elements is the same as rotating 2 times.</li>
<li>Make a new array <code>result</code>.</li>
<li><code>result[i] = arr[(i + k) % n]</code>. The <code>% n</code> wraps the index back to the start.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] leftRotate(int[] arr, int k) {
        int n = arr.length;
        k = k % n;
        int[] result = new int[n];
        for (int i = 0; i < n; i++) {
            result[i] = arr[(i + k) % n];
        }
        return result;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};
        System.out.println(Arrays.toString(leftRotate(arr, 2)));
        System.out.println(Arrays.toString(leftRotate(arr, 7)));   // same as 2
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>% n</code> turns an index that runs off the end into one that wraps round to the start, like a clock going from 12 back to 1.",
                "trap": "Forgetting <code>k = k % n</code> isn't a problem in this version, but in rotation code that loops K times it makes K = 1,000,000 very slow.",
            },
            {
                "n": 147, "title": "Right Rotate by K", "d": "m",
                "q": "<p>Rotate the array right by K places, in place, using the reversal trick.</p><p><b>Example:</b> <code>[1, 2, 3, 4, 5]</code>, K = 2 → <code>[4, 5, 1, 2, 3]</code></p>",
                "hint": None,
                "idea": """<p>Three reversals do the whole rotation with no extra array:</p>
<ol>
<li>Reverse the <b>whole</b> array: <code>[5, 4, 3, 2, 1]</code></li>
<li>Reverse the <b>first K</b>: <code>[4, 5, 3, 2, 1]</code></li>
<li>Reverse the <b>rest</b>: <code>[4, 5, 1, 2, 3]</code> ✓</li>
</ol>
<p>Why it works: reversing everything moves the last K elements to the front, but upside down. The two smaller reversals turn each block the right way round again.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void reverse(int[] arr, int left, int right) {
        while (left < right) {
            int temp = arr[left];
            arr[left] = arr[right];
            arr[right] = temp;
            left++;
            right--;
        }
    }

    static void rightRotate(int[] arr, int k) {
        int n = arr.length;
        k = k % n;
        reverse(arr, 0, n - 1);   // whole array
        reverse(arr, 0, k - 1);   // first k
        reverse(arr, k, n - 1);   // the rest
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};
        rightRotate(arr, 2);
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Right rotate = reverse all, reverse first K, reverse the rest. Left rotate = reverse first K, reverse the rest, reverse all.",
                "trap": "Always do <code>k = k % n</code> first. With K = 7 on 5 elements, <code>reverse(arr, 0, 6)</code> would go past the end of the array.",
            },
            {
                "n": 148, "title": "Merge Two Arrays", "d": "e",
                "q": "<p>Join two arrays into one (just one after the other, no sorting).</p><p><b>Example:</b> <code>[1, 2, 3]</code> + <code>[7, 8]</code> → <code>[1, 2, 3, 7, 8]</code></p>",
                "hint": None,
                "idea": """<ol>
<li>Create a result array of size <code>a.length + b.length</code>.</li>
<li>Copy <code>a</code> into the first part.</li>
<li>Copy <code>b</code> after it. Element <code>b[i]</code> goes to box <code>a.length + i</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] merge(int[] a, int[] b) {
        int[] result = new int[a.length + b.length];
        for (int i = 0; i < a.length; i++) {
            result[i] = a[i];
        }
        for (int i = 0; i < b.length; i++) {
            result[a.length + i] = b[i];
        }
        return result;
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int[] b = {7, 8};
        System.out.println(Arrays.toString(merge(a, b)));
    }
}''',
                "stdin": "",
                "cx": ("O(n + m)", "O(n + m)"),
                "key": None,
                "trap": None,
            },
            {
                "n": 149, "title": "Frequency of Element", "d": "e",
                "q": "<p>Count how many times a given value appears.</p><p><b>Example:</b> <code>[2, 3, 2, 5, 2, 3]</code>, value 2 → <code>3</code></p>",
                "hint": None,
                "idea": "<p>A linear search that doesn't stop at the first match: walk the whole array and add 1 to a counter every time you see the value.</p>",
                "code": r'''
public class Main {
    static int frequency(int[] arr, int value) {
        int count = 0;
        for (int x : arr) {
            if (x == value) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        int[] arr = {2, 3, 2, 5, 2, 3};
        System.out.println("2 appears " + frequency(arr, 2) + " times");
        System.out.println("9 appears " + frequency(arr, 9) + " times");
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "To count <b>every</b> value at once, use a <code>HashMap</code> (value → count). You'll meet it in the DSA level.",
                "trap": None,
            },
            {
                "n": 150, "title": "Check Sorted", "d": "e",
                "q": "<p>Return <code>true</code> if the array is sorted in ascending order. One pass.</p><p><b>Example:</b> <code>[1, 2, 2, 5]</code> → true; <code>[1, 3, 2]</code> → false</p>",
                "hint": None,
                "idea": """<p>An array is sorted if every element is <b>not bigger</b> than the next one. So you only need to look at neighbours.</p>
<p>As soon as you find one pair where <code>arr[i] &gt; arr[i + 1]</code>, you know the answer is false. If you get through every pair, it's true.</p>""",
                "code": r'''
public class Main {
    static boolean isSorted(int[] arr) {
        for (int i = 0; i < arr.length - 1; i++) {
            if (arr[i] > arr[i + 1]) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isSorted(new int[]{1, 2, 2, 5}));
        System.out.println(isSorted(new int[]{1, 3, 2}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Check every pair\" = one bad pair is enough to say false; you can only say true after checking them all.",
                "trap": "Loop to <code>arr.length - 1</code>, because you read <code>arr[i + 1]</code>. Looping to <code>arr.length</code> throws <code>ArrayIndexOutOfBoundsException</code>.",
            },
            {
                "n": 151, "title": "Alternate Elements", "d": "e",
                "q": "<p>Print the elements at even indices, then the elements at odd indices.</p><p><b>Example:</b> <code>[10, 20, 30, 40, 50]</code> → even: <code>10 30 50</code>, odd: <code>20 40</code></p>",
                "hint": None,
                "idea": "<p>You don't need an <code>if</code>: start the loop at 0 and jump by 2 (<code>i += 2</code>) for even indices, then start at 1 and jump by 2 for odd indices.</p>",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 20, 30, 40, 50};

        System.out.print("Even indices: ");
        for (int i = 0; i < arr.length; i += 2) {
            System.out.print(arr[i] + " ");
        }
        System.out.println();

        System.out.print("Odd indices:  ");
        for (int i = 1; i < arr.length; i += 2) {
            System.out.print(arr[i] + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": "\"Even index\" is about the <b>position</b>, not the value. <code>arr[0]</code>, <code>arr[2]</code>, … even if the values are odd.",
            },
            {
                "n": 152, "title": "Find Missing Number", "d": "m",
                "q": "<p>The array holds the numbers 1 to N with exactly one missing (so it has N − 1 elements). Find the missing one.</p><p><b>Example:</b> <code>[1, 2, 4, 5, 6]</code> (N = 6) → <code>3</code></p>",
                "hint": None,
                "idea": """<p>You know what the total <b>should</b> be: 1 + 2 + … + N = <code>N × (N + 1) / 2</code> (from Level 3). Add up what you actually have. The difference is the missing number.</p>
<p>Like counting money in a wallet: you know there should be ₹100, you count ₹70, so ₹30 is missing.</p>""",
                "code": r'''
public class Main {
    static int findMissing(int[] arr) {
        int n = arr.length + 1;              // one number is missing
        long expected = (long) n * (n + 1) / 2;
        long actual = 0;
        for (int x : arr) {
            actual += x;
        }
        return (int) (expected - actual);
    }

    public static void main(String[] args) {
        System.out.println("Missing: " + findMissing(new int[]{1, 2, 4, 5, 6}));
        System.out.println("Missing: " + findMissing(new int[]{2, 3, 1}));   // order doesn't matter
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Expected total − actual total = what's missing. No sorting and no searching needed.",
                "trap": "N is <code>arr.length + 1</code>, not <code>arr.length</code>. And use <code>long</code>: for large N, <code>N × (N + 1)</code> overflows an <code>int</code>.",
            },
            {
                "n": 153, "title": "Largest Difference", "d": "m",
                "q": "<p>Find the maximum of <code>arr[j] − arr[i]</code> where <code>j &gt; i</code> (the later element minus the earlier one). Brute force first, then optimise.</p><p><b>Example:</b> <code>[7, 1, 5, 3, 6, 4]</code> → <code>5</code> (6 − 1)</p>",
                "hint": None,
                "idea": """<p><b>Brute force:</b> try every pair <code>i &lt; j</code> with two loops and keep the biggest difference. Simple, but O(n²).</p>
<p><b>Better:</b> for each <code>j</code>, the best partner is the <b>smallest element before it</b>. So walk once, remembering the smallest value seen so far:</p>
<ol>
<li><code>minSoFar = arr[0]</code>.</li>
<li>For each later element: check <code>arr[j] − minSoFar</code> against the best answer, then update <code>minSoFar</code>.</li>
</ol>
<p>This is exactly "buy low, sell high" on share prices: buy on the cheapest day so far, sell today.</p>""",
                "code": r'''
public class Main {
    // Brute force: every pair, O(n^2)
    static int maxDiffBrute(int[] arr) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                best = Math.max(best, arr[j] - arr[i]);
            }
        }
        return best;
    }

    // Optimised: remember the smallest element so far, O(n)
    static int maxDiff(int[] arr) {
        int minSoFar = arr[0];
        int best = Integer.MIN_VALUE;
        for (int j = 1; j < arr.length; j++) {
            best = Math.max(best, arr[j] - minSoFar);
            minSoFar = Math.min(minSoFar, arr[j]);
        }
        return best;
    }

    public static void main(String[] args) {
        int[] arr = {7, 1, 5, 3, 6, 4};
        System.out.println("Brute force: " + maxDiffBrute(arr));
        System.out.println("One pass:    " + maxDiff(arr));

        int[] falling = {9, 6, 2};
        System.out.println("Falling array: " + maxDiff(falling));   // -3, can be negative
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Best pair where one comes before the other\" → keep a running min (or max) of everything before the current element. This is LeetCode 121, Best Time to Buy and Sell Stock.",
                "trap": "Update the answer <b>before</b> updating <code>minSoFar</code>, so <code>j</code> is never paired with itself. The brute force is O(n²); the one-pass version is O(n).",
            },
            {
                "n": 154, "title": "Move Zeros to End", "d": "m",
                "q": "<p>Move all zeros to the end, keeping the order of the non-zero elements.</p><p><b>Example:</b> <code>[0, 1, 0, 3, 12]</code> → <code>[1, 3, 12, 0, 0]</code></p>",
                "hint": None,
                "idea": """<p>Use a <b>write pointer</b>: <code>pos</code> is where the next non-zero number should go.</p>
<ol>
<li>Walk through the array. Each time you see a non-zero, write it at <code>arr[pos]</code> and do <code>pos++</code>.</li>
<li>After the walk, all non-zeros are packed at the front, in order.</li>
<li>Fill the boxes from <code>pos</code> to the end with 0.</li>
</ol>
<p>Like a teacher asking students to move to the front seats one by one, in order. The empty seats are left at the back.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void moveZeros(int[] arr) {
        int pos = 0;                       // next place for a non-zero
        for (int x : arr) {
            if (x != 0) {
                arr[pos] = x;
                pos++;
            }
        }
        while (pos < arr.length) {         // the rest are zeros
            arr[pos] = 0;
            pos++;
        }
    }

    public static void main(String[] args) {
        int[] arr = {0, 1, 0, 3, 12};
        moveZeros(arr);
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Read pointer + write pointer is the standard way to filter an array in place. Problems 158 and 232 use it too.",
                "trap": None,
            },
            {
                "n": 155, "title": "Count Positive and Negative", "d": "e",
                "q": "<p>Count positives, negatives and zeros in one pass.</p><p><b>Example:</b> <code>[3, -1, 0, 7, -5, 0, 2]</code> → positive 3, negative 2, zero 2</p>",
                "hint": None,
                "idea": "<p>Keep three counters. For each element, an <code>if / else if / else</code> decides which counter goes up. One loop does all three counts.</p>",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int[] arr = {3, -1, 0, 7, -5, 0, 2};
        int positive = 0, negative = 0, zero = 0;
        for (int x : arr) {
            if (x > 0) positive++;
            else if (x < 0) negative++;
            else zero++;
        }
        System.out.println("Positive: " + positive);
        System.out.println("Negative: " + negative);
        System.out.println("Zero: " + zero);
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": None,
                "trap": None,
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 156, "title": "Sum of Array (Method)", "d": "e",
                "q": "<p>Turn problem 135 into a method <code>sumArray(int[] arr)</code> that returns the sum.</p>",
                "hint": None,
                "idea": """<p>Move the loop into its own method that takes the array as a <b>parameter</b> and <b>returns</b> the total. Now you can reuse it for any array with one line.</p>
<p>Good habit: from here on, write every solution as a method with a clear input and output, and keep <code>main</code> only for testing.</p>""",
                "code": r'''
public class Main {
    static long sumArray(int[] arr) {
        long sum = 0;
        for (int x : arr) {
            sum += x;
        }
        return sum;
    }

    public static void main(String[] args) {
        System.out.println(sumArray(new int[]{5, 3, 8, 1, 9}));
        System.out.println(sumArray(new int[]{}));
        System.out.println(sumArray(new int[]{2_000_000_000, 2_000_000_000}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "<code>new int[]{...}</code> creates an array right where you need it, handy for testing methods.",
                "trap": None,
            },
            {
                "n": 157, "title": "Merge Two Sorted Arrays", "d": "m",
                "q": "<p>Two arrays are already sorted. Merge them into one sorted array using two pointers.</p><p><b>Example:</b> <code>[1, 4, 7]</code> + <code>[2, 3, 8, 9]</code> → <code>[1, 2, 3, 4, 7, 8, 9]</code></p>",
                "hint": None,
                "idea": """<p>Picture two sorted piles of cards face up. Each time, look at the top card of both piles, take the <b>smaller</b> one, and put it on the result pile.</p>
<ol>
<li><code>i</code> points into <code>a</code>, <code>j</code> into <code>b</code>, <code>k</code> into <code>result</code>.</li>
<li>While both have cards: copy the smaller of <code>a[i]</code> and <code>b[j]</code>, and move that pointer.</li>
<li>When one pile runs out, copy all that's left of the other.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] mergeSorted(int[] a, int[] b) {
        int[] result = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) {
                result[k++] = a[i++];
            } else {
                result[k++] = b[j++];
            }
        }
        while (i < a.length) result[k++] = a[i++];   // leftovers of a
        while (j < b.length) result[k++] = b[j++];   // leftovers of b
        return result;
    }

    public static void main(String[] args) {
        int[] a = {1, 4, 7};
        int[] b = {2, 3, 8, 9};
        System.out.println(Arrays.toString(mergeSorted(a, b)));
    }
}''',
                "stdin": "",
                "cx": ("O(n + m)", "O(n + m)"),
                "key": "This merge step is the heart of <b>merge sort</b>. Learn it well.",
                "trap": "Don't forget the two leftover loops. Without them, <code>8</code> and <code>9</code> in the example would be missing. <code>result[k++] = a[i++]</code> uses the old values of k and i first, then adds 1.",
            },
            {
                "n": 158, "title": "Remove Element", "d": "m",
                "q": "<p>Remove every occurrence of value X from the array, in place. Return the new length; the first <code>length</code> boxes hold the kept elements.</p><p><b>Example:</b> <code>[3, 2, 2, 3, 4]</code>, X = 3 → length 3, <code>[2, 2, 4]</code></p>",
                "hint": None,
                "idea": """<p>Arrays can't shrink, so instead we pack the elements we keep at the front, and report how many there are.</p>
<p>Same read/write pointer idea as problem 154: <code>k</code> is the next place to write. Every element that is <b>not</b> X gets copied to <code>arr[k]</code>, and <code>k</code> goes up. At the end, <code>k</code> is the new length.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int removeElement(int[] arr, int x) {
        int k = 0;
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] != x) {
                arr[k] = arr[i];
                k++;
            }
        }
        return k;
    }

    public static void main(String[] args) {
        int[] arr = {3, 2, 2, 3, 4};
        int len = removeElement(arr, 3);
        System.out.println("New length: " + len);
        System.out.println("Kept: " + Arrays.toString(Arrays.copyOf(arr, len)));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Remove in place, return the new length\" (LeetCode 27) always means: pack the keepers at the front with a write pointer.",
                "trap": "The boxes after the new length still contain old values. That's expected; only the first <code>len</code> boxes count.",
            },
            {
                "n": 159, "title": "Union of Two Arrays", "d": "m",
                "q": "<p>Find all values that appear in <b>either</b> array, with no duplicates. Use the basic nested-loop approach.</p><p><b>Example:</b> <code>[1, 2, 3, 2]</code> and <code>[3, 4, 1, 5]</code> → <code>[1, 2, 3, 4, 5]</code></p>",
                "hint": None,
                "idea": """<p>Build the answer like a guest list: before adding a name, check it isn't already on the list.</p>
<ol>
<li>Make a result array big enough for everything (<code>a.length + b.length</code>) and a counter <code>count</code> of how many are filled.</li>
<li>For each value in <code>a</code>, then in <code>b</code>: if it is not already in the first <code>count</code> boxes, add it.</li>
<li>A small helper <code>contains</code> does the checking with a loop. That's the nested loop.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static boolean contains(int[] arr, int size, int value) {
        for (int i = 0; i < size; i++) {
            if (arr[i] == value) return true;
        }
        return false;
    }

    static int[] union(int[] a, int[] b) {
        int[] result = new int[a.length + b.length];
        int count = 0;
        for (int x : a) {
            if (!contains(result, count, x)) result[count++] = x;
        }
        for (int x : b) {
            if (!contains(result, count, x)) result[count++] = x;
        }
        return Arrays.copyOf(result, count);   // trim the unused boxes
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 2};
        int[] b = {3, 4, 1, 5};
        System.out.println(Arrays.toString(union(a, b)));
    }
}''',
                "stdin": "",
                "cx": ("O((n + m)²)", "O(n + m)"),
                "key": "With a <code>HashSet</code> (DSA level) this becomes O(n + m): add everything to the set and duplicates disappear by themselves.",
                "trap": "Only search the filled part (<code>count</code> boxes). The empty boxes contain 0, so searching the whole array would wrongly say 0 is already there.",
            },
            {
                "n": 160, "title": "Intersection of Two Arrays", "d": "m",
                "q": "<p>Find the values that appear in <b>both</b> arrays (each value once).</p><p><b>Example:</b> <code>[1, 2, 2, 3, 5]</code> and <code>[2, 3, 4, 2]</code> → <code>[2, 3]</code></p>",
                "hint": None,
                "idea": """<p>For each value in <code>a</code>, ask two questions:</p>
<ol>
<li>Is it in <code>b</code>? (a linear search)</li>
<li>Is it already in my answer? (so 2 isn't added twice)</li>
</ol>
<p>Add it only if the answers are yes and no.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static boolean contains(int[] arr, int size, int value) {
        for (int i = 0; i < size; i++) {
            if (arr[i] == value) return true;
        }
        return false;
    }

    static int[] intersection(int[] a, int[] b) {
        int[] result = new int[Math.min(a.length, b.length)];
        int count = 0;
        for (int x : a) {
            if (contains(b, b.length, x) && !contains(result, count, x)) {
                result[count++] = x;
            }
        }
        return Arrays.copyOf(result, count);
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 2, 3, 5};
        int[] b = {2, 3, 4, 2};
        System.out.println(Arrays.toString(intersection(a, b)));
    }
}''',
                "stdin": "",
                "cx": ("O(n × m)", "O(min(n, m))"),
                "key": "The intersection can never be bigger than the smaller array, so that's a safe size for the result.",
                "trap": None,
            },
            {
                "n": 161, "title": "Leaders in Array", "d": "m",
                "q": "<p>An element is a <b>leader</b> if every element to its right is smaller. Print all leaders. (The last element is always a leader.)</p><p><b>Example:</b> <code>[16, 17, 4, 3, 5, 2]</code> → <code>17 5 2</code></p>",
                "hint": "Traverse from the right, and keep track of the maximum seen on the right side.",
                "idea": """<p>The brute force checks everything to the right of each element: O(n²).</p>
<p>Smarter: walk from the <b>right end</b>, remembering the biggest value seen so far (<code>maxRight</code>). An element is a leader exactly when it is bigger than <code>maxRight</code>. Then it becomes the new <code>maxRight</code>.</p>
<p>Like standing at the back of a queue, looking forward: you can only see a person if they are taller than everyone you've already passed.</p>""",
                "code": r'''
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Main {
    static List<Integer> leaders(int[] arr) {
        List<Integer> result = new ArrayList<>();
        int maxRight = Integer.MIN_VALUE;
        for (int i = arr.length - 1; i >= 0; i--) {
            if (arr[i] > maxRight) {
                result.add(arr[i]);
                maxRight = arr[i];
            }
        }
        Collections.reverse(result);   // found right-to-left; show left-to-right
        return result;
    }

    public static void main(String[] args) {
        System.out.println(leaders(new int[]{16, 17, 4, 3, 5, 2}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "When a question is about \"everything to the right\", try walking from the right and carrying a summary (max, min, sum) with you.",
                "trap": None,
            },
            {
                "n": 162, "title": "Equilibrium Index", "d": "m",
                "q": "<p>Find an index where the sum of elements on its left equals the sum on its right (the element itself is in neither). Return the index, or <code>-1</code>.</p><p><b>Example:</b> <code>[-7, 1, 5, 2, -4, 3, 0]</code> → <code>3</code> (left: −7+1+5 = −1, right: −4+3+0 = −1)</p>",
                "hint": None,
                "idea": """<p>Brute force adds up both sides for every index: O(n²).</p>
<p>Better: first find the <b>total</b> sum. Then walk left to right keeping <code>leftSum</code>. At each index:</p>
<ul>
<li><code>rightSum = total − leftSum − arr[i]</code></li>
<li>If <code>leftSum == rightSum</code>, you found it.</li>
<li>Then add <code>arr[i]</code> to <code>leftSum</code> and move on.</li>
</ul>""",
                "code": r'''
public class Main {
    static int equilibrium(int[] arr) {
        long total = 0;
        for (int x : arr) total += x;

        long leftSum = 0;
        for (int i = 0; i < arr.length; i++) {
            long rightSum = total - leftSum - arr[i];
            if (leftSum == rightSum) return i;
            leftSum += arr[i];
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(equilibrium(new int[]{-7, 1, 5, 2, -4, 3, 0}));
        System.out.println(equilibrium(new int[]{1, 2, 3}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Right sum = total − left sum − current. Knowing the total turns a two-sided question into a one-pass walk. This is the <b>prefix sum</b> idea (LeetCode 724, Find Pivot Index).",
                "trap": "Check before adding <code>arr[i]</code> to <code>leftSum</code>: the current element belongs to neither side.",
            },
            {
                "n": 163, "title": "Check if Two Arrays Are Equal", "d": "e",
                "q": "<p>Two arrays are equal if they have the same elements in the same order. Write the check yourself.</p><p><b>Example:</b> <code>[1, 2, 3]</code> vs <code>[1, 2, 3]</code> → true; vs <code>[1, 3, 2]</code> → false</p>",
                "hint": None,
                "idea": """<ol>
<li>If the lengths differ, they can't be equal: return false.</li>
<li>Compare box by box. The first difference means false.</li>
<li>If no difference was found, return true.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static boolean areEqual(int[] a, int[] b) {
        if (a.length != b.length) return false;
        for (int i = 0; i < a.length; i++) {
            if (a[i] != b[i]) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int[] b = {1, 2, 3};
        int[] c = {1, 3, 2};
        System.out.println("a vs b: " + areEqual(a, b));
        System.out.println("a vs c: " + areEqual(a, c));
        System.out.println("a == b: " + (a == b));                  // compares references!
        System.out.println("Arrays.equals: " + Arrays.equals(a, b));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Built-in: <code>Arrays.equals(a, b)</code>. For 2D arrays use <code>Arrays.deepEquals</code>.",
                "trap": "<code>a == b</code> asks \"are these the same array object?\", not \"do they hold the same values?\". Two separate arrays with equal values give <code>false</code>.",
            },
            {
                "n": 164, "title": "Sum of Two Arrays (as Numbers)", "d": "h",
                "q": "<p>Each array is a number, one digit per box: <code>[1, 2, 3]</code> is 123 and <code>[4, 5, 6]</code> is 456. Add them and return the result as an array.</p><p><b>Example:</b> <code>[1, 2, 3] + [4, 5, 6]</code> → <code>[5, 7, 9]</code>; <code>[9, 9] + [1]</code> → <code>[1, 0, 0]</code></p>",
                "hint": None,
                "idea": """<p>Do it exactly like column addition at school: start from the <b>rightmost</b> digits, add them plus the <b>carry</b>, write down the last digit, and carry the rest.</p>
<ol>
<li><code>i</code> and <code>j</code> start at the last box of each array. The result has one extra box for a final carry.</li>
<li>Each step: <code>sum = carry + a[i] + b[j]</code> (use 0 if an array has run out). Write <code>sum % 10</code>, carry <code>sum / 10</code>.</li>
<li>At the end, if the first box of the result is 0, drop it.</li>
</ol>
<p>We can't just turn the arrays into <code>long</code> numbers, because the arrays could have 100 digits.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] addArrays(int[] a, int[] b) {
        int n = Math.max(a.length, b.length) + 1;   // +1 for a final carry
        int[] result = new int[n];
        int i = a.length - 1, j = b.length - 1, k = n - 1;
        int carry = 0;
        while (k >= 0) {
            int sum = carry;
            if (i >= 0) sum += a[i--];
            if (j >= 0) sum += b[j--];
            result[k--] = sum % 10;
            carry = sum / 10;
        }
        if (result[0] == 0) {                        // no final carry: drop the leading 0
            return Arrays.copyOfRange(result, 1, n);
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(addArrays(new int[]{1, 2, 3}, new int[]{4, 5, 6})));
        System.out.println(Arrays.toString(addArrays(new int[]{9, 9}, new int[]{1})));
        System.out.println(Arrays.toString(addArrays(new int[]{5, 4, 9}, new int[]{7, 6})));
    }
}''',
                "stdin": "",
                "cx": ("O(max(n, m))", "O(max(n, m))"),
                "key": "Digit-by-digit maths = <code>% 10</code> for the digit to write, <code>/ 10</code> for the carry. Same idea as LeetCode 66 (Plus One) and 2 (Add Two Numbers).",
                "trap": "Arrays of different lengths: when one runs out, treat its missing digits as 0. And don't forget a carry left over at the very end (99 + 1).",
            },
            {
                "n": 165, "title": "3Sum = 0", "d": "h",
                "q": "<p>Find all triplets of elements (at three different positions) whose sum is zero. Brute force O(N³) is fine here.</p><p><b>Example:</b> <code>[0, -1, 2, -3, 1]</code> → <code>(0, -1, 1)</code> and <code>(2, -3, 1)</code></p>",
                "hint": None,
                "idea": """<p>Try every possible group of three positions with three nested loops. Use <code>i &lt; j &lt; k</code> so each group is checked once and no position is used twice:</p>
<ul>
<li><code>i</code> from 0, <code>j</code> from <code>i + 1</code>, <code>k</code> from <code>j + 1</code>.</li>
<li>If <code>arr[i] + arr[j] + arr[k] == 0</code>, print the triplet.</li>
</ul>
<p>Later (DSA level, problem 249), you'll learn a faster way: <b>sort first, then use two pointers</b>, which brings it down to O(N²) and also makes skipping duplicate triplets easy.</p>""",
                "code": r'''
public class Main {
    static void threeSumZero(int[] arr) {
        int n = arr.length;
        boolean found = false;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    if (arr[i] + arr[j] + arr[k] == 0) {
                        System.out.println("(" + arr[i] + ", " + arr[j] + ", " + arr[k] + ")");
                        found = true;
                    }
                }
            }
        }
        if (!found) System.out.println("No triplet sums to zero");
    }

    public static void main(String[] args) {
        threeSumZero(new int[]{0, -1, 2, -3, 1});
    }
}''',
                "stdin": "",
                "cx": ("O(n³)", "O(1)"),
                "key": "<code>j = i + 1</code> and <code>k = j + 1</code> is the standard way to visit every group once, without repeats and without reusing a position.",
                "trap": "If the array has repeated values (like <code>[-1, -1, 2, 0, 1]</code>), the brute force can print the same triplet values twice. The sorted two-pointer version fixes that.",
            },
            {
                "n": 166, "title": "Max Subarray Sum (Brute)", "d": "h",
                "q": "<p>Find the largest sum of any <b>contiguous</b> subarray (a block of neighbouring elements). Brute force O(N²).</p><p><b>Example:</b> <code>[-2, 1, -3, 4, -1, 2, 1, -5, 4]</code> → <code>6</code> (the block <code>[4, -1, 2, 1]</code>)</p>",
                "hint": "Two nested loops: start <code>i</code>, end <code>j</code>, and the sum of <code>arr[i..j]</code>.",
                "idea": """<p>Every block has a start <code>i</code> and an end <code>j</code>. Try every start; for each start, extend the end one step at a time.</p>
<p>The trick that keeps it O(N²) and not O(N³): don't add the block up from scratch each time. When the end moves from <code>j − 1</code> to <code>j</code>, just add <code>arr[j]</code> to the running sum.</p>
<p>In the DSA level (problem 234) you'll learn <b>Kadane's algorithm</b>, which solves this in one pass: O(N).</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int[] arr = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
        int best = Integer.MIN_VALUE;
        int bestStart = 0, bestEnd = 0;

        for (int i = 0; i < arr.length; i++) {
            int sum = 0;
            for (int j = i; j < arr.length; j++) {
                sum += arr[j];                  // sum of arr[i..j]
                if (sum > best) {
                    best = sum;
                    bestStart = i;
                    bestEnd = j;
                }
            }
        }

        System.out.println("Max sum = " + best);
        System.out.print("Subarray: ");
        for (int k = bestStart; k <= bestEnd; k++) {
            System.out.print(arr[k] + " ");
        }
        System.out.println();
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Extending a range by one element? Update the running sum instead of re-adding the whole range. That turns O(N³) into O(N²).",
                "trap": "Start <code>best</code> at <code>Integer.MIN_VALUE</code>, not 0. If every number is negative, the answer is the largest (least negative) single element, not 0.",
            },
            {
                "n": 167, "title": "2D Array Input & Print", "d": "e",
                "q": "<p>Read N and M, then an N × M matrix, and print it in matrix form.</p><p><b>Example:</b> <code>2 3</code> then <code>1 2 3</code> / <code>4 5 6</code></p>",
                "hint": None,
                "idea": """<p>A 2D array is a grid: rows and columns, like seats in a cinema. <code>mat[r][c]</code> is row <code>r</code>, column <code>c</code>.</p>
<ol>
<li>Create <code>new int[n][m]</code>: n rows, m columns.</li>
<li>Outer loop over rows, inner loop over columns, reading each value.</li>
<li>Print the same way, with a new line after each row.</li>
</ol>""",
                "code": r'''
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int m = sc.nextInt();
        int[][] mat = new int[n][m];

        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                mat[r][c] = sc.nextInt();
            }
        }

        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                System.out.print(mat[r][c] + " ");
            }
            System.out.println();
        }
    }
}''',
                "stdin": "2 3\n1 2 3\n4 5 6\n",
                "cx": ("O(n × m)", "O(n × m)"),
                "key": "<code>mat.length</code> is the number of rows; <code>mat[0].length</code> is the number of columns.",
                "trap": None,
            },
            {
                "n": 168, "title": "Matrix Addition", "d": "e",
                "q": "<p>Add two N × M matrices element by element.</p><p><b>Example:</b> <code>[[1,2],[3,4]] + [[5,6],[7,8]]</code> → <code>[[6,8],[10,12]]</code></p>",
                "hint": None,
                "idea": "<p>Two matrices of the same size are added cell by cell: <code>result[r][c] = a[r][c] + b[r][c]</code>. Two nested loops visit every cell.</p>",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[][] add(int[][] a, int[][] b) {
        int rows = a.length, cols = a[0].length;
        int[][] result = new int[rows][cols];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                result[r][c] = a[r][c] + b[r][c];
            }
        }
        return result;
    }

    public static void main(String[] args) {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] b = {{5, 6}, {7, 8}};
        for (int[] row : add(a, b)) {
            System.out.println(Arrays.toString(row));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n × m)", "O(n × m)"),
                "key": "A 2D array is an array of rows, so <code>for (int[] row : mat)</code> gives you one row at a time.",
                "trap": "Matrices can only be added if they have exactly the same number of rows and columns.",
            },
            {
                "n": 169, "title": "Matrix Transpose", "d": "m",
                "q": "<p>Flip an N × N matrix along its main diagonal, in place: swap <code>arr[i][j]</code> with <code>arr[j][i]</code>.</p><p><b>Example:</b> <code>[[1,2,3],[4,5,6],[7,8,9]]</code> → <code>[[1,4,7],[2,5,8],[3,6,9]]</code></p>",
                "hint": None,
                "idea": """<p>Transposing turns rows into columns. The main diagonal (top-left to bottom-right) stays where it is, and each cell swaps with its mirror cell across that diagonal.</p>
<p>Only swap the cells <b>above</b> the diagonal (<code>j &gt; i</code>). Each of them swaps with its partner below, so every pair is swapped exactly once.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void transpose(int[][] mat) {
        int n = mat.length;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {   // only above the diagonal
                int temp = mat[i][j];
                mat[i][j] = mat[j][i];
                mat[j][i] = temp;
            }
        }
    }

    public static void main(String[] args) {
        int[][] mat = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        transpose(mat);
        for (int[] row : mat) {
            System.out.println(Arrays.toString(row));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Transpose + reverse each row = rotate the matrix 90° clockwise (LeetCode 48).",
                "trap": "If the inner loop starts at <code>j = 0</code>, every pair is swapped twice and the matrix comes back unchanged.",
            },
            {
                "n": 170, "title": "Diagonal Sum", "d": "e",
                "q": "<p>Find the sums of both diagonals of a square matrix.</p><p><b>Example:</b> <code>[[1,2,3],[4,5,6],[7,8,9]]</code> → main diagonal 15 (1+5+9), other diagonal 15 (3+5+7)</p>",
                "hint": None,
                "idea": """<p>One loop is enough, because each row has exactly one cell on each diagonal:</p>
<ul>
<li>Main diagonal: row and column are equal → <code>mat[i][i]</code>.</li>
<li>Other diagonal: column counts down as the row counts up → <code>mat[i][n - 1 - i]</code>.</li>
</ul>
<p>If N is odd, the centre cell is on <b>both</b> diagonals. When you want the total of both, count it only once.</p>""",
                "code": r'''
public class Main {
    public static void main(String[] args) {
        int[][] mat = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        int n = mat.length;
        int primary = 0, secondary = 0;

        for (int i = 0; i < n; i++) {
            primary += mat[i][i];
            secondary += mat[i][n - 1 - i];
        }

        int total = primary + secondary;
        if (n % 2 == 1) {
            total -= mat[n / 2][n / 2];        // centre was counted twice
        }

        System.out.println("Primary diagonal = " + primary);
        System.out.println("Other diagonal   = " + secondary);
        System.out.println("Both together    = " + total);
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Main diagonal: <code>[i][i]</code>. Anti-diagonal: <code>[i][n - 1 - i]</code>.",
                "trap": "You don't need two nested loops checking <code>if (i == j)</code>. That visits all n² cells to use only n of them.",
            },
        ]},
    ],
    "concepts": [
        "Array declaration and initialisation: <code>int[] arr = new int[n];</code>, <code>int[] arr = {5, 3, 8};</code>",
        "Array indexing starts at 0; the last index is <code>arr.length - 1</code>",
        "The <code>arr.length</code> property (no brackets: it is not a method)",
        "The for-each loop: <code>for (int x : arr)</code>",
        "Passing arrays to methods: the method can change the caller's array",
        "2D arrays (matrices): <code>int[][] mat = new int[rows][cols];</code>",
        "<code>ArrayIndexOutOfBoundsException</code>, and how to avoid it",
    ],
    "tip": ("warn", "The most common array bug: reading <code>arr[arr.length]</code> instead of <code>arr[arr.length - 1]</code>. The last valid index is always <code>length - 1</code>. Watch every loop condition: <code>i &lt; arr.length</code>, not <code>i &lt;= arr.length</code>."),
}
