#!/usr/bin/env python3
"""Writes the test stand-ins for one FlClash release.

Usage: gen_shadows.py <decoded APK dir> <output dir>

The colour plugin and the three Flutter classes it touches are obfuscated and renamed in every release.
This finds their names in the plugin's smali (the class answering "getCorePalette") and writes:
  <output dir>/shadow/*.java   reduced stand-ins for MethodCall, Result and FlutterPluginBinding
  <output dir>/names.properties  the names PluginTest needs
Stops if the plugin does not look as expected. Used on a computer only; nothing here is packaged.
"""
import pathlib
import re
import sys


def one(pattern, text, what):
    found = sorted(set(re.findall(pattern, text)))
    if len(found) != 1:
        raise SystemExit(f"{what}: expected one match, found {found}")
    return found[0]


def main():
    decoded, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    hits = [p for p in (decoded / "smali").rglob("*.smali") if '"getCorePalette"' in p.read_text(encoding="utf-8", errors="replace")]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one class answering getCorePalette, found {len(hits)}")
    text = hits[0].read_text(encoding="utf-8")
    plugin = re.match(r"\.class public final L([\w/$]+);", text).group(1)
    if "/" in plugin:
        raise SystemExit("plugin class is not in the default package; adapt the stand-ins by hand")

    methods = re.findall(r"^\.method public final (\w+)\(L(\w+);L(\w+);\)V\n(.*?)^\.end method", text, re.S | re.M)
    methods = [m for m in methods if '"getCorePalette"' in m[3]]
    if len(methods) != 1:
        raise SystemExit("the method answering getCorePalette was not found exactly once")
    method, call, result, body = methods[0]

    call_field = one(r"iget-object v\d+, v\d+, L" + call + r";->(\w+):Ljava/lang/Object;", body, "MethodCall name field")
    success = one(r"invoke-virtual \{v\d+, v\d+\}, L" + result + r";->(\w+)\(Ljava/lang/Object;\)V", body, "Result success method")
    not_implemented = one(r"invoke-virtual \{v\d+\}, L" + result + r";->(\w+)\(\)V", body, "Result notImplemented method")
    binding, context_field = one(r"iget-object v\d+, v\d+, L(\w+);->(\w+):Landroid/content/Context;", body, "binding context field")
    binding_field = one(r"\.field public (\w+):L" + binding + r";", text, "plugin binding field")

    shadow = out / "shadow"
    shadow.mkdir(parents=True, exist_ok=True)
    (shadow / f"{call}.java").write_text(
        f"/** Test stand-in for FlClash's obfuscated MethodCall. Never packaged. */\n"
        f"public final class {call} {{\n    public Object {call_field};\n}}\n")
    (shadow / f"{result}.java").write_text(
        f"/** Test stand-in for FlClash's obfuscated Result. Never packaged. */\n"
        f"public final class {result} {{\n    public Object success;\n    public boolean answered;\n    public boolean notImplemented;\n\n"
        f"    public void {success}(Object value) {{\n        success = value;\n        answered = true;\n    }}\n\n"
        f"    public void {not_implemented}() {{\n        notImplemented = true;\n    }}\n}}\n")
    (shadow / f"{binding}.java").write_text(
        f"/** Test stand-in for FlClash's obfuscated FlutterPluginBinding. Never packaged. */\n"
        f"public final class {binding} {{\n    public android.content.Context {context_field};\n}}\n")
    (out / "names.properties").write_text(
        f"plugin={plugin}\nmethod={method}\ncall={call}\ncallField={call_field}\nresult={result}\n"
        f"binding={binding}\ncontextField={context_field}\nbindingField={binding_field}\n")
    print(f"plugin {plugin}.{method}({call}, {result}); {call}.{call_field}; {result}.{success}/{not_implemented}; "
          f"{binding}.{context_field}; {plugin}.{binding_field}")


if __name__ == "__main__":
    main()
