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
    open(bg, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#FF000000"/></shape>\n')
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
