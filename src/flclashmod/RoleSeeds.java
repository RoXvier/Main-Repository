package flclashmod;

import android.content.res.Resources;

/**
 * Added to FlClash's own colour plugin (not part of the official app).
 *
 * FlClash takes two entries of the system "core palette" as the seeds of its theme: entry 4 (primary
 * tone 40, android:color/system_accent1_600) for light mode and entry 8 (primary tone 80,
 * system_accent1_200) for dark mode. On Samsung One UI those tonal colours come from Samsung's own
 * palette layer and do not follow a colour set without root, while the Android 14+ role colours do.
 * So, where the role colours exist, use them for the two seeds; everything else is left as it was.
 */
public final class RoleSeeds {
    private static final int LIGHT_SEED_INDEX = 4;
    private static final int DARK_SEED_INDEX = 8;

    private RoleSeeds() {
    }

    public static int[] apply(Resources resources, int[] palette) {
        put(resources, palette, LIGHT_SEED_INDEX, "system_primary_light");
        put(resources, palette, DARK_SEED_INDEX, "system_primary_dark");
        return palette;
    }

    private static void put(Resources resources, int[] palette, int index, String name) {
        try {
            if (resources == null || palette == null || index >= palette.length) {
                return;
            }
            // Looked up by name: 0 on Android 13 and older, where these colours do not exist.
            int id = resources.getIdentifier(name, "color", "android");
            if (id != 0) {
                palette[index] = resources.getColor(id, null);
            }
        } catch (RuntimeException e) {
            // Keep the original value.
        }
    }
}
