package com.masrofi.app;
import android.app.PendingIntent;
import android.appwidget.*;
import android.content.*;
import android.widget.RemoteViews;
import java.text.DecimalFormat;

public class BalanceWidget extends AppWidgetProvider {
  static String fmt(String s) {
    try { double d = Double.parseDouble(s); DecimalFormat f = new DecimalFormat(d == Math.floor(d) ? "#,##0" : "#,##0.00"); return f.format(d); } catch (Exception e) { return "0"; }
  }
  static void refreshAll(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c);
    int[] ids = m.getAppWidgetIds(new ComponentName(c, BalanceWidget.class));
    for (int id : ids) update(c, m, id);
  }
  static void update(Context c, AppWidgetManager m, int id) {
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    boolean reveal = p.getBoolean("reveal", false);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget);
    double pend = p.getFloat("pend", 0f); double w = 0, tt = 0; try { w = Double.parseDouble(p.getString("wallet", "0")) - pend; tt = Double.parseDouble(p.getString("today", "0")) + pend; } catch (Exception e) {}
    v.setTextViewText(R.id.amt, reveal ? fmt(String.valueOf(w)) : "*****");
    v.setTextViewText(R.id.hint, reveal ? "صرفت النهاردة " + fmt(String.valueOf(tt)) + " ج.م" : "دوس عشان تظهر");
    Intent t = new Intent(c, BalanceWidget.class).setAction("com.masrofi.app.TOGGLE");
    v.setOnClickPendingIntent(R.id.card, PendingIntent.getBroadcast(c, 1, t, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    Intent o = new Intent(c, MainActivity.class);
    v.setOnClickPendingIntent(R.id.plus, PendingIntent.getActivity(c, 2, o, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    boolean dk = "dark".equals(p.getString("theme", "light"));
    v.setInt(R.id.plus, "setBackgroundResource", dk ? R.drawable.w_plus_dark : R.drawable.w_plus);
    v.setTextColor(R.id.plus, dk ? 0xFF7EA3F2 : 0xFF3D5FD0);
    v.setInt(R.id.card, "setBackgroundResource", dk ? R.drawable.w_card_dark : R.drawable.w_card);
    m.updateAppWidget(id, v);
  }
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { for (int id : ids) update(c, m, id); }
  @Override public void onReceive(Context c, Intent i) {
    if ("com.masrofi.app.TOGGLE".equals(i.getAction())) {
      SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
      p.edit().putBoolean("reveal", !p.getBoolean("reveal", false)).apply();
      refreshAll(c);
    } else super.onReceive(c, i);
  }
}
