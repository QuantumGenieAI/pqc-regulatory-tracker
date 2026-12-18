import unittest
from query import read, select
import re
from pathlib import Path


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

    def test_regions_and_readme(self):
        rows = read()
        for row in rows:
            self.assertTrue(re.fullmatch(r"[a-z]{2}", row["region"]))
            self.assertTrue(row["id"].startswith(row["region"] + "-"))
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf8")
        listed = re.findall(r"^- \[([a-z]{2}-[0-9]+)\]", readme, re.M)
        self.assertEqual(sorted(listed), sorted(r["id"] for r in rows))

    def test_new_jurisdictions(self):
        rows = read()
        self.assertEqual([r["id"] for r in select(rows, ["region=sg", "target=2027-03"])], ["sg-1"])
        self.assertEqual({r["id"] for r in select(rows, ["region=us", "status=executive order"])}, {"us-2", "us-3", "us-4"})
        self.assertEqual({r["region"] for r in select(rows, ["target=2035"])} >= {"us", "eu", "uk", "ca", "de", "nl", "jp"}, True)

    def test_filters(self):
        rows = select(read(), ["region=ca", "target=2031"])
        self.assertEqual([row["id"] for row in rows], ["ca-3"])
        self.assertEqual(select(read(), ["id=missing"]), [])
        with self.assertRaises(ValueError):
            select(read(), ["typo=x"])
