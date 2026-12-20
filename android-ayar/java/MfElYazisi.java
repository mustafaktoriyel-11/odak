package com.mustafaktoriyel.odak;

import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.google.mlkit.common.MlKitException;
import com.google.mlkit.common.model.DownloadConditions;
import com.google.mlkit.common.model.RemoteModelManager;
import com.google.mlkit.vision.digitalink.recognition.DigitalInkRecognition;
import com.google.mlkit.vision.digitalink.recognition.DigitalInkRecognitionModel;
import com.google.mlkit.vision.digitalink.recognition.DigitalInkRecognitionModelIdentifier;
import com.google.mlkit.vision.digitalink.recognition.DigitalInkRecognizer;
import com.google.mlkit.vision.digitalink.recognition.DigitalInkRecognizerOptions;
import com.google.mlkit.vision.digitalink.recognition.Ink;
import com.google.mlkit.vision.digitalink.recognition.RecognitionCandidate;
import com.google.mlkit.vision.digitalink.recognition.RecognitionContext;
import com.google.mlkit.vision.digitalink.recognition.RecognitionResult;
import com.google.mlkit.vision.digitalink.recognition.WritingArea;
import org.json.JSONArray;
import org.json.JSONException;
import java.util.List;

/**
 * Not defteri konu başlığı için kalemle el yazısı tanıma (Google ML Kit Digital Ink Recognition, Türkçe "tr").
 * Tanıma cihaz üzerinde yapılır; model (~20 MB) ilk kullanımda bir kez indirilir.
 *  - durum()  -> { hazir: boolean }
 *  - indir()  -> { hazir: true } ya da hata
 *  - tani({ vurus: [[x,y,t, x,y,t, ...], ...], w, h, onYazi? }) -> { adaylar: [metin, ...] } (en çok 3)
 */
@CapacitorPlugin(name = "MfElYazisi")
public class MfElYazisi extends Plugin {
    private static final String DIL = "tr";
    private DigitalInkRecognitionModel model;
    private DigitalInkRecognizer tanici;

    /** "tr" modelini hazırlar; tanımlayıcı yoksa null döner. */
    private DigitalInkRecognitionModel modelAl() {
        if (model != null) return model;
        try {
            DigitalInkRecognitionModelIdentifier kimlik = DigitalInkRecognitionModelIdentifier.fromLanguageTag(DIL);
            if (kimlik == null) return null;
            model = DigitalInkRecognitionModel.builder(kimlik).build();
        } catch (MlKitException e) {
            return null;
        }
        return model;
    }

    private DigitalInkRecognizer taniciAl() {
        if (tanici != null) return tanici;
        DigitalInkRecognitionModel m = modelAl();
        if (m == null) return null;
        tanici = DigitalInkRecognition.getClient(DigitalInkRecognizerOptions.builder(m).build());
        return tanici;
    }

    @PluginMethod
    public void durum(final PluginCall call) {
        DigitalInkRecognitionModel m = modelAl();
        if (m == null) { call.reject("Türkçe el yazısı modeli bu cihazda desteklenmiyor"); return; }
        RemoteModelManager.getInstance().isModelDownloaded(m)
            .addOnSuccessListener(indirildi -> {
                JSObject r = new JSObject();
                r.put("hazir", Boolean.TRUE.equals(indirildi));
                call.resolve(r);
            })
            .addOnFailureListener(e -> call.reject(String.valueOf(e.getMessage())));
    }

    @PluginMethod
    public void indir(final PluginCall call) {
        DigitalInkRecognitionModel m = modelAl();
        if (m == null) { call.reject("Türkçe el yazısı modeli bu cihazda desteklenmiyor"); return; }
        RemoteModelManager.getInstance().download(m, new DownloadConditions.Builder().build())
            .addOnSuccessListener(v -> {
                JSObject r = new JSObject();
                r.put("hazir", true);
                call.resolve(r);
            })
            .addOnFailureListener(e -> call.reject(String.valueOf(e.getMessage())));
    }

    @PluginMethod
    public void tani(final PluginCall call) {
        final DigitalInkRecognizer t = taniciAl();
        if (t == null) { call.reject("Türkçe el yazısı modeli bu cihazda desteklenmiyor"); return; }
        JSArray vurus = call.getArray("vurus");
        if (vurus == null || vurus.length() == 0) { call.reject("Vuruş yok"); return; }
        Ink.Builder ink = Ink.builder();
        int nokta = 0;
        try {
            for (int i = 0; i < vurus.length(); i++) {
                JSONArray v = vurus.getJSONArray(i);
                Ink.Stroke.Builder sb = Ink.Stroke.builder();
                for (int j = 0; j + 2 < v.length(); j += 3) {
                    sb.addPoint(Ink.Point.create((float) v.getDouble(j), (float) v.getDouble(j + 1), (long) v.getDouble(j + 2)));
                    nokta++;
                }
                ink.addStroke(sb.build());
            }
        } catch (JSONException e) {
            call.reject("Vuruş verisi okunamadı");
            return;
        }
        if (nokta == 0) { call.reject("Vuruş yok"); return; }
        float w = call.getFloat("w", 300f);
        float h = call.getFloat("h", 40f);
        String onYazi = call.getString("onYazi", "");
        RecognitionContext baglam = RecognitionContext.builder()
            .setPreContext(onYazi == null ? "" : onYazi)
            .setWritingArea(new WritingArea(w, h))
            .build();
        t.recognize(ink.build(), baglam)
            .addOnSuccessListener((RecognitionResult sonuc) -> {
                JSArray ad = new JSArray();
                List<RecognitionCandidate> l = sonuc.getCandidates();
                for (int i = 0; i < l.size() && i < 3; i++) ad.put(l.get(i).getText());
                JSObject r = new JSObject();
                r.put("adaylar", ad);
                call.resolve(r);
            })
            .addOnFailureListener(e -> call.reject(String.valueOf(e.getMessage())));
    }

    @Override
    protected void handleOnDestroy() {
        try { if (tanici != null) tanici.close(); } catch (Exception e) { }
        tanici = null;
    }
}
