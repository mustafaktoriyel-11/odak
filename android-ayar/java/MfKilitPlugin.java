package com.mustafaktoriyel.odak;

import android.Manifest;
import android.app.AlarmManager;
import android.media.AudioAttributes;
import android.media.AudioManager;
import android.media.MediaPlayer;
import android.content.res.AssetFileDescriptor;
import android.os.Handler;
import android.os.Looper;
import android.os.VibrationAttributes;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.os.VibratorManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;
import androidx.core.content.ContextCompat;
import com.getcapacitor.JSObject;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;
import java.io.InputStream;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;

/**
 * Kilit ekranı ve bildirim alanında canlı sayaç (web'deki mediaSession kartının Android karşılığı).
 * Süre Android'in kendi kronometresiyle akar: uygulama arka planda uyusa da doğru gösterir.
 * Duraklat / Devam et düğmeleri web tarafına "eylem" olayı olarak gider.
 */
@CapacitorPlugin(
    name = "MfKilit",
    permissions = { @Permission(alias = "bildirim", strings = { Manifest.permission.POST_NOTIFICATIONS }) }
)
public class MfKilitPlugin extends Plugin {
    private static final String KANAL = "mf-sayac";
    private static final int NO = 4711;
    private static final String EYLEM = "com.mustafaktoriyel.odak.KILIT_EYLEM";
    private BroadcastReceiver alici;

