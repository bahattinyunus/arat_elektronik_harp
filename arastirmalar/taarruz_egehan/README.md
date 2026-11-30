# 🔥 Egehan — Üye Dosyası & Araştırma Merkezi

* **Ekip:** Elektronik Taarruz (TAARRUZ / ET)
* **Unvan:** Karıştırma, RF Donanım & Termal/SWaP Uzmanı
* **Yedek Sorumluluk:** İrem (`AnalogVoiceJammer`, `AnalogDemodulator`, `SigMFExporter`) ve Bahattin/Berin (`ED-01` & SWaP bütçesi)

---

## 1. Rol Özeti
Egehan, Elektronik Taarruz (ET) grubunda sürekli karıştırma (Spot, Sweep/FHSS, Baraj), risk uyarlamalı karıştırma ve **%90 TX / %10 RX** arabakışlı (Look-Through) koordinasyonu geliştirir; `DESTEK` tarafında ise geniş bant spektrum tarama (`SpectrumAnalyzer`) ile sinyal tespiti yapar. Donanım cephesinde 4 bantlı GaN PA'ların **< 150 W** güç yönetimi, fanlı metal kafes soğutma tasarımı ve **< 20 kg / ≤ 220 cm** SWaP sınırlarını yönetir.

## 2. Sorumlu Olduğu `src/` Dosyaları ve Sınıfları
- `src/jamming_logic/jammers.py`:
  - `NoiseJammer` (Spot karıştırma) & `BarrageJammer` (Geniş bant baraj karıştırma)
  - `MultiToneJammer` & `AdaptiveNoiseJammer` (Risk skoruna göre +0 ile +10 dB güç artışı)
  - `FrequencyHoppingJammer` (FHSS atlama öğrenme ve tahmin)
  - `SmartJammer` & `JammerCoordinator` (`%90 TX / %10 RX` Look-Through döngüsü orkestrasyonu)
- `src/signal_processing/analyzer.py`:
  - `SpectrumAnalyzer` (`compute_fft`, `calculate_rms_power`, `compute_stft`, `detect_peaks`)

## 3. TEKNOFEST Şartname Görevleri & Hedef KPI'lar
- **Şartname Görevleri:** `ED-01` (Sinyal Tespiti), `ET-01` (Sürekli Karıştırma), `ET-02` (Arabakışlı Çalışma) ve **KTR Bölüm 3 (SWaP & Mekanik) + Bölüm 5 (Sürekli/Arabakışlı ET)**.
- **Sayısal KPI'lar:**
  - Toplam Güç Tüketimi (Laptop Hariç): **< 150 W** (*doğrulanmış hedef: 125–138 W*; 4x GaN PA ~85 W)
  - Toplam Sistem Ağırlığı: **< 20 kg** (*hedef: 17.6 kg*; ünite başı `< 10 kg`)
  - Maksimum Yükseklik: **≤ 220 cm** (**120 cm** karbon tripod + **100 cm** Log-Periyodik anten)
  - PA Termal & Duty Cycle: %50–60 verimli 4 bant GaN PA, metal kafes + çift fanlı aktif soğutma haznesi
  - Arabakışlı (Look-Through) Oranı: **%90 TX / %10 RX** (`look_start_idx = int(N * 0.9)`)
  - RF Spektrum & Bant Genişliği: **70 MHz – 6 GHz** (USRP B210 `56 MHz` anlık BW)

## 4. 6 Haftalık İnteraktif Kontrol Listesi (`6_haftalik_plan.csv`)
- [ ] **1. Hafta:** RF Spektrum, dB/dBm güç seviyeleri ve Spot/Sweep/Baraj karıştırma çeşitleri arasındaki farkları açıklayan not hazırla *(Hedef: Yayın bastırma ve donanım sınırlarını öğrenmek)*.
- [ ] **2. Hafta:** GNU Radio üzerinde Sweep (süpürme) ve Baraj gürültüsü üreten flowgraph kur *(Hedef: Yazılımsal karıştırma sinyali oluşturabilmek)*.
- [ ] **3. Hafta:** 4 bant RF Güç Yükselteçleri (PA) güç tüketim hesabını ve fanlı metal kafes boyutlandırma taslağını çıkar *(Hedef: Aşırı ısınmayı önleyecek soğutma ve 150 W güç bütçesini planlamak)*.
- [ ] **4. Hafta:** Repodaki DSP scriptlerini koşturarak Python ile dinamik (Spot/Sweep/Baraj) karıştırma IQ çıktısı üret ve SigMF/binary kaydet *(Hedef: Standart dosya formatında çıktı almak)*.
- [ ] **5. Hafta:** %90 TX / %10 RX mikro-saniye anahtarlama döngüsünü simüle eden Arabakışlı (Look-Through) durum makinesi kodunu yaz *(Hedef: Karıştırma arasında hedef yayını denetlemek)*.
- [ ] **6. Hafta:** KTR Bölüm 3 (SWaP, 3D montaj, tripod boyutları, termal veriler) ve Bölüm 5 (Sürekli/Arabakışlı ET) kısımlarını tamamla *(Hedef: Donanım ve karıştırma bölümlerini bitirmek)*.
