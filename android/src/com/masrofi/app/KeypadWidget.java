package com.masrofi.app;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.widget.RemoteViews;
import android.widget.Toast;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

public class KeypadWidget extends AppWidgetProvider {
  static final int[] KID = {R.id.k0,R.id.k1,R.id.k2,R.id.k3,R.id.k4,R.id.k5,R.id.k6,R.id.k7,R.id.k8,R.id.k9};
  // نفس ألوان الأقسام اللي في التطبيق (PALETTE في app.js)
  static final String[] PAL_BG = {"#c3d6fb","#fbd5b8","#c4e8dc","#f6c6d3","#d9d6f7","#f7e6a8","#cddfe8","#e3dcc9"};
  static final String[] PAL_DEEP = {"#8fb2f2","#f0b183","#7fceb5","#ec9fb4","#a79ff0","#dfc257","#8fb6c9","#bfa87d"};
  static final int[] PILL_L = {R.drawable.w_glassp0,R.drawable.w_glassp1,R.drawable.w_glassp2,R.drawable.w_glassp3,R.drawable.w_glassp4,R.drawable.w_glassp5,R.drawable.w_glassp6,R.drawable.w_glassp7};
  static final int[] PILL_D = {R.drawable.w_glassp0d,R.drawable.w_glassp1d,R.drawable.w_glassp2d,R.drawable.w_glassp3d,R.drawable.w_glassp4d,R.drawable.w_glassp5d,R.drawable.w_glassp6d,R.drawable.w_glassp7d};
  static final String[] DEF_ID = {"work","home","me","mom"};
  static final String[] DEF_NAME = {"شغل","بيت","شخصي","أمي"};
  static final int SLOTS = 5;   // الأقسام في سطر واحد بس

  static class Cat { String id = ""; String name = ""; String bg = ""; String deep = ""; int pal = 0; }

  static PendingIntent pi(Context c, int code, String action, String key, String val) {
    Intent i = new Intent(c, KeypadWidget.class).setAction(action).putExtra(key, val);
    return PendingIntent.getBroadcast(c, code, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
  }

  static void refreshAll(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c);
    for (int id : m.getAppWidgetIds(new ComponentName(c, KeypadWidget.class))) update(c, m, id);
  }

  // الأقسام بتيجي من التطبيق نفسه (Android.cats) وبتتخزن في نفس الـ prefs، فمفيش لستة ثابتة
  static List<Cat> cats(Context c) {
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    List<Cat> out = new ArrayList<Cat>();
    String js = p.getString("cats", "");
    if (js != null && js.length() > 2) {
      try {
        JSONArray a = new JSONArray(js);
        for (int i = 0; i < a.length(); i++) {
          JSONObject o = a.optJSONObject(i);
          if (o == null) continue;
          Cat k = new Cat();
          k.id = o.optString("id", "");
          k.name = o.optString("name", "");
          k.bg = o.optString("bg", "");
          k.deep = o.optString("deep", "");
          if (k.id.length() == 0 || k.name.length() == 0) continue;
          k.pal = palIdx(k.bg);
          out.add(k);
        }
      } catch (Throwable t) {}
    }
    if (out.isEmpty()) {
      for (int i = 0; i < 4; i++) {
        Cat k = new Cat();
        k.id = DEF_ID[i]; k.name = DEF_NAME[i]; k.bg = PAL_BG[i]; k.deep = PAL_DEEP[i]; k.pal = i;
        out.add(k);
      }
    }
    return out;
  }

  static int palIdx(String bg) {
    if (bg != null) for (int i = 0; i < PAL_BG.length; i++) if (PAL_BG[i].equalsIgnoreCase(bg)) return i;
    return 0;
  }

  static int parseHex(String h) {
    try {
      if (h == null || h.length() < 7) return 0x8fb2f2;
      return (int) Long.parseLong(h.substring(1, 7), 16);
    } catch (Throwable t) { return 0x8fb2f2; }
  }

  static int mixHex(String from, String to, float t) {
    int a = parseHex(from), b = parseHex(to);
    int r = Math.round(((a >> 16) & 255) + (((b >> 16) & 255) - ((a >> 16) & 255)) * t);
    int g = Math.round(((a >> 8) & 255) + (((b >> 8) & 255) - ((a >> 8) & 255)) * t);
    int bl = Math.round((a & 255) + ((b & 255) - (a & 255)) * t);
    return 0xFF000000 | (r << 16) | (g << 8) | bl;
  }

