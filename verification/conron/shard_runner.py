#!/usr/bin/env python3
"""Root-sharded con-ron protocol. Never substitutes axioms for dependencies.

Re-exports dependency closures from two independently built Lean projects.
This is NOT a byte-preserving slicer of the MIT export. A run must record
source/toolchain provenance and independently establish export equivalence.
"""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys, time

CONFIG_SHA="ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e"
BASELINE="2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474"
BUILTINS="""Quot Quot.mk Quot.lift Quot.ind Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd
Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight
String.ofList Char.ofNat List eagerReduce Nat String String.mk Char optParam autoParam
semiOutParam outParam""".split()
AXIOMS=["propext","Quot.sound","Classical.choice"]
CAPACITY="arena: expr constructor at capacity"

def sha(p):
    with pathlib.Path(p).open("rb") as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
        return h.hexdigest()

def read(p): return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
def write(p,data):
    p=pathlib.Path(p); p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    os.replace(tmp,p)

def ensure(v,msg):
    if not v: raise ValueError(msg)

def root_groups(names, batch):
    ensure(batch>0,"batch must be positive")
    top=[n for n in names if n.startswith("Results.")]
    auxiliary=[n for n in names if not n.startswith("Results.")]
    return [[n] for n in top]+[auxiliary[i:i+batch] for i in range(0,len(auxiliary),batch)]

def plan(config,batch):
    ensure(sha(config)==CONFIG_SHA,"Not the pinned comparator.json")
    c=read(config); names=c["theorem_names"]
    ensure(len(names)==len(set(names))==3858,"Unexpected theorem coverage")
    ensure(c["permitted_axioms"]==AXIOMS,"Unexpected axiom policy")
    groups=root_groups(names,batch)
    ensure(sum(map(len,groups))==len(names) and set(sum(groups,[]))==set(names),"Coverage error")
    return {"baseline":BASELINE,"config_sha256":CONFIG_SHA,"modules":
            {"challenge":c["challenge_module"],"solution":c["solution_module"]},
            "extras":AXIOMS+BUILTINS,"theorem_count":len(names),
            "shards":[{"id":f"s{i:04d}","theorems":g} for i,g in enumerate(groups)]}

def get_shard(p,sid):
    matches=[s for s in p["shards"] if s["id"]==sid]
    ensure(len(matches)==1,"Unknown/duplicate shard")
    return matches[0]

def split_plan(p,sid):
    s=get_shard(p,sid); names=s["theorems"]
    ensure(len(names)>1,"Indivisible root still exceeds capacity; requires wider arena or a separately justified decomposition")
    i=p["shards"].index(s); m=len(names)//2
    p["shards"][i:i+1]=[{"id":sid+"a","theorems":names[:m]},
                         {"id":sid+"b","theorems":names[m:]}]
    return p

def classify(rc,output):
    if rc==0:return "pass"
    if rc==2 and CAPACITY in output:return "capacity"
    if rc==2:return "declined"
    return "nonpass"

def run(cmd,cwd,stdout,stderr):
    start=time.monotonic()
    with open(stdout,"wb") as out,open(stderr,"wb") as err:
        r=subprocess.run(cmd,cwd=cwd,stdout=out,stderr=err,check=False)
    return {"command":cmd,"cwd":str(cwd),"exit_code":r.returncode,
            "seconds":round(time.monotonic()-start,3),"stdout_sha256":sha(stdout),
            "stderr_sha256":sha(stderr)}

