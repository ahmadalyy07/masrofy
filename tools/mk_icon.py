import math, struct, zlib, os

# ---------- tiny float-buffer rasteriser ----------
def newbuf(w, h, ch=3):
    return [[0.0]*(w*h) for _ in range(ch)]

def put(buf, i, c, a):
    if a <= 0: return
    if a > 1: a = 1.0
    for k in range(3):
        buf[k][i] = buf[k][i]*(1-a) + c[k]*a

def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else (hi if x > hi else x)

def sdf_rrect(x, y, cx, cy, hw, hh, r):
    dx = abs(x-cx) - (hw-r); dy = abs(y-cy) - (hh-r)
    ax = max(dx, 0.0); ay = max(dy, 0.0)
    return math.hypot(ax, ay) + min(max(dx, dy), 0.0) - r

def sdf_circle(x, y, cx, cy, r):
    return math.hypot(x-cx, y-cy) - r

def cov(d, px=1.0):
    return clamp(0.5 - d/px)

def stamp_disc(buf, cx, cy, r, val=1.0):
    x0 = max(0, int(cx-r-1)); x1 = min(len(buf)-1, int(cx+r+2))
    y0 = max(0, int(cy-r-1)); y1 = min(len(buf[0])-1, int(cy+r+2))
    for yy in range(y0, y1):
        for xx in range(x0, x1):
            d = math.hypot(xx+0.5-cx, yy+0.5-cy)
            a = clamp(r + 0.5 - d)
            if a > buf[xx][yy]:
                buf[xx][yy] = a

