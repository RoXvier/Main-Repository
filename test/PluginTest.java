import android.content.Context;
import android.content.res.Resources;

/**
 * Calls the real plugin method (obfuscated class uw, method e = onMethodCall) taken from an APK with
 * "getCorePalette" and prints the palette it answers. Run once with the official APK's classes and once with
 * the modified APK's. JVM only; never packaged.
 */
public class PluginTest {
    public static void main(String[] args) {
        boolean roleColours = Boolean.parseBoolean(args[0]);
        Resources resources = new Resources();
        for (int id = 0x106001d; id <= 0x106005d; id++) resources.colors.put(id, 0xFF000000 | (id & 0xFFFF) << 4);
        if (roleColours) {
            resources.ids.put("system_primary_light", 0x7001);
            resources.ids.put("system_primary_dark", 0x7002);
            resources.colors.put(0x7001, 0xFF111111);
            resources.colors.put(0x7002, 0xFF222222);
        }
        Context context = new Context();
        context.resources = resources;
        h60 binding = new h60();
        binding.a = context;
        // The obfuscated class has no constructor of its own (the app allocates it directly).
        uw plugin;
        try {
            java.lang.reflect.Field field = sun.misc.Unsafe.class.getDeclaredField("theUnsafe");
            field.setAccessible(true);
            plugin = (uw) ((sun.misc.Unsafe) field.get(null)).allocateInstance(uw.class);
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
        plugin.W = binding;
        vn0 call = new vn0();
        call.W = "getCorePalette";
        ok0 result = new ok0();
        plugin.e(call, result);

        StringBuilder out = new StringBuilder();
        if (!result.answered) {
            out.append("no answer");
        } else if (result.success == null) {
            out.append("answered null");
        } else {
            int[] palette = (int[]) result.success;
            out.append(palette.length).append(" entries:");
            for (int value : palette) out.append(' ').append(String.format("%08X", value));
        }
        System.out.println(out);
    }
}
