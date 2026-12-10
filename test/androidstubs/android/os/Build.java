package android.os;

/** Stand-in for the JVM test; never packaged. */
public class Build {
    public static String MANUFACTURER = "samsung";
    public static String BRAND = "samsung";

    public static class VERSION {
        public static int SDK_INT = Integer.getInteger("stub.sdk", 36);
        public static String CODENAME = "REL";
    }
}
