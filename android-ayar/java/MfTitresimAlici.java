package com.mustafaktoriyel.odak;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/**
 * Tur / mola bitiş anında AlarmManager'ın çağırdığı alıcı.
 * Titreşim "alarm" olarak işaretlenir: telefon sessizde, kilitli ya da uçak modunda olsa da titrer
 * (bildirim kanalının titreşimi sessiz modda Android tarafından kapatılıyor).
 * Uygulama açıkken kendi alarmı zaten titreştiriyorsa (son 5 sn) ikinci kez titretmez.
 */
public class MfTitresimAlici extends BroadcastReceiver {
    @Override
    public void onReceive(Context c, Intent i) {
        if (System.currentTimeMillis() - MfKilitPlugin.sonUygulamaTitresim < 5000) return;
        MfKilitPlugin.titret(c, MfKilitPlugin.ALARM_DESEN);
    }
}
