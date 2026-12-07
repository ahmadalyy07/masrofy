import re,shutil
A='android/assets/'
for f in ['index.html','dark.html','style.css','dark.css','app.js','sync.js','icon.svg','moto.png','avatar.jpg']:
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
