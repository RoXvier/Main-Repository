import sys
a, b = (open(p).read().split(":", 1)[-1].split() for p in sys.argv[1:3])
print("lengths", len(a), len(b), "| differing indexes:", [i for i, (x, y) in enumerate(zip(a, b)) if x != y])
