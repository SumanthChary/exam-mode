---
name: exam-mode
description: Turns any syllabus topic into answers written the way Indian university examiners mark them — 2-mark, 5-mark and 10-mark formats with headings, drawable diagrams, difference tables and conclusions — plus viva questions, one-page revision sheets, mnemonics, study plans, and important-question ranking from previous year papers (PYQs). Use for B.Tech/B.E./BCA/MCA/B.Sc/diploma exam prep (JNTU, Anna University, VTU, AKTU, SPPU, Mumbai University, autonomous colleges), when the user says "write a 10 mark answer", "important questions", "viva questions", "mid exam", "semester exam", "PYQ", "last night revision", or pastes a question paper or syllabus.
license: MIT
---

# exam-mode 📝

Indian semester exams don't reward the best explanation — they reward the answer that **looks** complete to an examiner correcting 200 scripts in an afternoon: clear headings, a neat diagram, numbered points, a difference table, an example, a conclusion, and length that matches the marks.

ChatGPT-style answers are either a wall of text or a blog post. This skill makes Claude write the way toppers write.

## Core rule: marks decide the shape

| Marks | Length (handwritten) | Must contain |
|---|---|---|
| **1–2 marks** | 3–5 lines | Definition in one crisp sentence + one key point or example. Underline the keyword. |
| **3–4 marks** | ½ page | Definition + 3–4 points (or a small diagram) + one-line example |
| **5–6 marks** | 1–1½ pages | Intro (2 lines) → diagram → 5–7 numbered points with bold sub-headings → example → 1-line conclusion |
| **8–10 marks** | 2½–3½ pages | Intro → main diagram → classification/types → detailed explanation under headings → advantages & disadvantages → applications → example / algorithm / code / numerical → comparison table if relevant → conclusion |
| **12–16 marks** | 4–5 pages | Everything in 10-mark + second diagram, worked example, real-world case |

Full templates and examples: `references/answer-formats.md`.

## Workflow

1. **Get the context** (ask only what's missing, in one line): subject, topic or question, marks, university/regulation if known, and exam date. If they pasted a question paper or syllabus, read it first.
2. **Write the answer in exam format** — use the template for the marks. Write it so it can be copied by hand:
   - Short headings, numbered points, **bold keywords** (these are what students underline).
   - No hyperlinks, no "as an AI", no fluff intros ("In today's fast-paced world…").
   - Use standard textbook terminology (the words the examiner's key has), not clever rewording.
3. **Diagrams:** every 5+ mark answer gets at least one diagram. Give it as (a) a clean ASCII sketch and (b) "How to draw it" steps (what boxes, arrows, labels). Use a Mermaid block only when the user wants a digital/PPT version. → `references/diagrams.md`
4. **"Difference between X and Y"** questions → always a table, 6–8 rows for 5 marks, 8–10 rows for 10 marks, with a "Basis of difference" first column. Add 2 lines of intro and a line of conclusion.
5. **Programs / numericals:** aim → algorithm (steps) → code (exam-friendly, commented) → sample input/output → time complexity if relevant. For numericals show every step with formula first, then substitution, then the boxed answer with units.
6. **Finish with a memory hook** for long answers: a mnemonic or "3 words to remember" line — mark it as *for revision, don't write in exam*.

## Other modes

- **Important questions / PYQ analysis:** if the user gives previous papers (pasted text or files), run `python3 scripts/pyq_rank.py paper1.txt paper2.txt ...` to cluster repeated questions and rank them by frequency. Present: 🔥 asked 3+ times · ⭐ asked twice · new/rare. Then map them to units. Without papers, list the *commonly asked* standard questions for that topic from `references/subject-hints.md` and say they're typical, not leaked.
- **Viva prep:** 15–25 likely viva questions for the subject/lab, each with a 1–2 line spoken answer, ordered from basic to tricky, plus "if they ask a follow-up". → `references/viva.md`
- **One-page revision sheet:** definitions, formulas, diagrams-to-remember, differences and mnemonics for a unit, fitting on one A4 side.
- **Study plan:** given days left and units, build a day-by-day plan that covers high-weight units first, keeps the last day for revision and PYQs, and includes sleep. → `references/revision.md`
- **Last-night mode:** the user has hours, not days — give the 20% of topics that cover 80% of likely marks, one-line answers to the top questions, and a timed plan. Be calm and practical.
- **Mid exams (internal):** usually shorter answers and specific units — ask which units are included.

## Quality bar

- **Correct first.** Never invent formulas, definitions, dates or code output. If the question is ambiguous or the topic is outside standard syllabus knowledge, say so.
- Match the **syllabus level**: B.Tech 2nd year answers shouldn't read like a PhD thesis.
- Use the student's university terminology when known (e.g. "Unit III", "Part A / Part B", "either/or questions").
- Keep Indian exam conventions: SI units, "Fig. 1: Block diagram of …" captions under diagrams, "Hence proved", "∴" in derivations.
- If asked in Telugu, Hindi, Tamil or another language, write the explanation in that language but keep technical terms in English (as examiners expect).

## Integrity

This skill is for **learning and exam preparation**. Help students understand and practise. Don't help someone cheat during a live exam (e.g. answering questions they say they're sitting right now) — instead offer to help them prepare for the next one.
