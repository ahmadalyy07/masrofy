package com.masrofi.app;
import android.app.Activity;
import android.app.PendingIntent;
import android.content.*;
import android.content.pm.PackageInstaller;
import android.net.Uri;
import android.provider.Settings;
import android.widget.Toast;
import org.json.JSONObject;
import java.io.*;
import java.net.*;

public class Updater {
  static final String BASE = "https://ahmadalyy07.github.io/masrofy/";
  static String pending = "";
  static long lastCheck = 0;

  static String get(String u) throws Exception {
    HttpURLConnection c = (HttpURLConnection) new URL(u).openConnection();
    c.setConnectTimeout(8000); c.setReadTimeout(8000); c.setUseCaches(false);
    BufferedReader r = new BufferedReader(new InputStreamReader(c.getInputStream(), "UTF-8"));
    StringBuilder sb = new StringBuilder(); String l; while ((l = r.readLine()) != null) sb.append(l);
    r.close(); return sb.toString();
  }

  static int installed(Context c) {
    try { return c.getPackageManager().getPackageInfo(c.getPackageName(), 0).versionCode; } catch (Exception e) { return 0; }
  }

  static void check(final Activity a, final android.webkit.WebView web) {
    long now = System.currentTimeMillis();
    if (now - lastCheck < 5 * 60 * 1000) return;
    lastCheck = now;
    new Thread(new Runnable() { public void run() {
      try {
        final String js = get(BASE + "version.json?t=" + System.currentTimeMillis());
        JSONObject o = new JSONObject(js);
        if (o.getInt("versionCode") > installed(a)) {
          pending = js;
          a.runOnUiThread(new Runnable() { public void run() { web.evaluateJavascript("window.__update&&window.__update(" + js + ")", null); } });
        } else pending = "";
      } catch (Exception e) {}
    } }).start();
  }

  static void install(final Activity a, final android.webkit.WebView web) {
    if (!a.getPackageManager().canRequestPackageInstalls()) {
      a.runOnUiThread(new Runnable() { public void run() {
        Toast.makeText(a, "فعّل السماح بالتثبيت لتطبيق Wallet، وارجع دوس حدّث", Toast.LENGTH_LONG).show();
        a.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.getPackageName())));
        web.evaluateJavascript("window.__updState&&window.__updState('')", null);
      } });
      return;
    }
    new Thread(new Runnable() { public void run() {
      try {
        String url = new JSONObject(pending).optString("url", BASE + "masrofi.apk");
        HttpURLConnection c = (HttpURLConnection) new URL(url + "?t=" + System.currentTimeMillis()).openConnection();
        c.setConnectTimeout(10000); c.setReadTimeout(20000);
        InputStream in = c.getInputStream();
        PackageInstaller pi = a.getPackageManager().getPackageInstaller();
        int id = pi.createSession(new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL));
        PackageInstaller.Session s = pi.openSession(id);
        OutputStream os = s.openWrite("app", 0, -1);
        byte[] buf = new byte[65536]; int n; while ((n = in.read(buf)) > 0) os.write(buf, 0, n);
        s.fsync(os); os.close(); in.close();
        Intent i = new Intent(a, UpdateReceiver.class).setAction("com.masrofi.app.INSTALL_DONE");
        PendingIntent p = PendingIntent.getBroadcast(a, id, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_MUTABLE);
        s.commit(p.getIntentSender());
      } catch (Exception e) {
        a.runOnUiThread(new Runnable() { public void run() {
          Toast.makeText(a, "مقدرتش أنزل التحديث، تأكد من النت", Toast.LENGTH_LONG).show();
          web.evaluateJavascript("window.__updState&&window.__updState('')", null);
        } });
      }
    } }).start();
  }
}
