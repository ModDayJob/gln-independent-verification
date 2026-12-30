"""Planner and fail-closed status tests; no checker is mocked as mathematical evidence."""
import copy, pathlib, sys, tempfile, unittest
from shard_runner import plan, root_groups, split_plan, get_shard, classify, write, read, sha, CONFIG_SHA
class Tests(unittest.TestCase):
    def test_groups(self):
        self.assertEqual(root_groups(["Results.a","x","y","z"],2),[["Results.a"],["x","y"],["z"]])
    def test_split_coverage(self):
        p={"shards":[{"id":"s","theorems":["a","b","c"]}]}
        q=split_plan(copy.deepcopy(p),"s")
        self.assertEqual(sum([x["theorems"] for x in q["shards"]],[]),["a","b","c"])
        self.assertEqual(get_shard(q,"sa")["theorems"],["a"])
        with self.assertRaises(ValueError):split_plan(q,"sa")
    def test_status(self):
        self.assertEqual(classify(0,""),"pass")
        self.assertEqual(classify(2,"declined: arena: expr constructor at capacity"),"capacity")
        self.assertEqual(classify(2,"declined: bad model"),"declined")
        self.assertEqual(classify(1,"rejected"),"nonpass")
        self.assertEqual(classify(-9,""),"nonpass")
    def test_changed_config(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"c.json";p.write_text("{}")
            with self.assertRaises(ValueError):plan(p,128)
    def test_plan(self):
        if not REAL_CONFIG: self.skipTest("pinned comparator config not supplied")
        p=plan(REAL_CONFIG,128);self.assertEqual(sha(REAL_CONFIG),CONFIG_SHA)
        self.assertEqual(len(p["shards"]),59)
        self.assertEqual(sum(len(s["theorems"]) for s in p["shards"]),3858)
        self.assertEqual(len({n for s in p["shards"] for n in s["theorems"]}),3858)
        self.assertEqual(len(p["extras"]),33)
        self.assertEqual(len([s for s in p["shards"] if len(s["theorems"])==1]),29)
if __name__=="__main__":
    REAL_CONFIG=sys.argv.pop(1) if len(sys.argv)>1 else None
    unittest.main(verbosity=2)
