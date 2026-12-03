"""Output questions: "what does this print, and why?"

Each item: Q(level, title, code, output, why, html=None)
  level   "b" basic, "i" intermediate, "a" advanced
  code    exactly what is shown on the page
  output  what the browser console prints, one line per console.log.
          An uncaught error is written as "Uncaught TypeError: ...".
  why     HTML, in plain words
  html    DOM questions only: the page markup. These run in Chrome, the rest in Node.

check.py runs every snippet and fails if `output` doesn't match what really prints.
"""


def Q(level, title, code, output, why, html=None):
    return {"level": level, "title": title, "code": code.strip("\n"), "output": output.strip("\n"),
            "why": why.strip(), "html": html}


CATEGORIES = [
# ---------------------------------------------------------------------------
{"id": "o-hoist", "title": "Hoisting & the TDZ",
 "intro": "Before any line runs, JavaScript scans the code and sets up every declaration. <code>var</code> is set up as <code>undefined</code>, function declarations are set up complete, and <code>let</code>/<code>const</code>/<code>class</code> exist but can't be touched yet. That untouchable window is the <b>temporal dead zone (TDZ)</b>.",
 "items": [
Q("b", "Using a var before it's declared", r'''
console.log(a);
var a = 5;
console.log(a);
''', '''
undefined
5
''', '''
<code>var a</code> is hoisted to the top and set to <code>undefined</code>. Only the assignment <code>= 5</code> stays where it was written. So the first log sees <code>undefined</code>, not an error.'''),

Q("b", "Using a let before it's declared", r'''
console.log(b);
let b = 5;
''', '''
Uncaught ReferenceError: Cannot access 'b' before initialization
''', '''
<code>let b</code> is hoisted too, but it stays uninitialised until its line runs. Touching it earlier (in the TDZ) throws. Notice the message differs from a variable that doesn't exist at all ("b is not defined").'''),

Q("b", "Calling a function declaration before it's written", r'''
sayHi();
function sayHi() {
  console.log("Hi");
}
''', '''
Hi
''', '''
Function <b>declarations</b> are hoisted with their whole body, so you can call them from anywhere in their scope.'''),

Q("b", "Calling a function expression before it's written", r'''
sayHi();
var sayHi = function () {
  console.log("Hi");
};
''', '''
Uncaught TypeError: sayHi is not a function
''', '''
Only <code>var sayHi</code> is hoisted, as <code>undefined</code>. Calling <code>undefined()</code> gives a <b>TypeError</b>, not a ReferenceError, because the variable exists. With <code>let</code> or <code>const</code> instead of <code>var</code>, it would be a ReferenceError (TDZ).'''),

Q("i", "A local var hides the global one", r'''
var x = 1;
function test() {
  console.log(x);
  var x = 2;
}
test();
''', '''
undefined
''', '''
Inside <code>test</code>, <code>var x</code> is hoisted to the top of the <b>function</b>. So the <code>x</code> on the first line is the local one, which is still <code>undefined</code>. The global <code>x = 1</code> is never looked at.'''),

Q("i", "The same trap with let inside a block", r'''
let x = 1;
{
  console.log(x);
  let x = 2;
}
''', '''
Uncaught ReferenceError: Cannot access 'x' before initialization
''', '''
The inner <code>let x</code> belongs to the block and shadows the outer <code>x</code> for the <b>whole</b> block, including the lines above it. Those lines are in its TDZ, so it throws instead of printing 1.'''),

Q("i", "typeof on a missing variable vs a TDZ variable", r'''
console.log(typeof notDeclaredAnywhere);
console.log(typeof y);
let y = 1;
''', '''
undefined
Uncaught ReferenceError: Cannot access 'y' before initialization
''', '''
<code>typeof</code> is normally "safe": on a name that doesn't exist it returns <code>"undefined"</code> instead of throwing. That safety does <b>not</b> apply in the TDZ: <code>y</code> exists but isn't ready, so it throws.'''),

Q("b", "Changing a const object", r'''
const user = { name: "Asha" };
user.name = "Ravi";
console.log(user.name);
user = {};
''', '''
Ravi
Uncaught TypeError: Assignment to constant variable.
''', '''
<code>const</code> locks the <b>variable</b> (which object it points to), not the object's contents. Changing a property is fine; pointing <code>user</code> at a new object is not. To lock the contents, use <code>Object.freeze</code>.'''),

Q("i", "Using a class before it's declared", r'''
const p = new Person();
class Person {}
''', '''
Uncaught ReferenceError: Cannot access 'Person' before initialization
''', '''
Classes behave like <code>let</code>: hoisted, but in the TDZ until the <code>class</code> line runs. Unlike function declarations, you can't use them early.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-scope", "title": "Scope & Closures",
 "intro": "A <b>closure</b> is a function that remembers the variables around it, even after the outer function has finished. Scope is decided by <b>where the code is written</b>, not where it's called.",
 "items": [
Q("b", "Two counters from the same factory", r'''
function makeCounter() {
  let count = 0;
  return function () {
    count++;
    return count;
  };
}
const c1 = makeCounter();
const c2 = makeCounter();
console.log(c1(), c1(), c2());
''', '''
1 2 1
''', '''
Each call to <code>makeCounter</code> creates a <b>new</b> <code>count</code>. <code>c1</code> and <code>c2</code> each remember their own copy, so <code>c2</code> starts again from 0.'''),

Q("b", "The classic: var in a loop with setTimeout", r'''
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 0);
}
''', '''
3
3
3
''', '''
The loop finishes first; the timers run later. With <code>var</code> there is <b>one</b> shared <code>i</code>, which is 3 by then. All three callbacks read that same <code>i</code>.'''),

Q("b", "The same loop with let", r'''
for (let i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 0);
}
''', '''
0
1
2
''', '''
<code>let</code> creates a <b>fresh</b> <code>i</code> for every loop iteration, so each callback remembers its own value. This is the standard fix. The old fix was an IIFE: <code>(function (j) { setTimeout(() =&gt; console.log(j)); })(i)</code>.'''),

Q("i", "var leaks out of a block, let doesn't", r'''
if (true) {
  var a = 1;
  let b = 2;
}
console.log(a);
console.log(b);
''', '''
1
Uncaught ReferenceError: b is not defined
''', '''
<code>var</code> is <b>function</b>-scoped, so a block (<code>if</code>, <code>for</code>, <code>{}</code>) doesn't contain it. <code>let</code> and <code>const</code> are <b>block</b>-scoped and disappear after the closing brace.'''),

Q("i", "Forgetting to declare a variable", r'''
function save() {
  total = 10;
}
save();
console.log(total);
''', '''
10
''', '''
Assigning to an undeclared name in non-strict code silently creates a <b>global</b> variable. In strict mode (<code>"use strict"</code>, modules and classes) the same line throws <code>ReferenceError: total is not defined</code>, which is why strict mode is safer.'''),

Q("a", "let a = b = 5", r'''
function setup() {
  let a = b = 5;
}
setup();
console.log(typeof a, typeof b);
''', '''
undefined number
''', '''
This reads as <code>b = 5</code> first (an undeclared global, see the previous question), then <code>let a = b</code>. <code>a</code> is local to the function and gone afterwards; <code>b</code> leaked out as a global.'''),

Q("i", "Functions stored in a loop", r'''
const fns = [];
for (var i = 0; i < 3; i++) {
  fns.push(() => i);
}
console.log(fns.map(f => f()));
''', '''
[3, 3, 3]
''', '''
Same idea as the setTimeout classic, without any timers. The functions are only <b>called</b> after the loop ends, and all three share one <code>i</code>. Change <code>var</code> to <code>let</code> and it prints <code>[0, 1, 2]</code>.'''),

