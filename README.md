# FlClash: theme colour from the Android 14+ role colours

Branch `flclash-mod` of this repository holds only this modification; it shares no history with the other branches. FlClash itself is at https://github.com/chen08209/FlClash (GPL-3.0). `LAST_VERSION` is the official version last modified.

## 简体中文

官方 FlClash 的「跟随系统」主题色，读的是系统色调色板里的两个颜色：`android:color/system_accent1_600`（浅色模式）和 `system_accent1_200`（深色模式）。在三星 One UI 上，这组颜色只来自三星自己的调色板层，免 Root 的 ColorBlendr 改不了它；而 Android 14 以上的「角色颜色」会跟随。

这个改动只做一件事：在 Android 14 以上，把这两个主题色改为读取 `android:color/system_primary_light` 和 `system_primary_dark`。读不到时保持原值，其余 63 个颜色不变。应用包名不变，APK 里除了 `classes.dex`，其余内容与官方相同。

做法：用 APKEditor 1.4.9 以 `-t raw` 解包官方 APK，运行 `patch.py`，再以 `-t raw` 重新打包并签名。`patch.py` 按内容找到取色插件的类（类名经过混淆，每个版本不同），在交给 Flutter 之前插入一次 `flclashmod.RoleSeeds.apply` 调用；任何地方与预期不符就停止。

验证（在电脑上，不需要手机）：`test/PluginTest.java` 分别执行官方 APK 和改版 APK 里真正的插件方法，两者返回的 65 个颜色只有第 4、第 8 项不同；`test/RoleSeedsTest.java` 覆盖读不到颜色的各种情况。`test/shadow/` 里的三个替身类对应 0.9.5 的混淆名，新版本要按新名字修改。

改版用 ColorBlendr Enhanced 的同一把密钥签名（加密后放在 `colorblendr-enhanced` 分支），所以后续的改版可以直接覆盖安装；官方版与改版之间不能互相覆盖。FlClash 只在启动时读取一次颜色，换色后要重启它。0.9.5 新安装后默认是固定的蓝色，要在「主题 → 主题色彩」里选「跟随系统」。

## 廣東話（香港）

官方 FlClash 嘅「跟随系统」主題色，讀嘅係系統色調色板入面嘅兩個顏色：`android:color/system_accent1_600`（淺色模式）同 `system_accent1_200`（深色模式）。喺三星 One UI 上面，呢組顏色只係嚟自三星自己嘅調色盤層，免 Root 嘅 ColorBlendr 改唔到佢；而 Android 14 或以上嘅「角色顏色」會跟隨。

呢個改動只做一件事：喺 Android 14 或以上，將呢兩個主題色改為讀取 `android:color/system_primary_light` 同 `system_primary_dark`。讀唔到嗰陣保持原值，其餘 63 個顏色不變。應用程式套件名稱不變，APK 入面除咗 `classes.dex`，其餘內容同官方一樣。

做法：用 APKEditor 1.4.9 以 `-t raw` 解包官方 APK，執行 `patch.py`，再以 `-t raw` 重新打包同簽名。`patch.py` 按內容搵出取色外掛嘅類別（類別名稱經過混淆，每個版本都唔同），喺交畀 Flutter 之前插入一次 `flclashmod.RoleSeeds.apply` 呼叫；任何地方同預期唔符就停止。

驗證（喺電腦上面，唔需要手機）：`test/PluginTest.java` 分別執行官方 APK 同改版 APK 入面真正嘅外掛方法，兩者傳回嘅 65 個顏色只有第 4、第 8 項唔同；`test/RoleSeedsTest.java` 涵蓋讀唔到顏色嘅各種情況。`test/shadow/` 入面三個替身類別對應 0.9.5 嘅混淆名稱，新版本要按新名稱修改。

改版用 ColorBlendr Enhanced 嘅同一條密鑰簽名（加密之後放喺 `colorblendr-enhanced` 分支），所以之後嘅改版可以直接覆蓋安裝；官方版同改版之間唔可以互相覆蓋。FlClash 只會喺啟動嗰陣讀一次顏色，轉色之後要重新啟動佢。0.9.5 新安裝之後預設係固定嘅藍色，要喺「主题 → 主题色彩」入面揀「跟随系统」。

## 繁體中文（台灣）

