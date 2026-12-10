#!/usr/bin/env python3
"""Makes FlClash take its theme seeds from the Android 14+ role colours.

Usage: patch.py <pristine decoded APK dir> <working copy of it> <helper smali dir>

<helper smali dir> is the smali/ folder next to this script (or what build-helper.sh prints).

<pristine decoded APK dir> is `APKEditor d -t raw` of the official FlClash APK. The colour plugin is
obfuscated, so it is found by content: the one class that answers "getCorePalette" and builds a
65-entry int array from Resources.getColor. One call to flclashmod.RoleSeeds.apply is inserted between
building that array and handing it to Flutter. Stops if anything is not exactly as expected.
"""
import pathlib
import re
import shutil
import sys

HELPER = "Lflclashmod/RoleSeeds;"
GET_COLOR = "Landroid/content/res/Resources;->getColor(ILandroid/content/res/Resources$Theme;)I"
ACCENT1_600, ACCENT1_200 = "0x106003f", "0x106003b"


def main():
    pristine, working, helper = (pathlib.Path(p) for p in sys.argv[1:4])
    smali = pristine / "smali"
    hits = [p for p in smali.rglob("*.smali") if '"getCorePalette"' in p.read_text(encoding="utf-8", errors="replace")]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one class answering getCorePalette, found {len(hits)}")
    path = hits[0]
    text = path.read_bytes().decode("utf-8")
    if HELPER in text:
        raise SystemExit("already patched")

    array = re.search(r"    filled-new-array/range \{(v\d+) \.\. (v\d+)\}, \[I\n(?:\n|    \.line \d+\n)*    move-result-object (v\d+)\n", text)
    if not array or len(re.findall(r"filled-new-array/range", text)) != 1:
        raise SystemExit("palette array not found exactly once")
    first, last, target = array.group(1), array.group(2), array.group(3)
    if int(last[1:]) - int(first[1:]) + 1 != 65:
        raise SystemExit("palette array does not have 65 entries")

    # The 65 colours are read in order into first..last; entries 4 and 8 must be the two seeds.
    body = text[:array.start()]
    reads = re.findall(r"    const (v\d+), (0x[0-9a-f]+)\n(?:\n|    \.line \d+\n)*    invoke-virtual \{(v\d+), \1, (v\d+)\}, "
                       + re.escape(GET_COLOR) + r"\n(?:\n|    \.line \d+\n)*    move-result (v\d+)\n", body)
    if len(reads) != 65:
        raise SystemExit(f"expected 65 colour reads before the array, found {len(reads)}")
    resources = {r[2] for r in reads}
    if len(resources) != 1:
        raise SystemExit("colour reads do not share one Resources register")
    resources = resources.pop()
    destinations = [r[4] for r in reads]
    if destinations != [f"v{int(first[1:]) + i}" for i in range(65)]:
        raise SystemExit("colour reads are not stored in array order")
    if reads[4][1] != ACCENT1_600 or reads[8][1] != ACCENT1_200:
        raise SystemExit("entries 4 and 8 are not system_accent1_600 / system_accent1_200")
    scratch = reads[0][0]  # the register that held the resource ids; free once the reads are done
    if scratch in (resources, target) or int(scratch[1:]) > 15 or int(resources[1:]) > 15:
        raise SystemExit("registers do not allow the inserted call")
    if target != resources:
        raise SystemExit("unexpected: array is not stored over the Resources register")

    replacement = (
        f"    filled-new-array/range {{{first} .. {last}}}, [I\n\n"
        f"    move-result-object {scratch}\n\n"
        f"    invoke-static {{{resources}, {scratch}}}, {HELPER}->apply(Landroid/content/res/Resources;[I)[I\n\n"
        f"    move-result-object {target}\n"
    )
    patched = text[:array.start()] + replacement + text[array.end():]
    relative = path.relative_to(pristine)
    (working / relative).write_bytes(patched.encode("utf-8"))
    print(f"patched {relative}: seeds at entries 4 and 8, Resources in {resources}, array via {scratch} -> {target}")

    produced = sorted(helper.rglob("flclashmod/RoleSeeds.smali"))
    if len(produced) != 1:
        raise SystemExit("helper smali not found exactly once")
    destination = working / relative.parent / "flclashmod"   # same dex as the plugin class
    destination.mkdir(exist_ok=True)
    shutil.copyfile(produced[0], destination / "RoleSeeds.smali")
    print(f"copied RoleSeeds.smali into {destination.relative_to(working)}")


if __name__ == "__main__":
    main()
