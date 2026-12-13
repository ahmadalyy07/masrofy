# ---- theme setting (System / Dark / Light) in the accounts sheet + widget follows it ----
_BOOT = '<script>(function(){function sysDk(){try{return window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches}catch(e){return false}}\nvar p="light";try{p=localStorage.getItem("masrofi.theme")||"light"}catch(e){}if(p!=="system"&&p!=="dark"&&p!=="light")p="light";window.__themePref=p;\nfunction apply(){var dk=(p==="dark")||(p==="system"&&sysDk());window.__theme=dk?"dark":"light";var l=document.getElementById("darkcss");\nif(dk&&!l){l=document.createElement("link");l.rel="stylesheet";l.href="dark.css";l.id="darkcss";document.head.appendChild(l)}if(!dk&&l)l.remove();\nvar m=document.querySelector("meta[name=theme-color]");if(m)m.content=dk?"#0B0C0D":"#E8EAEC"}\nwindow.__setTheme=function(v){if(v!=="system"&&v!=="dark"&&v!=="light")v="light";p=v;window.__themePref=v;try{localStorage.setItem("masrofi.theme",v)}catch(e){}apply();\ntry{if(window.Android&&window.Android.theme)window.Android.theme(v)}catch(e){}};\napply();try{var mq=window.matchMedia("(prefers-color-scheme: dark)");var h=function(){if(p==="system"){apply();try{if(window.Android&&window.Android.theme)window.Android.theme("system")}catch(e){}}};\nif(mq.addEventListener)mq.addEventListener("change",h);else if(mq.addListener)mq.addListener(h)}catch(e){}})();</script>'
_ih = open('web/index.html', encoding='utf-8').read()
_ob = re.search(r'<script>\(function\(\)\{var t=null;try\{t=localStorage.getItem\("masrofi.theme"\).*?</script>', _ih, re.S)
if _ob:
    _ih = _ih.replace(_ob.group(0), _BOOT)
open('web/index.html', 'w', encoding='utf-8').write(_ih)

_aj = open('web/app.js', encoding='utf-8').read()
if 'function themeBar(' not in _aj:
    _aj = _aj.replace('const isDk = () => window.__theme === \'dark\';',
                      'const isDk = () => window.__theme === \'dark\';' + '\nfunction themeBar(){var p=(window.__themePref||"light");var L=[["system","النظام"],["dark","غامق"],["light","فاتح"]];\nreturn \'<div class="themebar"><b>المظهر</b><div class="seg">\'+L.map(function(x){return \'<button class="thm\'+(x[0]===p?\' on\':\'\')+\'" data-act="themeSet" data-v="\'+x[0]+\'">\'+x[1]+\'</button>\'}).join(\'\')+\'</div></div>\'}\n', 1)
if "a === 'themeSet'" not in _aj:
    _aj = _aj.replace("  if (a === 'theme') {",
                      "  if (a === 'themeSet') { window.__setTheme(d.v || 'light'); render(); return; }\n  if (a === 'theme') {", 1)
_aj = re.sub(r'(<div class="wm-mini">.*?</svg></div>)', lambda m: m.group(1) + '${themeBar()}', _aj, count=1, flags=re.S)
open('web/app.js', 'w', encoding='utf-8').write(_aj)

open('web/style.css', 'a').write('\n.themebar{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 14px;padding:6px;border-radius:18px;background:#F1F3F4}\n.themebar b{font-size:13px;font-weight:700;color:#6B7278;padding:0 8px}\n.themebar .seg{display:flex;gap:4px}\n.thm{border:0;background:transparent;padding:9px 14px;border-radius:14px;font-family:inherit;font-size:13px;font-weight:700;color:#3A4148;-webkit-tap-highlight-color:transparent}\n.thm.on{background:#0B0C0D;color:#F3F0E7}\n')
open('web/dark.css', 'a').write('\n.themebar{background:#1C211B}\n.themebar b{color:#AEB4A6}\n.thm{color:#D6DACD}\n.thm.on{background:#F3F0E7;color:#101310}\n')

# widget: real light palette (was black in both modes)
_SH_L = "<shape xmlns:android='http://schemas.android.com/apk/res/android'><solid android:color='%s'/><corners android:radius='%s'/><stroke android:width='1dp' android:color='#14000000'/></shape>"
_wx('w_glass_panel', _SH_L % ('#FFF7F4EE', '22dp'))
_wx('w_glass_card', _SH_L % ('#FFFFFFFF', '14dp'))
_wx('w_glass_key', _SH_L % ('#FFF1EEE9', '12dp'))
_wx('w_card', _SH_L % ('#FFFDFBF6', '24dp'))
_wx('w_catp', _SH_L % ('#FFEFEBE2', '10dp'))

# widget java: resolve system + light text colours
_mj = 'android/src/com/masrofi/app/MainActivity.java'
_m = open(_mj, encoding='utf-8').read()
if 'LAYER_TYPE_HARDWARE' not in _m:
    _m = _m.replace('    s.setAllowUniversalAccessFromFileURLs(true);', '    s.setAllowUniversalAccessFromFileURLs(true);\n    try { web.setLayerType(View.LAYER_TYPE_HARDWARE, null); web.setOverScrollMode(View.OVER_SCROLL_NEVER); s.setTextZoom(100); } catch (Throwable t) {}', 1)
    open(_mj, 'w', encoding='utf-8').write(_m)
if 'int max = 1024' not in _m:
    _m = _m.replace('int max = 1400, samp = 1;', 'int max = 1024, samp = 1;', 1)
    _m = _m.replace('while (bo.size() > 700000 && q > 50)', 'while (bo.size() > 300000 && q > 50)', 1)
    open(_mj, 'w', encoding='utf-8').write(_m)

_kj = 'android/src/com/masrofi/app/KeypadWidget.java'
_k = open(_kj, encoding='utf-8').read()
if 'themeDk(' not in _k:
    _k = _k.replace("  static boolean dk0(SharedPreferences p) { return \"dark\".equals(p.getString(\"theme\", \"light\")); }",
      "  static boolean dk0(SharedPreferences p) { return \"dark\".equals(p.getString(\"theme\", \"light\")); }\n"
      "  static boolean themeDk(Context c, SharedPreferences p) {\n"
      "    String t = p.getString(\"theme\", \"light\");\n"
      "    if (\"dark\".equals(t)) return true;\n"
      "    if (\"system\".equals(t)) { int m = c.getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK; return m == android.content.res.Configuration.UI_MODE_NIGHT_YES; }\n"
      "    return false;\n  }", 1)
    _k = _k.replace("    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_keypad);",
                    "    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_keypad);\n    boolean dk = themeDk(c, p);", 1)
    _k = _k.replace("    v.setTextColor(R.id.status, 0x99FFFFFF);", "    v.setTextColor(R.id.status, dk ? 0x99FFFFFF : 0x99101626);", 1)
    _k = _k.replace("    v.setTextColor(R.id.disp, 0xFFFFFFFF);", "    v.setTextColor(R.id.disp, dk ? 0xFFFFFFFF : 0xFF0B0C0D);", 1)
    _k = _k.replace("      v.setTextColor(kk, 0xFFFFFFFF);", "      v.setTextColor(kk, dk ? 0xFFFFFFFF : 0xFF0B0C0D);", 1)
    _k = _k.replace("      b.setTextColor(R.id.catb, 0xFFFFFFFF);", "      b.setTextColor(R.id.catb, dk ? 0xFFFFFFFF : 0xFF0B0C0D);", 1)
    _k = _k.replace("      b.setTextColor(R.id.catb, 0x99FFFFFF);", "      b.setTextColor(R.id.catb, dk ? 0x99FFFFFF : 0x99101626);", 1)
    _k = _k.replace("    boolean dk = \"dark\".equals(p.getString(\"theme\", \"light\"));\n    v.setInt(R.id.panel", "    v.setInt(R.id.panel", 1)
open(_kj, 'w', encoding='utf-8').write(_k)

_bj = 'android/src/com/masrofi/app/BalanceWidget.java'
_b = open(_bj, encoding='utf-8').read()
if 'themeDk(' not in _b:
    _b = _b.replace("    boolean dk = \"dark\".equals(p.getString(\"theme\", \"light\"));", "    boolean dk = KeypadWidget.themeDk(c, p);", 1)
    _b = _b.replace("    v.setInt(R.id.card, \"setBackgroundResource\", dk ? R.drawable.w_card_dark : R.drawable.w_card);",
                    "    v.setInt(R.id.card, \"setBackgroundResource\", dk ? R.drawable.w_card_dark : R.drawable.w_card);\n"
                    "    v.setTextColor(R.id.amt, dk ? 0xFFFFFFFF : 0xFF0B0C0D);\n"
                    "    v.setTextColor(R.id.hint, dk ? 0xD9FFFFFF : 0x99101626);", 1)
open(_bj, 'w', encoding='utf-8').write(_b)

_mj = 'android/src/com/masrofi/app/MainActivity.java'
_m = open(_mj, encoding='utf-8').read()
if 'themeDkResolve' not in _m:
    _m = _m.replace("          boolean dk = \"dark\".equals(t); Window w = getWindow();",
                    "          boolean dk = themeDkResolve(t); Window w = getWindow();", 1)
    _m = _m.replace("  @Override protected void onPause() { super.onPause(); CookieManager.getInstance().flush(); }",
                    "  @Override protected void onPause() { super.onPause(); CookieManager.getInstance().flush(); }\n"
                    "  boolean themeDkResolve(String t) {\n"
                    "    if (\"dark\".equals(t)) return true;\n"
                    "    if (\"system\".equals(t)) return (getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK) == android.content.res.Configuration.UI_MODE_NIGHT_YES;\n"
                    "    return false;\n  }\n"
                    "  @Override public void onConfigurationChanged(android.content.res.Configuration nc) {\n"
                    "    super.onConfigurationChanged(nc);\n"
                    "    if (\"system\".equals(getSharedPreferences(\"w\", MODE_PRIVATE).getString(\"theme\", \"light\"))) { BalanceWidget.refreshAll(this); KeypadWidget.refreshAll(this); }\n  }", 1)
