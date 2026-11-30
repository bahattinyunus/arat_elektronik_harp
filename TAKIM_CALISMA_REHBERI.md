# 🤝 Arat Takımı Çalışma, CODEOWNERS ve GitHub İş Akışı Rehberi

Hoş geldiniz takım! Bu rehber, **TEKNOFEST 2026 Elektronik Harp** yarışması hazırlık sürecinde GitHub üzerinde birlikte uyumlu, çakışmasız ve yüksek kalite standartlarıyla çalışabilmemiz için hazırlanmıştır.

---

## 👥 Takım Yapımız ve Rol Dağılımı

| Ekip | Üye | Temel Odak Alanı | Kişisel Klasör |
| :--- | :--- | :--- | :--- |
| **Elektronik Destek (ED)** | **Bahattin** *(Üye)* | AI Modülasyon Sınıflandırma (CNN), MUSIC DF & Bilişsel Karar (ADSS) | [destek_bahattin/](arastirmalar/destek_bahattin/README.md) |
| **Elektronik Destek (ED)** | **Berin** *(Üye)* | TDOA / AOA Çoklu İstasyon Konum Belirleme, GPS/PPS & GNSS Spoofing | [destek_berin/](arastirmalar/destek_berin/README.md) |
| **Elektronik Taarruz (ET)** | **Egehan** *(Üye)* | Geniş Bant Spektrum Tarama, Sürekli/Arabakışlı Karıştırma & RF PA/SWaP | [taarruz_egehan/](arastirmalar/taarruz_egehan/README.md) |
| **Elektronik Taarruz (ET)** | **İrem** *(Üye)* | Telsiz Demodülasyonu (NBFM/WAV), Analog Telsiz Aldatma & DRFM Desteği | [taarruz_irem/](arastirmalar/taarruz_irem/README.md) |

---

## 🗂️ Kod ve Modül Sahipliği (CODEOWNERS)

Her klasörün bir **Birincil Sahibi (Primary Owner)** ve bir **İnceleyicisi (Reviewer)** vardır. İlgili yola yapılan Pull Request (PR) istekleri bu eşleşmeye göre onaylanır:

| Depo Yolu | Birincil Sahip | İnceleyici (Reviewer) | Kapsam |
| :--- | :--- | :--- | :--- |
| `src/ai_engine/*` | **Bahattin** | **Berin** | `MultimodalAMC`, `SignalClassifier`, `AutonomyManager`, `BayesianDecisionSupport`, `SwarmCorrelationEngine` |
| `src/signal_processing/*` | **Berin** *(tracking)* / **Bahattin** *(DF/LPI)* | **Bahattin** / **İrem** *(demod)* | `tracking.py` (`Geolocator`, `KalmanFilterDOA`, `MultiTargetTrackerManager`), `analyzer.py`, `lpi_detector.py`, `drfm.py` |
| `src/jamming_logic/*` | **Egehan** | **İrem** | `NoiseJammer`, `BarrageJammer`, `AdaptiveNoiseJammer`, `FrequencyHoppingJammer`, `JammerCoordinator`, `AnalogVoiceJammer`, `GNSSJammer` |
| `src/simulation/*` | **İrem** | **Egehan** | `ScenarioManager`, `MissionEngine`, sentetik sinyal ve senaryo üreticileri |
| `src/dashboard/*` | **Bahattin** | **Berin** | `app.py` (Flask Web GUI) ve `cli_dashboard.py` (Sahra CLI arayüzü) |
| `tests/*` | **Bahattin** | **Berin** | `test_almasta.py`, `test_suite.py`, `test_comprehensive.py` |
| `docs/*` | **Bahattin** | **İrem** | Şartname özetleri, plan CSV'leri ve takım dokümanları |
| `arastirmalar/*` | **İlgili Üye** | Eş Ekip Üyesi (Peer Review) | `destek_bahattin/`, `destek_berin/`, `taarruz_egehan/`, `taarruz_irem/` (`HaftaN_...md`) |

---

## 🛡️ Çapraz Yedekleme (Bus-Factor) Kuralları
* **ED Grup İçi (Bahattin ↔ Berin):** Bahattin ile Berin `SBC` ortamı, `models/multimodal_amc_v3.pt` ağırlıkları ve `TDOA/AOA` + `MUSIC DF` çıktılarında birbirini yedekler. Yavru istasyon PPS/link kesilirse sistem otomatik olarak Ana İstasyon tekil MUSIC AOA moduna geçer.
* **ET Grup İçi (Egehan ↔ İrem):** Egehan ile İrem `src/jamming_logic/jammers.py` ve `src/signal_processing/analyzer.py` modüllerinde birbirini yedekler. Egehan 150 W güç bütçesi/PA arızasında Look-Through/duty cycle devrine; İrem ise ses aldatma/GNSS profil devrine destek verir.
* **Çapraz Grup Desteği:** Egehan (Spektrum Tarama `ED-01`) ile Bahattin (AI/Otonomi); Berin (`ET-04` GNSS Spoofing) ile İrem (`gps-sdr-sim` & Aldatma Entegrasyonu) karşılıklı yedeklilik sağlar.

