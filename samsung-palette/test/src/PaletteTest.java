import com.drdisagree.colorblendr.data.common.Utilities;
import com.drdisagree.colorblendr.utils.manager.backend.SamsungMonetPalette;

import java.util.ArrayList;
import java.util.List;

import kotlin.jvm.functions.Function1;

/** Runs the packaged SamsungMonetPalette with a recording shell. JVM only; never packaged. */
public class PaletteTest {
    public static void main(String[] args) {
        String[][] cases = {
                {"layer on", "[x] android:SemWT_G_MonetPalette"},
                {"layer off", "[ ] android:SemWT_G_MonetPalette"},
                {"not a Samsung (no such layer)", ""},
        };
        for (String[] c : cases) {
            for (Boolean recorded : new Boolean[] {null, Boolean.TRUE, Boolean.FALSE}) {
                Utilities.state = recorded;
                final List<String> sent = new ArrayList<String>();
                final String listing = c[1];
                Function1<String, String> shell = new Function1<String, String>() {
                    public String invoke(String command) {
                        sent.add(command);
                        return command.startsWith("cmd overlay list") ? listing : "";
                    }
                };
                boolean samsung = SamsungMonetPalette.INSTANCE.refresh(shell);
                System.out.println("refresh | " + c[0] + " | recorded before=" + recorded + " | returns " + samsung
                        + " | recorded after=" + Utilities.state + " | sent after listing: " + sent.subList(1, sent.size()));
            }
        }
        for (Boolean original : new Boolean[] {Boolean.TRUE, Boolean.FALSE}) {
            Utilities.state = original;
            final List<String> sent = new ArrayList<String>();
            Function1<String, String> shell = new Function1<String, String>() {
                public String invoke(String command) {
                    sent.add(command);
                    return command.startsWith("cmd overlay list") ? "[ ] android:SemWT_G_MonetPalette" : "";
                }
            };
            SamsungMonetPalette.INSTANCE.restore(shell);
            System.out.println("restore (theming turned off) | originally on=" + original + " | sent after listing: " + sent.subList(1, sent.size()));
        }
    }
}
