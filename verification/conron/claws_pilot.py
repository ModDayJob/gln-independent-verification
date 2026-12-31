#!/usr/bin/env python3
"""CLAWS original GLN export pilot. Linux cgroup v2 required for checker.
A prefix pass is NOT a full-export or statement-comparison pass.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

BASELINE = "2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474"
URL = "https://math.mit.edu/~drew/gln/exports/Results-solution.ndjson.zst"
SOLUTION_SHA = "257599ce1ff67123c6f83d8e811325f8a4a8e78fc0b979e37ea6f631adcb9594"
LEAN_ARCHIVE_SHA = "84b96ca8e0575f60294697b828aec80dd9f65f66e0c6025938d3add7e07b0048"
MIB = 1024**2
GIB = 1024**3

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(8*MIB), b""):
            h.update(block)
    return h.hexdigest()

def atomic_json(path, payload):
    path = Path(path)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, encoding="utf8") as f:
        try:
            json.dump(payload, f, indent=2, ensure_ascii=False)
            f.write("\n")
        except BaseException:
            Path(f.name).unlink(missing_ok=True)
            raise
    os.replace(f.name, path)

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def mem_available():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1])*1024
    raise RuntimeError("MemAvailable unavailable")

def snapshot(path):
    with Path(path).open("w") as f:
        for command in (["uname","-a"],["uptime"],["free","-h"],["df","-h","."]):
            print("$", " ".join(command),file=f,flush=True)
            subprocess.run(command,stdout=f,stderr=f,check=False)
        for name in ["/proc/meminfo","/proc/pressure/memory"]:
            print(name,file=f)
            print(Path(name).read_text(),file=f)

def cgroup_limits(max_bytes, cpus):
    path = next((line.split(":",2)[2] for line in
                 Path("/proc/self/cgroup").read_text().splitlines()
                 if line.startswith("0::")), None)
    require(path is not None, "Unified cgroup v2 not available")
    d = Path("/sys/fs/cgroup")/path.lstrip("/")
    def read(name):
        return (d/name).read_text().strip()
    limits = {k:read(k) for k in ["memory.max","memory.swap.max","cpu.max"]}
    require(limits["memory.max"].isdigit() and 0<int(limits["memory.max"])<=max_bytes,
            "No effective hard memory ceiling")
    require(limits["memory.swap.max"]=="0","No zero additional swap ceiling")
    cpu = limits["cpu.max"].split()
    require(len(cpu)==2 and cpu[0].isdigit() and 0<int(cpu[0])<=int(cpu[1])*cpus,
            "No effective CPU quota")
    return d, limits

def counters(d):
    out={}
    for name in ["memory.current","memory.peak","memory.events","memory.swap.current","cpu.stat"]:
        p=d/name
        if p.exists():
            out[name]=p.read_text().strip()
    return out

def events(values):
    return {k:int(v) for k,v in (line.split() for line in values.get("memory.events","").splitlines())}

def classify(rc, text, oom):
    if oom: return "memory_limit_oom_no_verdict"
    if rc==0: return "prefix_kernel_pass"
    if rc==2 and "arena: expr constructor at capacity" in text: return "arena_capacity_no_verdict"
    if rc==2: return "checker_declined_no_verdict"
    if rc==137 or rc<0: return "terminated_no_verdict"
    return "nonpass_review_logs"

def scope_cmd(script, worker_args, unit, gib, cpus):
    return ["systemd-run","--user","--scope","--quiet",f"--unit={unit}",
            f"--property=MemoryMax={gib}G","--property=MemorySwapMax=0",
            f"--property=CPUQuota={cpus*100}%",
            sys.executable,str(script),"--worker",str(gib*GIB),str(cpus),*worker_args]

def worker(args):
    maximum,cpus = int(args[0]),int(args[1])
    d,limits = cgroup_limits(maximum,cpus)
    if args[2]=="preflight":
        print(json.dumps({"cgroup":str(d),"limits":limits}))
        return 0
    checker,prefix,logdir = map(Path,args[2:])
    before=counters(d)
    start=utc()
    with (logdir/"checker.stdout").open("wb") as out,(logdir/"checker.stderr").open("wb") as err:
        rc=subprocess.run(["/usr/bin/time","-v","-o",str(logdir/"time.txt"),str(checker),str(prefix)],
                          stdout=out,stderr=err,check=False).returncode
    after=counters(d)
    oom=events(after).get("oom_kill",0)>events(before).get("oom_kill",0)
    # Avoid loading unbounded checker diagnostics into RAM.
    text=""
    for name in ["checker.stdout","checker.stderr"]:
        with (logdir/name).open("rb") as f:
            f.seek(max(0,(logdir/name).stat().st_size-1024*1024))
            text+=f.read().decode(errors="replace")
    result={"start_utc":start,"end_utc":utc(),"exit_code":rc,
            "status":classify(rc,text,oom),"limits":limits,
            "cgroup_before":before,"cgroup_after":after}
    atomic_json(logdir/"checker_result.json",result)
    print(json.dumps(result,indent=2))
    return 0 if result["status"]=="prefix_kernel_pass" else 2

def make_prefix(source,destination,lines):
    """Retain exactly N complete NDJSON lines. Source must be authenticated separately."""
    require(lines>0,"Prefix must be positive")
    dest=Path(destination); tmp=dest.with_suffix(dest.suffix+".partial")
    h=hashlib.sha256(); count=0
    proc=subprocess.Popen(["zstd","-dc","--",str(source)],stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL)
    try:
        with tmp.open("wb") as f:
            for line in proc.stdout:
                require(line.endswith(b"\n"),"Truncated NDJSON line")
                f.write(line); h.update(line); count+=1
                if count==lines:break
        require(count==lines,f"Only {count} complete lines found; expected {lines}")
    finally:
        proc.stdout.close()
        # The decoder is deliberately stopped as soon as the authenticated prefix is extracted.
        if proc.poll() is None: proc.terminate()
        proc.wait()
    os.replace(tmp,dest)
    return {"lines":count,"bytes":dest.stat().st_size,"sha256":h.hexdigest()}

def acquire(dest,rate):
    if not dest.exists():
        require(shutil.disk_usage(dest.parent).free>=25*GIB,"Less than 25 GiB free before download")
        part=dest.with_suffix(dest.suffix+".part")
        cmd=["curl","--fail","--location","--retry","3","--continue-at","-",
             "--limit-rate",rate,"--output",str(part),URL]
        subprocess.run(cmd,check=True)
        require(digest(part)==SOLUTION_SHA,"Downloaded compressed SHA-256 mismatch; retain .part for investigation")
        os.replace(part,dest)
    else:
        require(digest(dest)==SOLUTION_SHA,"Existing compressed export SHA-256 mismatch")
    return {"url":URL,"bytes":dest.stat().st_size,"sha256":SOLUTION_SHA}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path.home()/"GLN-Verification")
    p.add_argument("--checker",type=Path,required=True)
    p.add_argument("--prefix-lines",type=int,default=10_000_000)
    p.add_argument("--memory-gib",type=int,default=10)
    p.add_argument("--cpus",type=int,default=6)
    p.add_argument("--rate-limit",default="20M")
    a=p.parse_args()
    require(sys.platform=="linux","Pilot requires Linux")
    require(1<=a.prefix_lines<=100_000_000,"Pilot prefix limit is 100M lines")
    require(1<=a.memory_gib<=48 and 1<=a.cpus<=12,"Invalid resource ceiling")
    require(mem_available()>=(a.memory_gib+4)*GIB,"Insufficient available memory plus 4 GiB host reserve")
    root=a.root.resolve(); checker=a.checker.resolve()
    require(checker.is_file() and os.access(checker,os.X_OK),"Con-ron executable not found or not executable")
    require(checker.name=="con-ron","Expected con-ron executable")
    archive=root/"tools"/"lean-4.37.0-rc2-linux_aarch64.tar.zst"
    require(archive.is_file() and digest(archive)==LEAN_ARCHIVE_SHA,
            "Pinned ARM64 Lean archive missing or digest mismatch")
    logs=root/"logs"; exports=root/"exports"
    logs.mkdir(parents=True,exist_ok=True); exports.mkdir(parents=True,exist_ok=True)
    tag=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")+f"-{os.getpid()}"
    logdir=logs/f"conron-pilot-{tag}";logdir.mkdir()
    print(f"LOG DIRECTORY: {logdir}",flush=True)
    snapshot(logdir/"host_before.txt")
    script=Path(__file__).resolve()
    pre=scope_cmd(script,["preflight"],f"gln-preflight-{tag}",a.memory_gib,a.cpus)
    with (logdir/"preflight.txt").open("wb") as f:
        rc=subprocess.run(pre,stdout=f,stderr=subprocess.STDOUT,check=False).returncode
    require(rc==0,"Cgroup preflight failed. No download or checker started. Inspect preflight.txt")
    source=exports/"Results-solution.ndjson.zst"
    source_info=acquire(source,a.rate_limit)
    require(shutil.disk_usage(exports).free>=10*GIB,"Less than 10 GiB free for prefix")
    prefix=logdir/f"solution-prefix-{a.prefix_lines}.ndjson"
    prefix_info=make_prefix(source,prefix,a.prefix_lines)
    atomic_json(logdir/"manifest.json",{"baseline":BASELINE,"created_utc":utc(),
        "source":source_info,"prefix":prefix_info,"checker":str(checker),
        "checker_sha256":digest(checker),"lean_archive_sha256":LEAN_ARCHIVE_SHA,
        "scope":"original authenticated solution export prefix, not statement comparison or full kernel verification"})
    require(mem_available()>=(a.memory_gib+4)*GIB,"Available memory fell below reservation; checker not started")
    cmd=scope_cmd(script,[str(checker),str(prefix),str(logdir)],f"gln-conron-{tag}",a.memory_gib,a.cpus)
    with (logdir/"scope.stdout").open("wb") as f:
        rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=False).returncode
    snapshot(logdir/"host_after.txt")
    if not (logdir/"checker_result.json").exists():
        atomic_json(logdir/"checker_result.json",{"status":"no_worker_verdict","scope_exit_code":rc})
    summary={"manifest":json.loads((logdir/"manifest.json").read_text()),
             "result":json.loads((logdir/"checker_result.json").read_text()),
             "scope_exit_code":rc,"log_directory":str(logdir)}
    if (logdir/"time.txt").exists():
        summary["time_verbose"]=(logdir/"time.txt").read_text()
    atomic_json(logdir/"summary.json",summary)
    print(json.dumps(summary,indent=2))
    return 0 if rc==0 and summary["result"]["status"]=="prefix_kernel_pass" else 2

if __name__=="__main__":
    try:
        sys.exit(worker(sys.argv[2:]) if len(sys.argv)>1 and sys.argv[1]=="--worker" else main())
    except (RuntimeError,OSError,ValueError,subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        sys.exit(2)
