#!/usr/bin/env python3
import json, os, re, shutil, subprocess, sys, time, urllib.request, urllib.error, zipfile
from pathlib import Path

BASE = Path("/workspace/softrank/peptides-bulk/peptidoscolombia.co")
KITS = BASE / "browser-kits"
import fcntl
_lock_file = open(BASE / "_build/publisher.lock", "a+")
try:
    fcntl.flock(_lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    print("Another publisher is already running.", file=sys.stderr)
    sys.exit(75)
JAVA_HOME = "/home/box/sdk/jdk-17.0.21+9"
ENV = os.environ.copy()
ENV["JAVA_HOME"] = JAVA_HOME
ENV["PATH"] = (
    f"{JAVA_HOME}/bin:/home/box/.local/bin:/home/box/mm/root/envs/tools/bin:"
    f"/workspace/tools/flutter/bin:/home/box/dart-sdk/bin:/home/box/.pub-cache/bin:"
    f"/home/box/.cargo/bin:{ENV.get('PATH', '')}"
)
LOG = BASE / "_build/publish.log"

def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def run(cmd, cwd=None, timeout=240, inp=None, extra_env=None):
    e = ENV.copy()
    if extra_env:
        e.update(extra_env)
    p = subprocess.run(cmd, cwd=cwd, env=e, input=inp, capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or "") + ("\n" + p.stderr if p.stderr else "")
    out = re.sub(r"https://[^@\s]+@", "https://***@", out)
    return p.returncode, out.strip()

REPOS = [
    {"key": "A", "name": "vial-aliquot-planner", "homepage": "https://www.peptidoscolombia.co/", "desc": "Offline laboratory vial reconstitution, micro-aliquot splitting, and serial dilution planner (Node.js, Python, Go).", "tag": "v1.0.0"},
    {"key": "B", "name": "lyophilized-stability-desk", "homepage": "https://www.peptidoscolombia.co/", "desc": "Offline laboratory 2-8 C reagent stability estimator and thermal excursion checker (web, Firefox, Android)."},
    {"key": "C", "name": "coa-purity-auditor", "homepage": "https://www.peptidoscolombia.co/lab-tests-coa-results/", "desc": "Offline laboratory COA HPLC purity, MS mass-error (Da/ppm), and net-content auditor (Rust, Dart, VS Code)."},
    {"key": "D", "name": "vial-lot-budgeter", "homepage": "https://www.peptidoscolombia.co/bulk-discounts/", "desc": "Offline laboratory vial procurement and tiered volume discount calculator (PHP, Ruby, Docker, Edge).", "tag": "v1.0.0"},
    {"key": "E", "name": "cuaderno-lotes-laboratorio-andes", "homepage": "https://www.peptidoscolombia.co/", "desc": "Bilingual offline browser notebook for receiving laboratory sample lots and tracking inventory and expiry dates."},
]

# 1. Clean build artifacts, init git repos, create SourceForge zip
for r in REPOS:
    rdir = BASE / r["name"]
    for d in ["packages/crates/target", "packages/pypi/dist", "packages/pypi/build", "packages/pub/.dart_tool", "app/build", "app/.dart_tool", "app/.flutter-plugins-dependencies"]:
        p = rdir / d
        if p.exists():
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    if not (rdir / ".git").exists():
        run(["git", "init", "-b", "main"], cwd=rdir)
    run(["git", "add", "-A"], cwd=rdir)
    run(["git", "-c", "user.name=NBK Devs", "-c", "user.email=nbkdevs@gmail.com", "commit", "-m", f"Initial release of {r['name']} v1.0.0"], cwd=rdir)

# Build SourceForge zip for Tool D
d_dir = BASE / "vial-lot-budgeter"
sf_zip = KITS / "vial-lot-budgeter-1.0.0.zip"
sf_readme = (KITS / "README-sourceforge.md").read_text(encoding="utf-8")
_, ls_files = run(["git", "ls-files"], cwd=d_dir)
with zipfile.ZipFile(sf_zip, "w", zipfile.ZIP_DEFLATED) as z:
    for rel in ls_files.splitlines():
        rel = rel.strip()
        if not rel:
            continue
        if rel == "README.md":
            z.writestr("vial-lot-budgeter-1.0.0/README.md", sf_readme)
        else:
            z.write(d_dir / rel, f"vial-lot-budgeter-1.0.0/{rel}")
log(f"Prepared 5 git repos and SourceForge zip ({sf_zip.stat().st_size} bytes)")

if "--prep-only" in sys.argv:
    sys.exit(0)

# 2. Wait for 50-minute START OFFSET
passed_epoch = int((BASE / "_build/builds_passed_epoch.txt").read_text().strip())
start_epoch = passed_epoch + 3000
wait_s = start_epoch - int(time.time())
if wait_s > 0:
    log(f"Waiting {wait_s}s until 50-min START OFFSET ({time.strftime('%H:%M:%S %Z', time.localtime(start_epoch))})...")
    time.sleep(wait_s)

tok = os.environ["GITHUB_TOKEN"]
gh_headers = {"Authorization": f"token {tok}", "Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "nbkdevs-publisher"}
report = {"github": {}, "cli": {}, "derived": {}}

def push_github(r):
    name = r["name"]
    rdir = BASE / name
    try:
        urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/nbkdevs/{name}", headers=gh_headers), timeout=20)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    else:
        raise RuntimeError(f"Repository nbkdevs/{name} already exists; refusing to overwrite it")
    if name == "lab-reagent-qa-skill":
        raise RuntimeError("Reserved repository")
    exists = False
    if not exists:
        req = urllib.request.Request(
            "https://api.github.com/user/repos",
            data=json.dumps({"name": name, "description": r["desc"], "homepage": r["homepage"], "private": False}).encode(),
            headers=gh_headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            resp.read()
    remote = f"https://nbkdevs:{tok}@github.com/nbkdevs/{name}.git"
    run(["git", "remote", "remove", "origin"], cwd=rdir)
    run(["git", "remote", "add", "origin", remote], cwd=rdir)
    rc, out = run(["git", "push", "-u", "origin", "main"], cwd=rdir)
    if rc == 0 and r.get("tag"):
        run(["git", "tag", "-f", r["tag"]], cwd=rdir)
        run(["git", "push", "origin", r["tag"]], cwd=rdir)
    # Clean token from remote url
    run(["git", "remote", "set-url", "origin", f"https://github.com/nbkdevs/{name}.git"], cwd=rdir)
    report["github"][name] = {"ok": rc == 0, "url": f"https://github.com/nbkdevs/{name}", "out": out[-300:]}
    log(f"GitHub {name}: ok={rc == 0}")

def save_report():
    (BASE / "publish-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))

# --- TOOL A (+50 min) ---
try:
    push_github(REPOS[0])
except Exception as e:
    report["github"]["vial-aliquot-planner"] = {"ok": False, "url": "https://github.com/nbkdevs/vial-aliquot-planner", "out": str(e)}
    log(f"GitHub A err: {e}")

# npm
npm_dir = BASE / "vial-aliquot-planner/packages/npm"
rc, out = run(["npm", "publish", "--access", "public", f"--//registry.npmjs.org/:_authToken={os.environ['NPM_TOKEN']}"], cwd=npm_dir)
report["cli"]["npm"] = {"ok": rc == 0, "url": "https://www.npmjs.com/package/vial-aliquot-planner", "out": out[-300:]}
log(f"npm: ok={rc == 0}")

# PyPI
py_dir = BASE / "vial-aliquot-planner/packages/pypi"
rc_b, out_b = run(["python3", "-m", "build"], cwd=py_dir)
if rc_b == 0:
    rc, out = run(["python3", "-m", "twine", "upload", "--non-interactive"] + [str(x) for x in sorted((py_dir / "dist").iterdir())], cwd=py_dir, extra_env={"TWINE_USERNAME": "__token__", "TWINE_PASSWORD": os.environ["PYPI_TOKEN"]})
else:
    rc, out = rc_b, out_b
report["cli"]["pypi"] = {"ok": rc == 0, "url": "https://pypi.org/project/vial-aliquot-planner/", "out": out[-300:]}
log(f"PyPI: ok={rc == 0}")

# Go Packages proxy trigger
rc, out = run(["go", "list", "-m", "github.com/nbkdevs/vial-aliquot-planner@v1.0.0"], cwd="/tmp", extra_env={"GOPROXY": "https://proxy.golang.org,direct"})
report["cli"]["go"] = {"ok": rc == 0, "url": "https://pkg.go.dev/github.com/nbkdevs/vial-aliquot-planner", "out": out[-300:]}
log(f"Go proxy: ok={rc == 0}")
save_report()

# Space >= 5 min before Repo B
time.sleep(310)

# --- TOOL B (+55 min) ---
try:
    push_github(REPOS[1])
except Exception as e:
    report["github"]["lyophilized-stability-desk"] = {"ok": False, "url": "https://github.com/nbkdevs/lyophilized-stability-desk", "out": str(e)}
    log(f"GitHub B err: {e}")

try:
    from huggingface_hub import HfApi
    hf_dir = BASE / "lyophilized-stability-desk/space"
    api = HfApi(token=os.environ["HF_TOKEN"])
    repo_id = "iamnazzal/lyophilized-stability-desk"
    api.create_repo(repo_id=repo_id, repo_type="space", space_sdk="static", exist_ok=True, private=False)
    api.upload_folder(folder_path=str(hf_dir), repo_id=repo_id, repo_type="space", commit_message="Initial release of lyophilized-stability-desk")
    report["cli"]["hf"] = {"ok": True, "url": f"https://huggingface.co/spaces/{repo_id}"}
    log("HF Space: ok=True")
except Exception as e:
    report["cli"]["hf"] = {"ok": False, "url": "https://huggingface.co/spaces/iamnazzal/lyophilized-stability-desk", "out": str(e)[-300:]}
    log(f"HF Space err: {e}")
save_report()

# Space >= 5 min before Repo C
time.sleep(310)

# --- TOOL C (+60 min) ---
try:
    push_github(REPOS[2])
except Exception as e:
    report["github"]["coa-purity-auditor"] = {"ok": False, "url": "https://github.com/nbkdevs/coa-purity-auditor", "out": str(e)}
    log(f"GitHub C err: {e}")

# crates.io
rc, out = run(["cargo", "publish", "--token", os.environ["CARGO_REGISTRY_TOKEN"], "--allow-dirty"], cwd=BASE / "coa-purity-auditor/packages/crates")
report["cli"]["crates"] = {"ok": rc == 0, "url": "https://crates.io/crates/coa-purity-auditor", "out": out[-300:]}
log(f"crates.io: ok={rc == 0}")

# pub.dev
rc, out = run(["dart", "pub", "publish", "--force"], cwd=BASE / "coa-purity-auditor/packages/pub")
report["cli"]["pub"] = {"ok": rc == 0, "url": "https://pub.dev/packages/coa_purity_auditor", "out": out[-300:]}
log(f"pub.dev: ok={rc == 0}")
save_report()

# Space >= 5 min before Repo D
time.sleep(310)

# --- TOOL D (+65 min) ---
try:
    push_github(REPOS[3])
except Exception as e:
    report["github"]["vial-lot-budgeter"] = {"ok": False, "url": "https://github.com/nbkdevs/vial-lot-budgeter", "out": str(e)}
    log(f"GitHub D err: {e}")

# RubyGems
gdir = BASE / "vial-lot-budgeter/packages/rubygems"
for old in gdir.glob("*.gem"):
    old.unlink()
rc_b, out_b = run(["gem", "build", "vial_lot_budgeter.gemspec"], cwd=gdir)
if rc_b == 0:
    gem_file = str(next(gdir.glob("*.gem")))
    rc, out = run(["gem", "push", gem_file], cwd=gdir, timeout=60, inp="\n")
    Path(gem_file).unlink(missing_ok=True)
else:
    rc, out = rc_b, out_b
report["cli"]["rubygems"] = {"ok": rc == 0, "url": "https://rubygems.org/gems/vial_lot_budgeter", "out": out[-300:]}
log(f"RubyGems: ok={rc == 0}")

# Docker Hub via ocipush + README PATCH
ddir = BASE / "vial-lot-budgeter/packages/docker"
oci_cmd = [
    "/workspace/softrank/tools/ocipush/ocipush",
    "-base", "node:22-alpine",
    "-dir", str(ddir),
    "-dest", "iamnazzal/vial-lot-budgeter",
    "-tags", "1.0.0,latest",
    "-cmd", "node /app/server.js",
    "-user", "node",
    "-port", "8080/tcp",
    "-env", "NODE_ENV=production;PORT=8080",
    "-labels", "org.opencontainers.image.title=vial-lot-budgeter;org.opencontainers.image.source=https://github.com/nbkdevs/vial-lot-budgeter;org.opencontainers.image.url=https://www.peptidoscolombia.co/bulk-discounts/;org.opencontainers.image.licenses=MIT",
]
rc, out = run(oci_cmd, cwd=BASE, timeout=240, extra_env={"DOCKERHUB_USER": "iamnazzal"})
readme_http = None
if rc == 0:
    try:
        readme_txt = (ddir / "README.md").read_text(encoding="utf-8")
        lreq = urllib.request.Request(
            "https://hub.docker.com/v2/users/login/",
            data=json.dumps({"username": "iamnazzal", "password": os.environ["DOCKERHUB_TOKEN"]}).encode(),
            headers={"Content-Type": "application/json"}, method="POST"
        )
        with urllib.request.urlopen(lreq, timeout=30) as resp:
            jwt = json.loads(resp.read().decode())["token"]
        preq = urllib.request.Request(
            "https://hub.docker.com/v2/repositories/iamnazzal/vial-lot-budgeter/",
            data=json.dumps({"description": "Offline laboratory vial lot procurement and tiered volume discount calculator", "full_description": readme_txt}).encode(),
            headers={"Content-Type": "application/json", "Authorization": f"JWT {jwt}"}, method="PATCH"
        )
        with urllib.request.urlopen(preq, timeout=30) as resp:
            readme_http = resp.status
    except Exception as e:
        readme_http = f"ERR:{e}"
report["cli"]["docker"] = {"ok": rc == 0, "url": "https://hub.docker.com/r/iamnazzal/vial-lot-budgeter", "readme_http": readme_http, "out": out[-300:]}
log(f"Docker Hub: ok={rc == 0} readme={readme_http}")
save_report()

# Space >= 5 min before Repo E
time.sleep(310)

# --- TOOL E (+70 min): GitHub Pages ---
E_NAME = "cuaderno-lotes-laboratorio-andes"
E_URL = "https://nbkdevs.github.io/" + E_NAME + "/"
try:
    push_github(REPOS[4])
    if not report["github"][E_NAME]["ok"]:
        raise RuntimeError("Tool E GitHub push failed")
    req = urllib.request.Request(
        "https://api.github.com/repos/nbkdevs/" + E_NAME + "/pages",
        data=json.dumps({"build_type": "legacy", "source": {"branch": "main", "path": "/"}}).encode(),
        headers=gh_headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        pages_status = resp.status
    live = False
    for attempt in range(12):
        time.sleep(10)
        try:
            with urllib.request.urlopen(E_URL, timeout=20) as resp:
                if resp.status == 200 and 'href="https://www.peptidoscolombia.co/"' in resp.read().decode("utf-8", "replace"):
                    live = True
                    break
        except Exception:
            pass
    report["cli"]["github_pages"] = {"ok": True, "url": E_URL, "live": live}
    log(f"GitHub Pages: enabled={pages_status} live={live}")
except Exception as e:
    report["github"].setdefault(E_NAME, {"ok": False, "url": "https://github.com/nbkdevs/" + E_NAME, "out": str(e)})
    report["cli"]["github_pages"] = {"ok": False, "url": E_URL, "out": str(e)}
    log(f"GitHub Pages err: {e}")

report["derived"] = {
    "jsdelivr": "https://www.jsdelivr.com/package/npm/vial-aliquot-planner",
    "unpkg": "https://unpkg.com/browse/vial-aliquot-planner/",
    "docs_rs": "https://docs.rs/coa-purity-auditor",
    "rubydoc": "https://www.rubydoc.info/gems/vial_lot_budgeter",
}
save_report()
log("ALL CLI PUBLISHING COMPLETE!")
