LEVEL = {
    "key": "l9",
    "tab": "L9",
    "title": "Basic Searching Algorithms",
    "heading": "Level 9 — Basic Searching Algorithms",
    "time": "2–3 days",
    "intro": "Searching looks simple, but binary search has many variations that show up again and again in DSA. Master the basic form first, then the variations.",
    "parts": [
        {"title": "Part A — Core Searches", "problems": [
            {
                "n": 216, "title": "Linear Search", "d": "e",
                "q": "<p>Search for a target in an <b>unsorted</b> array. Return its index, or <code>-1</code> if it is not there.</p><p><b>Example:</b> <code>[7, 2, 9, 4]</code>, target 9 → <code>2</code></p>",
                "hint": None,
                "idea": """<p>Like looking for your friend in a queue: start at the front and check each person until you find them, or reach the end.</p>
<ol>
<li>Loop over every index <code>i</code>.</li>
<li>If <code>arr[i] == target</code>, return <code>i</code> straight away.</li>
<li>If the loop ends, the target is not there: return <code>-1</code>.</li>
</ol>
<p>This is the only choice when the array is <b>not sorted</b>.</p>""",
                "code": r'''
public class Main {
    static int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) return i;   // found: stop here
        }
        return -1;                            // checked everything
    }

    public static void main(String[] args) {
        int[] arr = {7, 2, 9, 4};
        System.out.println("Search 9: " + linearSearch(arr, 9));
        System.out.println("Search 7: " + linearSearch(arr, 7));
        System.out.println("Search 5: " + linearSearch(arr, 5));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Return <code>-1</code> for \"not found\": it can never be a real index.",
                "trap": None,
            },
            {
                "n": 217, "title": "Binary Search", "d": "m",
                "q": "<p>Search for a target in a <b>sorted</b> array. Keep <code>low</code>, <code>high</code> and <code>mid</code>. Return the index, or <code>-1</code>.</p><p><b>Example:</b> <code>[2, 5, 8, 12, 16, 23, 38]</code>, target 23 → <code>5</code></p>",
                "hint": None,
                "idea": """<p>Like finding a word in a dictionary: open it in the middle. If your word comes later, throw away the first half. Each check cuts the search area in half.</p>
<ol>
<li>Start with <code>low = 0</code>, <code>high = n − 1</code>.</li>
<li>While <code>low &lt;= high</code>: look at <code>mid = low + (high − low) / 2</code>.</li>
<li>Equal → found. Middle too small → target is on the right: <code>low = mid + 1</code>. Middle too big → <code>high = mid − 1</code>.</li>
</ol>
<p><b>Trace</b> for target 23 in <code>[2, 5, 8, 12, 16, 23, 38]</code>:</p>
<ul>
<li>low=0, high=6, mid=3 → 12 &lt; 23 → low = 4</li>
<li>low=4, high=6, mid=5 → 23 == 23 → found at 5</li>
</ul>""",
                "code": r'''
public class Main {
    static int binarySearch(int[] arr, int target) {
        int low = 0, high = arr.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;   // safe from overflow
            if (arr[mid] == target) return mid;
            else if (arr[mid] < target) low = mid + 1;   // go right
            else high = mid - 1;                         // go left
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {2, 5, 8, 12, 16, 23, 38};
        System.out.println("Search 23: " + binarySearch(arr, 23));
        System.out.println("Search 2: " + binarySearch(arr, 2));
        System.out.println("Search 7: " + binarySearch(arr, 7));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "Binary search only works on <b>sorted</b> data. 1,000,000 items need only about 20 checks.",
                "trap": "Use <code>low &lt;= high</code>, not <code>low &lt; high</code>. With <code>&lt;</code> you skip the last remaining element when <code>low == high</code>.",
            },
            {
                "n": 218, "title": "Find Insertion Position", "d": "m",
                "q": "<p>Given a sorted array and a value, return the index where the value should be inserted to keep the array sorted. If the value is already there, return its index.</p><p><b>Example:</b> <code>[1, 3, 5, 6]</code>: value 5 → <code>2</code>, value 2 → <code>1</code>, value 7 → <code>4</code></p>",
                "hint": None,
                "idea": """<p>Run a normal binary search. If the value is not found, the loop stops with <code>low</code> sitting exactly at the first element <b>bigger</b> than the value. That is where it belongs.</p>
<p><b>Trace</b> for 2 in <code>[1, 3, 5, 6]</code>:</p>
<ul>
<li>low=0, high=3, mid=1 → 3 &gt; 2 → high = 0</li>
<li>low=0, high=0, mid=0 → 1 &lt; 2 → low = 1</li>
<li>low (1) &gt; high (0) → stop. Answer: <code>low = 1</code></li>
</ul>""",
                "code": r'''
public class Main {
    static int searchInsert(int[] arr, int target) {
        int low = 0, high = arr.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) return mid;
            else if (arr[mid] < target) low = mid + 1;
            else high = mid - 1;
        }
        return low;   // first position with a bigger value
    }

    public static void main(String[] args) {
        int[] arr = {1, 3, 5, 6};
        System.out.println("Insert 5: " + searchInsert(arr, 5));
        System.out.println("Insert 2: " + searchInsert(arr, 2));
        System.out.println("Insert 7: " + searchInsert(arr, 7));
        System.out.println("Insert 0: " + searchInsert(arr, 0));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "When binary search fails, <code>low</code> is the insertion point. Remember this: many problems use it.",
                "trap": None,
            },
        ]},
        {"title": "Part B — Binary Search Variations", "problems": [
            {
                "n": 219, "title": "Linear Search (All Occurrences)", "d": "e",
                "q": "<p>Return <b>all</b> indices where the target appears, not just the first.</p><p><b>Example:</b> <code>[4, 2, 4, 7, 4]</code>, target 4 → <code>[0, 2, 4]</code></p>",
                "hint": None,
                "idea": """<p>Same as linear search, but don't stop when you find a match. Write the index down and keep going.</p>
<p>We don't know in advance how many matches there are, so collect them in an <code>ArrayList</code>, which grows as needed.</p>""",
                "code": r'''
import java.util.ArrayList;
import java.util.List;

public class Main {
    static List<Integer> findAll(int[] arr, int target) {
        List<Integer> indices = new ArrayList<>();
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) indices.add(i);   // note it, keep going
        }
        return indices;
    }

    public static void main(String[] args) {
        int[] arr = {4, 2, 4, 7, 4};
        System.out.println("All 4s: " + findAll(arr, 4));
        System.out.println("All 7s: " + findAll(arr, 7));
        System.out.println("All 9s: " + findAll(arr, 9));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(k) for k matches"),
                "key": None,
                "trap": None,
            },
            {
                "n": 220, "title": "Binary Search (Recursive)", "d": "m",
                "q": "<p>Write binary search using <b>recursion</b> instead of a loop.</p><p><b>Example:</b> <code>[3, 6, 9, 12, 15]</code>, target 12 → <code>3</code></p>",
                "hint": None,
                "idea": """<p>Each step of binary search is the same job on a smaller range. So a method can call itself with the new <code>low</code> and <code>high</code>.</p>
<ol>
<li><b>Base case:</b> if <code>low &gt; high</code>, the range is empty → return <code>-1</code>.</li>
<li>Find <code>mid</code>. If it matches, return it.</li>
<li>Otherwise call yourself on the left half or the right half.</li>
</ol>
<p><b>Trace</b> for 12: search(0,4) mid=2 (9 &lt; 12) → search(3,4) mid=3 (12) → found 3.</p>""",
                "code": r'''
public class Main {
    static int search(int[] arr, int target, int low, int high) {
        if (low > high) return -1;                 // empty range: not found
        int mid = low + (high - low) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) return search(arr, target, mid + 1, high);
        return search(arr, target, low, mid - 1);
    }

    public static void main(String[] args) {
        int[] arr = {3, 6, 9, 12, 15};
        System.out.println("Search 12: " + search(arr, 12, 0, arr.length - 1));
        System.out.println("Search 3: " + search(arr, 3, 0, arr.length - 1));
        System.out.println("Search 10: " + search(arr, 10, 0, arr.length - 1));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(log n) call stack"),
                "key": "Every recursive method needs a <b>base case</b> that stops it. Here it is <code>low &gt; high</code>.",
                "trap": "Don't forget <code>return</code> in front of the recursive calls, or the found index is thrown away.",
            },
            {
                "n": 221, "title": "Find First Occurrence", "d": "h",
                "q": "<p>A sorted array has duplicates. Use a modified binary search to find the <b>first</b> index of the target.</p><p><b>Example:</b> <code>[1, 2, 2, 2, 3, 5]</code>, target 2 → <code>1</code></p>",
                "hint": "When the target is found, save the index but keep searching left: <code>high = mid - 1</code>.",
                "idea": """<p>Normal binary search stops at <b>any</b> 2. But there may be more 2s to the left. So when you find one, write it down as "best answer so far" and keep looking in the left half.</p>
<p><b>Trace</b> for 2 in <code>[1, 2, 2, 2, 3, 5]</code>:</p>
<ul>
<li>low=0, high=5, mid=2 → 2 found, ans=2, go left: high=1</li>
<li>low=0, high=1, mid=0 → 1 &lt; 2 → low=1</li>
<li>low=1, high=1, mid=1 → 2 found, ans=1, high=0</li>
<li>low &gt; high → stop. Answer: 1</li>
</ul>""",
                "code": r'''
public class Main {
    static int firstOccurrence(int[] arr, int target) {
        int low = 0, high = arr.length - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) {
                ans = mid;          // remember it
                high = mid - 1;     // but look for an earlier one
            } else if (arr[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 2, 2, 3, 5};
        System.out.println("First 2: " + firstOccurrence(arr, 2));
        System.out.println("First 5: " + firstOccurrence(arr, 5));
        System.out.println("First 4: " + firstOccurrence(arr, 4));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "\"Found it, but keep going\" is the core trick of all binary search variations.",
                "trap": "Finding any match and then walking left with a loop is O(n) in the worst case (an array of all 2s). Keep it pure binary search.",
            },
            {
                "n": 222, "title": "Find Last Occurrence", "d": "h",
                "q": "<p>Modified binary search: find the <b>last</b> index of the target in a sorted array with duplicates.</p><p><b>Example:</b> <code>[1, 2, 2, 2, 3, 5]</code>, target 2 → <code>3</code></p>",
                "hint": None,
                "idea": """<p>The mirror of problem 221. When you find the target, save it and keep searching the <b>right</b> half: <code>low = mid + 1</code>.</p>
<p><b>Trace</b> for 2: mid=2 found (ans=2, low=3) → mid=4 is 3 &gt; 2 (high=3) → mid=3 found (ans=3, low=4) → stop. Answer: 3.</p>""",
                "code": r'''
public class Main {
    static int lastOccurrence(int[] arr, int target) {
        int low = 0, high = arr.length - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) {
                ans = mid;          // remember it
                low = mid + 1;      // look for a later one
            } else if (arr[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 2, 2, 3, 5};
        System.out.println("Last 2: " + lastOccurrence(arr, 2));
        System.out.println("Last 1: " + lastOccurrence(arr, 1));
        System.out.println("Last 4: " + lastOccurrence(arr, 4));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "First occurrence: on a match go <b>left</b>. Last occurrence: on a match go <b>right</b>. One line is the only difference.",
                "trap": None,
            },
            {
                "n": 223, "title": "Count Occurrences", "d": "h",
                "q": "<p>Count how many times the target appears in a sorted array, in O(log n), using first and last occurrence.</p><p><b>Example:</b> <code>[1, 2, 2, 2, 3, 5]</code>, target 2 → <code>3</code></p>",
                "hint": None,
                "idea": """<p>All copies of the target sit next to each other in a sorted array. So:</p>
<ol>
<li>Find the first index (problem 221) and the last index (problem 222).</li>
<li>If not found, the count is 0.</li>
<li>Otherwise count = <code>last − first + 1</code>.</li>
</ol>
<p>For the example: first = 1, last = 3, so 3 − 1 + 1 = 3.</p>""",
                "code": r'''
public class Main {
    static int bound(int[] arr, int target, boolean first) {
        int low = 0, high = arr.length - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) {
                ans = mid;
                if (first) high = mid - 1; else low = mid + 1;
            } else if (arr[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return ans;
    }

    static int countOccurrences(int[] arr, int target) {
        int first = bound(arr, target, true);
        if (first == -1) return 0;
        int last = bound(arr, target, false);
        return last - first + 1;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 2, 2, 3, 5};
        System.out.println("Count of 2: " + countOccurrences(arr, 2));
        System.out.println("Count of 5: " + countOccurrences(arr, 5));
        System.out.println("Count of 4: " + countOccurrences(arr, 4));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "Count of items in a sorted range = <code>last − first + 1</code>.",
                "trap": "Remember the <code>+ 1</code>: from index 1 to index 3 there are 3 items, not 2.",
            },
            {
                "n": 224, "title": "Search in Rotated Array", "d": "h",
                "q": "<p>A sorted array was rotated, e.g. <code>[0, 1, 2, 4, 5, 6, 7]</code> became <code>[4, 5, 6, 7, 0, 1, 2]</code>. Find the target's index without un-rotating it. Return <code>-1</code> if missing.</p><p><b>Example:</b> target 0 → <code>4</code></p>",
                "hint": "One half is always sorted. Check which half the target falls in.",
                "idea": """<p>Cut the array at <code>mid</code>. One of the two halves is <b>always</b> in normal sorted order. In a sorted half, you can tell at once whether the target is inside it: just compare with its two ends.</p>
<ol>
<li>If <code>arr[low] &lt;= arr[mid]</code>, the left half is sorted. If target is between <code>arr[low]</code> and <code>arr[mid]</code>, go left; else go right.</li>
<li>Otherwise the right half is sorted. If target is between <code>arr[mid]</code> and <code>arr[high]</code>, go right; else go left.</li>
</ol>
<p><b>Trace</b> for 0 in <code>[4, 5, 6, 7, 0, 1, 2]</code>:</p>
<ul>
<li>low=0, high=6, mid=3 (7). Left [4..7] is sorted, 0 is not in it → low=4</li>
<li>low=4, high=6, mid=5 (1). Left [0..1] is sorted, 0 is in it → high=4</li>
<li>low=4, high=4, mid=4 (0) → found at 4</li>
</ul>""",
                "code": r'''
public class Main {
    static int searchRotated(int[] arr, int target) {
        int low = 0, high = arr.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == target) return mid;

            if (arr[low] <= arr[mid]) {                     // left half is sorted
                if (target >= arr[low] && target < arr[mid]) high = mid - 1;
                else low = mid + 1;
            } else {                                        // right half is sorted
                if (target > arr[mid] && target <= arr[high]) low = mid + 1;
                else high = mid - 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] arr = {4, 5, 6, 7, 0, 1, 2};
        System.out.println("Search 0: " + searchRotated(arr, 0));
        System.out.println("Search 6: " + searchRotated(arr, 6));
        System.out.println("Search 3: " + searchRotated(arr, 3));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "Rotated array: find the <b>sorted half</b> first, then decide if the target is inside it.",
                "trap": "Use <code>arr[low] &lt;= arr[mid]</code> (with <code>=</code>). When <code>low == mid</code>, the left half is one element and counts as sorted.",
            },
            {
                "n": 225, "title": "Find Square Root (Binary Search)", "d": "h",
                "q": "<p>Use binary search to find <code>floor(√N)</code> without <code>Math.sqrt()</code>.</p><p><b>Example:</b> N = 40 → <code>6</code> (because 6² = 36 ≤ 40 &lt; 49 = 7²)</p>",
                "hint": None,
                "idea": """<p>The answer is a whole number between 0 and N. Guessing is like the "higher or lower" game: guess the middle, square it, and see if you went too high or too low.</p>
<ol>
<li>Search the range <code>low = 0</code> to <code>high = N</code>.</li>
<li>If <code>mid × mid &lt;= N</code>, mid could be the answer: save it, then try bigger (<code>low = mid + 1</code>).</li>
<li>Otherwise mid is too big: <code>high = mid − 1</code>.</li>
</ol>
<p><b>Trace</b> for 40: mid=20 (400 &gt; 40) → mid=9 (81 &gt; 40) → mid=4 (16 ≤ 40, ans=4) → mid=6 (36 ≤ 40, ans=6) → mid=7 (49 &gt; 40) → stop. Answer: 6.</p>""",
                "code": r'''
public class Main {
    static int floorSqrt(int n) {
        long low = 0, high = n, ans = 0;
        while (low <= high) {
            long mid = low + (high - low) / 2;
            if (mid * mid <= n) {      // long: mid * mid can be huge
                ans = mid;             // could be the answer, try bigger
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return (int) ans;
    }

    public static void main(String[] args) {
        System.out.println("floor(sqrt(40)) = " + floorSqrt(40));
        System.out.println("floor(sqrt(49)) = " + floorSqrt(49));
        System.out.println("floor(sqrt(2147395600)) = " + floorSqrt(2147395600));
    }
}''',
                "stdin": "",
                "cx": ("O(log n)", "O(1)"),
                "key": "\"Binary search on the answer\": when the answer lies in a range and you can check a guess, binary search the range itself.",
                "trap": "<code>mid * mid</code> overflows an <code>int</code> for big N. Use <code>long</code>.",
            },
        ]},
    ],
    "concepts": [
        "Linear search: O(n)",
        "Binary search: O(log n) — the array must be sorted",
        "<code>low</code>, <code>high</code>, <code>mid = low + (high - low) / 2</code>",
        "Off-by-one in binary search: use <code>mid - 1</code> and <code>mid + 1</code> carefully",
        "Binary search variations: first and last occurrence",
        "Searching in rotated arrays",
    ],
    "tip": ("warn", "The binary search mid overflow bug: <code>mid = (low + high) / 2</code> can overflow for large arrays, because <code>low + high</code> can be bigger than the largest <code>int</code>. The safe version is <code>mid = low + (high - low) / 2</code>."),
}