  static void addCats(Context c, RemoteViews v, List<Cat> cs, boolean dk) {
    boolean more = cs.size() > SLOTS;
    int show = more ? SLOTS - 1 : cs.size();
    RemoteViews row = new RemoteViews(c.getPackageName(), R.layout.w_catrow);
    int filled = 0;
    for (int i = 0; i < show; i++) {
      Cat k = cs.get(i);
      RemoteViews b = new RemoteViews(c.getPackageName(), R.layout.w_catbtn);
      b.setTextViewText(R.id.catb, k.name);
      b.setInt(R.id.catb, "setBackgroundResource", dk ? PILL_D[k.pal] : PILL_L[k.pal]);
      b.setTextColor(R.id.catb, dk ? mixHex(k.deep, "#ffffff", 0.5f) : mixHex(k.deep, "#14203a", 0.75f));
      b.setOnClickPendingIntent(R.id.catb, pi(c, 200 + i, "com.masrofi.app.CAT", "cat", k.id));
      row.addView(R.id.rowline, b);
      filled++;
    }
    if (more) {
      RemoteViews b = new RemoteViews(c.getPackageName(), R.layout.w_catbtn);
      b.setTextViewText(R.id.catb, "المزيد");
      b.setInt(R.id.catb, "setBackgroundResource", dk ? PILL_D[6] : PILL_L[6]);
      b.setTextColor(R.id.catb, dk ? 0xFFEEF2FB : 0xFF2A3550);
      b.setOnClickPendingIntent(R.id.catb, PendingIntent.getActivity(c, 299, new Intent(c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
      row.addView(R.id.rowline, b);
      filled++;
    }
    while (filled < SLOTS) { row.addView(R.id.rowline, new RemoteViews(c.getPackageName(), R.layout.w_catspacer)); filled++; }
    v.addView(R.id.catsgrid, row);
  }

  static void update(Context c, AppWidgetManager m, int id) {
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_keypad);
    String a = p.getString("kamt", "");
    v.setTextViewText(R.id.disp, (a.isEmpty() ? "0" : a) + " ج.م");
    v.setTextViewText(R.id.status, p.getString("kstat", "اكتب المبلغ واختار القسم"));
    for (int d = 0; d < 10; d++) v.setOnClickPendingIntent(KID[d], pi(c, 100 + d, "com.masrofi.app.KEY", "k", String.valueOf(d)));
    v.setOnClickPendingIntent(R.id.kdot, pi(c, 110, "com.masrofi.app.KEY", "k", "."));
    v.setOnClickPendingIntent(R.id.kdel, pi(c, 111, "com.masrofi.app.KEY", "k", "del"));
    boolean dk = "dark".equals(p.getString("theme", "light"));
    // الجذر متسمّي @android:id/background وشفافيته بين 1 و254: ده اللي بيخلي لانشر سامسونج (One UI 7+) يعمل بلور لورق الحائط وراه
    v.setInt(android.R.id.background, "setBackgroundResource", dk ? R.drawable.w_glass_panel_dark : R.drawable.w_glass_panel);
    v.setInt(R.id.dcard, "setBackgroundResource", dk ? R.drawable.w_glass_card_dark : R.drawable.w_glass_card);
    int[] ks = {R.id.k0,R.id.k1,R.id.k2,R.id.k3,R.id.k4,R.id.k5,R.id.k6,R.id.k7,R.id.k8,R.id.k9,R.id.kdot,R.id.kdel};
    for (int kk : ks) {
      v.setInt(kk, "setBackgroundResource", dk ? R.drawable.w_glass_key_dark : R.drawable.w_glass_key);
      v.setTextColor(kk, dk ? 0xFFF2F6FF : 0xFF1F2A45);
    }
    addCats(c, v, cats(c), dk);
    m.updateAppWidget(id, v);
  }

  static String catName(Context c, String id) {
    List<Cat> cs = cats(c);
    for (int i = 0; i < cs.size(); i++) if (cs.get(i).id.equals(id)) return cs.get(i).name;
    return id;
  }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { for (int id : ids) update(c, m, id); }

  @Override public void onReceive(Context c, Intent i) {
    String act = i.getAction();
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    if ("com.masrofi.app.KEY".equals(act)) {
      String k = i.getStringExtra("k"), a = p.getString("kamt", "");
      if ("del".equals(k)) a = a.isEmpty() ? a : a.substring(0, a.length() - 1);
      else if (".".equals(k)) { if (!a.contains(".")) a = a.isEmpty() ? "0." : a + "."; }
      else if (a.length() < 9 && !(a.equals("0") && k.equals("0"))) a = (a.equals("0") ? "" : a) + k;
      p.edit().putString("kamt", a).putString("kstat", "اختار القسم").apply();
      refreshAll(c);
    } else if ("com.masrofi.app.CAT".equals(act)) {
      String cat = i.getStringExtra("cat"), a = p.getString("kamt", "");
      if (cat == null) cat = "";
      double v = 0; try { v = Double.parseDouble(a); } catch (Exception e) {}
      if (v <= 0) { Toast.makeText(c, "اكتب المبلغ الأول", Toast.LENGTH_SHORT).show(); return; }
      String name = catName(c, cat);
      try {
        JSONArray q = new JSONArray(p.getString("queue", "[]"));
        JSONObject e = new JSONObject();
        e.put("cat", cat); e.put("kind", "work".equals(cat) ? "product" : "simple");
        e.put("title", "work".equals(cat) ? "مواصلات" : name); e.put("total", v); e.put("ts", System.currentTimeMillis());
        q.put(e);
        float pend = p.getFloat("pend", 0f) + (float) v;
        p.edit().putString("queue", q.toString()).putFloat("pend", pend).putString("kamt", "").putString("kstat", "اتسجل " + BalanceWidget.fmt(String.valueOf(v)) + " في " + name + " ✓").apply();
        Toast.makeText(c, "اتسجل " + BalanceWidget.fmt(String.valueOf(v)) + " ج.م في " + name, Toast.LENGTH_SHORT).show();
      } catch (Exception e) {}
      refreshAll(c); BalanceWidget.refreshAll(c);
    } else super.onReceive(c, i);
  }
}
