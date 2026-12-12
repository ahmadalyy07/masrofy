"""Builds every app icon from the owner's own artwork (tools/icon_src.b64), scaled only."""
import base64, glob, os, subprocess, sys

def _pillow():
    try:
        from PIL import Image
        return Image
    except Exception:
        pass
    attempts = [
        [sys.executable, "-m", "pip", "install", "--quiet", "--break-system-packages", "pillow"],
        [sys.executable, "-m", "pip", "install", "--quiet", "--user", "pillow"],
        [sys.executable, "-m", "pip", "install", "--quiet", "pillow"],
    ]
    for cmd in attempts:
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            sys.stderr.write("pip attempt failed: %s\n%s\n" % (" ".join(cmd[3:]), (r.stderr or "")[-500:]))
        try:
            from PIL import Image
            return Image
        except Exception:
            continue
    raise RuntimeError("Pillow could not be installed; icons cannot be built from the artwork")

Image = _pillow()
OUT = os.environ.get("STASH_ROOT", ".")

def _source():
    p = os.path.join("tools", "icon_src.b64")
    raw = base64.b64decode("".join(open(p, encoding="utf-8").read().split()))
    tmp = os.path.join(OUT, ".icon_src.jpg")
    open(tmp, "wb").write(raw)
    return Image.open(tmp).convert("RGB")

def _save(img, path):
    p = os.path.join(OUT, path)
    d = os.path.dirname(p)
    if d and not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
    img.save(p, "PNG", optimize=True)

def _scaled(src, size, fill=1.0):
    """Scale the artwork, keeping its framing. fill<1 pads on black (for adaptive layers)."""
    if fill >= 0.999:
        return src.resize((size, size), Image.LANCZOS)
    inner = max(1, int(round(size * fill)))
    art = src.resize((inner, inner), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), (0, 0, 0))
    off = (size - inner) // 2
    canvas.paste(art, (off, off))
    return canvas

def build_all():
    src = _source()
    for name, sz in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
        _save(_scaled(src, sz), "android/res/mipmap-%s/ic_launcher.png" % name)
    for name, sz in [("mdpi", 108), ("hdpi", 162), ("xhdpi", 216), ("xxhdpi", 324), ("xxxhdpi", 432)]:
        _save(_scaled(src, sz, 0.70), "android/res/mipmap-%s/ic_launcher_foreground.png" % name)
    ax = os.path.join(OUT, "android/res/mipmap-anydpi-v26/ic_launcher.xml")
    os.makedirs(os.path.dirname(ax), exist_ok=True)
    open(ax, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@drawable/ic_launcher_background"/>\n  <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    open(os.path.join(OUT, "android/res/drawable/ic_launcher_background.xml"), "w").write(
        '<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#FF000000"/></shape>\n')
    _save(_scaled(src, 192), "web/icon-192.png")
    _save(_scaled(src, 512), "web/icon-512.png")
    _save(_scaled(src, 512, 0.80), "web/icon-mask-512.png")
    _save(_scaled(src, 32), "web/favicon.png")
    import io
    buf = io.BytesIO()
    src.resize((512, 512), Image.LANCZOS).save(buf, "JPEG", quality=92)
    b64 = base64.b64encode(buf.getvalue()).decode()
    open(os.path.join(OUT, "web/icon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><image width="512" height="512" href="data:image/jpeg;base64,%s"/></svg>' % b64)
    print("icons written from owner artwork to", OUT)

if __name__ == "__main__":
    build_all()
