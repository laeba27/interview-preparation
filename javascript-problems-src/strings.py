LEVEL = {
    "key": "str",
    "tab": "Strings",
    "title": "Strings",
    "heading": "Part 1 — Strings",
    "time": "2 days",
    "intro": "String questions are the most common warm-up in a JavaScript interview. Most of them use the same few tools: <code>split</code>, <code>join</code>, a <code>for</code> loop, two pointers, or a counting object.",
    "parts": [
        {"title": "Strings", "problems": [
            {
                "n": 1, "title": "Reverse a String", "d": "e", "lc": (344, "reverse-string"),
                "q": "<p>Write a function that takes a string and returns it reversed.</p><p><b>Example:</b> <code>\"hello\"</code> → <code>\"olleh\"</code></p>",
                "hint": "Strings have no <code>reverse()</code>, but arrays do.",
                "idea": """<p>Think of the word as a row of letter tiles. Turn the row into an array, flip it, and glue it back together.</p>
<ol>
<li><code>split("")</code> turns the string into an array of characters.</li>
<li><code>reverse()</code> flips the array.</li>
<li><code>join("")</code> glues it back into a string.</li>
</ol>
<p>Interviewers often ask for a second way without built-ins: walk from the last character to the first and add each one to a new string.</p>""",
                "code": r'''
// Way 1: built-in methods
function reverseString(str) {
  return str.split("").reverse().join("");
}

// Way 2: a plain loop (no built-ins)
function reverseLoop(str) {
  let result = "";
  for (let i = str.length - 1; i >= 0; i--) {
    result += str[i];
  }
  return result;
}

console.log(reverseString("hello"));
console.log(reverseLoop("JavaScript"));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "<code>split(\"\") → reverse() → join(\"\")</code> is the one-line answer. Always be ready to also write the loop version.",
                "trap": "<code>split(\"\")</code> breaks emojis and some accented letters into two pieces. <code>[...str].reverse().join(\"\")</code> handles them correctly.",
            },
            {
                "n": 2, "title": "Valid Palindrome", "d": "e", "lc": (125, "valid-palindrome"),
                "q": "<p>A palindrome reads the same forwards and backwards. Ignore case, spaces and punctuation. Return <code>true</code> or <code>false</code>.</p><p><b>Example:</b> <code>\"A man, a plan, a canal: Panama\"</code> → <code>true</code></p>",
                "hint": "Clean the string first, then compare from both ends.",
                "idea": """<p>First clean the string: make it lowercase and keep only letters and digits. Then use <b>two pointers</b>, one at the start and one at the end, and move them towards each other. If two characters ever differ, it is not a palindrome.</p>""",
                "code": r'''
function isPalindrome(s) {
  const clean = s.toLowerCase().replace(/[^a-z0-9]/g, "");
  let left = 0;
  let right = clean.length - 1;
  while (left < right) {
    if (clean[left] !== clean[right]) return false;
    left++;
    right--;
  }
  return true;
}

console.log(isPalindrome("A man, a plan, a canal: Panama"));
console.log(isPalindrome("race a car"));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "The regex <code>/[^a-z0-9]/g</code> means \"anything that is NOT a letter or digit\", everywhere in the string.",
                "trap": "The short answer <code>clean === clean.split(\"\").reverse().join(\"\")</code> also works, but the two-pointer version is what interviewers want to see.",
            },
            {
                "n": 3, "title": "Count Vowels", "d": "e",
                "q": "<p>Return how many vowels (a, e, i, o, u) a string has. Upper and lower case both count.</p><p><b>Example:</b> <code>\"Hello World\"</code> → <code>3</code></p>",
                "hint": None,
                "idea": """<p>Keep the vowels in a string <code>\"aeiou\"</code>. Go through each character, make it lowercase, and check if the vowel string <code>includes</code> it.</p>""",
                "code": r'''
function countVowels(str) {
  const vowels = "aeiou";
  let count = 0;
  for (const ch of str.toLowerCase()) {
    if (vowels.includes(ch)) count++;
  }
  return count;
}

console.log(countVowels("Hello World"));
console.log(countVowels("JAVASCRIPT"));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "<code>for (const ch of str)</code> is the cleanest way to loop over the characters of a string.",
                "trap": None,
            },
            {
                "n": 4, "title": "Valid Anagram", "d": "e", "lc": (242, "valid-anagram"),
                "q": "<p>Two words are anagrams if they use exactly the same letters the same number of times. Return <code>true</code> if <code>s</code> and <code>t</code> are anagrams.</p><p><b>Example:</b> <code>\"listen\", \"silent\"</code> → <code>true</code></p>",
                "hint": "Count the letters of the first word, then \"un-count\" them with the second.",
                "idea": """<p>Think of a bag of letter tiles. Put every letter of <code>s</code> into the bag (count +1). Then take out every letter of <code>t</code> (count −1). If a letter is missing from the bag, the answer is <code>false</code>.</p>
<p>If the lengths are different, they can never be anagrams, so check that first.</p>""",
                "code": r'''
function isAnagram(s, t) {
  if (s.length !== t.length) return false;
  const count = {};
  for (const ch of s) {
    count[ch] = (count[ch] || 0) + 1;
  }
  for (const ch of t) {
    if (!count[ch]) return false;
    count[ch]--;
  }
  return true;
}

console.log(isAnagram("listen", "silent"));
console.log(isAnagram("rat", "car"));
''',
                "cx": ("O(n)", "O(1) — at most 26 letters"),
                "key": "<code>count[ch] = (count[ch] || 0) + 1</code> is the standard counting pattern. You will use it in many problems.",
                "trap": "Sorting both strings and comparing also works, but it is O(n log n). Mention it, then give the counting answer.",
            },
            {
                "n": 5, "title": "First Unique Character", "d": "e", "lc": (387, "first-unique-character-in-a-string"),
                "q": "<p>Return the index of the first character that appears only once. Return <code>-1</code> if there is none.</p><p><b>Example:</b> <code>\"leetcode\"</code> → <code>0</code> (the letter <code>l</code>), <code>\"aabb\"</code> → <code>-1</code></p>",
                "hint": "You need two passes over the string.",
                "idea": """<ol>
<li><b>First pass:</b> count how many times each character appears.</li>
<li><b>Second pass:</b> go through the string again in order. The first character with a count of 1 is the answer.</li>
</ol>""",
                "code": r'''
function firstUniqChar(s) {
  const count = {};
  for (const ch of s) count[ch] = (count[ch] || 0) + 1;
  for (let i = 0; i < s.length; i++) {
    if (count[s[i]] === 1) return i;
  }
  return -1;
}

console.log(firstUniqChar("leetcode"));
console.log(firstUniqChar("loveleetcode"));
console.log(firstUniqChar("aabb"));
''',
                "cx": ("O(n)", "O(1)"),
                "key": "\"Count first, then check in order\" solves most \"first unique / first repeating\" questions.",
                "trap": None,
            },
            {
                "n": 6, "title": "Capitalize Each Word", "d": "e",
                "q": "<p>Make the first letter of every word uppercase.</p><p><b>Example:</b> <code>\"hello world from js\"</code> → <code>\"Hello World From Js\"</code></p>",
                "hint": None,
                "idea": """<p>Split the sentence into words with <code>split(\" \")</code>. For each word, take the first letter, make it uppercase, and add the rest of the word with <code>slice(1)</code>. Then join the words back with spaces.</p>""",
                "code": r'''
function capitalizeWords(sentence) {
  return sentence
    .split(" ")
    .map(word => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");
}

console.log(capitalizeWords("hello world from js"));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "<code>split → map → join</code> is the pattern for changing every word in a sentence.",
                "trap": "Use <code>charAt(0)</code> instead of <code>word[0]</code>. On an empty string <code>word[0]</code> is <code>undefined</code> and <code>.toUpperCase()</code> crashes, while <code>charAt(0)</code> returns <code>\"\"</code>.",
            },
            {
                "n": 7, "title": "Longest Common Prefix", "d": "e", "lc": (14, "longest-common-prefix"),
                "q": "<p>Find the longest starting part that all the words share.</p><p><b>Example:</b> <code>[\"flower\", \"flow\", \"flight\"]</code> → <code>\"fl\"</code></p>",
                "hint": "Start with the first word as the answer and keep cutting it shorter.",
                "idea": """<p>Assume the whole first word is the prefix. For every other word, while that word does not start with the prefix, cut the last letter off the prefix. Whatever is left at the end is shared by all the words.</p>""",
                "code": r'''
function longestCommonPrefix(words) {
  if (words.length === 0) return "";
  let prefix = words[0];
  for (const word of words) {
    while (!word.startsWith(prefix)) {
      prefix = prefix.slice(0, -1);
    }
  }
  return prefix;
}

console.log(longestCommonPrefix(["flower", "flow", "flight"]));
console.log(longestCommonPrefix(["dog", "racecar", "car"]) || "(empty)");
''',
                "cx": ("O(n · m)", "O(1)"),
                "key": "<code>slice(0, -1)</code> removes the last character of a string.",
                "trap": None,
            },
            {
                "n": 8, "title": "Valid Parentheses", "d": "e", "lc": (20, "valid-parentheses"),
                "q": "<p>A string has only <code>()[]{}</code>. Return <code>true</code> if every bracket is closed by the same type, in the right order.</p><p><b>Example:</b> <code>\"([]{})\"</code> → <code>true</code>, <code>\"(]\"</code> → <code>false</code></p>",
                "hint": "Use a stack (an array with push and pop).",
                "idea": """<p>A <b>stack</b> is like a pile of plates: the last plate you put on is the first you take off.</p>
<ol>
<li>When you see an opening bracket, push it on the stack.</li>
<li>When you see a closing bracket, pop the top of the stack. It must be the matching opening bracket.</li>
<li>At the end the stack must be empty, otherwise something was never closed.</li>
</ol>""",
                "code": r'''
function isValid(s) {
  const pairs = { ")": "(", "]": "[", "}": "{" };
  const stack = [];
  for (const ch of s) {
    if (ch === "(" || ch === "[" || ch === "{") {
      stack.push(ch);
    } else if (stack.pop() !== pairs[ch]) {
      return false;
    }
  }
  return stack.length === 0;
}

console.log(isValid("([]{})"));
console.log(isValid("(]"));
console.log(isValid("(("));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Anything about \"matching pairs\" or \"undo the last thing\" usually means a stack.",
                "trap": "Do not forget the final check. <code>\"((\"</code> never fails inside the loop, but the stack is not empty.",
            },
            {
                "n": 9, "title": "Longest Substring Without Repeating Characters", "d": "m", "lc": (3, "longest-substring-without-repeating-characters"),
                "q": "<p>Find the length of the longest part of the string (in a row) with no repeated characters.</p><p><b>Example:</b> <code>\"abcabcbb\"</code> → <code>3</code> (<code>\"abc\"</code>)</p>",
                "hint": "Sliding window: a left and a right pointer, plus a Set.",
                "idea": """<p>Imagine a window that slides over the string. The <b>right</b> edge moves forward one character at a time. A <code>Set</code> holds the characters inside the window.</p>
<ol>
<li>If the new character is already in the Set, move the <b>left</b> edge forward (removing characters) until it is gone.</li>
<li>Add the new character and record the window size if it is the biggest so far.</li>
</ol>""",
                "code": r'''
function lengthOfLongestSubstring(s) {
  const seen = new Set();
  let left = 0;
  let best = 0;
  for (let right = 0; right < s.length; right++) {
    while (seen.has(s[right])) {
      seen.delete(s[left]);
      left++;
    }
    seen.add(s[right]);
    best = Math.max(best, right - left + 1);
  }
  return best;
}

console.log(lengthOfLongestSubstring("abcabcbb"));
console.log(lengthOfLongestSubstring("bbbbb"));
console.log(lengthOfLongestSubstring("pwwkew"));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "The window size is always <code>right - left + 1</code>.",
                "trap": "Each character is added and removed at most once, so this is O(n), not O(n²), even with the inner <code>while</code>.",
            },
        ]},
    ],
    "concepts": [
        "<code>split</code>, <code>join</code>, <code>reverse</code>, <code>slice</code>, <code>startsWith</code>, <code>includes</code>",
        "Counting characters with an object",
        "Two pointers from both ends",
        "Stacks with <code>push</code> and <code>pop</code>",
        "Sliding window with a <code>Set</code>",
    ],
    "tip": ("tip", "In an interview, say your plan out loud before you type. \"I'll count the letters in an object, then check them\" earns marks even before the code works."),
}
