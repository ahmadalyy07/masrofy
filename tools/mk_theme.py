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

# ---- glass layer (sheets, tab bar, primary buttons). Off with localStorage masrofi.glass = "0" ----
_GL = r'''
@supports ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){
html.glass .sheet{background:linear-gradient(180deg,rgba(255,255,255,.6) 0,rgba(255,255,255,0) 42%),rgba(250,247,240,.82);-webkit-backdrop-filter:blur(24px) saturate(1.5);backdrop-filter:blur(24px) saturate(1.5);border:1px solid rgba(255,255,255,.65);border-bottom:0;box-shadow:0 -14px 44px rgba(20,20,20,.16),inset 0 1px 0 rgba(255,255,255,.95)}
html.glass .scrim{-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
html.glass .tabs{background:linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,0) 55%),rgba(11,12,13,.88);-webkit-backdrop-filter:blur(18px) saturate(1.6);backdrop-filter:blur(18px) saturate(1.6);border:1px solid rgba(255,255,255,.16);box-shadow:0 14px 34px -10px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.28)}
}
html.glass .tabs .tab i{color:#A9ABA6}
html.glass .tabs .tab.on i{color:#FFFFFF}
html.glass .btn.main:not([disabled]),html.glass .btn.ok:not([disabled]),html.glass .esb{background:linear-gradient(180deg,#303236 0,#0B0C0D 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.24),inset 0 0 0 1px rgba(255,255,255,.06),0 10px 20px -10px rgba(0,0,0,.55)}
html.glass .hero .btn.in{background:linear-gradient(180deg,#FFFFFF 0,#E9E6DE 100%);box-shadow:inset 0 1px 0 #fff,0 8px 18px -10px rgba(255,255,255,.35)}
html.glass .hero .btn.out{background:linear-gradient(180deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border-color:rgba(255,255,255,.26);box-shadow:inset 0 1px 0 rgba(255,255,255,.22)}
'''
_GD = r'''
@supports ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){
html.glass .sheet{background:linear-gradient(180deg,rgba(243,240,231,.10) 0,rgba(243,240,231,0) 40%),rgba(22,26,21,.80);border:1px solid rgba(243,240,231,.16);border-bottom:0;box-shadow:0 -16px 50px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.14)}
html.glass .tabs{background:linear-gradient(180deg,rgba(243,240,231,.14),rgba(243,240,231,0) 55%),rgba(24,28,22,.68);border:1px solid rgba(243,240,231,.14);box-shadow:0 14px 34px -10px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.16)}
}
html.glass .tabs .tab i{color:#8D9387}
html.glass .tabs .tab.on i{color:#101310}
html.glass .btn.main:not([disabled]),html.glass .esb{background:linear-gradient(180deg,#FBF9F3 0,#E4DFD0 100%);color:#101310;box-shadow:inset 0 1px 0 #fff,0 10px 20px -12px rgba(0,0,0,.9)}
html.glass .btn.ok:not([disabled]){background:linear-gradient(180deg,#262C24 0,#1A1F19 100%);color:#F3F0E7;box-shadow:inset 0 1px 0 rgba(255,255,255,.14),inset 0 0 0 1px rgba(243,240,231,.14)}
'''
open('web/style.css', 'a', encoding='utf-8').write(_GL)
open('web/dark.css', 'a', encoding='utf-8').write(_GD)
_ih = open('web/index.html', encoding='utf-8').read()
if 'classList.add("glass")' not in _ih:
    _bt = 'window.__theme=dk?"dark":"light";'
    assert _bt in _ih
    _ih = _ih.replace(_bt, _bt + 'try{if(localStorage.getItem("masrofi.glass")!=="0")document.documentElement.classList.add("glass")}catch(e){}', 1)
open('web/index.html', 'w', encoding='utf-8').write(_ih)