Q("i", "Where a function is written vs where it's called", r'''
let label = "global";
function show() {
  console.log(label);
}
function run() {
  let label = "local";
  show();
}
run();
''', '''
global
''', '''
JavaScript uses <b>lexical</b> scope: <code>show</code> looks for <code>label</code> where <code>show</code> was <b>written</b> (the top level), not where it was called from. The <code>label</code> inside <code>run</code> is invisible to it.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-this", "title": "this",
 "intro": "For normal functions, <code>this</code> is decided by <b>how the function is called</b>: the object before the dot, or what <code>call</code>/<code>apply</code>/<code>bind</code>/<code>new</code> set. Arrow functions don't have their own <code>this</code>; they use the <code>this</code> of the code around them.",
 "items": [
Q("b", "A method called on its object", r'''
const user = {
  first: "Asha",
  greet() {
    console.log("Hi " + this.first);
  }
};
user.greet();
''', '''
Hi Asha
''', '''
Called as <code>user.greet()</code>, so <code>this</code> is the object before the dot: <code>user</code>.'''),

Q("i", "The same method, taken off the object", r'''
const user = {
  first: "Asha",
  greet() {
    console.log("Hi " + this.first);
  }
};
const greet = user.greet;
greet();
''', '''
Hi undefined
''', '''
<code>greet()</code> has nothing before the dot, so <code>this</code> is no longer <code>user</code>. In normal scripts it falls back to the global object (which has no <code>first</code>); in strict mode it's <code>undefined</code> and this line would throw. This is exactly what happens when you pass <code>user.greet</code> as a click handler or callback.'''),

Q("i", "An arrow function as an object method", r'''
const user = {
  first: "Asha",
  greet: () => {
    console.log("Hi " + this.first);
  }
};
user.greet();
''', '''
Hi undefined
''', '''
An arrow function has no <code>this</code> of its own. It takes <code>this</code> from where the object was <b>written</b> (the top level), not from <code>user</code>. Don't use arrows for object methods that need <code>this</code>.'''),

Q("i", "A normal function inside setTimeout", r'''
const timer = {
  seconds: 10,
  start() {
    setTimeout(function () {
      console.log(this.seconds);
    }, 0);
  }
};
timer.start();
''', '''
undefined
''', '''
The callback is called <b>by the timer</b>, not as <code>timer.something()</code>, so its <code>this</code> isn't <code>timer</code>.'''),

Q("i", "The fix: an arrow function inside setTimeout", r'''
const timer = {
  seconds: 10,
  start() {
    setTimeout(() => {
      console.log(this.seconds);
    }, 0);
  }
};
timer.start();
''', '''
10
''', '''
The arrow function borrows <code>this</code> from <code>start()</code>, which was called as <code>timer.start()</code>. This is the place where arrows are the <b>right</b> choice.'''),

Q("i", "bind can't be overridden by call", r'''
function show() {
  console.log(this.first);
}
const a = { first: "A" };
const b = { first: "B" };
const bound = show.bind(a);
bound();
bound.call(b);
''', '''
A
A
''', '''
<code>bind</code> returns a new function with <code>this</code> fixed for good. A later <code>call</code> or <code>apply</code> can't change it (only <code>new</code> can).'''),

Q("b", "call vs apply", r'''
function intro(city, country) {
  console.log(this.first + " from " + city + ", " + country);
}
intro.call({ first: "Asha" }, "Pune", "India");
intro.apply({ first: "Ravi" }, ["Delhi", "India"]);
''', '''
Asha from Pune, India
Ravi from Delhi, India
''', '''
Both call the function right away with the <code>this</code> you give. <code>call</code> takes the arguments one by one; <code>apply</code> takes them as an <b>array</b>. Memory trick: <b>A</b>pply = <b>A</b>rray.'''),

Q("i", "A helper function inside a method", r'''
const cart = {
  total: 42,
  getTotal() {
    function helper() {
      return this.total;
    }
    return helper();
  }
};
console.log(cart.getTotal());
''', '''
undefined
''', '''
<code>helper()</code> is a plain call (nothing before the dot), so it does <b>not</b> inherit <code>this</code> from <code>getTotal</code>. Fix it with an arrow, <code>const helper = () =&gt; this.total</code>, or <code>helper.call(this)</code>.'''),

Q("a", "A class method passed as a callback", r'''
class Counter {
  count = 0;
  inc() {
    this.count++;
    console.log(this.count);
  }
}
const c = new Counter();
const fn = c.inc;
fn();
''', '''
Uncaught TypeError: Cannot read properties of undefined (reading 'count')
''', '''
Class code is always strict, so a detached method gets <code>this = undefined</code>, and reading <code>undefined.count</code> throws. This is the real-world bug behind <code>button.addEventListener("click", counter.inc)</code>. Fix: <code>() =&gt; counter.inc()</code>, <code>counter.inc.bind(counter)</code>, or define <code>inc = () =&gt; {...}</code> as a class field.'''),

Q("a", "A constructor that returns an object", r'''
function Car() {
  this.brand = "Tata";
  return { brand: "Honda" };
}
console.log(new Car().brand);
''', '''
Honda
''', '''
<code>new</code> normally returns the new <code>this</code>. But if the constructor explicitly returns an <b>object</b>, that object wins. (Returning a primitive like <code>5</code> is ignored.)'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-types", "title": "Types & Coercion",
 "intro": "<b>Coercion</b> means JavaScript converting a value to another type on its own. Two rules explain most of it: <code>+</code> with a string <b>joins text</b>; every other maths operator (<code>- * / %</code>) <b>converts to numbers</b>.",
 "items": [
Q("b", "typeof on everything", r'''
console.log(typeof null);
console.log(typeof undefined);
console.log(typeof NaN);
console.log(typeof []);
console.log(typeof function () {});
console.log(typeof 10n);
''', '''
object
undefined
number
object
function
bigint
''', '''
<code>typeof null</code> being <code>"object"</code> is a bug from the first version of JavaScript that can't be fixed now. <code>NaN</code> ("not a number") is still of type number. Arrays are objects, so use <code>Array.isArray()</code> to check for one. Functions get their own answer, <code>"function"</code>.'''),

Q("b", "Strings and numbers with + and -", r'''
console.log("5" + 3);
console.log("5" - 3);
console.log("5" * "2");
console.log(true + 1);
console.log(null + 1);
console.log(undefined + 1);
''', '''
53
2
10
2
1
NaN
''', '''
<code>+</code> with a string joins text: <code>"53"</code>. <code>-</code> and <code>*</code> only work on numbers, so <code>"5"</code> becomes 5. As numbers, <code>true</code> is 1, <code>null</code> is 0, and <code>undefined</code> is <code>NaN</code>.'''),

Q("i", "Left to right with mixed types", r'''
console.log(1 + 2 + "3");
console.log("1" + 2 + 3);
console.log("1" + (2 + 3));
''', '''
33
123
15
''', '''
<code>+</code> works left to right. <code>1 + 2</code> is 3, then <code>3 + "3"</code> is <code>"33"</code>. In the second line, a string comes first, so everything after is joined as text. Brackets do the number maths first.'''),

Q("i", "Adding arrays and objects", r'''
console.log([] + []);
console.log([] + {});
console.log([1, 2] + [3]);
''', '''

[object Object]
1,23
''', '''
<code>+</code> turns objects into strings first. An empty array becomes <code>""</code>, so <code>[] + []</code> prints an <b>empty line</b>. <code>{}</code> becomes <code>"[object Object]"</code>. <code>[1, 2]</code> becomes <code>"1,2"</code>, then <code>"3"</code> is joined on.'''),

