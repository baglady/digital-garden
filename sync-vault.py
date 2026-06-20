"""
Sync public notes from Obsidian vault into Quartz content/.
Run this any time you update the vault: python sync-vault.py
"""
import os, re, shutil

VAULT = os.path.expanduser(r"~\Documents\Obsidian Vault")
CONTENT = os.path.join(os.path.dirname(__file__), "content")

# Tags that are safe to publish
PUBLIC_TAGS = {"music-gear", "shows-touring", "research", "writing-brand"}
# Tags that always make a note private, even if it also has a public tag
PRIVATE_TAGS = {"health", "legal-admin"}
# Types always excluded regardless of tags
PRIVATE_TYPES = {"daily", "imported-pdf"}
# Folders to skip entirely
SKIP_DIRS = {".obsidian", "AutoBackup", "daily notes", "Imported PDFs"}

def read_fm(txt):
    if not txt.startswith("---"): return {}
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    if not m: return {}
    fm = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^(\w[\w-]*):\s*(.*)", line)
        if kv: fm[kv.group(1)] = kv.group(2).strip()
    fm["_tags"] = set(re.findall(r"-\s+([\w-]+)", m.group(1)))
    return fm

# Clear content dir (except .gitkeep)
for item in os.listdir(CONTENT):
    p = os.path.join(CONTENT, item)
    if item == ".gitkeep": continue
    if os.path.isdir(p): shutil.rmtree(p)
    else: os.remove(p)

copied, skipped = [], []
for dp, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
    rel_dir = os.path.relpath(dp, VAULT)
    for fn in files:
        if not fn.lower().endswith(".md"): continue
        full = os.path.join(dp, fn)
        with open(full, "r", encoding="utf-8", errors="ignore") as f:
            txt = f.read()
        fm = read_fm(txt)
        tags = fm.get("_tags", set())
        ntype = fm.get("type", "note")
        # explicit private tag check — always wins
        if tags.intersection(PRIVATE_TAGS):
            skipped.append(fn); continue
        # always publish MOC notes (unless private-tagged above)
        if ntype == "moc":
            pass
        elif ntype in PRIVATE_TYPES:
            skipped.append(fn); continue
        elif not tags.intersection(PUBLIC_TAGS):
            skipped.append(fn); continue
        # destination
        if rel_dir == ".":
            dest_dir = CONTENT
        else:
            dest_dir = os.path.join(CONTENT, rel_dir)
        os.makedirs(dest_dir, exist_ok=True)
        shutil.copy2(full, os.path.join(dest_dir, fn))
        copied.append(os.path.join(rel_dir, fn) if rel_dir != "." else fn)

print(f"Copied {len(copied)} notes to content/")
print(f"Skipped {len(skipped)} private/untagged notes")
if "--verbose" in __import__("sys").argv:
    print("\nCopied:"); [print(" +", f) for f in sorted(copied)]
    print("\nSkipped:"); [print(" -", f) for f in sorted(skipped)]
