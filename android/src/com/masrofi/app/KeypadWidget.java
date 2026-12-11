package com.masrofi.app;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Build;
import android.os.Bundle;
import android.util.TypedValue;
import android.view.View;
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

  static boolean dk0(SharedPreferences p) { return "dark".equals(p.getString("theme", "light")); }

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

  static void addCats(Context c, RemoteViews v, List<Cat> cs, boolean dk) {
    boolean more = cs.size() > SLOTS;
    int show = more ? SLOTS - 1 : cs.size();
    RemoteViews row = new RemoteViews(c.getPackageName(), R.layout.w_catrow);
    int filled = 0;
    for (int i = 0; i < show; i++) {
      Cat k = cs.get(i);
      RemoteViews b = new RemoteViews(c.getPackageName(), R.layout.w_catbtn);
      b.setTextViewText(R.id.catb, k.name);
      b.setInt(R.id.catb, "setBackgroundResource", dk ? R.drawable.w_catpd : R.drawable.w_catp);
      b.setTextColor(R.id.catb, dk ? 0xFFF5F0E8 : 0xFF1F1C18);
      b.setOnClickPendingIntent(R.id.catb, pi(c, 200 + i, "com.masrofi.app.CAT", "cat", k.id));
      row.addView(R.id.rowline, b);
      filled++;
    }
    if (more) {
      RemoteViews b = new RemoteViews(c.getPackageName(), R.layout.w_catbtn);
      b.setTextViewText(R.id.catb, "المزيد");
      b.setTextColor(R.id.catb, dk ? 0xFFA79C8E : 0xFF6B6259);
      b.setOnClickPendingIntent(R.id.catb, PendingIntent.getActivity(c, 299, new Intent(c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
      row.addView(R.id.rowline, b);
      filled++;
    }
    while (filled < SLOTS) { row.addView(R.id.rowline, new RemoteViews(c.getPackageName(), R.layout.w_catspacer)); filled++; }
    v.addView(R.id.catsgrid, row);
  }

  // 0 = صغير (كارت + كيباد) · 1 = كامل · 2 = واسع
  static int density(AppWidgetManager m, int id) {
    Bundle o = m.getAppWidgetOptions(id);
    if (o == null || !o.containsKey(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT)) return 1;
    int h = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT, 0);
    if (h <= 0) return 1;
    if (h < 170) return 0;
    if (h >= 240) return 2;
    return 1;
  }

  static void update(Context c, AppWidgetManager m, int id) {
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_keypad);
    String a = p.getString("kamt", "");
    v.setTextViewText(R.id.disp, (a.isEmpty() ? "0" : a) + " ج.م");
    v.setTextViewText(R.id.status, p.getString("kstat", "اكتب المبلغ واختار القسم"));
    v.setTextColor(R.id.status, dk0(p) ? 0xFFA79C8E : 0xFF6B6259);
    v.setTextColor(R.id.disp, dk0(p) ? 0xFFF5F0E8 : 0xFF1F1C18);
    v.setFloat(R.id.wm, "setAlpha", dk0(p) ? 0.10f : 0.05f);
    for (int d = 0; d < 10; d++) v.setOnClickPendingIntent(KID[d], pi(c, 100 + d, "com.masrofi.app.KEY", "k", String.valueOf(d)));
    v.setOnClickPendingIntent(R.id.kdot, pi(c, 110, "com.masrofi.app.KEY", "k", "."));
    v.setOnClickPendingIntent(R.id.kdel, pi(c, 111, "com.masrofi.app.KEY", "k", "del"));
    boolean dk = "dark".equals(p.getString("theme", "light"));
    v.setInt(R.id.panel, "setBackgroundResource", dk ? R.drawable.w_glass_panel_dark : R.drawable.w_glass_panel);
    v.setInt(R.id.dcard, "setBackgroundResource", dk ? R.drawable.w_glass_card_dark : R.drawable.w_glass_card);

    int dn = density(m, id);
    int kt = dn == 0 ? 16 : (dn == 2 ? 20 : 18);
    int[] ks = {R.id.k0,R.id.k1,R.id.k2,R.id.k3,R.id.k4,R.id.k5,R.id.k6,R.id.k7,R.id.k8,R.id.k9,R.id.kdot,R.id.kdel};
    for (int kk : ks) {
      v.setInt(kk, "setBackgroundResource", dk ? R.drawable.w_glass_key_dark : R.drawable.w_glass_key);
      v.setTextColor(kk, dk ? 0xFFF5F0E8 : 0xFF1F1C18);
      v.setTextViewTextSize(kk, TypedValue.COMPLEX_UNIT_SP, kt);
    }

    addCats(c, v, cats(c), dk);
    v.setViewVisibility(R.id.catsgrid, dn == 0 ? View.GONE : View.VISIBLE);
    v.setViewVisibility(R.id.status, dn == 0 ? View.GONE : View.VISIBLE);

    if (Build.VERSION.SDK_INT >= 31) {
      float d = c.getResources().getDisplayMetrics().density;
      int pad = Math.round((dn == 2 ? 10 : 8) * d);
      v.setViewPadding(R.id.panel, pad, pad, pad, pad);
    }
    m.updateAppWidget(id, v);
  }

  static String catName(Context c, String id) {
    List<Cat> cs = cats(c);
    for (int i = 0; i < cs.size(); i++) if (cs.get(i).id.equals(id)) return cs.get(i).name;
    return id;
  }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { for (int id : ids) update(c, m, id); }

  @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) { update(c, m, id); }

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
