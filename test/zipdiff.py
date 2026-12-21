"""Compare the entries of two APKs by name and CRC. Usage: zipdiff.py official.apk mod.apk"""
import sys, zipfile
a, b = (zipfile.ZipFile(p) for p in sys.argv[1:3])
ea = {i.filename: (i.CRC, i.file_size) for i in a.infolist()}
eb = {i.filename: (i.CRC, i.file_size) for i in b.infolist()}
only_a = sorted(set(ea) - set(eb)); only_b = sorted(set(eb) - set(ea))
changed = sorted(n for n in set(ea) & set(eb) if ea[n] != eb[n])
print("entries official/mod:", len(ea), len(eb))
print("only in official:", only_a[:20], len(only_a))
print("only in mod:", only_b[:20], len(only_b))
print("changed:", changed[:20], len(changed))
