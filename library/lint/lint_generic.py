"""Generic prompt lint (no name lists in repo). Usage: python3 lint_generic.py prompt.txt [--names PATH]"""
import re, sys


def lint(text, names=None):
    out = []

    def chk(name, ok, hint=""):
        out.append(("PASS" if ok else "FAIL", name, hint))

    chk("L1 length<=12000", len(text) <= 12000, f"len={len(text)}")
    chk("L2 a LOCK in first 3000", bool(re.search(r"LOCK|RULE FIRST", text[:3000])))
    toks = re.findall(r"<<<([^>]+)>>>", text)
    decl = {m.group(1) for ln in text.splitlines() for m in [re.match(r"\s*<<<([^>]+)>>>", ln)] if m}
    chk("L3 every token declared", set(toks) <= decl, str(sorted(set(toks) - decl)))
    chk("L5 no raw @Image/@Video", not re.search(r"@\s?(Image|Video)\s?\d", text))
    chk("L11 no text/watermark", bool(re.search(r"no text|watermark", text, re.I)))
    if names:
        hits = sorted({m.group(0) for m in re.finditer(names, text)})
        chk("X2 no protected names", not hits, f"{len(hits)} hit(s)")
    return out


if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf-8").read()
    names = None
    if "--names" in sys.argv:
        names = open(sys.argv[sys.argv.index("--names") + 1], encoding="utf-8").read().strip()
    res = lint(t, names)
    for s, n, h in res:
        print(f"{s:4} {n} {h}")
    sys.exit(1 if any(s == "FAIL" for s, _, _ in res) else 0)
