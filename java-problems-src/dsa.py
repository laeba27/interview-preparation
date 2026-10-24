def lc(slug):
    return f'<p><a href="https://leetcode.com/problems/{slug}/" target="_blank" rel="noopener">Open on LeetCode</a></p>'


LEVEL = {
    "key": "dsa",
    "tab": "DSA",
    "title": "DSA Warm-Up (LeetCode style)",
    "heading": "DSA Warm-Up — LeetCode Style",
    "time": "Ongoing",
    "intro": "You have finished all 9 foundation levels. These 25 problems are your bridge to real DSA and competitive coding. They mix ideas from earlier levels. Solve them here first, then again on LeetCode or HackerRank.",
    "parts": [
        {"title": "Tier 1 — Beginner", "intro": "Do these first. Each one teaches one pattern you will use again and again.", "problems": [
            {
                "n": 226, "title": "Two Sum", "d": "e",
                "q": "<p>Given an array and a target, return the indices of the two numbers that add up to the target. There is exactly one answer, and you can't use the same element twice.</p><p><b>Example:</b> <code>[2, 7, 11, 15]</code>, target 9 → <code>[0, 1]</code></p>" + lc("two-sum"),
                "hint": "For each element x, check if <code>target − x</code> is already in a HashMap.",
                "idea": """<p><b>Brute force:</b> try every pair with two loops. That is O(n²): 10,000 numbers means about 50 million checks.</p>
<p><b>Better:</b> for each number you already know its partner: <code>need = target − num</code>. Instead of searching for it, ask a HashMap "have I seen <code>need</code> before?" That answer is instant.</p>
<ol>
<li>Walk the array once.</li>
<li>Work out <code>need</code>. If it is in the map, return its index and the current index.</li>
<li>Otherwise store <code>num → index</code> for the numbers still to come.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public class Main {
    static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();   // number -> index
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (seen.containsKey(need)) return new int[]{seen.get(need), i};
            seen.put(nums[i], i);                       // store after checking
        }
        return new int[]{};
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(twoSum(new int[]{2, 7, 11, 15}, 9)));
        System.out.println(Arrays.toString(twoSum(new int[]{3, 2, 4}, 6)));
        System.out.println(Arrays.toString(twoSum(new int[]{3, 3}, 6)));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "\"Find a pair that adds to X\" → look up the partner in a HashMap instead of searching for it.",
                "trap": "Check the map <b>before</b> putting the current number in. Otherwise <code>[3, 2, 4]</code> with target 6 pairs 3 with itself.",
            },
            {
                "n": 227, "title": "Contains Duplicate", "d": "e",
                "q": "<p>Return <code>true</code> if any value appears at least twice in the array.</p><p><b>Example:</b> <code>[1, 2, 3, 1]</code> → <code>true</code>, <code>[1, 2, 3, 4]</code> → <code>false</code></p>" + lc("contains-duplicate"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> compare every pair, O(n²). Sorting first and checking neighbours is O(n log n).</p>
<p><b>Better:</b> a HashSet is like a guest list at a door. For each number, check the list. Already on it? That's a duplicate. Not on it? Add it.</p>
<p>Handy shortcut: <code>set.add(x)</code> returns <code>false</code> when <code>x</code> was already there.</p>""",
                "code": r'''
import java.util.HashSet;
import java.util.Set;

public class Main {
    static boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int num : nums) {
            if (!seen.add(num)) return true;   // add() is false if already there
        }
        return false;
    }

    public static void main(String[] args) {
        System.out.println(containsDuplicate(new int[]{1, 2, 3, 1}));
        System.out.println(containsDuplicate(new int[]{1, 2, 3, 4}));
        System.out.println(containsDuplicate(new int[]{1, 1, 1, 3, 3, 4, 3, 2, 4, 2}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "\"Have I seen this before?\" → HashSet.",
                "trap": None,
            },
            {
                "n": 228, "title": "Valid Palindrome", "d": "e",
                "q": "<p>A phrase is a palindrome if, after keeping only letters and digits and ignoring case, it reads the same forwards and backwards.</p><p><b>Example:</b> <code>\"A man, a plan, a canal: Panama\"</code> → <code>true</code>, <code>\"race a car\"</code> → <code>false</code></p>" + lc("valid-palindrome"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> build a cleaned, lower-case copy and compare it with its reverse. It works but uses O(n) extra memory.</p>
<p><b>Two pointers:</b> put one finger at the start and one at the end, and walk them towards each other.</p>
<ol>
<li>Skip any character that is not a letter or digit.</li>
<li>Compare the two characters in lower case. Different → not a palindrome.</li>
<li>Move both fingers inwards. If they meet, it is a palindrome.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            char a = s.charAt(left), b = s.charAt(right);
            if (!Character.isLetterOrDigit(a)) { left++; continue; }
            if (!Character.isLetterOrDigit(b)) { right--; continue; }
            if (Character.toLowerCase(a) != Character.toLowerCase(b)) return false;
            left++;
            right--;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome("A man, a plan, a canal: Panama"));
        System.out.println(isPalindrome("race a car"));
        System.out.println(isPalindrome(" "));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Two pointers from both ends = check mirrored pairs without making a copy.",
                "trap": None,
            },
            {
                "n": 229, "title": "Valid Anagram", "d": "e",
                "q": "<p>Two strings are anagrams if they use the same letters the same number of times. Check this using a character frequency array.</p><p><b>Example:</b> <code>\"anagram\", \"nagaram\"</code> → <code>true</code>, <code>\"rat\", \"car\"</code> → <code>false</code></p>" + lc("valid-anagram"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> sort both strings and compare. That is O(n log n).</p>
<p><b>Better:</b> count letters. Use an array of 26 counters, one per letter (<code>c − 'a'</code> gives the slot).</p>
<ol>
<li>Different lengths → not anagrams.</li>
<li>For every letter in <code>s</code>, add 1. For every letter in <code>t</code>, take away 1.</li>
<li>If every counter is back to 0, the letters matched exactly.</li>
</ol>""",
                "code": r'''
public class Main {
    static boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) {
            count[s.charAt(i) - 'a']++;
            count[t.charAt(i) - 'a']--;
        }
        for (int c : count) {
            if (c != 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isAnagram("anagram", "nagaram"));
        System.out.println(isAnagram("rat", "car"));
        System.out.println(isAnagram("listen", "silent"));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1) — always 26 slots"),
                "key": "Only lowercase letters? An <code>int[26]</code> is a faster, simpler HashMap.",
                "trap": None,
            },
            {
                "n": 230, "title": "Merge Sorted Array", "d": "e",
                "q": "<p><code>nums1</code> has <code>m</code> real numbers followed by <code>n</code> empty slots (zeros). <code>nums2</code> has <code>n</code> numbers. Both are sorted. Merge <code>nums2</code> into <code>nums1</code> in place, so <code>nums1</code> ends up sorted.</p><p><b>Example:</b> <code>[1,2,3,0,0,0]</code>, m=3, <code>[2,5,6]</code>, n=3 → <code>[1,2,2,3,5,6]</code></p>" + lc("merge-sorted-array"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> copy <code>nums2</code> into the empty slots and sort, O((m+n) log(m+n)).</p>
<p><b>Better: fill from the back.</b> The empty space is at the end of <code>nums1</code>. So compare the <b>biggest</b> remaining numbers of both arrays and put the larger one in the last free slot. You never overwrite a number you still need.</p>
<ol>
<li><code>i</code> = last real number in nums1, <code>j</code> = last in nums2, <code>k</code> = last slot.</li>
<li>Put the bigger of <code>nums1[i]</code> and <code>nums2[j]</code> at <code>k</code>, move that pointer and <code>k</code> left.</li>
<li>When <code>nums2</code> runs out, you're done (the rest of nums1 is already in place).</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void merge(int[] nums1, int m, int[] nums2, int n) {
        int i = m - 1, j = n - 1, k = m + n - 1;
        while (j >= 0) {
            if (i >= 0 && nums1[i] > nums2[j]) nums1[k--] = nums1[i--];
            else nums1[k--] = nums2[j--];
        }
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 0, 0, 0};
        merge(a, 3, new int[]{2, 5, 6}, 3);
        System.out.println(Arrays.toString(a));

        int[] b = {4, 5, 6, 0, 0, 0};
        merge(b, 3, new int[]{1, 2, 3}, 3);
        System.out.println(Arrays.toString(b));

        int[] c = {0};
        merge(c, 0, new int[]{1}, 1);
        System.out.println(Arrays.toString(c));
    }
}''',
                "stdin": "",
                "cx": ("O(m + n)", "O(1)"),
                "key": "When the free space is at the end, fill from the back.",
                "trap": "Loop while <code>j &gt;= 0</code>, not while <code>i &gt;= 0</code>. Leftover <code>nums2</code> numbers must still be copied; leftover <code>nums1</code> numbers are already in place.",
            },
            {
                "n": 231, "title": "Move Zeroes", "d": "e",
                "q": "<p>Move all zeros to the end of the array, in place, keeping the order of the non-zero numbers.</p><p><b>Example:</b> <code>[0, 1, 0, 3, 12]</code> → <code>[1, 3, 12, 0, 0]</code></p>" + lc("move-zeroes"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> copy non-zeros into a new array and pad with zeros. Works, but uses extra memory.</p>
<p><b>Two pointers (read and write):</b> <code>write</code> marks where the next non-zero should go.</p>
<ol>
<li>Walk through the array with <code>read</code>.</li>
<li>Each time you meet a non-zero, swap it into position <code>write</code>, then move <code>write</code> forward.</li>
<li>Zeros get pushed back naturally by the swaps.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static void moveZeroes(int[] nums) {
        int write = 0;
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {
                int temp = nums[write];
                nums[write] = nums[read];
                nums[read] = temp;
                write++;
            }
        }
    }

    public static void main(String[] args) {
        int[] a = {0, 1, 0, 3, 12};
        moveZeroes(a);
        System.out.println(Arrays.toString(a));

        int[] b = {0, 0, 1};
        moveZeroes(b);
        System.out.println(Arrays.toString(b));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Read/write pointers let you filter an array in place while keeping order.",
                "trap": None,
            },
            {
                "n": 232, "title": "Remove Duplicates from Sorted Array", "d": "e",
                "q": "<p>Remove duplicates in place from a sorted array so each number appears once. Return the count <code>k</code> of unique numbers; the first <code>k</code> slots must hold them.</p><p><b>Example:</b> <code>[0,0,1,1,1,2,2,3,3,4]</code> → <code>5</code>, first five: <code>[0,1,2,3,4]</code></p>" + lc("remove-duplicates-from-sorted-array"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> put everything in a set and copy back. Extra memory, and you lose the in-place rule.</p>
<p><b>Two pointers:</b> the array is sorted, so duplicates sit next to each other. A new number is one that differs from the <b>last number you kept</b>.</p>
<ol>
<li><code>k = 1</code>: the first number is always kept.</li>
<li>For each next number, if it differs from <code>nums[k − 1]</code>, write it at <code>nums[k]</code> and grow <code>k</code>.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        }
        return k;
    }

    public static void main(String[] args) {
        int[] a = {0, 0, 1, 1, 1, 2, 2, 3, 3, 4};
        int k = removeDuplicates(a);
        System.out.println(k + " " + Arrays.toString(Arrays.copyOf(a, k)));

        int[] b = {1, 1, 2};
        k = removeDuplicates(b);
        System.out.println(k + " " + Arrays.toString(Arrays.copyOf(b, k)));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Sorted input + duplicates → compare with the last kept item, not with every item.",
                "trap": None,
            },
            {
                "n": 233, "title": "Best Time to Buy and Sell Stock", "d": "e",
                "q": "<p><code>prices[i]</code> is a stock's price on day <code>i</code>. Buy once and sell once on a later day. Return the biggest profit, or 0 if you can't make one.</p><p><b>Example:</b> <code>[7, 1, 5, 3, 6, 4]</code> → <code>5</code> (buy at 1, sell at 6)</p>" + lc("best-time-to-buy-and-sell-stock"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> try every buy day with every later sell day, O(n²).</p>
<p><b>One pass:</b> imagine you are selling today. The best day to have bought was the <b>cheapest day so far</b>. So keep a running minimum.</p>
<ol>
<li><code>minPrice</code> = cheapest price seen so far.</li>
<li>Each day, profit if sold today = <code>price − minPrice</code>. Keep the best.</li>
<li>Then update <code>minPrice</code> if today is cheaper.</li>
</ol>""",
                "code": r'''
public class Main {
    static int maxProfit(int[] prices) {
        int minPrice = Integer.MAX_VALUE, best = 0;
        for (int price : prices) {
            minPrice = Math.min(minPrice, price);        // cheapest buy so far
            best = Math.max(best, price - minPrice);     // sell today?
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maxProfit(new int[]{7, 1, 5, 3, 6, 4}));
        System.out.println(maxProfit(new int[]{7, 6, 4, 3, 1}));
        System.out.println(maxProfit(new int[]{2, 4, 1}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Best pair where one comes before the other\" → keep a running min (or max) of everything before.",
                "trap": "You can't just take max − min: in <code>[2, 4, 1]</code> the minimum 1 comes <b>after</b> the maximum 4.",
            },
            {
                "n": 234, "title": "Maximum Subarray", "d": "m",
                "q": "<p>Find the contiguous subarray (at least one number) with the largest sum and return that sum. Use Kadane's algorithm.</p><p><b>Example:</b> <code>[-2, 1, -3, 4, -1, 2, 1, -5, 4]</code> → <code>6</code> (from <code>[4, -1, 2, 1]</code>)</p>" + lc("maximum-subarray"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> try every start and end, O(n²).</p>
<p><b>Kadane's idea:</b> walk left to right, carrying a running sum. At each number ask: "is the sum I'm carrying helping me or hurting me?" If the running sum is negative, it only drags the next number down, so <b>drop it and start fresh</b>.</p>
<ol>
<li><code>current = max(num, current + num)</code>: extend the old subarray or start a new one here.</li>
<li><code>best = max(best, current)</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static int maxSubArray(int[] nums) {
        int current = nums[0], best = nums[0];
        for (int i = 1; i < nums.length; i++) {
            current = Math.max(nums[i], current + nums[i]);   // extend or restart
            best = Math.max(best, current);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maxSubArray(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}));
        System.out.println(maxSubArray(new int[]{5, 4, -1, 7, 8}));
        System.out.println(maxSubArray(new int[]{-3, -1, -2}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Kadane: a negative running sum never helps what comes next, so throw it away.",
                "trap": "Start <code>best</code> at <code>nums[0]</code>, not 0. If every number is negative, the answer is the largest negative number, not 0.",
            },
            {
                "n": 235, "title": "Find Pivot Index", "d": "m",
                "q": "<p>Return the leftmost index where the sum of numbers to its left equals the sum to its right (the number itself is not counted). Return <code>-1</code> if there is none.</p><p><b>Example:</b> <code>[1, 7, 3, 6, 5, 6]</code> → <code>3</code> (1+7+3 = 11 = 5+6)</p>" + lc("find-pivot-index"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> for each index, add up the left and right sides again, O(n²).</p>
<p><b>Prefix sum:</b> work out the total once. While walking, keep <code>leftSum</code>. Then the right side is simply <code>total − leftSum − nums[i]</code>, no extra loop needed.</p>
<ol>
<li><code>total</code> = sum of all numbers.</li>
<li>At index <code>i</code>: if <code>leftSum == total − leftSum − nums[i]</code>, return <code>i</code>.</li>
<li>Add <code>nums[i]</code> to <code>leftSum</code> and move on.</li>
</ol>""",
                "code": r'''
public class Main {
    static int pivotIndex(int[] nums) {
        int total = 0;
        for (int num : nums) total += num;
        int leftSum = 0;
        for (int i = 0; i < nums.length; i++) {
            int rightSum = total - leftSum - nums[i];
            if (leftSum == rightSum) return i;
            leftSum += nums[i];
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(pivotIndex(new int[]{1, 7, 3, 6, 5, 6}));
        System.out.println(pivotIndex(new int[]{1, 2, 3}));
        System.out.println(pivotIndex(new int[]{2, 1, -1}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Right sum = total − left sum − current. Knowing the total turns two sides into one running number.",
                "trap": "Add <code>nums[i]</code> to <code>leftSum</code> <b>after</b> the check, because the pivot itself belongs to neither side.",
            },
        ]},
        {"title": "Tier 2 — Easy-Medium", "problems": [
            {
                "n": 236, "title": "Plus One", "d": "e",
                "q": "<p>An array of digits represents a number, e.g. <code>[1, 2, 3]</code> = 123. Add 1 and return the new digits.</p><p><b>Example:</b> <code>[1, 2, 3]</code> → <code>[1, 2, 4]</code>, <code>[9, 9]</code> → <code>[1, 0, 0]</code></p>" + lc("plus-one"),
                "hint": None,
                "idea": """<p><b>Wrong way:</b> turn the digits into an <code>int</code> or <code>long</code>, add 1, turn back. It overflows for long arrays (LeetCode allows 100 digits).</p>
<p><b>Do it like on paper:</b> start at the last digit.</p>
<ol>
<li>If the digit is less than 9, add 1 and you're done.</li>
<li>If it is 9, it becomes 0 and the 1 carries to the next digit on the left.</li>
<li>If every digit was 9 (like 999), the answer is 1 followed by zeros: a new array one longer.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] plusOne(int[] digits) {
        for (int i = digits.length - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++;
                return digits;          // no carry left
            }
            digits[i] = 0;              // 9 + 1 = 10: write 0, carry 1
        }
        int[] result = new int[digits.length + 1];
        result[0] = 1;                  // all nines: 999 -> 1000
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(plusOne(new int[]{1, 2, 3})));
        System.out.println(Arrays.toString(plusOne(new int[]{1, 2, 9})));
        System.out.println(Arrays.toString(plusOne(new int[]{9, 9})));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1), or O(n) for the all-9 case"),
                "key": "Numbers stored as digit arrays → do school-style arithmetic with a carry, from the right.",
                "trap": None,
            },
            {
                "n": 237, "title": "Single Number", "d": "e",
                "q": "<p>Every number appears twice except one. Find the one that appears once, using O(1) extra memory.</p><p><b>Example:</b> <code>[4, 1, 2, 1, 2]</code> → <code>4</code></p>" + lc("single-number"),
                "hint": "XOR of the same numbers is 0. XOR all the elements — the pairs cancel out.",
                "idea": """<p><b>Simple way:</b> count with a HashMap. Works, but uses O(n) memory.</p>
<p><b>XOR trick:</b> XOR (<code>^</code>) has two useful rules:</p>
<ul>
<li><code>x ^ x = 0</code>: a number cancels itself.</li>
<li><code>x ^ 0 = x</code>, and the order doesn't matter.</li>
</ul>
<p>So XOR everything together. Each pair becomes 0, and only the single number is left.</p>
<p><code>4 ^ 1 ^ 2 ^ 1 ^ 2 = 4 ^ (1 ^ 1) ^ (2 ^ 2) = 4 ^ 0 ^ 0 = 4</code></p>""",
                "code": r'''
public class Main {
    static int singleNumber(int[] nums) {
        int result = 0;
        for (int num : nums) result ^= num;   // pairs cancel to 0
        return result;
    }

    public static void main(String[] args) {
        System.out.println(singleNumber(new int[]{4, 1, 2, 1, 2}));
        System.out.println(singleNumber(new int[]{2, 2, 1}));
        System.out.println(singleNumber(new int[]{7}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "\"Everything comes in pairs except one\" → XOR.",
                "trap": None,
            },
            {
                "n": 238, "title": "Majority Element", "d": "m",
                "q": "<p>Find the element that appears more than <code>n / 2</code> times. It always exists. Use Boyer-Moore voting.</p><p><b>Example:</b> <code>[2, 2, 1, 1, 1, 2, 2]</code> → <code>2</code></p>" + lc("majority-element"),
                "hint": None,
                "idea": """<p><b>Simple ways:</b> count with a HashMap (O(n) memory), or sort and take the middle (O(n log n)).</p>
<p><b>Boyer-Moore voting:</b> think of an election where each different vote cancels one vote for the current leader. The majority has more votes than everyone else put together, so it survives all the cancelling.</p>
<ol>
<li>Keep a <code>candidate</code> and a <code>count</code>.</li>
<li>If <code>count</code> is 0, the current number becomes the candidate.</li>
<li>Same as candidate → <code>count++</code>. Different → <code>count--</code>.</li>
</ol>""",
                "code": r'''
public class Main {
    static int majorityElement(int[] nums) {
        int candidate = 0, count = 0;
        for (int num : nums) {
            if (count == 0) candidate = num;     // new leader
            count += (num == candidate) ? 1 : -1;
        }
        return candidate;
    }

    public static void main(String[] args) {
        System.out.println(majorityElement(new int[]{2, 2, 1, 1, 1, 2, 2}));
        System.out.println(majorityElement(new int[]{3, 2, 3}));
        System.out.println(majorityElement(new int[]{1}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Boyer-Moore: pair up different values and cancel them; the majority is what remains.",
                "trap": "This only works because a majority is guaranteed. If it might not exist, do a second pass to count the candidate.",
            },
            {
                "n": 239, "title": "Missing Number", "d": "e",
                "q": "<p>The array holds <code>n</code> different numbers from the range <code>0..n</code>. One number is missing. Find it.</p><p><b>Example:</b> <code>[3, 0, 1]</code> → <code>2</code></p>" + lc("missing-number"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> sort and look for the gap, O(n log n). Or a HashSet, O(n) memory.</p>
<p><b>Sum formula:</b> the numbers 0 to n add up to <code>n × (n + 1) / 2</code>. Take away the actual sum of the array. What's left is the missing number.</p>
<p>For <code>[3, 0, 1]</code>: n = 3, expected = 6, actual = 4, missing = 2.</p>
<p>(XOR works too: XOR all indices 0..n with all values; everything cancels except the missing number.)</p>""",
                "code": r'''
public class Main {
    static int missingNumber(int[] nums) {
        int n = nums.length;
        int expected = n * (n + 1) / 2;
        int actual = 0;
        for (int num : nums) actual += num;
        return expected - actual;
    }

    public static void main(String[] args) {
        System.out.println(missingNumber(new int[]{3, 0, 1}));
        System.out.println(missingNumber(new int[]{0, 1}));
        System.out.println(missingNumber(new int[]{9, 6, 4, 2, 3, 5, 7, 0, 1}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Expected total − actual total = what's missing.",
                "trap": "For a very large n, <code>n * (n + 1)</code> can overflow an <code>int</code>. The XOR version never overflows.",
            },
            {
                "n": 240, "title": "Reverse Vowels of a String", "d": "e",
                "q": "<p>Reverse only the vowels (a, e, i, o, u, in any case) of a string. Other characters stay where they are.</p><p><b>Example:</b> <code>\"hello\"</code> → <code>\"holle\"</code>, <code>\"leetcode\"</code> → <code>\"leotcede\"</code></p>" + lc("reverse-vowels-of-a-string"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> collect the vowels into a list, then put them back in reverse order. Two passes plus extra memory.</p>
<p><b>Two pointers:</b> one from the left, one from the right.</p>
<ol>
<li>Move the left pointer until it sits on a vowel. Move the right pointer until it sits on a vowel.</li>
<li>Swap those two vowels, then move both pointers inwards.</li>
<li>Stop when the pointers meet.</li>
</ol>
<p>Strings can't be changed in Java, so work on a <code>char[]</code>.</p>""",
                "code": r'''
public class Main {
    static boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) != -1;
    }

    static String reverseVowels(String s) {
        char[] chars = s.toCharArray();
        int left = 0, right = chars.length - 1;
        while (left < right) {
            while (left < right && !isVowel(chars[left])) left++;
            while (left < right && !isVowel(chars[right])) right--;
            char temp = chars[left];
            chars[left] = chars[right];
            chars[right] = temp;
            left++;
            right--;
        }
        return new String(chars);
    }

    public static void main(String[] args) {
        System.out.println(reverseVowels("hello"));
        System.out.println(reverseVowels("leetcode"));
        System.out.println(reverseVowels("AbcE"));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n) for the char array"),
                "key": "Reverse a subset in place → two pointers that each skip until they reach a valid item.",
                "trap": "Keep <code>left &lt; right</code> inside the inner <code>while</code> loops, or a pointer can run past the other one (or off the array).",
            },
            {
                "n": 241, "title": "Reverse Words in a String", "d": "m",
                "q": "<p>Reverse the order of words. The input may have extra spaces at the ends and between words; the output must have single spaces only.</p><p><b>Example:</b> <code>\"  hello   world  \"</code> → <code>\"world hello\"</code></p>" + lc("reverse-words-in-a-string"),
                "hint": None,
                "idea": """<p>Break the job into the book's four steps: <b>trim, split, reverse, join</b>.</p>
<ol>
<li><code>trim()</code> removes spaces at both ends.</li>
<li><code>split("\\\\s+")</code> splits on <b>one or more</b> spaces, so extra spaces never create empty words.</li>
<li>Walk the words from last to first and join them with single spaces (a <code>StringBuilder</code> keeps this fast).</li>
</ol>""",
                "code": r'''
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
        System.out.println("[" + reverseWords("the sky is blue") + "]");
        System.out.println("[" + reverseWords("  hello   world  ") + "]");
        System.out.println("[" + reverseWords("a good   example") + "]");
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n)"),
                "key": "<code>trim().split(\"\\\\s+\")</code> is the standard way to get clean words from messy spacing.",
                "trap": "<code>split(\" \")</code> (one space) gives empty strings between double spaces, and without <code>trim()</code> a leading space gives an empty first word.",
            },
            {
                "n": 242, "title": "Intersection of Two Arrays II", "d": "m",
                "q": "<p>Return the common elements of two arrays, including duplicates: each element appears as many times as it shows in <b>both</b>.</p><p><b>Example:</b> <code>[1, 2, 2, 1]</code> and <code>[2, 2]</code> → <code>[2, 2]</code></p>" + lc("intersection-of-two-arrays-ii"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> for each element of one array, search and cross off a match in the other, O(n × m).</p>
<p><b>Sort + two pointers:</b> after sorting, both arrays are in order, like two sorted piles of cards.</p>
<ol>
<li>Point <code>i</code> at the start of the first, <code>j</code> at the start of the second.</li>
<li>Equal → it's common: add it and move both.</li>
<li>Different → the smaller one can't match anything later, so move only that pointer.</li>
</ol>
<p>(A HashMap of counts also works in O(n + m).)</p>""",
                "code": r'''
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Main {
    static int[] intersect(int[] nums1, int[] nums2) {
        Arrays.sort(nums1);
        Arrays.sort(nums2);
        List<Integer> common = new ArrayList<>();
        int i = 0, j = 0;
        while (i < nums1.length && j < nums2.length) {
            if (nums1[i] == nums2[j]) {
                common.add(nums1[i]);
                i++;
                j++;
            } else if (nums1[i] < nums2[j]) {
                i++;
            } else {
                j++;
            }
        }
        int[] result = new int[common.size()];
        for (int k = 0; k < result.length; k++) result[k] = common.get(k);
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(intersect(new int[]{1, 2, 2, 1}, new int[]{2, 2})));
        System.out.println(Arrays.toString(intersect(new int[]{4, 9, 5}, new int[]{9, 4, 9, 8, 4})));
        System.out.println(Arrays.toString(intersect(new int[]{1, 2}, new int[]{3})));
    }
}''',
                "stdin": "",
                "cx": ("O(n log n + m log m)", "O(1) extra besides the output"),
                "key": "Two sorted lists → walk both with two pointers, always moving the smaller one.",
                "trap": None,
            },
            {
                "n": 243, "title": "Squares of a Sorted Array", "d": "e",
                "q": "<p>Given a sorted array (it may have negatives), return the squares of each number, also sorted.</p><p><b>Example:</b> <code>[-4, -1, 0, 3, 10]</code> → <code>[0, 1, 9, 16, 100]</code></p>" + lc("squares-of-a-sorted-array"),
                "hint": None,
                "idea": """<p><b>Simple way:</b> square everything, then sort, O(n log n).</p>
<p><b>Two pointers from both ends:</b> the biggest square always comes from one of the two <b>ends</b> (the most negative or the most positive number).</p>
<ol>
<li><code>left</code> at the start, <code>right</code> at the end, and fill the result from the <b>back</b>.</li>
<li>Compare the absolute values at both ends. Square the bigger one and put it in the last free slot.</li>
<li>Move that pointer inwards.</li>
</ol>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] sortedSquares(int[] nums) {
        int n = nums.length;
        int[] result = new int[n];
        int left = 0, right = n - 1;
        for (int pos = n - 1; pos >= 0; pos--) {
            if (Math.abs(nums[left]) > Math.abs(nums[right])) {
                result[pos] = nums[left] * nums[left];
                left++;
            } else {
                result[pos] = nums[right] * nums[right];
                right--;
            }
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(sortedSquares(new int[]{-4, -1, 0, 3, 10})));
        System.out.println(Arrays.toString(sortedSquares(new int[]{-7, -3, 2, 3, 11})));
        System.out.println(Arrays.toString(sortedSquares(new int[]{-5, -3, -1})));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n) for the result"),
                "key": "Biggest values at both ends → two pointers, fill the answer from the back.",
                "trap": None,
            },
            {
                "n": 244, "title": "Running Sum of 1d Array", "d": "e",
                "q": "<p>Return an array where <code>runningSum[i]</code> = sum of <code>nums[0..i]</code>.</p><p><b>Example:</b> <code>[1, 2, 3, 4]</code> → <code>[1, 3, 6, 10]</code></p>" + lc("running-sum-of-1d-array"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> for each position, add up everything before it again, O(n²).</p>
<p><b>Prefix sum:</b> each running sum is just the previous running sum plus the current number: <code>sum[i] = sum[i − 1] + nums[i]</code>. Like a bank balance: today's balance = yesterday's balance + today's deposit.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] runningSum(int[] nums) {
        int[] result = new int[nums.length];
        result[0] = nums[0];
        for (int i = 1; i < nums.length; i++) {
            result[i] = result[i - 1] + nums[i];
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(runningSum(new int[]{1, 2, 3, 4})));
        System.out.println(Arrays.toString(runningSum(new int[]{1, 1, 1, 1, 1})));
        System.out.println(Arrays.toString(runningSum(new int[]{3, 1, 2, 10, 1})));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(n) for the result"),
                "key": "With a prefix sum array, the sum of any range <code>[i..j]</code> is <code>prefix[j] − prefix[i − 1]</code> in O(1).",
                "trap": None,
            },
            {
                "n": 245, "title": "Maximum Average Subarray I", "d": "e",
                "q": "<p>Find the contiguous subarray of length <code>k</code> with the largest average, and return that average.</p><p><b>Example:</b> <code>[1, 12, -5, -6, 50, 3]</code>, k = 4 → <code>12.75</code> (from <code>[12, -5, -6, 50]</code>)</p>" + lc("maximum-average-subarray-i"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> add up every window of k numbers from scratch, O(n × k).</p>
<p><b>Sliding window:</b> picture a frame of width k sliding one step right. Only two numbers change: one enters on the right, one leaves on the left.</p>
<ol>
<li>Sum the first k numbers.</li>
<li>For each step: <code>sum += nums[i] − nums[i − k]</code>. Keep the biggest sum.</li>
<li>Divide the biggest sum by k at the end (biggest sum = biggest average).</li>
</ol>""",
                "code": r'''
public class Main {
    static double findMaxAverage(int[] nums, int k) {
        int sum = 0;
        for (int i = 0; i < k; i++) sum += nums[i];
        int best = sum;
        for (int i = k; i < nums.length; i++) {
            sum += nums[i] - nums[i - k];     // one in, one out
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }

    public static void main(String[] args) {
        System.out.println(findMaxAverage(new int[]{1, 12, -5, -6, 50, 3}, 4));
        System.out.println(findMaxAverage(new int[]{5}, 1));
        System.out.println(findMaxAverage(new int[]{4, 2, 1, 3, 3}, 2));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Fixed-size window → add the new item, subtract the item that just left.",
                "trap": "Divide with <code>(double) best / k</code>; <code>best / k</code> would cut off the decimals.",
            },
        ]},
        {"title": "Tier 3 — Medium", "problems": [
            {
                "n": 246, "title": "Longest Substring Without Repeating Characters", "d": "m",
                "q": "<p>Find the length of the longest substring with no repeated characters.</p><p><b>Example:</b> <code>\"abcabcbb\"</code> → <code>3</code> (<code>\"abc\"</code>), <code>\"pwwkew\"</code> → <code>3</code> (<code>\"wke\"</code>)</p>" + lc("longest-substring-without-repeating-characters"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> check every substring for repeats, O(n²) or worse.</p>
<p><b>Sliding window + HashSet:</b> keep a window <code>[left..right]</code> that never has a repeat. The set holds the characters inside the window.</p>
<ol>
<li>Move <code>right</code> forward one character at a time.</li>
<li>If that character is already in the set, shrink from the left (remove <code>s[left]</code>, <code>left++</code>) until it isn't.</li>
<li>Add the character and record the window size <code>right − left + 1</code>.</li>
</ol>
<p>Each character enters and leaves the window at most once, so it's O(n).</p>""",
                "code": r'''
import java.util.HashSet;
import java.util.Set;

public class Main {
    static int lengthOfLongestSubstring(String s) {
        Set<Character> window = new HashSet<>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            while (window.contains(c)) {          // shrink until no repeat
                window.remove(s.charAt(left));
                left++;
            }
            window.add(c);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(lengthOfLongestSubstring("abcabcbb"));
        System.out.println(lengthOfLongestSubstring("bbbbb"));
        System.out.println(lengthOfLongestSubstring("pwwkew"));
        System.out.println(lengthOfLongestSubstring(""));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(k) — distinct characters in the window"),
                "key": "Variable-size window: grow on the right, shrink on the left until the window is valid again.",
                "trap": "A <b>substring</b> must be contiguous. In <code>\"pwwkew\"</code>, <code>\"pwke\"</code> is a subsequence, not a substring.",
            },
            {
                "n": 247, "title": "Product of Array Except Self", "d": "h",
                "q": "<p>Return an array where <code>answer[i]</code> is the product of all numbers except <code>nums[i]</code>. Do it in O(n) and <b>without division</b>.</p><p><b>Example:</b> <code>[1, 2, 3, 4]</code> → <code>[24, 12, 8, 6]</code></p>" + lc("product-of-array-except-self"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> for each index, multiply all the others, O(n²). Dividing the total product by <code>nums[i]</code> is not allowed (and breaks on zeros).</p>
<p><b>Left and right passes:</b> the product of everything except <code>nums[i]</code> = (product of everything to its <b>left</b>) × (product of everything to its <b>right</b>).</p>
<ol>
<li>Pass 1, left to right: <code>answer[i]</code> = product of all numbers before <code>i</code>.</li>
<li>Pass 2, right to left: keep a running <code>right</code> product and multiply it into <code>answer[i]</code>.</li>
</ol>
<p>For <code>[1, 2, 3, 4]</code>: left products <code>[1, 1, 2, 6]</code>, right products <code>[24, 12, 4, 1]</code>, multiplied → <code>[24, 12, 8, 6]</code>.</p>""",
                "code": r'''
import java.util.Arrays;

public class Main {
    static int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        answer[0] = 1;
        for (int i = 1; i < n; i++) {
            answer[i] = answer[i - 1] * nums[i - 1];   // product of the left side
        }
        int right = 1;
        for (int i = n - 1; i >= 0; i--) {
            answer[i] *= right;                       // times product of the right side
            right *= nums[i];
        }
        return answer;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(productExceptSelf(new int[]{1, 2, 3, 4})));
        System.out.println(Arrays.toString(productExceptSelf(new int[]{-1, 1, 0, -3, 3})));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1) extra besides the output"),
                "key": "\"Everything except me\" = everything on my left combined with everything on my right. Build each with one pass.",
                "trap": None,
            },
            {
                "n": 248, "title": "Container With Most Water", "d": "m",
                "q": "<p><code>height[i]</code> is the height of a vertical line at position <code>i</code>. Pick two lines that, with the x-axis, hold the most water. Return that amount: <code>width × shorter height</code>.</p><p><b>Example:</b> <code>[1, 8, 6, 2, 5, 4, 8, 3, 7]</code> → <code>49</code> (lines at 1 and 8: width 7 × height 7)</p>" + lc("container-with-most-water"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> try every pair of lines, O(n²).</p>
<p><b>Two pointers from both ends:</b> start with the widest container (first and last line). The water is limited by the <b>shorter</b> wall.</p>
<ol>
<li>Work out the area and keep the best.</li>
<li>Move the <b>shorter</b> wall inwards. Moving the taller one can never help: the width shrinks and the height is still capped by the same short wall.</li>
<li>Stop when the pointers meet.</li>
</ol>""",
                "code": r'''
public class Main {
    static int maxArea(int[] height) {
        int left = 0, right = height.length - 1, best = 0;
        while (left < right) {
            int h = Math.min(height[left], height[right]);
            best = Math.max(best, h * (right - left));
            if (height[left] < height[right]) left++;   // move the shorter wall
            else right--;
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maxArea(new int[]{1, 8, 6, 2, 5, 4, 8, 3, 7}));
        System.out.println(maxArea(new int[]{1, 1}));
        System.out.println(maxArea(new int[]{4, 3, 2, 1, 4}));
    }
}''',
                "stdin": "",
                "cx": ("O(n)", "O(1)"),
                "key": "Start wide, then always move the side that limits you.",
                "trap": None,
            },
            {
                "n": 249, "title": "3Sum", "d": "h",
                "q": "<p>Find all <b>unique</b> triplets <code>[a, b, c]</code> in the array with <code>a + b + c = 0</code>. No duplicate triplets in the answer.</p><p><b>Example:</b> <code>[-1, 0, 1, 2, -1, -4]</code> → <code>[[-1, -1, 2], [-1, 0, 1]]</code></p>" + lc("3sum"),
                "hint": None,
                "idea": """<p><b>Brute force:</b> three loops, O(n³), plus extra work to remove duplicate triplets.</p>
<p><b>Sort + two pointers:</b> fix one number, then the problem becomes "find two numbers that add to <code>−first</code>" in a sorted array, which two pointers solve in one pass.</p>
<ol>
<li>Sort the array.</li>
<li>For each <code>i</code>: skip it if <code>nums[i]</code> equals the previous number (same triplets again).</li>
<li>Set <code>left = i + 1</code>, <code>right = end</code>. Sum too small → <code>left++</code>. Too big → <code>right--</code>. Zero → save it, move both, and skip repeated values.</li>
</ol>""",
                "code": r'''
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Main {
    static List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;     // skip duplicate first numbers
            int left = i + 1, right = nums.length - 1;
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];
                if (sum < 0) left++;
                else if (sum > 0) right--;
                else {
                    result.add(Arrays.asList(nums[i], nums[left], nums[right]));
                    left++;
                    right--;
                    while (left < right && nums[left] == nums[left - 1]) left++;   // skip duplicates
                }
            }
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(threeSum(new int[]{-1, 0, 1, 2, -1, -4}));
        System.out.println(threeSum(new int[]{0, 1, 1}));
        System.out.println(threeSum(new int[]{0, 0, 0, 0}));
    }
}''',
                "stdin": "",
                "cx": ("O(n²)", "O(1) extra besides the output (sorting aside)"),
                "key": "k-Sum → sort, fix the first number(s), then two pointers for the last two.",
                "trap": "Duplicates are the hard part. Skip a repeated <code>nums[i]</code>, and after a match skip repeated <code>nums[left]</code> values.",
            },
            {
                "n": 250, "title": "Longest Common Prefix", "d": "e",
                "q": "<p>Find the longest prefix (starting part) shared by all strings in an array. Return <code>\"\"</code> if there is none.</p><p><b>Example:</b> <code>[\"flower\", \"flow\", \"flight\"]</code> → <code>\"fl\"</code></p>" + lc("longest-common-prefix"),
                "hint": None,
                "idea": """<p><b>Vertical scan:</b> line the words up on top of each other and read column by column.</p>
<ol>
<li>Take column <code>i</code> = the <code>i</code>-th character of the first word.</li>
<li>Check that every other word has the same character at <code>i</code>.</li>
<li>The first time a word is too short or has a different character, the prefix ends just before <code>i</code>.</li>
</ol>
<p>(Horizontal scan also works: start with the first word as the prefix and keep cutting it until every word starts with it.)</p>""",
                "code": r'''
public class Main {
    static String longestCommonPrefix(String[] strs) {
        if (strs.length == 0) return "";
        String first = strs[0];
        for (int i = 0; i < first.length(); i++) {
            char c = first.charAt(i);
            for (int j = 1; j < strs.length; j++) {
                if (i >= strs[j].length() || strs[j].charAt(i) != c) {
                    return first.substring(0, i);
                }
            }
        }
        return first;
    }

    public static void main(String[] args) {
        System.out.println("[" + longestCommonPrefix(new String[]{"flower", "flow", "flight"}) + "]");
        System.out.println("[" + longestCommonPrefix(new String[]{"dog", "racecar", "car"}) + "]");
        System.out.println("[" + longestCommonPrefix(new String[]{"interview", "internet", "interval"}) + "]");
    }
}''',
                "stdin": "",
                "cx": ("O(S) — S = total characters", "O(1)"),
                "key": None,
                "trap": "Check <code>i &gt;= strs[j].length()</code> before <code>charAt(i)</code>, or a shorter word throws <code>StringIndexOutOfBoundsException</code>.",
            },
        ]},
    ],
    "concepts": [
        "<code>HashMap</code> / <code>HashSet</code> for O(1) lookup",
        "Two pointers pattern",
        "Sliding window pattern",
        "Prefix sum pattern",
        "Kadane's algorithm (maximum subarray)",
        "XOR trick for finding the missing or unique number",
        "Boyer-Moore voting algorithm",
        "Sorting + two pointers combined",
    ],
    "tip": None,
    "outro": '<div class="lc-box key"><span class="lc-label">You\'re ready for DSA</span><p>Congratulations! If you have solved all 250 problems, you are ready for DSA. Your next topics: <b>Linked Lists → Stacks &amp; Queues → Binary Trees → BST → Heaps → Graphs → Dynamic Programming</b>. Continue with the <a href="../notes/dsa.html">DSA in Java notes</a> and the <a href="../cheat-sheets/dsa-leetcode.html">LeetCode cheat sheet</a>.</p></div>',
}
