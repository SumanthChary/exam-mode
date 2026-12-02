import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "exam-mode", "scripts"))
import pyq_rank as p  # noqa: E402

PAPER_2023 = """
B.Tech II Year I Semester Regular Examinations
Time: 3 hours                                   Max. Marks: 70
PART - A
1. a) Define deadlock. [2M]
   b) What is a page fault? [2M]
PART - B
2. Explain the necessary conditions for deadlock with a neat diagram. [10M]
OR
3. Explain FCFS and Round Robin scheduling with Gantt charts. [10M]
4. Differentiate between paging and segmentation. [5M]
"""

PAPER_2024 = """
1. (a) What is deadlock? (2 Marks)
   (b) Define thrashing. (2 Marks)
2. Discuss the four conditions necessary for a deadlock to occur. [10M] [CO2][L2]
3. Compare paging and segmentation. [5M]
4. Explain Banker's algorithm with an example. [10M]
"""

PAPER_2025 = """
Q1. Define deadlock [2M]
Q2. Explain Round Robin and FCFS CPU scheduling with Gantt chart [10M]
Q3. Explain Banker's algorithm for deadlock avoidance [10M]
Q4. Write short notes on thrashing [5M]
"""


class SplitTests(unittest.TestCase):
    def test_split_and_marks(self):
        qs = p.split_questions(PAPER_2023)
        texts = [q for q, _ in qs]
        self.assertIn("Define deadlock", texts)
        self.assertTrue(any("necessary conditions for deadlock" in t for t in texts))
        self.assertFalse(any(t.lower().startswith(("part", "or", "time")) for t in texts))
        marks = dict(qs)
        self.assertEqual(marks["Define deadlock"], 2)

    def test_noise_removed(self):
        qs = p.split_questions(PAPER_2024)
        self.assertFalse(any("CO2" in q for q, _ in qs))


class RankTests(unittest.TestCase):
    def setUp(self):
        self.ranked = p.rank({"2023": PAPER_2023, "2024": PAPER_2024, "2025": PAPER_2025})

    def find(self, word, *more):
        for r in self.ranked:
            text = " ".join(r["variants"]).lower()
            if word in text and all(m in text for m in more):
                return r
        self.fail(f"no cluster with {word} {more}")

    def test_define_deadlock_is_hot(self):
        r = self.find("define deadlock")
        self.assertEqual(r["papers"], 3)
        self.assertTrue(r["tag"].startswith("🔥"))

    def test_vs_questions_merge(self):
        r = self.find("paging", "segmentation")
        self.assertEqual(r["papers"], 2)

    def test_scheduling_merges(self):
        r = self.find("round robin")
        self.assertEqual(r["papers"], 2)

    def test_bankers_repeated(self):
        r = self.find("banker")
        self.assertEqual(r["papers"], 2)

    def test_conditions_separate_from_definition(self):
        cond = self.find("conditions")
        define = self.find("define deadlock")
        self.assertIsNot(cond, define)

    def test_sorted_by_papers(self):
        counts = [r["papers"] for r in self.ranked]
        self.assertEqual(counts, sorted(counts, reverse=True))

    def test_cli(self):
        self.assertEqual(p.main([]), 2)
        self.assertEqual(p.main(["/no/such/file.txt"]), 2)


if __name__ == "__main__":
    unittest.main()
