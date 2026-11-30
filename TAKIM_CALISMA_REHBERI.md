# 🤝 Arat Takımı Çalışma ve GitHub İş Akışı Rehberi

Hoş geldiniz takım! Bu rehber, **TEKNOFEST 2026 Elektronik Harp** yarışması hazırlık sürecinde GitHub üzerinde birlikte uyumlu, çakışmasız ve düzenli çalışabilmemiz için hazırlanmıştır.

---

## 👥 Takım Yapımız ve Rol Dağılımı

| Ekip | Üye | Temel Odak Alanı | Klasör |
| :--- | :--- | :--- | :--- |
| **Elektronik Destek (ED)** | **Bahattin** | AI Modülasyon Sınıflandırma & MUSIC Yön Bulma (DF) | `arastirmalar/destek_bahattin/` |
| **Elektronik Destek (ED)** | **Berin** | TDOA / AOA Çoklu İstasyon Konum Belirleme & Zaman Senkronizasyonu | `arastirmalar/destek_berin/` |
| **Elektronik Taarruz (ET)** | **Egehan** | Geniş Bant Spektrum Tarama & Sürekli/Arabakışlı Karıştırma (RF PA) | `arastirmalar/taarruz_egehan/` |
| **Elektronik Taarruz (ET)** | **İrem** | Telsiz Demodülasyonu, Analog Telsiz Aldatma & GNSS/GPS Spoofing | `arastirmalar/taarruz_irem/` |

---

## 📅 6 Haftalık Çalışma Takvimi
Detaylı 6 haftalık plana ve haftalık hedeflere aşağıdaki dosyalardan ulaşabilirsiniz:
* 📄 [6 Haftalık Detaylı Plan (CSV)](6_haftalik_plan.csv)
* 📄 [Görev Dağılım Tablosu (CSV)](gorev_dagilimi.csv)

---

## 🛠️ GitHub Kullanım Rehberi (Adım Adım)

Hiç Git bilmeseniz bile aşağıdaki 4 adımı takip ederek çalışmalarınızı repoya ekleyebilirsiniz:

### 1. Repoyu Bilgisayara İndirme (Sadece İlk Seferde)
Terminal veya Git Bash açarak repoyu klonlayın:
```bash
git clone https://github.com/bahattinyunus/teknofest_elektronik_harp.git
cd teknofest_elektronik_harp
```

### 2. Çalışmaya Başlamadan Önce Güncellemeleri Çekme
Her çalışmaya başlamadan önce arkadaşlarınızın yaptığı yenilikleri almak için:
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
# 1. Değişiklikleri ekleyin
git add .

# 2. Ne yaptığınızı belirten bir mesajla kaydedin
git commit -m "feat(berin): 1. hafta TDOA ve AOA temel kavramlar notu eklendi"

# 3. Kendi dalınızı GitHub'a gönderin
git push origin feature/destek-berin-tdoa
```

### 5. Pull Request (PR) Açma
GitHub sayfasına girdiğinizde sarı bir kutucukta **"Compare & pull request"** butonunu göreceksiniz. O butona tıklayıp yaptığınız çalışmayı `main` dalına birleştirmek için istek gönderin. Kaptan (Bahattin) inceleyip onaylayacaktır.

---

## 💡 Altın Kurallar

1. **Kendi Klasörünüzü Kullanın:** Notlarınızı ve araştırmalarınızı `arastirmalar/` altındaki kendi adınıza ait klasöre kaydedin. Bu sayede kimsenin dosyası birbiriyle çakışmaz!
2. **Haftalık Senkronizasyon:** Her hafta sonu belirlediğimiz gün 30 dakikalık çevrim içi toplantıda o haftanın notlarını birbirimize 5'er dakikada özetleyelim.
3. **Takıldığınızda Çekinmeyin:** Kod çalıştırmada, Git komutlarında veya kavramlarda takıldığınız an WhatsApp / Discord grubundan kaptana ve ekibe haber verin!
