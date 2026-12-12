import unittest
from query import read, select
import re


class Directory(unittest.TestCase):
    def test_contract(self):
        rows = read()
        self.assertGreater(len(rows), 0)
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        for row in rows:
            self.assertEqual(set(row), set(["id","region","authority","scope","status","target","action","source"]))
            self.assertTrue(all(isinstance(x, str) and x.strip() for x in row.values()))
            self.assertTrue(row["source"].startswith("https://"))
            self.assertTrue(re.fullmatch(r"20[0-9]{2}(-(0[1-9]|1[0-2]))?", row["target"]))

    def test_filters(self):
        rows = select(read(), ["region=ca", "target=2031"])
        self.assertEqual([row["id"] for row in rows], ["ca-3"])
        self.assertEqual(select(read(), ["id=missing"]), [])
        with self.assertRaises(ValueError):
            select(read(), ["typo=x"])
