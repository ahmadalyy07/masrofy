package com.masrofi.app;
import android.app.*;
import android.content.*;
import android.os.Build;
import java.text.SimpleDateFormat;
import java.util.*;
import org.json.*;

public class ReminderReceiver extends BroadcastReceiver {
  static final int HOUR = 0;
  static final String CH = "daily";

  static void schedule(Context c) {
    try {
      AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
      Calendar t = Calendar.getInstance();
      t.set(Calendar.HOUR_OF_DAY, HOUR); t.set(Calendar.MINUTE, 0); t.set(Calendar.SECOND, 0); t.set(Calendar.MILLISECOND, 0);
      if (t.getTimeInMillis() <= System.currentTimeMillis() + 60000) t.add(Calendar.DAY_OF_YEAR, 1);
      Intent i = new Intent(c, ReminderReceiver.class).setAction("com.masrofi.app.REMIND");
      PendingIntent pi = PendingIntent.getBroadcast(c, 77, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
      try {
        PendingIntent show = PendingIntent.getActivity(c, 79, new Intent(c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        am.setAlarmClock(new AlarmManager.AlarmClockInfo(t.getTimeInMillis(), show), pi);
      } catch (Exception e2) { am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, t.getTimeInMillis(), pi); }
      c.getSharedPreferences("w", Context.MODE_PRIVATE).edit().putLong("nextRemind", t.getTimeInMillis()).apply();
    } catch (Exception e) {}
  }

  @Override public void onReceive(Context c, Intent i) {
    String a = i.getAction();
    if ("com.masrofi.app.REMIND".equals(a)) { try { show(c); c.getSharedPreferences("w", Context.MODE_PRIVATE).edit().putLong("lastRemind", System.currentTimeMillis()).apply(); } catch (Exception e) {} }
    schedule(c);
    try { KeypadWidget.refreshAll(c); BalanceWidget.refreshAll(c); } catch (Throwable t) {}
  }

  static void show(Context c) throws Exception {
    SharedPreferences p = c.getSharedPreferences("w", Context.MODE_PRIVATE);
    String today = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date(System.currentTimeMillis() - 2L * 3600 * 1000));
    double pend = p.getFloat("pend", 0f);
    double w = 0, tt = 0;
    try { w = Double.parseDouble(p.getString("wallet", "0")) - pend; } catch (Exception e) {}
    if (today.equals(p.getString("tdate", ""))) { try { tt = Double.parseDouble(p.getString("today", "0")); } catch (Exception e) {} }
    tt += pend;
    String body = tt > 0
      ? "صرفت النهاردة " + BalanceWidget.fmt(String.valueOf(tt)) + " ج.م، وفاضل " + BalanceWidget.fmt(String.valueOf(w)) + " ج.م في المحفظة. تصبح على خير 🌙"
      : "ما سجّلتش مصروف النهاردة. لو صرفت حاجة، سجّلها قبل ما تنام.";
    NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
    if (Build.VERSION.SDK_INT >= 26) nm.createNotificationChannel(new NotificationChannel(CH, "تذكير الليل", NotificationManager.IMPORTANCE_DEFAULT));
    PendingIntent open = PendingIntent.getActivity(c, 78, new Intent(c, MainActivity.class).putExtra("day", today).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    Notification pub = mk(c).setSmallIcon(R.drawable.ic_notif).setContentTitle("Wallet").setContentText("تذكير هادي من Wallet").build();
    Notification n = mk(c).setSmallIcon(R.drawable.ic_notif).setContentTitle("Wallet").setContentText(body)
      .setStyle(new Notification.BigTextStyle().bigText(body)).setContentIntent(open).setAutoCancel(true)
      .setVisibility(Notification.VISIBILITY_PRIVATE).setPublicVersion(pub).build();
    nm.notify(5, n);
  }

  static Notification.Builder mk(Context c) {
    return Build.VERSION.SDK_INT >= 26 ? new Notification.Builder(c, CH) : new Notification.Builder(c);
  }
}
