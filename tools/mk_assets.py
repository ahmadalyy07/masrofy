import json, base64, gzip, glob, os, re
def _apply_payload():
    fs = glob.glob('*payload_*.b64')
    if not fs: return
    fs.sort(key=lambda p: int(re.search(r'payload_(\d+)', os.path.basename(p)).group(1)))
    b64 = ''.join(open(p, encoding='utf-8').read().strip() for p in fs)
    data = json.loads(gzip.decompress(base64.b64decode(b64)).decode('utf-8'))
    for path, c in data.items():
        d = os.path.dirname(path)
        if d and not os.path.isdir(d): os.makedirs(d, exist_ok=True)
        open(path, 'wb').write(base64.b64decode(c))
    print('payload applied', len(data))
_apply_payload()

# coarse visible grain on the light page (base lifted so the page still reads #E8EAEC under the grain)
_svg = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.62' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='220' height='220' filter='url(%23n)' opacity='0.62'/></svg>\")"
open('web/style.css','a').write("\nhtml,body{background:#EEF0F2}\nbody::before{background-image:%s;background-size:220px 220px;opacity:.34;mix-blend-mode:multiply}\n" % _svg)

# ---- Stash widget skin (black, same language as the home card) ----
def _wx(p, xml):
    open('android/res/drawable/' + p + '.xml', 'w').write('<?xml version="1.0" encoding="utf-8"?>' + xml)
_SH = '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="%s"/><corners android:radius="%s"/><stroke android:width="1dp" android:color="#22FFFFFF"/></shape>'
for _n in ['w_glass_panel', 'w_glass_panel_dark']: _wx(_n, _SH % ('#ff0B0C0D', '22dp'))
for _n in ['w_glass_card', 'w_glass_card_dark']: _wx(_n, _SH % ('#ff141719', '14dp'))
for _n in ['w_glass_key', 'w_glass_key_dark']: _wx(_n, _SH % ('#ff1C2023', '12dp'))
for _n in ['w_catp', 'w_catpd']: _wx(_n, '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#ff1C2023"/><corners android:radius="10dp"/></shape>')
for _n in ['w_card', 'w_card_dark']: _wx(_n, _SH % ('#ff0B0C0D', '24dp'))
for _n in ['w_plus', 'w_plus_dark']: _wx(_n, '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#ff1C2023"/><corners android:radius="18dp"/></shape>')
_kj = 'android/src/com/masrofi/app/KeypadWidget.java'
_js = open(_kj).read().replace('0xFF1F1C18', '0xFFFFFFFF').replace('0xFF6B6259', '0xFF9AA3AB')
_js = _js.replace('v.setFloat(R.id.wm, "setAlpha", dk0(p) ? 0.10f : 0.05f);', 'v.setFloat(R.id.wm, "setAlpha", 0f);')
open(_kj, 'w').write(_js)

# ---- Stash language across the inner screens ----
_CSS2 = """
.screen:not(.home){background:transparent}
.screen{padding-bottom:calc(env(safe-area-inset-bottom) + 118px)}
.sheet{z-index:30;padding-bottom:calc(env(safe-area-inset-bottom) + 22px)}
.scrim{z-index:25}
.opt{background:#F4F6F7;border:1px solid #E6E9EC;border-radius:18px}
.opt .ic{background:#E9ECEE!important;color:#0B0C0D!important}
.opt b{color:#0B0C0D}
.opt span{color:#6B7278}
.ric,.item .dot,.cat .ic,.c-work .ic,.c-home .ic,.c-me .ic,.c-mom .ic,.dot.cd{background:#EFF1F3!important;color:#0B0C0D!important}
.piecard .pieh b{color:#0B0C0D}
.grp{background:#fff;border-radius:20px}
.grph .dot{background:#EFF1F3!important;color:#0B0C0D!important}
.goal .gi{background:#0B0C0D!important;color:#fff!important}
.gpct{color:#0B0C0D!important}
.bar,.gbar{background:#E6E9EC}
.chev{color:#8A929A}
.empty,.empty2{color:#8A929A}
.swc.on{box-shadow:0 0 0 2px #0B0C0D}
"""
open('web/style.css', 'a').write("\n" + _CSS2)
_pal = "const PALETTE = [['#EFF1F3', '#0B0C0D'], ['#E3E7EB', '#3A4148'], ['#D6DEE8', '#4A5A6B'], ['#CFE0FF', '#3C6FB8'], ['#DDEBE6', '#2F6E5C'], ['#EDE7F3', '#5B4B8A'], ['#F2E6D9', '#8A6B3F'], ['#F3DEDE', '#9B4A4A']];"
_aj = open('web/app.js', encoding='utf-8').read()
import re as _re
_aj2 = _re.sub(r"const PALETTE = \[[^\]]*(?:\][^\]]*)*?\];", _pal, _aj, count=1)
if _aj2 != _aj:
    open('web/app.js', 'w', encoding='utf-8').write(_aj2)