open(_mj, 'w', encoding='utf-8').write(_m)


# ---- widget v3 "hero card": black card with serif STASH wordmark, cream/gold keys ----
import os as _os
def _wv(n, fill, rad, stroke=None):
    _s = '<stroke android:width="1dp" android:color="%s"/>' % stroke if stroke else ''
    _wx(n, '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="%s"/><corners android:radius="%s"/>%s</shape>' % (fill, rad, _s))
_wv('w_glass_panel', '#FFEFE8D8', '24dp', '#FFE0D5BE')
_wv('w_glass_panel_dark', '#FF101310', '24dp', '#FF232823')
_wv('w_glass_card', '#FF0B0C0D', '19dp')
_wv('w_glass_card_dark', '#FF0B0C0D', '19dp', '#FF232823')
_wv('w_glass_key', '#FFFFFDF9', '14dp', '#FFE4DBC7')
_wv('w_glass_key_dark', '#FF1C211B', '14dp', '#FF2A3029')
_wv('w_catp', '#00000000', '12dp', '#FFD9CEB6')
_wv('w_catpd', '#00000000', '12dp', '#FF2A3029')
_wps = _re.findall(r' d="([^"]+)"', _WM) if '_re' in globals() else re.findall(r' d="([^"]+)"', _WM)
_vec = ('<?xml version="1.0" encoding="utf-8"?><vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="100dp" android:height="21dp" android:viewportWidth="3402" android:viewportHeight="714">'
        '<group android:translateY="714" android:scaleY="-1">' +
        ''.join('<path android:fillColor="#FFF3F0E7" android:strokeColor="#FFF3F0E7" android:strokeWidth="9" android:pathData="%s"/>' % d.strip() for d in _wps) +
        '</group></vector>')
open('android/res/drawable/stash_wordmark.xml', 'w', encoding='utf-8').write(_vec)
if _os.path.exists('android/res/drawable-nodpi/stash_wm.png'): _os.remove('android/res/drawable-nodpi/stash_wm.png')

_lx = open('android/res/layout/widget_keypad.xml', encoding='utf-8').read()
_lx = _lx.replace('@drawable/stash_wm', '@drawable/stash_wordmark').replace('android:layout_width="64dp" android:layout_height="30dp"', 'android:layout_width="100dp" android:layout_height="22dp"')
_lx = _lx.replace('android:textSize="22sp"', 'android:textSize="30sp"').replace('android:padding="9dp"', 'android:padding="13dp"')
_lx = _lx.replace('android:layout_margin="2dp"', 'android:layout_margin="3dp"')
open('android/res/layout/widget_keypad.xml', 'w', encoding='utf-8').write(_lx)

_k = open(_kj, encoding='utf-8').read()
_k = _k.replace('v.setTextViewText(R.id.disp, (a.isEmpty() ? "0" : a) + " ج.م");',
  'android.text.SpannableString ds = new android.text.SpannableString((a.isEmpty() ? "0" : a) + " ج.م"); int ul = ds.length();\n'
  '    ds.setSpan(new android.text.style.ForegroundColorSpan(0xFFE9C86A), ul - 4, ul, 0); ds.setSpan(new android.text.style.RelativeSizeSpan(0.42f), ul - 4, ul, 0);\n'
  '    v.setTextViewText(R.id.disp, ds);')
_k = _k.replace('v.setTextColor(R.id.status, dk ? 0x99FFFFFF : 0x99101626);', 'v.setTextColor(R.id.status, 0xFFB9BDAF);')
_k = _k.replace('v.setTextColor(R.id.disp, dk ? 0xFFFFFFFF : 0xFF0B0C0D);', 'v.setTextColor(R.id.disp, 0xFFF3F0E7);')
_k = _k.replace('v.setFloat(R.id.wm, "setAlpha", 0.22f);', 'v.setFloat(R.id.wm, "setAlpha", 1f);')
_k = _k.replace('v.setTextColor(kk, dk ? 0xFFFFFFFF : 0xFF0B0C0D);', 'v.setTextColor(kk, dk ? 0xFFF3F0E7 : 0xFF1C1B17);')
_k = _k.replace('    addCats(c, v, cats(c), dk);', '    v.setTextColor(R.id.kdel, dk ? 0xFFE9C86A : 0xFFB98F3E);\n    addCats(c, v, cats(c), dk);', 1)
_k = _k.replace('b.setTextColor(R.id.catb, dk ? 0xFFFFFFFF : 0xFF0B0C0D);', 'b.setTextColor(R.id.catb, dk ? 0xFFE6E3D8 : 0xFF2B2A25);')
open(_kj, 'w', encoding='utf-8').write(_k)

# ---- widget theme: its own setting (System default), independent of the app theme ----
_k = open(_kj, encoding='utf-8').read()
_old = '  static boolean themeDk(Context c, SharedPreferences p) {\n    String t = p.getString("theme", "light");'
assert _old in _k
_k = _k.replace(_old, '  static boolean themeDk(Context c, SharedPreferences p) {\n    String t = p.getString("wtheme", "system");', 1)
open(_kj, 'w', encoding='utf-8').write(_k)

_m = open(_mj, encoding='utf-8').read()
if 'public void wtheme(' not in _m:
    _anchor = '      @JavascriptInterface public String updateInfo()'
    assert _anchor in _m
    _m = _m.replace(_anchor,
      '      @JavascriptInterface public void wtheme(final String t) {\n'
      '        String v = ("dark".equals(t) || "light".equals(t)) ? t : "system";\n'
      '        getSharedPreferences("w", MODE_PRIVATE).edit().putString("wtheme", v).apply();\n'
      '        runOnUiThread(new Runnable() { public void run() { BalanceWidget.refreshAll(MainActivity.this); KeypadWidget.refreshAll(MainActivity.this); } });\n'
      '      }\n' + _anchor, 1)
    _o2 = '.getString("theme", "light"))) { BalanceWidget.refreshAll(this)'
    assert _o2 in _m
    _m = _m.replace(_o2, '.getString("wtheme", "system"))) { BalanceWidget.refreshAll(this)', 1)
open(_mj, 'w', encoding='utf-8').write(_m)

_aj = open('web/app.js', encoding='utf-8').read()
if 'function wthemeBar(' not in _aj:
    _fn = ('function wthemeBar(){var p=(window.__wthemePref||"system");var L=[["system","النظام"],["dark","غامق"],["light","فاتح"]];\n'
           'return \'<div class="themebar"><b>الويدجت</b><div class="seg">\'+L.map(function(x){return \'<button class="thm\'+(x[0]===p?\' on\':\'\')+\'" data-act="wthemeSet" data-v="\'+x[0]+\'">\'+x[1]+\'</button>\'}).join(\'\')+\'</div></div>\'}\n'
           '(function(){var p="system";try{p=localStorage.getItem("masrofi.wtheme")||"system"}catch(e){}if(p!=="dark"&&p!=="light")p="system";window.__wthemePref=p;\n'
           'window.__setWTheme=function(v){if(v!=="dark"&&v!=="light")v="system";window.__wthemePref=v;try{localStorage.setItem("masrofi.wtheme",v)}catch(e){}try{if(window.Android&&window.Android.wtheme)window.Android.wtheme(v)}catch(e){}}})();\n')
    assert 'function themeBar(){' in _aj
    _aj = _aj.replace('function themeBar(){', _fn + 'function themeBar(){', 1)
    assert '${themeBar()}' in _aj
    _aj = _aj.replace('${themeBar()}', '${themeBar()}${wthemeBar()}', 1)
    _h = "  if (a === 'themeSet') {"
    assert _h in _aj
    _aj = _aj.replace(_h, "  if (a === 'wthemeSet') { window.__setWTheme(d.v || 'system'); render(); return; }\n" + _h, 1)
    _r = "\nrender();\nwindow.__day();\n})();"
    assert _r in _aj
    _aj = _aj.replace(_r, "\ntry { if (window.Android && window.Android.wtheme) window.Android.wtheme(window.__wthemePref || 'system'); } catch (e) {}" + _r, 1)
    open('web/app.js', 'w', encoding='utf-8').write(_aj)
open('web/style.css', 'a').write('\n.themebar+.themebar{margin-top:-6px}\n')

