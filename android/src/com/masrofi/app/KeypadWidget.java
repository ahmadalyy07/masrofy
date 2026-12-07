package com.masrofi.app;
import android.app.PendingIntent;
import android.appwidget.*;
import android.content.*;
import android.widget.RemoteViews;
import android.widget.Toast;
import org.json.*;

public class KeypadWidget extends AppWidgetProvider {
  static final int[] KID = {R.id.k0,R.id.k1,R.id.k2,R.id.k3,R.id.k4,R.id.k5,R.id.k6,R.id.k7,R.id.k8,R.id.k9};
  static PendingIntent pi(Context c, int code, String action, String key, String val) {
    Intent i = new Intent(c, KeypadWidget.class).setAction(action).putExtra(key, val);
    return PendingIntent.getBroadcast(c, code, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
  }
  static void refreshAll(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c);
    for (int id : m.getAppWidgetIds(new ComponentName(c, KeypadWidget.class))) update(c, m, id);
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
    v.setOnClickPendingIntent(R.id.c_work, pi(c, 120, "com.masrofi.app.CAT", "cat", "work"));
    v.setOnClickPendingIntent(R.id.c_home, pi(c, 121, "com.masrofi.app.CAT", "cat", "home"));
    v.setOnClickPendingIntent(R.id.c_me, pi(c, 122, "com.masrofi.app.CAT", "cat", "me"));
    v.setOnClickPendingIntent(R.id.c_mom, pi(c, 123, "com.masrofi.app.CAT", "cat", "mom"));
    boolean dk = "dark".equals(p.getString("theme", "light"));
    v.setInt(R.id.panel, "setBackgroundResource", dk ? R.drawable.w_panel_dark : R.drawable.w_panel);
    v.setInt(R.id.dcard, "setBackgroundResource", dk ? R.drawable.w_card_dark : R.drawable.w_card);
    int[] ks = {R.id.k0,R.id.k1,R.id.k2,R.id.k3,R.id.k4,R.id.k5,R.id.k6,R.id.k7,R.id.k8,R.id.k9,R.id.kdot,R.id.kdel};
    for (int kk : ks) { v.setInt(kk, "setBackgroundResource", dk ? R.drawable.w_key_dark : R.drawable.w_key); v.setTextColor(kk, dk ? 0xFFEEF2FB : 0xFF26324D); }
    v.setInt(R.id.c_work, "setBackgroundResource", dk ? R.drawable.w_cat_work_dark : R.drawable.w_cat_work); v.setTextColor(R.id.c_work, dk ? 0xFF9DB8F5 : 0xFF2F4FA8);
    v.setInt(R.id.c_home, "setBackgroundResource", dk ? R.drawable.w_cat_home_dark : R.drawable.w_cat_home); v.setTextColor(R.id.c_home, dk ? 0xFFF2B98A : 0xFFA85A1F);
    v.setInt(R.id.c_me, "setBackgroundResource", dk ? R.drawable.w_cat_me_dark : R.drawable.w_cat_me); v.setTextColor(R.id.c_me, dk ? 0xFF8FDCC0 : 0xFF1F7A5C);
    v.setInt(R.id.c_mom, "setBackgroundResource", dk ? R.drawable.w_cat_mom_dark : R.drawable.w_cat_mom); v.setTextColor(R.id.c_mom, dk ? 0xFFF0A3BC : 0xFFB03A5B);
    m.updateAppWidget(id, v);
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
      double v = 0; try { v = Double.parseDouble(a); } catch (Exception e) {}
      if (v <= 0) { Toast.makeText(c, "اكتب المبلغ الأول", Toast.LENGTH_SHORT).show(); return; }
      String name = cat.equals("work") ? "شغل" : cat.equals("home") ? "بيت" : cat.equals("me") ? "شخصي" : "أمي";
      try {
        JSONArray q = new JSONArray(p.getString("queue", "[]"));
        JSONObject e = new JSONObject();
        e.put("cat", cat); e.put("kind", cat.equals("work") ? "product" : "simple");
        e.put("title", cat.equals("work") ? "مواصلات" : name); e.put("total", v); e.put("ts", System.currentTimeMillis());
        q.put(e);
        float pend = p.getFloat("pend", 0f) + (float) v;
        p.edit().putString("queue", q.toString()).putFloat("pend", pend).putString("kamt", "").putString("kstat", "اتسجل " + BalanceWidget.fmt(String.valueOf(v)) + " في " + name + " ✓").apply();
        Toast.makeText(c, "اتسجل " + BalanceWidget.fmt(String.valueOf(v)) + " ج.م في " + name, Toast.LENGTH_SHORT).show();
      } catch (Exception e) {}
      refreshAll(c); BalanceWidget.refreshAll(c);
    } else super.onReceive(c, i);
  }
}
