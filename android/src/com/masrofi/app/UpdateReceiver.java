package com.masrofi.app;
import android.content.*;
import android.content.pm.PackageInstaller;
import android.os.Bundle;
import android.widget.Toast;

public class UpdateReceiver extends BroadcastReceiver {
  @Override public void onReceive(Context c, Intent i) {
    Bundle e = i.getExtras(); if (e == null) return;
    int st = e.getInt(PackageInstaller.EXTRA_STATUS, -99);
    if (st == PackageInstaller.STATUS_PENDING_USER_ACTION) {
      Intent conf = (Intent) e.getParcelable(Intent.EXTRA_INTENT);
      if (conf != null) { conf.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK); c.startActivity(conf); }
    } else if (st != PackageInstaller.STATUS_SUCCESS) {
      Toast.makeText(c, "التحديث ماتمش، جرب تاني", Toast.LENGTH_LONG).show();
      MainActivity.updFail();
    }
  }
}
