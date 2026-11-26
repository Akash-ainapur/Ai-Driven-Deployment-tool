"""Generates Dockerfiles with the REAL LLM providers (the tool's fallback path) for
every testbed app, so CI can build and probe them (testbed-llm.yml).

Usage: python testbed/llm_run.py [app ...]
Writes testbed/llm/<app>/Dockerfile and testbed/llm/<app>/meta.json
(detected stack, provider, latency, whether the template path would have been used).
Requires GROQ/OPENROUTER/GOOGLE keys in backend/.env.
"""
import asyncio, json, os, shutil, sys, tempfile, time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "backend"))
os.environ.setdefault("MONGO_URI", "mongodb://localhost:27017")
SRC = [os.path.join(REPO, "testbed", "apps"), os.path.join(REPO, "testbed", "apps-unsupported")]
OUT = os.path.join(REPO, "testbed", "llm")


def find(app):
    for s in SRC:
        if os.path.isdir(os.path.join(s, app)):
            return os.path.join(s, app), s.endswith("apps-unsupported")
    raise SystemExit("unknown app " + app)


def clean(text):
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1] if "\n" in t else ""
    if t.endswith("```"):
        t = t.rsplit("```", 1)[0]
    return t.strip() + "\n"


async def one(app):
    from app.services.analysis import analysis_engine
    from app.services.ai_service import ai_service
    from app.services.generator import file_generator, LLMDockerTemplate
    src, unsupported = find(app)
    ws = tempfile.mkdtemp(prefix="llm_")
    shutil.copytree(src, ws, dirs_exist_ok=True, ignore=shutil.ignore_patterns("expect.json"))
    findings = analysis_engine.analyze_directory(ws)
    would_use_llm = isinstance(file_generator._get_strategy(findings), LLMDockerTemplate)
    t0 = time.time()
    # Same call the pipeline's LLM fallback makes, forced for every app.
    text = await ai_service.generate_dockerfile(findings)
    meta = {"app": app, "unsupported_stack": unsupported, "language": findings.get("language"),
            "framework": findings.get("framework"), "pipeline_would_use_llm": would_use_llm,
            "seconds": round(time.time() - t0, 1), "generated": bool(text)}
    d = os.path.join(OUT, app)
    os.makedirs(d, exist_ok=True)
    if text:
        with open(os.path.join(d, "Dockerfile"), "w", newline="\n") as f:
            f.write(clean(text))
    with open(os.path.join(d, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
    shutil.rmtree(ws, ignore_errors=True)
    print(meta, flush=True)


async def main():
    apps = sys.argv[1:] or sorted(os.listdir(SRC[0])) + sorted(os.listdir(SRC[1]))
    for a in apps:
        await one(a)
        await asyncio.sleep(4)  # stay under free-tier rate limits

asyncio.run(main())
