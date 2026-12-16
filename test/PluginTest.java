import android.content.Context;
import android.content.res.Resources;

import java.io.FileInputStream;
import java.lang.reflect.Field;
import java.util.Properties;

/**
 * Calls the real plugin method taken from an APK with "getCorePalette" and prints the palette it answers.
 * Run once with the official APK's classes and once with the modified APK's; the outputs may differ only at
 * entries 4 and 8. The obfuscated names come from names.properties (see gen_shadows.py).
 * Arguments: <names.properties> <true|false: do the Android 14+ role colours exist>. JVM only; never packaged.
 */
public class PluginTest {
    public static void main(String[] args) throws Exception {
        Properties names = new Properties();
        try (FileInputStream in = new FileInputStream(args[0])) {
            names.load(in);
        }
        boolean roleColours = Boolean.parseBoolean(args[1]);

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

        Class<?> bindingClass = Class.forName(names.getProperty("binding"));
        Object binding = bindingClass.getDeclaredConstructor().newInstance();
        bindingClass.getField(names.getProperty("contextField")).set(binding, context);

        // The obfuscated plugin class has no constructor of its own (the app allocates it directly).
        Class<?> pluginClass = Class.forName(names.getProperty("plugin"));
        Field unsafeField = sun.misc.Unsafe.class.getDeclaredField("theUnsafe");
        unsafeField.setAccessible(true);
        Object plugin = ((sun.misc.Unsafe) unsafeField.get(null)).allocateInstance(pluginClass);
        pluginClass.getField(names.getProperty("bindingField")).set(plugin, binding);

        Class<?> callClass = Class.forName(names.getProperty("call"));
        Object call = callClass.getDeclaredConstructor().newInstance();
        callClass.getField(names.getProperty("callField")).set(call, "getCorePalette");

        Class<?> resultClass = Class.forName(names.getProperty("result"));
        Object result = resultClass.getDeclaredConstructor().newInstance();

        pluginClass.getMethod(names.getProperty("method"), callClass, resultClass).invoke(plugin, call, result);

        StringBuilder out = new StringBuilder();
        Object success = resultClass.getField("success").get(result);
        if (!resultClass.getField("answered").getBoolean(result)) {
            out.append("no answer");
        } else if (success == null) {
            out.append("answered null");
        } else {
            int[] palette = (int[]) success;
            out.append(palette.length).append(" entries:");
            for (int value : palette) out.append(' ').append(String.format("%08X", value));
        }
        System.out.println(out);
    }
}