# ---- polish pass: motion, tabular numbers, designed empty states, haptics, press states ----
_CSS_P = r'''
:root{--ease:cubic-bezier(.22,.8,.2,1)}
body{font-variant-numeric:tabular-nums lining-nums;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
input,textarea,.field{-webkit-user-select:text;user-select:text}
button,[data-act]{touch-action:manipulation}
.display,.big,.amt,.rv,.v,.tile b,.gpct,.gf span,.pieh span,.hkey,.key,.item .t span{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum" 1,"lnum" 1}
.display{white-space:nowrap}
.hero .amt,.wallet .amt{flex-wrap:nowrap;white-space:nowrap}
.row,.tile,.cat,.opt,.goal,.grph,.hkey,.key,.hchip,.chip,.btn,.tab,.x,.del,.clr,.thm,.plus,.esb,.updbar button{transition:transform .16s var(--ease),background-color .18s var(--ease),box-shadow .22s var(--ease),opacity .16s var(--ease),color .16s var(--ease),filter .16s var(--ease)}
.row:active,.tile:active,.cat:active,.opt:active,.goal:active,.grph:active,.hkey:active,.key:active,.chip:active,.btn:active,.tab:active,.x:active,.thm:active,.plus:active,.hchip:active,.esb:active,.clr:active{transform:scale(.965)}
.row:active,.opt:active,.grph:active,.tile:active,.goal:active{opacity:.86}
.btn:not(:disabled):active{filter:brightness(.93)}
.btn:disabled{opacity:.42}
.field{transition:box-shadow .2s var(--ease),background-color .2s var(--ease)}
.field:focus{box-shadow:inset 0 0 0 1.5px var(--ink2)}
@keyframes itemIn{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:none}}
.screen.enter>*{animation:itemIn .42s var(--ease) both}
.screen.enter>*:nth-child(2){animation-delay:.04s}.screen.enter>*:nth-child(3){animation-delay:.08s}.screen.enter>*:nth-child(4){animation-delay:.12s}.screen.enter>*:nth-child(5){animation-delay:.16s}.screen.enter>*:nth-child(6){animation-delay:.2s}.screen.enter>*:nth-child(n+7){animation-delay:.24s}
.sheet{animation-duration:.36s;animation-timing-function:var(--ease)}
.scrim{animation-duration:.26s}
.es{margin:6px 0;padding:34px 24px 30px;text-align:center;border-radius:24px;background:#fff;box-shadow:inset 0 0 0 1px var(--line);display:flex;flex-direction:column;align-items:center;gap:6px}
.es .esi{width:60px;height:60px;border-radius:20px;background:#F2EBDD;color:#B98F3E;display:grid;place-items:center;margin-bottom:10px}
.es b{font-size:17px;font-weight:800;color:var(--ink)}
.es span{font-size:13.5px;font-weight:600;color:var(--ink3);line-height:1.7;max-width:240px}
.es .esb{margin-top:14px;border:0;background:#0B0C0D;color:#F3F0E7;border-radius:999px;padding:12px 22px;font-family:inherit;font-size:14px;font-weight:800}
.lst+.es,.sec+.es{margin:4px 16px}
.hero .amt.mk{align-items:center}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;transition-duration:.01ms!important}}
'''
_CSS_PD = r'''
.es{background:#1C211B;box-shadow:inset 0 0 0 1px rgba(243,240,231,.09)}
.es .esi{background:#262B23;color:#E9C86A}
.es b{color:#F3F0E7}.es span{color:#AEB4A6}
.es .esb{background:#F3F0E7;color:#101310}
.opt b,.row .rt b,.row .rv,.item2 .t b{color:#F3F0E7}
.opt span,.row .rt span{color:#AEB4A6}
'''
open('web/style.css', 'a', encoding='utf-8').write(_CSS_P)
open('web/dark.css', 'a', encoding='utf-8').write(_CSS_PD)

_ih = open('web/index.html', encoding='utf-8').read()
_bt = 'window.__theme=dk?"dark":"light";'
if _bt in _ih and 'documentElement.style.backgroundColor' not in _ih:
    _ih = _ih.replace(_bt, _bt + 'try{document.documentElement.style.backgroundColor=dk?"#101310":"#EEF0F2"}catch(e){}', 1)
open('web/index.html', 'w', encoding='utf-8').write(_ih)

_aj = open('web/app.js', encoding='utf-8').read()
if 'function emptyBlock(' not in _aj:
    _eb = ('function emptyBlock(i,t,s,a){return \'<div class="es"><div class="esi">\'+ic(i,26)+\'</div><b>\'+t+\'</b><span>\'+s+\'</span>\'+(a?\'<button class="esb" data-act="\'+a[0]+\'"\'+(a[2]||\'\')+\'>\'+a[1]+\'</button>\':\'\')+\'</div>\'}\n')
    _aj = _aj.replace('function wthemeBar(){', _eb + 'function wthemeBar(){', 1)
    _o = '`<div class="empty2">لسه مفيش حركات</div>`'
    assert _o in _aj
    _aj = _aj.replace(_o, "(homeFilter ? emptyBlock('receipt', 'مفيش مصروفات في ' + esc(catOf(homeFilter).name), 'جرّب قسم تاني أو ارجع للكل', ['hfilter', 'عرض الكل', ' data-id=\"\"']) : emptyBlock('receipt', 'لسه مفيش حركات', 'أول مصروف تسجله هيظهر هنا'))", 1)
    _o = '`<div class="card"><div class="empty">لسه مفيش مصروفات<br>سجّل أول واحد من الرئيسية</div></div>`'
    assert _o in _aj
    _aj = _aj.replace(_o, "emptyBlock('receipt', 'لسه مفيش مصروفات', 'كل مصروف بتسجله بيتجمع هنا حسب القسم', ['tab', 'سجّل أول مصروف', ' data-id=\"home\"'])", 1)
    _o = '`<div class="card"><div class="empty">التحويشة فاضية<br>دوس + واختار "قبض جديد"</div></div>`'
    assert _o in _aj
    _aj = _aj.replace(_o, "emptyBlock('save', 'التحويشة فاضية', 'اضغط \"ضيف للتحويشة\" فوق وسجّل أول مبلغ')", 1)
    _o = '<div class="amt" data-act="walletTap">${reveal'
    if _o in _aj: _aj = _aj.replace(_o, '<div class="amt${reveal ? \'\' : \' mk\'}" data-act="walletTap">${reveal', 1)
    _o = "  app.innerHTML = body + updBanner()"
    assert _o in _aj
    _aj = _aj.replace(_o, "  app.innerHTML = (tab !== window.__lt ? body.replace('class=\"screen', 'class=\"screen enter') : body) + updBanner()", 1)
    _o = "  if (!sheet) shown = null;\n  syncHist();"
    assert _o in _aj
    _aj = _aj.replace(_o, "  window.__lt = tab;\n" + _o, 1)
    _o = 'function addExpense(e) { S.expenses.unshift(e);'
    assert _o in _aj
    _aj = _aj.replace(_o, "function addExpense(e) { try { window.__hap && window.__hap('confirm'); } catch (x) {} S.expenses.unshift(e);", 1)
    _hp = ("\n(function(){var last=0;function hap(k){var t=Date.now();if(t-last<25)return;last=t;try{if(window.Android&&window.Android.haptic){window.Android.haptic(k)}else if(navigator.vibrate){navigator.vibrate(k==='confirm'?[10,30,12]:8)}}catch(e){}}\n"
           "window.__hap=hap;document.addEventListener('pointerdown',function(ev){var t=ev.target.closest&&ev.target.closest('.key,.hkey,.hchip,.chip,.tab,.tile,.cat,.btn,.row,.opt,.thm,.plus,.grph,.esb,.clr');if(t)hap('tap')},{passive:true})})();")
    _r = "\nrender();\nwindow.__day();\n})();"
    assert _r in _aj
    _aj = _aj.replace(_r, _hp + _r, 1)
    open('web/app.js', 'w', encoding='utf-8').write(_aj)

_m = open(_mj, encoding='utf-8').read()
if 'public void haptic(' not in _m:
    _anchor = '      @JavascriptInterface public void wtheme('
    assert _anchor in _m
    _m = _m.replace(_anchor,
      '      @JavascriptInterface public void haptic(final String k) {\n'
      '        runOnUiThread(new Runnable() { public void run() { try {\n'
      '          boolean hi = android.os.Build.VERSION.SDK_INT >= 30;\n'
      '          int c = "confirm".equals(k) ? (hi ? android.view.HapticFeedbackConstants.CONFIRM : android.view.HapticFeedbackConstants.LONG_PRESS) : android.view.HapticFeedbackConstants.KEYBOARD_TAP;\n'
      '          web.performHapticFeedback(c);\n'
      '        } catch (Throwable t) {} } });\n'
      '      }\n' + _anchor, 1)
open(_mj, 'w', encoding='utf-8').write(_m)

# ---- Stash Astelar presentation (web and Android build outputs) ----
from pathlib import Path as _Path
import base64 as _base64, zlib as _zlib

def _edit(path, fn):
    p = _Path(path)
    original = p.read_text(encoding='utf-8')
    p.write_text(fn(original), encoding='utf-8')

def _change(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b, 1)

def _ast_markup(s):
    a = '<button class="bell" data-act="acctOpen"'
    assert a in s
    s = s.replace(a, '${wordmark()}\n        ' + a, 1)
    _wm = _WM.replace('class="spwm"','class="hero-word"')
    s = _change(s, 'const homeView = () => {', 'const wordmark = () => ' + repr('<span class="wmlock">' + _wm + '<i class="wmby">BY AHMED ALY</i></span>') + ';\n\nconst homeView = () => {')
    s = _change(s, '${ic(i, 21)}</i></button>', '${ic(i, 21)}</i><span class="navlabel">${l}</span></button>')
    return s

_edit('web/app.js', _ast_markup)

