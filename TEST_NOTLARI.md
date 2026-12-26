# Test Notları (TEST_NOTLARI.md)

Aşağıdaki senaryolar BPR201 final projesi şartnamesine göre hazırlanmış ve doğrulama amacıyla kaydedilmiştir. (Ekran görüntüleri `screenshots/` klasörüne eklendikten sonra ilgili satırlara dosya adları yazılabilir.)

| No | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Durum |
|---|---|---|---|---|
| T1 | İçerikler sayfasında bir başlığın ayırt edici bölümünü yazın (ör. `Bisiklet`) | Yalnızca eşleşen kartlar görünür; sayaç bu sayıya eşittir | Tarayıcı testinde kontrol edilecek (`screenshots/02_arama.png`) | Bekliyor |
| T2 | Harf büyüklüğünü değiştirip kenarlara boşluk ekleyin (ör. `  BİSİKLET  `) | Aynı başlıklar eşleşir | Tarayıcı testinde kontrol edilecek | Bekliyor |
| T3 | Hiçbir başlıkta olmayan bir ifade yazın (ör. `zzzzzz`) | Sayaç 0 olur ve boş sonuç mesajı görünür | Tarayıcı testinde kontrol edilecek (`screenshots/03_bos_sonuc.png`) | Bekliyor |
| T4 | `Temizle` düğmesine basın; sonra yalnızca boşluk yazın | Her iki durumda da tüm kartlar görünür | Tarayıcı testinde kontrol edilecek | Bekliyor |
| T5 | Her sayfadaki menü bağlantılarını (`Ana Sayfa`, `İçerikler`, `Ekle`, `Hakkında`) açın | Bağlantılar doğru sayfalara gider | Backend rota testinde doğrulandı (4 rota da `200 OK`) | Geçti |
| T6 | Ekranı `390 px` genişliğe getirin; `Tab` ile gezinin | Yatay taşma olmaz; input ve düğmeye klavyeyle ulaşılır | Mobil görünüm ekran görüntüsünde kontrol edilecek (`screenshots/05_mobil_390.png`) | Bekliyor |
| T7 | Ekle formundan yeni kart kaydedin, sayfayı yenileyin | Kart listede kalıcı olarak görünür | API ve DB testinde doğrulandı (`POST 201`, sonraki `GET 200`) | Geçti |
| T8 | Sunucuyu durdurup yeniden başlatın | Önceki tüm kayıtlar SQLite'tan yeniden gelir | `create_app()` yeniden başlatma testinde doğrulandı; kayıt korundu | Geçti |
| T9 | Başlığı boş bırakıp gönderin | Kayıt oluşmaz; hata mesajı görünür | API testinde doğrulandı (`400 Bad Request` ve JSON hata mesajı) | Geçti |
