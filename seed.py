import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "site.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

ORNEK_HABERLER = [
    (
        "Yapay Zekâ Destekli Hava Tahmin Modeli Yayında",
        "Yeni nesil meteoroloji modeli, yerel yağış ve fırtına uyarılarını geleneksel yöntemlere göre üç kat daha hızlı ve yüksek doğrulukla üretmeye başladı.",
        "Teknoloji • Editör Ekibi",
    ),
    (
        "İstanbul'da Yeni Bisiklet Yolu Ağı Hizmete Girdi",
        "Avrupa ve Anadolu yakasında toplam 42 kilometrelik kesintisiz bisiklet koridoru tamamlanarak şehir içi ulaşımda çevreci alternatifler genişletildi.",
        "Gündem • Şehir Haberleri",
    ),
    (
        "Güneş Enerjisinde Rekor Verimlilik Oranı Açıklandı",
        "Araştırmacılar, laboratuvar ortamında çift katmanlı perovskit panellerle yüzde 33'ün üzerinde enerji dönüşüm verimliliğine ulaşıldığını duyurdu.",
        "Bilim • Enerji Masası",
    ),
    (
        "Ulusal Kütüphane Dijital Arşivini Ücretsiz Açtı",
        "Tarihi gazete sayıları, haritalar ve el yazmalarından oluşan 250 bini aşkın belge araştırmacıların ve meraklıların çevrim içi erişimine sunuldu.",
        "Kültür-Sanat • Arşiv Servisi",
    ),
    (
        "Genç Sporcular Balkan Şampiyonasında 6 Madalya Kazandı",
        "Atletizm ve yüzme branşlarında yarışan milli genç takım, hafta sonu düzenlenen müsabakalarda iki altın, üç gümüş ve bir bronz madalya elde etti.",
        "Spor • Muhabir Ağı",
    ),
    (
        "Küçük İşletmeler İçin Dijital Dönüşüm Rehberi Hazırlandı",
        "E-ticaret, envanter yönetimi ve veri güvenliği konularında pratik adımlar içeren açık kaynaklı kılavuz esnaf ve girişimcilerin kullanımına açıldı.",
        "Ekonomi • İş Dünyası",
    ),
    (
        "Karadeniz Kıyılarında Deniz Çayırı Koruma Projesi Başladı",
        "Biyologlar ve gönüllü dalgıçlar, oksijen üretimi açısından kritik öneme sahip deniz çayırı alanlarını haritalandırıp düzenli izleme altına alıyor.",
        "Çevre • Doğa Bülteni",
    ),
    (
        "Üniversitelerde Açık Ders Kaynakları Ortak Platformda",
        "Programlama, matematik ve veri bilimi alanında Türkçe ders videoları ile PDF notları tek bir ücretsiz platformda öğrencilerle buluşturuldu.",
        "Eğitim • Kampüs Haberleri",
    ),
]


def seed_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    try:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        mevcut = connection.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
        if mevcut == 0:
            connection.executemany(
                "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
                ORNEK_HABERLER,
            )
            connection.commit()
            print(f"{len(ORNEK_HABERLER)} örnek haber veritabanına eklendi: {DB_PATH}")
        else:
            print(f"Veritabanında zaten {mevcut} kayıt var; yeni örnek eklenmedi.")
    finally:
        connection.close()


if __name__ == "__main__":
    seed_db()
