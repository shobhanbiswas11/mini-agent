# The benchmark: 8 real bugs in a small app, and hidden tests decide pass or fail. A tiny SWE-bench.
#   python bench/run.py                 run all 8 tasks in parallel
#   python bench/run.py --only 03       run one task
#   python bench/run.py --min-score 7   exit with an error below 7/8 (for CI)
#   python bench/run.py --cached        show the last saved run (if the wifi dies during the workshop)
import json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
AGENT = HERE.parent / "agent.py"
FIXTURE = HERE / "fixture"  # the app with no bugs
RESULTS = HERE / "results"
MODEL = os.environ.get("MODEL", "claude-opus-5-5")


def run_task(task_dir, trace_dir):
    task = json.loads((task_dir / "task.json").read_text())
    work = Path(tempfile.mkdtemp(prefix=f"bench-{task['id']}-"))
    shutil.copytree(FIXTURE, work, dirs_exist_ok=True)
    shutil.copytree(task_dir / "overlay", work, dirs_exist_ok=True)  # plant the bug
    started = time.time()

    # Run the agent exactly like you would in the terminal. Nobody is at the keyboard,
    # so any command that needs approval gets "no".
    prompt = f"Fix this bug report from a user:\n\n{task['issue']}"
    run = subprocess.run([sys.executable, str(AGENT), "--repo", str(work), prompt],
                         capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=900)
    trace = re.sub(r"\033\[[0-9;]*m", "", run.stdout + run.stderr)
    stats = re.search(r"(\d+) turns, ([\d,]+) tokens, ₹([\d.]+)", trace)
    turns, tokens, inr = (int(stats[1]), int(stats[2].replace(",", "")), float(stats[3])) if stats else (0, 0, 0.0)

    # Grading. Put the original tests back (so editing a test can't help), add the hidden test, run everything.
    edited_tests = any((work / "tests" / f.name).read_text() != f.read_text() if (work / "tests" / f.name).exists() else True
                       for f in (FIXTURE / "tests").glob("*.py"))
    shutil.rmtree(work / "tests")
    shutil.copytree(FIXTURE / "tests", work / "tests")
    shutil.copy(task_dir / "hidden" / "test_hidden.py", work / "tests")
    grade = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=work, capture_output=True)
    passed = grade.returncode == 0

    (trace_dir / f"{task['id']}.md").write_text(f"# {task['id']}\n\n{task['issue']}\n\n{trace}\nRESULT: {'PASS' if passed else 'FAIL'}\n")
    shutil.rmtree(work, ignore_errors=True)
    note = ("edited tests! " if edited_tests else "") + ("crashed" if not stats else "")
    return {"id": task["id"], "pass": passed, "turns": turns, "tokens": tokens, "inr": inr,
            "seconds": round(time.time() - started), "note": note}


def show(rows, model):
    print(f"\nmodel: {model}\n")
    print(f"{'task':<22}{'result':<8}{'turns':>5}{'tokens':>9}{'cost':>9}{'time':>6}  note")
    for r in rows:
        print(f"{r['id']:<22}{'PASS' if r['pass'] else 'FAIL':<8}{r['turns']:>5}{r['tokens']:>9}{'₹%.2f' % r['inr']:>9}{r['seconds']:>5}s  {r['note']}")
    score = sum(r["pass"] for r in rows)
    total = sum(r["inr"] for r in rows)
    print(f"\nscore {score}/{len(rows)}   total ₹{total:.2f}   ₹{total / len(rows):.2f} per task\n")
    return score


args = sys.argv[1:]
flag = lambda name: args[args.index(name) + 1] if name in args else None

if "--cached" in args:
    last = json.loads((RESULTS / "latest.json").read_text())
    print(f"(cached run from {last['at']})")
    show(last["rows"], last["model"])
else:
    only = flag("--only")
    tasks = sorted(d for d in (HERE / "tasks").iterdir() if d.is_dir() and (not only or d.name.startswith(only)))
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    trace_dir = RESULTS / stamp
    trace_dir.mkdir(parents=True)
    print(f"running {len(tasks)} tasks in parallel on {MODEL}...")
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(lambda t: run_task(t, trace_dir), tasks))
    score = show(rows, MODEL)
    print(f"traces: bench/results/{stamp}/")
    if not only:
        (RESULTS / "latest.json").write_text(json.dumps({"at": stamp, "model": MODEL, "rows": rows}, indent=2))
    if flag("--min-score") and score < int(flag("--min-score")):
        sys.exit(1)