_CU = r"""
/* motion: screen entrance + balance count-up (GPU only, off under reduced motion) */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const parseNum = s => { const m = String(s).replace(/[^0-9.]/g, ''); return m ? parseFloat(m) : null; };
  let lastVal = null, busy = false;

  const paint = (el, v) => { if (el && el.firstChild && el.firstChild.nodeType === 3) el.firstChild.nodeValue = money(v); };

  function count(el, from, to) {
    const t0 = performance.now(), dur = 720;
    busy = true;
    const step = now => {
      const k = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      paint(document.querySelector('.hero .amt'), k < 1 ? from + (to - from) * e : to);
      if (k < 1) requestAnimationFrame(step); else busy = false;
    };
    requestAnimationFrame(step);
  }

  function tick() {
    const home = document.querySelector('.screen.home');
    if (home) {
      ensurePin(); syncPin();
      if (home.scrollTop === 0) {
        const hh = home.querySelector('.hero');
        if (hh && !hh.dataset.hh) {
          const px = Math.round(hh.offsetHeight);
          if (px > 40) { hh.dataset.hh = px; home.style.setProperty('--hh', px + 'px'); }
        }
      }
    }
    if (busy) return;
    const el = document.querySelector('.hero .amt');
    if (!el || !el.firstChild || el.firstChild.nodeType !== 3) { if (!el) lastVal = null; return; }
    const v = parseNum(el.firstChild.nodeValue);
    if (v === null) { lastVal = null; return; }
    if (lastVal === null) { lastVal = v; return; }
    if (Math.abs(v - lastVal) < 0.005) return;
    const from = lastVal; lastVal = v;
    if (!RM.matches) count(el, from, v);
  }

  /* 3D tilt on the hero: follows the pull gesture and the wheel, springs back */
  const heroEl = () => document.querySelector('.screen.home .hero');
  let tiltTimer = 0, pulled = 0;
  const spring = 'transform .55s cubic-bezier(.34,1.56,.64,1)';
  const tilt = (deg, tr) => {
    const h = heroEl(); if (!h) return;
    if (tr) h.style.transition = tr;
    if (deg) h.style.setProperty('transform', 'perspective(1100px) rotateX(' + deg.toFixed(2) + 'deg) scale(1.006)', 'important');
    else h.style.removeProperty('transform');
  };
  let touchY = null;
  const tiltFrom = d => tilt(Math.max(-3.5, Math.min(3.5, d / 34)), 'transform .12s linear');
  document.addEventListener('touchstart', e => {
    if (RM.matches || !e.touches || e.touches.length !== 1) return;
    const scr = document.querySelector('#app .screen'); if (!scr || scr.scrollTop > 0) return;
    if (e.target.closest && e.target.closest('.sheet,.scrim,.tabs')) return;
    touchY = e.touches[0].clientY;
  }, { passive: true });
  document.addEventListener('touchmove', e => {
    if (touchY === null || !e.touches || !e.touches.length) return;
    tiltFrom(Math.max(-60, Math.min(180, e.touches[0].clientY - touchY)));
  }, { passive: true });
  const endTilt = () => { if (touchY === null) return; touchY = null; tilt(0, spring); };
  document.addEventListener('touchend', endTilt, { passive: true });
  document.addEventListener('touchcancel', endTilt, { passive: true });
  document.addEventListener('wheel', e => {
    if (RM.matches || !heroEl()) return;
    const deg = Math.max(-3, Math.min(3, e.deltaY / 60));
    tilt(deg, 'transform .4s cubic-bezier(.22,.9,.24,1)');
    clearTimeout(tiltTimer);
    tiltTimer = setTimeout(() => tilt(0, spring), 150);
  }, { passive: true });

  /* refresh feedback: shimmer while syncing, pulse when it lands */
  let ptr = document.getElementById('ptr');
  if (ptr) {
    new MutationObserver(() => {
      const h = heroEl(); if (!h) return;
      const running = /\u0628\u064a\u062a\u062d\u062f\u0651\u062b/.test(ptr.textContent || '');
      if (running) { h.classList.add('syncing'); }
      else if (h.classList.contains('syncing')) { h.classList.remove('syncing'); }
    }).observe(ptr, { attributes: true, childList: true, characterData: true, subtree: true });
  }

  /* collapsing hero + pinned balance bar, driven by scroll position only */
  function ensurePin() {
    const scr = document.querySelector('.screen.home');
    if (!scr) return null;
    let p = scr.querySelector('#stashpin');
    if (!p) {
      p = document.createElement('div');
      p.id = 'stashpin';
      p.innerHTML = '<div class="in"><span class="pl">\u0627\u0644\u0645\u062d\u0641\u0638\u0629</span><b class="pv">0</b><span class="pu">\u062c.\u0645</span></div>';
      scr.insertBefore(p, scr.firstChild);
    }
    return p;
  }
  function syncPin() {
    const h = document.querySelector('.screen.home .hero .amt');
    const p = document.getElementById('stashpin');
    if (!h || !p) return;
    const b = p.querySelector('.pv'); if (!b) return;
    const v = (h.textContent || '').replace(/\u062c\.\u0645/g, '').trim();
    if (b.textContent !== v) b.textContent = v;
  }
  let scrRef = null, scrTop = 0, rafPending = false, idleTimer = 0;
  const applyScroll = () => {
    rafPending = false;
    const scr = scrRef; if (!scr) return;
    const raw = RM.matches ? 0 : Math.max(0, Math.min(1, (scrTop - 24) / 360));
    const k = raw * raw * (3 - 2 * raw);
    scr.style.setProperty('--k', k.toFixed(3));
    const p = document.getElementById('stashpin');
    if (p) p.classList.toggle('on', k > 0.30);
  };
  document.addEventListener('scroll', e => {
    const scr = e.target;
    if (!scr || !scr.classList || !scr.classList.contains('home')) return;
    scrRef = scr; scrTop = scr.scrollTop;
    if (!rafPending) { rafPending = true; requestAnimationFrame(applyScroll); }
    if (!scr.classList.contains('scrolling')) scr.classList.add('scrolling');
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => { const c = document.querySelector('.screen.home.scrolling'); if (c) c.classList.remove('scrolling'); }, 140);
  }, { passive: true, capture: true });

  let tickPend = 0;
  const scheduleTick = () => { if (tickPend) return; tickPend = requestAnimationFrame(() => { tickPend = 0; tick(); }); };
  new MutationObserver(scheduleTick).observe(document.body, { subtree: true, childList: true, characterData: true });
  scheduleTick();
})();
"""

def _countup(s):
    a = '\nrender();\nwindow.__day();\n})();'
    assert s.count(a) == 1, s.count(a)
    return s.replace(a, _CU + a, 1)

_edit('web/app.js', _countup)

def _avatar(s):
    a = """const avaHtml = () => {
  const a = accObj();
  if (a.av) return `<img class="ava" src="${a.av}" alt="" width="48" height="48">`;
  if (isPrimary()) return '<img class="ava" src="avatar.jpg" alt="" width="48" height="48" decoding="async">';
  return `<div class="ava ava-l">${esc((accName() || '?').trim().charAt(0))}</div>`;
};"""
    b = """const MONO_AVA = '<svg class="ava-mono" viewBox="0 0 36 36" width="36" height="36" aria-hidden="true"><defs><linearGradient id="avg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8B6BFF"/><stop offset="1" stop-color="#D98AC2"/></linearGradient></defs><circle cx="18" cy="18" r="17" fill="none" stroke="url(#avg1)" stroke-width="2.2"/><circle cx="18" cy="18" r="14.2" fill="#241B44"/><text x="18" y="23.6" text-anchor="middle" font-family="Georgia,serif" font-size="15" fill="#F4EEFF">A</text></svg>';
const avMode = () => { try { return localStorage.getItem('masrofi.av') || 'mono'; } catch (e) { return 'mono'; } };
const avaHtml = () => {
  const a = accObj();
  if (avMode() === 'mono') return MONO_AVA;
  if (a.av) return `<img class="ava" src="${a.av}" alt="" width="48" height="48">`;
  if (isPrimary()) return '<img class="ava" src="avatar.jpg" alt="" width="48" height="48" decoding="async">';
  return `<div class="ava ava-l">${esc((accName() || '?').trim().charAt(0))}</div>`;
};"""
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, b, 1)
    k = '<div class="card">${ACC.list.map(a =>'
    assert s.count(k) == 1
    pick = ('<div class="avpick"><span>صورة الحساب</span>'
            '<button class="chip${avMode() === \'mono\' ? \' on\' : \'\'}" data-act="avMode" data-v="mono">A</button>'
            '<button class="chip${avMode() === \'photo\' ? \' on\' : \'\'}" data-act="avMode" data-v="photo">الصورة</button></div>'
            + k)
    s = s.replace(k, pick, 1)
    h = "  else if (a === 'syncNow') { window.__sync.pull(); }"
    assert s.count(h) == 1
    s = s.replace(h, h + "\n  else if (a === 'avMode') { try { localStorage.setItem('masrofi.av', t.dataset.v); } catch (e) {} render(); }", 1)
    return s

_edit('web/app.js', _avatar)

def _photo(s):
    a = "    sheet = null; toast('اتحفظت الصورة');"
    assert s.count(a) == 1, s.count(a)
    return s.replace(a, "    sheet = null; try { localStorage.setItem('masrofi.av', 'photo'); } catch (err) {} toast('اتحفظت الصورة'); render();", 1)

_edit('web/app.js', _photo)

def _splash(s):
    a = 'setTimeout(kill,1950)'
    assert s.count(a) == 1, s.count(a)
    return s.replace(a, 'setTimeout(kill,3600)', 1)

_edit('web/index.html', _splash)

def _today(s):
    a = """  const tlist = S.expenses.filter(e => new Date(e.ts).toDateString() === td);
  const ttot = tlist.reduce((a, b) => a + b.total, 0);
  const bycat = id => tlist.filter(e => e.cat === id).reduce((a, b) => a + b.total, 0);"""
    assert s.count(a) == 1, s.count(a)
    b = """  const d0 = new Date(); d0.setHours(0, 0, 0, 0); const t0ms = d0.getTime();
  let ttot = 0; const tcat = {};
  for (const e of S.expenses) { if (e.ts >= t0ms) { ttot += e.total; tcat[e.cat] = (tcat[e.cat] || 0) + e.total; } }
  const bycat = id => tcat[id] || 0;"""
    return s.replace(a, b, 1)

