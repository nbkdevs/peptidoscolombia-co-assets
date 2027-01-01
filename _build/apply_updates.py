from pathlib import Path
import re
BASE=Path("/workspace/softrank/peptides-bulk/peptidoscolombia.co")
p=BASE/"_build/publish_peptidoscolombia.py"
s=p.read_text()
new="cuaderno-lotes-laboratorio-andes"
s=s.replace("lab-reagent-qa-skill",new)
s=s.replace("Structured SKILL.md for incoming laboratory reagent QA, 2-8 C cold-chain checks, and COA verification.","Bilingual offline browser notebook for receiving laboratory sample lots and tracking inventory and expiry dates.")
lock='''import fcntl
_lock_file = open(BASE / "_build/publisher.lock", "a+")
try:
    fcntl.flock(_lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    print("Another publisher is already running.", file=sys.stderr)
    sys.exit(75)
'''
s=s.replace('KITS = BASE / "browser-kits"\n','KITS = BASE / "browser-kits"\n'+lock,1)
a=s.index("    exists = False\n")
b=s.index("    if not exists:\n",a)
s=s[:a]+'''    try:
        urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/nbkdevs/{name}", headers=gh_headers), timeout=20)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    else:
        raise RuntimeError(f"Repository nbkdevs/{name} already exists; refusing to overwrite it")
    if name == "lab-reagent-qa-skill":
        raise RuntimeError("Reserved repository")
    exists = False
'''+s[b:]
lines=s.splitlines()
for i,l in enumerate(lines):
 if '"python3", "-m", "twine"' in l:
  lines[i]='    rc, out = run(["python3", "-m", "twine", "upload", "--non-interactive"] + [str(x) for x in sorted((py_dir / "dist").iterdir())], cwd=py_dir, extra_env={"TWINE_USERNAME": "__token__", "TWINE_PASSWORD": os.environ["PYPI_TOKEN"]})'
s="\n".join(lines)+"\n"
a=s.index("# --- TOOL E")
s=s[:a]+'''# --- TOOL E (+70 min): GitHub Pages ---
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
'''
compile(s,str(p),"exec")
p.write_text(s)

changes = {
"vial-aliquot-planner/README.md": ("research peptides Colombia", "documented research peptides in Colombia"),
"vial-aliquot-planner/packages/npm/README.md": ("research peptides Colombia", "Péptidos Colombia's catalog of research compounds"),
"vial-aliquot-planner/packages/pypi/README.md": ("research peptides Colombia", "research peptide supplier in Colombia"),
"lyophilized-stability-desk/README.md": ("research peptides Colombia", "Péptidos Colombia"),
"lyophilized-stability-desk/space/README.md": ("research peptides Colombia", "cold-stored research peptides in Colombia"),
"coa-purity-auditor/README.md": ("peptide COA lab results", "Péptidos Colombia's certificates of analysis"),
"coa-purity-auditor/extensions/vscode/README.md": ("peptide COA lab results", "published peptide certificates of analysis"),
"coa-purity-auditor/packages/pub/README.md": ("peptide COA lab results", "HPLC and mass-spectrometry reports for peptide batches"),
"vial-lot-budgeter/README.md": ("bulk research vial discounts", "Péptidos Colombia's bulk ordering information"),
"vial-lot-budgeter/packages/rubygems/README.md": ("bulk research vial discounts", "quantity-based pricing for research vials"),
"browser-kits/README-sourceforge.md": ("bulk research vial discounts", "Péptidos Colombia's volume pricing"),
}
for f,(a,b) in changes.items():
 q=BASE/f; t=q.read_text()
 assert "["+a+"]" in t,(f,a)
 q.write_text(t.replace("["+a+"]","["+b+"]"))
q=BASE/"vial-aliquot-planner/README.md"
q.write_text(q.read_text().replace("\n## License",f"- Laboratory lot notebook: [Cuaderno de Lotes de Laboratorio](https://nbkdevs.github.io/{new}/)\n\n## License"))
print("patched")
