"""Collects the per-app results of the 'Deployment testbed (LLM ablation)' GitHub Actions run
into testbed/llm2-results.csv (one row per model x prompt x app).

Usage: python testbed/collect_llm2_results.py <run_id>
Needs the GitHub CLI (`gh`) logged in. The run's artifacts expire after ~90 days, so this
file is the permanent copy.
"""
import csv
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

run_id = sys.argv[1]
repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp(prefix="llm2_")
try:
    subprocess.run(["gh", "run", "download", run_id, "-D", tmp], check=True)
    rows = [json.load(open(p)) for p in glob.glob(os.path.join(tmp, "*", "result.json"))]
finally:
    pass
rows.sort(key=lambda r: (r["config"], r["app"]))
cols = ["config", "provider", "model", "prompt", "app", "unsupported_stack", "generated",
        "build_ok", "run_ok", "http_ok", "expose", "seconds", "error"]
out = os.path.join(repo_root, "testbed", "llm2-results.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
shutil.rmtree(tmp, ignore_errors=True)
print(len(rows), "rows ->", out)