    @Override
    public void load() {
        Context c = getContext();
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationChannel k = new NotificationChannel(KANAL, "Sayaç", NotificationManager.IMPORTANCE_LOW);
            k.setDescription("Çalışırken kalan süre (kilit ekranı ve bildirim alanı)");
            k.setShowBadge(false);
            k.setSound(null, null);
            k.enableVibration(false);
            k.setLockscreenVisibility(android.app.Notification.VISIBILITY_PUBLIC);
            c.getSystemService(NotificationManager.class).createNotificationChannel(k);
        }
        alici = new BroadcastReceiver() {
            @Override
            public void onReceive(Context ctx, Intent i) {
                JSObject o = new JSObject();
                o.put("eylem", i.getStringExtra("e"));
                notifyListeners("eylem", o, true);
            }
        };
        ContextCompat.registerReceiver(c, alici, new IntentFilter(EYLEM), ContextCompat.RECEIVER_NOT_EXPORTED);
    }

    // v359: uygulama önde mi (önteyken bitişi web tarafı çalar; arkadayken / kilitliyken yerel zil)
    static volatile boolean onde = false;
    @Override
    protected void handleOnResume() { onde = true; zilDur(); }
    @Override
    protected void handleOnPause() { onde = false; }

    @Override
    protected void handleOnDestroy() {
        try { getContext().unregisterReceiver(alici); } catch (Exception e) { }
        try { NotificationManagerCompat.from(getContext()).cancel(NO); } catch (Exception e) { }
    }

    private boolean izinVar() {
        return Build.VERSION.SDK_INT < 33 || getPermissionState("bildirim") == PermissionState.GRANTED;
    }

    @PluginMethod
    public void izinIste(PluginCall call) {
        if (izinVar()) { izinCevap(call); return; }
        requestPermissionForAlias("bildirim", call, "izinSonuc");
    }

    @PermissionCallback
    private void izinSonuc(PluginCall call) { izinCevap(call); }

    private void izinCevap(PluginCall call) {
        JSObject r = new JSObject();
        r.put("izin", izinVar() ? "granted" : "denied");
        call.resolve(r);
    }

    private Bitmap resim(String ad) {
        try (InputStream s = getContext().getAssets().open("public/" + ad)) { return BitmapFactory.decodeStream(s); }
        catch (Exception e) { return null; }
    }

    private PendingIntent eylem(String e, int istek) {
        Intent i = new Intent(EYLEM).setPackage(getContext().getPackageName()).putExtra("e", e);
        return PendingIntent.getBroadcast(getContext(), istek, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    /** goster({calisiyor, serbest, zaman (ms: geri sayımda bitiş, serbestte başlangıç), baslik, metin, calis}) */
    @PluginMethod
    public void goster(PluginCall call) {
        if (!izinVar()) { call.resolve(); return; }
        Context c = getContext();
        boolean calisiyor = Boolean.TRUE.equals(call.getBoolean("calisiyor", false));
        boolean serbest = Boolean.TRUE.equals(call.getBoolean("serbest", false));
        boolean calis = Boolean.TRUE.equals(call.getBoolean("calis", true));
        Double zamanD = call.getDouble("zaman");
        long zaman = zamanD == null ? 0 : zamanD.longValue();
        Intent ac = c.getPackageManager().getLaunchIntentForPackage(c.getPackageName());
        if (ac == null) { call.resolve(); return; }
        PendingIntent acPi = PendingIntent.getActivity(c, 0, ac, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        int ikon = c.getResources().getIdentifier("mf_bildirim", "drawable", c.getPackageName());
        NotificationCompat.Builder b = new NotificationCompat.Builder(c, KANAL)
            .setSmallIcon(ikon != 0 ? ikon : c.getApplicationInfo().icon)
            .setContentTitle(call.getString("baslik", "MF Odak"))
            .setContentText(call.getString("metin", ""))
            .setContentIntent(acPi)
            .setColor(0xFF1E3BD6)
            .setOnlyAlertOnce(true)
            .setSilent(true)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setCategory(NotificationCompat.CATEGORY_STOPWATCH)
            .setPriority(NotificationCompat.PRIORITY_LOW);
        Bitmap r = resim(!calisiyor ? "kilit-durdu.png" : (calis ? "kilit-calis.png" : "kilit-mola.png"));
        if (r != null) b.setLargeIcon(r);
        if (calisiyor && zaman > 0) {
            b.setOngoing(true).setShowWhen(true).setUsesChronometer(true).setWhen(zaman).setChronometerCountDown(!serbest);
            long kalan = zaman - System.currentTimeMillis();
            // geri sayım bitince bildirim kendiliğinden kalkar (sonraki durumu uygulama yeniden yazar); serbestte en çok 12 saat
            b.setTimeoutAfter(serbest ? 12L * 3600 * 1000 : Math.max(1000, kalan + 1500));
            b.addAction(0, "Duraklat", eylem("duraklat", 1));
        } else {
            b.setOngoing(false).setShowWhen(false);
            b.addAction(0, "Devam et", eylem("devam", 2));
        }
        try { NotificationManagerCompat.from(c).notify(NO, b.build()); } catch (SecurityException e) { }
        call.resolve();
    }

    @PluginMethod
    public void gizle(PluginCall call) {
        NotificationManagerCompat.from(getContext()).cancel(NO);
        call.resolve();
    }

    // ---------- v359: yerel π Çanı (arkadayken / kilitliyken) ----------
    // Sıkı modda tur kararı uygulamaya dönünce verildiği için web zili kilitliyken hiç çalmıyordu; bildirim sesi de izin isterdi.
    // Bitişte AlarmManager -> MfTitresimAlici -> zilCal: 30 sn boyunca π Çanı döngüde, uygulama açılınca / Tamam'da susar.
    // Telefon sessiz ya da titreşimdeyse ses çalmaz (yalnız titreşim); zil modu normalse alarm sesiyle (USAGE_ALARM) çalar.
    static final long ZIL_MS = 30000;
    private static MediaPlayer zilMp;
    private static Runnable zilBitti;
    private static final Handler ana = new Handler(Looper.getMainLooper());

    static synchronized void zilCal(Context c, Runnable sonra) {
        zilDur();
        try {
            if (onde) { if (sonra != null) sonra.run(); return; }
            // v365 (Mustafa): telefon sessiz ya da titreşimdeyse ses yok, yalnız titreşim (MfTitresimAlici zaten titretir); zil modu normalse π Çanı.
            AudioManager am = c.getSystemService(AudioManager.class);
            if (am == null || am.getRingerMode() != AudioManager.RINGER_MODE_NORMAL) { if (sonra != null) sonra.run(); return; }
            int id = c.getResources().getIdentifier("mf_alarm", "raw", c.getPackageName());
            if (id == 0) { if (sonra != null) sonra.run(); return; }
            MediaPlayer mp = new MediaPlayer();
            mp.setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build());
            AssetFileDescriptor f = c.getResources().openRawResourceFd(id);
            mp.setDataSource(f.getFileDescriptor(), f.getStartOffset(), f.getLength());
            f.close();
            mp.setLooping(true);
            mp.prepare();
            mp.start();
            zilMp = mp;
            zilBitti = sonra;
            ana.postDelayed(MfKilitPlugin::zilDur, ZIL_MS);
        } catch (Exception e) { zilDur(); if (sonra != null) sonra.run(); }
    }

    static synchronized void zilDur() {
        ana.removeCallbacksAndMessages(null);
        MediaPlayer mp = zilMp; zilMp = null;
        if (mp != null) { try { mp.stop(); } catch (Exception e) { } try { mp.release(); } catch (Exception e) { } }
        Runnable r = zilBitti; zilBitti = null;
        if (r != null) { try { r.run(); } catch (Exception e) { } }
    }

    /** Tamam'a basılınca / tur iptalinde yerel zili sustur */
    @PluginMethod
    public void zilSustur(PluginCall call) { zilDur(); call.resolve(); }

    // ---------- Alarm titreşimi (sessiz modda da çalışır) ----------
    /** Kilitli / arka planda bitişte: ~7 sn (0,7 sn titre, 0,5 sn dur) */
    static final long[] ALARM_DESEN = { 0, 700, 500, 700, 500, 700, 500, 700, 500, 700, 500, 700 };
    /** Uygulama açıkken alarm ekranı her 3 sn'de bir çağırır (web'deki desenle aynı) */
    static final long[] UYGULAMA_DESEN = { 0, 300, 150, 300, 150, 300, 150, 300, 150, 300, 150, 300, 150, 300 };
    static volatile long sonUygulamaTitresim = 0;
    private static final int TITRESIM_ISTEK = 7101;

    static Vibrator titresimMotoru(Context c) {
        if (Build.VERSION.SDK_INT >= 31) {
            VibratorManager m = c.getSystemService(VibratorManager.class);
            return m == null ? null : m.getDefaultVibrator();
        }
        return (Vibrator) c.getSystemService(Context.VIBRATOR_SERVICE);
    }

    static void titret(Context c, long[] desen) {
        try {
            Vibrator v = titresimMotoru(c);
            if (v == null || !v.hasVibrator()) return;
            if (Build.VERSION.SDK_INT >= 33) {
                v.vibrate(VibrationEffect.createWaveform(desen, -1), VibrationAttributes.createForUsage(VibrationAttributes.USAGE_ALARM));
            } else if (Build.VERSION.SDK_INT >= 26) {
                AudioAttributes a = new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM)
                    .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build();
                v.vibrate(VibrationEffect.createWaveform(desen, -1), a);
            } else {
                v.vibrate(desen, -1);
            }
        } catch (Exception e) { }
    }

    private PendingIntent titresimPi() {
        Intent i = new Intent(getContext(), MfTitresimAlici.class).setPackage(getContext().getPackageName());
        return PendingIntent.getBroadcast(getContext(), TITRESIM_ISTEK, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    /** titresimKur({zaman}): bitiş anında (ms) alarm titreşimi kur; öncekinin yerine geçer */
    @PluginMethod
    public void titresimKur(PluginCall call) {
        Double z = call.getDouble("zaman");
        AlarmManager am = getContext().getSystemService(AlarmManager.class);
        if (z == null || am == null) { call.resolve(); return; }
        long zaman = z.longValue();
        PendingIntent pi = titresimPi();
        try {
            if (Build.VERSION.SDK_INT >= 31 && !am.canScheduleExactAlarms()) am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, zaman, pi);
            else am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, zaman, pi);
        } catch (SecurityException e) {
            try { am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, zaman, pi); } catch (Exception x) { }
        }
        call.resolve();
    }

    @PluginMethod
    public void titresimIptal(PluginCall call) {
        AlarmManager am = getContext().getSystemService(AlarmManager.class);
        if (am != null) am.cancel(titresimPi());
        call.resolve();
    }

    /** Uygulama açıkken alarm ekranının titreşimi (sessiz modda da) */
    @PluginMethod
    public void titret(PluginCall call) {
        sonUygulamaTitresim = System.currentTimeMillis();
        titret(getContext(), UYGULAMA_DESEN);
        call.resolve();
    }

    @PluginMethod
    public void titretDur(PluginCall call) {
        try { Vibrator v = titresimMotoru(getContext()); if (v != null) v.cancel(); } catch (Exception e) { }
        call.resolve();
    }

    /** Kalem modu: gezinme ve durum çubuklarını gizler (kalemle yazarken ele değip uygulamadan çıkılmasın).
     *  Kenardan kaydırınca çubuklar geçici görünür, sonra yine gizlenir. acik=false ile normale döner. */
    @PluginMethod
    public void tamEkran(PluginCall call) {
        final boolean acik = Boolean.TRUE.equals(call.getBoolean("acik", false));
        getActivity().runOnUiThread(() -> {
            try {
                android.view.Window w = getActivity().getWindow();
                WindowInsetsControllerCompat c = WindowCompat.getInsetsController(w, w.getDecorView());
                if (acik) {
                    android.view.View kk = MainActivity.kok;   // gizlemeden önce mevcut payı dondur: web görünümü yeniden boyutlanmaz
                    if (kk != null && MainActivity.sabitPay == null) {
                        androidx.core.view.WindowInsetsCompat wi = androidx.core.view.ViewCompat.getRootWindowInsets(kk);
                        if (wi != null) MainActivity.sabitPay = wi.getInsets(WindowInsetsCompat.Type.systemBars() | WindowInsetsCompat.Type.displayCutout());
                    }
                    c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                    c.hide(WindowInsetsCompat.Type.systemBars());
                } else {
                    MainActivity.sabitPay = null;
                    c.show(WindowInsetsCompat.Type.systemBars());
                }
            } catch (Exception e) { }
            call.resolve();
        });
    }
}
