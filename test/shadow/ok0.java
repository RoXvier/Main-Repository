/** Test stand-in for FlClash's obfuscated Result (0.9.5): d = success, b = notImplemented. Never packaged. */
public final class ok0 {
    public Object success;
    public boolean answered;
    public boolean notImplemented;

    public void d(Object value) {
        success = value;
        answered = true;
    }

    public void b() {
        notImplemented = true;
    }
}
