LEVEL = {
    "key": "l8",
    "tab": "L8",
    "title": "Basic Sorting Algorithms",
    "heading": "Level 8 — Basic Sorting Algorithms",
    "time": "3–4 days",
    "intro": "Writing sorting algorithms from scratch teaches you to think in <b>comparisons and swaps</b>, the core moves of many DSA algorithms. Don't just call <code>Arrays.sort()</code> here. Build each one by hand.",
    "parts": [
        {"title": "Part A — Core Sorts", "problems": [
            {
                "n": 201, "title": "Bubble Sort", "d": "m",
                "q": "<p>Sort an array by repeatedly swapping neighbours that are in the wrong order. Add the improvement: stop early if a whole pass makes no swaps.</p><p><b>Example:</b> <code>[5, 1, 4, 2, 8]</code> → <code>[1, 2, 4, 5, 8]</code></p>",
                "hint": None,
                "idea": """<p>Walk along the array comparing each pair of neighbours. If the left one is bigger, swap them. After one full pass, the <b>biggest</b> number has "bubbled up" to the end, like a bubble rising to the top of water.</p>
<p>Each pass fixes one more number at the end, so the next pass can stop one step earlier. If a pass makes no swaps at all, the array is already sorted: stop.</p>
<pre>start   : [5, 1, 4, 2, 8]
pass 1  : [1, 4, 2, 5, 8]   5 bubbled past 1, 4 and 2
pass 2  : [1, 2, 4, 5, 8]   4 moved past 2
pass 3  : no swaps → stop</pre>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void bubbleSort(int[] arr) {
        int n = arr.length;
        for (int pass = 0; pass < n - 1; pass++) {
            boolean swapped = false;
            for (int j = 0; j < n - 1 - pass; j++) {     // the last 'pass' items are already in place
                if (arr[j] > arr[j + 1]) {
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                    swapped = true;
                }
            }
            System.out.println("After pass " + (pass + 1) + ": " + Arrays.toString(arr));
            if (!swapped) break;                         // nothing moved: already sorted
        }
    }

    public static void main(String[] args) {
        int[] arr = {5, 1, 4, 2, 8};
        bubbleSort(arr);
        System.out.println("Sorted: " + Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "With the <code>swapped</code> flag, bubble sort on an already sorted array takes just one pass: O(n). It is also <b>stable</b>: equal numbers keep their order.",
                "trap": "The inner loop goes to <code>n - 1 - pass</code>, because it reads <code>arr[j + 1]</code>. Going to <code>n</code> reads past the end and crashes.",
            },
            {
                "n": 202, "title": "Selection Sort", "d": "m",
                "q": "<p>Find the smallest number in the unsorted part and swap it to the front. Repeat.</p><p><b>Example:</b> <code>[64, 25, 12, 22, 11]</code> → <code>[11, 12, 22, 25, 64]</code></p>",
                "hint": None,
                "idea": """<p>Like picking players for a team by height: scan everyone left, pick the shortest, put them next in line. Repeat with the rest.</p>
<ol>
<li>For position <code>i</code>, search positions <code>i..end</code> for the smallest value.</li>
<li>Swap it into position <code>i</code>. Now positions <code>0..i</code> are sorted and final.</li>
</ol>
<pre>start : [64, 25, 12, 22, 11]
i = 0 : [11, 25, 12, 22, 64]   smallest 11 swapped with 64
i = 1 : [11, 12, 25, 22, 64]   smallest 12 swapped with 25
i = 2 : [11, 12, 22, 25, 64]   smallest 22 swapped with 25
i = 3 : [11, 12, 22, 25, 64]   25 already in place</pre>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void selectionSort(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            int minIndex = i;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[minIndex]) minIndex = j;
            }
            int temp = arr[i];
            arr[i] = arr[minIndex];
            arr[minIndex] = temp;
            System.out.println("i = " + i + ": " + Arrays.toString(arr));
        }
    }

    public static void main(String[] args) {
        int[] arr = {64, 25, 12, 22, 11};
        selectionSort(arr);
        System.out.println("Sorted: " + Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Selection sort does at most n − 1 swaps, the fewest of the three simple sorts. Useful when a swap is expensive.",
                "trap": "It always takes O(n²), even on a sorted array: it can't stop early. It is also <b>not stable</b>: the long-distance swap can jump an item over an equal one.",
            },
            {
                "n": 203, "title": "Insertion Sort", "d": "m",
                "q": "<p>Take each element and insert it into its correct place in the sorted part on its left.</p><p><b>Example:</b> <code>[5, 2, 4, 6, 1, 3]</code> → <code>[1, 2, 3, 4, 5, 6]</code></p>",
                "hint": None,
                "idea": """<p>This is how you sort playing cards in your hand. Pick up the next card, and slide it left past every bigger card until it fits.</p>
<ol>
<li>Save the current value as <code>key</code>.</li>
<li>Move every bigger number on its left one step to the right.</li>
<li>Drop <code>key</code> into the gap.</li>
</ol>
<pre>start : [5, 2, 4, 6, 1, 3]
i = 1 : [2, 5, 4, 6, 1, 3]   2 slides before 5
i = 2 : [2, 4, 5, 6, 1, 3]   4 slides before 5
i = 3 : [2, 4, 5, 6, 1, 3]   6 is already in place
i = 4 : [1, 2, 4, 5, 6, 3]   1 slides all the way to the front
i = 5 : [1, 2, 3, 4, 5, 6]   3 slides before 4</pre>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void insertionSort(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int key = arr[i];
            int j = i - 1;
            while (j >= 0 && arr[j] > key) {
                arr[j + 1] = arr[j];     // shift the bigger number right
                j--;
            }
            arr[j + 1] = key;            // drop key into the gap
            System.out.println("i = " + i + ": " + Arrays.toString(arr));
        }
    }

    public static void main(String[] args) {
        int[] arr = {5, 2, 4, 6, 1, 3};
        insertionSort(arr);
        System.out.println("Sorted: " + Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Insertion sort is very fast on <b>nearly sorted</b> data (close to O(n)) and it is stable. Java's own sort uses it for small pieces of an array.",
                "trap": "Check <code>j &gt;= 0</code> <b>before</b> <code>arr[j] &gt; key</code>. In the other order, <code>arr[-1]</code> crashes when the key is the smallest.",
            },
            {
                "n": 204, "title": "Sort Ascending", "d": "e",
                "q": "<p>Sort an array with <code>Arrays.sort()</code>. Then sort a copy with your own bubble sort, and check both results are the same.</p>",
                "hint": None,
                "idea": """<ol>
<li>Make two copies of the array with <code>clone()</code>, so each sort gets the same starting data.</li>
<li>Sort one with <code>Arrays.sort</code>, the other with your bubble sort.</li>
<li>Compare them with <code>Arrays.equals</code>.</li>
</ol>
<p>Comparing your code with a trusted library is a great way to test it.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void bubbleSort(int[] arr) {
        for (int pass = 0; pass < arr.length - 1; pass++) {
            boolean swapped = false;
            for (int j = 0; j < arr.length - 1 - pass; j++) {
                if (arr[j] > arr[j + 1]) {
                    int t = arr[j]; arr[j] = arr[j + 1]; arr[j + 1] = t;
                    swapped = true;
                }
            }
            if (!swapped) break;
        }
    }

    public static void main(String[] args) {
        int[] original = {29, 3, 72, 15, 3, 48, 0, -6};
        int[] a = original.clone();
        int[] b = original.clone();

        Arrays.sort(a);
        bubbleSort(b);

        System.out.println("Arrays.sort: " + Arrays.toString(a));
        System.out.println("Bubble sort: " + Arrays.toString(b));
        System.out.println("Same result: " + Arrays.equals(a, b));
    }
}''',
                "stdin": "",
                "cx": ("O(n log n) / O(n²)", "O(1)"),
                "key": "<code>Arrays.sort</code> on an <code>int[]</code> uses Dual-Pivot Quicksort, O(n log n) on average. Much faster than bubble sort for big arrays.",
                "trap": "<code>int[] b = a;</code> does <b>not</b> copy. Both names would point to the same array. Use <code>a.clone()</code> or <code>Arrays.copyOf</code>.",
            },
            {
                "n": 205, "title": "Sort Descending", "d": "e",
                "q": "<p>Sort an array from largest to smallest.</p><p><b>Example:</b> <code>[3, 9, 1, 7, 5]</code> → <code>[9, 7, 5, 3, 1]</code></p>",
                "hint": None,
                "idea": """<p>Two ways:</p>
<ul>
<li><b>Change one sign</b> in bubble sort: swap when the left number is <b>smaller</b> (<code>&lt;</code> instead of <code>&gt;</code>). Now small numbers bubble to the end.</li>
<li><b>Sort ascending, then reverse</b> the array with two pointers.</li>
</ul>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void bubbleSortDesc(int[] arr) {
        for (int pass = 0; pass < arr.length - 1; pass++) {
            for (int j = 0; j < arr.length - 1 - pass; j++) {
                if (arr[j] < arr[j + 1]) {              // only this sign changed
                    int t = arr[j]; arr[j] = arr[j + 1]; arr[j + 1] = t;
                }
            }
        }
    }

    static void reverse(int[] arr) {
        for (int l = 0, r = arr.length - 1; l < r; l++, r--) {
            int t = arr[l]; arr[l] = arr[r]; arr[r] = t;
        }
    }

    public static void main(String[] args) {
        int[] a = {3, 9, 1, 7, 5};
        bubbleSortDesc(a);
        System.out.println("Way 1: " + Arrays.toString(a));

        int[] b = {3, 9, 1, 7, 5};
        Arrays.sort(b);
        reverse(b);
        System.out.println("Way 2: " + Arrays.toString(b));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "One comparison sign decides the order. This is exactly what a Comparator controls (problem 208).",
                "trap": "<code>Arrays.sort(arr, Collections.reverseOrder())</code> only works on <code>Integer[]</code>, not on <code>int[]</code>.",
            },
        ]},
        {"title": "Part B — More Practice", "problems": [
            {
                "n": 206, "title": "Sort and Find Median", "d": "m",
                "q": "<p>Sort the array and find the median: the middle element if the length is odd, or the average of the two middle elements if it is even.</p><p><b>Example:</b> <code>[7, 3, 9, 1, 5]</code> → <code>5.0</code>; <code>[8, 2, 6, 4]</code> → <code>5.0</code></p>",
                "hint": None,
                "idea": """<p>The median is the value in the middle once everything is in order, like the middle person in a line sorted by height.</p>
<ol>
<li>Sort the array (here with our own insertion sort).</li>
<li>Odd length <code>n</code>: the middle index is <code>n / 2</code>.</li>
<li>Even length: average <code>arr[n/2 - 1]</code> and <code>arr[n/2]</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void insertionSort(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int key = arr[i], j = i - 1;
            while (j >= 0 && arr[j] > key) { arr[j + 1] = arr[j]; j--; }
            arr[j + 1] = key;
        }
    }

    static double median(int[] arr) {
        insertionSort(arr);
        int n = arr.length;
        if (n % 2 == 1) return arr[n / 2];
        return (arr[n / 2 - 1] + arr[n / 2]) / 2.0;
    }

    public static void main(String[] args) {
        int[] odd = {7, 3, 9, 1, 5};
        int[] even = {8, 2, 6, 4};
        System.out.println("Median of " + Arrays.toString(odd) + " = " + median(odd));
        System.out.println("Median of " + Arrays.toString(even) + " = " + median(even));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Divide by <code>2.0</code>, not <code>2</code>: the median of <code>[1, 2]</code> is 1.5, not 1.",
                "trap": "<code>median</code> sorts the array you pass in, so after the call the caller's array is changed (<code>odd</code> becomes <code>[1, 3, 5, 7, 9]</code>). Sort a <code>clone()</code> if you must keep the original order.",
            },
            {
                "n": 207, "title": "Sort Strings Alphabetically", "d": "m",
                "q": "<p>Sort an array of strings with <code>Arrays.sort()</code>. Then write your own sort using string comparison.</p>",
                "hint": None,
                "idea": """<p>Strings can't be compared with <code>&lt;</code> or <code>&gt;</code>. Use <code>a.compareTo(b)</code>:</p>
<ul>
<li>negative → <code>a</code> comes before <code>b</code></li>
<li>0 → they are equal</li>
<li>positive → <code>a</code> comes after <code>b</code></li>
</ul>
<p>So bubble sort for strings is the same as for numbers, with <code>arr[j].compareTo(arr[j + 1]) &gt; 0</code> in place of <code>arr[j] &gt; arr[j + 1]</code>.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void bubbleSort(String[] arr) {
        for (int pass = 0; pass < arr.length - 1; pass++) {
            for (int j = 0; j < arr.length - 1 - pass; j++) {
                if (arr[j].compareTo(arr[j + 1]) > 0) {
                    String t = arr[j]; arr[j] = arr[j + 1]; arr[j + 1] = t;
                }
            }
        }
    }

    public static void main(String[] args) {
        String[] names = {"Ravi", "Anita", "Zoya", "Meera", "Kabir"};

        String[] a = names.clone();
        Arrays.sort(a);
        System.out.println("Arrays.sort: " + Arrays.toString(a));

        String[] b = names.clone();
        bubbleSort(b);
        System.out.println("My sort:     " + Arrays.toString(b));

        String[] mixed = {"banana", "Cherry", "apple", "Date"};
        Arrays.sort(mixed);
        System.out.println("Mixed case:  " + Arrays.toString(mixed));
        Arrays.sort(mixed, String.CASE_INSENSITIVE_ORDER);
        System.out.println("Ignore case: " + Arrays.toString(mixed));
    }
}''',
                "stdin": "",
                "cx": ("O(n²·L)", "O(1)"),
                "key": "<code>compareTo</code> is how every Java sort compares strings. Remember: negative means \"comes first\".",
                "trap": "Capital letters come before small letters (<code>'Z'</code> is 90, <code>'a'</code> is 97), so <code>\"Zoo\"</code> sorts before <code>\"apple\"</code>. Use <code>String.CASE_INSENSITIVE_ORDER</code> when case shouldn't matter.",
            },
            {
                "n": 208, "title": "Sort by String Length", "d": "m",
                "q": "<p>Sort an array of strings from shortest to longest using a Comparator.</p><p><b>Example:</b> <code>[banana, fig, apple, kiwi, cherry, date]</code> → <code>[fig, kiwi, date, apple, banana, cherry]</code></p>",
                "hint": "<code>Arrays.sort(arr, (a, b) -&gt; a.length() - b.length());</code>",
                "idea": """<p>A <b>Comparator</b> is a small rule you give to the sort: "here is how to decide which of two items comes first". The sort does the rest.</p>
<p><code>(a, b) -&gt; a.length() - b.length()</code> returns a negative number when <code>a</code> is shorter, so shorter strings come first.</p>
<p>Words of equal length (kiwi and date) keep their original order, because <code>Arrays.sort</code> on objects is <b>stable</b>.</p>""",
                "code": r'''
import java.util.Arrays;
import java.util.Comparator;

public class Main {
    public static void main(String[] args) {
        String[] words = {"banana", "fig", "apple", "kiwi", "cherry", "date"};

        Arrays.sort(words, (a, b) -> a.length() - b.length());
        System.out.println("By length: " + Arrays.toString(words));

        Arrays.sort(words, Comparator.comparingInt(String::length).reversed());
        System.out.println("Longest first: " + Arrays.toString(words));

        Arrays.sort(words, Comparator.comparingInt(String::length)
                                     .thenComparing(Comparator.naturalOrder()));
        System.out.println("Length, then A-Z: " + Arrays.toString(words));
    }
}''',
                "stdin": "",
                "cx": ("O(n log n)", "O(n)"),
                "key": "<code>Comparator.comparingInt(...)</code> and <code>.thenComparing(...)</code> read like plain English and avoid subtraction mistakes.",
                "trap": "<code>a - b</code> as a comparator can overflow for very large or negative ints. For numbers, prefer <code>Integer.compare(a, b)</code>.",
            },
            {
                "n": 209, "title": "Sort 0s, 1s and 2s", "d": "h",
                "q": "<p>An array has only 0s, 1s and 2s. Sort it in <b>one pass</b>, without counting first. (Dutch National Flag.)</p><p><b>Example:</b> <code>[2, 0, 2, 1, 1, 0]</code> → <code>[0, 0, 1, 1, 2, 2]</code></p>",
                "hint": "Three pointers: <code>low</code>, <code>mid</code>, <code>high</code>. Swap elements into the right region.",
                "idea": """<p>Think of sorting three colours of balls into three zones: left zone for 0s, middle for 1s, right for 2s. Three pointers mark the zones:</p>
<ul>
<li>everything before <code>low</code> is 0</li>
<li>everything from <code>low</code> to <code>mid - 1</code> is 1</li>
<li>everything after <code>high</code> is 2</li>
<li><code>mid</code>..<code>high</code> is still unknown</li>
</ul>
<p>Look at <code>arr[mid]</code>:</p>
<ol>
<li><b>0</b> → swap it to <code>low</code>; move <code>low</code> and <code>mid</code> forward.</li>
<li><b>1</b> → it's already in the middle zone; move <code>mid</code> forward.</li>
<li><b>2</b> → swap it to <code>high</code>; move <code>high</code> back. Don't move <code>mid</code>: the value that came back from <code>high</code> hasn't been checked yet.</li>
</ol>
<p>Stop when <code>mid</code> passes <code>high</code>: nothing unknown is left.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void swap(int[] a, int i, int j) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }

    static void sort012(int[] a) {
        int low = 0, mid = 0, high = a.length - 1;
        while (mid <= high) {
            if (a[mid] == 0) {
                swap(a, low, mid);
                low++;
                mid++;
            } else if (a[mid] == 1) {
                mid++;
            } else {
                swap(a, mid, high);
                high--;              // mid stays: check the swapped-in value
            }
        }
    }

    public static void main(String[] args) {
        int[] a = {2, 0, 2, 1, 1, 0};
        sort012(a);
        System.out.println(Arrays.toString(a));

        int[] b = {1, 2, 0, 0, 2, 1, 0, 2};
        sort012(b);
        System.out.println(Arrays.toString(b));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "This is LeetCode 75 \"Sort Colors\". The idea of keeping zones with pointers is the same one used in quicksort's partition step.",
                "trap": "After swapping a 2 to <code>high</code>, do <b>not</b> do <code>mid++</code>. The value you just pulled in could be a 0 and still needs moving.",
            },
            {
                "n": 210, "title": "Count Sort (0 to 100)", "d": "h",
                "q": "<p>All values are between 0 and 100. Count how many times each value appears, then rebuild the array in order. This takes O(n) time.</p><p><b>Example:</b> <code>[42, 7, 99, 7, 0, 100, 42, 13]</code> → <code>[0, 7, 7, 13, 42, 42, 99, 100]</code></p>",
                "hint": None,
                "idea": """<p>Like sorting exam papers by score when scores are 0–100: put up 101 trays, drop each paper in its score's tray, then collect the trays from 0 to 100.</p>
<ol>
<li>Make <code>count[101]</code>. For each value <code>v</code>, do <code>count[v]++</code>.</li>
<li>Walk <code>v</code> from 0 to 100, and write <code>v</code> back into the array <code>count[v]</code> times.</li>
</ol>
<p>No comparisons at all, which is why it beats the O(n log n) limit of comparison sorts.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void countSort(int[] arr) {
        int[] count = new int[101];
        for (int v : arr) {
            count[v]++;
        }
        int i = 0;
        for (int v = 0; v <= 100; v++) {
            while (count[v] > 0) {
                arr[i++] = v;
                count[v]--;
            }
        }
    }

    public static void main(String[] args) {
        int[] arr = {42, 7, 99, 7, 0, 100, 42, 13};
        countSort(arr);
        System.out.println(Arrays.toString(arr));
    }
}''',
                "stdin": "",
                "cx": ("O(n + k)", "O(k)"),
                "key": "Counting sort is great when the <b>range</b> of values (k) is small. Here k = 101.",
                "trap": "It falls apart for big ranges: values up to one billion would need a billion counters. It also doesn't work directly for negative numbers (shift them by the minimum first).",
            },
            {
                "n": 211, "title": "Sort and Binary Search", "d": "m",
                "q": "<p>Sort the array with any sort, then use binary search to find a target.</p><p><b>Example:</b> <code>[34, 7, 23, 32, 5, 62]</code>, find <code>32</code> → index 3 in the sorted array</p>",
                "hint": None,
                "idea": """<p>Binary search is how you find a word in a dictionary: open the middle, decide if the word is on the left or right half, and throw the other half away. Repeat.</p>
<ol>
<li>Sort first: binary search only works on sorted data.</li>
<li>Keep <code>low</code> and <code>high</code>. Look at <code>mid</code>.</li>
<li>Found it → return <code>mid</code>. Target bigger → search right (<code>low = mid + 1</code>). Smaller → search left (<code>high = mid - 1</code>).</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void insertionSort(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int key = arr[i], j = i - 1;
            while (j >= 0 && arr[j] > key) { arr[j + 1] = arr[j]; j--; }
            arr[j + 1] = key;
        }
    }

    static int binarySearch(int[] arr, int target) {
        int low = 0, high = arr.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) return mid;
            if (arr[mid] < target) low = mid + 1;
            else high = mid - 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {34, 7, 23, 32, 5, 62};
        insertionSort(arr);
        System.out.println("Sorted: " + Arrays.toString(arr));
        System.out.println("Find 32: index " + binarySearch(arr, 32));
        System.out.println("Find 10: index " + binarySearch(arr, 10));
    }
}''',
                "stdin": "",
                "cx": ("O(n²) sort + O(log n) search", "O(1)"),
                "key": "Sort once, then search many times. Each search costs only O(log n): about 20 steps for a million items.",
                "trap": "The index you get is the position in the <b>sorted</b> array, not in the original one.",
            },
            {
                "n": 212, "title": "Merge Sort Concept", "d": "m",
                "q": "<p>Don't write full merge sort yet. Write only <code>merge(arr1, arr2)</code>: combine two <b>sorted</b> arrays into one sorted array.</p><p><b>Example:</b> <code>[1, 4, 7, 10]</code> + <code>[2, 3, 8, 12, 15]</code> → <code>[1, 2, 3, 4, 7, 8, 10, 12, 15]</code></p>",
                "hint": None,
                "idea": """<p>Imagine two sorted queues of people. To make one sorted queue, keep looking at the <b>front person of each queue</b> and let the shorter one step out first.</p>
<ol>
<li>Pointer <code>i</code> on the first array, <code>j</code> on the second.</li>
<li>Copy the smaller of <code>a[i]</code> and <code>b[j]</code> into the result and move that pointer.</li>
<li>When one array runs out, copy the rest of the other one.</li>
</ol>
<p>Full merge sort = split the array in halves until each piece has one item, then use this <code>merge</code> to put them back together.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] merge(int[] a, int[] b) {
        int[] result = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) result[k++] = a[i++];
            else result[k++] = b[j++];
        }
        while (i < a.length) result[k++] = a[i++];   // leftovers from a
        while (j < b.length) result[k++] = b[j++];   // leftovers from b
        return result;
    }

    public static void main(String[] args) {
        int[] a = {1, 4, 7, 10};
        int[] b = {2, 3, 8, 12, 15};
        System.out.println(Arrays.toString(merge(a, b)));
    }
}''',
                "stdin": "",
                "cx": ("O(n + m)", "O(n + m)"),
                "key": "Using <code>&lt;=</code> (take from <code>a</code> on ties) keeps merge sort <b>stable</b>.",
                "trap": "Don't forget the two leftover loops. Without them, the tail of the longer array is lost.",
            },
            {
                "n": 213, "title": "Find Kth Smallest", "d": "m",
                "q": "<p>Find the Kth smallest element. First by sorting. Then think: can you do it without sorting everything?</p><p><b>Example:</b> <code>[7, 10, 4, 3, 20, 15]</code>, K = 3 → <code>7</code></p>",
                "hint": None,
                "idea": """<p><b>Way 1:</b> sort, then the answer is at index <code>K - 1</code> (indexes start at 0).</p>
<p><b>Way 2:</b> you only need the K smallest in order, not the whole array. Run just <b>K rounds of selection sort</b>: each round puts the next smallest number in place. After K rounds, <code>arr[K - 1]</code> is the answer. That is O(n·K), which is better than a full sort when K is small.</p>
<p>Later in DSA you'll meet even faster ways: a heap (O(n log K)) and quickselect (O(n) on average).</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int kthBySorting(int[] arr, int k) {
        int[] copy = arr.clone();
        Arrays.sort(copy);
        return copy[k - 1];
    }

    static int kthBySelection(int[] arr, int k) {
        int[] a = arr.clone();
        for (int i = 0; i < k; i++) {               // only k rounds
            int min = i;
            for (int j = i + 1; j < a.length; j++) {
                if (a[j] < a[min]) min = j;
            }
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
        return a[k - 1];
    }

    public static void main(String[] args) {
        int[] arr = {7, 10, 4, 3, 20, 15};
        System.out.println("By sorting:   " + kthBySorting(arr, 3));
        System.out.println("By selection: " + kthBySelection(arr, 3));
    }
}''',
                "stdin": "",
                "cx": ("O(n·K)", "O(n)"),
                "key": "\"Kth smallest / largest\" in interviews → think heap (<code>PriorityQueue</code>). This is LeetCode 215.",
                "trap": "K is counted from 1, but array indexes from 0. The answer is <code>arr[k - 1]</code>.",
            },
            {
                "n": 214, "title": "Sort by Absolute Value", "d": "m",
                "q": "<p>Sort an array by the absolute value of each number.</p><p><b>Example:</b> <code>[-3, 1, -2, 4]</code> → <code>[1, -2, -3, 4]</code></p>",
                "hint": None,
                "idea": """<p>The sort itself doesn't change; only the <b>comparison</b> does. Compare <code>Math.abs(x)</code> instead of <code>x</code>.</p>
<ul>
<li><b>By hand:</b> insertion sort where the while condition uses <code>Math.abs(arr[j]) &gt; Math.abs(key)</code>.</li>
<li><b>With a Comparator:</b> needs an <code>Integer[]</code> (Comparators don't work on <code>int[]</code>).</li>
</ul>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void sortByAbs(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int key = arr[i], j = i - 1;
            while (j >= 0 && Math.abs(arr[j]) > Math.abs(key)) {
                arr[j + 1] = arr[j];
                j--;
            }
            arr[j + 1] = key;
        }
    }

    public static void main(String[] args) {
        int[] arr = {-3, 1, -2, 4};
        sortByAbs(arr);
        System.out.println("By hand:    " + Arrays.toString(arr));

        Integer[] boxed = {-3, 1, -2, 4, -1};
        Arrays.sort(boxed, (x, y) -> Integer.compare(Math.abs(x), Math.abs(y)));
        System.out.println("Comparator: " + Arrays.toString(boxed));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "Any \"sort by some rule\" problem = a normal sort + a custom comparison.",
                "trap": "<code>-1</code> and <code>1</code> have the same absolute value. A stable sort keeps them in their original order; an unstable one may not.",
            },
            {
                "n": 215, "title": "Check if Array is Rotation", "d": "h",
                "q": "<p>Given an original array and another array, check whether the second is a <b>rotation</b> of the first (same order, just started from a different position).</p><p><b>Example:</b> <code>[1, 2, 3, 4, 5]</code> and <code>[3, 4, 5, 1, 2]</code> → yes, shifted by 2</p>",
                "hint": None,
                "idea": """<p>The book suggests checking after sorting. Sorting only tells you both arrays have the <b>same elements</b>. It can't tell you the <b>order</b> is a rotation: <code>[2, 1, 3, 4, 5]</code> sorts to the same thing but is not a rotation. So we use sorting only as a quick first filter, and then do a real check.</p>
<p>Imagine the original array written on a circle. A rotation is just reading the circle from a different starting point.</p>
<ol>
<li>Try every start position <code>k</code> in the original.</li>
<li>Compare <code>b[i]</code> with <code>a[(k + i) % n]</code> for all <code>i</code>. The <code>% n</code> wraps around the circle.</li>
<li>If every element matches for some <code>k</code>, it is a rotation by <code>k</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static boolean sameElements(int[] a, int[] b) {
        int[] x = a.clone(), y = b.clone();
        Arrays.sort(x);
        Arrays.sort(y);
        return Arrays.equals(x, y);
    }

    // returns the shift k, or -1 if b is not a rotation of a
    static int rotationShift(int[] a, int[] b) {
        int n = a.length;
        if (n != b.length) return -1;
        if (n == 0) return 0;
        for (int k = 0; k < n; k++) {
            int i = 0;
            while (i < n && a[(k + i) % n] == b[i]) i++;
            if (i == n) return k;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4, 5};
        int[][] tests = {{3, 4, 5, 1, 2}, {2, 1, 3, 4, 5}, {1, 2, 3, 4, 5}};
        for (int[] b : tests) {
            System.out.println(Arrays.toString(b)
                    + "  same elements: " + sameElements(a, b)
                    + ", rotation shift: " + rotationShift(a, b));
        }
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1)"),
                "key": "<code>(k + i) % n</code> lets you walk an array as if it were a circle. It's the array version of the <code>s + s</code> trick from problem 197.",
                "trap": "\"Same elements after sorting\" is necessary but <b>not enough</b>. Always check the order too.",
            },
        ]},
    ],
    "concepts": [
        "Comparison-based sorting",
        "O(N²) time complexity",
        "In-place sorting (no extra array)",
        "Stable vs unstable sort",
        "<code>Arrays.sort()</code> and <code>Comparator</code>",
        "When to use which sort",
    ],
    "tip": None,
}
