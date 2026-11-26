"""LLM Dockerfile ablation: same 19 apps, different model and/or prompt.

Usage (run from the backend/ folder so .env is loaded):
    python ../testbed/llm_ablation.py --provider gemini --prompt v1
    python ../testbed/llm_ablation.py --provider gemini --prompt v2
    python ../testbed/llm_ablation.py --provider groq   --prompt v2      (needs GROQ_API_KEY in .env)

  v1 = the tool's current prompt (file NAMES only).
  v2 = improved prompt: includes the CONTENTS of the small manifest/entry files and
       states the port/host rules. Same model, so v1 vs v2 isolates the prompt.

Writes testbed/llm2/<provider>-<prompt>/<app>/{Dockerfile,meta.json}.
Each provider call has a 90 s timeout (the original run had calls that hung ~10 min).
CI (testbed-llm2.yml) then builds, runs and HTTP-probes every Dockerfile.
"""
import argparse
import asyncio
import json
import os
import shutil
import sys
import tempfile
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "backend"))
os.environ.setdefault("MONGO_URI", "mongodb://localhost:27017")
SRC = [os.path.join(REPO, "testbed", "apps"), os.path.join(REPO, "testbed", "apps-unsupported")]
OUT = os.path.join(REPO, "testbed", "llm2")
MAX_FILE_CHARS = 1500
MAX_FILES = 12


def find(app):
    for s in SRC:
        if os.path.isdir(os.path.join(s, app)):
            return os.path.join(s, app), s.endswith("apps-unsupported")
    raise SystemExit("unknown app " + app)


def file_list(ws):
    out = []
    for root, _, files in os.walk(ws):
        for f in files:
            if f != "expect.json":
                out.append(os.path.relpath(os.path.join(root, f), ws).replace("\\", "/"))
    return sorted(out)[:500]


KNOWLEDGE = """VERIFIED DOCKER KNOWLEDGE BASE (Use these specific tags, avoid generic -slim for Temurin):
- Java (Builder): maven:3-eclipse-temurin-17-alpine, maven:3.8-openjdk-11-slim
- Java (Runtime): eclipse-temurin:17-jre-alpine, eclipse-temurin:11-jre-focal
- Node.js: node:18-alpine, node:20-slim, node:16-bullseye-slim
- Python: python:3.11-slim, python:3.9-alpine, python:3.10-bookworm
- Go: golang:1.21-alpine, golang:1.20-bookworm
- PHP: php:8.2-fpm-alpine, php:8.1-apache"""


def prompt_v1(findings, ws):
    # Identical to AIService.generate_dockerfile in the tool.
    return f"""
        Write a production-ready, highly optimized Dockerfile for the following repository.
        The language was detected as: {findings.get('language')}, Framework: {findings.get('framework')}.

        Project Files:
        {", ".join(file_list(ws))}

        {KNOWLEDGE}

        Output EXACTLY AND ONLY the raw Dockerfile content. NO explanations, NO markdown code blocks, NO backticks.
        """


def prompt_v2(findings, ws):
    files = file_list(ws)
    parts = []
    for rel in files[:MAX_FILES]:
        p = os.path.join(ws, rel)
        try:
            txt = open(p, encoding="utf-8").read()[:MAX_FILE_CHARS]
        except Exception:
            continue
        parts.append(f"--- {rel} ---\n{txt}")
    contents = "\n\n".join(parts)
    return f"""Write a Dockerfile for the repository below. It will be built by `docker build` with the
repository root as the build context, then run as a container and checked with an HTTP GET to "/".

Detected language: {findings.get('language')}, framework: {findings.get('framework')} (detection may be wrong; trust the files).

All files in the repository:
{", ".join(files)}

Contents of the main files:
{contents}

Requirements:
1. The container must start the web application and keep it running in the foreground.
2. Find the port the application listens on in the code above. EXPOSE that port. If the app reads a PORT
   environment variable, set ENV PORT to the same value. The server must listen on 0.0.0.0, not localhost.
3. Install dependencies from the manifest files that actually exist; do not COPY files that are not listed above.
4. Use a current official base image for the language (pick a version compatible with the project files).
   Use a multi-stage build only for compiled languages. For a static site, serve it with nginx.
5. Output EXACTLY AND ONLY the raw Dockerfile content. No explanations, no markdown, no backticks.
"""


PROMPTS = {"v1": prompt_v1, "v2": prompt_v2}


