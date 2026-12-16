#!/usr/bin/env python3
"""Prepare, score, and compare isolated skill benchmarks locally.

This runs only local fixture verifiers, not an AI agent. Use a disposable trusted
environment before scoring agent-edited code.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "cases"

def get_cases():
    return sorted(p.name for p in CASES.iterdir() if (p/"case.json").is_file())

def load_case(cid):
    if cid not in get_cases():
        raise ValueError(f"Unknown case: {cid}. Choose from: {', '.join(get_cases())}")
    case = CASES/cid
    return case, json.loads((case/"case.json").read_text(encoding="utf-8"))

def prepare(cid, mode, output):
    case,data = load_case(cid)
    if output.exists():
        raise FileExistsError(f"Choose a new directory: {output}")
    shutil.copytree(case/"fixture", output)
    prompt = data["prompt"]
    if mode=="with-skill":
        # Explicit instructions work in agents even when automatic discovery differs.
        shutil.copyfile(ROOT/"SKILL.md", output/"memory-software.SKILL.md")
        prompt = "Read and apply memory-software.SKILL.md before completing this request.\n\n"+prompt
    (output/"TASK.md").write_text(prompt+"\n", encoding="utf-8")
    return output

def score(cid, workspace, mode="unspecified", tokens=None, seconds=None):
    case,data = load_case(cid)
    if not workspace.is_dir():
        raise ValueError(f"Workspace does not exist: {workspace}")
    r = subprocess.run([sys.executable, "-I", str(case/"check.py"), str(workspace.resolve())],
                       cwd=workspace, text=True, capture_output=True, timeout=30)
    if r.returncode != 0:
        raise RuntimeError(f"Verifier failed to run: {r.stderr[-1000:]}")
    try:
        result = json.loads(r.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Verifier did not return valid JSON") from exc
    checks = result["checks"]
    passed = sum(bool(c["pass"]) for c in checks)
    return {"case":cid,"mode":mode,"passed":passed,"total":len(checks),
            "pass_rate":round(passed/len(checks)*100,1) if checks else 0,
            "tokens":tokens,"seconds":seconds,"checks":checks}

def report(result, out=None):
    text = json.dumps(result, indent=2)
    print(text)
    if out:
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(text+"\n",encoding="utf-8")

def compare(a,b):
    if a["case"] != b["case"] or a["total"]!=b["total"]:
        raise ValueError("Compare runs of the same case and verifier version.")
    if [c["name"] for c in a["checks"]] != [c["name"] for c in b["checks"]]:
        raise ValueError("Verifier check lists differ.")
    delta = {"case":a["case"],"baseline_passed":a["passed"],"skill_passed":b["passed"],
             "total":a["total"],"pass_rate_delta_points":round(b["pass_rate"]-a["pass_rate"],1)}
    for key in ("tokens","seconds"):
        delta[key+"_delta"] = None if a[key] is None or b[key] is None else b[key]-a[key]
    return delta

def self_test():
    results=[]
    for cid in get_cases():
        case,_=load_case(cid)
        with tempfile.TemporaryDirectory() as td:
            base=Path(td)/"baseline"
            ref=Path(td)/"reference"
            prepare(cid,"baseline",base)
            prepare(cid,"with-skill",ref)
            for f in (case/"reference").rglob("*"):
                if f.is_file():
                    dest=ref/f.relative_to(case/"reference")
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(f,dest)
            a=score(cid,base,"unchanged-fixture")
            b=score(cid,ref,"reference-solution")
            assert a["passed"] < a["total"], f"{cid}: unchanged fixture already passes"
            assert b["passed"] == b["total"], f"{cid}: reference failed: {b}"
            results.append({"case":cid,"unchanged_fixture":f'{a["passed"]}/{a["total"]}',
                            "reference_solution":f'{b["passed"]}/{b["total"]}',
                            "checks":b["total"]})
    return {"kind":"verifier_self_test_not_agent_benchmark","results":results,
            "case_count":len(results),"reference_checks_passed":sum(x["checks"] for x in results)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("list")
    p=sub.add_parser("prepare")
    p.add_argument("--case",required=True,choices=get_cases())
    p.add_argument("--mode",required=True,choices=["baseline","with-skill"])
    p.add_argument("--output",type=Path,required=True)
    p=sub.add_parser("score")
    p.add_argument("--case",required=True,choices=get_cases())
    p.add_argument("--workspace",type=Path,required=True)
    p.add_argument("--mode",default="unspecified",choices=["baseline","with-skill","unspecified"])
    p.add_argument("--tokens",type=int)
    p.add_argument("--seconds",type=float)
    p.add_argument("--output",type=Path)
    p=sub.add_parser("compare")
    p.add_argument("baseline",type=Path)
    p.add_argument("with_skill",type=Path)
    p=sub.add_parser("self-test")
    p.add_argument("--output",type=Path)
    args=parser.parse_args()
    try:
        if args.command=="list":
            for cid in get_cases(): print(cid+": "+load_case(cid)[1]["prompt"])
        elif args.command=="prepare":
            print("Prepared:",prepare(args.case,args.mode,args.output))
        elif args.command=="score":
            if (args.tokens is not None and args.tokens < 0) or (args.seconds is not None and args.seconds < 0):
                raise ValueError("Token and duration observations must be nonnegative.")
            report(score(args.case,args.workspace,args.mode,args.tokens,args.seconds),args.output)
        elif args.command=="compare":
            report(compare(json.loads(args.baseline.read_text()),json.loads(args.with_skill.read_text())))
        elif args.command=="self-test":
            report(self_test(),args.output)
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired, AssertionError) as exc:
        print(str(exc),file=sys.stderr)
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())
