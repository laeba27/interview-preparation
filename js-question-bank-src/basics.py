"""Basic JavaScript questions with short answers you can say out loud.

Each item: (level, question, answer_html). Levels: "b" basic, "i" intermediate, "a" advanced.
"""

CATEGORIES = [
{"id": "b-lang", "title": "Language Basics", "items": [
("b", "What is JavaScript, and where does it run?",
 "<p>A programming language that makes web pages interactive. It runs in every <b>browser</b> (Chrome uses the V8 engine), and on servers through <b>Node.js</b>. It is single-threaded: one piece of code runs at a time, and the event loop handles waiting work such as timers and network calls.</p>"),
("b", "What's the difference between var, let and const?",
 "<div class='table-wrap'><table><tr><th></th><th>var</th><th>let</th><th>const</th></tr>"
 "<tr><td>Scope</td><td>Function</td><td>Block</td><td>Block</td></tr>"
 "<tr><td>Reassign</td><td>Yes</td><td>Yes</td><td>No</td></tr>"
 "<tr><td>Redeclare</td><td>Yes</td><td>No</td><td>No</td></tr>"
 "<tr><td>Before its line</td><td><code>undefined</code></td><td>ReferenceError (TDZ)</td><td>ReferenceError (TDZ)</td></tr></table></div>"
 "<p>Use <code>const</code> by default, <code>let</code> when the value must change, and avoid <code>var</code>.</p>"),
("b", "What are the data types in JavaScript?",
 "<p>Seven <b>primitives</b>: <code>string, number, bigint, boolean, undefined, null, symbol</code>. Everything else is an <b>object</b>, including arrays, functions, dates and maps. Primitives are copied; objects are shared by reference.</p>"),
("b", "null vs undefined?",
 "<p><code>undefined</code> means \"no value was ever given\": a declared variable, a missing property, a missing argument. <code>null</code> means \"intentionally empty\", set on purpose by the programmer. <code>null == undefined</code> is true, <code>null === undefined</code> is false.</p>"),
("b", "== vs ===?",
 "<p><code>===</code> (strict) compares value and type with no conversion. <code>==</code> (loose) converts types first, so <code>\"1\" == 1</code> is true. Always use <code>===</code>; the only common exception is <code>x == null</code> to catch both null and undefined.</p>"),
("b", "What is hoisting?",
 "<p>Before running code, JavaScript sets up all declarations in their scope. <code>var</code> is set up as <code>undefined</code>, function declarations are set up complete (so you can call them early), and <code>let</code>/<code>const</code>/<code>class</code> are set up but locked until their line runs (the temporal dead zone).</p>"),
("b", "What is scope?",
 "<p>Where a variable can be used. <b>Global</b> (everywhere), <b>function</b> (inside one function) and <b>block</b> (inside <code>{ }</code>, for <code>let</code>/<code>const</code>). Inner code can see outer variables, never the other way round. JavaScript looks outward through this <b>scope chain</b>.</p>"),
("i", "What is a closure? Give a real use.",
 "<p>A function that remembers the variables from where it was created, even after that outer function has finished.</p><p>Real uses: a counter or a private variable, a <b>debounce</b> function that remembers its timer, a <b>once()</b> wrapper that stops a payment from firing twice, and every event handler that uses a variable from the surrounding code.</p>"),
("b", "Arrow functions vs normal functions?",
 "<p>Arrows are shorter and have <b>no own <code>this</code></b> (they use the surrounding one), no <code>arguments</code> object, and can't be used with <code>new</code>. Good for callbacks (<code>map</code>, <code>setTimeout</code>); avoid them for object methods that need <code>this</code>.</p>"),
("b", "What are template literals?",
 "<p>Strings in backticks: <code>`Hi ${name}`</code>. They allow <code>${expression}</code> inside, and text across multiple lines.</p>"),
("b", "Spread vs rest?",
 "<p>Same <code>...</code>, opposite jobs. <b>Spread</b> unpacks: <code>[...a, ...b]</code>, <code>{ ...user, age: 30 }</code>, <code>Math.max(...nums)</code>. <b>Rest</b> collects: <code>function sum(...nums)</code>, <code>const { id, ...others } = user</code>.</p>"),
("b", "What is destructuring?",
 "<p>Pulling values out of arrays or objects into variables: <code>const { name, age = 18 } = user;</code> and <code>const [first, second] = list;</code>. Defaults apply only when the value is <code>undefined</code>.</p>"),
("i", "What are optional chaining and nullish coalescing?",
 "<p><code>user?.address?.city</code> returns <code>undefined</code> instead of throwing if something in the chain is null or undefined. <code>value ?? \"default\"</code> uses the default only for null/undefined, unlike <code>||</code>, which also replaces <code>0</code> and <code>\"\"</code>.</p>"),
("i", "What is strict mode?",
 "<p><code>\"use strict\"</code> turns silent mistakes into errors: assigning to an undeclared variable throws, <code>this</code> in a plain function call is <code>undefined</code>, and duplicate parameter names aren't allowed. ES modules and classes are always strict.</p>"),
]},

{"id": "b-func", "title": "Functions, Objects & this", "items": [
("i", "How is this decided?",
 "<p>For normal functions, by <b>how the function is called</b>: <code>obj.method()</code> → <code>obj</code>; a plain call → <code>undefined</code> (strict) or the global object; <code>new Fn()</code> → the new object; <code>call/apply/bind</code> → whatever you pass. In an event listener, <code>this</code> is the element. Arrow functions take <code>this</code> from the surrounding code.</p>"),
("i", "call vs apply vs bind?",
 "<p>All three set <code>this</code>. <code>call(obj, a, b)</code> and <code>apply(obj, [a, b])</code> call the function <b>now</b>; the only difference is how arguments are passed. <code>bind(obj)</code> returns a <b>new function</b> with <code>this</code> fixed, to call later, for example as an event handler.</p>"),
("i", "What is a prototype?",
 "<p>Every object has a hidden link to another object, its prototype. When a property isn't found on the object, JavaScript looks at the prototype, then its prototype, and so on (the <b>prototype chain</b>). That's how every array gets <code>map</code> and <code>filter</code>: they live on <code>Array.prototype</code>.</p>"),
("b", "What is a class in JavaScript?",
 "<p>A cleaner syntax for constructor functions and prototypes. <code>constructor</code> sets up each object, methods are shared through the prototype, <code>extends</code>/<code>super</code> handle inheritance, <code>static</code> methods belong to the class, and <code>#field</code> is truly private.</p>"),
("i", "Shallow copy vs deep copy?",
 "<p>A <b>shallow</b> copy (<code>{...obj}</code>, <code>Object.assign</code>, <code>[...arr]</code>) copies only the top level; nested objects are still shared. A <b>deep</b> copy copies everything: <code>structuredClone(obj)</code> is the modern way. <code>JSON.parse(JSON.stringify(obj))</code> works for plain data but loses dates, functions and <code>undefined</code>.</p>"),
("i", "Map vs Object? Set vs Array?",
 "<p><b>Map</b>: keys of any type (even objects), keeps insertion order, has <code>.size</code>, and is better for frequent adding and removing. <b>Object</b>: string keys, good for fixed records and JSON. <b>Set</b>: unique values with fast <code>has()</code>. Use it to remove duplicates or check \"have I seen this?\".</p>"),
("b", "JSON.stringify and JSON.parse?",
 "<p><code>JSON.stringify(obj)</code> turns an object into a JSON <b>string</b> (to send to an API or save in localStorage). <code>JSON.parse(text)</code> turns it back. <code>parse</code> throws on bad JSON, for example when an API returns an HTML error page instead (\"Unexpected token &lt;\").</p>"),
("i", "What are higher-order functions?",
 "<p>Functions that take or return other functions: <code>map</code>, <code>filter</code>, <code>reduce</code>, <code>addEventListener</code>, <code>setTimeout</code>, and your own <code>debounce</code> or <code>once</code>.</p>"),
]},

{"id": "b-arrays", "title": "Arrays & Strings", "items": [
("b", "map vs filter vs reduce vs forEach?",
 "<p><code>map</code> → a new array of the <b>same length</b>, with each item transformed. <code>filter</code> → a new array with only the items that pass a test. <code>reduce</code> → <b>one value</b> (a total, an object). <code>forEach</code> → just loops, returns <code>undefined</code>, and can't be stopped early.</p>"),
("b", "find vs filter? some vs every?",
 "<p><code>find</code> returns the <b>first</b> match (or <code>undefined</code>); <code>filter</code> returns <b>all</b> matches as an array. <code>some</code> → true if at least one item passes; <code>every</code> → true if all pass.</p>"),
("b", "Which array methods change the original array?",
 "<p><code>push, pop, shift, unshift, splice, sort, reverse, fill</code>. Safe, new-array versions: <code>map, filter, slice, concat</code>, spread, <code>toSorted, toReversed, toSpliced</code>.</p>"),
("b", "How do you remove duplicates from an array?",
 "<p><code>[...new Set(arr)]</code>. For objects, by id: <code>arr.filter((x, i) =&gt; arr.findIndex(y =&gt; y.id === x.id) === i)</code>, or build a <code>Map</code> keyed by id.</p>"),
("b", "How do you check if something is an array?",
 "<p><code>Array.isArray(value)</code>. <code>typeof</code> says <code>\"object\"</code> for arrays, so it can't tell.</p>"),
("b", "Common string methods?",
 "<p><code>length, slice, substring, split, join</code> (array), <code>trim, toLowerCase, toUpperCase, includes, startsWith, endsWith, indexOf, replace, replaceAll, padStart, repeat, at</code>. All return a <b>new</b> string; strings can't be changed in place.</p>"),
]},

{"id": "b-async", "title": "Async JavaScript", "items": [
("b", "Synchronous vs asynchronous code?",
 "<p>Synchronous code runs line by line, and each line waits for the previous one. Asynchronous code starts something slow (a network call, a timer) and carries on; the result is handled later through a callback, a promise or <code>await</code>. That keeps the page responsive.</p>"),
("i", "Explain the event loop.",
 "<p>JavaScript has one <b>call stack</b>. Slow work is handed to the browser. When it's done, its callback waits in a queue. Whenever the stack is empty, the event loop first runs <b>all microtasks</b> (promise <code>then</code>, code after <code>await</code>), then <b>one task</b> (a timer, a click, a network event), then lets the browser repaint, and repeats. That's why <code>Promise.then</code> runs before <code>setTimeout(…, 0)</code>.</p>"),
("b", "What is a promise? What states can it be in?",
 "<p>An object representing a value that will arrive later. States: <b>pending</b> → <b>fulfilled</b> (with a value) or <b>rejected</b> (with an error). Once settled, it never changes. You react with <code>.then</code>, <code>.catch</code> and <code>.finally</code>, or with <code>await</code>.</p>"),
("b", "async/await: what does it do?",
 "<p>Syntax that lets promise code read like normal top-to-bottom code. <code>async</code> makes a function return a promise; <code>await</code> pauses <b>that function</b> (not the page) until the promise settles. Handle errors with <code>try/catch</code>.</p>"),
("i", "What is callback hell, and how do you avoid it?",
 "<p>Callbacks nested inside callbacks, each step indented further, with error handling repeated everywhere. Avoid it with promises (a flat <code>.then</code> chain) or <code>async/await</code>, and by splitting the work into named functions.</p>"),
("i", "Promise.all vs allSettled vs race vs any?",
 "<p><code>all</code>: waits for all, but rejects on the first failure. <code>allSettled</code>: waits for all and reports each result. <code>race</code>: the first to <b>settle</b> (success or failure) wins. <code>any</code>: the first to <b>succeed</b> wins.</p>"),
("b", "How does fetch work? What about errors?",
 "<p><code>fetch(url, options)</code> returns a promise for a <b>Response</b>; <code>await res.json()</code> reads the body. Important: fetch only rejects on a <b>network</b> failure. A 404 or 500 still resolves, so always check <code>res.ok</code> or <code>res.status</code>.</p>"),
("i", "Debounce vs throttle?",
 "<p><b>Debounce</b>: wait until the user <b>stops</b> for X ms, then run once (search-as-you-type, resize). <b>Throttle</b>: run <b>at most once</b> every X ms while it keeps happening (scroll tracking, mouse move).</p>"),
]},

{"id": "b-dom", "title": "Browser & DOM", "items": [
("b", "What is the DOM?",
 "<p>The Document Object Model: the browser turns the HTML into a tree of objects that JavaScript can read and change. Changing the DOM changes the page. The Elements panel in DevTools shows the <b>live DOM</b>, not the original HTML file.</p>"),
("b", "getElementById vs querySelector vs querySelectorAll?",
 "<p><code>getElementById(\"cart\")</code> finds one element by id. <code>querySelector(\".btn.primary\")</code> takes any <b>CSS selector</b> and returns the first match or <code>null</code>. <code>querySelectorAll(\"li\")</code> returns all matches as a static <b>NodeList</b> (it has <code>forEach</code>, but not <code>map</code>; use <code>[...list]</code>).</p>"),
("i", "NodeList vs HTMLCollection?",
 "<p><code>querySelectorAll</code> gives a <b>static</b> NodeList with <code>forEach</code>. <code>getElementsByClassName</code>/<code>getElementsByTagName</code> give a <b>live</b> HTMLCollection that updates as the page changes, with no <code>forEach</code>. Convert either with <code>Array.from()</code>.</p>"),
("b", "innerHTML vs textContent vs innerText?",
 "<p><code>innerHTML</code> reads or writes HTML markup (an XSS risk with user input). <code>textContent</code> reads or writes raw text, including hidden text, and is fast. <code>innerText</code> gives only the <b>visible</b> text, as styled.</p>"),
("i", "Event bubbling, capturing and delegation?",
 "<p>An event travels <b>down</b> from the window to the target (capturing), then <b>up</b> back to the window (bubbling). Listeners run in the bubbling phase by default. <b>Delegation</b>: put one listener on a parent and use <code>e.target.closest(\".item\")</code>. It works for items added later and saves memory.</p>"),
("b", "preventDefault vs stopPropagation?",
 "<p><code>preventDefault()</code> cancels the browser's own action: a link opening, a form submitting and reloading. <code>stopPropagation()</code> stops the event from reaching parent elements. They are completely separate.</p>"),
("b", "DOMContentLoaded vs load?",
 "<p><code>DOMContentLoaded</code>: the HTML is parsed and the DOM is ready (images may still be loading). <code>load</code>: everything, including images, styles and iframes, is finished. Run DOM code on DOMContentLoaded, or use <code>&lt;script defer&gt;</code>.</p>"),
("i", "script, async and defer?",
 "<p>A plain <code>&lt;script&gt;</code> stops HTML parsing while it downloads and runs. <code>defer</code> downloads in parallel and runs <b>after</b> parsing, in order. <code>async</code> downloads in parallel and runs <b>as soon as it arrives</b>, in any order. Use it for independent scripts like analytics.</p>"),
("b", "localStorage vs sessionStorage vs cookies?",
 "<div class='table-wrap'><table><tr><th></th><th>localStorage</th><th>sessionStorage</th><th>Cookie</th></tr>"
 "<tr><td>Lasts</td><td>Until cleared</td><td>Until the tab closes</td><td>Until it expires</td></tr>"
 "<tr><td>Size</td><td>~5 MB</td><td>~5 MB</td><td>~4 KB</td></tr>"
 "<tr><td>Sent to server?</td><td>No</td><td>No</td><td><b>Yes</b>, with every request</td></tr>"
 "<tr><td>JS can read?</td><td>Yes</td><td>Yes</td><td>Unless <code>HttpOnly</code></td></tr></table></div>"
 "<p>All are per site, and all store <b>strings</b> only.</p>"),
("i", "What is CORS?",
 "<p>A browser security rule: a page on site A can't read a response from site B unless B's server allows it with <code>Access-Control-Allow-Origin</code>. The fix is always on <b>the server being called</b>, never in the page. In the console it shows as a red \"blocked by CORS policy\" error, and the request looks failed in the Network tab.</p>"),
("a", "Why might console.log show a different value than you expect for an object?",
 "<p>The console shows a <b>live reference</b>. When you expand an object later, Chrome shows its <b>current</b> contents, not what it held when it was logged. A small <b>i</b> icon warns about this. To log a snapshot, use <code>console.log(JSON.stringify(obj))</code> or <code>structuredClone(obj)</code>. This trips up QA engineers checking data layers.</p>"),
]},

{"id": "b-errors", "title": "Errors & Debugging", "items": [
("b", "What kinds of errors are there?",
 "<p><b>SyntaxError</b>: the code can't be read (a missing bracket; JSON that isn't JSON). <b>ReferenceError</b>: a name that doesn't exist (or is in the TDZ). <b>TypeError</b>: the wrong kind of value, like calling something that isn't a function or reading a property of <code>null</code>. <b>RangeError</b>: a number out of range, or too much recursion.</p>"),
("b", "How does try/catch/finally work?",
 "<p><code>try</code> runs the code; if it throws, <code>catch(e)</code> runs with the error (<code>e.name</code>, <code>e.message</code>, <code>e.stack</code>); <code>finally</code> always runs, which is useful for hiding a spinner. It only catches errors thrown <b>while it's running</b>, so not ones inside a later <code>setTimeout</code>, unless you <code>await</code> the promise inside the <code>try</code>.</p>"),
("b", "Which console methods do you use besides console.log?",
 "<p><code>console.error / warn / info</code> (levels you can filter), <code>console.table(arr)</code> (arrays of objects as a table), <code>console.dir(el)</code> (an element as an object), <code>console.group / groupEnd</code>, <code>console.time / timeEnd</code> (measure duration), <code>console.count</code>, <code>console.trace</code> (who called this?) and <code>console.assert(cond, msg)</code>.</p>"),
("i", "How do you debug a JavaScript bug on a live site?",
 "<ol><li><b>Reproduce</b> it and note the exact steps.</li><li><b>Console</b>: any red errors? Click the file link to jump to the line.</li><li><b>Network</b>: did the API call fail? Check its status code and response.</li><li><b>Sources</b>: put a breakpoint there and check the variables in Scope.</li><li><b>Elements</b>: is the element there, hidden, or covered by something?</li><li>Confirm the fix with a Local Override, then report it with evidence.</li></ol>"),
]},
]