_edit('web/app.js', _today)
_edit('web/index.html', lambda s: s.replace('#0B0C0D', '#111022').replace('#E8EAEC','#FAF8FF').replace('#EEF0F2','#FAF8FF').replace('m.content=dk?"#111022":"#FAF8FF"}', 'm.content=dk?"#111022":"#FAF8FF";document.documentElement.dataset.theme=dk?"dark":"light"}'))
_edit('web/dark.html', lambda s: s.replace('#0f1626','#111022').replace('window.__theme=t;', 'window.__theme=t;document.documentElement.dataset.theme=t;'))
for _af in ('index.html','dark.html'):
    _edit('web/'+_af, lambda s: re.sub(r'<link rel="preconnect"[^>]*>\s*|<link href="https://fonts.googleapis.com[^>]*>\s*', '', s))
_edit('web/manifest.json', lambda s: s.replace('#0b0c0d','#111022').replace('#0B0C0D','#111022').replace('#E8EAEC','#FAF8FF'))

for _dark, _tail in ((False, ''), (True,'_dark')):
    _g = ('#FF4B3E83','#FF292047','#FF161229') if not _dark else ('#FF40336C','#FF261A40','#FF151127')
    _gradient = '<shape xmlns:android="http://schemas.android.com/apk/res/android"><gradient android:startColor="%s" android:centerColor="%s" android:endColor="%s" android:angle="270"/><corners android:radius="24dp"/></shape>' % _g
    _wx('w_card'+_tail,_gradient)
    if _dark:
        _wx('w_card_dark','<layer-list xmlns:android="http://schemas.android.com/apk/res/android"><item><shape><solid android:color="#FF1B1D33"/><corners android:radius="24dp"/></shape></item><item><shape><gradient android:type="radial" android:centerX="0.42" android:centerY="0.04" android:gradientRadius="92%p" android:startColor="#66BEC0D6" android:endColor="#00000000"/><corners android:radius="24dp"/></shape></item></layer-list>')
    _wx('w_glass_card'+_tail,_gradient.replace('24dp','18dp'))
    _wv('w_glass_panel'+_tail, '#FF1A1930' if _dark else '#FFFFFFFF', '24dp', '#FF36324F' if _dark else '#FFE2DDEF')
    _wv('w_glass_key'+_tail, '#FF111022' if _dark else '#FFFAF8FF', '14dp', '#FF746A99' if _dark else '#FFA097B7')
    _wv('w_catpd' if _dark else 'w_catp', '#FF292141' if _dark else '#FFEEE8FF', '24dp', '#FF746A99' if _dark else '#FFA097B7')
    _wv('w_plus'+_tail, '#FF6341D4', '28dp')

_edit(_kj, lambda s: s.replace('0xFFE9C86A','0xFFE2D8FA').replace('0xFFB9BDAF','0xFFE2D8FA').replace('0xFFF3F0E7','0xFFF4F1FF').replace('0xFF1C1B17','0xFF17142C').replace('0xFFE6E3D8','0xFFDFCFFF').replace('0xFF2B2A25','0xFF4D2EA8').replace('0x99FFFFFF : 0x99101626','0xFFDFCFFF : 0xFF4D2EA8').replace('0xFFE2D8FA : 0xFFB98F3E','0xFFDFCFFF : 0xFF4D2EA8'))
_edit(_kj, lambda s:s.replace('b.setTextViewText(R.id.catb, "المزيد");', 'b.setTextViewText(R.id.catb, "المزيد");\n      b.setInt(R.id.catb, "setBackgroundResource", dk ? R.drawable.w_catpd : R.drawable.w_catp);'))
_edit(_bj, lambda s: s.replace('dk ? 0xFF7EA3F2 : 0xFF3D5FD0','0xFFFFFFFF').replace('dk ? 0xFFFFFFFF : 0xFF0B0C0D','0xFFF9F6FF').replace('dk ? 0xD9FFFFFF : 0x99101626','0xFFE2D8FA'))
_edit('android/res/layout/widget.xml', lambda s: s.replace('#ffffffe6','#FFE2D8FA').replace('#ffffffd9','#FFE2D8FA').replace('#3d5fd0','#FFFFFF').replace('    <TextView android:id="@+id/amt"','    <ImageView android:layout_width="40dp" android:layout_height="9dp" android:src="@drawable/stash_wordmark" android:scaleType="fitCenter" android:importantForAccessibility="no"/>\n    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="BY AHMED ALY" android:textColor="#FFB9B0D0" android:textSize="6sp" android:letterSpacing="0.22" android:paddingTop="1dp" android:importantForAccessibility="no"/>\n    <TextView android:id="@+id/amt"'))
_edit('android/res/drawable/stash_wordmark.xml',lambda s:s.replace('#FFF3F0E7','#FFF4EEFF'))
_edit(_mj, lambda s:s.replace('#0f1626','#111022').replace('#d8e1fa','#FAF8FF').replace('#e3e8f8','#FAF8FF'))
_edit('android/src/com/masrofi/app/ReminderReceiver.java', lambda s:s.replace('setContentTitle("Wallet")','setColor(0xFF6341D4).setContentTitle("Stash")').replace('تذكير هادي من Wallet','تذكير هادي من Stash'))
_Path('notes.txt').write_text('',encoding='utf-8')

