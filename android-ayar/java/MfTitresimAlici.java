package com.mustafaktoriyel.odak;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/**
 * Tur / mola bitiş anında AlarmManager'ın çağırdığı alıcı.
 * Titreşim "alarm" olarak işaretlenir: telefon sessizde, kilitli ya da uçak modunda olsa da titrer
 * (bildirim kanalının titreşimi sessiz modda Android tarafından kapatılıyor).
 * Uygulama açıkken kendi alarmı zaten titreştiriyorsa (son 5 sn) ikinci kez titretmez.
 * v359: arkadayken / kilitliyken π Çanı'nı da çalar (MfKilitPlugin.zilCal; v364'ten beri zil modundan bağımsız, alarm sesiyle).
 */
public class MfTitresimAlici extends BroadcastReceiver {
    @Override
    public void onReceive(Context c, Intent i) {
        if (System.currentTimeMillis() - MfKilitPlugin.sonUygulamaTitresim < 5000) return;
        MfKilitPlugin.titret(c, MfKilitPlugin.ALARM_DESEN);
        // v359: uygulama arkadayken / kilitliyken π Çanı da telefondan çalar (goAsync: süreç zil bitene kadar yaşasın)
        final PendingResult pr = goAsync();
        MfKilitPlugin.zilCal(c.getApplicationContext(), () -> { try { pr.finish(); } catch (Exception e) { } });
    }
}