Q("i", "Unary plus: quick number conversion", r'''
console.log(+"");
console.log(+" 42 ");
console.log(+"4a");
console.log(+[]);
console.log(+{});
console.log(+true);
''', '''
0
42
NaN
0
NaN
1
''', '''
<code>+value</code> works like <code>Number(value)</code>. Empty or space-only strings become 0, and spaces around a number are ignored, but any stray letter gives <code>NaN</code>. <code>[]</code> becomes <code>""</code>, which becomes 0.'''),

Q("b", "Truthy or falsy?", r'''
console.log(Boolean(0), Boolean(""), Boolean(" "), Boolean("0"));
console.log(Boolean([]), Boolean({}), Boolean(null), Boolean(NaN));
''', '''
false false true true
true true false false
''', '''
There are only a handful of <b>falsy</b> values: <code>false, 0, -0, 0n, "", null, undefined, NaN</code>. Everything else is truthy, including <code>" "</code> (a space), <code>"0"</code>, <code>"false"</code>, <code>[]</code> and <code>{}</code>. So <code>if (cart.items)</code> is true even for an empty array; check <code>cart.items.length</code> instead.'''),

Q("i", "parseInt vs Number", r'''
console.log(parseInt("42px"));
console.log(Number("42px"));
console.log(parseInt("px42"));
console.log(parseFloat("3.14.15"));
console.log(parseInt("08"));
''', '''
42
NaN
NaN
3.14
8
''', '''
<code>parseInt</code> reads digits from the start and stops at the first non-digit, which is handy for <code>"42px"</code> from CSS. <code>Number</code> is strict: the whole string must be a number. If the very first character isn't a digit, <code>parseInt</code> gives <code>NaN</code>.'''),

Q("a", "parseInt on a tiny number", r'''
console.log(parseInt(0.5));
console.log(parseInt(0.0000005));
''', '''
0
5
''', '''
<code>parseInt</code> first turns its input into a <b>string</b>. <code>0.5</code> becomes <code>"0.5"</code>, which gives 0. But <code>0.0000005</code> becomes <code>"5e-7"</code>, and reading digits from the start gives 5. Use <code>Math.trunc()</code> or <code>Math.floor()</code> for numbers.'''),

Q("b", "NaN is not equal to itself", r'''
console.log(NaN === NaN);
console.log(Number.isNaN(NaN));
console.log(isNaN("hello"));
console.log(Number.isNaN("hello"));
''', '''
false
true
true
false
''', '''
<code>NaN</code> is the only value not equal to itself. The old global <code>isNaN()</code> converts first (<code>"hello"</code> becomes <code>NaN</code>), so it says true for any non-number string. <code>Number.isNaN()</code> doesn't convert, and only says true for the actual <code>NaN</code> value. Prefer it.'''),

Q("i", "Math.max with no arguments", r'''
console.log(Math.max());
console.log(Math.min());
console.log(Math.max(1, "5", 3));
console.log(Math.max(1, "a"));
''', '''
-Infinity
Infinity
5
NaN
''', '''
<code>Math.max</code> starts from <code>-Infinity</code> and raises it with each argument; with no arguments nothing raises it. Strings are converted to numbers, and one <code>NaN</code> makes the whole result <code>NaN</code>. Watch out for <code>Math.max(...[])</code> on an empty list.'''),

Q("b", "Floating-point maths", r'''
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log((0.1 + 0.2).toFixed(2));
console.log(typeof (0.1 + 0.2).toFixed(2));
''', '''
0.30000000000000004
false
0.30
string
''', '''
Numbers are stored in binary, and 0.1 and 0.2 can't be stored exactly, so a tiny error appears. For money, work in <b>paise/cents as whole numbers</b>, or round when displaying. Note that <code>toFixed</code> returns a <b>string</b>, so <code>(0.1 + 0.2).toFixed(2) + 1</code> would give <code>"0.301"</code>.'''),

Q("i", "Turning values into strings", r'''
console.log(String(null), String(undefined));
console.log(String([1, [2, 3]]), String({}));
''', '''
null undefined
1,2,3 [object Object]
''', '''
Arrays become their items joined with commas, even nested ones. Plain objects become <code>"[object Object]"</code>. You'll see that text on real sites when someone puts an object straight into the page; <code>JSON.stringify(obj)</code> is what they meant.'''),

Q("a", "valueOf and toString on your own object", r'''
const price = {
  valueOf() { return 100; },
  toString() { return "₹100"; }
};
console.log(price + 1);
console.log(`${price}`);
console.log(price > 50);
''', '''
101
₹100
true
''', '''
When JavaScript needs a primitive, maths and comparisons ask <code>valueOf()</code> first. Template literals and <code>String()</code> ask <code>toString()</code> first. That's how <code>Date</code> objects can be subtracted (<code>valueOf</code> gives milliseconds) but print as text.'''),