with open("web/style.css", "a", encoding="utf-8") as _ff:
    _ff.write("\n/* Astelar */\n:root[data-theme=dark]{--keyline:#756A99;--destructive:#A52648;--ag:#111022;--as:#1a1930;--ai:#f4f1ff;--am:#bcb4d4;--ar:#36324f;--at:#292141;--accent:#d0bfff;--primary:#6341d4;--plus:#86e0b5;--danger:#ffa8c2;--c1:#a38af8;--c2:#80a4e4;--c3:#e291c2;--c4:#9884ba;--sheetTint:#37275a;--mesh:radial-gradient(ellipse 168% 74% at 46% -16%,rgba(194,196,218,.56),transparent 80%),radial-gradient(ellipse 200% 50% at 50% 40%,rgba(150,150,190,.16),transparent 85%),radial-gradient(ellipse 70% 34% at 92% 100%,rgba(186,140,186,.20),transparent 82%),linear-gradient(180deg,#1E2038 0%,#242541 30%,#2A2A4C 52%,#1E1D38 76%,#15142B 100%);}\n:root{--keyline:#AAA0BF;--destructive:#A52648;--ag:#faf8ff;--as:#ffffff;--ai:#17142c;--am:#5f5978;--ar:#e2ddef;--at:#eee8ff;--accent:#5937bb;--primary:#6341d4;--plus:#18734e;--danger:#a83458;--c1:#7758e5;--c2:#547cc6;--c3:#ba5a94;--c4:#796999;--sheetTint:#e4dcff;--mesh:radial-gradient(ellipse 100% 72% at 98% -35%,#c394bf,transparent 89%),radial-gradient(ellipse 115% 92% at 18% -29%,#819bf5,transparent 77%),linear-gradient(160deg,#524080,#2a214d 44%,#16122e 78%);}\nhtml body{background:var(--ag)!important;color:var(--ai)!important;overscroll-behavior-y:none!important}\nbody::before{display:none!important}\n#app,.screen:not(.home){background:var(--ag)!important}\n#app,.sheet,button,input{font-family:Manrope,'IBM Plex Sans Arabic',sans-serif}\n.screen:not(.home){padding-inline:17px}\n.screen:not(.home) h1{font-size:25px;margin:4px 2px 13px;color:var(--ai)!important;line-height:1.5;letter-spacing:-.025em}\n.hero,.sumcard{background:var(--mesh) !important;color:#faf8ff!important;border:0!important;box-shadow:none!important}\n.hero{padding:calc(env(safe-area-inset-top) + 14px) 18px 18px!important;border-radius:0 0 32px 32px!important}\n.hero::after{display:none!important}\n.hero{position:relative!important;overflow:hidden!important}\n.hero::before{content:'';position:absolute;inset:-22% -14%;z-index:0;pointer-events:none;background:radial-gradient(ellipse 56% 40% at 50% 54%,rgba(156,152,210,.26),transparent 72%);animation:stashDrift 7s ease-in-out infinite alternate;will-change:transform}\n.hero>*{position:relative;z-index:1}\n@keyframes stashDrift{from{transform:translate3d(-6%,3%,0) scale(1)}to{transform:translate3d(6%,-3%,0) scale(1.09)}}\n@media(prefers-reduced-motion:reduce){.hero::before{animation:none!important;transform:none!important}}\n.hero .htop{min-height:38px}\n.hero .htop .ava,.hero .htop .bell{width:36px;height:36px;background:#231b44!important;color:#f6f3ff!important;border:1px solid #77668d!important}\n.hero .hero-word{width:44px;height:auto;color:#fbf2ff;pointer-events:none;opacity:.92}\n.hero .mid{margin-top:14px!important}\n.hero .lbl,.hero .sub,.hero .amt small,.hero .sav .r,.sumcard .sub,.sumcard small{color:#ded8ef!important}\n.hero .lbl{font-size:12px!important}.hero .sub{font-size:12px!important;margin-top:8px!important}\n.hero .amt{font-size:clamp(31px,11vw,48px)!important;letter-spacing:-.045em!important;direction:ltr!important;margin-top:7px!important}\n.hero .amt small{font-size:14px!important;letter-spacing:0!important}\n.hero .acts{margin-top:16px!important;gap:8px}\n.hero .btn.btn,.sumcard .btn,.btn.main,.btn.soft{border-radius:999px!important;box-shadow:none!important;font-size:14px!important}\n.hero .btn.out,.btn.main,.tabs .tab.on{background:var(--primary)!important;color:#fff!important;border:1px solid var(--primary)!important}\n.hero .btn.in,.sumcard .btn.soft{background:#302750!important;color:#faf8ff!important;border:1px solid #65577f!important}\n.btn.main:active,.hero .btn.out:active{background:#4c2cb2!important}\n.hero .sav{margin-top:14px!important;padding-top:10px!important;border-color:#7c69a265!important}\n.hero .sav .r{font-size:11px!important}\n.hero .sav .r b{color:#fff!important}\n.hero .sav .bar{background:#5a4c7a!important;height:5px!important}\n.hero .sav .bar i,.goal .gbar i{background:#a68dff!important}\n.catC{gap:7px!important;padding:0 16px!important;margin-top:13px!important}\n.catC .tile{padding:9px 5px!important;border:1px solid var(--ar)!important;background:var(--as)!important;border-radius:15px!important;box-shadow:none!important;justify-content:center!important}\n.catC .ti,.catC .tile.on .tn{color:var(--accent)!important}\n.catC .tile b{color:var(--ai)!important;font-size:13px!important;margin-top:3px!important}\n.catC .tn{color:var(--am)!important;font-size:11px!important;margin-top:0!important}\n.catC .bb{display:none!important}\n.catC .tile.on{border-color:var(--accent)!important;background:var(--at)!important}\n.sec{margin:17px 17px 5px!important}\n.sec h2,.sectitle{font-size:17px!important;font-weight:800;color:var(--ai)!important}\n.lst{gap:0!important;padding:0 17px!important}\n.row{border-radius:0!important;background:transparent!important;box-shadow:none!important;border-bottom:1px solid var(--ar)!important;padding:9px 0!important;min-height:56px}\n.row .ric,.grph .cd,.item .dot,.goal .gi{background:var(--at)!important;color:var(--accent)!important;border:none!important}\n.row .rt b,.item .t b,.pieh b,.grph .t b,.goal .gt b,.pl b,.piec b,.item .v{color:var(--ai)!important}\n.row .rt b,.row .rv,.grph .t b,.item .v{font-size:14px!important}\n.row .rt span,.item .t span,.pieh span,.grph .t span,.goal .gt span,.goal .gf,.pl span,.pl em,.piec span{color:var(--am)!important}\n.row .rt span{font-size:11px!important}\n.row .rv{color:var(--ai)!important}\n.tabs{left:14px!important;right:14px!important;bottom:calc(env(safe-area-inset-bottom) + 11px)!important;transform:none!important;width:auto!important;height:57px!important;padding:5px 6px!important;gap:3px!important;background:var(--as)!important;border:1px solid var(--ar)!important;border-radius:999px!important;box-shadow:0 5px 20px #1510321a!important}\n.tabs .tab{flex:1;width:auto!important;height:45px!important;display:flex!important;flex-direction:row!important;gap:5px!important;font-size:11px!important;color:var(--am)!important;white-space:nowrap}\n.tabs .tab i{color:var(--am)!important}\n.tabs .tab i svg{width:18px;height:18px}\n.tabs .tab.on,.tabs .tab.on i{color:#fff!important}\n.card,.opt,.sheet{background:var(--as)!important;border:1px solid var(--ar)!important;box-shadow:none!important}\n.card{border-radius:19px!important;margin-bottom:11px!important}\n.sumcard{background:var(--mesh)!important;border:0!important;padding:15px 17px!important;text-align:center!important}\n.sumcard .big{color:#fff!important;font-size:36px!important;line-height:1.2;letter-spacing:-.035em;direction:ltr}\n.sumcard .big small{font-size:13px!important;letter-spacing:0!important}\n.sumcard .acts{margin-top:10px!important}.sumcard .btn{height:44px!important}\n.piecard{padding:13px 14px!important}.pieh b{font-size:15px!important}\n.grp{border-radius:15px!important;margin-bottom:7px!important}\n.grph{padding:9px 11px!important;min-height:52px!important;text-align:right}\n.grph .cd{width:33px;height:33px;border-radius:50%!important}\n.item,.grph .chev{background:transparent!important}\n.item{border-color:var(--ar)!important}\n.item .v.pos{color:var(--plus)!important}.item .del{color:var(--danger)!important}\n.goal .gpct{color:var(--accent)!important}.goal .gbar{background:var(--at)!important}\n.goal .gedit{background:var(--at)!important;color:var(--accent)!important}\n.goal .gf{font-size:12px!important}\n.piewrap circle:nth-of-type(1){stroke:var(--c1)}.piewrap circle:nth-of-type(2){stroke:var(--c2)}.piewrap circle:nth-of-type(3){stroke:var(--c3)}.piewrap circle:nth-of-type(4){stroke:var(--c4)}\n.pieleg .pl:nth-of-type(1) i{background:var(--c1)!important}.pieleg .pl:nth-of-type(2) i{background:var(--c2)!important}.pieleg .pl:nth-of-type(3) i{background:var(--c3)!important}.pieleg .pl:nth-of-type(4) i{background:var(--c4)!important}\n.sheet.full{background:radial-gradient(ellipse 120% 30% at 82% -2%,var(--sheetTint),transparent 85%),var(--as)!important;border:1px solid var(--ar)!important;border-radius:28px 28px 0 0!important;box-shadow:none!important}\n.shead h2{color:var(--ai)!important;font-size:20px!important}\n.grab{background:var(--am)!important;opacity:.55}\n.x,.field,.key,.key.fn,.sheet .btn.soft{background:var(--ag)!important;color:var(--ai)!important;border:1px solid var(--ar)!important;box-shadow:none!important}\n.field{font-size:15px!important}.field::placeholder{color:var(--am)!important}\n.sheet .display{color:var(--ai)!important;font-size:57px!important;letter-spacing:-.04em!important}\n.sheet .display small{color:var(--am)!important;font-size:15px!important;letter-spacing:0!important}\n.key,.key.fn{border-radius:17px!important;font-size:23px!important}\n.key:active,.chip.q:active{background:var(--at)!important;color:var(--accent)!important}\n.chip.q{background:var(--at)!important;color:var(--accent)!important;border:1px solid var(--ar)!important}\n.sheet .btn.main{height:54px!important;font-size:16px!important}\n.btn[disabled],.btn.main[disabled],.sheet .btn.main[disabled]{background:var(--ag)!important;color:var(--am)!important;border:1px solid var(--ar)!important}\n.scrim{background:#0e092a86!important}\n.hero,.sumcard{isolation:isolate}\n.hero .amt,.sumcard .big,.sheet .display{font-variant-numeric:tabular-nums lining-nums}\n.hero .amt small{font-size:13px!important}\n.hero .sav .r span{font-size:12px}\n.catC .bb{display:block!important;height:3px!important;background:var(--at)!important;margin:5px 4px 0!important;width:calc(100% - 8px)!important}\n.catC .bb i{background:var(--accent)!important}\n.pieleg .pl span,.goal .gf span,.item .v,.row .rv{unicode-bidi:isolate}\n.item .v,.row .rv{direction:ltr}\n.sheet:has([data-act=acctNew]){background:radial-gradient(ellipse 120% 31% at 85% 0%,var(--sheetTint),transparent 90%),var(--as)!important;border-radius:28px 28px 0 0!important;padding-top:13px!important}\n.sheet .wm-mini{color:var(--accent)!important}\n.sheet .sub,.themebar b{color:var(--am)!important}\n.themebar,.es{background:var(--as)!important;border:1px solid var(--ar)!important;box-shadow:none!important}\n.themebar .thm{background:var(--ag)!important;color:var(--am)!important;border:1px solid var(--ar)!important;border-radius:999px!important}\n.themebar .thm.on,.es .esb{background:var(--primary)!important;color:#fff!important;border-color:var(--primary)!important;border-radius:999px!important}\n.es{border-radius:19px!important}.es .esi,.goal.add .gi{background:var(--at)!important;color:var(--accent)!important}\n.es b{color:var(--ai)!important}.es span{color:var(--am)!important}\n/* Extra screens and guardrails for release */\nhtml{background:var(--ag)!important;color-scheme:light}\nhtml[data-theme=dark]{color-scheme:dark}\n:root[data-theme],:root:not([data-theme]){--ink:var(--ai);--ink2:var(--am);--ink3:var(--am);--blue:var(--accent);--blue2:var(--accent);--line:var(--ar);--glass:var(--as)}\n#app{font-family:Manrope,'IBM Plex Sans Arabic',Tahoma,sans-serif}\n.hero .amt,.sheet .display{font-feature-settings:'tnum','lnum'}\n.hero .amt.mk{letter-spacing:.04em!important}\n.hero .btn.btn,.btn.main,.btn.ok,.btn.soft,.chip{border-radius:999px!important}\n.sheet:not(.full){background:radial-gradient(ellipse 125% 33% at 82% -2%,var(--sheetTint),transparent 85%),var(--as)!important;border-radius:28px 28px 0 0!important}\n.sheet .opt,.chip,.lines,.ln,.hkey,.hchip,.mini span,.det,.grpb .grp,.tab:not(.on),.swrap,.es{color:var(--ai)!important}\n.sheet .opt,.chip,.lines,.ln,.hkey,.hchip,.mini span,.det,.grpb .grp,.swp{background:var(--ag)!important;border-color:var(--ar)!important;box-shadow:none!important}\n.opt b,.cat b,.det b,.mini b,.ln b{color:var(--ai)!important}\n.opt span,.cat span,.mini span,.det span,.ln span,.chev{color:var(--am)!important}\n.sheet .opt .ic,.cat .ic,.dot.cd,.sheet .clr,.btn.ok,.renbtn,.mergebtn{color:var(--accent)!important;background:var(--at)!important}\n.chip.on,.hchip.on,.hchip:active,.swp .swe{color:white!important;background:var(--primary)!important;border-color:var(--primary)!important}\n.btn[data-act=confirmDel],.swp .swd{background:var(--destructive)!important;color:#fff!important;border-color:var(--destructive)!important}\n.delbtn,.averr,.del,.arcdel{color:var(--danger)!important}\n.delbtn{background:var(--ag)!important}\n.toast{background:#28203f!important;color:#f8f4ff!important}\n.updbar{background:var(--as)!important;border:1px solid var(--ar)!important;color:var(--ai)!important;box-shadow:0 12px 32px #15103236!important;border-radius:20px!important}\n.updbar b{color:var(--ai)!important}.updbar span{color:var(--am)!important}\n.updbar button{background:var(--primary)!important;color:white!important;border-radius:999px!important}\n.updbar button:disabled,.sumcard .btn:disabled{background:#302750!important;color:#c9c0e0!important;opacity:1!important}\n.btn[disabled]{opacity:.65}\n.field:focus-visible,button:focus-visible,[data-act]:focus-visible{outline:2px solid var(--accent);outline-offset:2px}\n.hero button:focus-visible,.sumcard button:focus-visible{outline-color:#e9dcff}\n.key,.key.fn{border-color:var(--keyline)!important}\n.key:active,.key.fn:active,.btn.main:active,.btn.ok:active,.hero .btn:active,.btn.soft:active{transform:scale(.96)}\n.catC .tile:focus-visible{outline-offset:-2px}\n.catC .tile{flex-basis:0}\n.catC .tile b,.catC .tn{font-size:clamp(9px,3vw,13px)!important}\n.catC .tn{font-size:clamp(9px,2.8vw,11px)!important}\n.catC:has(.tile:nth-child(6)){gap:3px!important;padding-inline:8px!important}\n.catC:has(.tile:nth-child(6)) .tile{padding-inline:2px!important}\n@media (max-width:360px){.tabs .tab{gap:3px!important;font-size:10px!important}.tabs .tab i svg{width:15px;height:15px}.themebar .thm{padding-inline:8px!important}.hero .sav .r span{font-size:11px}.goal .gf{flex-wrap:wrap;gap:4px}}\n.key,.key.fn,.btn,.tile,.tab,.row,.swe,.swd,.chip,.opt,.es,.del,.gedit{transition:transform .22s cubic-bezier(.34,1.56,.64,1),background-color .16s ease,color .16s ease,box-shadow .16s ease}\n.key:active,.key.fn:active,.btn:active,.tile:active,.tab:active,.row:active,.chip:active,.opt:active,.es:active{transform:scale(.94)}\n.hero,.sumcard{will-change:transform}\n.hero.syncing::after{display:block!important;content:'';position:absolute;inset:0;z-index:0;pointer-events:none;background:linear-gradient(100deg,transparent 18%,rgba(255,255,255,.14) 46%,transparent 74%);animation:stashSweep 1.05s linear infinite;will-change:transform}\n@keyframes stashSweep{from{transform:translate3d(-65%,0,0)}to{transform:translate3d(65%,0,0)}}\n.hero.syncing{opacity:.995}\n/* collapsing hero on scroll (2.1.15) */\n.screen.home{overflow-y:auto!important;overscroll-behavior-y:contain;-webkit-overflow-scrolling:touch;padding-bottom:calc(env(safe-area-inset-bottom) + 460px)!important}\n.screen.home .hero{transform-origin:50% 0!important;overflow:hidden!important;z-index:2;clip-path:inset(0 0 calc((var(--hh,302px) - 54px) * var(--k,0)) 0 round 0 0 32px 32px)!important}\n.screen.home .catC,.screen.home .sec,.screen.home .lst,.screen.home .sectitle{transform:translate3d(0,calc((var(--hh,302px) - 54px) * var(--k,0) * -1),0);will-change:transform}\n.screen.home.scrolling .hero::before{animation:none!important}\n.screen.home .hero .sub{opacity:calc(1 - var(--k,0)*1.9)!important;transform:translate3d(0,calc(var(--k,0)*-8px),0)!important}\n.screen.home .hero .acts{opacity:calc(1 - var(--k,0)*1.7)!important}\n.screen.home .hero .sav{opacity:calc(1 - var(--k,0)*1.5)!important}\n#stashpin{position:sticky;top:0;z-index:7;height:0;pointer-events:none;display:block}\n#stashpin>.in{height:54px;display:flex;align-items:center;justify-content:center;gap:6px;background:linear-gradient(180deg,#1E2038 0%,rgba(30,32,56,.94) 70%,rgba(30,32,56,0) 100%);opacity:0;transform:translate3d(0,-100%,0);transition:opacity .18s ease,transform .24s cubic-bezier(.2,.85,.3,1);will-change:transform,opacity}\n#stashpin.on>.in{opacity:1;transform:none}\n.screen.home .hero .htop,.screen.home .hero .mid{opacity:calc(1 - var(--k,0)*.25)}\n#stashpin .pl{font-size:11px;color:#ded8ef}#stashpin .pv{font-size:19px;font-weight:800;color:#fff;letter-spacing:-.02em;direction:ltr;font-variant-numeric:tabular-nums lining-nums}#stashpin .pu{font-size:11px;color:#ded8ef}\n/* STASH / BY AHMED ALY lockup */\n.wmlock{display:flex;flex-direction:column;align-items:center;gap:2px;line-height:1}\n.wmlock .hero-word{display:block}\n.wmby{font-style:normal;font-size:5.5px;letter-spacing:.26em;color:#cfc6e8;opacity:.62;text-transform:uppercase;white-space:nowrap;font-family:Manrope,sans-serif;font-weight:600}\n#splash .spwmw{display:inline-block}\n#splash .spwmw::after{content:'BY AHMED ALY';display:block;direction:ltr;text-align:center;font-size:8px;letter-spacing:.34em;opacity:.55;margin-top:7px;color:#cfc6e8;font-family:Manrope,sans-serif;font-weight:600}\n.sheet .wm-mini{display:inline-block}\n.hero .htop .ava{padding:0!important;overflow:hidden!important}\n.hero .htop .ava .ava-mono{width:100%;height:100%;display:block}\n.avpick{display:flex;align-items:center;gap:8px;margin:0 4px 12px}\n.avpick span{font-size:13px;color:var(--am);margin-inline-end:auto}\n.avpick .chip{min-width:52px}\n#splash{background:var(--mesh)!important}#splash .spwmw{color:#f5edff!important}#splash .spline{background:linear-gradient(90deg,transparent,#bdaaff,transparent)!important}\n@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}#splash{display:none!important}}\n#app .goal .gi,#app .item .dot,#app .row .ric,#app .grph .dot,#app .cat .ic{background:var(--at)!important;color:var(--accent)!important}\n#app .sheet .btn.soft{background:var(--at)!important;color:var(--accent)!important}\n#app .sheet .sumcard .sub{color:#ded8ef!important}\n")
    # Font licenses below. Web fonts are embedded so the Android WebView works offline.
    _ff.write(_zlib.decompress(_base64.b64decode(
        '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'
    )).decode("utf-8"))

