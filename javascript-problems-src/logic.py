LEVEL = {
    "key": "logic",
    "tab": "Numbers & Logic",
    "title": "Numbers, Objects & Logic",
    "heading": "Part 3 — Numbers, Objects & Logic",
    "time": "2 days",
    "intro": "Classic logic questions that every interviewer knows. They are short, so the interviewer watches how cleanly you write them and whether you think about edge cases.",
    "parts": [
        {"title": "Numbers, Objects & Logic", "problems": [
            {
                "n": 22, "title": "FizzBuzz", "d": "e", "lc": (412, "fizz-buzz"),
                "q": "<p>For numbers 1 to n: print <code>Fizz</code> if divisible by 3, <code>Buzz</code> if divisible by 5, <code>FizzBuzz</code> if both, otherwise the number.</p>",
                "hint": "Check the \"both\" case first.",
                "idea": """<p><code>%</code> gives the remainder. <code>i % 3 === 0</code> means i divides evenly by 3. Check 15 (both) first, otherwise a number like 15 would stop at \"Fizz\".</p>""",
                "code": r'''
function fizzBuzz(n) {
  const out = [];
  for (let i = 1; i <= n; i++) {
    if (i % 15 === 0) out.push("FizzBuzz");
    else if (i % 3 === 0) out.push("Fizz");
    else if (i % 5 === 0) out.push("Buzz");
    else out.push(String(i));
  }
  return out;
}

console.log(fizzBuzz(15).join(" "));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Order of conditions matters: most specific first.",
                "trap": None,
            },
            {
                "n": 23, "title": "Fibonacci Number", "d": "e", "lc": (509, "fibonacci-number"),
                "q": "<p>The Fibonacci series is 0, 1, 1, 2, 3, 5, 8, … where each number is the sum of the two before it. Return the n-th number.</p><p><b>Example:</b> <code>n = 6</code> → <code>8</code></p>",
                "hint": "You only need to remember the last two numbers.",
                "idea": """<p>The recursive answer <code>fib(n-1) + fib(n-2)</code> is short but very slow, because it works out the same numbers again and again.</p>
<p>The loop version keeps just two variables, <code>a</code> and <code>b</code>, and moves them forward n times.</p>""",
                "code": r'''
// Loop version: fast
function fib(n) {
  let a = 0;
  let b = 1;
  for (let i = 0; i < n; i++) {
    [a, b] = [b, a + b];
  }
  return a;
}

// Recursive version: easy to read, but O(2^n)
function fibRecursive(n) {
  if (n < 2) return n;
  return fibRecursive(n - 1) + fibRecursive(n - 2);
}

console.log(fib(6), fib(10), fib(50));
console.log(fibRecursive(10));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Show both versions and explain why the loop is faster. That is usually the real question.",
                "trap": "The recursive version takes seconds for n = 40. Add memoization (see #35) if you must keep recursion.",
            },
            {
                "n": 24, "title": "Check if a Number is Prime", "d": "e",
                "q": "<p>Return <code>true</code> if <code>n</code> is prime (only divisible by 1 and itself).</p><p><b>Example:</b> <code>7</code> → <code>true</code>, <code>9</code> → <code>false</code></p>",
                "hint": "You only need to check divisors up to √n.",
                "idea": """<p>Divisors come in pairs: for 36, 2 × 18, 3 × 12, 4 × 9, 6 × 6. One number in every pair is at most √n. So if nothing up to √n divides n, nothing bigger will either.</p>""",
                "code": r'''
function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}

console.log(isPrime(7), isPrime(9), isPrime(1), isPrime(97));
''',
                "cx": ("O(√n)", "O(1)"),
                "key": "<code>i * i &lt;= n</code> is the same as <code>i &lt;= Math.sqrt(n)</code>, without the square root.",
                "trap": "0 and 1 are not prime. Handle them first.",
            },
            {
                "n": 25, "title": "Palindrome Number", "d": "e", "lc": (9, "palindrome-number"),
                "q": "<p>Return <code>true</code> if an integer reads the same backwards. Try it without converting to a string.</p><p><b>Example:</b> <code>121</code> → <code>true</code>, <code>-121</code> → <code>false</code></p>",
                "hint": "<code>x % 10</code> gives the last digit; <code>Math.floor(x / 10)</code> removes it.",
                "idea": """<p>Build the reversed number digit by digit: take the last digit with <code>% 10</code>, add it to <code>reversed × 10</code>, and chop the digit off. Then compare with the original.</p>""",
                "code": r'''
function isPalindromeNumber(x) {
  if (x < 0) return false;
  let original = x;
  let reversed = 0;
  while (x > 0) {
    reversed = reversed * 10 + (x % 10);
    x = Math.floor(x / 10);
  }
  return original === reversed;
}

console.log(isPalindromeNumber(121), isPalindromeNumber(-121), isPalindromeNumber(10));
''',
                "cx": ("O(digits)", "O(1)"),
                "key": "Last digit: <code>x % 10</code>. Remove last digit: <code>Math.floor(x / 10)</code>.",
                "trap": "In JavaScript, <code>x / 10</code> gives a decimal. You must use <code>Math.floor</code>, unlike Java or C.",
            },
            {
                "n": 26, "title": "Group Anagrams", "d": "m", "lc": (49, "group-anagrams"),
                "q": "<p>Group words that are anagrams of each other.</p><p><b>Example:</b> <code>[\"eat\",\"tea\",\"tan\",\"ate\",\"nat\",\"bat\"]</code> → <code>[[\"eat\",\"tea\",\"ate\"],[\"tan\",\"nat\"],[\"bat\"]]</code></p>",
                "hint": "Anagrams look identical once their letters are sorted.",
                "idea": """<p>Sort the letters of each word: \"eat\", \"tea\" and \"ate\" all become \"aet\". Use that sorted word as a key in a <code>Map</code>, and push each word into the list for its key.</p>""",
                "code": r'''
function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.split("").sort().join("");
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

console.log(JSON.stringify(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])));
''',
                "cx": ("O(n · k log k)", "O(n · k)"),
                "key": "\"Group things that are the same in some way\" → build a key, use a Map of key → list.",
                "trap": None,
            },
            {
                "n": 27, "title": "Most Frequent Element", "d": "e",
                "q": "<p>Return the item that appears most often in an array.</p><p><b>Example:</b> <code>[\"a\", \"b\", \"a\", \"c\", \"a\", \"b\"]</code> → <code>\"a\"</code></p>",
                "hint": None,
                "idea": """<p>Count every item with the counting pattern, and keep track of the winner while you count, so you only need one loop.</p>""",
                "code": r'''
function mostFrequent(arr) {
  const count = {};
  let best = null;
  let bestCount = 0;
  for (const item of arr) {
    count[item] = (count[item] || 0) + 1;
    if (count[item] > bestCount) {
      bestCount = count[item];
      best = item;
    }
  }
  return best;
}

console.log(mostFrequent(["a", "b", "a", "c", "a", "b"]));
console.log(mostFrequent([3, 1, 3, 2, 1, 1]));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Interviewers often follow up with \"top K most frequent\" (LeetCode 347): count, then sort the entries by count.",
                "trap": "Object keys are always strings, so <code>3</code> and <code>\"3\"</code> are counted together. Use a <code>Map</code> if the type matters.",
            },
            {
                "n": 28, "title": "Binary Search", "d": "e", "lc": (704, "binary-search"),
                "q": "<p>Find the index of <code>target</code> in a <b>sorted</b> array. Return <code>-1</code> if it is not there.</p><p><b>Example:</b> <code>[-1, 0, 3, 5, 9, 12]</code>, target <code>9</code> → <code>4</code></p>",
                "hint": "Look at the middle and throw away half each time.",
                "idea": """<p>Like finding a word in a dictionary: open in the middle; if your word comes later, ignore the first half, otherwise ignore the second half. Repeat until found or nothing is left.</p>""",
                "code": r'''
function search(nums, target) {
  let low = 0;
  let high = nums.length - 1;
  while (low <= high) {
    const mid = Math.floor((low + high) / 2);
    if (nums[mid] === target) return mid;
    if (nums[mid] < target) low = mid + 1;
    else high = mid - 1;
  }
  return -1;
}

console.log(search([-1, 0, 3, 5, 9, 12], 9));
console.log(search([-1, 0, 3, 5, 9, 12], 2));
''',
                "cx": ("O(log n)", "O(1)"),
                "key": "Binary search only works on sorted data. The loop condition is <code>low &lt;= high</code>.",
                "trap": "Forgetting <code>+ 1</code> / <code>- 1</code> when moving <code>low</code> / <code>high</code> causes an endless loop.",
            },
            {
                "n": 29, "title": "Climbing Stairs", "d": "e", "lc": (70, "climbing-stairs"),
                "q": "<p>You can climb 1 or 2 steps at a time. In how many different ways can you reach step <code>n</code>?</p><p><b>Example:</b> <code>n = 3</code> → <code>3</code> (1+1+1, 1+2, 2+1)</p>",
                "hint": "To reach step n you came from step n−1 or step n−2.",
                "idea": """<p>Ways to reach step n = ways to reach step n−1 + ways to reach step n−2. That is the Fibonacci pattern again, so the same two-variable loop solves it. This is the gentlest introduction to <b>dynamic programming</b>.</p>""",
                "code": r'''
function climbStairs(n) {
  let oneBack = 1; // ways to reach step 1
  let twoBack = 1; // ways to reach step 0
  for (let i = 2; i <= n; i++) {
    [twoBack, oneBack] = [oneBack, oneBack + twoBack];
  }
  return oneBack;
}

console.log(climbStairs(2), climbStairs(3), climbStairs(5));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "Dynamic programming = build the answer from answers to smaller versions of the same problem.",
                "trap": None,
            },
        ]},
    ],
    "concepts": [
        "<code>%</code> for divisibility and digits, <code>Math.floor</code> for whole-number division",
        "Recursion vs a loop, and why the loop is faster",
        "Grouping with a <code>Map</code> of key → list",
        "Binary search on sorted data",
        "A first look at dynamic programming",
    ],
    "tip": None,
}
