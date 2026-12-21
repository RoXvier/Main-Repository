"""Compare two decoded smali trees. Usage: smalidiff.py official_dec mod_dec
Reports files only on one side, and for changed files whether the only difference is an
explicit zero default on a static field ("= 0x0", "= false", "= null" etc.)."""
import pathlib, re, sys
A, B = (pathlib.Path(p) / "smali" for p in sys.argv[1:3])
fa = {p.relative_to(A).as_posix() for p in A.rglob("*.smali")}
fb = {p.relative_to(B).as_posix() for p in B.rglob("*.smali")}
print("files official/mod:", len(fa), len(fb))
print("only official:", sorted(fa - fb)[:20], len(fa - fb))
print("only mod:", sorted(fb - fa)[:20], len(fb - fa))
ZERO = re.compile(r"^(\.field .*?) = (?:0x0[LlSsTtFf]?|0|false|null|0\.0f?|0x0\.0p0f?)\s*$")
def norm(text):
    out = []
    for line in text.splitlines():
        m = ZERO.match(line)
        out.append(m.group(1) if m else line.rstrip())
    return out
same = zero_only = 0; other = []
for n in sorted(fa & fb):
    ta = (A / n).read_bytes(); tb = (B / n).read_bytes()
    if ta == tb:
        same += 1; continue
    if norm(ta.decode("utf-8", "replace")) == norm(tb.decode("utf-8", "replace")):
        zero_only += 1
    else:
        other.append(n)
print("identical:", same, "| zero-default-only differences:", zero_only)
print("other differences:", other[:20], len(other))
