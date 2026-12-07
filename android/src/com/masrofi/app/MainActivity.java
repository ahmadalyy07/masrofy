package com.masrofi.app;
import android.app.Activity;
import android.content.*;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.webkit.*;

public class MainActivity extends Activity {
  WebView web;
  ValueCallback<Uri[]> fileCb;
  static final int REQ_FILE = 4811;
  static MainActivity inst;
  static void updFail() { final MainActivity a = inst; if (a != null && a.web != null) a.runOnUiThread(new Runnable() { public void run() { a.web.evaluateJavascript("window.__updState&&window.__updState('')", null); } }); }
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    inst = this;
    grabDay(getIntent());
    Window w = getWindow();
    w.setStatusBarColor(Color.parseColor("#d8e1fa"));
    w.setNavigationBarColor(Color.parseColor("#e3e8f8"));
    w.getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#e3e8f8"));
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(true);
    s.setAllowFileAccessFromFileURLs(true);
    s.setAllowUniversalAccessFromFileURLs(true);
    web.addJavascriptInterface(new Object() {
      @JavascriptInterface public void sync(String wallet, String today) {
        SharedPreferences p = getSharedPreferences("w", MODE_PRIVATE);
        double pend = p.getFloat("pend", 0f);
        p.edit().putString("wallet", wallet).putString("today", today).putString("tdate", new java.text.SimpleDateFormat("yyyy-MM-dd", java.util.Locale.US).format(new java.util.Date())).apply();
        BalanceWidget.refreshAll(MainActivity.this);
      }
      @JavascriptInterface public void theme(final String t) {
        runOnUiThread(new Runnable() { public void run() {
          boolean dk = "dark".equals(t); Window w = getWindow();
          getSharedPreferences("w", MODE_PRIVATE).edit().putString("theme", t).apply();
          BalanceWidget.refreshAll(MainActivity.this); KeypadWidget.refreshAll(MainActivity.this);
          w.setStatusBarColor(Color.parseColor(dk ? "#0f1626" : "#d8e1fa"));
          w.setNavigationBarColor(Color.parseColor(dk ? "#0f1626" : "#e3e8f8"));
          web.setBackgroundColor(Color.parseColor(dk ? "#0f1626" : "#e3e8f8"));
          w.getDecorView().setSystemUiVisibility(dk ? 0 : (View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR));
        } });
      }
      @JavascriptInterface public String updateInfo() { return Updater.pending; }
      @JavascriptInterface public String pendingDay() { String d = pendDay; pendDay = ""; return d; }
      @JavascriptInterface public String version() { try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return ""; } }
      @JavascriptInterface public void installUpdate() { Updater.install(MainActivity.this, web); }
      @JavascriptInterface public void checkUpdate() { Updater.lastCheck = 0; Updater.check(MainActivity.this, web); }
      @JavascriptInterface public String drain() {
        SharedPreferences p = getSharedPreferences("w", MODE_PRIVATE);
        String q = p.getString("queue", "[]");
        p.edit().putString("queue", "[]").putFloat("pend", 0f).apply();
        return q;
      }
    }, "Android");
    web.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
        if (fileCb != null) { fileCb.onReceiveValue(null); }
        fileCb = cb;
        Intent i = null;
        try { i = params.createIntent(); } catch (Exception e) {}
        if (i == null) { i = new Intent(Intent.ACTION_GET_CONTENT); }
        i.addCategory(Intent.CATEGORY_OPENABLE);
        i.setType("image/*");
        try { startActivityForResult(i, REQ_FILE); return true; } catch (Exception e) { fileCb = null; return false; }
      }
    });
    web.setWebViewClient(new WebViewClient());
    setContentView(web);
    web.loadUrl("file:///android_asset/index.html");
    Updater.check(this, web);
    if (android.os.Build.VERSION.SDK_INT >= 33 && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != android.content.pm.PackageManager.PERMISSION_GRANTED) requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
    ReminderReceiver.schedule(this);
  }
  static String pendDay = "";
  void grabDay(Intent i) { try { if (i != null && i.hasExtra("day")) { pendDay = i.getStringExtra("day"); if (pendDay == null) pendDay = ""; i.removeExtra("day"); } } catch (Exception e) {} }
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); setIntent(i); grabDay(i); if (web != null) web.evaluateJavascript("window.__day&&window.__day()", null); }
  @Override protected void onActivityResult(int req, int res, Intent data) {
    if (req == REQ_FILE) {
      Uri[] out = null;
      if (res == RESULT_OK && data != null) {
        if (data.getClipData() != null) {
          int n = data.getClipData().getItemCount();
          out = new Uri[n];
          for (int i = 0; i < n; i++) { out[i] = data.getClipData().getItemAt(i).getUri(); }
        } else if (data.getData() != null) {
          out = new Uri[] { data.getData() };
        }
      }
      if (fileCb != null) { fileCb.onReceiveValue(out); fileCb = null; }
      return;
    }
    super.onActivityResult(req, res, data);
  }
  @Override public void onBackPressed() {
    if (web.canGoBack()) web.goBack(); else super.onBackPressed();
  }
  @Override protected void onResume() { super.onResume(); if (web != null) { web.evaluateJavascript("window.__drain&&window.__drain()", null); web.evaluateJavascript("window.__day&&window.__day()", null); Updater.check(this, web); } }
  @Override protected void onPause() { super.onPause(); CookieManager.getInstance().flush(); }
}
