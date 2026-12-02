# Answer formats that score

General rules for every answer:
- **Start with the definition.** Examiners look for it first.
- **Headings and numbered points**, never long paragraphs.
- **Bold (underline in exam) the keywords** the marking scheme is likely to contain.
- **Diagram for every 5+ mark answer**, placed early, labelled, with a caption ("Fig. 1: …").
- **End with a conclusion** — even one line — so the answer looks finished.
- Length should match marks. Too short loses marks; much too long wastes time on other questions.

---

## 2-mark template

> **Q. Define deadlock.**
>
> **Deadlock** is a situation in which two or more processes are **blocked forever**, each waiting for a resource held by another process in the set.
> Example: P1 holds R1 and waits for R2, while P2 holds R2 and waits for R1.

Pattern: one-sentence definition with keywords → one example or key characteristic.

---

## 5-mark template

> **Q. Explain the necessary conditions for deadlock.**
>
> **Introduction:** A deadlock occurs when a set of processes wait indefinitely for resources held by each other. According to Coffman, four conditions must hold **simultaneously** for a deadlock to occur.
>
> *[Diagram: resource allocation graph with a cycle — P1 → R2 → P2 → R1 → P1]*
> Fig. 1: Resource allocation graph showing a deadlock
>
> 1. **Mutual exclusion** — at least one resource is non-sharable; only one process can use it at a time.
> 2. **Hold and wait** — a process holds at least one resource while waiting for others.
> 3. **No preemption** — a resource can't be forcibly taken from a process; it must be released voluntarily.
> 4. **Circular wait** — a closed chain of processes exists where each waits for a resource held by the next.
>
> **Example:** Two trains approaching each other on a single track — neither can move forward.
>
> **Conclusion:** If any one of the four conditions is prevented, deadlock cannot occur — this is the basis of deadlock prevention.

---

## 10-mark template (skeleton)

```
Q. <question>

1. Introduction / Definition                (3–4 lines, keywords bold)
2. Main diagram                             (labelled, captioned)
3. Types / Classification                   (if the topic has types — list, then explain each)
4. Detailed explanation                     (sub-headings, numbered points, 2–3 lines each)
5. Working / Algorithm / Steps              (if it's a process)
6. Example / Code / Numerical               (worked, with output)
7. Advantages                               (4–5 points)
8. Disadvantages / Limitations              (3–4 points)
9. Applications                             (3–5 real uses)
10. Comparison table                        (if there's a natural "vs")
11. Conclusion                              (2–3 lines)
```

Not every heading applies to every question — use the ones that fit, but a 10-mark answer should have **at least 6 headings and 1–2 diagrams**.

---

## "Difference between" template

> **Q. Differentiate between process and thread.** *(5 marks)*
>
> A **process** is a program in execution with its own address space, while a **thread** is the smallest unit of execution within a process that shares the process's resources.
>
> | Basis | Process | Thread |
> |---|---|---|
> | Definition | Program in execution | Lightweight unit within a process |
> | Memory | Separate address space | Shares address space of its process |
> | Creation time | More | Less |
> | Context switch | Slower | Faster |
> | Communication | Needs IPC | Shared memory, easier |
> | Failure | Doesn't affect other processes | Can affect all threads of the process |
>
> **Conclusion:** Threads make programs faster and more responsive; processes give better isolation.

Rules: first column "Basis", 6–8 rows (5 marks) or 8–10 rows (10 marks), each row parallel and short.

---

## Program answer template

```
Aim: Write a Java program to …
Algorithm:
  Step 1: Start
  Step 2: …
  Step n: Stop
Program:
  <clean, commented code — standard library only, typical textbook style>
Output:
  <sample run>
Explanation: 3–4 lines (what each key part does)
Time complexity: O(…)   (for DS/DAA subjects)
```

Exam-friendly code: meaningful variable names, comments on key lines, no fancy language features beyond the syllabus (e.g. avoid streams/lambdas in a basic Java paper unless the topic is about them).

---

## Numerical / derivation template

```
Given:     list every value with units
To find:   what's asked
Formula:   write it first (examiners give marks for the formula alone)
Solution:  substitute step by step, one operation per line
Answer:    boxed, with units
```

---

## Presentation tips (tell students when relevant)

- Leave a margin; write question numbers clearly; start each 10-mark answer on a new page.
- Draw diagrams in pencil, label in pen; put the caption below.
- Use the first 5 minutes to choose questions; split time by marks (≈ 1.5 min per mark in a 3-hour, 100-mark paper; adjust to your paper).
- Attempt the questions you know best first, but attempt everything — partial answers get partial marks.
