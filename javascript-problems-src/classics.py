LEVEL = {
    "key": "js",
    "tab": "JS Classics",
    "title": "JavaScript Classics",
    "heading": "Part 4 — JavaScript-Specific Classics",
    "time": "3 days",
    "intro": "These questions are asked only in JavaScript interviews. They test closures, <code>this</code>, promises and timers rather than algorithms. Most are from LeetCode's \"30 Days of JavaScript\" list.",
    "parts": [
        {"title": "JavaScript Classics", "problems": [
            {
                "n": 30, "title": "Counter (Closure)", "d": "e", "lc": (2620, "counter"),
                "q": "<p>Write <code>createCounter(n)</code> that returns a function. The first call returns <code>n</code>, then <code>n + 1</code>, <code>n + 2</code>, and so on.</p>",
                "hint": "The inner function can remember a variable from the outer function.",
                "idea": """<p>A <b>closure</b> is a function that remembers the variables around it, even after the outer function has finished. Think of it as a backpack the inner function carries everywhere.</p>
<p>Here the backpack holds <code>n</code>. Each call returns <code>n</code> and then adds 1 to it.</p>""",
                "code": r'''
function createCounter(n) {
  return function () {
    return n++;
  };
}

const counter = createCounter(10);
console.log(counter(), counter(), counter());

const other = createCounter(0);
console.log(other()); // separate backpack, separate count
''',
                "cx": ("O(1)", "O(1)"),
                "key": "<code>n++</code> returns the old value, then adds 1. <code>++n</code> adds first, then returns.",
                "trap": "Each call to <code>createCounter</code> makes a brand-new closure with its own <code>n</code>.",
            },
            {
                "n": 31, "title": "Flatten a Nested Array", "d": "m", "lc": (2625, "flatten-deeply-nested-array"),
                "q": "<p>Turn a nested array into a flat one, without using <code>arr.flat()</code>.</p><p><b>Example:</b> <code>[1, [2, [3, [4]], 5]]</code> → <code>[1, 2, 3, 4, 5]</code></p>",
                "hint": "If an item is itself an array, flatten it the same way (recursion).",
                "idea": """<p>Go through each item. If it is a number, add it to the result. If it is an array, call the same function on it and add everything it returns. That is <b>recursion</b>: the function solves smaller copies of the same problem.</p>""",
                "code": r'''
function flatten(arr) {
  const result = [];
  for (const item of arr) {
    if (Array.isArray(item)) {
      result.push(...flatten(item));
    } else {
      result.push(item);
    }
  }
  return result;
}

console.log(flatten([1, [2, [3, [4]], 5]]));
// Built-in, for comparison:
console.log([1, [2, [3, [4]], 5]].flat(Infinity));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Use <code>Array.isArray(x)</code> to check for an array. <code>typeof []</code> is <code>\"object\"</code>.",
                "trap": "A common follow-up is a <code>depth</code> argument: only flatten while <code>depth &gt; 0</code> and pass <code>depth - 1</code> down.",
            },
            {
                "n": 32, "title": "Write Your Own map()", "d": "e", "lc": (2635, "apply-transform-over-each-element-in-array"),
                "q": "<p>Add <code>myMap</code> to all arrays so it works like the built-in <code>map</code>.</p><p><b>Example:</b> <code>[1, 2, 3].myMap(x =&gt; x * 2)</code> → <code>[2, 4, 6]</code></p>",
                "hint": "Methods added to <code>Array.prototype</code> are available on every array. Inside, <code>this</code> is the array.",
                "idea": """<p>This is called a <b>polyfill</b>: your own version of a built-in method. Make a new empty array, call the callback on each item with <code>(item, index, array)</code>, and push the result.</p>""",
                "code": r'''
Array.prototype.myMap = function (callback) {
  const result = [];
  for (let i = 0; i < this.length; i++) {
    result.push(callback(this[i], i, this));
  }
  return result;
};

console.log([1, 2, 3].myMap(x => x * 2));
console.log(["a", "b"].myMap((x, i) => x + i));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Use a normal <code>function</code>, not an arrow function, so <code>this</code> points to the array.",
                "trap": "<code>map</code> never changes the original array; it always returns a new one.",
            },
            {
                "n": 33, "title": "Write Your Own filter() and reduce()", "d": "e", "lc": (2626, "array-reduce-transformation"),
                "q": "<p>Write <code>myFilter</code> and <code>myReduce</code> that work like the built-in methods.</p>",
                "hint": "<code>reduce</code> carries one value (the accumulator) through the whole loop.",
                "idea": """<p><b>filter</b>: keep an item only when the callback returns true.</p>
<p><b>reduce</b>: start with an initial value. For each item, replace the accumulator with <code>callback(acc, item)</code>. Return the final accumulator. If no initial value is given, the first item becomes the starting value.</p>""",
                "code": r'''
Array.prototype.myFilter = function (callback) {
  const result = [];
  for (let i = 0; i < this.length; i++) {
    if (callback(this[i], i, this)) result.push(this[i]);
  }
  return result;
};

Array.prototype.myReduce = function (callback, initial) {
  let start = 0;
  let acc = initial;
  if (arguments.length < 2) {
    if (this.length === 0) throw new TypeError("Reduce of empty array with no initial value");
    acc = this[0];
    start = 1;
  }
  for (let i = start; i < this.length; i++) {
    acc = callback(acc, this[i], i, this);
  }
  return acc;
};

console.log([1, 2, 3, 4, 5].myFilter(x => x % 2 === 0));
console.log([1, 2, 3, 4].myReduce((sum, x) => sum + x, 0));
console.log([1, 2, 3, 4].myReduce((sum, x) => sum + x));
''',
                "cx": ("O(n)", "O(n) for filter, O(1) for reduce"),
                "key": "<code>arguments.length</code> tells you how many arguments were really passed, which is how you know if <code>initial</code> was given.",
                "trap": "Checking <code>initial === undefined</code> is wrong: someone could pass <code>undefined</code> on purpose.",
            },
            {
                "n": 34, "title": "Debounce", "d": "m", "lc": (2627, "debounce"),
                "q": "<p>Write <code>debounce(fn, delay)</code>. The returned function waits until it has not been called for <code>delay</code> ms, then runs <code>fn</code> once with the last arguments.</p><p><b>Use:</b> a search box that calls the API only after the user stops typing.</p>",
                "hint": "Every new call cancels the previous timer.",
                "idea": """<p>Think of a lift door: every time someone walks in, the door's timer restarts. It only closes after nobody has come in for a few seconds.</p>
<ol>
<li>Keep a <code>timer</code> variable in a closure.</li>
<li>On every call, <code>clearTimeout</code> the old timer and start a new one.</li>
<li>Only the last call's timer survives and runs <code>fn</code>.</li>
</ol>""",
                "code": r'''
function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

const search = debounce(text => console.log("Searching for:", text), 100);
search("j");
search("ja");
search("jav");                                 // only this one runs
setTimeout(() => search("javascript"), 300);   // a later, separate call
''',
                "cx": ("O(1) per call", "O(1)"),
                "key": "Debounce = wait for a pause. Throttle = run at most once every X ms (e.g. a scroll handler).",
                "trap": "Use <code>...args</code> and <code>fn.apply(this, args)</code> so the original arguments and <code>this</code> are passed through.",
            },
            {
                "n": 35, "title": "Memoize", "d": "m", "lc": (2623, "memoize"),
                "q": "<p>Write <code>memoize(fn)</code>. It returns a function that gives the same result as <code>fn</code>, but never calls <code>fn</code> twice with the same arguments.</p>",
                "hint": "Store results in a cache, keyed by the arguments.",
                "idea": """<p>Like a student who writes answers in a notebook. Before solving a question, check the notebook. If the answer is there, read it out instead of solving again.</p>
<p>Turn the arguments into a key with <code>JSON.stringify(args)</code> and store results in a <code>Map</code>.</p>""",
                "code": r'''
function memoize(fn) {
  const cache = new Map();
  return function (...args) {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const result = fn(...args);
    cache.set(key, result);
    return result;
  };
}

let calls = 0;
const slowAdd = (a, b) => { calls++; return a + b; };
const add = memoize(slowAdd);

console.log(add(2, 3), add(2, 3), add(4, 5));
console.log("real calls:", calls);
''',
                "cx": ("O(1) per cached call", "O(number of different inputs)"),
                "key": "Memoization is the trick that makes recursive Fibonacci (#23) fast.",
                "trap": "Check with <code>cache.has(key)</code>, not <code>if (cache.get(key))</code>. A cached result of <code>0</code> or <code>false</code> would be missed.",
            },
            {
                "n": 36, "title": "Allow One Function Call", "d": "e", "lc": (2666, "allow-one-function-call"),
                "q": "<p>Write <code>once(fn)</code>. The first call runs <code>fn</code> and returns its result. Every later call returns <code>undefined</code> and does nothing.</p><p><b>Use:</b> a \"Pay now\" button that must not charge twice.</p>",
                "hint": None,
                "idea": """<p>Keep a <code>called</code> flag in a closure. The first time, set it to <code>true</code> and run <code>fn</code>. After that, return straight away.</p>""",
                "code": r'''
function once(fn) {
  let called = false;
  return function (...args) {
    if (called) return undefined;
    called = true;
    return fn(...args);
  };
}

const pay = once(amount => `Charged ₹${amount}`);
console.log(pay(500));
console.log(pay(500));
''',
                "cx": ("O(1)", "O(1)"),
                "key": "Closures are perfect for hidden state like flags, counters and caches.",
                "trap": None,
            },
            {
                "n": 37, "title": "Deep Clone an Object", "d": "m",
                "q": "<p>Make a full copy of an object, including nested objects and arrays, so changing the copy never changes the original.</p>",
                "hint": "A shallow copy (<code>{...obj}</code>) only copies the top level.",
                "idea": """<p><code>{...obj}</code> copies the outer box, but the inner boxes are still shared. A <b>deep clone</b> copies every box inside too.</p>
<ol>
<li>If the value is not an object (number, string, null), return it as it is.</li>
<li>Otherwise make a new array or object, and deep-clone every value into it (recursion).</li>
</ol>
<p>Modern JavaScript also has a built-in: <code>structuredClone(obj)</code>.</p>""",
                "code": r'''
function deepClone(value) {
  if (value === null || typeof value !== "object") return value;
  const copy = Array.isArray(value) ? [] : {};
  for (const key in value) {
    if (Object.hasOwn(value, key)) copy[key] = deepClone(value[key]);
  }
  return copy;
}

const user = { name: "Ada", skills: ["js", "sql"], address: { city: "Delhi" } };

const shallow = { ...user };
shallow.address.city = "Mumbai";
console.log("after shallow copy:", user.address.city); // original changed!

const deep = deepClone(user);
deep.address.city = "Pune";
deep.skills.push("react");
console.log("after deep clone:", user.address.city, user.skills); // still Mumbai, not Pune
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Shallow copy: spread or <code>Object.assign</code>. Deep copy: <code>structuredClone</code> or a recursive function.",
                "trap": "<code>JSON.parse(JSON.stringify(obj))</code> is the old trick, but it drops functions and <code>undefined</code> and turns dates into strings.",
            },
            {
                "n": 38, "title": "Sleep (Promise with setTimeout)", "d": "e", "lc": (2621, "sleep"),
                "q": "<p>Write <code>sleep(ms)</code> that returns a promise which resolves after <code>ms</code> milliseconds, so you can write <code>await sleep(100)</code>.</p>",
                "hint": "Wrap <code>setTimeout</code> inside <code>new Promise</code>.",
                "idea": """<p>A <b>promise</b> is like a restaurant buzzer: you get it now, and it buzzes (resolves) later. <code>setTimeout</code> waits, then calls <code>resolve</code> to make the buzzer go off.</p>""",
                "code": r'''
function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function main() {
  console.log("Start");
  const before = Date.now();
  await sleep(100);
  console.log("Waited at least 100 ms:", Date.now() - before >= 100);
}

main();
''',
                "cx": ("O(1)", "O(1)"),
                "key": "<code>await</code> only works inside an <code>async</code> function (or at the top level of a module).",
                "trap": "JavaScript has no built-in blocking sleep. A busy <code>while</code> loop freezes the whole page; always use a promise.",
            },
            {
                "n": 39, "title": "Write Your Own Promise.all()", "d": "m", "lc": (2721, "execute-asynchronous-functions-in-parallel"),
                "q": "<p>Write <code>promiseAll(promises)</code>. It resolves with an array of all results <b>in the original order</b>, or rejects as soon as any promise rejects.</p>",
                "hint": "Count how many have finished; save each result at its own index.",
                "idea": """<ol>
<li>Return a new promise.</li>
<li>Start every promise at once. When one finishes, store its result at <b>its own index</b> (not with <code>push</code>, because they can finish in any order).</li>
<li>Keep a counter. When the counter equals the number of promises, resolve with the results.</li>
<li>If any promise fails, reject immediately.</li>
</ol>""",
                "code": r'''
function promiseAll(promises) {
  return new Promise((resolve, reject) => {
    const results = [];
    let done = 0;
    if (promises.length === 0) return resolve(results);
    promises.forEach((p, i) => {
      Promise.resolve(p)
        .then(value => {
          results[i] = value;
          done++;
          if (done === promises.length) resolve(results);
        })
        .catch(reject);
    });
  });
}

const delay = (value, ms) => new Promise(res => setTimeout(() => res(value), ms));

promiseAll([delay("A", 300), delay("B", 100), 42])
  .then(values => console.log("Resolved:", values));

promiseAll([delay("A", 100), Promise.reject(new Error("API failed"))])
  .catch(err => console.log("Rejected:", err.message));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "Know the four: <code>all</code> (all must succeed), <code>allSettled</code> (wait for all, never rejects), <code>race</code> (first to finish), <code>any</code> (first to succeed).",
                "trap": "Using <code>results.push(value)</code> puts results in finishing order, not input order. \"B\" would come before \"A\".",
            },
            {
                "n": 40, "title": "Group By", "d": "e", "lc": (2631, "group-by"),
                "q": "<p>Group the items of an array into an object, using a function that returns the group name for each item.</p><p><b>Example:</b> group people by city.</p>",
                "hint": None,
                "idea": """<p>Use <code>reduce</code> with an empty object as the start. For each item, get its group key; create an empty list for the key if needed, then push the item into it. Same idea as Group Anagrams (#26).</p>""",
                "code": r'''
function groupBy(arr, getKey) {
  return arr.reduce((groups, item) => {
    const key = getKey(item);
    (groups[key] ||= []).push(item);
    return groups;
  }, {});
}

const people = [
  { name: "Asha", city: "Delhi" },
  { name: "Ravi", city: "Pune" },
  { name: "Meena", city: "Delhi" },
];

const byCity = groupBy(people, p => p.city);
console.log(Object.keys(byCity));
console.log(byCity.Delhi.map(p => p.name));
console.log(groupBy([1, 2, 3, 4, 5], n => (n % 2 ? "odd" : "even")));
''',
                "cx": ("O(n)", "O(n)"),
                "key": "<code>a ||= b</code> means \"if <code>a</code> is empty, set it to <code>b</code>\". Newer JavaScript also has a built-in <code>Object.groupBy</code>.",
                "trap": "Always <code>return groups</code> from the <code>reduce</code> callback. Forgetting it is the most common <code>reduce</code> bug.",
            },
        ]},
    ],
    "concepts": [
        "Closures: functions that remember variables (counter, once, debounce, memoize)",
        "Recursion on nested data (flatten, deep clone)",
        "Polyfills on <code>Array.prototype</code> and how <code>this</code> works inside them",
        "Promises, <code>async</code>/<code>await</code> and <code>setTimeout</code>",
        "Shallow vs deep copy",
    ],
    "tip": ("tip", "For every JavaScript-specific question, end by naming the concept: \"This works because of closures\" or \"This is why the results stay in order.\" It shows you understand the why, not just the code."),
}
