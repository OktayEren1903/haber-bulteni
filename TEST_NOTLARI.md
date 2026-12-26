# Test Notları (TEST_NOTLARI.md)

Testler 26.12.2026 tarihinde Claude tarafından başsız (headless) Chromium ile otomatik olarak çalıştırılmıştır. 05 ve 06 numaralı görüntüler bu çalıştırmadan alınmıştır.

| No | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Durum | Ekran görüntüsü |
|---|---|---|---|---|---|
| T1 | “Bisiklet” yazıldı | Yalnızca eşleşen kartlar; sayaç eşit | 1 kart, sayaç 1 | Geçti | 02_arama.png |
| T2 | “  BİSİKLET  ”, “  bisiklet ”, “BISIKLET” | Aynı başlıklar eşleşir | Üçünde de aynı 1 kart | Geçti | - |
| T3 | “zzzzzz” yazıldı | Sayaç 0, boş sonuç mesajı | Sayaç 0, mesaj göründü | Geçti | 03_bos_sonuc.png |
| T4 | Temizle; sonra yalnızca boşluk | Tüm kartlar görünür | İki durumda da 8 kart | Geçti | - |
| T5 | 4 sayfadaki menü bağlantıları | Doğru sayfalara gider | 16 bağlantının adresi doğru, hepsi 200 | Geçti | - |
| T6 | 390 px genişlik, Tab ile gezinme | Taşma yok; input ve düğmeye erişim | 4 sayfada taşma yok; odak çerçevesi görünür | Geçti | 05_mobil_390.png |
| T7 | Formdan kayıt, sayfa yenileme | Kart kalıcı görünür | Yenileme sonrası 9. kart listede | Geçti | 06_yeni_kart.png |
| T8 | Sunucu durdurulup başlatıldı | Kayıtlar SQLite’tan gelir | 9 kaydın tamamı aynı geldi | Geçti | - |
| T9 | Boş başlıkla gönderme | Kayıt oluşmaz; hata mesajı | Mesaj göründü; API 400; kayıt sayısı değişmedi | Geçti | - |
