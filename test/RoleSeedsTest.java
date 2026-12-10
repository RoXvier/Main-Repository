import android.content.res.Resources;
import flclashmod.RoleSeeds;

import java.util.Arrays;

/** Runs the RoleSeeds class taken out of the packaged APK against a fake Resources. JVM only; never packaged. */
public class RoleSeedsTest {
    static int[] original() {
        int[] p = new int[65];
        for (int i = 0; i < 65; i++) p[i] = 0xFF000000 | (i * 0x010101);
        return p;
    }

    static String changed(int[] before, int[] after) {
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < before.length; i++) {
            if (before[i] != after[i]) out.append(" [" + i + "]=" + String.format("%08X", after[i]));
        }
        return out.length() == 0 ? " nothing" : out.toString();
    }

    static void run(String name, Resources r, int[] palette) {
        int[] before = palette == null ? null : palette.clone();
        int[] result;
        try {
            result = RoleSeeds.apply(r, palette);
        } catch (Throwable t) {
            System.out.println(name + ": THROWS " + t);
            return;
        }
        System.out.println(name + ": same array returned=" + (result == palette) + ", changed:" + (palette == null ? " n/a" : changed(before, result)));
    }

    public static void main(String[] args) {
        Resources android14 = new Resources();
        android14.ids.put("system_primary_light", 1001);
        android14.ids.put("system_primary_dark", 1002);
        android14.colors.put(1001, 0xFF123456);
        android14.colors.put(1002, 0xFFABCDEF);
        run("Android 14+ (both role colours exist)", android14, original());

        run("Android 13 and older (no role colours)", new Resources(), original());

        Resources onlyLight = new Resources();
        onlyLight.ids.put("system_primary_light", 1001);
        onlyLight.colors.put(1001, 0xFF123456);
        run("only the light role colour exists", onlyLight, original());

        Resources broken = new Resources();
        broken.ids.put("system_primary_light", 1001);
        broken.ids.put("system_primary_dark", 1002);
        run("ids exist but reading the colour fails", broken, original());

        Resources failing = new Resources();
        failing.failLookup = true;
        run("name lookup itself fails", failing, original());

        run("short array (5 entries)", android14, Arrays.copyOf(original(), 5));
        run("null array", android14, null);
        run("null resources", null, original());
    }
}
