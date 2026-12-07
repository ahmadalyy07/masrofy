package com.masrofi.app;
import android.app.Activity;
import android.content.*;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Color;
import android.graphics.Matrix;
import android.media.ExifInterface;
import android.net.Uri;
import android.os.Bundle;
import android.util.Base64;
import android.view.View;
import android.view.Window;
import android.webkit.*;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;

public class MainActivity extends Activity {
  WebView web;
  ValueCallback<Uri[]> fileCb;
  WebChromeClient.FileChooserParams fileParams;
  static final int REQ_FILE = 4811;
  static final int REQ_PICK = 4812;
  boolean pickBusy = false;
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
      @JavascriptInterface public void cats(final String json) {
        getSharedPreferences("w", MODE_PRIVATE).edit().putString("cats", json == null ? "" : json).apply();
        runOnUiThread(new Runnable() { public void run() { KeypadWidget.refreshAll(MainActivity.this); } });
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
      @JavascriptInterface public void pickImage() { runOnUiThread(new Runnable() { public void run() { openPicker(); } }); }
      @JavascriptInterface public String drain() {
        SharedPreferences p = getSharedPreferences("w", MODE_PRIVATE);
        String q = p.getString("queue", "[]");
        p.edit().putString("queue", "[]").putFloat("pend", 0f).apply();
        return q;
      }
    }, "Android");
    web.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
        if (fileCb != null) { try { fileCb.onReceiveValue(null); } catch (Exception e) {} fileCb = null; }
        fileCb = cb; fileParams = params;
        Intent i = null;
        try { i = params.createIntent(); } catch (Exception e) {}
        if (i == null) { i = new Intent(Intent.ACTION_GET_CONTENT); i.addCategory(Intent.CATEGORY_OPENABLE); i.setType("image/*"); }
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        try { startActivityForResult(i, REQ_FILE); return true; } catch (Exception e) { fileCb = null; fileParams = null; return false; }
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

  // ---- photo pick: the app asks for a photo itself, the page never depends on the WebView file input ----
  void openPicker() {
    if (pickBusy) return;
    pickBusy = true;
    Intent i = new Intent(Intent.ACTION_GET_CONTENT);
    i.addCategory(Intent.CATEGORY_OPENABLE);
    i.setType("image/*");
    i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
    try { startActivityForResult(i, REQ_PICK); return; } catch (Exception e1) {}
    try {
      Intent o = new Intent(Intent.ACTION_OPEN_DOCUMENT);
      o.addCategory(Intent.CATEGORY_OPENABLE);
      o.setType("image/*");
      o.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
      startActivityForResult(o, REQ_PICK); return;
    } catch (Exception e2) {}
    pickBusy = false;
    jsErr("مافيش تطبيق صور مفتوح على الجهاز");
  }

  void jsOk(final String dataUrl) {
    final WebView wv = web;
    runOnUiThread(new Runnable() { public void run() {
      try { wv.evaluateJavascript("window.__avaNative&&window.__avaNative(\"" + dataUrl + "\")", null); } catch (Throwable t) {}
    } });
  }
  void jsErr(final String msg) {
    final WebView wv = web;
    runOnUiThread(new Runnable() { public void run() {
      String m = (msg == null) ? "" : msg;
      try { wv.evaluateJavascript("window.__avaNativeErr&&window.__avaNativeErr(\"" + m + "\")", null); } catch (Throwable t) {}
    } });
  }

  // downscale, fix rotation from EXIF, compress, hand the page a data URL
  String decodeToDataUrl(Uri u) {
    try {
      BitmapFactory.Options o = new BitmapFactory.Options();
      o.inJustDecodeBounds = true;
      InputStream is = getContentResolver().openInputStream(u);
      if (is == null) return null;
      BitmapFactory.decodeStream(is, null, o);
      try { is.close(); } catch (Exception e) {}
      if (o.outWidth <= 0 || o.outHeight <= 0) return null;
      int max = 1400, samp = 1;
      while (o.outWidth / (samp * 2) >= max || o.outHeight / (samp * 2) >= max) samp *= 2;
      BitmapFactory.Options o2 = new BitmapFactory.Options();
      o2.inSampleSize = samp;
      is = getContentResolver().openInputStream(u);
      Bitmap bm = BitmapFactory.decodeStream(is, null, o2);
      try { is.close(); } catch (Exception e) {}
      if (bm == null) return null;
      int rot = 0;
      try {
        InputStream es = getContentResolver().openInputStream(u);
        ExifInterface ex = new ExifInterface(es);
        int or = ex.getAttributeInt(ExifInterface.TAG_ORIENTATION, 1);
        if (or == 6) rot = 90; else if (or == 3) rot = 180; else if (or == 8) rot = 270;
        try { es.close(); } catch (Exception e) {}
      } catch (Throwable t) {}
      if (rot != 0) {
        Matrix m = new Matrix(); m.postRotate(rot);
        Bitmap r = Bitmap.createBitmap(bm, 0, 0, bm.getWidth(), bm.getHeight(), m, true);
        if (r != bm) bm.recycle();
        bm = r;
      }
      ByteArrayOutputStream bo = new ByteArrayOutputStream();
      int q = 86;
      bm.compress(Bitmap.CompressFormat.JPEG, q, bo);
      while (bo.size() > 700000 && q > 50) { bo.reset(); q -= 10; bm.compress(Bitmap.CompressFormat.JPEG, q, bo); }
      bm.recycle();
      String b64 = Base64.encodeToString(bo.toByteArray(), Base64.NO_WRAP);
      if (b64.length() < 100) return null;
      return "data:image/jpeg;base64," + b64;
    } catch (Throwable t) { return null; }
  }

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
      if (fileCb != null) { try { fileCb.onReceiveValue(out); } catch (Exception e) {} fileCb = null; }
      fileParams = null;
      super.onActivityResult(req, res, data);
      return;
    }
    if (req == REQ_PICK) {
      pickBusy = false;
      final Uri u = (res == RESULT_OK && data != null) ? data.getData() : null;
      super.onActivityResult(req, res, data);
      if (u == null) { jsErr(""); return; }
      try { getContentResolver().takePersistableUriPermission(u, Intent.FLAG_GRANT_READ_URI_PERMISSION); } catch (Throwable t) {}
      new Thread(new Runnable() { public void run() {
        String d = null;
        try { d = decodeToDataUrl(u); } catch (Throwable t) { d = null; }
        if (d == null) jsErr("ما قدرتش أقرا الصورة، جرّب صورة تانية"); else jsOk(d);
      } }).start();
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