def dash_path(pts, thick, dash, gap, scale):
    """pts in 0..1 space; returns mask buffer (list of lists)."""
    n = int(max(2, 1))
    # densify with catmull-rom
    P = pts
    dense = []
    for i in range(len(P)-1):
        p0 = P[max(0, i-1)]; p1 = P[i]; p2 = P[i+1]; p3 = P[min(len(P)-1, i+2)]
        for t in [j/40.0 for j in range(40)]:
            t2 = t*t; t3 = t2*t
            x = 0.5*((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
            y = 0.5*((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
            dense.append((x*scale, y*scale))
    dense.append((P[-1][0]*scale, P[-1][1]*scale))
    S = scale
    buf = [[0.0]*S for _ in range(S)]
    period = (dash + gap)*scale
    dlen = dash*scale
    acc = 0.0
    for i in range(1, len(dense)):
        x0, y0 = dense[i-1]; x1, y1 = dense[i]
        seg = math.hypot(x1-x0, y1-y0)
        steps = max(1, int(seg*2))
        for s in range(steps):
            f = s/steps
            px = x0 + (x1-x0)*f; py = y0 + (y1-y0)*f
            on = (acc % period) < dlen
            acc += seg/steps
            if on:
                stamp_disc(buf, px, py, thick*S/2.0)
    return buf


def cubic_pts(p0, c1, c2, p1, n=60):
    out=[]
    for i in range(n+1):
        t=i/n; t2=t*t; t3=t2*t
        mt=1-t
        x = mt**3*p0[0] + 3*mt*mt*t*c1[0] + 3*mt*t2*c2[0] + t3*p1[0]
        y = mt**3*p0[1] + 3*mt*mt*t*c1[1] + 3*mt*t2*c2[1] + t3*p1[1]
        out.append((x,y))
    return out

def dash_pts(dense, thick, dash, gap, scale):
    buf=[[0.0]*scale for _ in range(scale)]
    period=(dash+gap)*scale; dlen=dash*scale; acc=0.0
    P=[(x*scale,y*scale) for x,y in dense]
    for i in range(1,len(P)):
        x0,y0=P[i-1]; x1,y1=P[i]
        seg=math.hypot(x1-x0,y1-y0); steps=max(1,int(seg*2))
        for s in range(steps):
            f=s/steps; px=x0+(x1-x0)*f; py=y0+(y1-y0)*f
            on=(acc%period)<dlen
            acc+=seg/steps
            if on: stamp_disc(buf,px,py,thick*scale/2.0)
    return buf

def make_icon(size, full_bleed=True, coin_top=True, detail=1.0):
    S = size
    buf = newbuf(S, S)
    al = [1.0 if full_bleed else 0.0]*(S*S)
    # background
    for y in range(S):
        for x in range(S):
            i = y*S + x
            if full_bleed:
                t = y/S
                col = (0.008+0.010*t, 0.014+0.014*t, 0.012+0.010*t)
                put(buf, i, col, 1.0)
    # geometry (0..1 of the square)
    if full_bleed:
        wx0, wx1 = 0.115, 0.885
        wy0, wy1 = 0.300, 0.870
        coin_r = 0.150; coin_cy = 0.300
    else:
        wx0, wx1 = 0.180, 0.820
        wy0, wy1 = 0.330, 0.820
        coin_r = 0.135; coin_cy = 0.335
    wcx = (wx0+wx1)/2*S; wcy = (wy0+wy1)/2*S
    whw = (wx1-wx0)/2*S; whh = (wy1-wy0)/2*S
    rad = 0.075*S
    # back flap (slightly wider, above)
    fcx = wcx; fcy = (wy0 - 0.028)*S + 0.030*S
    fhw = whw*0.995; fhh = 0.055*S
    # coin
    ccx = 0.5*S; ccy = coin_cy*S; cr = coin_r*S
    for y in range(S):
        for x in range(S):
            i = y*S + x
            d_flap = sdf_rrect(x+0.5, y+0.5, fcx, fcy, fhw, fhh, rad*0.95)
            a_flap = cov(d_flap)
            if a_flap > 0:
                t = (y/S - (fcy/S-fhh/S)) / max(1e-6, (2*fhh/S))
                put(buf, i, (0.055+0.02*t, 0.185+0.05*t, 0.115+0.03*t), a_flap)
            d_coin = sdf_circle(x+0.5, y+0.5, ccx, ccy, cr)
            a_coin = cov(d_coin)
            if a_coin > 0:
                rr = math.hypot(x+0.5-ccx, y+0.5-ccy)/cr
                g = clamp(0.55 + 0.45*(1-rr))
                col = (0.98*g, 0.80*g, 0.36*g)
                if rr > 0.86:  # rim
                    col = (0.70*g, 0.53*g, 0.17*g)
                elif 0.60 < rr <= 0.70:  # inner ring
                    col = (0.80*g, 0.62*g, 0.22*g)
                put(buf, i, col, a_coin)
            d_w = sdf_rrect(x+0.5, y+0.5, wcx, wcy, whw, whh, rad)
            a_w = cov(d_w)
            if a_w > 0:
                ty = (y/S - wy0) / max(1e-6, (wy1-wy0))
                base = (0.030+0.030*(1-ty), 0.245+0.115*(1-ty), 0.155+0.070*(1-ty))
                edge = clamp((-d_w)/ (0.02*S))
                base = (base[0]*(0.75+0.25*edge), base[1]*(0.75+0.25*edge), base[2]*(0.75+0.25*edge))
                # subtle leather grain
                n = (math.sin((x*0.9+y*1.7)*0.9)*math.sin((x*1.3-y*0.7)*0.7))*0.5+0.5
                k = 1.0 + (n-0.5)*0.06
                put(buf, i, (base[0]*k, base[1]*k, base[2]*k), a_w)
    # stitches
    gold = (0.93, 0.78, 0.40)
    thick = (0.026 if size <= 72 else 0.015)
    dash = (0.052 if size <= 72 else 0.030)
    gap = (0.040 if size <= 72 else 0.024)
    # border stitch: rounded rect path as polyline
    ins = 0.030
    bx0, bx1 = wx0+ins, wx1-ins
    by0, by1 = wy0+ins, wy1-ins
    br = rad/S*1.0
    per = []
    steps = 26
    def arc(cx, cy, a0, a1):
        for s in range(steps+1):
            a = a0 + (a1-a0)*s/steps
            per.append((cx + br*math.cos(a), cy + br*math.sin(a)))
    arc(bx1-br, by0+br, -math.pi/2, 0)
    arc(bx1-br, by1-br, 0, math.pi/2)
    arc(bx0+br, by1-br, math.pi/2, math.pi)
    arc(bx0+br, by0+br, math.pi, 3*math.pi/2)
    per.append(per[0])
    m_border = dash_path(per, thick, dash, gap, S)
    _s1 = cubic_pts((0.588, 0.372), (0.432, 0.356), (0.436, 0.520), (0.520, 0.520))
    _s2 = cubic_pts((0.520, 0.520), (0.606, 0.520), (0.604, 0.700), (0.448, 0.706))
    m_s = dash_pts(_s1 + _s2[1:], thick*1.05, dash, gap, S)
    for y in range(S):
        for x in range(S):
            a = max(m_border[x][y], m_s[x][y])
            if a > 0:
                put(buf, y*S+x, gold, a)
    # alpha = union of drawn shapes
    if not full_bleed:
        for y in range(S):
            for x in range(S):
                i = y*S+x
                c = buf[0][i]+buf[1][i]+buf[2][i]
                if c > 0.002: al[i] = 1.0
    return buf, al

def write_png(path, buf, S, alpha_buf=None):
    raw = bytearray()
    ch = 6 if alpha_buf else 2
    for y in range(S):
        raw.append(0)
        for x in range(S):
            i = y*S+x
            r = int(clamp(buf[0][i])*255); g = int(clamp(buf[1][i])*255); b = int(clamp(buf[2][i])*255)
            if alpha_buf:
                raw += bytes((r, g, b, int(clamp(alpha_buf[i])*255)))
            else:
                raw += bytes((r, g, b))
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t+d) & 0xffffffff)
    hdr = struct.pack(">IIBBBBB", S, S, 8, ch, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", hdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    open(path, "wb").write(png)



OUT = os.environ.get("STASH_ROOT", ".")

def _w(path, size, full_bleed=True, maskable=False):
    buf, al = make_icon(size, full_bleed=full_bleed)
    p = os.path.join(OUT, path)
    d = os.path.dirname(p)
    if d and not os.path.isdir(d):
        os.makedirs(d, exist_ok=True)
    write_png(p, buf, size, None if full_bleed else al)

def build_all():
    dens = [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]
    for name, sz in dens:
        _w("android/res/mipmap-%s/ic_launcher.png" % name, sz, True)
    adens = [("mdpi", 108), ("hdpi", 162), ("xhdpi", 216), ("xxhdpi", 324), ("xxxhdpi", 432)]
    for name, sz in adens:
        _w("android/res/mipmap-%s/ic_launcher_foreground.png" % name, sz, False)
    ax = os.path.join(OUT, "android/res/mipmap-anydpi-v26/ic_launcher.xml")
    os.makedirs(os.path.dirname(ax), exist_ok=True)
    open(ax, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@drawable/ic_launcher_background"/>\n  <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    bg = os.path.join(OUT, "android/res/drawable/ic_launcher_background.xml")
    open(bg, "w").write('<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#FF06110C"/></shape>\n')
    _w("web/icon-192.png", 192, True)
    _w("web/icon-512.png", 512, True)
    _w("web/icon-mask-512.png", 512, True)
    _w("web/favicon.png", 32, True)
    print("icons written to", OUT)

if __name__ == "__main__" and os.environ.get("STASH_ALL"):
    build_all()

if __name__ == "__main__" and not os.environ.get("STASH_ALL"):
    os.makedirs("/tmp/icon/out", exist_ok=True)
    for s in (512, 60, 48):
        b = make_icon(s)
        write_png("/tmp/icon/out/icon_%d.png" % s, b, s)
        print("wrote", s)
