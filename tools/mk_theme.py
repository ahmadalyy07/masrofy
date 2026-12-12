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
