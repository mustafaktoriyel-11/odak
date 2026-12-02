package com.mustafaktoriyel.odak;

import android.graphics.Color;
import android.os.Bundle;
import android.view.View;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import com.getcapacitor.BridgeActivity;

// Web görünümü durum çubuğu, görev çubuğu ve klavyenin arasında kalır (Chrome'daki PWA gibi)
public class MainActivity extends BridgeActivity {
    // Kalem modunda çubuklar gizlenirken web görünümünün payı (boyutu) sabit kalır: pencere yeniden kurulmaz
    // (tablette 0,3–0,7 sn gri ekran, sıçrama ve takılma buradan geliyordu). Çubuk alanları lacivert zemin olarak kalır.
    static volatile Insets sabitPay = null;
    static volatile View kok = null;
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(MfKilitPlugin.class);   // kilit ekranı / bildirim alanı sayacı
        registerPlugin(MfElYazisi.class);      // başlığa kalemle yazma (ML Kit el yazısı tanıma)
        super.onCreate(savedInstanceState);
        View web = getBridge().getWebView();
        View kap = (View) web.getParent();
        kap.setBackgroundColor(Color.parseColor("#141B3F"));
        ViewCompat.setOnApplyWindowInsetsListener(kap, (v, ins) -> {
            Insets c = ins.getInsets(WindowInsetsCompat.Type.systemBars() | WindowInsetsCompat.Type.displayCutout());
            Insets k = ins.getInsets(WindowInsetsCompat.Type.ime());
            Insets s = sabitPay;
            if (s != null) c = s;   // çubuklar gizliyken eski pay korunur
            v.setPadding(Math.max(c.left, k.left), Math.max(c.top, k.top), Math.max(c.right, k.right), Math.max(c.bottom, k.bottom));
            return WindowInsetsCompat.CONSUMED;
        });
        kok = kap;
        ViewCompat.requestApplyInsets(kap);
    }
}
