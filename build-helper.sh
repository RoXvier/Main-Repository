#!/bin/bash
# Regenerates smali/flclashmod/RoleSeeds.smali from src/ (only needed when the Java source changes).
#
#   DX_JAR         dx-30.0.2.jar (ships in dex2jar 2.4, lib/). Required.
#   APKEDITOR_JAR  APKEditor-1.4.9.jar. Required.
#   BASE_APK       any APK; only its manifest and resource table are borrowed. Required.
#
# Prints the directory holding the new smali; nothing is deleted or overwritten.
set -e
cd "$(dirname "$0")"
export JAVA_TOOL_OPTIONS= _JAVA_OPTIONS=
: "${DX_JAR:?set DX_JAR}" "${APKEDITOR_JAR:?set APKEDITOR_JAR}" "${BASE_APK:?set BASE_APK}"
B="$(mktemp -d "${TMPDIR:-/tmp}/flclash-mod.XXXXXX")"
mkdir -p "$B/stubs" "$B/classes" "$B/apk"
javac --release 8 -nowarn -Xlint:-options -d "$B/stubs" $(find stubs -name "*.java")
javac --release 8 -Xlint:-options -cp "$B/stubs" -d "$B/classes" $(find src -name "*.java")
java -cp "$DX_JAR" com.android.dx.command.Main --dex --min-sdk-version=26 --output="$B/apk/classes.dex" "$B/classes"
unzip -q "$BASE_APK" AndroidManifest.xml resources.arsc -d "$B/apk"
(cd "$B/apk" && zip -q -0 "$B/mini.apk" AndroidManifest.xml resources.arsc classes.dex)
java -jar "$APKEDITOR_JAR" d -t xml -i "$B/mini.apk" -o "$B/decoded" -no-cache > "$B/decode.log" 2>&1 || { tail -20 "$B/decode.log"; exit 1; }
echo "$B/decoded/smali"
