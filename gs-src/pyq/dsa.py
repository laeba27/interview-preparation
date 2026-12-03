"""PYQs — Data Structures and Algorithms (part of notes/cs-pyq.html).

Questions are from ISRO Scientist/Engineer 'SC' (CS), UGC NET CS, GATE CS and NIELIT Scientist papers, copied from the
GATE Overflow compilations (ISRO, UGC NET, NIELIT and GATE CSE volumes) with their year tags and answer keys.
Every computed answer was re-checked with a script. Solutions are written fresh, in simple words.
"""
from h import S, plain, key, trap, note, h, p, ul, ol, table, code
from .qh import q

PART = "Part 4 — Data Structures and Algorithms"
NAV = "DS &amp; Algorithms"


def rev(*links):
    """'Revise:' line linking to the notes. links = (href, text) pairs; only ids that exist in notes/."""
    return note("Revise: " + " · ".join(f'<a href="{href}">{text}</a>' for href, text in links))


GOVT = ("govt-it-officer.html#s10", "IT officer notes — DS &amp; Algorithms")

SECTIONS = [
    # ------------------------------------------------------------------ 1
    S("p-dsa-stack", "Arrays &amp; Stacks — Address Calculation, Infix/Postfix/Prefix",
      plain("Array questions ask you to count elements or find an element's address. Stack questions ask you to "
            "convert between infix, postfix and prefix, to evaluate a postfix expression, or to check whether an "
            "output order is possible.",
            "One idea covers most of them: in a postfix expression, every operator uses the <b>two values on top of "
            "the stack</b>. The value popped first is the <b>right</b> operand.")
      + q("ISRO 2013",
          "Let A(1:8, −5:5, −10:5) be a three dimensional array. How many elements are there in the array A?",
          ["1200", "1408", "33", "1050"], "(b) 1408",
          p("Number of values in a range L : U is <b>U − L + 1</b>. Work it out for each dimension.")
          + ul("1 : 8 → 8 − 1 + 1 = 8", "−5 : 5 → 5 − (−5) + 1 = 11", "−10 : 5 → 5 − (−10) + 1 = 16")
          + p("Total elements = 8 × 11 × 16 = <b>1408</b>.")
          + trap("A multi-dimensional array holds the <b>product</b> of the sizes, not their sum. "
                 "Also do not forget the +1 in each range: −5 : 5 has 11 values, not 10.")
          + rev(("dsa.html#s6", "Arrays"), GOVT), level="b")
      + q("GATE CS 1998",
          "Let A be a two dimensional array declared as follows:<pre>A: array [1 .... 10] [1 ..... 15] of integer;</pre>"
          "Assuming that each integer takes one memory location, the array is stored in row-major order and the first "
          "element of the array is stored at location 100, what is the address of the element A[i][j]?",
          ["15i + j + 84", "15j + i + 84", "10i + j + 89", "10j + i + 89"], "(a) 15i + j + 84",
          p("<b>Row-major</b> means the array is stored row after row. Each row has 15 elements (columns 1 to 15).")
          + p("To reach A[i][j] we skip (i − 1) full rows and then (j − 1) elements in row i:")
          + p("Address = 100 + (i − 1) × 15 + (j − 1) = 100 + 15i − 15 + j − 1 = <b>15i + j + 84</b>.")
          + p("Check: A[1][1] should be at 100 → 15 + 1 + 84 = 100. Correct.")
          + trap("In column-major order you would skip (j − 1) full <i>columns</i> of 10 elements each, giving "
                 "10j + i + 89 (option d). Read which order the question says.")
          + rev(("dsa.html#s6", "Arrays"), GOVT), level="b")
      + q("ISRO Dec 2017",
          "In a compact one-dimensional array representation for lower triangular matrix (all elements above diagonal "
          "are zero) of size n × n, non zero elements of each row are stored one after another, starting from first "
          "row, the index of (i, j)<sup>th</sup> element in this new representation is",
          ["i + j", "j + i(i − 1)/2", "i + j − 1", "i + j(j − 1)/2"], "(b) j + i(i − 1)/2",
          p("In a lower triangular matrix, row 1 has 1 stored element, row 2 has 2, row 3 has 3, and so on.")
          + p("Before row i, the rows 1 to (i − 1) hold 1 + 2 + … + (i − 1) = <b>i(i − 1)/2</b> elements.")
          + p("Inside row i, element (i, j) is the j-th one. So its index (counting from 1) is <b>i(i − 1)/2 + j</b>.")
          + p("Check with (3, 2): rows 1 and 2 hold 3 elements, so (3, 2) is the 5th. Formula: 3·2/2 + 2 = 5. Correct.")
          + trap("Option (d) swaps i and j. That formula is for an <i>upper</i> triangular matrix stored column by column.")
          + rev(("dsa.html#s6", "Arrays")), level="i")
      + q("ISRO 2017",
          "Choose the equivalent prefix form of the following expression<pre>(a+(b-c))*((d-e)/(f+g-h))</pre>",
          ["*+a-bc/-de-+fgh", "*+a-bc-/de-+fgh", "*+a-bc/-ed-+fgh", "*+ab-c/-de-+fgh"], "(a) *+a-bc/-de-+fgh",
          p("Convert the innermost brackets first. In prefix, the operator comes <b>before</b> its two operands.")
          + ul("b − c → <b>−bc</b>, so a + (b − c) → <b>+a−bc</b>",
               "d − e → <b>−de</b>",
               "f + g − h is (f + g) − h, because + and − are left associative → <b>−+fgh</b>",
               "(d − e) / (f + g − h) → <b>/−de−+fgh</b>",
               "whole expression: * (left part) (right part) → <b>*+a−bc/−de−+fgh</b>")
          + trap("Option (c) writes −ed, which means e − d. Option (b) puts the / in the wrong place.")
          + rev(("dsa.html#s9", "Stacks"), GOVT), level="i")
      + q("GATE CS 2007 · ISRO 2016",
          "The following postfix expression with single digit operands is evaluated using a stack:"
          "<pre>8 2 3 ^ / 2 3 * + 5 1 * -</pre>"
          "Note that ^ is the exponentiation operator. The top two elements of the stack after the first * is evaluated are",
          ["6, 1", "5, 7", "3, 2", "1, 5"], "(a) 6, 1",
          p("Push numbers. For an operator, pop two values, apply it, push the result.")
          + table(["Read", "Action", "Stack (bottom → top)"],
                  ["8, 2, 3", "push", "8 2 3"],
                  ["^", "2 ^ 3 = 8", "8 8"],
                  ["/", "8 / 8 = 1", "1"],
                  ["2, 3", "push", "1 2 3"],
                  ["* (first *)", "2 × 3 = 6", "1 6"])
          + p("The top is 6 and the element below it is 1. So the top two elements are <b>6, 1</b>.")
          + note("The same question was repeated as ISRO 2016 Q27. UGC NET Dec 2018 asked the same pattern with "
                 "<i>6 2 3 * / 4 2 * + 6 8 * −</i> (answer 8, 1).")
          + rev(("dsa.html#s9", "Stacks — postfix evaluation")), level="i")
      + q("NIELIT 2018",
          "Evaluation of the given postfix expression <b>10 10 + 60 6 / * 8 −</b> is",
          ["192", "190", "110", "92"], "(a) 192",
          ul("10 10 + → 20", "60 6 / → 10 (stack now 20, 10)", "* → 20 × 10 = 200", "8 − → 200 − 8 = <b>192</b>")
          + trap("For − and /, the value popped <b>second</b> is the left operand: 200 − 8, not 8 − 200.")
          + rev(("dsa.html#s9", "Stacks")), level="b")
      + q("ISRO Dec 2017",
          "Which of the following permutation can be obtained in the same order using a stack assuming that input is "
          "the sequence 5, 6, 7, 8, 9 in that order?",
          ["7, 8, 9, 5, 6", "5, 9, 6, 7, 8", "7, 8, 9, 6, 5", "9, 8, 7, 5, 6"], "(c) 7, 8, 9, 6, 5",
          p("Rule: once a number is popped, every number pushed <b>before</b> it that is still in the stack must come "
            "out in <b>reverse</b> order (last in, first out).")
          + p("(c): push 5, 6, 7 → pop 7; push 8 → pop 8; push 9 → pop 9; now stack has 5, 6 → pop 6, then 5. "
              "Output 7, 8, 9, 6, 5. Possible.")
          + p("(a) and (d) need 5 to come out before 6 while 6 is above 5 in the stack — impossible. "
              "(b): after 5 is out, 6, 7, 8, 9 are pushed and 9 is popped; now 8 is on top, so 6 cannot come next — impossible.")
          + rev(("dsa.html#s9", "Stacks")), level="i")
      + key("Array address = base + (number of elements skipped) × size; row-major skips whole rows. For postfix, "
            "trace the stack in a small table; for prefix/postfix conversion, work from the innermost bracket outward.",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 2
    S("p-dsa-queue", "Queues, Circular Queues &amp; Linked Lists",
      plain("Queue questions test where the next element goes in a circular array and the full/empty conditions. "
            "Linked list questions test which operation needs a walk through the list, and the pointer changes "
            "for insert and delete.",
            "Remember: a circular array of size n that uses the condition <b>front == rear</b> for empty can hold "
            "only <b>n − 1</b> elements. One slot is always left free.")
      + q("ISRO 2014",
          "Consider a standard Circular Queue implementation (which has the same condition for Queue Full and Queue "
          "Empty) whose size is 11 and the elements of the queue are q[0], q[1], … q[10]. The front and rear pointers "
          "are initialized to point at q[2]. In which position will the ninth element be added?",
          ["q[0]", "q[1]", "q[9]", "q[10]"], "(a) q[0]",
          p("To insert: rear = (rear + 1) mod 11, then store the element at q[rear].")
          + p("rear starts at 2, so the elements go to q[3], q[4], q[5], q[6], q[7], q[8], q[9], q[10] — that is 8 elements.")
          + p("The ninth: rear = (10 + 1) mod 11 = <b>0</b>, so it goes into q[0].")
          + trap("The first element does not go into q[2]. rear moves first, then the element is stored.")
          + rev(("dsa.html#s10", "Queues"), GOVT), level="i")
      + q("GATE CS 2012",
          "Suppose a circular queue of capacity (n − 1) elements is implemented with an array of n elements. Assume "
          "that the insertion and deletion operations are carried out using REAR and FRONT as array index variables, "
          "respectively. Initially, REAR = FRONT = 0. The conditions to detect queue full and queue empty are:",
          ["full: (REAR+1) mod n == FRONT<br>empty: REAR == FRONT",
           "full: (REAR+1) mod n == FRONT<br>empty: (FRONT+1) mod n == REAR",
           "full: REAR == FRONT<br>empty: (REAR+1) mod n == FRONT",
           "full: (FRONT+1) mod n == REAR<br>empty: REAR == FRONT"],
          "(a) full: (REAR+1) mod n == FRONT; empty: REAR == FRONT",
          p("At the start REAR = FRONT = 0 and the queue is empty. So <b>empty means REAR == FRONT</b>.")
          + p("The capacity is n − 1, so one slot stays unused. The queue is full when moving REAR one step forward "
              "would make it equal to FRONT: <b>(REAR + 1) mod n == FRONT</b>.")
          + p("This is why one slot is wasted: if we filled it, full and empty would both look like REAR == FRONT.")
          + rev(("dsa.html#s10", "Queues"), GOVT), level="i")
      + q("ISRO 2007 · ISRO 2009 · ISRO 2014",
          "The five items: A, B, C, D, and E are pushed in a stack, one after other starting from A. The stack is "
          "popped four items and each element is inserted in a queue. The two elements are deleted from the queue and "
          "pushed back on the stack. Now one item is popped from the stack. The popped item is",
          ["A", "B", "C", "D"], "(d) D",
          ul("Stack after pushes (bottom → top): A B C D E.",
             "Pop four: E, D, C, B. Insert in queue in that order → queue (front → rear): E D C B. Stack: A.",
             "Delete two from queue: E then D. Push them: stack becomes A E D (D on top).",
             "Pop one → <b>D</b>.")
          + p("This question was asked three times by ISRO (2007, 2009, 2014).")
          + rev(("dsa.html#s9", "Stacks"), ("dsa.html#s10", "Queues")), level="b")
      + q("GATE CS 2018",
          "A queue is implemented using a non-circular singly linked list. The queue has a head pointer and a tail "
          "pointer, as shown in the figure (head → node → node → … → tail node → NULL). Let n denote the number of "
          "nodes in the queue. Let 'enqueue' be implemented by inserting a new node at the head, and 'dequeue' be "
          "implemented by deletion of a node from the tail. Which one of the following is the time complexity of the "
          "most time-efficient implementation of 'enqueue' and 'dequeue', respectively, for this data structure?",
          ["Θ(1), Θ(1)", "Θ(1), Θ(n)", "Θ(n), Θ(1)", "Θ(n), Θ(n)"], "(b) Θ(1), Θ(n)",
          p("<b>Enqueue at head</b>: make the new node point to the old head, then move head. Constant work → Θ(1).")
          + p("<b>Dequeue at tail</b>: after removing the tail node, the new tail is the node <i>before</i> it. In a "
              "singly linked list we cannot go backwards, so we must walk from head to find that node → Θ(n).")
          + trap("Having a tail pointer helps to <i>insert</i> at the end in Θ(1), not to <i>delete</i> the last node. "
                 "ISRO 2014 and ISRO 2018 asked the same idea: 'delete the last element' is the operation that depends "
                 "on the length of the list.")
          + rev(("dsa.html#s8", "Linked lists"), ("dsa.html#s10", "Queues")), level="i")
      + q("ISRO 2018",
          "A doubly linked list is declared as:<pre>struct Node {\n   int Value;\n   struct Node *Fwd;\n   struct Node *Bwd;\n};</pre>"
          "Where Fwd and Bwd represent forward and backward link to the adjacent elements of the list. Which of the "
          "following segment of code deletes the node pointed to by X from the doubly linked list, if it is assumed "
          "that X points to neither the first nor the last node of the list?",
          ["X-&gt;Bwd-&gt;Fwd = X-&gt;Fwd; X-&gt;Fwd-&gt;Bwd = X-&gt;Bwd;",
           "X-&gt;Bwd.Fwd = X-&gt;Fwd; X.Fwd-&gt;Bwd = X-&gt;Bwd;",
           "X.Bwd-&gt;Fwd = X.Bwd; x-&gt;Fwd.Bwd = X.Bwd;",
           "X-&gt;Bwd-&gt;Fwd = X-&gt;Bwd; X-&gt;Fwd-&gt;Bwd = X-&gt;Fwd;"],
          "(a) X-&gt;Bwd-&gt;Fwd = X-&gt;Fwd; X-&gt;Fwd-&gt;Bwd = X-&gt;Bwd;",
          p("Call the node before X <b>P</b> (= X-&gt;Bwd) and the node after X <b>N</b> (= X-&gt;Fwd). To remove X, "
            "join P and N directly:")
          + ul("P's forward link should point to N: <b>X-&gt;Bwd-&gt;Fwd = X-&gt;Fwd</b>",
               "N's backward link should point to P: <b>X-&gt;Fwd-&gt;Bwd = X-&gt;Bwd</b>")
          + p("Option (a) does exactly this. (b) and (c) use the dot operator on a pointer, which does not compile. "
              "(d) makes P point to itself and N point to itself.")
          + rev(("dsa.html#s8", "Linked lists")), level="i")
      + key("Circular queue: rear = (rear + 1) mod n; empty when front == rear; full when (rear + 1) mod n == front. "
            "In a singly linked list, anything that needs the node <i>before</i> the last one costs Θ(n).",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 3
    S("p-dsa-trees", "Binary Trees &amp; Binary Search Trees",
      plain("Tree PYQs come in three kinds: (1) build the tree from two traversals, (2) count nodes, leaves or trees "
            "with a formula, (3) BST questions on insertion order, traversal and search paths.",
            "Key facts: in any binary tree, <b>leaves = (nodes with two children) + 1</b>. "
            "The <b>inorder</b> of a BST is always the sorted order. Preorder starts with the root; postorder ends with it.")
      + q("ISRO Dec 2017",
          "The <i>in-order</i> and <i>pre-order</i> traversal of a binary tree are <b>d b e a f c g</b> and "
          "<b>a b d e c f g</b> respectively. The <i>post-order</i> traversal of a binary tree is",
          ["e d b g f c a", "e d b f g c a", "d e b f g c a", "d e f g b c a"], "(c) d e b f g c a",
          p("Preorder starts with the root, so the root is <b>a</b>. In the inorder, everything left of a "
            "(d b e) is the left subtree and everything right (f c g) is the right subtree.")
          + p("Left subtree: preorder b d e → root b; inorder d b e → d is left child, e is right child.")
          + p("Right subtree: preorder c f g → root c; inorder f c g → f left, g right.")
          + p("Postorder = left, right, root: (d e b) (f g c) a = <b>d e b f g c a</b>.")
          + rev(("dsa.html#s12", "Binary trees"), ("dsa.html#s38", "Tree BFS &amp; DFS")), level="i")
      + q("GATE CS 2018",
          "The postorder traversal of a binary tree is 8, 9, 6, 7, 4, 5, 2, 3, 1. The inorder traversal of the same "
          "tree is 8, 6, 9, 4, 7, 2, 5, 1, 3. The height of a tree is the length of the longest path from the root to "
          "any leaf. The height of the binary tree above is ______", None, "4",
          p("Postorder ends with the root → root is <b>1</b>. Inorder: left of 1 is (8 6 9 4 7 2 5), right is (3).")
          + p("Left part: its postorder is 8 9 6 7 4 5 2, last is <b>2</b>. Inorder (8 6 9 4 7) 2 (5): left (8 6 9 4 7), right 5.")
          + p("Next: postorder 8 9 6 7 4 → root <b>4</b>; inorder (8 6 9) 4 (7).")
          + p("Next: postorder 8 9 6 → root <b>6</b>; inorder 8 6 9 → children 8 and 9.")
          + p("Longest path: 1 → 2 → 4 → 6 → 8 has 4 edges. Height = <b>4</b>.")
          + trap("Height here counts <b>edges</b>, not nodes. Counting nodes gives 5.")
          + rev(("dsa.html#s12", "Binary trees")), level="a")
      + q("GATE CS 2015 (Set 2)",
          "A binary tree T has 20 leaves. The number of nodes in T having two children is ______.", None, "19",
          p("In every binary tree: <b>number of leaves = number of nodes with two children + 1</b>.")
          + p("Reason in one line: each node with two children adds one extra branch, and each branch must end in a leaf.")
          + p("So nodes with two children = 20 − 1 = <b>19</b>. Nodes with one child do not change this count.")
          + rev(("dsa.html#s12", "Binary trees"), GOVT), level="b")
      + q("NIELIT Scientist-B Dec 2021",
          "In a binary tree, the number of internal nodes of degree 1 is 5, and the number of nodes of degree 2 is 10. "
          "The number of leaf nodes in binary tree is:",
          ["10", "11", "12", "15"], "(b) 11",
          p("Same rule as above: leaves = (nodes of degree 2) + 1 = 10 + 1 = <b>11</b>.")
          + p("The 5 nodes of degree 1 are a distraction. They only make paths longer; they never add a leaf.")
          + rev(("dsa.html#s12", "Binary trees")), level="b")
      + q("UGC NET CS Oct 2020",
          "A complete n-ary tree is a tree in which each node has n children or no children. Let I be the number of "
          "internal nodes and L be the number of leaves in a complete n-ary tree. If L = 41, and I = 10, what is the "
          "value of n?",
          ["3", "4", "5", "6"], "(c) 5",
          p("Count edges two ways. Each internal node has n children, so edges = nI. A tree with (I + L) nodes has "
            "(I + L − 1) edges.")
          + p("nI = I + L − 1 → <b>L = (n − 1)I + 1</b>.")
          + p("41 = (n − 1) × 10 + 1 → n − 1 = 4 → n = <b>5</b>.")
          + note("UGC NET July 2018 asked the same formula: a 5-ary tree with 8 internal nodes has (5 − 1) × 8 + 1 = 33 leaves.")
          + rev(("dsa.html#s12", "Binary trees")), level="i")
      + q("ISRO 2011",
          "How many distinct binary search trees can be created out of 4 distinct keys?",
          ["5", "14", "24", "35"], "(b) 14",
          p("The number of BSTs (or of differently shaped binary trees) with n keys is the <b>Catalan number</b> "
            "C(n) = (2n)! / ((n + 1)! n!).")
          + p("C(4) = 8! / (5! × 4!) = 40320 / (120 × 24) = <b>14</b>.")
          + p("Values to remember: C(1)=1, C(2)=2, C(3)=5, C(4)=14, C(5)=42, C(6)=132.")
          + trap("24 = 4! counts insertion orders, not distinct trees — different orders can build the same BST.")
          + rev(("dsa.html#s13", "Binary search trees"), ("dsa.html#s41", "Catalan numbers")), level="b")
      + q("GATE CS 2017 (Set 2)",
          "The pre-order traversal of a binary search tree is given by 12, 8, 6, 2, 7, 9, 10, 16, 15, 19, 17, 20. "
          "Then the post-order traversal of this tree is",
          ["2, 6, 7, 8, 9, 10, 12, 15, 16, 17, 19, 20",
           "2, 7, 6, 10, 9, 8, 15, 17, 20, 19, 16, 12",
           "7, 2, 6, 8, 9, 10, 20, 17, 19, 15, 16, 12",
           "7, 6, 2, 10, 9, 8, 15, 16, 17, 20, 19, 12"],
          "(b) 2, 7, 6, 10, 9, 8, 15, 17, 20, 19, 16, 12",
          p("Root = 12 (first in preorder). Smaller values (8 6 2 7 9 10) form the left subtree; larger (16 15 19 17 20) the right.")
          + p("Left: root 8; left of 8 is (6 2 7) → 6 with children 2 and 7; right of 8 is (9 10) → 9 with right child 10.")
          + p("Right: root 16; left 15; right (19 17 20) → 19 with children 17 and 20.")
          + p("Postorder = left, right, root: (2 7 6)(10 9) 8 | 15 (17 20 19) 16 | 12 → <b>option (b)</b>.")
          + trap("Option (a) is the inorder (sorted) sequence, not the postorder.")
          + rev(("dsa.html#s13", "Binary search trees")), level="i")
      + q("ISRO Dec 2017",
          "A binary search tree is used to locate the number 43. Which one of the following probe sequence is not possible?",
          ["61, 52, 14, 17, 40, 43", "10, 65, 31, 48, 37, 43", "81, 61, 52, 14, 41, 43", "17, 77, 27, 66, 18, 43"],
          "(d) 17, 77, 27, 66, 18, 43",
          p("Keep a range (low, high) that 43 must stay inside. After each probe, the range gets smaller.")
          + p("(d): 17 → 43 is bigger, range (17, ∞). 77 → smaller, (17, 77). 27 → bigger, (27, 77). 66 → smaller, "
              "(27, 66). Next probe 18 is <b>outside</b> (27, 66). A BST search can never reach 18 here. Not possible.")
          + p("In (a), (b) and (c) every probe stays inside the current range, so they are possible.")
          + rev(("dsa.html#s13", "Binary search trees")), level="i")
      + key("Leaves = (two-child nodes) + 1; for n-ary trees L = (n − 1)I + 1. Rebuild a tree by taking the root "
            "from preorder (first) or postorder (last) and splitting the inorder. Number of BSTs with n keys = Catalan(n).",
            "What these PYQs test")),

    # ------------------------------------------------------------------ 4
    S("p-dsa-heap", "Heaps, AVL Trees &amp; B-Trees",
      plain("Heap questions ask for the array after an insert, a delete or a build-heap. AVL questions ask for "
            "heights and rotations. B-tree questions ask for the number of keys allowed in a node.",
            "Heap insert: put the new value at the <b>end</b> and move it <b>up</b>. Heap delete: move the <b>last</b> "
            "value to the root and move it <b>down</b>, swapping with the larger child (max-heap).")
      + q("GATE CS 2015 (Set 1)",
          "Consider a max heap, represented by the array: 40, 30, 20, 10, 15, 16, 17, 8, 4. Now consider that a value "
          "35 is inserted into this heap. After insertion, the new heap is",
          ["40, 30, 20, 10, 15, 16, 17, 8, 4, 35", "40, 35, 20, 10, 30, 16, 17, 8, 4, 15",
           "40, 30, 20, 10, 35, 16, 17, 8, 4, 15", "40, 35, 20, 10, 15, 16, 17, 8, 4, 30"],
          "(b) 40, 35, 20, 10, 30, 16, 17, 8, 4, 15",
          p("Put 35 at index 10 (1-based). Its parent is index 10/2 = 5, which holds 15. 35 &gt; 15 → swap.")
          + p("Now 35 is at index 5. Parent is index 2 (30). 35 &gt; 30 → swap. Now 35 is at index 2; parent is index 1 (40). "
              "35 &lt; 40 → stop.")
          + p("Result: 40, 35, 20, 10, 30, 16, 17, 8, 4, 15.")
          + rev(("dsa.html#s11", "Heaps"), GOVT), level="b")
      + q("ISRO 2018",
          "Given a binary-max heap. The elements are stored in an arrays as 25, 14, 16, 13, 10, 8, 12. What is the "
          "content of the array after two delete operations?",
          ["14, 13, 8, 12, 10", "14, 12, 13, 10, 8", "14, 13, 12, 8, 10", "14, 13, 12, 10, 8"],
          "(c) 14, 13, 12, 8, 10",
          p("<b>Delete 1</b> (removes 25): move the last value 12 to the root → 12, 14, 16, 13, 10, 8. "
            "12 is smaller than its larger child 16 → swap → <b>16, 14, 12, 13, 10, 8</b>.")
          + p("<b>Delete 2</b> (removes 16): move the last value 8 to the root → 8, 14, 12, 13, 10. "
              "Larger child is 14 → swap → 14, 8, 12, 13, 10. Now 8 has children 13 and 10; larger is 13 → swap → "
              "<b>14, 13, 12, 8, 10</b>.")
          + trap("Always swap with the <b>larger</b> child in a max-heap. Swapping with the smaller child breaks the heap.")
          + rev(("dsa.html#s11", "Heaps")), level="i")
      + q("UGC NET CS July 2018",
          "Consider the array A = &lt;4, 1, 3, 2, 16, 9, 10, 14, 8, 7&gt;. After building heap from the array A, the "
          "depth of the heap and the right child of max-heap are ______ and _____ respectively (Root is at level 0).",
          ["3, 14", "3, 10", "4, 14", "4, 10"], "(b) 3, 10",
          p("<b>Build-heap</b> (bottom-up): call heapify on positions n/2 down to 1. Here n = 10, so positions 5, 4, 3, 2, 1.")
          + ul("pos 5 (16): child 7 is smaller — no change.",
               "pos 4 (2): children 14, 8 → swap with 14.",
               "pos 3 (3): children 9, 10 → swap with 10.",
               "pos 2 (1): children 14, 16 → swap with 16, then 1 goes down past 7.",
               "pos 1 (4): swap with 16, then with 14, then with 8.")
          + p("Final heap: 16, 14, 10, 8, 7, 9, 3, 2, 4, 1. The root's right child (index 3) is <b>10</b>.")
          + p("Depth: 10 nodes fill levels 0, 1, 2 (7 nodes) and part of level 3 → depth <b>3</b>.")
          + p("Quick shortcut for depth: ⌊log₂ 10⌋ = 3, whatever the values are.")
          + rev(("dsa.html#s11", "Heaps")), level="i")
      + q("GATE CS 2009 · ISRO Dec 2017",
          "What is the maximum height of any AVL-tree with 7 nodes? Assume that the height of a tree with a single node is 0.",
          ["2", "3", "4", "5"], "(b) 3",
          p("The tallest AVL tree uses the <b>fewest</b> nodes for its height. Let N(h) be the minimum nodes for height h:")
          + p("N(0) = 1, N(1) = 2, and N(h) = N(h − 1) + N(h − 2) + 1 (root + one subtree of height h − 1 + one of height h − 2).")
          + p("N(2) = 2 + 1 + 1 = 4, N(3) = 4 + 2 + 1 = 7, N(4) = 7 + 4 + 1 = 12.")
          + p("7 nodes are enough for height 3 but not for height 4 (needs 12). Maximum height = <b>3</b>.")
          + rev(("dsa.html#s14", "Balanced trees (AVL)")), level="i")
      + q("ISRO 2013",
          "The number of rotations required to insert a sequence of elements 9, 6, 5, 8, 7, 10 into an empty AVL tree is?",
          ["0", "1", "2", "3"], "(d) 3",
          ul("Insert 9, 6, 5: the tree leans left-left at 9 → <b>rotation 1</b> (right rotate). Tree: 6 (5, 9).",
             "Insert 8 (left of 9), then 7 (left of 8): node 9 is left-left heavy → <b>rotation 2</b>. Tree: 6 (5, 8 (7, 9)).",
             "Insert 10 (right of 9): node 6 now has left height 1 and right height 3 → right-right case → "
             "<b>rotation 3</b> (left rotate at 6). Tree: 8 (6 (5, 7), 9 (–, 10)).")
          + p("Total = <b>3</b> single rotations.")
          + trap("After each insert, check the balance from the new node <b>up to the root</b>. The third rotation "
                 "happens at the root, not near the new node.")
          + rev(("dsa.html#s14", "Balanced trees (AVL)")), level="i")
      + q("UGC NET CS Dec 2013 (Paper II)",
          "For any B-tree of minimum degree t ≥ 2, every node other than the root must have at least ____ keys and "
          "every node can have at most ____ keys.",
          ["t−1, 2t+1", "t+1, 2t+1", "t−1, 2t−1", "t+1, 2t−1"], "(c) t−1, 2t−1",
          p("In the CLRS definition with minimum degree t: every non-root node has at least <b>t</b> children, so at "
            "least <b>t − 1</b> keys.")
          + p("Every node has at most <b>2t</b> children, so at most <b>2t − 1</b> keys. (Keys are always one less than children.)")
          + rev(("dsa.html#s14", "Balanced trees &amp; B-trees")), level="b")
      + key("Heap insert = add at end + bubble up; delete = last to root + sift down with the larger child; build-heap "
            "is O(n) and works from n/2 down. AVL: minimum nodes N(h) = N(h−1) + N(h−2) + 1. B-tree of minimum degree t: "
            "t − 1 to 2t − 1 keys.", "What these PYQs test")),

    # ------------------------------------------------------------------ 5
    S("p-dsa-hash", "Hashing — Linear Probing, Chaining, Double Hashing",
      plain("Almost every hashing PYQ gives keys and h(k) = k mod m and asks where a key lands or what the table looks "
            "like. Write the table out slot by slot; it takes one minute.",
            "Linear probing: if slot h(k) is full, try h(k)+1, h(k)+2, … wrapping round. Chaining: all keys with the same "
            "h(k) go into one linked list at that slot.")
      + q("ISRO 2014",
          "Consider a 13 element hash table for which f(key) = key mod 13 is used with integer keys. Assuming linear "
          "probing is used for collision resolution, at which location would the key 103 be inserted, if the keys "
          "661, 182, 24 and 103 are inserted in that order?",
          ["0", "1", "11", "12"], "(b) 1",
          ul("661 mod 13 = 11 → slot 11.",
             "182 mod 13 = 0 → slot 0.",
             "24 mod 13 = 11 → full, try 12 → slot 12.",
             "103 mod 13 = 12 → full; next is (12 + 1) mod 13 = 0 → full; next is 1 → <b>slot 1</b>.")
          + trap("Probing wraps around from the last slot (12) to slot 0.")
          + rev(("dsa.html#s7", "Hashing"), GOVT), level="b")
      + q("UGC NET CS July 2018",
          "A hash function h defined h(key) = key mod 7, with linear probing, is used to insert the keys 44, 45, 79, 55, "
          "91, 18, 63 into a table indexed from 0 to 6. What will be the location of key 18?",
          ["3", "4", "5", "6"], "(c) 5",
          ul("44 → 2.", "45 → 3.", "79 → 2 (full), 3 (full) → 4.", "55 → 6.", "91 → 0.",
             "18 → 18 mod 7 = 4 (full, 79 is there) → <b>5</b>.")
          + p("(63 then goes to 0 → full → 1.) Final table: 91, 63, 44, 45, 79, 18, 55.")
          + rev(("dsa.html#s7", "Hashing")), level="b")
      + q("GATE CS 2009",
          "The keys 12, 18, 13, 2, 3, 23, 5 and 15 are inserted into an initially empty hash table of length 10 using "
          "open addressing with hash function h(k) = k mod 10 and linear probing. What is the resultant hash table?",
          ["slot 2: 2, slot 3: 23, slot 5: 15, slot 8: 18 (others empty)",
           "slot 2: 12, slot 3: 13, slot 5: 5, slot 8: 18 (others empty)",
           "slot 2: 12, slot 3: 13, slot 4: 2, slot 5: 3, slot 6: 23, slot 7: 5, slot 8: 18, slot 9: 15",
           "slot 2: 2, 12; slot 3: 13, 3, 23; slot 5: 5, 15; slot 8: 18"],
          "(c)",
          table(["Key", "k mod 10", "Probes", "Final slot"],
                ["12", "2", "—", "2"], ["18", "8", "—", "8"], ["13", "3", "—", "3"],
                ["2", "2", "2, 3 full", "4"], ["3", "3", "3, 4 full", "5"],
                ["23", "3", "3, 4, 5 full", "6"], ["5", "5", "5, 6 full", "7"],
                ["15", "5", "5, 6, 7, 8 full", "9"])
          + p("This matches option (c). Option (d) is what <b>chaining</b> would give, not linear probing; "
              "(a) and (b) drop keys.")
          + rev(("dsa.html#s7", "Hashing")), level="i")
      + q("ISRO 2018",
          "A hash table with 10 buckets with one slot per bucket is depicted here. The symbols, S1 to S7 are initially "
          "entered using a hashing function with linear probing. The maximum number of comparisons needed in searching "
          "an item that is not present is<br>Table: 0: S7, 1: S1, 2: empty, 3: S4, 4: S2, 5: empty, 6: S5, 7: empty, "
          "8: S6, 9: S3",
          ["4", "5", "6", "3"], "(b) 5",
          p("An unsuccessful search starts at the item's home slot and stops at the first <b>empty</b> slot.")
          + p("The longest run of filled slots (with wrap-around) is 8, 9, 0, 1 → S6, S3, S7, S1. If the item hashes "
              "to slot 8, we compare with these 4 symbols and then look at the empty slot 2.")
          + p("4 comparisons with symbols + 1 check of the empty slot = <b>5</b>. This is the key's count.")
          + note("The same question (same table) appeared in NIELIT Scientist-C (March 2016).")
          + trap("Do not forget the wrap from slot 9 to slot 0 — that is what makes the run long.")
          + rev(("dsa.html#s7", "Hashing")), level="i")
      + q("GATE CS 2014 (Set 1)",
          "Consider a hash table with 9 slots. The hash function is h(k) = k mod 9. The collisions are resolved by "
          "chaining. The following 9 keys are inserted in the order: 5, 28, 19, 15, 20, 33, 12, 17, 10. The maximum, "
          "minimum, and average chain lengths in the hash table, respectively, are",
          ["3, 0, and 1", "3, 3, and 3", "4, 0, and 1", "3, 0, and 2"], "(a) 3, 0, and 1",
          table(["Slot", "Keys", "Length"],
                ["0", "—", "0"], ["1", "28, 19, 10", "3"], ["2", "20", "1"], ["3", "12", "1"], ["4", "—", "0"],
                ["5", "5", "1"], ["6", "15, 33", "2"], ["7", "—", "0"], ["8", "17", "1"])
          + p("Maximum = 3, minimum = 0, average = 9 keys / 9 slots = <b>1</b>.")
          + rev(("dsa.html#s7", "Hashing")), level="i")
      + q("NIELIT Scientist-A Dec 2021",
          "Which open addressing technique is free from Clustering problems?",
          ["Linear probing", "Quadratic probing", "Double hashing", "Rehashing"], "(c) Double hashing",
          ul("<b>Linear probing</b> (h + i) causes <b>primary clustering</b>: long runs of filled slots.",
             "<b>Quadratic probing</b> (h + i²) removes primary clustering but keys with the same home slot follow the "
             "same path — <b>secondary clustering</b>.",
             "<b>Double hashing</b> (h₁(k) + i·h₂(k)) gives each key its own step size, so it avoids both kinds.")
          + note("UGC NET Dec 2015 asked the formula: double hashing is h(k, i) = (h₁(k) + i·h₂(k)) mod m.")
          + rev(("dsa.html#s7", "Hashing")), level="b")
      + key("Draw the table slot by slot and remember to wrap around. Unsuccessful search in linear probing ends at the "
            "first empty slot. Load factor = keys / slots. Clustering: linear → primary, quadratic → secondary, "
            "double hashing → neither.", "What these PYQs test")),

    # ------------------------------------------------------------------ 6
    S("p-dsa-graph", "Graphs — BFS/DFS, Topological Sort, MST, Shortest Paths",
      plain("Graph PYQs ask you to run an algorithm by hand on a small graph: BFS tree edges, the number of "
            "topological orders, the MST weight, or when Dijkstra fails.",
            "BFS uses a <b>queue</b>, DFS uses a <b>stack</b> (or recursion). Kruskal picks the cheapest edge that does "
            "not make a cycle; Prim grows one tree from a start vertex. Dijkstra needs <b>non-negative</b> weights.")
      + q("ISRO 2020",
          "G is an undirected graph with vertex set {v1, v2, v3, v4, v5, v6, v7} and edge set {v1v2, v1v3, v1v4, v2v4, "
          "v2v5, v3v4, v4v5, v4v6, v5v6, v6v7}. A breadth first search of the graph is performed with v1 as the root "
          "node. Which of the following is a tree edge?",
          ["v2v4", "v1v4", "v4v5", "v3v4"], "(b) v1v4",
          p("BFS from v1 first visits <b>all</b> neighbours of v1: v2, v3, v4. So v1v2, v1v3 and v1v4 are tree edges "
            "in every BFS from v1.")
          + p("v2v4 and v3v4 join two vertices that are both already discovered at level 1 → not tree edges. v5 is "
              "found from v2 (it comes off the queue before v4), so v4v5 is not a tree edge either.")
          + p("Answer: <b>v1v4</b>.")
          + rev(("dsa.html#s16", "Graphs &amp; traversal"), GOVT), level="i")
      + q("GATE CS 2016 (Set 1)",
          "Consider the following directed graph: [figure: edges a → b, b → c, c → f, a → d, d → e, e → f]. "
          "The number of different topological orderings of the vertices of the graph is ______.", None, "6",
          p("a has no incoming edge, so it must come <b>first</b>. f depends on everything, so it must come <b>last</b>.")
          + p("In between we have two chains: b before c, and d before e. We only choose how to mix them. "
              "Pick which 2 of the 4 middle positions hold b and c: C(4, 2) = <b>6</b>.")
          + p("The six: abcdef, abdcef, abdecf, adbcef, adbecf, adebcf.")
          + rev(("dsa.html#s43", "Topological sort"), ("dsa.html#s27", "Topo sort, MST")), level="i")
      + q("ISRO 2023",
          "Find the minimum spanning distance and the corresponding number of edges for the following graph "
          "[figure: edges A–B 1, A–C 7, B–C 5, B–D 4, B–E 3, C–E 6, D–E 2]",
          ["10, 3", "11, 4", "15, 4", "28, 7"], "(b) 11, 4",
          p("<b>Kruskal</b>: sort edges by weight and take each one that does not form a cycle.")
          + ul("A–B (1) ✓", "D–E (2) ✓", "B–E (3) ✓ — joins {A, B} with {D, E}", "B–D (4) ✗ — B and D are already connected",
               "B–C (5) ✓ — brings in C. All 5 vertices are now joined.")
          + p("Weight = 1 + 2 + 3 + 5 = <b>11</b>, with 5 − 1 = <b>4</b> edges.")
          + p("<b>Prim</b> from A gives the same tree: A–B (1), B–E (3), E–D (2), B–C (5).")
          + trap("A spanning tree of V vertices always has V − 1 edges. That rules out (a) and (d) at once.")
          + rev(("dsa.html#s27", "MST — Kruskal &amp; Prim"), GOVT), level="i")
      + q("GATE CS 2015 (Set 3)",
          "Let G be a connected undirected graph of 100 vertices and 300 edges. The weight of a minimum spanning tree "
          "of G is 500. When the weight of each edge of G is increased by five, the weight of a minimum spanning tree "
          "becomes ______.", None, "995",
          p("Every spanning tree of 100 vertices has exactly <b>99 edges</b>. Adding 5 to every edge adds 99 × 5 = 495 "
            "to <b>every</b> spanning tree, so the cheapest tree stays the cheapest.")
          + p("New MST weight = 500 + 495 = <b>995</b>.")
          + trap("This is not true for <b>shortest paths</b>: paths have different numbers of edges, so adding a "
                 "constant can change which path is shortest (GATE 2016 asked exactly this).")
          + rev(("dsa.html#s27", "MST")), level="b")
      + q("NIELIT Scientist-B Dec 2021",
          "Dijkstra's Algorithm cannot be applied on _____________ .",
          ["Directed and weighted graphs", "Graphs having negative weight function", "Unweighted graph",
           "Undirected and unweighted graphs"], "(b) Graphs having negative weight function",
          p("Dijkstra is <b>greedy</b>: once a vertex is taken out of the priority queue, its distance is treated as final. "
            "A negative edge found later could make that distance smaller, and Dijkstra would never fix it.")
          + p("For negative edges (and no negative cycle) use <b>Bellman–Ford</b>, O(VE).")
          + rev(("dsa.html#s26", "Shortest paths"), GOVT), level="b")
      + key("BFS: all neighbours of the root are tree edges. Topological order count: fix forced first/last vertices, "
            "then count interleavings. MST has V − 1 edges; adding a constant to all edges keeps the same MST. "
            "Dijkstra fails with negative edges.", "What these PYQs test")),

    # ------------------------------------------------------------------ 7
    S("p-dsa-sort", "Sorting &amp; Searching — Passes, Swaps, Comparisons, Stability",
      plain("Sorting PYQs ask for the array after a given pass, the number of swaps or comparisons, the best/worst "
            "case, or which sort is stable. Searching PYQs ask for comparisons in binary search.",
            "Useful facts: bubble-sort swaps = number of <b>inversions</b>; merging lists of size m and n needs at most "
            "<b>m + n − 1</b> comparisons; quicksort is worst (Θ(n²)) on already sorted input with a first-element pivot.")
      + q("ISRO 2017",
          "The number of swappings needed to sort the numbers 8, 22, 7, 9, 31, 5, 13 in ascending order using bubble sort is",
          ["11", "12", "13", "10"], "(d) 10",
          p("Each bubble-sort swap fixes exactly one <b>inversion</b> (a pair that is in the wrong order). So swaps = inversions.")
          + ul("8: bigger than 7, 5 → 2", "22: bigger than 7, 9, 5, 13 → 4", "7: bigger than 5 → 1", "9: bigger than 5 → 1",
               "31: bigger than 5, 13 → 2", "5 and 13: none after them are smaller → 0")
          + p("Total = 2 + 4 + 1 + 1 + 2 = <b>10</b>.")
          + rev(("dsa.html#s19", "Sorting"), GOVT), level="i")
      + q("ISRO 2020",
          "If an array A contains the items 10, 4, 7, 23, 67, 12 and 5 in that order, what will be the resultant array "
          "A after third pass of insertion sort?",
          ["67, 12, 10, 5, 4, 7, 23", "4, 7, 10, 23, 67, 12, 5", "4, 5, 7, 67, 10, 12, 23", "10, 7, 4, 67, 23, 12, 5"],
          "(b) 4, 7, 10, 23, 67, 12, 5",
          p("Pass k inserts element k + 1 into the sorted part on its left.")
          + ul("Pass 1 (insert 4): 4, 10, 7, 23, 67, 12, 5",
               "Pass 2 (insert 7): 4, 7, 10, 23, 67, 12, 5",
               "Pass 3 (insert 23): already in place → <b>4, 7, 10, 23, 67, 12, 5</b>")
          + rev(("dsa.html#s19", "Sorting")), level="b")
      + q("GATE CS 1999 · ISRO 2015",
          "If one uses straight two-way merge sort algorithm to sort the following elements in ascending order:"
          "<br>20, 47, 15, 8, 9, 4, 40, 30, 12, 17<br>then the order of these elements after second pass of the algorithm is:",
          ["8, 9, 15, 20, 47, 4, 12, 17, 30, 40", "8, 15, 20, 47, 4, 9, 30, 40, 12, 17",
           "15, 20, 47, 4, 8, 9, 12, 30, 40, 17", "4, 8, 9, 15, 20, 47, 12, 17, 30, 40"],
          "(b) 8, 15, 20, 47, 4, 9, 30, 40, 12, 17",
          p("Straight (bottom-up) merge sort: pass 1 merges runs of size 1 into runs of 2; pass 2 merges runs of 2 into runs of 4.")
          + p("Pass 1: [20 47] [8 15] [4 9] [30 40] [12 17]")
          + p("Pass 2: [8 15 20 47] [4 9 30 40] [12 17] → <b>option (b)</b>.")
          + rev(("dsa.html#s19", "Sorting — merge sort")), level="i")
      + q("GATE CS 2014 (Set 1)",
          "Let P be quicksort program to sort numbers in ascending order using the first element as the pivot. Let t1 and "
          "t2 be the number of comparisons made by P for the inputs [1 2 3 4 5] and [4 1 5 3 2] respectively. Which one "
          "of the following holds?",
          ["t1 = 5", "t1 &lt; t2", "t1 &gt; t2", "t1 = t2"], "(c) t1 &gt; t2",
          p("Partitioning k elements around a pivot takes k − 1 comparisons.")
          + p("<b>[1 2 3 4 5]</b>: the pivot is always the smallest, so each call removes only the pivot: "
              "4 + 3 + 2 + 1 = <b>10</b> comparisons (worst case).")
          + p("<b>[4 1 5 3 2]</b>: pivot 4 → 4 comparisons, parts {1, 3, 2} and {5}. Pivot 1 on {1, 3, 2} → 2 comparisons, "
              "part {3, 2}. Pivot 3 on {3, 2} → 1 comparison. Total = 4 + 2 + 1 = <b>7</b>.")
          + p("10 &gt; 7, so t1 &gt; t2.")
          + trap("Sorted input is the <b>worst</b> case for a first-element pivot, not the best.")
          + rev(("dsa.html#s19", "Sorting — quicksort"), ("dsa.html#s23", "Divide &amp; conquer")), level="i")
      + q("NIELIT Scientist-A Dec 2021",
          "Which of the following is not a stable sorting algorithm?",
          ["Insertion sort", "Selection sort", "Bubble sort", "Merge sort"], "(b) Selection sort",
          p("A sort is <b>stable</b> if equal keys keep their original order.")
          + p("Selection sort swaps the minimum with the first unsorted element, which can jump over an equal key. "
              "Example: [4a, 4b, 1] → swap 4a with 1 → [1, 4b, 4a]. The two 4s changed order.")
          + p("Insertion, bubble and merge sort are stable. Quick sort and heap sort are also <b>not</b> stable.")
          + rev(("dsa.html#s19", "Sorting — stability"), GOVT), level="b")
      + q("ISRO 2014",
          "Suppose there are 11 items in sorted order in an array. How many searches are required on the average, if "
          "binary search is employed and all searches are successful in finding the item?",
          ["3.00", "3.46", "2.81", "3.33"], "(a) 3.00",
          p("Draw the binary search decision tree for 11 items. Level 1 has 1 item (1 comparison), level 2 has 2 items "
            "(2 comparisons each), level 3 has 4 items (3 each), and the remaining 4 items are on level 4 (4 each).")
          + p("Total comparisons = 1×1 + 2×2 + 4×3 + 4×4 = 1 + 4 + 12 + 16 = 33.")
          + p("Average = 33 / 11 = <b>3.00</b>.")
          + rev(("dsa.html#s20", "Binary search")), level="i")
      + q("NIELIT Scientist-B Nov 2020",
          "The program written for binary search, calculates the midpoint of the span as mid := (Low + High)/2. The "
          "program works well if the number of elements in the list is small (about 32,000) but it behaves abnormally "
          "when the number of elements is large. This can be avoided by performing the calculation as:",
          ["mid := (High − Low)/2 + Low", "mid := (High − Low + 1)/2", "mid := (High − Low)/2", "mid := (High + Low)/2"],
          "(a) mid := (High − Low)/2 + Low",
          p("32,000 is close to 32,767, the largest 16-bit signed integer. When Low and High are both large, "
            "<b>Low + High overflows</b> and becomes negative.")
          + p("(High − Low)/2 + Low gives the same middle value, but never adds two large numbers, so it cannot overflow.")
          + p("(b) and (c) forget to add Low, so they give a position measured from the start of the span, not the real index.")
          + rev(("dsa.html#s20", "Binary search")), level="b")
      + q("UGC NET CS June 2019",
          "Which of the following is best running time to sort n integers in the range 0 to n² − 1?",
          ["O(lg n)", "O(n)", "O(n lg n)", "O(n²)"], "(b) O(n)",
          p("Write each number in <b>base n</b>. Any value below n² needs only <b>2 digits</b> in base n.")
          + p("Radix sort with counting sort on each digit: 2 passes × O(n + n) = <b>O(n)</b>.")
          + trap("O(n lg n) is the limit only for <b>comparison</b> sorts. Counting/radix sort beat it when the range is small.")
          + rev(("dsa.html#s19", "Sorting — counting &amp; radix")), level="i")
      + key("Bubble swaps = inversions. Insertion sort pass k inserts element k + 1. Bottom-up merge sort pass k makes "
            "runs of 2ᵏ. Quicksort comparisons = sum of (size − 1) over all partitions. Binary search average = "
            "total comparisons over all items ÷ n.", "What these PYQs test")),

    # ------------------------------------------------------------------ 8
    S("p-dsa-algo", "Asymptotic Analysis, Recurrences, Greedy &amp; DP",
      plain("These PYQs ask you to order functions by growth, solve a recurrence (usually by the Master theorem or a "
            "change of variable), name the design technique of a known algorithm, or fill a small DP table (LCS).",
            "<b>Master theorem</b> for T(n) = aT(n/b) + f(n): compare f(n) with n<sup>log<sub>b</sub> a</sup>. "
            "If f is smaller → Θ(n<sup>log<sub>b</sub> a</sup>); equal → multiply by log n; bigger → Θ(f(n)).")
      + q("GATE CS 2011",
          "Which of the given options provides the increasing order of asymptotic complexity of functions f1, f2, f3 and f4?"
          "<br>f1(n) = 2<sup>n</sup>; f2(n) = n<sup>3/2</sup>; f3(n) = n log₂ n; f4(n) = n<sup>log₂ n</sup>",
          ["f3, f2, f4, f1", "f3, f2, f1, f4", "f2, f3, f1, f4", "f2, f3, f4, f1"], "(a) f3, f2, f4, f1",
          p("Take log₂ of each function. Comparing logs is easier and keeps the order.")
          + table(["Function", "log₂ of it", "Grows like"],
                  ["f3 = n log n", "log n + log log n", "slowest"],
                  ["f2 = n<sup>1.5</sup>", "1.5 log n", "next"],
                  ["f4 = n<sup>log n</sup>", "(log n)²", "next"],
                  ["f1 = 2<sup>n</sup>", "n", "fastest"])
          + p("So the order is f3 &lt; f2 &lt; f4 &lt; f1.")
          + trap("n<sup>log n</sup> looks like a polynomial but it is not — its exponent grows. Still, it is smaller than 2<sup>n</sup>.")
          + rev(("dsa.html#s2", "Big-O &amp; complexity"), GOVT), level="i")
      + q("UGC NET CS June 2014 (Paper III)",
          "The solution of the recurrence relation of T(n) = 3T(floor(n/4)) + n is",
          ["O(n²)", "O(n lg n)", "O(n)", "O(lg n)"], "(c) O(n)",
          p("Here a = 3, b = 4, f(n) = n. Compare with n<sup>log₄ 3</sup> ≈ n<sup>0.79</sup>.")
          + p("f(n) = n is polynomially <b>bigger</b> than n<sup>0.79</sup> (Master case 3), and the regularity check "
              "3·(n/4) ≤ c·n holds for c = 3/4. So T(n) = Θ(f(n)) = <b>Θ(n)</b>.")
          + rev(("dsa.html#s23", "Divide &amp; conquer — Master theorem"), ("dsa.html#s2", "Big-O")), level="i")
      + q("UGC NET CS Dec 2018",
          "The solution of recurrence relation: T(n) = 2T(√n) + lg(n) is",
          ["O(lg(n))", "O(n lg(n))", "O(lg(n) lg(n))", "O(lg(n) lg(lg(n)))"], "(d) O(lg(n) lg(lg(n)))",
          p("The Master theorem does not apply directly to √n. Change the variable: let <b>m = lg n</b>, so n = 2<sup>m</sup> "
            "and √n = 2<sup>m/2</sup>.")
          + p("Write S(m) = T(2<sup>m</sup>). The recurrence becomes S(m) = 2S(m/2) + m — the merge-sort recurrence.")
          + p("So S(m) = Θ(m lg m). Put m = lg n back: T(n) = <b>Θ(lg n · lg lg n)</b>.")
          + rev(("dsa.html#s2", "Big-O &amp; recurrences")), level="a")
      + q("UGC NET CS Jan 2017 (Paper III)",
          "Dijkstra's algorithm is based on",
          ["Divide and conquer paradigm", "Dynamic programming", "Greedy approach", "Backtracking paradigm"],
          "(c) Greedy approach",
          p("At each step Dijkstra picks the unvisited vertex with the <b>smallest</b> current distance and fixes it for "
            "good. Making the best local choice and never undoing it is the <b>greedy</b> method.")
          + p("Other common pairs: Prim, Kruskal, Huffman, activity selection → greedy. Floyd–Warshall, Bellman–Ford, "
              "LCS, 0/1 knapsack, matrix-chain → dynamic programming. Merge sort, quicksort, binary search → divide and conquer.")
          + rev(("dsa.html#s22", "Greedy"), ("dsa.html#s24", "Dynamic programming")), level="b")
      + q("UGC NET CS Dec 2018",
          "Consider two sequences X and Y:<br>X = &lt;0, 1, 2, 1, 3, 0, 1&gt;<br>Y = &lt;1, 3, 2, 0, 1, 0&gt;<br>"
          "The length of longest common subsequence between X and Y is",
          ["2", "3", "4", "5"], "(c) 4",
          p("A subsequence keeps the order but may skip elements. Look for a long common one:")
          + p("<b>1, 2, 0, 1</b>: in X at positions 2, 3, 6, 7; in Y at positions 1, 3, 4, 5. It works, length 4. "
              "(1, 3, 0, 1 also works.)")
          + p("Length 5 is not possible: Y has 6 elements, and dropping any one of them leaves a sequence that does not "
              "appear in X in order. The DP table L[i][j] = L[i−1][j−1] + 1 if X<sub>i</sub> = Y<sub>j</sub>, else "
              "max(L[i−1][j], L[i][j−1]) also ends at <b>4</b>.")
          + rev(("dsa.html#s25", "DP patterns — LCS"), ("dsa.html#s24", "Dynamic programming")), level="i")
      + q("GATE CS 2014 (Set 2)",
          "Consider two strings A = \"qpqrr\" and B = \"pqprqrp\". Let x be the length of the longest common subsequence "
          "(not necessarily contiguous) between A and B and let y be the number of such longest common subsequences "
          "between A and B. Then x + 10y = ___.", None, "34",
          p("A has only 5 letters. Can all of \"qpqrr\" be found in B in order? q(2) p(3) q(5) r(6) … B has no second r "
            "after that. So x &lt; 5.")
          + p("Length-4 common subsequences (checked one by one): <b>qpqr</b>, <b>pqrr</b>, <b>qprr</b>. So x = 4, y = 3.")
          + p("x + 10y = 4 + 30 = <b>34</b>.")
          + trap("Count <b>distinct strings</b>, not the different ways of picking positions — that is how the official "
                 "answer 34 is reached.")
          + rev(("dsa.html#s25", "DP patterns — LCS")), level="a")
      + key("Order functions by comparing their logs. Master theorem: compare f(n) with n<sup>log_b a</sup>; for √n "
            "recurrences substitute m = lg n. Greedy = fix the best choice now (Dijkstra, Prim, Kruskal, Huffman); "
            "DP = reuse answers of overlapping subproblems (LCS, Floyd–Warshall, knapsack).", "What these PYQs test")),
]
