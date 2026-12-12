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