# Font licenses for the bundled Google Fonts files (unmodified WOFF2 subsets).
# Copyright 2018 The Manrope Project Authors (https://github.com/googlefonts/manrope)
# 
# This Font Software is licensed under the SIL Open Font License, Version 1.1.
# This license is copied below, and is also available with a FAQ at:
# http://scripts.sil.org/OFL
# 
# 
# -----------------------------------------------------------
# SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
# -----------------------------------------------------------
# 
# PREAMBLE
# The goals of the Open Font License (OFL) are to stimulate worldwide
# development of collaborative font projects, to support the font creation
# efforts of academic and linguistic communities, and to provide a free and
# open framework in which fonts may be shared and improved in partnership
# with others.
# 
# The OFL allows the licensed fonts to be used, studied, modified and
# redistributed freely as long as they are not sold by themselves. The
# fonts, including any derivative works, can be bundled, embedded, 
# redistributed and/or sold with any software provided that any reserved
# names are not used by derivative works. The fonts and derivatives,
# however, cannot be released under any other type of license. The
# requirement for fonts to remain under this license does not apply
# to any document created using the fonts or their derivatives.
# 
# DEFINITIONS
# "Font Software" refers to the set of files released by the Copyright
# Holder(s) under this license and clearly marked as such. This may
# include source files, build scripts and documentation.
# 
# "Reserved Font Name" refers to any names specified as such after the
# copyright statement(s).
# 
# "Original Version" refers to the collection of Font Software components as
# distributed by the Copyright Holder(s).
# 
# "Modified Version" refers to any derivative made by adding to, deleting,
# or substituting -- in part or in whole -- any of the components of the
# Original Version, by changing formats or by porting the Font Software to a
# new environment.
# 
# "Author" refers to any designer, engineer, programmer, technical
# writer or other person who contributed to the Font Software.
# 
# PERMISSION & CONDITIONS
# Permission is hereby granted, free of charge, to any person obtaining
# a copy of the Font Software, to use, study, copy, merge, embed, modify,
# redistribute, and sell modified and unmodified copies of the Font
# Software, subject to the following conditions:
# 
# 1) Neither the Font Software nor any of its individual components,
# in Original or Modified Versions, may be sold by itself.
# 
# 2) Original or Modified Versions of the Font Software may be bundled,
# redistributed and/or sold with any software, provided that each copy
# contains the above copyright notice and this license. These can be
# included either as stand-alone text files, human-readable headers or
# in the appropriate machine-readable metadata fields within text or
# binary files as long as those fields can be easily viewed by the user.
# 
# 3) No Modified Version of the Font Software may use the Reserved Font
# Name(s) unless explicit written permission is granted by the corresponding
# Copyright Holder. This restriction only applies to the primary font name as
# presented to the users.
# 
# 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
# Software shall not be used to promote, endorse or advertise any
# Modified Version, except to acknowledge the contribution(s) of the
# Copyright Holder(s) and the Author(s) or with their explicit written
# permission.
# 
# 5) The Font Software, modified or unmodified, in part or in whole,
# must be distributed entirely under this license, and must not be
# distributed under any other license. The requirement for fonts to
# remain under this license does not apply to any document created
# using the Font Software.
# 
# TERMINATION
# This license becomes null and void if any of the above conditions are
# not met.
# 
# DISCLAIMER
# THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
# OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
# COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
# INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
# DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
# FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
# OTHER DEALINGS IN THE FONT SOFTWARE.
# Copyright © 2017 IBM Corp. with Reserved Font Name "Plex"
# 
# This Font Software is licensed under the SIL Open Font License, Version 1.1.
# 
# This license is copied below, and is also available with a FAQ at: http://scripts.sil.org/OFL
# 
# 
# -----------------------------------------------------------
# SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
# -----------------------------------------------------------
# 
# PREAMBLE
# The goals of the Open Font License (OFL) are to stimulate worldwide
# development of collaborative font projects, to support the font creation
# efforts of academic and linguistic communities, and to provide a free and
# open framework in which fonts may be shared and improved in partnership
# with others.
# 
# The OFL allows the licensed fonts to be used, studied, modified and
# redistributed freely as long as they are not sold by themselves. The
# fonts, including any derivative works, can be bundled, embedded, 
# redistributed and/or sold with any software provided that any reserved
# names are not used by derivative works. The fonts and derivatives,
# however, cannot be released under any other type of license. The
# requirement for fonts to remain under this license does not apply
# to any document created using the fonts or their derivatives.
# 
# DEFINITIONS
# "Font Software" refers to the set of files released by the Copyright
# Holder(s) under this license and clearly marked as such. This may
# include source files, build scripts and documentation.
# 
# "Reserved Font Name" refers to any names specified as such after the
# copyright statement(s).
# 
# "Original Version" refers to the collection of Font Software components as
# distributed by the Copyright Holder(s).
# 
# "Modified Version" refers to any derivative made by adding to, deleting,
# or substituting -- in part or in whole -- any of the components of the
# Original Version, by changing formats or by porting the Font Software to a
# new environment.
# 
# "Author" refers to any designer, engineer, programmer, technical
# writer or other person who contributed to the Font Software.
# 
# PERMISSION & CONDITIONS
# Permission is hereby granted, free of charge, to any person obtaining
# a copy of the Font Software, to use, study, copy, merge, embed, modify,
# redistribute, and sell modified and unmodified copies of the Font
# Software, subject to the following conditions:
# 
# 1) Neither the Font Software nor any of its individual components,
# in Original or Modified Versions, may be sold by itself.
# 
# 2) Original or Modified Versions of the Font Software may be bundled,
# redistributed and/or sold with any software, provided that each copy
# contains the above copyright notice and this license. These can be
# included either as stand-alone text files, human-readable headers or
# in the appropriate machine-readable metadata fields within text or
# binary files as long as those fields can be easily viewed by the user.
# 
# 3) No Modified Version of the Font Software may use the Reserved Font
# Name(s) unless explicit written permission is granted by the corresponding
# Copyright Holder. This restriction only applies to the primary font name as
# presented to the users.
# 
# 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
# Software shall not be used to promote, endorse or advertise any
# Modified Version, except to acknowledge the contribution(s) of the
# Copyright Holder(s) and the Author(s) or with their explicit written
# permission.
# 
# 5) The Font Software, modified or unmodified, in part or in whole,
# must be distributed entirely under this license, and must not be
# distributed under any other license. The requirement for fonts to
# remain under this license does not apply to any document created
# using the Font Software.
# 
# TERMINATION
# This license becomes null and void if any of the above conditions are
# not met.
# 
# DISCLAIMER
# THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
# OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
# COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
# INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
# DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
# FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
# OTHER DEALINGS IN THE FONT SOFTWARE.