def clean(text):
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1] if "\n" in t else ""
    if t.endswith("```"):
        t = t.rsplit("```", 1)[0]
    return t.strip() + "\n"


def make_provider(name):
    from app.core.config import settings
    if name == "gemini":
        from app.services.ai_providers.gemini_provider import GeminiProvider
        return GeminiProvider(settings.GOOGLE_API_KEY), settings.GEMINI_MODEL
    if name == "groq":
        from app.services.ai_providers.groq_provider import GroqProvider
        p = GroqProvider(settings.GROQ_API_KEY)
        return p, p.model
    if name == "openrouter":
        from app.services.ai_providers.openrouter_provider import OpenRouterProvider
        p = OpenRouterProvider(settings.OPENROUTER_API_KEY)
        return p, p.model
    if name.startswith("bedrock:"):
        model_id = name.split(":", 1)[1]
        return BedrockProvider(model_id), model_id
    raise SystemExit("unknown provider " + name)


class BedrockProvider:
    """Amazon Bedrock via the AWS CLI (no extra Python packages). Uses the profile/region in
    BEDROCK_PROFILE / BEDROCK_REGION (defaults: reportgen / ap-southeast-2)."""

    def __init__(self, model_id):
        self.model_id = model_id
        self.profile = os.environ.get("BEDROCK_PROFILE", "reportgen")
        self.region = os.environ.get("BEDROCK_REGION", "ap-southeast-2")

    def _call(self, prompt):
        import subprocess
        body = {"messages": [{"role": "user", "content": [{"text": prompt}]}]}
        path = os.path.join(tempfile.gettempdir(), "bedrock_msg.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(body["messages"], f)
        aws = r"C:\Program Files\Amazon\AWSCLIV2\aws.exe" if os.name == "nt" and os.path.exists(r"C:\Program Files\Amazon\AWSCLIV2\aws.exe") else "aws"
        r = subprocess.run(
            [aws, "bedrock-runtime", "converse", "--profile", self.profile, "--region", self.region,
             "--model-id", self.model_id, "--messages", "file://" + path.replace("\\", "/"),
             "--inference-config", json.dumps({"maxTokens": 3000, "temperature": 0}),
             "--query", "output.message.content[0].text", "--output", "text"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=85)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip()[:200])
        return r.stdout

    async def generate_dockerfile(self, prompt):
        return await asyncio.to_thread(self._call, prompt)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True)
    ap.add_argument("--prompt", required=True, choices=sorted(PROMPTS))
    ap.add_argument("--apps", default="")
    ap.add_argument("--pause", type=float, default=6.0)
    args = ap.parse_args()

    from app.services.analysis import analysis_engine
    provider, model_name = make_provider(args.provider)
    short = args.provider.split(":", 1)[-1].replace("au.anthropic.", "").replace("apac.amazon.", "").replace("global.amazon.", "")
    short = short.replace(":0", "").replace(".", "-").replace(":", "-")
    cfg = f"{short}-{args.prompt}"
    apps = [a for a in args.apps.split(",") if a] or sorted(os.listdir(SRC[0])) + sorted(os.listdir(SRC[1]))
    for app in apps:
        src, unsupported = find(app)
        ws = tempfile.mkdtemp(prefix="abl_")
        shutil.copytree(src, ws, dirs_exist_ok=True, ignore=shutil.ignore_patterns("expect.json"))
        findings = analysis_engine.analyze_directory(ws)
        prompt = PROMPTS[args.prompt](findings, ws)
        t0 = time.time()
        text, err = None, None
        try:
            text = await asyncio.wait_for(provider.generate_dockerfile(prompt), timeout=90)
        except Exception as e:
            err = type(e).__name__ + ": " + str(e)[:120]
        d = os.path.join(OUT, cfg, app)
        os.makedirs(d, exist_ok=True)
        if text:
            with open(os.path.join(d, "Dockerfile"), "w", newline="\n") as f:
                f.write(clean(text))
        meta = {"app": app, "config": cfg, "provider": args.provider, "model": model_name, "prompt": args.prompt,
                "unsupported_stack": unsupported, "language": findings.get("language"),
                "generated": bool(text), "seconds": round(time.time() - t0, 1), "error": err}
        json.dump(meta, open(os.path.join(d, "meta.json"), "w"), indent=2)
        shutil.rmtree(ws, ignore_errors=True)
        print(cfg, app, "generated" if text else "FAILED " + str(err), flush=True)
        await asyncio.sleep(args.pause)


asyncio.run(main())
