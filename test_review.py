import unittest
from review import check


class ReviewTests(unittest.TestCase):
    def test_equivalent_inputs(self):
        self.assertEqual(check("1.25", "KG"), ("1250", ""))
        self.assertEqual(check("1250", "g"), ("1250", ""))
        self.assertEqual(check("250", "mg"), ("0.25", ""))
        self.assertEqual(check("0", "g"), ("0", ""))

    def test_unknowns_stay_unresolved(self):
        for raw, unit in [("7", ""), ("1,200", "g"), ("4", "boxes"),
                          ("-1", "kg"), ("NaN", "mg"), ("", "kg")]:
            with self.subTest(raw=raw, unit=unit):
                grams, reason = check(raw, unit)
                self.assertEqual(grams, "")
                self.assertTrue(reason)
