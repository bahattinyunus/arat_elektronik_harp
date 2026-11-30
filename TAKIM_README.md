<div align="center">

![Arat Takımı Organizasyon ve Komuta Merkezi](assets/team/arat_team_command.jpg)

# 👥 ARAT TAKIMI — Organizasyon, Görev Dağılımı & 6 Haftalık Yol Haritası
### TEKNOFEST 2026 Elektronik Harp Yarışması Ekip Yönetişim Dokümanı

[⬅️ Ana Proje README'sine Dön](README.md) •
[🤝 Git & CODEOWNERS Rehberi](TAKIM_CALISMA_REHBERI.md) •
[📊 6 Haftalık Plan (CSV)](6_haftalik_plan.csv) •
[📋 Görev Dağılımı (CSV)](gorev_dagilimi.csv)

---

### 📑 Hızlı Erişim Menüsü
[🏛️ Komuta & DKB/YKB](#️-yönetişim-ve-dkb--ykb-sahiplik-mimarisi) •
[📡 Elektronik Destek (ED)](#-elektronik-destek-ed-alt-ekibi) •
[⚡ Elektronik Taarruz (ET)](#-elektronik-taarruz-et-alt-ekibi) •
[📊 RACI & Yedekleme](#-raci--şartname-sorumlu-matrisi) •
[🗓️ 6 Haftalık Sprint](#️-6-haftalık-sprint-yol-haritası--teknofest-takvim-hizalaması) •
[🛰️ Saha Operasyonu & Riskler](#️-11-km²-saha-operasyonu-final-günü-rolleri--risk-yönetimi)

</div>

---

## 🏛️ Yönetişim ve DKB / YKB Sahiplik Mimarisi

Arat takımı, TEKNOFEST 2026 Elektronik Harp Yarışması (*Üniversite ve Üzeri* kategorisi; puanlama ağırlıkları: **KTR %15**, **Sistem Tanımlama Videosu %15**, **Saha Görevleri %70**) kapsamında disiplinlerarası çeviklikle çalışan 4 kişilik çekirdek mühendislik ekibinden oluşmaktadır.

> 🤝 **Eşit Üye Statüsü:** Takım içi görev dağılımı yatay iş birliği (*peer-to-peer*) esasına göre düzenlenmiş olup, mevcut aşamada tüm üyeler eşit yetki ve sorumlulukla **Üye** statüsünde görev yapmaktadır.

Ekip, şartnamenin iki ana direği olan **Elektronik Destek (DESTEK / ED)** ve **Elektronik Taarruz (TAARRUZ / ET)** alt gruplarına ayrılmış olup, her üye kendi ana uzmanlığının yanında çapraz modül desteği de üstlenir.

```mermaid
flowchart TD
    ARAT["Arat Takımı (TEKNOFEST 2026 EH)"]
    ED["DESTEK Alt Ekibi (ED - Elektronik Destek)"]
    ET["TAARRUZ Alt Ekibi (ET - Elektronik Taarruz)"]

    ARAT --> ED
    ARAT --> ET

    BAHATTIN["Bahattin (Üye / DESTEK)"]
    BERIN["Berin (Üye / DESTEK)"]
    EGEHAN["Egehan (Üye / TAARRUZ)"]
    IREM["İrem (Üye / TAARRUZ)"]

    ED --> BAHATTIN
    ED --> BERIN
    ET --> EGEHAN
    ET --> IREM

    DKB01["DKB-01: SDR Alıcı/Verici Ünitesi"]
    DKB02["DKB-02: İşleme Birimi (SBC)"]
    DKB03["DKB-03: Anten Dizisi"]
    DKB04["DKB-04: Güç ve Enerji Yönetimi"]

    YKB01["YKB-01: Sinyal Analiz Motoru"]
    YKB02["YKB-02: AI Karar Destek Birimi"]
    YKB03["YKB-03: ET Kontrol Modülü"]
    YKB04["YKB-04: Taktik Arayüz (UI)"]
    YKB05["YKB-05: Görev Simülatörü"]

    BAHATTIN -->|"Birincil"| DKB01
    EGEHAN -.->|"Destek"| DKB01
    BAHATTIN -->|"Birincil"| DKB02
    BERIN -.->|"Destek"| DKB02
    BAHATTIN -->|"Birincil"| DKB03
    EGEHAN -.->|"Destek"| DKB03
    EGEHAN -->|"Birincil"| DKB04
    BERIN -.->|"Destek"| DKB04

    IREM -->|"Birincil"| YKB01
    EGEHAN -.->|"Destek"| YKB01
    BAHATTIN -.->|"Destek"| YKB01
    BAHATTIN -->|"Birincil"| YKB02
    IREM -.->|"Destek"| YKB02
    EGEHAN -->|"Birincil"| YKB03
    IREM -.->|"Destek"| YKB03
    BERIN -.->|"Destek"| YKB03
    BERIN -->|"Birincil"| YKB04
    BAHATTIN -.->|"Destek"| YKB04
    IREM -->|"Birincil"| YKB05
    BERIN -.->|"Destek"| YKB05
    EGEHAN -.->|"Destek"| YKB05
```

| Kod | Birim Adı (DKB / YKB) | Birincil Sorumlu | Destek Sorumlusu | Fonksiyonel Kapsam |
| :--- | :--- | :--- | :--- | :--- |
| **DKB-01** | **SDR Alıcı/Verici Ünitesi** | **Bahattin** | Egehan | Geniş bantlı RF I/Q alıcı-verici katmanı (`Ettus USRP B210`, `ADALM-Pluto`, `KrakenSDR`, `SoapySDR`/`UHD`) |
| **DKB-02** | **İşleme Birimi (SBC)** | **Bahattin** | Berin | Gerçek zamanlı DSP ve AI çıkarımı (`Raspberry Pi 5 8GB` / `NVIDIA Jetson Orin Nano/NX`) |
| **DKB-03** | **Anten Dizisi** | **Bahattin** | Egehan | Yön bulma için 8x/12x Dairesel Vivaldi dizisi ve taarruz için 70 MHz–6 GHz Log-Periyodik anten |
| **DKB-04** | **Güç ve Enerji Yönetimi** | **Egehan** | Berin | `4S–6S LiPo` batarya bloğu, `PDB` regülatörleri, 150 W PA güç bütçesi ve `LNA`/Band-Pass filtreler |
| **YKB-01** | **Sinyal Analiz Motoru** | **İrem** | Egehan, Bahattin | FFT, Parametre Çıkarımı (`PRI`, `PW`, `BW`, `PDW`), Spektrum Tarama (`CFAR`) ve Demodülasyon (`AM/FM/NBFM`) |
| **YKB-02** | **AI Karar Destek Birimi** | **Bahattin** | İrem | Tehdit Kütüphanesi eşleşmesi, `CNN/ResNet` sınıflandırma, `BayesianDecisionSupport` (ADSS) ve tehdit önceliklendirme |
| **YKB-03** | **ET Kontrol Modülü** | **Egehan** | İrem, Berin | Sürekli (`Spot/Sweep/Baraj`), Arabakışlı (`%90 TX / %10 RX`) ve Aldatma (`Capture Effect` & `GPS L1/L2`) sinyal üretimi |
| **YKB-04** | **Taktik Arayüz (UI)** | **Berin** | Bahattin | Anlık spektrum görünümü, `TDOA/AOA` 2D tehdit haritası ve operatör kontrol paneli (`Arat-UI`) |
| **YKB-05** | **Görev Simülatörü** | **İrem** | Berin, Egehan | Sentetik EH ortamı (`ScenarioManager`, `gps-sdr-sim`, `SigMF/binary` IQ ve `WAV` simülasyonları) |

---

## 📡 Elektronik Destek (ED) Alt Ekibi

![Elektronik Destek Ekibi Teknik Paneli](assets/team/arat_ed_squad.png)

### 🧠 Bahattin — Üye (Yapay Zeka, Bilişsel Karar & Yön Bulma)
* **Rol Özeti:** `DESTEK` ekibinde SDR tabanlı sinyal analizi, Multimodal yapay zeka modülasyon sınıflandırma (AMC), 5 yöntemli LPI radar tespiti, dairesel Vivaldi anten dizisiyle yön bulma (DF) ve otonom karar destek (ADSS) mimarilerinin geliştirilmesi ile alt sistem entegrasyon süreçlerinde görev alır.
* **Sorumlu `src/` Modülleri & Sınıflar:**
  * `src/ai_engine/models.py` (`ResidualBlock1D`, `MultimodalAMC`), `src/ai_engine/dl_classifier.py` (`ConvNetIQ`, `DummyDLClassifier`)
  * `src/ai_engine/classifier.py` (`SignalClassifier`), `src/ai_engine/autonomy_manager.py` (`TacticalCOP`, `AutonomyManager`)
  * `src/ai_engine/adss.py` (`BayesianDecisionSupport`, `DynamicResourceManager`)
  * `src/signal_processing/lpi_detector.py` (`LPIDetector` — Enerji, Hankel-SVD, STFT Chirp, WVD, Entropi)
  * `src/signal_processing/analyzer.py` (`DirectionFinder`, `SpectrumAnalyzer`, `ParameterExtractor`, `SigMFExporter`)
* **TEKNOFEST Görevleri:** `ED-02` (Parametre Çıkarımı), `ED-03` (Yön Bulma DF), `ED-05` (Modülasyon Deşifre), `ET-02` (Otonom/Arabakışlı koordinasyon) ve **KTR Bölüm 1 & Bölüm 4**.
* **Hedef KPI'lar:** Derin öğrenmede **%98+ doğruluk** (*AI Planı hedefi*), DF yön bulmada **< 3° RMS** (8/12 Vivaldi dizisi), LPI tespitinde **>= 3/5** çoğunluk oylaması, ADSS güç limiti **140 W** (`min 5 W` eşiği), sürü kümeleme (**>= 3** yayıcı, **< 2.0 sn** güncellik, **< 15°** AoA yayılımı).
* **Yedek Sorumluluk:** Berin'in TDOA/AOA füzyon ve Taktik UI çıktıları ile Egehan'ın spektrum tespit ve DRFM/karıştırma entegrasyonlarında birincil yedek.
* **6 Haftalık Ana Çıktılar:** *H1:* SDR/IQ modülasyon notu → *H2:* GNU Radio & GQRX flowgraph → *H3:* 8-Vivaldi & MUSIC (<3°) dokümanı → *H4:* CNN SNR doğruluk testi → *H5:* ED Tespit+AI+DF konsol demosu → *H6:* KTR Bölüm 1 & 4. *(Kişisel takip: [arastirmalar/destek_bahattin/](arastirmalar/destek_bahattin/README.md))*

### 🗺️ Berin — Üye (ED Konumlandırma, TDOA/AOA & GNSS Spoofing)
* **Rol Özeti:** `DESTEK` ekibinde coğrafi olarak ayrık Ana ve Yavru istasyonlar arasında **TDOA/AOA** tabanlı çoklu istasyon konum belirleme, **GPS/PPS** zaman senkronizasyonu, istasyonlar arası veri bağı protokolü ve SWaP limit analizlerini yürütür; `TAARRUZ` tarafında **GNSS/GPS L1/L2 Aldatma** geliştirir.
* **Sorumlu `src/` Modülleri & Sınıflar:**
  * `src/signal_processing/tracking.py` (`KalmanFilterDOA`, `Geolocator` — WLS 2D üçgenleme, `MultiTargetTrackerManager` — `max_tracks=10`)
  * `src/jamming_logic/jammers.py` (`GNSSJammer` — 4 sahte uydu takımyıldızı L1 faz kaydırma simülasyonu, `gps_l1_freq=150e3`)
  * Entegrasyon: `src/dashboard/app.py` (Taktik harita API'si), `src/verify_eh.py`
* **TEKNOFEST Görevleri:** `ED-04` (2D/3D Konum Belirleme — Tercihli), `ET-04` (GNSS/GPS Aldatma — Zorunlu L1 + Ek puan L2) ve **KTR Bölüm 2 (Organizasyon, Takvim, Bütçe)**.
* **Hedef KPI'lar:** 2 istasyonla **1×1 km²** sahada **< 3° RMS** destekli AOA+TDOA füzyonu, `Geolocator` **6 ondalık basamak** Lat/Lon hassasiyeti, **10 eşzamanlı iz** (`max_tracks=10`), mikro-saniye **GPS/PPS** senkronizasyonu, **4 sahte uydulu** GPS L1/L2 spoofing, Ana (<10 kg) + Yavru (<10 kg) toplam **< 20 kg** SWaP uyumu.
* **Yedek Sorumluluk:** İrem ile GNSS Spoofing (`ET-04`) alanında karşılıklı yedeklilik; Bahattin'in MUSIC DF, sistem entegrasyonu ve koordinasyon süreçlerinde birincil yedek.
* **6 Haftalık Ana Çıktılar:** *H1:* DF & TDOA/AOA özeti → *H2:* Python TDOA gecikme simülasyonu → *H3:* Ana/Yavru veri bağı & SWaP bütçesi → *H4:* Python 2D harita konum scripti → *H5:* Taktik Harita GUI demosu → *H6:* KTR Bölüm 2 & TDOA grafikleri. *(Kişisel takip: [arastirmalar/destek_berin/](arastirmalar/destek_berin/README.md))*

---

## ⚡ Elektronik Taarruz (ET) Alt Ekibi

![Elektronik Taarruz Ekibi Teknik Paneli](assets/team/arat_et_squad.png)

### 🔥 Egehan — Üye (ET Karıştırma, RF Donanım & Termal/SWaP)
* **Rol Özeti:** `TAARRUZ` ekibinde sürekli karıştırma (Spot, Sweep/FHSS, Baraj), risk uyarlamalı karıştırma ve **%90 TX / %10 RX** arabakışlı (Look-Through) koordinasyonu geliştirir; `DESTEK` tarafında geniş bant spektrum tarama (`SpectrumAnalyzer`) ile RF donanım, 4 bant GaN PA soğutma ve SWaP-C limitlerini yönetir.
* **Sorumlu `src/` Modülleri & Sınıflar:**
  * `src/jamming_logic/jammers.py` (`NoiseJammer`, `BarrageJammer`, `MultiToneJammer`, `AdaptiveNoiseJammer`, `FrequencyHoppingJammer`, `SmartJammer`, `JammerCoordinator`)
  * `src/signal_processing/analyzer.py` (`SpectrumAnalyzer` — FFT, STFT, RMS güç, tepe tespiti)
* **TEKNOFEST Görevleri:** `ED-01` (Sinyal Tespiti), `ET-01` (Sürekli Karıştırma), `ET-02` (Arabakışlı Çalışma) ve **KTR Bölüm 3 (SWaP & Mekanik) + Bölüm 5 (Sürekli/Arabakışlı ET)**.
* **Hedef KPI'lar:** Toplam güç **< 150 W** (*doğrulanmış SWaP hedefi: 125–138 W*), toplam ağırlık **< 20 kg** (*17.6 kg*), maksimum yükseklik **≤ 220 cm** (120 cm tripod + 100 cm Log-Periyodik), 4 bant GaN PA (%50–60 verim) aktif fanlı metal kafes termal yönetimi, **%90 TX / %10 RX** look-through oranı (`look_start_idx = int(N * 0.9)`).
* **Yedek Sorumluluk:** Aynı `jammers.py` ve `analyzer.py` dosyalarını paylaştığı İrem'in ses aldatma (`AnalogVoiceJammer`) ve demodülasyon/SigMF kayıt süreçlerinde birincil RF/kod yedeği.
* **6 Haftalık Ana Çıktılar:** *H1:* RF dB/dBm & Jamming notu → *H2:* GNU Radio Sweep/Baraj flowgraph → *H3:* 4-bant PA 150W bütçe & soğutma taslağı → *H4:* Python SigMF/binary dinamik IQ çıktısı → *H5:* %90 TX / %10 RX durum makinesi → *H6:* KTR Bölüm 3 & 5. *(Kişisel takip: [arastirmalar/taarruz_egehan/](arastirmalar/taarruz_egehan/README.md))*

### 📻 İrem — Üye (Haberleşme, Sinyal Dinleme/Demodülasyon & Aldatma)
* **Rol Özeti:** `TAARRUZ` ekibinde analog telsiz (AM/NBFM) sinyallerinin demodülasyonu, ses kaydı (WAV), darbe/sinyal parametre çıkarımı (`PDW`) ve FM *Capture Effect* tabanlı ses enjeksiyonu ile analog telsiz aldatma geliştirir; ayrıca GPS L1 spoofing entegrasyonu ve DRFM RGPO/VGPO aldatma desteği sunar.
* **Sorumlu `src/` Modülleri & Sınıflar:**
  * `src/signal_processing/analyzer.py` (`AnalogDemodulator` — AM zarf ve FM `np.diff` demodülasyon, `ParameterExtractor`, `SigMFExporter`)
  * `src/jamming_logic/jammers.py` (`AnalogVoiceJammer` — `carrier_freq=120e3`, `GNSSJammer`, `DRFMJammer`)
  * `src/signal_processing/drfm.py` (`DRFMKernel` — `buffer_size=4096`, Hilbert analitik bellek, `generate_rgpo`, `generate_vgpo`, `generate_combined_deception`, `generate_multi_target_deception`)
* **TEKNOFEST Görevleri:** `ED-06` (Sinyal Dinleme & Parametre Çıkarımı), `ET-03` (Analog Telsiz Aldatma), `ET-04` (GNSS Entegrasyonu), `ET-05` (DRFM Desteği) ve **KTR Bölüm 5 (Aldatma) + Bölüm 6 (Testler)**.
* **Hedef KPI'lar:** `AnalogDemodulator` (`1 MHz` örnekleme, `120 kHz` taşıyıcı) ile NBFM/AM ses demodülasyonu ve WAV kaydı, `ParameterExtractor` ile (`0.4 * max` darbe eşiği, `kurtosis > 3.5` analog/dijital, FDMA/OFDM & DSSS `PAPR < 15.0`) PDW üretimi, **+3 ile +6 dB** baskın **FM Capture Effect** ses aldatma, DRFM **5.0 ms RGPO** / **1000 Hz VGPO** aldatma desteği.
* **Yedek Sorumluluk:** Egehan'ın sürekli/baraj/arabakışlı karıştırma (`jammers.py`) modüllerinde TAARRUZ grup içi birincil yedek ve Berin'in GNSS L1 spoofing çalışmalarında çapraz yedek.
* **6 Haftalık Ana Çıktılar:** *H1:* Telsiz & GPS L1 spoofing notu → *H2:* NBFM demodülasyon & `gps-sdr-sim` notu → *H3:* Capture Effect ses enjeksiyon planı → *H4:* Python NBFM IQ→WAV scripti → *H5:* GPS + Telsiz Spoofing test raporu → *H6:* KTR Bölüm 5 & 6. *(Kişisel takip: [arastirmalar/taarruz_irem/](arastirmalar/taarruz_irem/README.md))*

---

## 📊 RACI & Şartname-Sorumlu Matrisi

Tüm üyeler eşit **Üye** statüsünde olduğundan, her teknik görevde onay ve yürütme sorumluluğu (`A/R`) ilgili modül sahibine verilmiştir; ortak teslimatlar tüm ekip tarafından birlikte yürütülüp çapraz onaylanır.

**Kodlama:** **R** = Sorumlu (İşi Yürüten) | **A** = Hesap Veren / Modül Onayı | **C** = Danışılan | **I** = Bilgilendirilen | **A/R** = Hem Onaylayan Hem Yürüten

| Görev / Değerlendirme Kriteri | Ağırlık / Tip | Bahattin | Berin | Egehan | İrem |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **ED-01: Sinyal Tespiti** (`SpectrumAnalyzer`, `LPIDetector`) | Zorunlu | **C** | **I** | **A/R** | **C** |
| **ED-02: Parametre Çıkarımı** (`ParameterExtractor`, `MultimodalAMC`) | Zorunlu | **A/R** | **I** | **C** | **R** |
| **ED-03: Yön Bulma (DF)** (`DirectionFinder` — Vivaldi + MUSIC) | Zorunlu | **A/R** | **C** | **C** | **I** |
| **ED-04: Konum Belirleme** (`Geolocator`, `MultiTargetTrackerManager` — TDOA/AOA) | Tercihli | **C** | **A/R** | **C** | **I** |
| **ED-05: Modülasyon Deşifre** (`MultimodalAMC` / `ConvNetIQ` CNN) | Tercihli | **A/R** | **I** | **C** | **C** |
| **ED-06: Sinyal Dinleme/İzleme** (`AnalogDemodulator`, PDW, WAV) | Zorunlu | **C** | **I** | **C** | **A/R** |
| **ET-01: Sürekli Karıştırma** (`NoiseJammer`, `BarrageJammer`, PA) | Zorunlu | **C** | **I** | **A/R** | **C** |
| **ET-02: Arabakışlı Çalışma** (`JammerCoordinator` — %90 TX / %10 RX) | Zorunlu | **R** | **C** | **A/R** | **C** |
| **ET-03: Analog Telsiz Aldatma** (`AnalogVoiceJammer` — Capture Effect) | Zorunlu | **C** | **I** | **C** | **A/R** |
| **ET-04: GNSS / GPS Aldatma** (`GNSSJammer` — GPS L1/L2 Spoofing) | Zorunlu | **C** | **A/R** | **C** | **C** |
| **ET-05: DRFM Aldatma** (`DRFMKernel`, `DRFMJammer` — RGPO/VGPO) | Tercihli | **C** | **C** | **A/R** | **C** |
| **Kritik Tasarım Raporu (KTR)** *(Ortak Sorumluluk & Onay)* | **%15** | **R** | **R** | **R** | **R** |
| **Sistem Tanımlama Videosu (STV)** *(Ortak Sorumluluk & Onay)* | **%15** | **R** | **R** | **R** | **R** |
| **Saha Görevi (Final Görev Puanlaması)** *(1×1 km² Açık Alan)* | **%70** | **R** | **R** | **R** | **R** |
| **Özel Ödül: En İyi Takım Ruhu** | Özel Ödül | **R** | **R** | **R** | **R** |
| **Özel Ödül: ED/ET Alanında En İyi Sistem Mimarisi** | Özel Ödül | **R** | **C** | **R** | **C** |
| **Özel Ödül: En İyi Yapay Zekâ Uygulaması** | Özel Ödül | **A/R** | **I** | **C** | **C** |
| **Özel Ödül: En İyi Kullanıcı Arayüzü (UI)** (`app.py` & `cli_dashboard.py`) | Özel Ödül | **R** | **A/R** | **R** | **R** |

### 🛡️ Çapraz Yedekleme (Bus-Factor) Planı
Takımda tekil hata noktası kalmaması için her kritik DKB/YKB biriminin birincil ve yedek sorumlusu tanımlanmıştır:

| Kritik Alt Sistem | Birincil (Primary) | Yedek (Backup) | Devir / Acil Durum Protokolü |
| :--- | :--- | :--- | :--- |
| **DKB-01 / DKB-03: SDR & Anten Dizileri** | **Egehan / Bahattin** | **Bahattin / Berin** | Donanım arızasında `SoapySDR/UHD` üzerinden yedek SDR'a veya `launcher.py --mode simulation` moduna geçiş |
| **DKB-02 / YKB-02: SBC & AI Karar Motoru** | **Bahattin** | **Berin** | `models/multimodal_amc_v3.pt` her iki cihazda tutulur; AI hatasında manuel/kural tabanlı CFAR+PDW moduna geçiş |
| **DKB-04: Güç (<150 W) & Termal Yönetim** | **Egehan** | **İrem** | Isınma durumunda duty cycle düşürülür veya %90 TX / %10 RX arabakışlı karıştırma profiline geçilir |
| **YKB-01d: Çift İstasyon TDOA/AOA & GPS/PPS** | **Berin** | **Bahattin** | Yavru link veya PPS senkronu koparsa sistem otomatik Ana İstasyon tekil MUSIC AOA yön kestirimine düşer |
| **YKB-03c / YKB-03d: Telsiz & GNSS Aldatma** | **İrem / Berin** | **Egehan / İrem** | Ön tanımlı `AnalogVoiceJammer` (+3..+6 dB) ve `GNSSJammer` profilleri ortak repodan doğrudan tetiklenir |
| **YKB-04 / YKB-05: Taktik GUI, CLI & Doğrulama** | **Bahattin** | **İrem / Egehan** | Web GUI yanıt vermezse `launcher.py --mode dashboard` (CLI) açılır; her değişiklik `python src/verify_eh.py` ile doğrulanır |

---

## 🗓️ 6 Haftalık Sprint Yol Haritası & TEKNOFEST Takvim Hizalaması

![6 Haftalık Görev Yol Haritası](assets/team/arat_6week_roadmap.png)

```mermaid
flowchart LR
  subgraph H1["1. Hafta: Temel Kavramlar"]
    W1_B["Bahattin (ED): SDR, IQ ve Modulasyon"]
    W1_Be["Berin (ED): DF, TDOA ve AOA Temelleri"]
    W1_E["Egehan (ET): RF dB/dBm ve Jamming"]
    W1_I["Irem (ET): Telsiz ve GPS L1 Spoofing"]
  end
  subgraph H2["2. Hafta: Araclar & Ilk Sim"]
    W2_B["Bahattin: GNU Radio & GQRX I/Q"]
    W2_Be["Berin: Python TDOA & GPS/PPS"]
    W2_E["Egehan: GNU Radio Sweep & Baraj"]
    W2_I["Irem: NBFM & gps-sdr-sim"]
  end
  subgraph H3["3. Hafta: Mimari & SWaP"]
    W3_B["Bahattin: 8-Vivaldi & MUSIC DF"]
    W3_Be["Berin: Veri Bagi & SWaP Butcesi"]
    W3_E["Egehan: 4-Bant PA (150W) & Sogutma"]
    W3_I["Irem: Capture Effect Ses Plani"]
  end
  subgraph H4["4. Hafta: Python & AI"]
    W4_B["Bahattin: CNN SNR Testi"]
    W4_Be["Berin: 2D Harita Konum Kodu"]
    W4_E["Egehan: SigMF Dinamik Jamming"]
    W4_I["Irem: NBFM IQ-WAV Demod"]
  end
  subgraph H5["5. Hafta: Entegrasyon & UI"]
    W5_B["Bahattin: ED Zincir Konsol Demosu"]
    W5_Be["Berin: Coklu Istasyon Taktik GUI"]
    W5_E["Egehan: %90 TX / %10 RX Makinesi"]
    W5_I["Irem: Bilissel Aldatma Raporu"]
  end
  subgraph H6["6. Hafta: KTR & PR Birlestirme"]
    W6_ALL["Ortak Takim Onayi ile Tam KTR Paketi (Bolum 1-6)"]
  end

  W1_B --> W2_B --> W3_B --> W4_B --> W5_B --> W6_ALL
  W1_Be --> W2_Be --> W3_Be --> W4_Be --> W5_Be --> W6_ALL
  W1_E --> W2_E --> W3_E --> W4_E --> W5_E --> W6_ALL
  W1_I --> W2_I --> W3_I --> W4_I --> W5_I --> W6_ALL

  W1_I -.->|"GPS L1 zamani"| W2_Be
  W2_E -.->|"Baskin sinyal mantigi"| W3_I
  W3_Be <-->|"Ortak SWaP / 150W"| W3_E
  W5_B -->|"Tespit+AI+DF"| W5_Be
  W5_B -.->|"%10 RX denetimi"| W5_E
```

| Hafta | Ana Odak | Üyeler Arası Teslim / Entegrasyon (Handoff) | Tanımlı Bitiş Kriteri (Definition of Done) | TEKNOFEST Takvim Hizalaması |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hafta** | Kuramsal temel: SDR/IQ, DF & TDOA/AOA, RF dB/dBm, Telsiz & GPS L1 | İrem'in GPS L1 notu Berin'in 2. hafta GNSS hazırlığına; Egehan'ın dB/dBm notu İrem'in Capture Effect tasarımına girdi verir. | Tüm üyelerin 1–2 sayfalık kavram özetleri `arastirmalar/` altına PR ile eklenir. | **Son Başvuru (10 Mart)** sonrası takım terminolojisini oturtur. |
| **2. Hafta** | Açık kaynak SDR & ilk simülasyonlar (GNU Radio, Python TDOA, `gps-sdr-sim`) | İrem'in sahte efemeris incelemesi Berin'in GPS/PPS senkronuyla eşleşir; GNU Radio flowgraph deneyimleri paylaşılır. | Spektrogram izleme, 2 alıcı TDOA simülasyonu, Sweep/Baraj flowgraph ve `gps-sdr-sim` notu tamam. | **TYF (24 Mart)** teknik yeterlilik simülasyon zeminini doğrular. |
| **3. Hafta** | Donanım mimarisi, matematiksel modeller ve SWaP-C bütçesi | Berin'in SWaP bütçesi ile Egehan'ın 4 bant 150 W PA & termal tasarımı hizalanır (KTR Bölüm 3 girdisi). | MUSIC 8-anten geometrisi, istasyon veri bağı protokolü, PA termal taslağı, Voice Spoofing akışı hazır. | **TYF (24 Mart)** ve **KTR (30 Nisan)** donanım omurgasını kurar. |
| **4. Hafta** | Python/AI geliştirme ve sentetik IQ üretimi | Bahattin'in CNN çıktıları ve Berin'in 2D harita scripti 5. haftadaki ED+GUI birleşimine aktarılır. | CNN SNR doğruluk testi, 2D (x,y) konum kodu, SigMF/binary dinamik IQ ve NBFM WAV çıktısı çalışır. | **KTR (30 Nisan)** için nicel simülasyon ve başarım metriklerini üretir. |
| **5. Hafta** | Alt sistem entegrasyonu ve Taktik Arayüz (GUI) | Bahattin'in ED zinciri Berin'in Taktik Harita GUI'sine ve Egehan'ın %90 TX / %10 RX denetimine bağlanır. | ED konsol demosu, 2 istasyonlu Taktik Harita GUI, Look-Through durum makinesi ve Spoofing testi tamam. | **KTR** ekran görsellerini ve **STV (14 Temmuz, %15)** yazılım çekirdeğini verir. |
| **6. Hafta** | KTR rapor bölümlerinin yazımı ve tüm paketlerin birleştirilmesi | Üyeler 3–5. hafta çıktılarını KTR Bölüm 1–6'ya işler; ekip içi ortak PR (*peer review*) onaylarıyla `main` dalında birleştirilir. | KTR Bölüm 1 & 4 (Bahattin), Bölüm 2 (Berin), Bölüm 3 & 5 (Egehan), Bölüm 5 & 6 (İrem) teslim edilir. | **KTR (30 Nisan, %15)** teslimi; **Final (Ağu-Eyl, %70)** saha geçiş planı. |

---

## 🛰️ 1×1 km² Saha Operasyonu, Final Günü Rolleri & Risk Yönetimi

![1x1 km2 Saha Operasyonu ve Çift İstasyon Haritasi](assets/team/arat_field_ops.png)

Şartname gereği **1×1 km²** açık alanda, final sahasında **en fazla 5 kişi** (+ Danışman) limitiyle, **< 220 cm** yükseklik, **< 20 kg** ağırlık ve **< 150 W** güç sınırları altında yürütülecek operasyon planı:

| Final Operasyon Fazı | Birincil Sorumlu | Destek Sorumlusu | Saha Kritik Kontrol Listesi |
| :--- | :--- | :--- | :--- |
| **Kurulum & Tripod/Anten Montajı** | **Egehan** | **Berin** | Ana (7.8 kg, 8x Vivaldi) ve Yavru (5.6 kg, 90° Vivaldi) istasyonların 1×1 km² TDOA bazına göre sabitlenmesi; 120 cm tripod + 100 cm Log-Periyodik toplam yüksekliğin **≤ 220 cm** ve toplam ağırlığın **< 20 kg** doğrulanması. |
| **Teknik Kontrol & RF Güç Ölçümü** | **Egehan** | **Bahattin** | Hakem teknik kontrolünde 70 MHz–6000 MHz spektrum tarama, RF çıkış gücü ve toplam tüketimin **< 150 W** (laptop hariç) olduğunun ölçülmesi; `SoapySDR/UHD` ile USRP/SBC loopback testi. |
| **Canlı ED/ET Operatör Konsolu** | **Bahattin** | **İrem** | Arat Taktik UI üzerinden CFAR/WVD tespit, CNN sınıflandırma (>%90), MUSIC (<3° RMS), %90 TX / %10 RX arabakışlı karıştırma, FM *Capture Effect* ve GPS L1/L2 aldatma icrası. |
| **Yavru İstasyon & Veri Bağı Senkronu** | **Berin** | **Bahattin** | Ana–Yavru istasyonlar arası düşük gecikmeli WiFi veri bağı ve **GPS/PPS** hassas zaman damgalama kilidi; 2D haritada İHA/yer hedefi TDOA+AOA konum kestiriminin canlı izlenmesi. |
| **Termal, Batarya & Ses/Kriz Müdahalesi** | **İrem** & **Egehan** | **Tüm Ekip + Danışman** | 4x GaN PA metal kafes/çift fan termal sensör takibi, LiPo/PDB gerilim kontrolü, analog telsiz WAV/PDW kaydı ve saha maks. 5 kişi sınırına tam uyum. |

### ⚠️ Takım & Proje Risk Matrisi

| Risk | Olasılık / Etki | Sorumlu | Önlem & B Planı |
| :--- | :---: | :--- | :--- |
| **Yeni Başlayan Öğrenme Eğrisi** *(RF, DSP, AI adaptasyonu)* | Yüksek / Orta-Yüksek | **Tüm Üyeler** (Danışman eşliğinde) | **Önlem:** 6 haftalık kademeli plan + `SoapySDR/UHD` donanım izolasyonu. **B Planı:** Zorunlu asgari çekirdek görevlere (ED: Tespit+Parametre+DF; ET: 1 Jamming + 1 Spoofing) odaklanma. |
| **RF PA Aşırı Isınma & 150 W Limiti** *(140–195 W pik riski)* | Yüksek / Çok Yüksek | **Egehan** | **Önlem:** %50–60 verimli GaN PA, metal kafes + çift fanlı aktif soğutma. **B Planı:** Duty cycle sınırlandırması; %90 TX / %10 RX arabakışta hedef susunca TX'in derhal kesilmesi. |
| **SDR / Anten Tedarik Gecikmesi** | Orta / Yüksek | **Bahattin** & **Egehan** | **Önlem:** SITL simülasyon ve 3D baskı (PEEK / Karbon PLA) hızlı prototipleme. **B Planı:** `SoapySDR` soyutlamasıyla USRP yerine ADALM-Pluto/KrakenSDR veya simülasyon doğrulamasına geçiş. |
| **Ana–Yavru İstasyon TDOA Zaman Kayması** | Orta-Yüksek / Yüksek | **Berin** | **Önlem:** TCXO/GPSDO destekli GPS/PPS zaman damgalama ve açık arazi baz uzunluğu testi. **B Planı:** TDOA saparsa konum kestiriminde 8/12 kanallı MUSIC AOA triangülasyonuna öncelik verilmesi. |
| **Git Merge Çakışmaları & Kod Regresyonu** | Orta / Orta | **Tüm Üyeler** | **Önlem:** Üye bazlı `arastirmalar/` klasörleri, `feature/...` dalları ve merge öncesi zorunlu `python src/verify_eh.py` kapısı. **B Planı:** SBC üzerinde kararlı v3.0 yedek sürüm imajı tutma. |
| **Co-Site Kendi Kendini Körleştirme** *(Aynı tripodda ED+ET)* | Yüksek / Çok Yüksek | **Egehan** | **Önlem:** PA metal kafes izolasyonu, Band-Pass filtreleme ve %90 TX / %10 RX hızlı anahtarlama. **B Planı:** Yarı-dupleks zaman paylaşımlı nöbetleşe çalışma veya ED/ET görevlerini Ana ve Yavru istasyonlara ayırma. |

---

## 🤝 Mühendislik İş Akışı, Kod Sahipliği & Takım Kaynakları

1. **Bireysel Çalışma Alanları & Branch Kuralı:** Her üye notlarını `arastirmalar/<ekip_uye>/` klasörüne, kodlarını ise `feature/<ekip>-<uye>-<konu>` dalına gönderir; `main` dalına merge öncesi `python src/verify_eh.py` ve `pytest tests/ -v` testlerinin geçmesi zorunludur.
2. **Haftalık Senkronizasyon Ritüelleri:** **Çarşamba 15 dk** Blokaj & İlerleme Standup'ı + **Pazar 30 dk** Demo, Bilgi Paylaşımı & PR Birleştirme Toplantısı.
3. **Takım Dokümanları ve Doğrudan Bağlantılar:**
   * 📘 **[Takım Çalışma, CODEOWNERS & PR Rehberi (TAKIM_CALISMA_REHBERI.md)](TAKIM_CALISMA_REHBERI.md)**
   * 📊 **[6 Haftalık Detaylı Çalışma Planı (6_haftalik_plan.csv)](6_haftalik_plan.csv)** • 📋 **[Görev Dağılım Matrisi (gorev_dagilimi.csv)](gorev_dagilimi.csv)**
   * 📂 **Üye Klasörleri:** [Bahattin](arastirmalar/destek_bahattin/README.md) • [Berin](arastirmalar/destek_berin/README.md) • [Egehan](arastirmalar/taarruz_egehan/README.md) • [İrem](arastirmalar/taarruz_irem/README.md)
   * 🏠 **[Ana Proje README'sine Dön](README.md)**
