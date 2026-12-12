#!/usr/bin/env python3
"""Turns a copy of enhanced-8 into a Samsung-palette test build.

Usage: patch.py <pristine enhanced-8 dir> <working project dir> <A|B|F> <versionCode>

Only SamsungMonetPalette.refresh changes (plus the version strings):
  A  test: as the official v3.1.3 does: if Samsung's Google-palette layer is on, switch it off, then switch it on.
  B  test: if the layer is on, switch it off and leave it off.
  F  the withdrawn 3.1.3-enhanced.9 (versionCode 60): behaves as enhanced.8 (never switches the layer off);
     only if the layer is off although it was recorded as originally on (test B left it so), switch it back on.
     Superseded by enhanced.8 with versionCode 61, which is the original .8 code.

Result of A and B on a Galaxy running One UI (reported by the owner, 2026-12-10): A changed nothing; with B
the colours that home-screen widgets and FlClash read fell back to the default while Google apps kept the
ColorBlendr colours. So those colours (android:color/system_accent*/system_neutral*) come only from Samsung's
layer and cannot be set without root.
Every file is read from the pristine tree and written to the working tree; each anchor must match once.
"""
import pathlib
import sys

OVERLAY = "android:SemWT_G_MonetPalette"
INVOKE = "    invoke-interface {p1, v2}, Lkotlin/jvm/functions/Function1;->invoke(Ljava/lang/Object;)Ljava/lang/Object;\n\n"


def read(path):
    return path.read_bytes().decode("utf-8")


def write(path, text):
    path.write_bytes(text.encode("utf-8"))


def replace_once(text, old, new, what):
    if text.count(old) != 1:
        raise SystemExit(f"{what}: anchor matched {text.count(old)} times, expected 1")
    return text.replace(old, new)


def main():
    pristine, working = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    variant, version_code = sys.argv[3], int(sys.argv[4])
    if variant not in ("A", "B", "F"):
        raise SystemExit("variant must be A, B or F")

    relative = "smali/classes27/com/drdisagree/colorblendr/utils/manager/backend/SamsungMonetPalette.smali"
    text = read(pristine / relative)
    start = text.index(".method public final refresh(Lkotlin/jvm/functions/Function1;)Z")
    end = text.index(".end method", start)
    method = text[start:end]
    if ":cond_2" in method or "cmd overlay disable" in method or "cmd overlay enable" in method:
        raise SystemExit("refresh() is not the enhanced-8 method this script was written for")
    old_tail = "    .line 21\n    :cond_1\n    const/4 v2, 0x1\n\n    return v2\n"
    if variant == "F":
        utilities = "Lcom/drdisagree/colorblendr/data/common/Utilities;"
        new_tail = (
            "    .line 21\n    :cond_1\n"
            "    if-nez v1, :cond_2\n\n"
            f"    sget-object v2, {utilities}->INSTANCE:{utilities}\n\n"
            f"    invoke-virtual {{v2}}, {utilities}->getSamsungPaletteOriginalState()Ljava/lang/Boolean;\n\n"
            "    move-result-object v2\n\n"
            "    if-eqz v2, :cond_2\n\n"
            "    invoke-virtual {v2}, Ljava/lang/Boolean;->booleanValue()Z\n\n"
            "    move-result v2\n\n"
            "    if-eqz v2, :cond_2\n\n"
            f"    const-string v2, \"cmd overlay enable {OVERLAY}\"\n\n" + INVOKE +
            "    :cond_2\n"
        )
    else:
        new_tail = (
            "    .line 21\n    :cond_1\n"
            "    if-eqz v1, :cond_2\n\n"
            f"    const-string v2, \"cmd overlay disable {OVERLAY}\"\n\n" + INVOKE +
            "    :cond_2\n"
        )
    if variant == "A":
        new_tail += f"    const-string v2, \"cmd overlay enable {OVERLAY}\"\n\n" + INVOKE
    new_tail += "    const/4 v2, 0x1\n\n    return v2\n"
    method = replace_once(method, old_tail, new_tail, "refresh() tail")
    write(working / relative, text[:start] + method + text[end:])
    print("patched", relative, "variant", variant)

    old_name = "3.1.3-enhanced.8"
    new_name = "3.1.3-enhanced.9" if variant == "F" else f"3.1.3-enhanced.9-test{variant}"
    for relative in (
        "AndroidManifest.xml",
        "smali/classes18/com/drdisagree/colorblendr/BuildConfig.smali",
        "smali/classes18/com/drdisagree/colorblendr/ui/compose/screens/about/AboutScreenKt.smali",
        "smali/classes27/com/drdisagree/colorblendr/utils/app/CrashLogger.smali",
    ):
        text = replace_once(read(pristine / relative), old_name, new_name, f"{relative}: version name")
        if relative == "AndroidManifest.xml":
            text = replace_once(text, 'android:versionCode="58"', f'android:versionCode="{version_code}"', "versionCode")
        write(working / relative, text)
        print("patched", relative)


if __name__ == "__main__":
    main()
