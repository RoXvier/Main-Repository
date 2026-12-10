package android.content.res;

import java.util.HashMap;
import java.util.Map;

/** Stand-in for compiling and for the JVM test; never packaged. */
public class Resources {
    public static class Theme {
    }

    public static class NotFoundException extends RuntimeException {
    }

    /** Test hooks: name -> id, id -> colour. */
    public final Map<String, Integer> ids = new HashMap<String, Integer>();
    public final Map<Integer, Integer> colors = new HashMap<Integer, Integer>();
    public boolean failLookup;

    public int getIdentifier(String name, String defType, String defPackage) {
        if (failLookup) throw new IllegalStateException("lookup failed");
        if (!"color".equals(defType) || !"android".equals(defPackage)) return 0;
        Integer id = ids.get(name);
        return id == null ? 0 : id.intValue();
    }

    public int getColor(int id, Theme theme) {
        Integer color = colors.get(id);
        if (color == null) throw new NotFoundException();
        return color.intValue();
    }
}