Q("a", "Very large numbers", r'''
console.log(9999999999999999);
console.log(Number.MAX_SAFE_INTEGER);
console.log(Number.MAX_SAFE_INTEGER + 2);
''', '''
10000000000000000
9007199254740991
9007199254740992
''', '''
Above <code>Number.MAX_SAFE_INTEGER</code> (about 9 million billion), not every whole number can be stored, so values get rounded. This matters for long IDs (order IDs, tweet IDs): keep them as <b>strings</b>, or use <code>BigInt</code> (<code>9007199254740993n</code>).'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-equal", "title": "Equality & Comparison",
 "intro": "<code>===</code> compares value <b>and</b> type, with no conversion. <code>==</code> converts first, using rules that surprise people. Use <code>===</code> everywhere; the one common exception is <code>x == null</code>, which checks for both <code>null</code> and <code>undefined</code>.",
 "items": [
Q("b", "== vs ===", r'''
console.log(1 == "1");
console.log(1 === "1");
console.log(0 == false);
console.log("" == 0);
console.log(null == undefined);
console.log(null === undefined);
''', '''
true
false
true
true
true
false
''', '''
<code>==</code> converts both sides to numbers when the types differ: <code>"1"</code> → 1, <code>false</code> → 0, <code>""</code> → 0. <code>null == undefined</code> is a special rule: they equal each other and nothing else.'''),

Q("i", "null compared with 0", r'''
console.log(null == 0);
console.log(null >= 0);
console.log(null > 0);
console.log(undefined == 0);
console.log(undefined >= 0);
''', '''
false
true
false
false
false
''', '''
<code>&gt;=</code> and <code>&gt;</code> convert <code>null</code> to 0, so <code>null &gt;= 0</code> is true. But <code>==</code> has its special rule (null only equals undefined), so <code>null == 0</code> is false. <code>undefined</code> becomes <code>NaN</code>, and every comparison with <code>NaN</code> is false.'''),

Q("a", "[] == ![]", r'''
console.log([] == ![]);
console.log([] == []);
console.log([0] == false);
console.log("" == []);
''', '''
true
false
true
true
''', '''
Step by step: <code>![]</code> is <code>false</code> (an array is truthy). Now <code>[] == false</code>: both become numbers, <code>[]</code> → <code>""</code> → 0 and <code>false</code> → 0, so true. <code>[] == []</code> compares two <b>different</b> objects, so false. The lesson to say out loud: "this is why we use <code>===</code>".'''),

Q("i", "Comparing objects", r'''
const a = { x: 1 };
const b = { x: 1 };
const c = a;
console.log(a == b, a === b, a === c);
console.log(JSON.stringify(a) === JSON.stringify(b));
''', '''
false false true
true
''', '''
Objects are compared by <b>reference</b> (are they the same object in memory?), not by contents. <code>a</code> and <code>b</code> look the same but are two objects. <code>c</code> points at the same object as <code>a</code>. Comparing JSON strings is a quick content check, but it fails if the keys are in a different order.'''),

Q("i", "Comparing strings", r'''
console.log("10" < "9");
console.log(10 < 9);
console.log("10" < 9);
console.log("Zebra" < "apple");
''', '''
true
false
false
true
''', '''
Two strings are compared <b>character by character</b> like a dictionary: <code>"1"</code> comes before <code>"9"</code>, so <code>"10" &lt; "9"</code>. If one side is a number, both become numbers. Capital letters come before lowercase ones, so <code>"Zebra" &lt; "apple"</code>. This is why prices sorted as text come out wrong.'''),

Q("a", "Chained comparisons", r'''
console.log(1 < 2 < 3);
console.log(3 > 2 > 1);
''', '''
true
false
''', '''
JavaScript reads it left to right: <code>3 &gt; 2</code> is <code>true</code>, then <code>true &gt; 1</code> → <code>1 &gt; 1</code> → false. The first line is only right by luck. Write <code>a &lt; b &amp;&amp; b &lt; c</code>.'''),

Q("a", "NaN, -0 and Object.is", r'''
console.log(-0 === 0);
console.log(Object.is(-0, 0));
console.log(Object.is(NaN, NaN));
console.log([NaN].includes(NaN));
console.log([NaN].indexOf(NaN));
''', '''
true
false
true
true
-1
''', '''
<code>Object.is</code> is <code>===</code> with two fixes: <code>NaN</code> equals itself, and <code>0</code> and <code>-0</code> are different. <code>includes</code> can find <code>NaN</code>; <code>indexOf</code> uses <code>===</code>, so it can't.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-objects", "title": "Objects & References",
 "intro": "Primitives (numbers, strings, booleans) are copied. Objects and arrays are <b>shared by reference</b>: assigning one to another variable gives a second name for the <b>same</b> object.",
 "items": [
Q("b", "Two names, one object", r'''
const a = { score: 1 };
const b = a;
b.score = 99;
console.log(a.score);
''', '''
99
''', '''
<code>b = a</code> doesn't copy the object; both variables point to the same one. A change through <code>b</code> is visible through <code>a</code>.'''),

Q("i", "Spread copies only one level", r'''
const user = { name: "Asha", address: { city: "Pune" } };
const copy = { ...user };
copy.name = "Ravi";
copy.address.city = "Delhi";
console.log(user.name, user.address.city);
''', '''
Asha Delhi
''', '''
<code>{ ...user }</code> is a <b>shallow</b> copy: top-level values are copied, but <code>address</code> is still the same inner object in both. Use <code>structuredClone(user)</code> for a deep copy.'''),

Q("i", "What a JSON round-trip loses", r'''
const original = { when: new Date(0), fn() {}, missing: undefined, n: NaN };
const copy = JSON.parse(JSON.stringify(original));
console.log(Object.keys(copy));
console.log(typeof copy.when, copy.n);
''', '''
['when', 'n']
string null
''', '''
<code>JSON.stringify</code> drops functions and <code>undefined</code> values, turns dates into <b>strings</b>, and turns <code>NaN</code>/<code>Infinity</code> into <code>null</code>. It's fine for plain data, and not a true deep copy.'''),

Q("i", "Changing vs replacing an object passed to a function", r'''
function update(obj) {
  obj.count = 5;
  obj = { count: 100 };
}
const data = { count: 1 };
update(data);
console.log(data.count);
''', '''
5
''', '''
The function gets a copy of the <b>reference</b>. Changing a property through it changes the caller's object (count becomes 5). Reassigning <code>obj</code> only points the local name at a new object; the caller never sees it.'''),

Q("b", "Primitives are copied", r'''
let n = 1;
function inc(x) {
  x++;
  return x;
}
console.log(inc(n), n);
''', '''
2 1
''', '''
Numbers are copied into the parameter, so changing <code>x</code> never touches <code>n</code>.'''),

Q("a", "The order of object keys", r'''
const obj = { b: 1, 2: "two", a: 2, 1: "one" };
console.log(Object.keys(obj));
''', '''
['1', '2', 'b', 'a']
''', '''
Keys that look like whole numbers come first, in number order. Other string keys keep the order they were added in. All keys come back as <b>strings</b>.'''),

Q("i", "Number keys and string keys", r'''
const obj = { 1: "a", "1": "b" };
console.log(obj[1], Object.keys(obj).length);
''', '''
b 1
''', '''
Object keys are always strings, so <code>1</code> and <code>"1"</code> are the <b>same</b> key and the second one overwrites the first. (A <code>Map</code> keeps them separate.)'''),

Q("i", "delete, in and undefined values", r'''
const car = { brand: "Tata", color: undefined };
delete car.brand;
console.log(car.brand, "color" in car, car.hasOwnProperty("color"));
''', '''
undefined true true
''', '''
After <code>delete</code>, reading <code>brand</code> gives <code>undefined</code>. But a property can also <b>exist</b> with the value <code>undefined</code>, like <code>color</code>. To check if a key exists, use <code>in</code> or <code>Object.hasOwn(car, "color")</code>, not <code>car.color !== undefined</code>.'''),

Q("a", "Object.freeze is shallow", r'''
const cfg = Object.freeze({ level: 1, opts: { debug: false } });
cfg.level = 2;
cfg.opts.debug = true;
console.log(cfg.level, cfg.opts.debug);
''', '''
1 true
''', '''
Changing a frozen property is silently ignored in normal code (and throws in strict mode). But <code>freeze</code> only locks the top level, so the inner <code>opts</code> object can still change.'''),

Q("b", "Optional chaining, || and ??", r'''
const user = { profile: null, age: 0 };
console.log(user.profile?.name);
console.log(user.age || 18);
console.log(user.age ?? 18);
console.log(user.settings?.theme ?? "light");
''', '''
undefined
18
0
light
''', '''
<code>?.</code> stops and returns <code>undefined</code> instead of throwing when the left side is <code>null</code>/<code>undefined</code>. <code>||</code> replaces <b>any</b> falsy value, so an age of 0 is wrongly replaced by 18. <code>??</code> only replaces <code>null</code>/<code>undefined</code>, so 0 is kept. Use <code>??</code> for defaults.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-arrays", "title": "Arrays",
 "intro": "Know which methods <b>change</b> the original array (<code>push, pop, shift, unshift, splice, sort, reverse, fill</code>) and which <b>return a new one</b> (<code>map, filter, slice, concat</code>, spread, and the newer <code>toSorted, toReversed</code>).",
 "items": [
Q("b", "sort() on numbers", r'''
console.log([10, 1, 5, 100].sort());
console.log([10, 1, 5, 100].sort((a, b) => a - b));
''', '''
[1, 10, 100, 5]
[1, 5, 10, 100]
''', '''
Without a compare function, <code>sort</code> turns items into <b>strings</b> and sorts them like words: <code>"10"</code> comes before <code>"5"</code>. For numbers always pass <code>(a, b) =&gt; a - b</code> (ascending) or <code>b - a</code> (descending).'''),

Q("i", "['1', '2', '3'].map(parseInt)", r'''
console.log(["1", "2", "3"].map(parseInt));
''', '''
[1, NaN, NaN]
''', '''
<code>map</code> passes <b>three</b> arguments: the item, its index and the array. <code>parseInt</code> uses the second argument as the number base. So it runs <code>parseInt("1", 0)</code> = 1 (0 means "default"), <code>parseInt("2", 1)</code> = NaN (base 1 doesn't exist) and <code>parseInt("3", 2)</code> = NaN (binary has no 3). Fix: <code>.map(Number)</code> or <code>.map(s =&gt; parseInt(s, 10))</code>.'''),

Q("b", "Setting length directly", r'''
const arr = [1, 2, 3];
arr.length = 1;
console.log(arr);
arr[4] = 5;
console.log(arr.length);
''', '''
[1]
5
''', '''
Making <code>length</code> smaller deletes items from the end. Writing to index 4 makes the array 5 long, with empty slots at 1 to 3. <code>arr.length = 0</code> is a quick way to empty an array in place.'''),

Q("b", "forEach returns nothing", r'''
const result = [1, 2, 3].forEach(n => n * 2);
console.log(result);
console.log([1, 2, 3].map(n => n * 2));
''', '''
undefined
[2, 4, 6]
''', '''
<code>forEach</code> just runs the function for each item and always returns <code>undefined</code>. If you want a new array, use <code>map</code>.'''),

Q("i", "map with curly braces and no return", r'''
console.log([1, 2, 3].map(n => { n * 2; }));
''', '''
[undefined, undefined, undefined]
''', '''
With <code>{ }</code>, an arrow function needs an explicit <code>return</code>; without one it returns <code>undefined</code>. Either write <code>n =&gt; n * 2</code> or <code>n =&gt; { return n * 2; }</code>.'''),

Q("a", "Returning an object from an arrow function", r'''
console.log([1, 2].map(n => { value: n }));
console.log([1, 2].map(n => ({ value: n })));
''', '''
[undefined, undefined]
[{value: 1}, {value: 2}]
''', '''
In the first line the braces are read as a <b>function body</b>, and <code>value:</code> as a label (an old, rarely used feature), so nothing is returned. Wrap the object in brackets to return it.'''),

Q("i", "sort changes the original", r'''
const a = [3, 1, 2];
const b = a.sort();
b.push(4);
console.log(a);
console.log(a === b);
''', '''
[1, 2, 3, 4]
true
''', '''
<code>sort</code> sorts <b>in place</b> and returns the same array, so <code>a</code> and <code>b</code> are one array. To keep the original, use <code>[...a].sort()</code> or <code>a.toSorted()</code>.'''),

Q("i", "slice vs splice", r'''
const arr = [1, 2, 3, 4, 5];
console.log(arr.slice(1, 3));
console.log(arr);
console.log(arr.splice(1, 3));
console.log(arr);
''', '''
[2, 3]
[1, 2, 3, 4, 5]
[2, 3, 4]
[1, 5]
''', '''
<code>slice(start, end)</code> copies a part (end not included) and leaves the array alone. <code>splice(start, count)</code> <b>removes</b> <code>count</code> items from the original and returns them. Memory trick: s<b>p</b>lice = <b>p</b>ermanent.'''),

Q("i", "reduce on an empty array", r'''
console.log([1, 2, 3].reduce((sum, n) => sum + n));
console.log([].reduce((sum, n) => sum + n, 0));
console.log([].reduce((sum, n) => sum + n));
''', '''
6
0
Uncaught TypeError: Reduce of empty array with no initial value
''', '''
Without a starting value, <code>reduce</code> uses the first item as the start, and an empty array has none. Always pass a starting value (<code>, 0</code>), for example when totalling a cart that might be empty.'''),

Q("i", "includes with objects", r'''
const list = [{ id: 1 }];
console.log(list.includes({ id: 1 }));
console.log(list.some(item => item.id === 1));
''', '''
false
true
''', '''
<code>includes</code> compares with <code>===</code>, and a new <code>{ id: 1 }</code> is a different object. To search by contents, use <code>some</code>, <code>find</code> or <code>findIndex</code>.'''),

Q("i", "Array(3) vs [3]", r'''
console.log(Array(3).length, [3].length);
console.log(Array(3).fill(0));
''', '''
3 1
[0, 0, 0]
''', '''
<code>Array(3)</code> with one number makes an <b>empty array of length 3</b>, not <code>[3]</code>. <code>Array.from({ length: 3 }, (_, i) =&gt; i)</code> builds <code>[0, 1, 2]</code>.'''),

Q("a", "Destructuring: swap and defaults", r'''
let x = 1, y = 2;
[x, y] = [y, x];
console.log(x, y);
const [p = 10, q = 20] = [undefined, null];
console.log(p, q);
''', '''
2 1
10 null
''', '''
Destructuring swaps two variables without a temp. Defaults kick in only for <code>undefined</code>, not <code>null</code>, the same rule as default function parameters.'''),

Q("b", "Spread on strings and Sets", r'''
console.log([..."hello"].reverse().join(""));
console.log([...new Set([1, 2, 2, 3, 3])]);
''', '''
olleh
[1, 2, 3]
''', '''
Spreading a string gives an array of characters. A <code>Set</code> keeps only unique values, so spreading it back into an array is the one-line "remove duplicates".'''),

Q("i", "filter(Boolean)", r'''
console.log([0, 1, "", "a", null, NaN, [], false].filter(Boolean));
''', '''
[1, 'a', []]
''', '''
<code>Boolean</code> is a function that returns true for truthy values, so this keeps only truthy items. The empty array survives, because <code>[]</code> is truthy.'''),

Q("a", "Extra properties and for...in on an array", r'''
const arr = [10, 20];
arr.extra = "x";
console.log(arr.length);
for (const key in arr) console.log(key);
for (const value of arr) console.log(value);
''', '''
2
0
1
extra
10
20
''', '''
An array is an object, so you can add a named property, but it doesn't change <code>length</code>. <code>for...in</code> loops over <b>keys</b> (as strings) and also picks up extra properties. <code>for...of</code> loops over <b>values</b>. For arrays, use <code>for...of</code>.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-strings", "title": "Strings",
 "intro": "Strings can't be changed in place. Every string method returns a <b>new</b> string.",
 "items": [
Q("b", "Changing one letter", r'''
let s = "hello";
s[0] = "H";
console.log(s);
console.log(s.toUpperCase(), s);
''', '''
hello
HELLO hello
''', '''
Strings are <b>immutable</b>: <code>s[0] = "H"</code> is silently ignored. <code>toUpperCase()</code> returns a new string and leaves <code>s</code> alone. To change a letter: <code>s = "H" + s.slice(1)</code>.'''),

Q("b", "replace vs replaceAll", r'''
console.log("a-b-c".replace("-", "+"));
console.log("a-b-c".replaceAll("-", "+"));
console.log("a-b-c".split("-"));
''', '''
a+b-c
a+b+c
['a', 'b', 'c']
''', '''
<code>replace</code> with a text pattern changes only the <b>first</b> match. Use <code>replaceAll</code>, or a regex with the <code>g</code> flag: <code>.replace(/-/g, "+")</code>.'''),

Q("b", "Length, out-of-range and at()", r'''
console.log("abc".length, "".length, " ".length);
console.log("Hello"[10]);
console.log("Hello".at(-1));
''', '''
3 0 1
undefined
o
''', '''
A space counts as a character. Reading past the end gives <code>undefined</code>, not an error. <code>at(-1)</code> counts from the end; <code>"Hello"[-1]</code> would be <code>undefined</code>.'''),

Q("b", "Template literals vs normal quotes", r'''
const price = 499, qty = 2;
console.log(`Total: ₹${price * qty}`);
console.log("Total: ₹${price * qty}");
''', '''
Total: ₹998
Total: ₹${price * qty}
''', '''
<code>${...}</code> only works inside <b>backticks</b>. In normal quotes it's just text. Seeing <code>${...}</code> printed on a live page means someone used the wrong quotes.'''),

Q("i", "trim and case-sensitive search", r'''
console.log("  QA  ".trim().length);
console.log("Adobe".includes("adobe"));
console.log("Adobe".toLowerCase().includes("adobe"));
''', '''
2
false
true
''', '''
<code>trim</code> removes spaces at both ends. String searches are <b>case-sensitive</b>, so lower-case both sides when comparing user input, emails or search terms.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-async", "title": "Event Loop, Promises & async/await",
 "intro": "The order is always: <b>1)</b> all normal (synchronous) code, top to bottom; <b>2)</b> every <b>microtask</b>: promise <code>.then</code>, the code after <code>await</code>, <code>queueMicrotask</code>; <b>3)</b> one <b>task</b>: a <code>setTimeout</code>, click or network callback. Then microtasks again, then the next task, and so on.",
 "items": [
Q("b", "setTimeout with 0 ms", r'''
console.log("A");
setTimeout(() => console.log("B"), 0);
console.log("C");
''', '''
A
C
B
''', '''
<code>setTimeout(fn, 0)</code> means "run after at least 0 ms, <b>once the current code is finished</b>". The callback waits in the task queue until A and C have printed.'''),

Q("i", "Promise vs setTimeout", r'''
console.log("1");
setTimeout(() => console.log("2"), 0);
Promise.resolve().then(() => console.log("3"));
console.log("4");
''', '''
1
4
3
2
''', '''
Normal code first: 1, 4. Then all microtasks: the <code>.then</code> prints 3. Only then the next task, the timer: 2. Promise callbacks <b>always</b> beat timers that are ready at the same time.'''),

Q("i", "What runs before and after await", r'''
async function run() {
  console.log("A");
  await null;
  console.log("B");
}
console.log("start");
run();
console.log("end");
''', '''
start
A
end
B
''', '''
An async function runs normally <b>until the first await</b>, so A prints straight away. <code>await</code> pauses <code>run</code> and hands control back, so "end" prints. The rest of <code>run</code> continues as a microtask.'''),

Q("a", "Timers created inside a then", r'''
console.log("1");
setTimeout(() => console.log("2"), 0);
Promise.resolve()
  .then(() => {
    console.log("3");
    setTimeout(() => console.log("4"), 0);
  })
  .then(() => console.log("5"));
console.log("6");
''', '''
1
6
3
5
2
4
''', '''
Sync: 1, 6. Microtasks: 3 (which queues timer 4 <b>behind</b> timer 2), then the chained 5. Tasks in the order they were queued: 2, then 4.'''),

Q("i", "The Promise executor runs immediately", r'''
console.log("A");
new Promise(resolve => {
  console.log("B");
  resolve();
  console.log("C");
}).then(() => console.log("D"));
console.log("E");
''', '''
A
B
C
E
D
''', '''
The function you pass to <code>new Promise(...)</code> runs <b>right away</b>, synchronously, so B and C print in order. <code>resolve()</code> doesn't stop the function. Only the <code>.then</code> callback waits for the microtask queue.'''),

Q("b", "Timers with different delays", r'''
setTimeout(() => console.log("100ms"), 100);
setTimeout(() => console.log("0ms"), 0);
setTimeout(() => console.log("10ms"), 10);
''', '''
0ms
10ms
100ms
''', '''
Timers run in order of <b>when they're due</b>, not the order they were written. The delay is a minimum, not a promise: a busy page can make them late.'''),

Q("a", "then chains vs queueMicrotask", r'''
setTimeout(() => console.log("timeout"), 0);
Promise.resolve()
  .then(() => console.log("then 1"))
  .then(() => console.log("then 2"));
queueMicrotask(() => console.log("microtask"));
''', '''
then 1
microtask
then 2
timeout
''', '''
At the start the microtask queue holds "then 1" and "microtask". "then 2" is only queued when "then 1" <b>finishes</b>, so it lands behind "microtask". The timer runs last.'''),

Q("i", "An async function always returns a promise", r'''
async function getNumber() {
  return 7;
}
console.log(getNumber() instanceof Promise);
getNumber().then(n => console.log(n));
''', '''
true
7
''', '''
Even <code>return 7</code> is wrapped in a promise. To get the 7, use <code>await getNumber()</code> or <code>.then</code>. Logging <code>getNumber()</code> directly shows <code>Promise {&lt;fulfilled&gt;: 7}</code>, a common "why is my value a Promise?" bug.'''),

Q("i", "catch, then carry on", r'''
Promise.reject(new Error("fail"))
  .then(() => console.log("A"))
  .catch(e => console.log("B", e.message))
  .then(() => console.log("C"));
''', '''
B fail
C
''', '''
A rejection skips every <code>.then</code> until a <code>.catch</code>. After <code>.catch</code> handles it, the chain is healthy again, so the next <code>.then</code> runs.'''),

Q("i", "Promise.all vs Promise.allSettled", r'''
const ok = Promise.resolve(1);
const bad = Promise.reject(new Error("x"));
Promise.all([ok, bad])
  .then(v => console.log("all", v))
  .catch(e => console.log("all failed:", e.message));
Promise.allSettled([ok, bad])
  .then(r => console.log(r.map(x => x.status)));
''', '''
['fulfilled', 'rejected']
all failed: x
''', '''
<code>Promise.all</code> rejects as soon as <b>one</b> promise fails, and you lose the other results. <code>Promise.allSettled</code> waits for all of them and reports each one's status. Use it when one failed widget shouldn't blank the whole page.</p>
<p><b>Why allSettled prints first:</b> the rejection has to pass through the <code>.then</code> before it reaches <code>.catch</code>, and every link in a chain costs one more microtask step. The allSettled callback is only one link away, so it wins. In an interview it's fine to say "the order between the two depends on chain length; what matters is all fails fast and allSettled reports everything".'''),

Q("a", "Promise.race", r'''
const slow = new Promise(r => setTimeout(() => r("slow"), 200));
const fast = new Promise(r => setTimeout(() => r("fast"), 50));
Promise.race([slow, fast]).then(v => console.log(v));
''', '''
fast
''', '''
<code>race</code> settles with whichever promise settles first. A common use is a timeout: race the <code>fetch</code> against a promise that rejects after 5 seconds.'''),

Q("a", "try/catch around setTimeout", r'''
try {
  setTimeout(() => {
    throw new Error("boom");
  }, 0);
} catch (e) {
  console.log("caught");
}
console.log("after");
''', '''
after
Uncaught Error: boom
''', '''
The <code>try</code> block finishes long before the timer fires, so the error is thrown <b>outside</b> it and nobody catches it. Put the <code>try/catch</code> inside the callback, or use <code>await</code> inside an async function's <code>try</code>.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-func", "title": "Functions",
 "items": [
Q("b", "Default parameters with undefined, null and ''", r'''
function greet(name = "Guest") {
  console.log("Hi " + name);
}
greet();
greet(undefined);
greet(null);
greet("");
''', '''
Hi Guest
Hi Guest
Hi null
Hi
''', '''
A default is used only when the argument is <b>missing or <code>undefined</code></b>. <code>null</code> and <code>""</code> are real values, so they're kept (the last line prints "Hi " with an empty name).'''),

Q("i", "arguments, rest and function.length", r'''
function count() {
  return arguments.length;
}
const arrow = (...nums) => nums.length;
console.log(count(1, 2, 3), arrow(1, 2), count.length);
''', '''
3 2 0
''', '''
Normal functions get an <code>arguments</code> object with every argument passed, even ones not declared. Arrow functions don't have <code>arguments</code>; use rest parameters (<code>...nums</code>), which give a real array. <code>count.length</code> is the number of <b>declared</b> parameters: none.'''),

Q("i", "function.length with a default parameter", r'''
function f(a, b = 2, c) {}
console.log(f.length);
''', '''
1
''', '''
<code>length</code> counts parameters only <b>up to the first one with a default</b> (or a rest parameter).'''),

Q("a", "return on its own line", r'''
function getUser() {
  return
  { name: "Asha" };
}
console.log(getUser());
''', '''
undefined
''', '''
Automatic semicolon insertion adds a <code>;</code> right after <code>return</code> when the line ends there, so the function returns <code>undefined</code>. The object below is never reached. Always open the brace on the <b>same line</b> as <code>return</code>.'''),

Q("i", "Currying", r'''
const add = a => b => c => a + b + c;
console.log(add(1)(2)(3));
console.log(typeof add(1)(2));
''', '''
6
function
''', '''
Each arrow returns another function until all three numbers are in. <code>add(1)(2)</code> is still waiting for <code>c</code>, so it's a function. Each inner function remembers the earlier numbers through closures.'''),

Q("a", "A named function expression", r'''
const fact = function inner(n) {
  return n <= 1 ? 1 : n * inner(n - 1);
};
console.log(fact(5));
console.log(typeof inner);
''', '''
120
undefined
''', '''
The name <code>inner</code> exists only <b>inside</b> the function itself (handy for recursion and clearer stack traces). Outside, only <code>fact</code> exists.'''),

Q("i", "A run-once function", r'''
function once(fn) {
  let done = false;
  return (...args) => {
    if (done) return "already done";
    done = true;
    return fn(...args);
  };
}
const pay = once(amount => "paid " + amount);
console.log(pay(100));
console.log(pay(200));
''', '''
paid 100
already done
''', '''
The closure remembers <code>done</code> between calls. This is how a "Pay" button guards against double-clicks, or a tracking call is stopped from firing twice.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-class", "title": "Classes & Prototypes",
 "items": [
Q("i", "Methods live on the prototype", r'''
function Dog(name) {
  this.name = name;
}
Dog.prototype.bark = function () {
  return this.name + " says woof";
};
const d = new Dog("Bruno");
console.log(d.bark());
console.log(d.hasOwnProperty("bark"), "bark" in d);
''', '''
Bruno says woof
false true
''', '''
<code>bark</code> isn't stored on <code>d</code> itself; it's on <code>Dog.prototype</code>, and every dog shares it. <code>hasOwnProperty</code> only checks the object itself; <code>in</code> also searches up the prototype chain.'''),

Q("i", "super in a subclass", r'''
class Animal {
  constructor(name) { this.name = name; }
  speak() { return this.name + " makes a sound"; }
}
class Cat extends Animal {
  speak() { return super.speak() + " (meow)"; }
}
console.log(new Cat("Kitty").speak());
''', '''
Kitty makes a sound (meow)
''', '''
<code>Cat</code> overrides <code>speak</code>, and <code>super.speak()</code> calls the parent's version. <code>Cat</code> has no constructor, so the parent's runs automatically.'''),

Q("a", "Static methods", r'''
class MathUtil {
  static square(x) { return x * x; }
}
console.log(MathUtil.square(4));
console.log(typeof new MathUtil().square);
''', '''
16
undefined
''', '''
<code>static</code> methods belong to the <b>class</b>, not to its objects. Like <code>Array.isArray</code> or <code>Object.keys</code>: you call them on the class name.'''),

Q("a", "A getter with no setter", r'''
class Temp {
  constructor(c) { this.c = c; }
  get f() { return this.c * 9 / 5 + 32; }
}
const t = new Temp(100);
console.log(t.f);
t.f = 0;
console.log(t.f);
''', '''
212
212
''', '''
<code>t.f</code> looks like a property but runs the getter each time. With no setter, assigning to it is silently ignored in normal code (strict mode would throw).'''),

Q("i", "Private fields", r'''
class Account {
  #balance = 100;
  get balance() { return this.#balance; }
}
const acc = new Account();
console.log(acc.balance, acc["#balance"]);
''', '''
100 undefined
''', '''
<code>#balance</code> is truly private: code outside the class can't read it at all. <code>acc["#balance"]</code> just looks for an ordinary property with that name, which doesn't exist.'''),

Q("a", "Looking up the prototype chain", r'''
const parent = { greet() { return "hi from parent"; } };
const child = Object.create(parent);
child.greet = function () { return "hi from child"; };
console.log(child.greet());
delete child.greet;
console.log(child.greet());
''', '''
hi from child
hi from parent
''', '''
JavaScript looks on the object first, then on its prototype. Once the child's own <code>greet</code> is deleted, the parent's is found.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-classic", "title": "Classic Tricky Ones",
 "intro": "The famous one-liners interviewers love. Explain them step by step instead of reciting the answer.",
 "items": [
Q("i", "typeof typeof", r'''
console.log(typeof typeof 1);
''', '''
string
''', '''
<code>typeof 1</code> is the <b>string</b> <code>"number"</code>, and the type of any string is <code>"string"</code>.'''),

Q("i", "Banana", r'''
console.log(("b" + "a" + +"a" + "a").toLowerCase());
''', '''
banana
''', '''
<code>+"a"</code> (unary plus) tries to make a number from <code>"a"</code> and gets <code>NaN</code>. So it's <code>"ba" + NaN + "a"</code> = <code>"baNaNa"</code>, lower-cased.'''),

Q("i", "Adding two arrays", r'''
console.log([1, 2, 3] + [4, 5, 6]);
''', '''
1,2,34,5,6
''', '''
Both arrays become strings (<code>"1,2,3"</code> and <code>"4,5,6"</code>), and <code>+</code> joins them. To combine arrays, use <code>[...a, ...b]</code> or <code>a.concat(b)</code>.'''),

Q("a", "i++ + ++i", r'''
let i = 0;
console.log(i++ + ++i);
console.log(i);
''', '''
2
2
''', '''
<code>i++</code> gives the <b>old</b> value (0), then <code>i</code> becomes 1. <code>++i</code> increases first (to 2) and gives the new value. So 0 + 2 = 2, and <code>i</code> ends at 2.'''),

Q("i", "Dividing by zero", r'''
console.log(1 / 0, -1 / 0, 0 / 0);
''', '''
Infinity -Infinity NaN
''', '''
JavaScript doesn't throw on division by zero. A <code>NaN</code> or <code>Infinity</code> showing as a price or percentage on a page usually means a missing value or an empty list was divided.'''),

Q("a", "Strings, minus signs and numbers", r'''
console.log("5" * "5");
console.log("5" + - "2");
console.log("5" - - "2");
''', '''
25
5-2
7
''', '''
<code>*</code> converts both to numbers: 25. In the second line, <code>-"2"</code> is the number -2, then <code>"5" + -2</code> joins text: <code>"5-2"</code>. In the third, <code>-</code> converts both: 5 - (-2) = 7.'''),

Q("b", "Negative indexes", r'''
const arr = [1, 2, 3];
console.log(arr.at(-1), arr[-1]);
''', '''
3 undefined
''', '''
<code>arr[-1]</code> looks for a property literally named <code>"-1"</code>, which doesn't exist. <code>at(-1)</code> counts from the end.'''),

Q("b", "Double negation", r'''
console.log(!!"false", !!0, !!"0", !!null);
''', '''
true false true false
''', '''
<code>!!</code> turns any value into its true/false meaning. Any non-empty string is truthy, even <code>"false"</code> and <code>"0"</code>. This catches out values read from inputs, URLs or localStorage, which are always strings.'''),

Q("i", "instanceof Object", r'''
console.log([] instanceof Object, null instanceof Object);
console.log(typeof null === "object" && null !== null);
''', '''
true false
false
''', '''
Arrays inherit from <code>Object</code>, so true. <code>null</code> has no prototype, so <code>instanceof</code> says false even though <code>typeof null</code> says <code>"object"</code>. A safe "is this a real object?" check is <code>value !== null &amp;&amp; typeof value === "object"</code>.'''),

Q("b", "Symbols are always unique", r'''
console.log(typeof Symbol(), Symbol("id") === Symbol("id"));
''', '''
symbol false
''', '''
Each <code>Symbol()</code> call makes a brand-new unique value; the text is only a label. Symbols are used as property keys that can't clash with anyone else's.'''),

Q("i", "Array.from with a length", r'''
console.log(Array.from({ length: 3 }, (_, i) => i * 2));
console.log(Array.from("abc"));
''', '''
[0, 2, 4]
['a', 'b', 'c']
''', '''
<code>Array.from</code> builds an array from anything with a <code>length</code> or anything you can loop over (strings, Sets, NodeLists). The second argument maps each item as it goes.'''),
]},

# ---------------------------------------------------------------------------
{"id": "o-dom", "title": "DOM & Events (Browser Only)",
 "intro": "These need a real page, so they run in Chrome, not Node. Each question shows the HTML, then the script.",
 "items": [
Q("b", "querySelector that finds nothing", r'''
const btn = document.querySelector("#buy-now");
console.log(btn);
btn.addEventListener("click", () => {});
''', '''
null
Uncaught TypeError: Cannot read properties of null (reading 'addEventListener')
''', '''
There's no element with <code>id="buy-now"</code> (the real id is <code>buyNow</code>), so <code>querySelector</code> returns <code>null</code>. Calling a method on <code>null</code> throws. The same error appears when the script runs <b>before</b> the HTML exists: fix with <code>defer</code> or <code>DOMContentLoaded</code>.''',
html='<button id="buyNow">Buy</button>'),

Q("b", "textContent vs innerText vs innerHTML", r'''
const p = document.querySelector("#msg");
console.log(p.textContent);
console.log(p.innerText);
console.log(p.innerHTML);
''', '''
Hello Secret world
Hello world
Hello <span style="display:none">Secret</span> <b>world</b>
''', '''
<code>textContent</code> gives all the text, even hidden parts. <code>innerText</code> gives what is <b>visible</b> on screen (it respects CSS). <code>innerHTML</code> gives the HTML markup. Prefer <code>textContent</code> for setting text; <code>innerHTML</code> with user input is an XSS risk.''',
html='<p id="msg">Hello <span style="display:none">Secret</span> <b>world</b></p>'),

Q("i", "A live HTMLCollection vs a static NodeList", r'''
const live = document.getElementsByClassName("item");
const snapshot = document.querySelectorAll(".item");
const li = document.createElement("li");
li.className = "item";
document.querySelector("ul").appendChild(li);
console.log(live.length, snapshot.length);
''', '''
3 2
''', '''
<code>getElementsByClassName</code> returns a <b>live</b> collection that updates automatically. <code>querySelectorAll</code> returns a <b>snapshot</b> taken at that moment. Run it again to see new elements.''',
html='<ul><li class="item">One</li><li class="item">Two</li></ul>'),

Q("i", "Event bubbling order", r'''
document.querySelector("#outer").addEventListener("click", () => console.log("outer"));
document.querySelector("#inner").addEventListener("click", () => console.log("inner"));
document.querySelector("#inner").click();
''', '''
inner
outer
''', '''
A click starts at the element you clicked and then <b>bubbles</b> up to each parent. That's why one listener on a parent can handle clicks for all its children (event delegation).''',
html='<div id="outer"><button id="inner">Click</button></div>'),

Q("a", "Capturing runs first", r'''
document.querySelector("#outer").addEventListener("click", () => console.log("outer"), true);
document.querySelector("#inner").addEventListener("click", () => console.log("inner"));
document.querySelector("#inner").click();
''', '''
outer
inner
''', '''
The third argument <code>true</code> listens in the <b>capturing</b> phase, which goes from the top of the page <b>down</b> to the target before bubbling back up. Analytics libraries sometimes use it to see clicks before the page's own code stops them.''',
html='<div id="outer"><button id="inner">Click</button></div>'),

Q("i", "stopPropagation", r'''
document.querySelector("#outer").addEventListener("click", () => console.log("outer"));
document.querySelector("#inner").addEventListener("click", e => {
  e.stopPropagation();
  console.log("inner");
});
document.querySelector("#inner").click();
''', '''
inner
''', '''
<code>stopPropagation()</code> stops the event from bubbling to parents, so the outer listener never hears it. A site doing this can silently break click tracking set on the document. (<code>preventDefault()</code> is different: it cancels the browser's default action, like following a link.)''',
html='<div id="outer"><button id="inner">Click</button></div>'),

Q("b", "data-* attributes and dataset", r'''
const card = document.querySelector(".product");
console.log(card.dataset.productId, card.dataset.price);
console.log(typeof card.dataset.price);
''', '''
SH-42 499
string
''', '''
<code>data-product-id</code> becomes <code>dataset.productId</code> (the dashes become camelCase). Every value is a <b>string</b>, so convert with <code>Number()</code> before doing maths.''',
html='<div class="product" data-product-id="SH-42" data-price="499">Shoes</div>'),

Q("i", "The value attribute vs the value property", r'''
const input = document.querySelector("#qty");
input.value = "5";
console.log(input.value);
console.log(input.getAttribute("value"));
console.log(typeof input.value);
''', '''
5
1
string
''', '''
The <b>attribute</b> (in the HTML) is the starting value and doesn't change when the user types. The <b>property</b> <code>.value</code> is the current value. In the Elements panel you see attributes, so the HTML can show <code>value="1"</code> while the box shows 5. Input values are always strings.''',
html='<input id="qty" type="number" value="1">'),

Q("i", "classList.toggle returns the new state", r'''
const menu = document.querySelector("#menu");
console.log(menu.classList.toggle("open"));
console.log(menu.classList.toggle("open"));
console.log(menu.className);
''', '''
true
false
menu
''', '''
<code>toggle</code> adds the class if it's missing and removes it if it's there, and returns <code>true</code> if the class is now present. Other useful ones: <code>add</code>, <code>remove</code>, <code>contains</code>, <code>replace</code>.''',
html='<nav id="menu" class="menu"></nav>'),

Q("a", "e.target vs e.currentTarget", r'''
document.querySelector("#list").addEventListener("click", e => {
  console.log(e.target.tagName, e.currentTarget.tagName);
});
document.querySelector("#list b").click();
''', '''
B UL
''', '''
<code>target</code> is the exact element clicked (the <code>&lt;b&gt;</code>). <code>currentTarget</code> is the element the listener is attached to (the <code>&lt;ul&gt;</code>). For delegation, use <code>e.target.closest("li")</code> to find the item that was clicked.''',
html='<ul id="list"><li><b>First</b> item</li></ul>'),
]},
]
