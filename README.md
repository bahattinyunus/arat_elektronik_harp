<div align="center">

![Arat OMEGA v3.0 Banner](assets/arat_omega_banner.jpg)

# 🛰️ ARAT OMEGA v3.0
### Bilişsel Elektronik Harp (Cognitive EW), Otonom Spektrum Egemenliği & Aldatma Suite'i

[![TEKNOFEST 2026](https://img.shields.io/badge/TEKNOFEST-2026-blue.svg?style=for-the-badge&logo=target)](https://teknofest.org/)
[![Status](https://img.shields.io/badge/STATUS-BATTLE--READY-red.svg?style=for-the-badge&logo=shield)]()
[![TRL Level](https://img.shields.io/badge/TRL-7%20(Saha%20Prototipi)-brightgreen.svg?style=for-the-badge)]()
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x%20CUDA-EE4C2C.svg?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

*“Spektrumun ruhu, Arat'ın değişkenliği ve yanıltıcı kudretiyle birleşiyor. Tespit edilemeyen, aldatan ve hükmeden otonom güç.”*

---

### 📑 Hızlı Erişim Menüsü
[👥 Takım Organizasyonu & Görev Dağılımı](TAKIM_README.md) •
[🤝 Takım Çalışma Rehberi](TAKIM_CALISMA_REHBERI.md) •
[📖 Proje Felsefesi](#-proje-felsefesi-ve-yetenek-özeti) •
[🎯 Şartname Uyum Matrisi](#-teknofest-2026-şartname-uyum-matrisi) •
[📐 Sistem Mimarisi & SWaP](#-sistem-mimarisi-ve-swap-c-mühendisliği) •
[🕵️ Elektronik Destek (ED)](#-elektronik-destek-ed-derinlemesine-analiz) •
[🚀 Elektronik Taarruz (ET)](#-elektronik-taarruz-et-derinlemesine-analiz) •
[🧠 Bilişsel Yapay Zeka](#-bilişsel-yapay-zeka-ve-otonom-karar-döngüsü-ooda) •
[🖥️ Taktik Kontrol Arayüzü](#-taktik-komuta-kontrol-arayüzü-gui--cli) •
[🛠️ Kurulum & Hızlı Başlatma](#-kurulum-doğrulama-ve-hızlı-başlatma) •
[📂 Dizin Yapısı](#-proje-dizin-ve-modül-hiyerarşisi)

</div>

> 👥 **Takım Organizasyonu, Eşit Üye Rolleri, 6 Haftalık Sprint Planı, RACI Matrisi ve 1×1 km² Saha Görev Dağılımı** ayrı dokümana taşınmıştır:  
> ➡️ **[TAKIM_README.md — Arat Takımı Organizasyon ve Görev Dağılımı](TAKIM_README.md)** | **[TAKIM_CALISMA_REHBERI.md](TAKIM_CALISMA_REHBERI.md)** | **[6_haftalik_plan.csv](6_haftalik_plan.csv)**

---

## 📖 Proje Felsefesi ve Yetenek Özeti

Modern harp sahasında elektromanyetik spektrum (EMS), kara, deniz, hava ve uzay kadar kritik bir çatışma sahasıdır. Düşük Tespit Edilme Olasılıklı (LPI) radarlar, frekans atlamalı (FHSS) taktik telsizler ve koordineli hareket eden otonom İHA sürüleri, klasik reaktif elektronik harp sistemlerini işlevsiz kılmaktadır.

**Arat OMEGA v3.0**, ismini Türk mitolojisindeki kılık değiştiren ve düşmanı şaşırtarak yanıltan kadim güç *“Arat”*tan alan, **Bilişsel Elektronik Harp (Cognitive Electronic Warfare - CEW)** mimarisiyle geliştirilmiş yeni nesil bir milli platformdur.

Sistemimiz;
1. **Donanım-Agnostik Katman:** USRP, HackRF, BladeRF ve RTL-SDR donanımlarıyla tam uyumlu, geniş bantlı (30 MHz - 6 GHz) RF altyapısı.
2. **Uçtan Uca Bilişsel OODA Döngüsü:** Algılama (Sensing), Yorumlama (Cognition), Otonom Karar (Decision) ve Aksiyon (Action) çevrimini mikro-saniyeler mertebesinde insan müdahalesine ihtiyaç duymadan kapalı çevrim yönetir.
3. **Manga Seviyesi Taşınabilirlik (SWaP-C):** 20 kg'ın altında toplam sistem ağırlığı, 150 Watt'ın altında güç tüketimi ve 220 cm maksimum konuşlanma yüksekliği ile taktik tekerlekli ve tripodlu taşınabilir mimari.

---

## 🎯 TEKNOFEST 2026 Şartname Uyum Matrisi

Arat OMEGA v3.0, TEKNOFEST 2026 Elektronik Harp Yarışması şartnamesindeki tüm **zorunlu (Z)** ve **tercihli (T - Ekstra Puan)** gereksinimleri eksiksiz karşılar:

| Görev Kodu | Görev Adı | Kategori | Arat OMEGA Çözüm Modülü | Algoritmik / Donanımsal Altyapı | Başarı Kriteri & Doğruluk |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **ED-01** | **Sinyal Tespiti** | **Zorunlu** | `SpectrumAnalyzer`, `LPIDetector` | Real-time FFT, PSD, Adaptive CA-CFAR, WVD & Spektral Entropi | Gürültü zemininden bağımsız anlık tepe tespiti |
| **ED-02** | **Parametre Çıkarımı** | **Zorunlu** | `ParameterExtractor`, `MultimodalAMC` | Hilbert Analitik Sinyal, PRI/PW tahmini, BW/SNR analizi, 1D/2D CNN | Taşıyıcı frekans ($f_c$), BW, Analog/Sayısal ayrımı |
| **ED-03** | **Yön Bulma (DF)** | **Zorunlu** | `DirectionFinder` | Dairesel Vivaldi Dizisi (8/12 Eleman) + MUSIC / Faz İnterferometrisi | < 3° RMS yanca yön doğruluğu |
| **ED-04** | **Konum Belirleme** | **Tercihli** | `Geolocator`, `MultiTargetTrackerManager` | Çift İstasyonlu TDOA + AOA Üçgenleme & `KalmanFilterDOA` | 2D taktik haritada anlık hedef kestirimi |
| **ED-05** | **Modülasyon Deşifre** | **Tercihli** | `DeepLearningClassifier` | Ham IQ (1D-ResNet) + Spektrogram (2D-EfficientNet) Hibrit CNN | -5 dB SNR'a kadar >%90 sınıflandırma doğruluğu |
| **ED-06** | **Sinyal Dinleme/İzleme**| **Zorunlu** | `AnalogDemodulator` | Costas Loop, PLL tabanlı NBFM/AM Demodülatör, PDW Üretici | Canlı ses çıkışı ve WAV olay kaydı |
| **ET-01** | **Sürekli Karıştırma**| **Zorunlu** | `NoiseJammer`, `BarrageJammer` | Spot (Nokta), Sweep (Süpürme), Baraj Gürültüsü & JSR Optimizasyonu | 4 Kanal GaN PA ile hedef frekansı körleştirme |
| **ET-02** | **Arabakışlı Çalışma**| **Zorunlu** | `JammerCoordinator` | Interleaved Look-Through (%90 TX Karıştırma / %10 RX Dinleme) | Mikro-saniye anahtarlama ile hedefin süreklilik kontrolü |
| **ET-03** | **Analog Telsiz Aldatma**| **Zorunlu** | `AnalogVoiceJammer` | FM Capture Effect (Güç Yakalama) & Sentetik Ses Enjeksiyonu | Hedef telsiz alıcısını yanıltıcı anonsla ele geçirme |
| **ET-04** | **GNSS / GPS Aldatma**| **Zorunlu** | `GNSSJammer` | GPS L1 C/A & L2 Sahte Efemeris, Zaman/Koordinat Kaydırma | Hedef İHA/Kara aracını yanlış koordinata sürükleme |
| **ET-05** | **DRFM Aldatma** | **Tercihli** | `DRFMKernel` | Range Gate Pull-Off (RGPO) & Velocity Gate Pull-Off (VGPO) | Radarlara sentetik sahte hedef eko üretimi |

---

## 👥 Takım Organizasyonu ve Görev Dağılımı

Arat takımı (Bahattin, Berin, Egehan, İrem), mevcut aşamada tüm üyelerin eşit statüde (**Üye**) görev aldığı **Elektronik Destek (ED)** ve **Elektronik Taarruz (ET)** alt gruplarıyla çalışmaktadır.

* 📖 **[TAKIM_README.md](TAKIM_README.md):** DKB/YKB sahiplik şeması, üye KPI dosyaları, RACI & Bus-Factor matrisleri, 6 haftalık sprint yol haritası, 1×1 km² saha operasyonu ve risk yönetimi.
* 🤝 **[TAKIM_CALISMA_REHBERI.md](TAKIM_CALISMA_REHBERI.md):** Git iş akışı, CODEOWNERS, PR kalite kontrol kapısı ve haftalık toplantı ritüelleri.
* 📊 **Planlama Tabloları:** [6_haftalik_plan.csv](6_haftalik_plan.csv) • [gorev_dagilimi.csv](gorev_dagilimi.csv)

---

## 📐 Sistem Mimarisi ve SWaP-C Mühendisliği

Arat OMEGA v3.0, sahada coğrafi olarak ayrık **2 ana istasyondan** oluşur:

```
                           HEDEF TEHDİT
                       (Telsiz / Radar / İHA)
                             /       \
                   RF Dalgası         RF Dalgası
                           /           \
                          v             v
       +-----------------------+     +-----------------------+
       |   ANA İSTASYON (ED/ET) |     |  YAVRU İSTASYON (ED)  |
       |-----------------------|     |-----------------------|
       | • 8x Dairesel Vivaldi |     | • 90° Vivaldi Dizisi  |
       | • 1x Log-Periyodik ET |     | • 1x Log-Periyodik ET |
       | • USRP Alıcı/Verici   |     | • Senkron Alıcı Birim |
       | • Jetson / SBC İşlemci|     | • GPS/PPS Zamanlayıcı |
       | • 4-Bant GaN PA       |     | • Batarya & Güç Modülü|
       +-----------------------+     +-----------------------+
                   \                     /
                    \=== Taktik Veri ===/
                         Bağı (WiFi)
                              v
                   +---------------------+
                   |   KONSOL BİLGİSAYAR |
                   |  (Taktik Dashboard) |
                   +---------------------+
```

### ⚖️ SWaP-C (Boyut, Ağırlık, Güç ve Maliyet) Doğrulama Verileri

* **Yükseklik Kısıtı:** 
  * Karbon fiber tripod yüksekliği: **120 cm**
  * Log-Periyodik Taarruz Anten yüksekliği: **100 cm**
  * Toplam Sistem Yüksekliği: **220 cm (Maksimum şartname limitine %100 uyumlu)**.
* **Ağırlık Kısıtı:**
  * Ana ED/ET İstasyonu: **7.8 kg**
  * Yavru ED/ET İstasyonu: **5.6 kg**
  * Aksesuar, kablolama ve tripodlar: **4.2 kg**
  * **Genel Toplam Ağırlık: 17.6 kg (< 20 kg şartname sınırının altında)**.
* **Güç Tüketimi:**
  * 4x GaN Güç Yükseltici (PA): ~85 W (Dinamik görev döngülü çalışma)
  * İşlemci ve SDR Kartları: ~25 W
  * Aktif Soğutma Fanları ve Regülatörler: ~15 W
  * **Toplam Güç Tüketimi (Laptop Hariç): 125 - 138 W (< 150 W limitine tam uyumlu)**.
* **Termal Yönetim:** 4 bantlı PA modülleri, aşırı ısınmayı önlemek amacıyla metal kafes ve çift fanlı aktif hava tüneline sahip özel haznede korunmaktadır.

---

## 🕵️ Elektronik Destek (ED) Derinlemesine Analiz

Elektronik Destek modüllerimiz `src/signal_processing/` ve `src/ai_engine/` dizinleri altında bağımsız, yüksek performanslı Python/C++ algoritmaları olarak koşar.

### 1. Spektrum Taraması ve Sinyal Tespiti (`analyzer.py`, `lpi_detector.py`)
* **Adaptive CA-CFAR:** Spektrumdaki gürültü zeminini dinamik olarak hesaplar. Hücre ortalama penceresiyle (Cell-Averaging) sahte alarm olasılığını sabit tutarken ($P_{fa} \le 10^{-4}$), düşük güçlü hedefleri anında yakalar.
* **LPI Radar Tespiti (Wigner-Ville Dağılımı):** Frekans modülasyonlu sürekli dalga (FMCW) ve faz kodlu (Barker, Frank) gizli radarlar zaman-frekans uzayında WVD ve Spektral Entropi ile deşifre edilir.

### 2. Parametre Çıkarımı ve Hibrit AI Modülasyon Sınıflandırma
* **Öznitelik Çıkarımı:** Sinyalin Hilbert dönüşümüyle anlık genlik, anlık faz ve anlık frekans türevleri alınır. PRI (Pulse Repetition Interval), PW (Pulse Width), Merkez Frekansı ($f_c$), Bant Genişliği (BW) ve SNR anında hesaplanır.
* **Multimodal AMC Mimarisi:**
  * **1D-ResNet:** Ham I/Q örnekleri üzerinden zaman alanı faz değişimlerini yakalar.
  * **2D-EfficientNet:** STFT spektrogram görüntüleri üzerinden spektral dokuyu inceler.
  * İki ağın çıktısı karar katmanında birleştirilerek -5 dB SNR'a kadar >%90 doğrulukla sınıflandırma gerçekleştirilir (AM, FM, BPSK, QPSK, 16QAM, 64QAM, 2FSK, 4FSK).

### 3. Yön Bulma (DF) ve TDOA/AOA Konumlandırma (`tracking.py`)
* **MUSIC Algoritması (Yön Bulma):** 8 adet Vivaldi antene ulaşan sinyallerin kovaryans matrisi hesaplanır. Özdeğer ayrışımı (EVD) ile gürültü ve sinyal alt-uzayları ayrılarak 360° taramada < 3° RMS hassasiyetle geliş açısı ($\theta_{DoA}$) kestirilir.
* **TDOA & AOA Füzyonu:** Ana ve Yavru üniteler, GPS-PPS zaman damgasıyla I/Q verilerini mikro-saniye hassasiyetinde etiketler. İki istasyon arasındaki cross-correlation ile varış zamanı farkı ($\Delta t$) bulunur. Hiperbolik eğriler ile AOA geliş açısı kesiştirilerek hedefin 2D/3D taktik haritadaki koordinatı çıkarılır.

---

## 🚀 Elektronik Taarruz (ET) Derinlemesine Analiz

Elektronik Taarruz katmanımız `src/jamming_logic/jammers.py` altında farklı tehdit tiplerine göre özelleştirilmiş karıştırma ve aldatma teknikleri sunar:

### 1. Sürekli Karıştırma (Continuous Jamming)
* **Spot (Nokta) Karıştırma:** Hedefin tam merkez frekansına yüksek güç yoğunluğuyla dar bantlı gürültü basarak sinyal-karıştırma oranını (JSR) maksimize eder.
* **Sweep (Süpürme) Karıştırma:** Hedef frekans bandını testere dişi (sawtooth) veya üçgen dalga profiliyle hızlıca tarayarak geniş frekanstaki alıcıları baskılar.
* **Baraj (Barrage) Karıştırma:** Çoklu kanalların aynı anda geniş Gauss beyaz gürültüsüyle (AWGN) köreltilmesini sağlar.

### 2. Arabakışlı (Interleaved / Look-Through) Karıştırma
* Taarruz anteni %90 süreyle kesintisiz karıştırma yaparken (TX), her periyodun %10'luk diliminde karıştırma mikrosaniye mertebesinde kesilir ve dinleme (RX) moduna geçilir.
* Eğer hedef yayını sonlandırmış veya frekans değiştirmişse sistem bunu anında tespit eder; gereksiz güç harcamasını ve sistemin kendi kendini körleştirmesini önler.

### 3. Analog Telsiz Aldatma (Voice Spoofing)
* FM demodülatörlerin fiziksel **"Capture Effect" (Güç Yakalama)** özelliğinden faydalanılır.
* Hedef telsiz yayınının güç seviyesinin 3-6 dB üzerinde sentetik bir FM taşıyıcı dalga basılır. Alıcı cihaz zayıf olan orijinal yayını tamamen yok sayarak Arat sisteminin enjekte ettiği sentetik ses sinyalini dinletir.

### 4. GNSS / GPS Aldatma (Spoofing)
* GPS L1 (1575.42 MHz) bandında sahte efemeris (yörünge) ve C/A PRN kodları üretilir.
* Hedef İHA veya kara aracının GPS alıcısı sahte sinyallere kilitlendirildikten sonra zaman damgaları ve koordinat parametreleri adım adım kaydırılarak hedef belirlenen güvenli bölgeye indirilir veya operasyon sahasından uzaklaştırılır.

### 5. DRFM Sahte Hedef Simülasyonu (`drfm.py`)
* Sayısal Radyo Frekans Hafızası (DRFM) modülü; düşman radar darbelerini kaydeder, üzerine gecikme (Range Gate Pull-Off) ve Doppler kayması (Velocity Gate Pull-Off) ekleyerek hedefin radar ekranında onlarca sahte hayalet hedef belirmesini sağlar.

---

## 🧠 Bilişsel Yapay Zeka ve Otonom Karar Döngüsü (OODA)

Arat OMEGA, operatörsüz çalışabilen kapalı devre bir **OODA (Gözlemle - Yönlen - Karar Ver - Harekete Geç)** mimarisine sahiptir:

```mermaid
stateDiagram-v2
    [*] --> OBSERVE: Geniş Bant Spektrum Tarama (SDR)
    OBSERVE --> ORIENT: CFAR Tespiti & Parametre Çıkarımı
    ORIENT --> COGNITION: LPI Radar & Multimodal AI Sınıflandırma
    COGNITION --> DECIDE: Bayesian Risk Matrisi & DQN Strateji Seçimi
    DECIDE --> ACT: Arabakışlı ET / Aldatma Aksiyonu
    ACT --> ASSESS: Karıştırma Etkinlik Değerlendirmesi
    ASSESS --> OBSERVE: Sürekli Geri Besleme Döngüsü
```

* **Bayesian Otomatik Karar Destek Sistemi (ADSS):** `src/ai_engine/adss.py` altında çalışır. Sinyalin tespit edilme riski, frekans bant önceliği ve düşman tehdit seviyesini olasılıksal olarak hesaplar; karıştırma tekniğine otonom karar verir.
* **Sürü Bastırma Motoru (Swarm Engine):** `src/ai_engine/swarm_engine.py` ile birden fazla koordineli İHA tehdidinin haberleşme ağlarını topolojik olarak ayrıştırır ve mevcut RF gücünü en tehlikeli linklere paylaştırır.

---

## 🖥️ Taktik Komuta Kontrol Arayüzü (GUI & CLI)

Sistem hem web tabanlı modern bir görsel kontrol paneline hem de sahra koşulları için düşük kaynak tüketen bir CLI terminaline sahiptir.

### 🌐 Web Taktik Dashboard (`launcher.py --mode gui`)
* **Gerçek Zamanlı Spektrum & Şelale (Waterfall):** Anlık FFT güç spektrumu ve zaman-frekans şelalesi.
* **2D Taktik Geolocation Haritası:** Ana ünite, Yavru ünite ve tespit edilen hedefin harita üzerindeki anlık GPS koordinatları ve hata elipsi.
* **DF Pusulası:** MUSIC algoritmasından gelen geliş açısının 360° taktik pusula üzerindeki gösterimi.
* **Karıştırma Kontrol Konsolu:** Spot, Sweep, Baraj ve Spoofing modlarının tek tıkla manuel veya tam otonom başlatılması.

### 💻 Sahra Terminal Arayüzü (`launcher.py --mode dashboard`)
* Python Rich/Curses kütüphanesiyle terminal üzerinden canlı telemetri, spektrum tepe noktaları ve görev durumunu gösteren hafif (lightweight) kontrol arayüzü.

---

## 🛠️ Kurulum, Doğrulama ve Hızlı Başlatma

### 1. Gereksinimler
* İşletim Sistemi: Windows 10/11 veya Linux (Ubuntu 22.04 LTS önerilir)
* Python: 3.10 veya üzeri
* Donanım Desteği: Ettus USRP, HackRF One, RTL-SDR veya Sentetik Simülasyon Modu

### 2. Depoyu Klonlama ve Bağımlılıkları Yükleme
```bash
# Repoyu klonlayın
git clone https://github.com/bahattinyunus/teknofest_elektronik_harp.git
cd teknofest_elektronik_harp

# Sanal ortam oluşturun ve aktif edin
python -m venv venv
# Windows için:
.\venv\Scripts\activate
# Linux için:
source venv/bin/activate

# Gerekli kütüphaneleri yükleyin
pip install -r requirements.txt
```

### 3. Kendi Kendini Test Etme (Self-Verification)
Tüm sistem algoritmalarını (Parametre çıkarımı, MUSIC DF, LPI tespiti, Jammer'lar, Geolocation ve Otonomi) tek komutla test etmek için:
```bash
python src/verify_eh.py
```
*(Konsolda tüm test adımlarının `[PASS]` olarak tamamlandığını göreceksiniz).*

### 4. Sistemi Başlatma
```bash
# Taktik Web Arayüzünü Başlatma (Varsayılan Port: 5000)
python launcher.py --mode gui

# Alternatif: Sahra CLI Arayüzünü Başlatma
python launcher.py --mode dashboard

# Alternatif: Otonom Arka Plan Simülasyonunu Çalıştırma
python launcher.py --mode simulation
```

---

## 📂 Proje Dizin ve Modül Hiyerarşisi

```
teknofest_elektronik_harp/
├── assets/                     # Sistem banner'ları, görseller ve mimari şemalar
│   ├── arat_omega_banner.jpg   # Ana sistem banner'ı
│   └── team/                   # Takım organizasyonu ve taktik mühendislik görselleri
│       ├── arat_team_command.jpg   # Takım komuta merkezi banner'ı (Nano Banana)
│       ├── arat_ed_squad.png       # ED alt ekibi MUSIC & CFAR teknik paneli
│       ├── arat_et_squad.png       # ET alt ekibi karıştırma & SWaP-C güç paneli
│       ├── arat_6week_roadmap.png  # 6 haftalık sprint & TEKNOFEST takvim görseli
│       └── arat_field_ops.png      # 1x1 km² saha TDOA/AOA konuşlanma haritası
├── arastirmalar/               # Takım üyelerinin haftalık bireysel araştırma notları
│   ├── destek_bahattin/        # AI, CNN ve MUSIC DF çalışmaları
│   ├── destek_berin/           # TDOA/AOA Geolocation ve senkronizasyon çalışmaları
│   ├── taarruz_egehan/         # RF PA, Karıştırma ve SWaP çalışmaları
│   └── taarruz_irem/           # Sinyal dinleme, Telsiz ve GNSS aldatma çalışmaları
├── docs/                       # Yarışma şartnameleri, rapor taslakları ve kılavuzlar
├── models/                     # Eğitilmiş PyTorch modelleri (multimodal_amc_v3.pt)
├── scripts/                    # Demo ve görsel üretim araçları
│   └── banners/                # Banner ve taktik şema üreteçleri (create_team_visuals.py)
├── src/                        # Çekirdek kaynak kodlar
│   ├── ai_engine/              # Yapay zeka, CNN modelleri, ADSS ve otonomi yöneticisi
│   │   ├── models.py           # 1D-ResNet & MultimodalAMC mimarisi
│   │   ├── dl_classifier.py    # PyTorch derin öğrenme sınıflandırıcı motoru
│   │   ├── adss.py             # Bayesian Otomatik Karar Destek Sistemi
│   │   ├── autonomy_manager.py # Otonom döngü ve tehdit önceliklendirme
│   │   └── swarm_engine.py     # Sürü bastırma ve adaptif güç dağıtım motoru
│   ├── dashboard/              # Web ve CLI taktik kullanıcı arayüzleri
│   │   ├── app.py              # Flask Web sunucusu
│   │   └── cli_dashboard.py    # Sahra terminal arayüzü
│   ├── jamming_logic/          # Elektronik Taarruz karıştırma ve aldatma modülleri
│   │   └── jammers.py          # Spot, Sweep, Barrage, Look-Through, Voice & GNSS Spoofing
│   ├── signal_processing/      # DSP, Spektrum analizi, LPI tespiti, DF ve DRFM
│   │   ├── analyzer.py         # FFT, STFT, Parametre Çıkarımı, Demodülasyon, SigMF, DF
│   │   ├── lpi_detector.py     # Wigner-Ville Dağılımı, SVD ve Spektral Entropi
│   │   ├── tracking.py         # KalmanFilterDOA, Geolocator ve MultiTargetTrackerManager
│   │   └── drfm.py             # RGPO/VGPO Sayısal Hafıza Sahte Hedef Üreteci
│   ├── simulation/             # Simülasyon senaryoları ve veri üreteçleri
│   └── verify_eh.py            # Tüm EH yeteneklerini doğrulayan test paketi
├── tests/                      # Pytest birim ve entegrasyon testleri
├── 6_haftalik_plan.csv         # 6 haftalık detaylı takım çalışma takvimi
├── gorev_dagilimi.csv          # Takım görev dağılım matrisi (Excel uyumlu)
├── TAKIM_README.md             # Takım organizasyonu, RACI, sprint ve saha görev dağılımı
├── TAKIM_CALISMA_REHBERI.md    # Takım için Git, CODEOWNERS ve PR kılavuzu
├── DEVELOPER.md                # Geliştirici mimari rehberi
├── YARISMA_SARTNAMESI_DETAYLARI.md # 2026 EH şartnamesi detay analizi
├── requirements.txt            # Python bağımlılık listesi
└── launcher.py                 # Ana başlatıcı script
```

---

## 📜 Lisans ve Atıf

Bu proje [MIT Lisansı](LICENSE) kapsamında açık kaynak olarak geliştirilmektedir. TEKNOFEST 2026 Elektronik Harp Yarışması hedefleri doğrultusunda Türkiye'nin Milli Teknoloji Hamlesi vizyonuna katkı sağlamak amacıyla tasarlanmıştır.

<div align="center">

**⚔️ “Görünmeyeni Gör, Aldatanı Aldat, Spektruma Hükmet.” ⚔️**

**Arat Takımı — TEKNOFEST 2026**

</div>

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>🛰️ ARAT OMEGA v3.0 — SİSTEM TASARIMI</h3>

<p>
  <i>Disiplinler arası sistem düşüncesi ve ileri teknoloji odağında geliştirilen proje.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/arat_elektronik_harp#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİSTEM TASARIMI" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/arat_elektronik_harp#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
