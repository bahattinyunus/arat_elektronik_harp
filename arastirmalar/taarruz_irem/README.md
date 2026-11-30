# 📻 İrem — Üye Dosyası & Araştırma Merkezi

* **Ekip:** Elektronik Taarruz (TAARRUZ / ET)
* **Unvan:** Haberleşme, Sinyal Dinleme/Demodülasyon & Aldatma Uzmanı
* **Yedek Sorumluluk:** Egehan (`jammers.py` karıştırma görevleri & `analyzer.py`) ve Berin (`ET-04` GNSS L1 Spoofing)

---

## 1. Rol Özeti
İrem, `TAARRUZ` ekibinde analog haberleşme sinyallerinin (AM/NBFM) dinlenmesi, WAV formatında ses çıktısı üretilmesi, sinyal parametre çıkarımı (`PDW`) ve **FM Capture Effect** tabanlı ses enjeksiyonuyla analog telsiz aldatma (Voice Spoofing) görevlerinden sorumludur. Ayrıca 4 sahte uydulu GNSS L1 aldatma entegrasyonu ile **DRFM** (RGPO/VGPO) aldatma desteği sağlar ve KTR Bölüm 5 (Aldatma) ile Bölüm 6 (Testler) dokümantasyonunu yazar.

## 2. Sorumlu Olduğu `src/` Dosyaları ve Sınıfları
- `src/signal_processing/analyzer.py`:
  - `AnalogDemodulator`: AM zarf ve FM türev (`np.diff`) demodülasyonu (`carrier_freq=120e3`)
  - `ParameterExtractor`: PRI, PW, Bandwidth, CenterFreq, DutyCycle, SignalType, Multiplexing, ECCM ve Power_RMS çıkarımı
  - `SigMFExporter`: `.sigmf-meta` ve `cf32_le` `.sigmf-data` kayıt çıktısı
- `src/jamming_logic/jammers.py`:
  - `AnalogVoiceJammer`: AM ve FM analog ses aldatma sinyali üretimi (`carrier_freq=120e3`)
  - `GNSSJammer`: 4 sahte uydulu GPS L1 aldatma sinyali üretimi (`gps_l1_freq=150e3`)
  - `DRFMJammer`: `DRFMKernel` üzerinden `rgpo`, `vgpo`, `multi_target`, `combined` aldatma ve RF sönümleme
- `src/signal_processing/drfm.py`:
  - `DRFMKernel`: Hilbert analitik sinyal belleği (`buffer_size=4096`), `generate_rgpo`, `generate_vgpo`, `generate_combined_deception`, `generate_multi_target_deception`

## 3. TEKNOFEST Şartname Görevleri & Hedef KPI'lar
- **Şartname Görevleri:** `ED-06` (Sinyal Dinleme/Demodülasyon & Parametre Çıkarımı), `ET-03` (Analog Telsiz Aldatma), `ET-04` (GNSS Entegrasyonu), `ET-05` (DRFM Desteği) ve **KTR Bölüm 5 & Bölüm 6**.
- **Sayısal KPI'lar:**
  - Demodülasyon & Kayıt: `AnalogDemodulator` (`sample_rate=1e6`, `carrier_freq=120e3`) ile NBFM/AM demodülasyonu ve WAV ses çıktısı
  - PDW Çıkarımı: `0.4 * max(|signal|)` darbe eşiği, `kurtosis > 3.5` (Analog/Dijital ayrımı), `FDMA`/`OFDM` (`spektral düzlük > 0.7`) ve `DSSS` (`PAPR < 15.0`) tespiti
  - Analog Telsiz Aldatma: Hedef yayından **+3 ile +6 dB** baskın sinyal gücüyle **FM Capture Effect** (modülasyon indeksi `5.0`)
  - DRFM Desteği: `buffer_size=4096`, `delay_ms=5.0 ms` RGPO ve `freq_shift_hz=1000.0 Hz` VGPO sahte hedef üretimi

## 4. 6 Haftalık İnteraktif Kontrol Listesi (`6_haftalik_plan.csv`)
- [ ] **1. Hafta:** Telsiz haberleşmesi mantığı ve GPS L1 uydularının çalışma prensibi ile sinyal aldatma (spoofing) nedir notu hazırla *(Hedef: GPS alıcısının nasıl yanıltılabileceğini anlamak)*.
- [ ] **2. Hafta:** Telsiz demodülasyonu (NBFM) ve açık kaynak `gps-sdr-sim` aracını inceleyip sahte efemeris mantığını not al *(Hedef: GPS sahteleme yazılımlarının çalışma mantığını çözmek)*.
- [ ] **3. Hafta:** Capture Effect (FM Güç Yakalama) ve hedef telsiz frekansına baskın sinyal basarak analog ses enjeksiyonu akış şeması çıkar *(Hedef: Voice Spoofing mimarisini kağıt üzerinde netleştirmek)*.
- [ ] **4. Hafta:** Python ile örnek IQ kaydından NBFM ses demodülasyonu yapıp WAV formatında ses çıkaran scripti çalıştır *(Hedef: Telsiz konuşmasını WAV olarak dinleyebilmek)*.
- [ ] **5. Hafta:** Bilişsel Aldatma Entegrasyonu kapsamında GPS koordinat kaydırma ve telsiz ses değiştirme senaryolarının uçtan uca test raporunu hazırla *(Hedef: ET aldatma simülasyonunu tamamlamak)*.
- [ ] **6. Hafta:** KTR Bölüm 5 (GNSS & Telsiz Aldatma Sistemleri) ve Bölüm 6 (Testler) metinleri ile simülasyon sonuçlarını yaz *(Hedef: Raporun aldatma ve test bölümlerini tamamlamak)*.