# ---- stars back on the balance (masked until double-tapped), like before 2.0.70 ----
_aj = open('web/app.js', encoding='utf-8').read()
_aj = _aj.replace('<div class="amt" data-act="editWallet">${money(S.wallet)}<small>',
                  '<div class="amt" data-act="walletTap">${reveal ? money(S.wallet) : \'*****\'}<small>')
_aj = _aj.replace('<div class="sub">صرفت النهاردة ${money(ttot)} ج.م</div>',
                  '<div class="sub">صرفت النهاردة ${reveal ? money(ttot) : \'***\'} ج.م${reveal ? \'\' : \' · دوس مرتين\'}</div>')
open('web/app.js', 'w', encoding='utf-8').write(_aj)
open('web/style.css', 'a').write("\n.hero .amt[data-act=walletTap]{letter-spacing:2px}\n.hero .amt[data-act=walletTap] small{letter-spacing:0}\n")

# ---- muted tile icon colours (approved mockup tones) ----
_MUTED = "const MUTED = ['#4F7566', '#5C6B80', '#8A6A4B', '#7E6B8A', '#8A7A4B', '#5B6B7E', '#6E7F6A', '#7A5F5F'];\n"
_aj = open('web/app.js', encoding='utf-8').read()
if 'const MUTED' not in _aj:
    _aj = _aj.replace('const cloneCats = () =>', _MUTED + 'const cloneCats = () =>', 1)
_aj = _aj.replace('<span class="ti" style="color:${c.deep}">',
                  '<span class="ti" style="color:${MUTED[S.cats.indexOf(c) % MUTED.length]}">')
_aj = _aj.replace('<i style="width:${Math.max(w, 3)}%;background:${c.deep}"></i>',
                  '<i style="width:${Math.max(w, 3)}%;background:${MUTED[S.cats.indexOf(c) % MUTED.length]}"></i>')
open('web/app.js', 'w', encoding='utf-8').write(_aj)

# ---- new icon (green wallet + gold coin + S stitch) ----
import sys as _sys
_sys.path.insert(0, 'tools')
import mk_icon as _mk
_mk.OUT = '.'
_mk.build_all()
_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
 '<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12633F"/><stop offset="1" stop-color="#0A3D28"/></linearGradient>'
 '<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFEFB6"/><stop offset="1" stop-color="#D8A93C"/></linearGradient></defs>'
 '<rect width="100" height="100" fill="#06110C"/>'
 '<rect x="11" y="21" width="78" height="18" rx="9" fill="#0B4229"/>'
 '<circle cx="50" cy="30" r="15" fill="url(#c)"/><circle cx="50" cy="30" r="10.2" fill="none" stroke="#C79A31" stroke-width="1.6"/>'
 '<rect x="9" y="30" width="82" height="56" rx="9" fill="url(#w)"/>'
 '<rect x="14.5" y="35.5" width="71" height="45" rx="6.5" fill="none" stroke="#E9C86A" stroke-width="1.7" stroke-dasharray="4.2 3.4" stroke-linecap="round"/>'
 '<path d="M58 37.5 C43 35.5 43.5 52 52 52 C60.5 52 60.4 70 44.8 70.6" fill="none" stroke="#E9C86A" stroke-width="1.9" stroke-dasharray="4.2 3.4" stroke-linecap="round"/></svg>')
open('web/icon.svg', 'w').write(_SVG)

# ---- splash animation on open ----
_SPLASH = ('<div id="splash" aria-hidden="true">'
 '<svg id="spicon" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">'
 '<defs><linearGradient id="spw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12633F"/><stop offset="1" stop-color="#0A3D28"/></linearGradient>'
 '<linearGradient id="spc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFEFB6"/><stop offset="1" stop-color="#D8A93C"/></linearGradient></defs>'
 '<g class="sp-flap"><rect x="11" y="21" width="78" height="18" rx="9" fill="#0B4229"/></g>'
 '<g class="sp-coin"><circle cx="50" cy="30" r="15" fill="url(#spc)"/><circle cx="50" cy="30" r="10.2" fill="none" stroke="#C79A31" stroke-width="1.6"/></g>'
 '<g class="sp-body"><rect x="9" y="30" width="82" height="56" rx="9" fill="url(#spw)"/></g>'
 '<g class="sp-stitch"><rect x="14.5" y="35.5" width="71" height="45" rx="6.5" fill="none" stroke="#E9C86A" stroke-width="1.7" stroke-dasharray="4.2 3.4" stroke-linecap="round"/>'
 '<path class="sp-s" d="M58 37.5 C43 35.5 43.5 52 52 52 C60.5 52 60.4 70 44.8 70.6" fill="none" stroke="#E9C86A" stroke-width="1.9" stroke-dasharray="4.2 3.4" stroke-linecap="round"/></g>'
 '</svg></div>'
 '<script>(function(){var s=document.getElementById("splash");if(!s)return;var gone=false;'
 'function kill(){if(gone)return;gone=true;s.classList.add("skip");setTimeout(function(){if(s.parentNode)s.parentNode.removeChild(s)},220)}'
 's.addEventListener("pointerdown",kill,{passive:true});setTimeout(kill,1330);'
 'if(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches){if(s.parentNode)s.parentNode.removeChild(s)}})();</script>\n')