# --- no entry motion: screens must open instantly (user: no pulse on open) ---
with open("web/style.css", "a", encoding="utf-8") as _f2:
    _f2.write("\n.screen.enter{animation:none!important}\n.screen.enter>*{animation:none!important}\n")
    _f2.write("""
/* perf: no live blur or blend, static hero overlay, cheap paint */
.tabs,.updbar,.sheet,.scrim,.es,.card,.opt,.themebar,.tile{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
.hero::before{animation:none!important;transform:none!important;will-change:auto!important}
#splash .spgrn{display:none!important}
#splash .spic{filter:none!important}
#splash{background:linear-gradient(180deg,#2a2545 0%,#171532 55%,#0b0a1c 100%)!important}
.tabs{box-shadow:0 2px 10px rgba(21,16,50,.10)!important}
""")
    _f2.write("""
/* launch: longer, smoother splash */
#splash .spic{animation-duration:1.1s!important}
#splash .spwm g g{animation-duration:1.35s!important}
#splash .spwm g g:nth-child(1){animation-delay:.25s!important}
#splash .spwm g g:nth-child(2){animation-delay:.4s!important}
#splash .spwm g g:nth-child(3){animation-delay:.55s!important}
#splash .spwm g g:nth-child(4){animation-delay:.7s!important}
#splash .spwm g g:nth-child(5){animation-delay:.85s!important}
#splash .spline{animation-duration:.85s!important;animation-delay:1.7s!important}
#splash{animation:spout .8s ease 2.8s forwards!important}
#splash.spskip{animation:spout .2s ease forwards!important}
""")


# --- remove the update-notes UI (markup + styles) ---
import re as _r2
_a = open("web/app.js", encoding="utf-8").read()
_MARK = r"""const updBanner = () => '';
const updBadge = () => !upd ? '' : (upd.busy ? '<span class="updbadge busy" aria-hidden="true"><i class="updspin"></i></span>' : '<button class="updbadge" data-act="doUpdate" aria-label=""><svg viewBox="0 0 24 24" width="10" height="10" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4.5v11"/><path d="M6.5 10.5 12 16l5.5-5.5"/></svg></button>');
"""
_a = _r2.sub(r"const updBanner = \(\) => [^\n]*\n", lambda m: _MARK, _a, count=1)
_AVA = '<button class="ava" data-act="avaOpen" aria-label="صورة الحساب">${avaHtml()}</button>'
_AVA2 = '<span class="avawrap"><button class="ava" data-act="avaOpen" aria-label="صورة الحساب">${avaHtml()}</button>${updBadge()}</span>'
if _AVA in _a: _a = _a.replace(_AVA, _AVA2, 1)
else: print("WARN avatar markup not found")
_a = _a.replace("upd.busy = true; window.Android.installUpdate();", "upd.busy = true; render(); window.Android.installUpdate();", 1)
open("web/app.js", "w", encoding="utf-8").write(_a)
_c = open("web/style.css", encoding="utf-8").read()
_c = "\n".join(_l for _l in _c.split("\n") if not _l.lstrip().startswith(".updbar"))
_c += """
/* silent update mark: one icon, no words */
.avawrap{position:relative;display:inline-flex;flex:0 0 auto;line-height:0}
.updbadge{position:absolute;left:-4px;bottom:-3px;width:17px;height:17px;border-radius:999px;display:grid;place-items:center;background:var(--primary);color:#fff;border:1.5px solid rgba(18,13,42,.65);padding:0;z-index:4;box-shadow:0 2px 6px rgba(15,10,40,.45)}
.updbadge:active{transform:scale(.9)}
.updbadge.busy{background:var(--as);color:var(--accent);border-color:var(--ar);box-shadow:none}
.updspin{width:9px;height:9px;border-radius:50%;border:1.6px solid currentColor;border-top-color:transparent;animation:updspin .8s linear infinite;display:block}
@keyframes updspin{to{transform:rotate(360deg)}}
"""
open("web/style.css", "w", encoding="utf-8").write(_c)
print("update banner removed")


# --- icon: owner artwork as a legacy bitmap with a real alpha margin (no adaptive wrapper) ---
import zlib as _z3, base64 as _b3, os as _os3
_ICONS = {
    "mdpi": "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",
    "hdpi": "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",
    "xhdpi": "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",
    "xxhdpi": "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",
    "xxxhdpi": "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",
}
for _d3, _b64 in _ICONS.items():
    _p = "android/res/mipmap-%s/ic_launcher.png" % _d3
    _os3.makedirs(_os3.path.dirname(_p), exist_ok=True)
    open(_p, "wb").write(_z3.decompress(_b3.b64decode(_b64)))
for _d3 in ["mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"]:
    _fg = "android/res/mipmap-%s/ic_launcher_foreground.png" % _d3
    if _os3.path.exists(_fg):
        _os3.remove(_fg)
for _junk in ["android/res/mipmap-anydpi-v26/ic_launcher.xml", "android/res/drawable/ic_launcher_background.xml"]:
    if _os3.path.exists(_junk):
        _os3.remove(_junk)
print("legacy icon with alpha margin written")
