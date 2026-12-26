# Yapay Zekâ Kullanım Kaydı (AI_NOTLARI.md)

## Prompt 1: Plan, dosya yapısı ve kabul ölçütleri

- **Tarih:** 26.12.2026
- **Araç:** Gemini
- **Amaç:** Proje planını, dosya yapısını ve kabul ölçütlerini belirlemek.
- **Prompt tam metni:**

```text
konu haber bülteni insanlar haber ekleyebilecek ve random haberler olsun sitenin içinde
(Eklenen şartname: İnternet Tabanlı_Final_Projesi_Sartname2.pdf - BPR201 Final Projesi)
```

- **Yanıt özeti:** Şartnamedeki tüm sayfa, veritabanı, API, arama, mobil ve erişilebilirlik gereksinimleri çıkarılarak `app.py`, `schema.sql`, `seed.py`, `templates/`, `static/`, `screenshots/`, `README.md`, `AI_NOTLARI.md`, `TEST_NOTLARI.md` yapısı oluşturuldu.
- **Karar:** Kabul edildi.
- **Gerekçe:** BPR201 final projesi önerilen dosya yapısını ve tüm teslim ölçütlerini eksiksiz karşılıyor.

## Prompt 2: Veritabanı şeması, seed.py ve Flask API

- **Tarih:** 26.12.2026
- **Araç:** Gemini
- **Amaç:** SQLite şeması (`icerik`), 8 örnek haber ekleyen `seed.py` ve `GET/POST /api/icerikler` uçlarını oluşturmak.
- **Prompt tam metni:**

```text
SQLite veritabanında icerik tablosunu (id, baslik, aciklama, bilgi, olusturma) schema.sql ile tanımla. seed.py ile tablo boşsa 8 özgün Türkçe haber ekle. Flask app.py içinde /, /icerikler, /ekle, /hakkinda sayfalarını ve GET /api/icerikler ile POST /api/icerikler JSON API uçlarını yaz; boş başlık veya açıklama gönderilirse 400 döndür.
```

- **Yanıt özeti:** `schema.sql`, `seed.py` ve `create_app()` yapısına sahip `app.py` oluşturuldu. Her istekten sonra veritabanı bağlantısı `teardown_appcontext` ile kapatıldı. `get_db()` fonksiyonu `current_app.config["DATABASE"]` kullanacak şekilde düzenlendi.
- **Karar:** Değiştirilerek kabul edildi.
- **Gerekçe:** `get_db()` içinde global `app` yerine `current_app` kullanılması test ve bakım açısından daha güvenli olduğu için güncellendi.

## Prompt 3: Sayfa şablonları ve rastgele haber özelliği

- **Tarih:** 26.12.2026
- **Araç:** Gemini
- **Amaç:** Ortak menülü HTML şablonlarını ve ana sayfada rastgele öne çıkan haber görünümünü hazırlamak.
- **Prompt tam metni:**

```text
base.html içinde ortak menü (Ana Sayfa, İçerikler, Ekle, Hakkında) oluştur. index.html'de site adı, hedef kitle, toplam haber sayısı ve rastgele bir haber kartı göster. icerikler.html'de label'lı arama kutusu, sonuç sayacı, Temizle ve Rastgele Haber düğmeleri, kart alanı ve boş sonuç mesajı olsun. ekle.html'de doğrulamalı haber ekleme formu, hakkinda.html'de konu gerekçesi bulunsun.
```

- **Yanıt özeti:** 5 Jinja2 şablonu (`base.html`, `index.html`, `icerikler.html`, `ekle.html`, `hakkinda.html`) oluşturuldu.
- **Karar:** Kabul edildi.
- **Gerekçe:** Ortak menü her sayfada birebir aynı; tüm form ve arama alanlarında görünür `<label>` mevcut.

## Prompt 4: Başlığa göre anlık arama filtresi ve form gönderimi

- **Tarih:** 26.12.2026
- **Araç:** Gemini
- **Amaç:** API'den tek seferde veri çekip tarayıcıda Türkçe karakter destekli başlık araması ve POST form gönderimi yazmak.
- **Prompt tam metni:**

