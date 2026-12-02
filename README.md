<p align="center">
  <img src="assets/banner.svg" alt="exam-mode — Answers written the way Indian examiners mark them." width="100%">
</p>

<p align="center">
  <a href="https://github.com/SumanthChary/exam-mode/stargazers"><img src="https://img.shields.io/github/stars/SumanthChary/exam-mode?style=flat&color=FBBF24" alt="Stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-F87171" alt="MIT"></a>
  <img src="https://img.shields.io/badge/for-B.Tech%20·%20BCA%20·%20MCA%20·%20B.Sc%20·%20Diploma-1E1915" alt="For">
  <img src="https://img.shields.io/badge/JNTU%20·%20Anna%20Univ%20·%20VTU%20·%20AKTU%20·%20SPPU-FBBF24" alt="Universities">
</p>

<h3 align="center">Stop getting blog posts when you need a 10-mark answer.</h3>

---

Ask a normal AI for a 10-mark answer and you get a **wall of text**, or a **Medium article**, or something that would fit on a sticky note.

Indian semester exams don't work like that. The examiner correcting 200 papers in an afternoon gives marks for **a definition first, a neat labelled diagram, numbered points with headings, a difference table, an example and a conclusion**, and for length that matches the marks.

**exam-mode** makes Claude write the way toppers write.

## ⚡ What you get

| You say | You get |
|---|---|
| *"10 marks: thread life cycle in Java"* | Intro → **drawable diagram + "how to draw it" steps** → 5 states with headings → example program with output → methods table → conclusion → memory hook. [See it →](examples/sample-answers.md) |
| *"Differentiate paging and segmentation, 5 marks"* | 2-line intro + **8-row "Basis of difference" table** + conclusion |
| *"Here are 3 previous papers. What's important?"* | 🔥 Questions asked in every paper · ⭐ asked twice · ranked by frequency, mapped to units |
| *"DBMS lab viva tomorrow"* | 20 likely viva questions, basic → tricky, with spoken-style answers and likely follow-ups |
| *"Exam in 9 hours. OS. Help."* | **Last-night mode**: the 20% of topics worth 80% of the marks, a timed plan, *and sleep* |
| *"Make me a revision sheet for Unit 3"* | One A4 side: definitions, formulas, diagrams to remember, differences, mnemonics |
| *"Study plan, 12 days, 5 units"* | Day-by-day plan with high-weight units first, a full PYQ paper on day N−1, rest before the exam |

## 🧠 The core rule: marks decide the shape

| Marks | Length | Must have |
|---|---|---|
| 2 | 3–5 lines | Crisp definition + one key point or example |
| 5 | 1–1½ pages | Intro, diagram, 5–7 numbered points, example, conclusion |
| 10 | 2½–3½ pages | Intro, diagram(s), types, explanation under headings, pros/cons, applications, example/code, table, conclusion |

## 🔥 PYQ ranker: find what's coming back

Paste or OCR your previous year papers into `.txt` files, then run:

```console
$ python3 pyq_rank.py 2023.txt 2024.txt 2025.txt
📊 3 paper(s) analysed · 7 distinct question(s)

  1. 🔥 hot        3/3 papers [2M]   Define deadlock
  2. ⭐ repeated   2/3 papers [5M]   Compare paging and segmentation
  3. ⭐ repeated   2/3 papers [10M]  Discuss the four conditions necessary for a deadlock to occur
  4. ⭐ repeated   2/3 papers [10M]  Explain Banker's algorithm with an example
  5. ⭐ repeated   2/3 papers [10M]  Explain FCFS and Round Robin scheduling with Gantt charts
```

It understands paper layouts like `1. a)`, `Q2`, `(b)`, `[5M]`, `(10 Marks)`, `[CO2][L2]`, `PART-A`, and `OR`. It groups reworded questions together, so *"What is deadlock?"* and *"Define deadlock [2M]"* count as one. Zero dependencies.

## 📦 Install

**Claude.ai / Claude app (easiest for students):** download [`dist/exam-mode.zip`](dist/exam-mode.zip), then open **Customize → Skills** in Claude and upload it. After that, just ask for answers like you normally would.

**Claude Code**
```bash
/plugin marketplace add SumanthChary/exam-mode
/plugin install exam-mode@exam-mode
```

**Any agent (Codex, Cursor, Gemini CLI…)**
```bash
npx skills add SumanthChary/exam-mode
```

## 🧰 What's inside

```
skills/exam-mode/
├── SKILL.md                    # marks → shape rules, workflow, modes
├── references/
│   ├── answer-formats.md       # 2/5/10-mark, difference, program & numerical templates
│   ├── diagrams.md             # drawable ASCII + "how to draw" + standard diagrams per subject
│   ├── viva.md                 # viva technique + lab-wise question patterns
│   ├── subject-hints.md        # commonly asked topics: OS, DBMS, CN, DS, COA, SE, Java, DM, DAA, CD, ML
│   └── revision.md             # study plans, revision sheets, mnemonics, last-night mode
└── scripts/pyq_rank.py         # previous-paper question ranker (tested)
```

## 🎓 Honest notes

- It's built for **learning and exam prep**, not for cheating in a live exam.
- It follows standard textbook answers. If your faculty's notes differ, follow your faculty.
- "Commonly asked" lists are typical patterns, **not leaked papers**. Your own PYQs beat any list.
- It works best for CSE/IT subjects today. ECE, EEE, Mech, Civil and MBA packs are on the roadmap, and PRs are welcome.

## 🗺️ Roadmap

- [ ] Subject packs for ECE, EEE, Mechanical, Civil, MBA, B.Com
- [ ] University-specific paper patterns (JNTUH R22, Anna Univ R2021, VTU 2022 scheme…)
- [ ] Telugu / Hindi / Tamil explanation mode with English technical terms
- [ ] Lab record writer (aim, procedure, output, result format)

## 🧩 More free skills by Sumanth

| Skill | What it does |
|---|---|
| 🇮🇳 [india-mode](https://github.com/SumanthChary/india-mode) | Claude defaults to American. This makes it think Indian: ₹, lakh/crore, GST, UPI, Diwali, Hinglish |
| 🚀 [launch-check](https://github.com/SumanthChary/launch-check) | Pre-launch audit for AI-built apps: leaked keys, RLS, webhooks, SEO, with a Launch Score out of 100 |
| 📝 **exam-mode** | You're here |
| 💼 [pitch-pack](https://github.com/SumanthChary/pitch-pack) | Turns any local business into a ready-to-send pitch: website audit, WhatsApp, email, call script |

## 👋 Author

Built by **Sumanth Chary**, a B.Tech student and indie developer from Hyderabad who has written more exam answers and PPTs than he'd like to admit.

[Portfolio](https://sumanthchary.vercel.app) · [X @SumanthChary07](https://x.com/SumanthChary07) · [LinkedIn](https://www.linkedin.com/in/sumanthchary)

**⭐ Star it** and send it to your class WhatsApp group before the exams. 😉

<p align="center"><sub>MIT © 2026 Sumanth Chary</sub></p>