官方 FlClash 的「跟随系统」主題色，讀的是系統色調色板裡的兩個顏色：`android:color/system_accent1_600`（淺色模式）和 `system_accent1_200`（深色模式）。在三星 One UI 上，這組顏色只來自三星自己的調色盤層，免 Root 的 ColorBlendr 改不了它；而 Android 14 以上的「角色顏色」會跟隨。

這個改動只做一件事：在 Android 14 以上，把這兩個主題色改為讀取 `android:color/system_primary_light` 和 `system_primary_dark`。讀不到時保持原值，其餘 63 個顏色不變。應用程式套件名稱不變，APK 裡除了 `classes.dex`，其餘內容與官方相同。

做法：用 APKEditor 1.4.9 以 `-t raw` 解包官方 APK，執行 `patch.py`，再以 `-t raw` 重新封裝並簽署。`patch.py` 依內容找出取色外掛的類別（類別名稱經過混淆，每個版本不同），在交給 Flutter 之前插入一次 `flclashmod.RoleSeeds.apply` 呼叫；任何地方與預期不符就停止。

驗證（在電腦上，不需要手機）：`test/PluginTest.java` 分別執行官方 APK 和改版 APK 裡真正的外掛方法，兩者傳回的 65 個顏色只有第 4、第 8 項不同；`test/RoleSeedsTest.java` 涵蓋讀不到顏色的各種情況。`test/shadow/` 裡的三個替身類別對應 0.9.5 的混淆名稱，新版本要依新名稱修改。

改版用 ColorBlendr Enhanced 的同一把金鑰簽署（加密後放在 `colorblendr-enhanced` 分支），所以之後的改版可以直接覆蓋安裝；官方版與改版之間不能互相覆蓋。FlClash 只在啟動時讀取一次顏色，換色後要重新啟動它。0.9.5 新安裝後預設是固定的藍色，要在「主题 → 主题色彩」裡選「跟随系统」。

## English

The official FlClash takes its "Follow system" theme colour from two entries of the system tonal palette: `android:color/system_accent1_600` (light mode) and `system_accent1_200` (dark mode). On Samsung One UI those colours come only from Samsung's own palette layer, which ColorBlendr cannot change without root, while the Android 14+ role colours do follow.

This modification does one thing: on Android 14 and later, the two theme colours are read from `android:color/system_primary_light` and `system_primary_dark` instead. Where they cannot be read the original values stay, and the other 63 colours are untouched. The package name is unchanged, and apart from `classes.dex` the APK's contents equal the official one.

How: decode the official APK with APKEditor 1.4.9 using `-t raw`, run `patch.py`, rebuild with `-t raw`, sign. `patch.py` finds the colour plugin's class by content (its name is obfuscated and differs per release) and inserts one call to `flclashmod.RoleSeeds.apply` before the palette is handed to Flutter; it stops if anything is not as expected.

Checks (on a computer, no phone needed): `test/PluginTest.java` runs the real plugin method from the official APK and from the modified APK, and the 65 colours they answer differ only at entries 4 and 8; `test/RoleSeedsTest.java` covers the cases where the colours cannot be read. The three stand-in classes in `test/shadow/` carry the obfuscated names of 0.9.5 and need renaming for a new release.

Modified builds are signed with the same key as ColorBlendr Enhanced (stored encrypted on branch `colorblendr-enhanced`), so a later modified build installs over an earlier one; the official app and a modified build do not install over each other. FlClash reads the colour only at startup, so restart it after a colour change. A fresh install of 0.9.5 defaults to a fixed blue: choose 跟随系统 (Follow system) under 主题 → 主题色彩.

## Commands

```
java -jar APKEditor-1.4.9.jar d -t raw -i FlClash-<version>-android-arm64.apk -o dec
cp -a dec proj
python3 patch.py dec proj smali
java -jar APKEditor-1.4.9.jar b -t raw -i proj -o FlClash-<version>-android-arm64-mod-unsigned.apk -no-cache
java -jar uber-apk-signer-1.3.0.jar -a FlClash-<version>-android-arm64-mod-unsigned.apk --ks colorblendr-enhanced.jks --ksAlias colorblendr-enhanced --ksPass colorblendr --ksKeyPass colorblendr -o out
```

Official APKs: `https://github.com/chen08209/FlClash/releases/download/v<version>/FlClash-<version>-android-arm64.apk`, checksums in `FlClash-<version>-SHA256SUMS` beside it. `build-helper.sh` regenerates `smali/flclashmod/RoleSeeds.smali` when `src/` changes.
