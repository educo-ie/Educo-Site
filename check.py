"""Link checker. Run: python check.py
Checks every page: local links, images, anchors and PDFs must exist. Lists external links to test by hand.
Exit code 1 if anything local is broken."""
import glob, os, re, sys
bad=[]; ext=set(); todo=0
pages=sorted(glob.glob("*.html"))
ids={p:set(re.findall(r'id="([^"]+)"',open(p,encoding="utf-8").read())) for p in pages}
for p in pages:
    h=open(p,encoding="utf-8").read()
    todo+=h.count('class="todo"')
    for kind,u in re.findall(r'(href|src)="([^"]+)"',h):
        if u.startswith(("mailto:","tel:","javascript:","data:")) or u=="#": continue
        if u.startswith(("http://","https://")): ext.add(u); continue
        path,_,frag=u.partition("#")
        path=path or p
        if not os.path.exists(path): bad.append(f"{p}: missing file {u}"); continue
        if frag and path.endswith(".html") and frag not in ids.get(path,set()): bad.append(f"{p}: missing anchor {u}")
for b in bad: print("BROKEN",b)
print(f"{len(pages)} pages checked. {len(bad)} broken local links. {todo} yellow notes still open.")
print("External links to open by hand:")
for u in sorted(ext):
    if "fonts.g" not in u: print("  ",u)
sys.exit(1 if bad else 0)