---

## 📅 6 Haftalık Çalışma Takvimi
Detaylı 6 haftalık plana ve haftalık hedeflere aşağıdaki dosyalardan ulaşabilirsiniz:
* 📄 [6 Haftalık Detaylı Plan (CSV)](6_haftalik_plan.csv)
* 📋 [Görev Dağılım Tablosu (CSV)](gorev_dagilimi.csv)

---

## 🛠️ GitHub Kullanım Rehberi (Adım Adım)

Hiç Git bilmeseniz bile aşağıdaki adımları takip ederek çalışmalarınızı repoya ekleyebilirsiniz:

### 1. Repoyu Bilgisayara İndirme (Sadece İlk Seferde)
```bash
git clone https://github.com/bahattinyunus/teknofest_elektronik_harp.git
cd teknofest_elektronik_harp
```

### 2. Çalışmaya Başlamadan Önce Güncellemeleri Çekme
```bash
git pull origin main
```

### 3. Kendi Branşınızı (Dalınızı) Açma
Doğrudan `main` dalına kod göndermek yerine her görev için kendi branşınızı açın:
```bash
# Örnek: Berin için TDOA araştırması dalı
git checkout -b feature/destek-berin-tdoa

# Örnek: Egehan için karıştırma araştırması dalı
git checkout -b feature/taarruz-egehan-rf

# Örnek: İrem için telsiz aldatma araştırması dalı
git checkout -b feature/taarruz-irem-spoofing
```

### 4. Yaptığınız Notları veya Kodları Kaydetme ve Gönderme
Çalışmanızı ilgili `arastirmalar/<ekip_adiniz>/` klasörüne ekledikten sonra:
```bash
git add .
git commit -m "feat(berin): 1. hafta TDOA ve AOA temel kavramlar notu eklendi"
git push origin feature/destek-berin-tdoa
```

### 5. Pull Request (PR) Açma ve Zorunlu Kalite Kontrol Kapısı
GitHub sayfasında **"Compare & pull request"** butonuna tıklayarak `main` dalına istek gönderin. Merge edilmeden önce aşağıdaki kontrol listesinin tamamlanması zorunludur:

- [ ] Çalışma doğrudan `main` üzerinde değil, `feature/<ekip>-<uye>-<konu>` dalında yapıldı.
- [ ] Notlar kendi `arastirmalar/` klasörüne ve `HaftaX_Konu_Adi.md` isimlendirmesine uygun eklendi.
- [ ] **Zorunlu Self-Test Kapısı:** `python src/verify_eh.py` çalıştırıldı ve tüm aşamalar `[PASS]` verdi.
- [ ] **Otomatik Testler:** `pytest tests/ -v` ve `python -m unittest tests/test_suite.py` hatasız geçti.
- [ ] İlgili modül **Reviewer**'ı (Peer Review) PR'ı inceleyip onayladı.

---

## 🗓️ Haftalık Senkronizasyon Ritüelleri

1. **Çarşamba (15 Dakika) — Blokaj & İlerleme Kontrolü (Standup):**
   * Her üye (~3 dk): *"Bu hafta ne bitirdim? Pazara kadar ne bitireceğim? Git/kod/konu bazında takıldığım bir blokaj var mı?"* sorularını yanıtlar; blokajlar aynı gün çözülür.
2. **Pazar (30 Dakika) — Demo, Bilgi Paylaşımı & PR Birleştirme:**
   * **0–20 dk:** Her üye 5 dakikada kendi `arastirmalar/` notunu veya çalışan Python/GNU Radio çıktısını ekibe sunar.
   * **20–30 dk:** Açık PR'ların `python src/verify_eh.py` ve `pytest` çıktıları doğrulanır, `main` dalına merge edilir ve gelecek haftanın hedefleri netleştirilir.

---

## 💡 Altın Kurallar

1. **Kendi Klasörünüzü Kullanın:** Notlarınızı ve araştırmalarınızı `arastirmalar/` altındaki kendi adınıza ait klasöre kaydedin; böylece merge çakışması yaşanmaz.
2. **Test Kapısını Atlamayın:** Kod değişikliği içeren her PR öncesi `python src/verify_eh.py` çalıştırmayı unutmayın.
3. **Takıldığınızda Çekinmeyin:** Kod çalıştırmada, Git komutlarında veya RF/DSP kavramlarında takıldığınız an WhatsApp / Discord grubundan takım arkadaşlarınıza yazın!
