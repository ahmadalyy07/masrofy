"""Writes every app icon from the owner's own artwork (tools/icon_*.b64). Scale only, no redrawing."""
import base64, os

OUT = os.environ.get("STASH_ROOT", ".")
FAVICON_B64 = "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"

def _read(name):
    p = os.path.join("tools", name)
    return base64.b64decode("".join(open(p, encoding="utf-8").read().split()))

def _write(path, data):
    p = os.path.join(OUT, path)
    d = os.path.dirname(p)
    if d and not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
    open(p, "wb").write(data)

def build_all():
    full = _read("icon_512.b64")
    fg = _read("icon_fg_432.b64")
    mask = _read("icon_mask_512.b64")
    fav = base64.b64decode(FAVICON_B64)
    for name in ["mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"]:
        _write("android/res/mipmap-%s/ic_launcher.png" % name, full)
        _write("android/res/mipmap-%s/ic_launcher_foreground.png" % name, fg)
    ax = os.path.join(OUT, "android/res/mipmap-anydpi-v26/ic_launcher.xml")
    os.makedirs(os.path.dirname(ax), exist_ok=True)
    open(ax, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@drawable/ic_launcher_background"/>\n  <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    bg = os.path.join(OUT, "android/res/drawable/ic_launcher_background.xml")
    os.makedirs(os.path.dirname(bg), exist_ok=True)
    open(bg, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android"><gradient android:angle="270" android:startColor="#FFFAF5EA" android:endColor="#FFEEE6D6"/></shape>\n')
    _write("web/icon-192.png", full)
    _write("web/icon-512.png", full)
    _write("web/icon-mask-512.png", mask)
    _write("web/favicon.png", fav)
    open(os.path.join(OUT, "web/icon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><image width="512" height="512" href="data:image/png;base64,%s"/></svg>'
        % base64.b64encode(full).decode())
    print("icons written from owner artwork to", OUT)

if __name__ == "__main__":
    build_all()
