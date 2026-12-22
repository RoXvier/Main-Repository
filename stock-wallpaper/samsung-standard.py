#!/usr/bin/env python3
"""Makes the Samsung path use the original colour algorithm (3.1.3-enhanced.9).

Usage: samsung-standard.py <enhanced project> <directory printed by dexify.sh>

decodeAndExtract and readReportedColors in WallpaperColorUtil become calls to StockWallpaperColors;
extractSamsungColors goes away. Where the picture is read from is not touched.
"""
import pathlib
import re
import sys

PKG = "com/drdisagree/colorblendr/utils/wallpaper"
HELPER = f"L{PKG}/StockWallpaperColors;"
project, produced = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
folder = project / "smali/classes18" / PKG
target = folder / "WallpaperColorUtil.smali"
raw = target.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")


def body(name, descriptor, call):
    return (f".method private final {name}({descriptor})Ljava/util/ArrayList;\n    .locals 1\n\n"
            f"    invoke-static {{p1}}, {HELPER}->{call}({descriptor})Ljava/util/ArrayList;\n\n"
            "    move-result-object v0\n\n    return-object v0\n.end method\n")


def replace(name, descriptor, new):
    global text
    pattern = re.compile(r"\.method private final " + re.escape(f"{name}({descriptor})") + r".*?\n\.end method\n", re.S)
    text, count = pattern.subn(lambda _: new, text)
    if count != 1:
        raise SystemExit(f"{name}: found {count} times")


replace("decodeAndExtract", "Landroid/os/ParcelFileDescriptor;", body("decodeAndExtract", "Landroid/os/ParcelFileDescriptor;", "fromImage"))
replace("readReportedColors", "Landroid/app/WallpaperManager;", body("readReportedColors", "Landroid/app/WallpaperManager;", "reported"))
replace("extractSamsungColors", "Landroid/graphics/Bitmap;", "")
if "extractSamsungColors(" in text or "WallpaperCandidateSelector;->" in text:
    raise SystemExit("old extraction still referenced")
target.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))
(folder / "StockWallpaperColors.smali").write_bytes((produced / "classes" / PKG / "StockWallpaperColors.smali").read_bytes())
print("patched")
