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


# --- icon: hollow glyph as a legacy bitmap (real alpha, no adaptive wrapper) ---
import zlib as _z3, base64 as _b3, os as _os3
_ICONS = {
    "mdpi": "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",
    "hdpi": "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",
    "xhdpi": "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",
    "xxhdpi": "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",
    "xxxhdpi": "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",
    "store512": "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"
}
for _d3, _b64 in _ICONS.items():
    _path = "android/res/drawable-nodpi/store_icon_512.png" if _d3 == "store512" else "android/res/mipmap-%s/ic_launcher.png" % _d3
    _os3.makedirs(_os3.path.dirname(_path), exist_ok=True)
    open(_path, "wb").write(_z3.decompress(_b3.b64decode(_b64)))
for _d3 in ["mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"]:
    _fg = "android/res/mipmap-%s/ic_launcher_foreground.png" % _d3
    if _os3.path.exists(_fg):
        _os3.remove(_fg)
_axp = "android/res/mipmap-anydpi-v26/ic_launcher.xml"
if _os3.path.exists(_axp):
    _os3.remove(_axp)
print("legacy hollow icon written")
