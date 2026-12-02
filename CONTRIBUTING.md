# Contributing to exam-mode

Students and teachers from every branch and university are welcome.

Most wanted:
- **Subject packs** for ECE, EEE, Mechanical, Civil, Chemical, MBA, B.Com, B.Sc: add `skills/exam-mode/references/subjects/<branch>.md` with commonly asked topics and standard diagrams.
- **University paper patterns**: Part A/B structure, marks split and either/or rules, with the regulation name and year.
- **Sample answers** for `examples/`. They must be correct and match standard textbooks.
- **PYQ ranker improvements**: paste real (anonymised) question-paper text that the ranker splits badly, as a test case.

Rules:
1. Correctness over cleverness. Cite the textbook or official syllabus where you can.
2. Never upload copyrighted textbook pages or leaked or unreleased papers.
3. Keep scripts zero-dependency and add tests: `python3 -m unittest discover -s tests`.
