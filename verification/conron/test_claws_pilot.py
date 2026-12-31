import hashlib, pathlib, subprocess, tempfile, unittest
from claws_pilot import make_prefix, classify, scope_cmd

class Tests(unittest.TestCase):
    def test_exact_prefix(self):
        with tempfile.TemporaryDirectory() as d:
            d=pathlib.Path(d)
            lines=[b'{"meta":{}}\n',b'{"in":1,"str":{"pre":0,"str":"x"}}\n',b'{"ie":0,"sort":0}\n']
            raw=d/"raw.ndjson";raw.write_bytes(b"".join(lines))
            src=d/"src.zst";subprocess.run(["zstd","-q",str(raw),"-o",str(src)],check=True)
            out=d/"prefix.ndjson";m=make_prefix(src,out,2)
            expected=b"".join(lines[:2])
            self.assertEqual(out.read_bytes(),expected)
            self.assertEqual(m,{"lines":2,"bytes":len(expected),"sha256":hashlib.sha256(expected).hexdigest()})
            with self.assertRaises(RuntimeError): make_prefix(src,d/"too_long",4)
            self.assertFalse((d/"too_long").exists())
    def test_truncated_line(self):
        with tempfile.TemporaryDirectory() as d:
            d=pathlib.Path(d); raw=d/"raw";raw.write_bytes(b"{}\n{")
            src=d/"src.zst";subprocess.run(["zstd","-q",str(raw),"-o",str(src)],check=True)
            with self.assertRaises(RuntimeError):make_prefix(src,d/"prefix",2)
    def test_classification(self):
        self.assertEqual(classify(0,"",False),"prefix_kernel_pass")
        self.assertEqual(classify(0,"",True),"memory_limit_oom_no_verdict")
        self.assertEqual(classify(2,"declined: arena: expr constructor at capacity",False),"arena_capacity_no_verdict")
        self.assertEqual(classify(2,"other decline",False),"checker_declined_no_verdict")
        self.assertEqual(classify(137,"",False),"terminated_no_verdict")
        self.assertEqual(classify(1,"rejected",False),"nonpass_review_logs")
    def test_scope(self):
        cmd=scope_cmd("/pilot.py",["preflight"],"pilot",10,6)
        self.assertIn("--property=MemoryMax=10G",cmd)
        self.assertIn("--property=MemorySwapMax=0",cmd)
        self.assertIn("--property=CPUQuota=600%",cmd)
        self.assertEqual(cmd[-1],"preflight")
if __name__=="__main__":unittest.main(verbosity=2)
