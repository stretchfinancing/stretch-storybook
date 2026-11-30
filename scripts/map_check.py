"""Check MAP.md against the repo. Run from the repo root: python scripts/map_check.py
A backticked path must exist, or (for a bare name like `config.py`) some tracked file must have that name.
Not checked: the "Not in this repo" section, anything followed by "(box only)" / "(org only)",
~/ and absolute paths, URLs, globs, and dotted setting names like `agents.defaults.model`."""
import pathlib, re, subprocess, sys

EXT = ("py js jsx ts tsx mjs cjs json yaml yml toml ini cfg env md txt sh ps1 sql php html css scss "
       "xml cls trigger cmp page go rb java kt cs swift tf hcl lock conf service csv").split()
tracked = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
names = {p.rsplit("/", 1)[-1] for p in tracked}
dirs = {p.rsplit("/", i)[0] + "/" for p in tracked for i in range(1, p.count("/") + 1)}
bad, skip = [], False
for n, line in enumerate(pathlib.Path("MAP.md").read_text(encoding="utf-8").splitlines(), 1):
    if line.startswith("#"):
        skip = "not in this repo" in line.lower()
    if skip:
        continue
    for tok in re.findall(r"`([^`\s]+)`", line):
        t = tok.rstrip("/")
        if not ("/" in tok or t.rsplit(".", 1)[-1].lower() in EXT and "." in t):
            continue  # a setting, command or symbol, not a path
        if tok.startswith(("~", "/", "http", ".", "-")) or any(c in tok for c in "*<>{}$"):
            continue
        if re.match(r"\s*\((box|org) only\)", line.split(f"`{tok}`", 1)[1]):
            continue
        if pathlib.Path(t).exists() or t in names or t + "/" in dirs or any(d.endswith("/" + t + "/") for d in dirs):
            continue
        bad.append(f"MAP.md:{n}: `{tok}` is not in this repo (fix the path, mark it (box only), "
                   "or move the row to 'Not in this repo')")
print("\n".join(bad) or "ok: every path in MAP.md is in the repo")
sys.exit(1 if bad else 0)
