package android.os;

import android.app.WallpaperManager;

import java.io.Closeable;
import java.io.FileDescriptor;
import java.io.IOException;

/** Stand-in; never packaged. */
public class ParcelFileDescriptor implements Closeable {
    private final FileDescriptor descriptor;

    public ParcelFileDescriptor(FileDescriptor descriptor) {
        this.descriptor = descriptor;
    }

    public static ParcelFileDescriptor dup(FileDescriptor descriptor) throws IOException {
        return new ParcelFileDescriptor(descriptor);
    }

    /** The "bytes" of a registered image are its identity hash; see BitmapFactory.decodeByteArray. */
    public static class AutoCloseInputStream extends java.io.FileInputStream {
        private java.io.ByteArrayInputStream data;

        public AutoCloseInputStream(ParcelFileDescriptor file) {
            super(new FileDescriptor());
            data = new java.io.ByteArrayInputStream(android.graphics.BitmapFactory.bytesOf(file.getFileDescriptor()));
        }

        @Override public int read(byte[] b) { return data.read(b, 0, b.length); }
        @Override public int read(byte[] b, int off, int len) { return data.read(b, off, len); }
        @Override public void close() { }
    }

    public FileDescriptor getFileDescriptor() {
        return descriptor;
    }

    @Override
    public void close() throws IOException {
        WallpaperManager.TRACE.add("close");
    }
}
