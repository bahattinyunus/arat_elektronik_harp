# 🗺️ Berin — Üye Dosyası & Araştırma Merkezi

* **Ekip:** Elektronik Destek (DESTEK / ED)
* **Unvan:** Konumlandırma, TDOA/AOA Geolocation & GNSS Spoofing Uzmanı
* **Yedek Sorumluluk:** İrem (`ET-04` GNSS Spoofing) ve Bahattin (MUSIC DF / Kaptanlık koordinasyonu)

---

## 1. Rol Özeti
Berin, coğrafi olarak ayrık Ana ve Yavru istasyonlar arasında **TDOA/AOA** tabanlı çoklu istasyon konum belirleme, **GPS/PPS** zaman senkronizasyonu, istasyonlar arası düşük gecikmeli veri bağı ve **SWaP** limit analizlerinden sorumludur. Elektronik Taarruz (ET) tarafında ise **GNSS/GPS Aldatma (L1/L2 Spoofing & Efemeris)** görevini yürütür ve KTR'de **Bölüm 2 (Organizasyon, Zaman Çizelgesi & Bütçe)** ile konum simülasyon analizlerini teslim eder.

## 2. Sorumlu Olduğu `src/` Dosyaları ve Sınıfları
- `src/signal_processing/tracking.py`:
  - `KalmanFilterDOA`: DOA ölçümlerini yumuşatan ve açısal hız kestiren doğrusal Kalman filtresi.
  - `Geolocator`: 2+ sensör ve yön açısından WLS 2D (Lat/Lon) triangülasyon yapan sınıf.
  - `MultiTargetTrackerManager`: `max_tracks=10` kapasiteli çoklu hedef izleme yöneticisi.
- `src/jamming_logic/jammers.py`:
  - `GNSSJammer`: 4 sahte uydu takımyıldızı faz kaydırması ile GPS L1 (`gps_l1_freq=150e3`) spoofing üreteci.
- Entegrasyon noktaları: `src/dashboard/app.py` (Taktik harita API'si), `src/verify_eh.py`.

## 3. TEKNOFEST Şartname Görevleri & Hedef KPI'lar
- **Şartname Görevleri:** `ED-04` (2D/3D Konum Belirleme — Tercihli), `ET-04` (GNSS/GPS Aldatma — Zorunlu L1 + Ek puan L2) ve **KTR Bölüm 2**.
- **Sayısal KPI'lar:**
  - Saha & Kapsam: **1×1 km²** açık alan, **70 MHz – 6000 MHz** çalışma bandı, **< 3° RMS** AOA destekli TDOA+AOA füzyonu
  - Yazılım Hassasiyeti: `Geolocator.triangulate()` **6 ondalık basamak** Lat/Lon; **10 eşzamanlı hedef izi** (`max_tracks=10`)
  - Senkronizasyon: TCXO/GPSDO destekli **GPS/PPS** mikro-saniye zaman damgalama ve WiFi/Ethernet veri bağı
  - GNSS Spoofing: **4 sahte uydulu** GPS L1 (`1575.42 MHz`) & L2 aldatma (`power_dbm=20.0`)
  - SWaP Uyumluluğu: Ana Ünite **< 10 kg**, Yavru Ünite **< 10 kg**, Toplam **< 20 kg**, Yükseklik **≤ 220 cm**, Güç **< 150 W**

## 4. 6 Haftalık İnteraktif Kontrol Listesi (`6_haftalik_plan.csv`)
- [ ] **1. Hafta:** Yön Bulma (DF) ve TDOA / AOA mantığı nedir? İki farkını ve formül mantığını anlatan 1 sayfalık özet hazırla *(Hedef: İki istasyonla hedef yeri kestirme mantığını kavramak)*.
- [ ] **2. Hafta:** TDOA simülasyon araçları & GPS/PPS senkronizasyonu üzerine çalış; Python ile 2 alıcı ve 1 verici için basit TDOA zaman gecikmesi simülasyonu yaz *(Hedef: Zaman farkından mesafe hiperbolü çizimini görmek)*.
- [ ] **3. Hafta:** Ana ve Yavru ünite iletişim ağı & SWaP limitleri analizini yap; veri bağı protokolü ve batarya güç bütçesi tablosu çıkar *(Hedef: Saha haberleşme ve ağırlık/güç sınırlarını modellemek)*.
- [ ] **4. Hafta:** Python ile TDOA/AOA 2D harita konum kestirimi kodu yaz *(Hedef: Verilen varış zamanı farklarıyla x, y koordinatını haritada bulmak)*.
- [ ] **5. Hafta:** Çoklu istasyon veri füzyonu ve 2 istasyon verisiyle hedefi haritada gösteren Taktik Harita GUI demosu geliştir *(Hedef: ED konum kestirimi arayüzünü hazırlamak)*.
- [ ] **6. Hafta:** KTR Bölüm 2 (Organizasyon, Zaman Çizelgesi & Bütçe) ve TDOA simülasyon grafiklerini rapora ekle *(Hedef: İdari ve konum analiz kısımlarını teslim etmek)*.