def export_shard(p,sid,role,project,outdir,exporter):
    s=get_shard(p,sid); roots=s["theorems"]+p["extras"]
    outdir=pathlib.Path(outdir).resolve()/sid
    outdir.mkdir(parents=True,exist_ok=True)
    dest=outdir/(role+".ndjson"); tmp=outdir/(role+".ndjson.partial")
    ensure(not dest.exists(),"Export already exists; use fresh output or archive old evidence")
    command=["lake","env",exporter,p["modules"][role],"--",*roots]
    log=outdir/(role+".export.stderr")
    result=run(command,pathlib.Path(project).resolve(),tmp,log)
    ensure(result["exit_code"]==0 and log.stat().st_size==0,"Export failed or wrote stderr; inspect partial artifact")
    with tmp.open("rb") as f:
        metadata=json.loads(f.readline())
    ensure(metadata["meta"]["format"]["version"]=="3.1.0","Unexpected export format")
    ensure(metadata["meta"]["lean"]["version"].lstrip("v")=="4.34.1","Unexpected producer Lean version")
    os.replace(tmp,dest)
    write(outdir/(role+".manifest.json"),{"role":role,"baseline":p["baseline"],
        "config_sha256":p["config_sha256"],"shard":s,"roots":roots,
        "artifact_sha256":result["stdout_sha256"],"bytes":dest.stat().st_size,
        "metadata":metadata,"export_process":result})

def check_shard(p,sid,outdir,checker):
    s=get_shard(p,sid); outdir=pathlib.Path(outdir).resolve()/sid
    for role in ["challenge","solution"]:
        m=read(outdir/(role+".manifest.json")); f=outdir/(role+".ndjson")
        ensure(m["role"]==role and m["baseline"]==p["baseline"] and m["shard"]==s and
               m["config_sha256"]==p["config_sha256"] and m["roots"]==s["theorems"]+p["extras"],
               "Manifest/plan mismatch")
        ensure(sha(f)==m["artifact_sha256"] and f.stat().st_size==m["bytes"],"Artifact integrity mismatch")
    resolved=shutil.which(checker)
    ensure(resolved is not None,"con-ron executable not found")
    binary=pathlib.Path(resolved).resolve()
    binary_hash=sha(binary)
    results={}
    for label,args in [("kernel",["solution.ndjson"]),("compare",["--compare","challenge.ndjson","solution.ndjson"])]:
        stdout=outdir/(label+".stdout"); stderr=outdir/(label+".stderr")
        r=run([str(binary),*args],outdir,stdout,stderr)
        output=stdout.read_text(errors="replace")+stderr.read_text(errors="replace")
        r["status"]=classify(r["exit_code"],output); results[label]=r
    write(outdir/"verdict.json",{"shard":s,"baseline":p["baseline"],"config_sha256":p["config_sha256"],
        "checker_sha256":binary_hash,"checks":results,
        "scope":"re-exported shard; not primary-export byte coverage or independent axiom-policy audit"})
    return all(r["status"]=="pass" for r in results.values())

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="mode",required=True)
    x=sub.add_parser("plan");x.add_argument("config");x.add_argument("output");x.add_argument("--batch",type=int,default=128)
    x=sub.add_parser("split");x.add_argument("plan");x.add_argument("shard");x.add_argument("output")
    x=sub.add_parser("export");x.add_argument("plan");x.add_argument("shard");x.add_argument("role",choices=["challenge","solution"]);x.add_argument("project");x.add_argument("outdir");x.add_argument("--exporter",default="lean4export")
    x=sub.add_parser("check");x.add_argument("plan");x.add_argument("shard");x.add_argument("outdir");x.add_argument("--checker",default="con-ron")
    a=ap.parse_args()
    try:
        if a.mode=="plan":
            p=plan(a.config,a.batch);write(a.output,p)
            print(f"{p['theorem_count']} unique theorems, {len(p['shards'])} shards, {len(p['extras'])} repeated roots")
        elif a.mode=="split":write(a.output,split_plan(read(a.plan),a.shard))
        elif a.mode=="export":export_shard(read(a.plan),a.shard,a.role,a.project,a.outdir,a.exporter)
        elif a.mode=="check":return 0 if check_shard(read(a.plan),a.shard,a.outdir,a.checker) else 2
        return 0
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as e:
        print(f"ERROR: {e}",file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
