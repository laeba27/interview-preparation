LEVEL = {
    "key": "arr",
    "tab": "Arrays",
    "title": "Arrays",
    "heading": "Part 2 — Arrays",
    "time": "3 days",
    "intro": "Array questions test whether you can avoid a slow loop inside a loop. The usual trick is a helper: a <code>Set</code>, an object or <code>Map</code> for fast lookups, or two pointers.",
    "parts": [
        {"title": "Arrays", "problems": [
            {
                "n": 10, "title": "Find the Largest Number", "d": "e",
                "q": "<p>Return the largest number in an array without using <code>Math.max</code>.</p><p><b>Example:</b> <code>[3, 9, 2, 7]</code> → <code>9</code></p>",
                "hint": None,
                "idea": """<p>Like a talent show judge: assume the first contestant is the best. Compare everyone else against the current best and replace it whenever someone is bigger.</p>""",
                "code": r'''
function findMax(nums) {
  let max = nums[0];
  for (const n of nums) {
    if (n > max) max = n;
  }
  return max;
}

console.log(findMax([3, 9, 2, 7]));
console.log(findMax([-5, -2, -9]));
// The built-in way, for comparison:
console.log(Math.max(...[3, 9, 2, 7]));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Start <code>max</code> at <code>nums[0]</code>, not <code>0</code>.",
                "trap": "If you start with <code>max = 0</code>, an array of only negative numbers returns 0, which is wrong.",
            },
            {
                "n": 11, "title": "Remove Duplicates", "d": "e",
                "q": "<p>Return a new array with duplicates removed, keeping the original order.</p><p><b>Example:</b> <code>[1, 2, 2, 3, 1]</code> → <code>[1, 2, 3]</code></p>",
                "hint": "A <code>Set</code> only stores each value once.",
                "idea": """<p>A <code>Set</code> is like a guest list: adding the same name twice does nothing. Put the array into a Set, then spread it back into an array.</p>
<p>The second way with <code>filter</code> keeps an item only if this is the first index where it appears.</p>""",
                "code": r'''
function removeDuplicates(arr) {
  return [...new Set(arr)];
}

function removeDuplicatesFilter(arr) {
  return arr.filter((item, index) => arr.indexOf(item) === index);
}

console.log(removeDuplicates([1, 2, 2, 3, 1]));
console.log(removeDuplicatesFilter(["a", "b", "a", "c"]));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "<code>[...new Set(arr)]</code> is the most-asked one-liner in JavaScript interviews.",
                "trap": "The <code>filter + indexOf</code> version is O(n²) because <code>indexOf</code> scans the array each time.",
            },
            {
                "n": 12, "title": "Two Sum", "d": "e", "lc": (1, "two-sum"),
                "q": "<p>Given an array and a target, return the indexes of the two numbers that add up to the target.</p><p><b>Example:</b> <code>[2, 7, 11, 15]</code>, target <code>9</code> → <code>[0, 1]</code></p>",
                "hint": "For each number, ask: have I already seen <code>target - number</code>?",
                "idea": """<p>The slow way checks every pair (O(n²)). The fast way uses a <code>Map</code> as a memory of numbers already seen and their index.</p>
<ol>
<li>For each number, work out the partner it needs: <code>target - num</code>.</li>
<li>If the partner is in the Map, you are done.</li>
<li>Otherwise save the current number and its index, and move on.</li>
</ol>""",
                "code": r'''
function twoSum(nums, target) {
  const seen = new Map(); // number -> index
  for (let i = 0; i < nums.length; i++) {
    const need = target - nums[i];
    if (seen.has(need)) return [seen.get(need), i];
    seen.set(nums[i], i);
  }
  return [];
}

console.log(twoSum([2, 7, 11, 15], 9));
console.log(twoSum([3, 2, 4], 6));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "\"Find a pair that adds up to X\" → store what you have seen in a Map and look up the partner.",
                "trap": "Check the Map <b>before</b> adding the current number, so a number cannot pair with itself.",
            },
            {
                "n": 13, "title": "Best Time to Buy and Sell Stock", "d": "e", "lc": (121, "best-time-to-buy-and-sell-stock"),
                "q": "<p><code>prices[i]</code> is the stock price on day <code>i</code>. Buy on one day and sell on a later day. Return the biggest profit, or <code>0</code>.</p><p><b>Example:</b> <code>[7, 1, 5, 3, 6, 4]</code> → <code>5</code> (buy at 1, sell at 6)</p>",
                "hint": "Track the cheapest price seen so far.",
                "idea": """<p>Walk through the days once. Remember the <b>lowest price so far</b>. On each day, the best you could earn by selling today is <code>price - lowest</code>. Keep the biggest of those.</p>""",
                "code": r'''
function maxProfit(prices) {
  let lowest = Infinity;
  let best = 0;
  for (const price of prices) {
    lowest = Math.min(lowest, price);
    best = Math.max(best, price - lowest);
  }
  return best;
}

console.log(maxProfit([7, 1, 5, 3, 6, 4]));
console.log(maxProfit([7, 6, 4, 3, 1]));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Keep a running minimum and a running best answer in one loop.",
                "trap": None,
            },
            {
                "n": 14, "title": "Move Zeroes", "d": "e", "lc": (283, "move-zeroes"),
                "q": "<p>Move all <code>0</code>s to the end of the array, keeping the order of the other numbers. Change the array in place.</p><p><b>Example:</b> <code>[0, 1, 0, 3, 12]</code> → <code>[1, 3, 12, 0, 0]</code></p>",
                "hint": "Keep a pointer to where the next non-zero number should go.",
                "idea": """<p>Use a pointer <code>pos</code> that marks the next free spot for a non-zero number. Go through the array: each time you find a non-zero number, swap it into <code>pos</code> and move <code>pos</code> forward. The zeros get pushed back naturally.</p>""",
                "code": r'''
function moveZeroes(nums) {
  let pos = 0;
  for (let i = 0; i < nums.length; i++) {
    if (nums[i] !== 0) {
      [nums[pos], nums[i]] = [nums[i], nums[pos]]; // swap
      pos++;
    }
  }
  return nums;
}

console.log(moveZeroes([0, 1, 0, 3, 12]));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "<code>[a, b] = [b, a]</code> swaps two values in one line (array destructuring).",
                "trap": "\"In place\" means change the given array. Do not create and return a new one.",
            },
            {
                "n": 15, "title": "Rotate Array", "d": "m", "lc": (189, "rotate-array"),
                "q": "<p>Rotate the array to the right by <code>k</code> steps.</p><p><b>Example:</b> <code>[1,2,3,4,5,6,7]</code>, <code>k = 3</code> → <code>[5,6,7,1,2,3,4]</code></p>",
                "hint": "Reverse the whole array, then reverse the two parts.",
                "idea": """<p>The neat trick uses three reversals:</p>
<ol>
<li>Reverse the whole array: <code>7 6 5 4 3 2 1</code></li>
<li>Reverse the first <code>k</code> items: <code>5 6 7 | 4 3 2 1</code></li>
<li>Reverse the rest: <code>5 6 7 | 1 2 3 4</code></li>
</ol>
<p>Use <code>k = k % n</code> first, because rotating by the array length brings it back to where it started.</p>""",
                "code": r'''
function rotate(nums, k) {
  const n = nums.length;
  k = k % n;
  const reverse = (start, end) => {
    while (start < end) {
      [nums[start], nums[end]] = [nums[end], nums[start]];
      start++;
      end--;
    }
  };
  reverse(0, n - 1);
  reverse(0, k - 1);
  reverse(k, n - 1);
  return nums;
}

console.log(JSON.stringify(rotate([1, 2, 3, 4, 5, 6, 7], 3)));
console.log(JSON.stringify(rotate([1, 2], 5)));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Easy version to say first: <code>[...nums.slice(-k), ...nums.slice(0, -k)]</code>. Then offer the in-place reversal.",
                "trap": "Forgetting <code>k % n</code> breaks the code when <code>k</code> is bigger than the array.",
            },
            {
                "n": 16, "title": "Contains Duplicate", "d": "e", "lc": (217, "contains-duplicate"),
                "q": "<p>Return <code>true</code> if any value appears at least twice.</p><p><b>Example:</b> <code>[1, 2, 3, 1]</code> → <code>true</code></p>",
                "hint": None,
                "idea": """<p>If you put the array into a <code>Set</code>, duplicates disappear. So if the Set is smaller than the array, there was a duplicate.</p>""",
                "code": r'''
function containsDuplicate(nums) {
  return new Set(nums).size !== nums.length;
}

console.log(containsDuplicate([1, 2, 3, 1]));
console.log(containsDuplicate([1, 2, 3, 4]));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "A Set uses <code>.size</code>, not <code>.length</code>.",
                "trap": None,
            },
            {
                "n": 17, "title": "Missing Number", "d": "e", "lc": (268, "missing-number"),
                "q": "<p>The array has <code>n</code> different numbers from <code>0</code> to <code>n</code>. One is missing. Find it.</p><p><b>Example:</b> <code>[3, 0, 1]</code> → <code>2</code></p>",
                "hint": "What should the numbers add up to?",
                "idea": """<p>The numbers 0 to n should add up to <code>n × (n + 1) / 2</code> (the classic school formula). Subtract the actual sum of the array. The difference is the missing number.</p>""",
                "code": r'''
function missingNumber(nums) {
  const n = nums.length;
  const expected = (n * (n + 1)) / 2;
  const actual = nums.reduce((sum, x) => sum + x, 0);
  return expected - actual;
}

console.log(missingNumber([3, 0, 1]));
console.log(missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Sum of 0..n = <code>n * (n + 1) / 2</code>.",
                "trap": "Always give <code>reduce</code> a starting value (<code>0</code> here). Without it, an empty array throws an error.",
            },
            {
                "n": 18, "title": "Maximum Subarray (Kadane's Algorithm)", "d": "m", "lc": (53, "maximum-subarray"),
                "q": "<p>Find the part of the array (in a row) with the biggest sum, and return that sum.</p><p><b>Example:</b> <code>[-2, 1, -3, 4, -1, 2, 1, -5, 4]</code> → <code>6</code> (<code>[4, -1, 2, 1]</code>)</p>",
                "hint": "At each number, decide: continue the current run, or start fresh here?",
                "idea": """<p>Think of carrying a running total. If the total so far has become negative, it can only drag the next numbers down, so throw it away and start again from the current number.</p>
<p><code>current = max(num, current + num)</code>, and keep the best <code>current</code> you ever see.</p>""",
                "code": r'''
function maxSubArray(nums) {
  let current = nums[0];
  let best = nums[0];
  for (let i = 1; i < nums.length; i++) {
    current = Math.max(nums[i], current + nums[i]);
    best = Math.max(best, current);
  }
  return best;
}

console.log(maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]));
console.log(maxSubArray([-3, -1, -2]));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Name it in the interview: \"This is Kadane's algorithm.\"",
                "trap": "Start with <code>nums[0]</code>, not <code>0</code>, so an all-negative array returns the largest negative number.",
            },
            {
                "n": 19, "title": "Merge Two Sorted Arrays", "d": "e", "lc": (88, "merge-sorted-array"),
                "q": "<p>Merge two sorted arrays into one sorted array.</p><p><b>Example:</b> <code>[1, 3, 5]</code> and <code>[2, 4, 6]</code> → <code>[1, 2, 3, 4, 5, 6]</code></p>",
                "hint": "One pointer per array; always take the smaller front item.",
                "idea": """<p>Like merging two sorted queues of people by height: look at the front person of each queue and let the shorter one go first. When one queue is empty, the rest of the other queue joins at the end.</p>""",
                "code": r'''
function mergeSorted(a, b) {
  const result = [];
  let i = 0;
  let j = 0;
  while (i < a.length && j < b.length) {
    if (a[i] <= b[j]) result.push(a[i++]);
    else result.push(b[j++]);
  }
  return [...result, ...a.slice(i), ...b.slice(j)];
}

console.log(mergeSorted([1, 3, 5], [2, 4, 6]));
console.log(mergeSorted([1, 2], [3, 4, 5, 6]));
''',
                "cx": ("O(n + m)", "O(n + m)"),
                "key": "This is the \"merge\" step of merge sort.",
                "trap": "<code>[...a, ...b].sort()</code> is wrong for numbers: <code>sort()</code> compares as text, so <code>10</code> comes before <code>9</code>. Use <code>sort((x, y) =&gt; x - y)</code>.",
            },
            {
                "n": 20, "title": "Chunk an Array", "d": "e", "lc": (2677, "chunk-array"),
                "q": "<p>Split an array into groups of size <code>size</code>. The last group can be smaller.</p><p><b>Example:</b> <code>[1,2,3,4,5]</code>, size <code>2</code> → <code>[[1,2],[3,4],[5]]</code></p>",
                "hint": None,
                "idea": """<p>Jump through the array <code>size</code> steps at a time. At each stop, <code>slice</code> out the next group. <code>slice</code> never goes past the end, so the last smaller group works automatically.</p>""",
                "code": r'''
function chunk(arr, size) {
  const result = [];
  for (let i = 0; i < arr.length; i += size) {
    result.push(arr.slice(i, i + size));
  }
  return result;
}

console.log(JSON.stringify(chunk([1, 2, 3, 4, 5], 2)));
console.log(JSON.stringify(chunk([1, 2, 3], 5)));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "<code>slice(start, end)</code> stops before <code>end</code> and never throws if <code>end</code> is too big.",
                "trap": None,
            },
            {
                "n": 21, "title": "Product of Array Except Self", "d": "m", "lc": (238, "product-of-array-except-self"),
                "q": "<p>Return an array where each item is the product of all the <b>other</b> numbers. Do not use division.</p><p><b>Example:</b> <code>[1, 2, 3, 4]</code> → <code>[24, 12, 8, 6]</code></p>",
                "hint": "Everything to the left × everything to the right.",
                "idea": """<p>For each position, the answer is (product of everything on its left) × (product of everything on its right).</p>
<ol>
<li>Left pass: fill <code>result[i]</code> with the product of everything before <code>i</code>.</li>
<li>Right pass: walk backwards with a running product of everything after <code>i</code>, and multiply it in.</li>
</ol>""",
                "code": r'''
function productExceptSelf(nums) {
  const n = nums.length;
  const result = new Array(n).fill(1);
  let left = 1;
  for (let i = 0; i < n; i++) {
    result[i] = left;
    left *= nums[i];
  }
  let right = 1;
  for (let i = n - 1; i >= 0; i--) {
    result[i] *= right;
    right *= nums[i];
  }
  return result;
}

console.log(productExceptSelf([1, 2, 3, 4]));
''',
                "cx": ("O(n)", "O(1) extra"),
                "key": "\"Prefix and suffix\" products (or sums) come up again and again.",
                "trap": "Dividing the total product by each number fails when the array has a 0, which is why division is not allowed.",
            },
        ]},
    ],
    "concepts": [
        "<code>Set</code> for duplicates, <code>Map</code> for \"seen before\" lookups",
        "Two pointers and in-place swaps with destructuring",
        "Running min / max / total in a single loop",
        "<code>reduce</code>, <code>slice</code>, spread <code>...</code>",
        "Prefix and suffix passes",
    ],
    "tip": ("warn", "<code>arr.sort()</code> without a compare function sorts numbers as text. Always write <code>arr.sort((a, b) =&gt; a - b)</code> for numbers."),
}
