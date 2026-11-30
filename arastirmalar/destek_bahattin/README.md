# 🧠 Bahattin — Üye Dosyası & Araştırma Merkezi

* **Ekip:** Elektronik Destek (DESTEK / ED) — **Takım Kaptanı**
* **Unvan:** Yapay Zeka, Bilişsel Karar & Yön Bulma (DF) Lideri
* **Yedek Sorumluluk:** Berin (`TDOA/AOA` füzyon & Taktik UI) ve Egehan (`ED-01` spektrum tespit / `DRFM` entegrasyonu)

---

## 1. Rol Özeti
Bahattin, `DESTEK` ekibi bünyesinde SDR tabanlı sinyal analizi, yapay zeka destekli otomatik modülasyon sınıflandırma (AMC), 5 yöntemli LPI radar tespiti, dairesel Vivaldi anten dizisiyle yön bulma (DF) ve otonom karar destek (ADSS) mimarilerinin geliştirilmesinden sorumludur. Ayrıca 6 haftalık planın finalinde KTR Bölüm 1 (Sistem Özeti) ve Bölüm 4 (ED Görevleri & Ekran Görselleri) yazımını üstlenir.

## 2. Sorumlu Olduğu `src/` Dosyaları ve Sınıfları
- `src/ai_engine/models.py`: `ResidualBlock1D`, `MultimodalAMC` (1D-ResNet I/Q + spektral fusion)
- `src/ai_engine/dl_classifier.py`: `ConvNetIQ`, `DummyDLClassifier` (7 sınıflı 1D-CNN & fallback)
- `src/ai_engine/classifier.py`: `SignalClassifier` (9 sınıflı spektral + darbe parametresi tabanlı sınıflandırıcı)
- `src/ai_engine/autonomy_manager.py`: `TacticalCOP`, `AutonomyManager` (çoklu sensör füzyonu, sürü kümeleme, strateji seçimi)
- `src/ai_engine/adss.py`: `BayesianDecisionSupport`, `DynamicResourceManager` (`max_power_w=140`, min `5W` eşiği)
- `src/signal_processing/analyzer.py`: `DirectionFinder` (12 antenli dairesel dizi + faz interferometrisi), `SpectrumAnalyzer`, `ParameterExtractor`, `SigMFExporter`
- `src/signal_processing/lpi_detector.py`: `LPIDetector` (Enerji, Hankel-SVD, STFT Chirp, Pseudo-WVD, Spektral Entropi)

## 3. TEKNOFEST Şartname Görevleri & Hedef KPI'lar
- **Şartname Görevleri:** `ED-02` (Parametre Çıkarımı), `ED-03` (Yön Bulma DF), `ED-05` (Modülasyon Deşifre), `ET-02` (Otonom/Arabakışlı Koordinasyon) ve "En İyi Yapay Zekâ Uygulaması" ödül hedefi.
- **Sayısal KPI'lar:**
  - AI Modülasyon Sınıflandırma: **%98+ doğruluk** (*AI Planı hedefi*; yüksek DL eşiği `>= 0.85`)
  - Yön Bulma (DF): **< 3° RMS** (8/12 anten dairesel Vivaldi geometrisi)
  - LPI Tespit: **>= 3/5** çoğunluk oylaması (`threshold_db=-15.0`, `singular_ratio_thresh=2.2`, `entropy_threshold=0.85`)
  - ADSS Kaynak Dağıtımı: `max_power_w=140`, `min_threshold=5W`, risk eşiği `>= 5`
  - Sürü Kümeleme: `>= 3` yayıcı, `< 2.0 sn` güncellik, `< 15.0°` AoA yayılımı

## 4. 6 Haftalık İnteraktif Kontrol Listesi (`6_haftalik_plan.csv`)
- [ ] **1. Hafta:** SDR Temelleri & Modülasyon Türleri (AM, FM, FSK, PSK) üzerine 1–2 sayfalık özet not ve modülasyon spektrogram görselleri üret *(Hedef: Frekans uzayı ve IQ mantığını kavramak)*.
- [ ] **2. Hafta:** GNU Radio & GQRX kurulumunu yap, hazır I/Q kayıtlarını incele ve flowgraph ile spektrogram izle *(Hedef: Açık kaynak SDR araçlarını tanımak)*.
- [ ] **3. Hafta:** Vivaldi Anten Dizisi & Faz Karşılaştırmalı MUSIC Yön Bulma algoritmasının matematiksel adımlarını ve 8-anten geometrisini dokümante et *(Hedef: < 3° açı kestirimi teorisini netleştirmek)*.
- [ ] **4. Hafta:** Repodaki Yapay Zeka Modülasyon Sınıflandırıcısını (CNN) sentetik IQ verileriyle çalıştırıp doğruluk (`% accuracy`) testini al *(Hedef: Farklı SNR seviyelerindeki başarımı görmek)*.
- [ ] **5. Hafta:** ED algoritmalarını (Tespit + AI Sınıflandırma + DF) birleştirerek sinyal tipi ve yönünü tek ekranda basan konsol demosu geliştir *(Hedef: ED zincirleme entegrasyonunu sağlamak)*.
- [ ] **6. Hafta:** KTR Bölüm 1 (Sistem Özeti) & Bölüm 4 (ED Görevleri & Ekran Görselleri) metinlerini ve mimari blok şemalarını tamamla *(Hedef: Raporun ED bölümünü tam puan alacak şekilde bitirmek)*.