```text
static/script.js dosyasında İçerikler sayfası açılırken GET /api/icerikler ile verileri bir kez çek. Arama yalnızca kart başlıklarını filtrelesin, büyük/küçük harf duyarsız (İ/ı/I dahil) olsun, baş ve sondaki boşlukları yok saysın, yazdıkça çalışsın, sonuç sayacını güncellesin ve boş sonuç mesajı göstersin. Temizle kutuyu boşaltsın, Rastgele Haber rastgele bir kartı öne çıkarsın. Ekle formunu POST /api/icerikler ile kaydet.
```

- **Yanıt özeti:** `turkceKucult`, `htmlGuvenli`, `kartlariCiz`, `filtrele`, `Temizle`, `Rastgele Haber` ve `submit` işlevleri yazıldı.
- **Karar:** Kabul edildi.
- **Gerekçe:** XSS riskini önlemek için kullanıcı girdileri `htmlGuvenli` üzerinden geçiriliyor; filtreleme yalnızca başlıkta ve tek API isteğinden sonra tarayıcıda yapılıyor.

## Prompt 5: Duyarlı CSS (390 px), erişilebilirlik ve doğrulama

- **Tarih:** 26.12.2026
- **Araç:** Gemini
- **Amaç:** Ortak `style.css` dosyasını masaüstü ve 390 px mobil görünüme uyumlu hale getirmek, odak halkalarını eklemek ve uçtan uca test etmek.
- **Prompt tam metni:**

```text
static/style.css dosyasını haber bülteni temasına uygun olarak tasarla. 390 px mobil genişlikte yatay taşma olmasın, klavye ile Tab gezintisinde belirgin focus-visible odak halkası görünsün. seed.py ve API uçlarını test edip doğrula.
```

- **Yanıt özeti:** Lacivert ve bordo vurgulu editöryel tema, esnek grid, 390 px mobil kuralları ve `:focus-visible` odak stilleri eklendi.
- **Karar:** Kabul edildi.
- **Gerekçe:** Hem masaüstü hem mobil ekranda taşma olmadan okunaklı ve klavyeyle erişilebilir bir arayüz elde edildi.

## Prompt 6: Şartname kontrolü, hata ayıklama ve eksikleri tamamlama

- **Tarih:** 26.12.2026
- **Araç:** Claude
- **Amaç:** Projeyi şartnameye göre kontrol etmek ve eksikleri tamamlamak.
- **Prompt tam metni:**

```text
kanka bunu şartnameye göre kontrol edip eksik varmı diye kontrol etsene eksik varsada tamamlarmısın
```

- **Yanıt özeti:** Mobilde arama alanının gereksiz uzaması ve 480 px altında üst/alt iç boşlukların silinmesi düzeltildi. T1–T9 çalıştırıldı; test notları, README, ekran görüntüleri ve rapor güncellendi.
- **Karar:** Kabul edildi.
- **Gerekçe:** Mobil düzendeki hatalar giderildi ve bekleyen test sonuçları kanıtlarıyla kaydedildi.

## Kod Açıklamaları

### 1. Event Listener (`static/script.js`)

```javascript
aramaKutusu.addEventListener("input", filtrele);
```

Bu olay dinleyici, arama kutusundaki her karakter değişiminde (yazma, silme veya yapıştırma) `filtrele` fonksiyonunu anında çalıştırır. Böylece kullanıcının ayrıca bir "Ara" düğmesine basmasına gerek kalmadan haber kartları ve sonuç sayacı gerçek zamanlı olarak güncellenir.

### 2. Arama Filtreleme Koşulu (`static/script.js`)

```javascript
const aranan = turkceKucult(aramaKutusu.value.trim());

if (!aranan) {
    kartlariCiz(tumHaberler);
    return;
}

const eslesenler = tumHaberler.filter((haber) =>
    turkceKucult(haber.baslik).includes(aranan)
);
```

Önce arama kutusunun başındaki ve sonundaki boşluklar `trim()` ile silinir ve metin `turkceKucult` ile küçük harfe çevrilir (Türkçe `İ`, `I`, `ı` harfleri `i` olarak eşitlenir). Eğer kutu boşsa ya da yalnızca boşluk girilmişse tüm haberler gösterilir. Doluysa yalnızca `haber.baslik` alanında `aranan` ifadesini içeren kartlar süzülüp ekrana çizilir.
