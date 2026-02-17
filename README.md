# 🌿 EcoThread Calculator

![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)

**EcoThread Calculator**, bir giyim ürünü üretilirken harcanan su ve karbon ayak izini hesaplayan Python tabanlı bir masaüstü uygulamasıdır. "Yeniden kullanım" (re-use) avantajını somutlaştırarak, yeni bir ürün almak yerine mevcut olanı kullanarak ne kadar tasarruf sağladığınızı bilimsel verilerle gösterir.

---

## 📊 Metodoloji ve Veri Kaynakları

Uygulamanın hesaplama mantığı, tekstil endüstrisinde kabul görmüş yaşam döngüsü analizi (LCA) prensiplerine dayanmaktadır.

### 📚 Veri Kaynakları
Hesaplamalarda kullanılan materyal bazlı emisyon faktörleri ve su tüketim verileri aşağıdaki kuruluşların raporlarından derlenmiştir:
* [Textile Exchange](https://textileexchange.org) – Elyaf ve materyal standartları veri tabanı.
* [Leather Working Group (LWG)](https://www.leatherworkinggroup.com) – Sürdürülebilir deri üretimi çevresel etki verileri.

### 🧮 Hesaplama Algoritması
Uygulama, **Aktivite Verisi (Activity Data)** ve **Emisyon Faktörü (Emission Factor)** çarpımına dayanan standart formülasyonu kullanır:

1. **Karbon Ayak İzi (Carbon Footprint):**
   $$CF = AD \times EF_{carbon}$$
   *(AD: Ürün ağırlığı $\times$ materyal oranı, $EF_{carbon}$: kg $CO_2e/kg$ cinsinden faktördür.)*

2. **Su Ayak İzi (Water Footprint):**
   $$WF = AD \times EF_{water}$$
   *(AD: Ürün ağırlığı $\times$ materyal oranı, $EF_{water}$: Litre/kg cinsinden faktördür.)*

---

## ✨ Özellikler

- **Kullanıcı Dostu Akış:** Başlangıç → Kategori Seçimi → Materyal Kompozisyonu → Sonuç.
- **Akıllı Tahmin:** Kategori bazlı (T-Shirt, Elbise vb.) ortalama ağırlıkların otomatik ön-doldurulması.
- **Dinamik Slider Sistemi:** Materyal oranları ayarlanırken toplam %100 sınırını otomatik koruyan yapı.
- **Detaylı Analiz:** Her materyal için ayrı ayrı hesaplanan su (litre) ve karbon (kg) çıktıları.

---

Hızlı Başlangıç

1. Ortamınızı hazırlayın (tercihen sanal ortam):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

2. Uygulamayı çalıştırın:

```bash
python3 main.py
```

Kullanım Akışı
- Uygulamayı açın ve `Etkimi Gör` butonuna basın.
- Bir kategori seçin (T-Shirt, Elbise, Ayakkabı vb.). Kategori seçimi ağırlık alanını ön-doldurur.
- "Materyal sayısı" girin ve `Materyalleri Oluştur` tuşuna basın.
- Her materyal için ilgili malzemeyi seçin ve yüzde slider'ı ile kompozisyonu ayarlayın. Toplam yüzde otomatik sınırlandırılır (≤100).
- `Hesapla` ile su (litre) ve karbon (kg) sonuçlarını görün.

Dosya Yapısı
- `main.py` — Uygulama ve UI akışı
- `UrunMateryali.py` — Materyal seçimi ve slider arayüzü
- `hesaplama.py` — Basit su/karbon EF tabloları ve hesaplama fonksiyonları
- `icon.jpg` — Uygulama logosu (isteğe bağlı)
- `requirements.txt` — Gerekli paketler (Pillow)

Geliştirme
- Yeni kategori eklemek için `PRODUCT_CATEGORIES` sözlüğüne bir anahtar ekleyin ve ortalama ağırlığı atayın.
- Materyal EF değerlerini `hesaplama.py` içinde güncelleyebilirsiniz.

İleri İyileştirme Fikirleri
- Sonuçları CSV/JSON olarak kaydetme.
- Materyal seçimi sırasında görsel ikonlar gösterme.
- Sonuçlar için grafiksel gösterim ekleme (matplotlib).

Katkıda Bulunma
- Fork -> branch -> pull request akışı ile katkı beklenir. Basit hatalar veya öneriler için issue açın.

Lisans
- Bu proje MIT lisansı ile lisanslanmıştır.

İletişim
- Proje ile ilgili sorular için repo issues bölümünü kullanın.

