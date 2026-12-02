# Diagrams students can actually draw

Students copy diagrams by hand in a few minutes. Give every diagram in two forms:

1. **ASCII sketch** — boxes, arrows, labels; monospace; ≤ 60 characters wide.
2. **"How to draw it"** — 3–6 steps: what to draw first, where arrows go, what labels to write, the caption.

Use Mermaid only when the student wants a PPT/digital version.

## Example

```
        +-------------+
        |   Process   |
        +------+------+
               |  system call
               v
+--------------------------------+
|          Kernel                |
|  +---------+   +------------+  |
|  | Process |   |  Memory    |  |
|  |  Mgmt   |   |  Mgmt      |  |
|  +---------+   +------------+  |
+---------------+----------------+
                |
                v
        +---------------+
        |   Hardware    |
        +---------------+
  Fig. 1: Layered structure of an operating system
```

How to draw it:
1. Draw three stacked rectangles: Process (top), Kernel (middle, larger), Hardware (bottom).
2. Inside Kernel, draw two small boxes: Process Management, Memory Management.
3. Draw a downward arrow from Process to Kernel labelled "system call", and from Kernel to Hardware.
4. Write the caption below: "Fig. 1: Layered structure of an operating system".

## Standard diagrams examiners expect (CSE/IT)

| Subject | Diagrams that come up again and again |
|---|---|
| Operating Systems | Process state diagram (5-state), PCB, layered OS, paging (logical → page table → physical), RAG with cycle, Gantt charts for CPU scheduling |
| DBMS | ER diagram (entities, attributes, relationships, cardinality), 3-schema architecture, DBMS structure, B+ tree, transaction state diagram |
| Computer Networks | OSI vs TCP/IP layers, TCP 3-way handshake, network topologies, IPv4 header, sliding window |
| Data Structures | Linked list operations, stack/queue, BST insertion, AVL rotations, graph BFS/DFS traversal, heap |
| COA | Von Neumann architecture, instruction cycle, register transfer/bus system, memory hierarchy, pipeline stages, cache mapping |
| Software Engineering | Waterfall, spiral, V-model, incremental, agile/scrum cycle, use-case diagram, DFD level 0/1, class diagram |
| Java / OOP | Inheritance types, JVM architecture, thread life cycle, exception hierarchy, applet life cycle |
| DAA | Recursion tree, divide and conquer steps, DP table, graph with shortest path, N-queens state-space tree |
| Compiler Design | Phases of a compiler, parse tree, DFA/NFA, symbol table |
| TOC | DFA/NFA transition diagrams, PDA, Turing machine tape |
| ML / AI | Neural network layers, decision tree, agent architecture, train/test pipeline |
| Electronics (ECE/EEE) | Block diagrams, circuit diagrams with labelled components, timing diagrams, characteristic curves |

## Rules

- Label everything; examiners mark labels.
- Arrows show direction of flow — always.
- One diagram, one caption, numbered in order (Fig. 1, Fig. 2).
- Keep it simple enough to draw in 3–4 minutes.