_idx = open('web/index.html', encoding='utf-8').read()
if 'id="splash"' not in _idx:
    _idx = _idx.replace('<script src="sync.js"></script>', _SPLASH + '<script src="sync.js"></script>', 1)
    open('web/index.html', 'w', encoding='utf-8').write(_idx)

_SPCSS = ('\n#splash{position:fixed;inset:0;z-index:9999;background:#0B0C0D;display:grid;place-items:center;animation:spOut .3s ease 1.05s forwards}\n'
 '#splash.skip{animation:spOut .18s ease forwards}\n'
 '#spicon{width:132px;height:132px;overflow:visible}\n'
 '#splash .sp-body,#splash .sp-flap{animation:spSettle .44s cubic-bezier(.22,.9,.28,1) both}\n'
 '#splash .sp-coin{animation:spRise .5s cubic-bezier(.2,.85,.25,1) .14s both}\n'
 '#splash .sp-stitch{animation:spStitch .52s ease .38s both}\n'
 '@keyframes spSettle{from{opacity:0;transform:scale(.86) translateY(6px)}to{opacity:1;transform:none}}\n'
 '@keyframes spRise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}\n'
 '@keyframes spStitch{from{clip-path:inset(0 0 100% 0);opacity:.25}to{clip-path:inset(0 0 -10% 0);opacity:1}}\n'
 '@keyframes spOut{to{opacity:0;visibility:hidden}}\n'
 '@media (prefers-reduced-motion: reduce){#splash{display:none}}\n')
open('web/style.css', 'a').write(_SPCSS)

import re,shutil
A='android/assets/'
for f in ['index.html','dark.html','style.css','dark.css','app.js','sync.js','icon.svg','moto.png','avatar.jpg','grain2.png','favicon.png','icon-192.png','icon-512.png']:
    shutil.copy('web/'+f,A+f)
for f in ['index.html','dark.html']:
    s=open(A+f).read()
    s=re.sub(r'<link rel="preconnect"[^>]*>\n?','',s)
    s=re.sub(r'<link href="https://fonts[^>]*>','<link rel="stylesheet" href="fonts.css">',s)
    open(A+f,'w').write(s)
a=open(A+'app.js').read()
a=a.replace("const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} try { if (window.__sync) window.__sync.changed(); } catch (e) {} };","const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} try { if (window.__sync) window.__sync.changed(); } catch (e) {} try { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {} };")
inj="""window.__drain = () => { try { const q = JSON.parse(window.Android.drain() || '[]'); if (!q.length) return; q.forEach(e => { S.expenses.unshift({ id: uid(), cat: e.cat, kind: e.kind, title: e.title, items: [], total: e.total, ts: e.ts }); S.wallet = Math.round((S.wallet - e.total) * 100) / 100; }); save(); render(); } catch (err) {} };
window.__afterPull = () => { try { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {} };
window.__update = o => { upd = { name: o.versionName, notes: o.notes, busy: false }; render(); };
window.__updState = () => { if (upd) { upd.busy = false; render(); } };
if (window.Android) { window.__drain(); try { window.Android.theme(window.__theme || 'light'); } catch (e) {} try { const u = window.Android.updateInfo(); if (u) window.__update(JSON.parse(u)); } catch (e) {} }
"""
assert "\nrender();\nwindow.__day();\n})();" in a
a=a.replace("\nrender();\nwindow.__day();\n})();","\n"+inj+"render();\nwindow.__day();\ntry { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {}\n})();")
open(A+'app.js','w').write(a)

# الويدجت بياخد الأقسام من نفس الـ state: أي حفظ أو تشغيل بيبعت اللستة الحالية
_push = "window.Android.sync(String(S.wallet), String(todayTotal()))"
_wrap = "(window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}}))))"
a = a.replace(_push, _wrap)
assert "window.Android.cats" in a
open(A+'app.js','w').write(a)
