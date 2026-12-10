package android.content;

import android.content.res.Resources;

/** Stand-in for the JVM test; never packaged. */
public class Context {
    public Resources resources;

    public Resources getResources() {
        return resources;
    }
}
