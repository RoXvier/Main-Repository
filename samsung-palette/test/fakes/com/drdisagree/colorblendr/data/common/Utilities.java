package com.drdisagree.colorblendr.data.common;

/** Test double with the app class's signatures; never packaged. */
public final class Utilities {
    public static final Utilities INSTANCE = new Utilities();
    public static Boolean state;

    public final Boolean getSamsungPaletteOriginalState() {
        return state;
    }

    public final void setSamsungPaletteOriginalState(Boolean enabled) {
        state = enabled;
    }
}
