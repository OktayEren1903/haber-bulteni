# Güncel Bakış — Haber Bülteni

## Amaç

Bu proje, BPR201 – İnternet Tabanlı Programlama final projesi kapsamında geliştirilen, SQLite veritabanlı ve Flask destekli dinamik bir haber bülteni web sitesidir.

- **Hedef kitle:** Kısa, anlaşılır özetlerle gündemi takip etmek ve kendi haber notlarını paylaşmak isteyen tüm okuyucular.

## Özellikler

- **Ana Sayfa (`/`):** Site adı, hedef kitle, toplam kayıtlı haber sayısı ve veritabanından rastgele seçilen öne çıkan haber.
- **İçerikler (`/icerikler`):** API üzerinden yüklenen haber kartları, başlığa göre anlık arama (Türkçe büyük/küçük harf duyarsız), sonuç sayacı, boş sonuç mesajı, **Temizle** ve **Rastgele Haber** düğmeleri.
- **Ekle (`/ekle`):** Yeni haber ekleme formu (başlık, açıklama, kategori/kaynak). Boş başlık ve boş açıklama reddedilir.
- **Hakkında (`/hakkinda`):** Konuyu seçme gerekçesi ve sitenin ziyaretçiye katkısı.

## Veritabanı

Veritabanı dosyası (`data/site.db`) repoda tutulmaz; `seed.py` ile sıfırdan üretilir ve 8 örnek Türkçe haber içerir (`app.py` çalıştırıldığında da tablo boşsa otomatik olarak oluşturulur).

```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## API Uçları

| Yöntem | Yol | Açıklama | Durum Kodları |
|---|---|---|---|
| `GET` | `/api/icerikler` | Tüm haber kayıtlarını JSON dizisi olarak döndürür | `200` |
| `POST` | `/api/icerikler` | Yeni haber kaydı oluşturur (boş başlık/açıklama reddedilir) | `201`, `400` |

## Kurulum ve Çalıştırma

Python 3.11 veya üzeri gereklidir.

```powershell
python -m pip install -r requirements.txt
python seed.py
python app.py
```

Sunucu çalıştığında tarayıcıda `127.0.0.1:5000` adresini açın.

## Dosya Yapısı

```text
haber-bulteni/
├── app.py
├── schema.sql
├── seed.py
├── requirements.txt
├── data/
│   └── site.db         (seed.py ile üretilir)
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── icerikler.html
│   ├── ekle.html
│   └── hakkinda.html
├── static/
│   ├── style.css
│   └── script.js
├── screenshots/
├── README.md
├── AI_NOTLARI.md
└── TEST_NOTLARI.md
```

## Ekran Görüntüleri

**Ana Sayfa: site adı, hedef kitle, içerik sayısı ve rastgele haber.**

![Ana Sayfa: site adı, hedef kitle, içerik sayısı ve rastgele haber.](screenshots/01_ana_ekran.png)

**İçerikler: “bisiklet” araması tek sonuç veriyor.**

![İçerikler: “bisiklet” araması tek sonuç veriyor.](screenshots/02_arama.png)

**Eşleşme yokken sayaç 0 ve boş sonuç mesajı.**

![Eşleşme yokken sayaç 0 ve boş sonuç mesajı.](screenshots/03_bos_sonuc.png)

**Ekle formu ve başarılı kayıt mesajı.**

![Ekle formu ve başarılı kayıt mesajı.](screenshots/04_ekle.png)

**Kaydedilen yeni kart, sayfa yenilendikten sonra listede.**

![Kaydedilen yeni kart, sayfa yenilendikten sonra listede.](screenshots/06_yeni_kart.png)

**390 px mobil görünüm.**

![390 px mobil görünüm.](screenshots/05_mobil_390.png)

## GitHub

https://github.com/OktayEren1903/haber-bulteni
