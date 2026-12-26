function turkceKucult(metin) {
    return String(metin || "")
        .replace(/İ/g, "i")
        .replace(/I/g, "i")
        .replace(/ı/g, "i")
        .toLocaleLowerCase("tr-TR");
}

function htmlGuvenli(metin) {
    const div = document.createElement("div");
    div.textContent = metin == null ? "" : String(metin);
    return div.innerHTML;
}

document.addEventListener("DOMContentLoaded", () => {
    const kartListesi = document.getElementById("kart-listesi");
    const aramaKutusu = document.getElementById("arama-kutusu");
    const temizleBtn = document.getElementById("temizle-btn");
    const rastgeleBtn = document.getElementById("rastgele-btn");
    const rastgeleKutu = document.getElementById("rastgele-kutu");
    const sonucSayaci = document.getElementById("sonuc-sayaci");
    const bosMesaj = document.getElementById("bos-mesaj");

    // İçerikler sayfası: verileri API'den bir kez çek ve tarayıcıda filtrele
    if (kartListesi && aramaKutusu) {
        let tumHaberler = [];

        function kartlariCiz(liste) {
            kartListesi.innerHTML = "";

            if (liste.length === 0) {
                bosMesaj.hidden = false;
                sonucSayaci.textContent = "0 haber gösteriliyor";
                return;
            }

            bosMesaj.hidden = true;
            sonucSayaci.textContent = `${liste.length} haber gösteriliyor`;

            liste.forEach((haber) => {
                const kart = document.createElement("article");
                kart.className = "card";
                kart.innerHTML = `
                    <span class="card-meta">${htmlGuvenli(haber.bilgi || "Genel")}</span>
                    <h2>${htmlGuvenli(haber.baslik)}</h2>
                    <p>${htmlGuvenli(haber.aciklama)}</p>
                    <div class="card-footer">
                        <span class="card-date">${htmlGuvenli(haber.olusturma || "")}</span>
                    </div>
                `;
                kartListesi.appendChild(kart);
            });
        }

        function filtrele() {
            const aranan = turkceKucult(aramaKutusu.value.trim());

            if (!aranan) {
                kartlariCiz(tumHaberler);
                return;
            }

            const eslesenler = tumHaberler.filter((haber) =>
                turkceKucult(haber.baslik).includes(aranan)
            );
            kartlariCiz(eslesenler);
        }

        fetch("/api/icerikler")
            .then((yanit) => {
                if (!yanit.ok) {
                    throw new Error("Veriler alınamadı.");
                }
                return yanit.json();
            })
            .then((veri) => {
                tumHaberler = Array.isArray(veri) ? veri : [];
                filtrele();
            })
            .catch(() => {
                sonucSayaci.textContent = "Haberler yüklenirken bir hata oluştu.";
            });

        aramaKutusu.addEventListener("input", filtrele);

        if (temizleBtn) {
            temizleBtn.addEventListener("click", () => {
                aramaKutusu.value = "";
                if (rastgeleKutu) {
                    rastgeleKutu.hidden = true;
                }
                filtrele();
                aramaKutusu.focus();
            });
        }

        if (rastgeleBtn && rastgeleKutu) {
            rastgeleBtn.addEventListener("click", () => {
                if (tumHaberler.length === 0) {
                    return;
                }
                const rastgeleIndex = Math.floor(Math.random() * tumHaberler.length);
                const secilen = tumHaberler[rastgeleIndex];
                rastgeleKutu.innerHTML = `
                    <span class="random-label">Rastgele Haber Önerisi</span>
                    <h3>${htmlGuvenli(secilen.baslik)}</h3>
                    <p>${htmlGuvenli(secilen.aciklama)}</p>
                    <span class="card-meta">${htmlGuvenli(secilen.bilgi || "Genel")}</span>
                `;
                rastgeleKutu.hidden = false;
            });
        }
    }

    // Ekle sayfası: yeni haber formunu POST /api/icerikler ile SQLite'a kaydet
    const haberFormu = document.getElementById("haber-formu");
    const formMesaj = document.getElementById("form-mesaj");

    if (haberFormu && formMesaj) {
        function mesajGoster(metin, tip) {
            formMesaj.textContent = metin;
            formMesaj.className = `form-feedback ${tip}`;
            formMesaj.hidden = false;
        }

        haberFormu.addEventListener("submit", async (olay) => {
            olay.preventDefault();

            const baslik = document.getElementById("baslik").value.trim();
            const aciklama = document.getElementById("aciklama").value.trim();
            const bilgi = document.getElementById("bilgi").value.trim();

            if (!baslik) {
                mesajGoster("Haber başlığı boş bırakılamaz.", "error");
                document.getElementById("baslik").focus();
                return;
            }

            if (!aciklama) {
                mesajGoster("Haber açıklaması boş bırakılamaz.", "error");
                document.getElementById("aciklama").focus();
                return;
            }

            try {
                const yanit = await fetch("/api/icerikler", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ baslik, aciklama, bilgi }),
                });
                const sonuc = await yanit.json();

                if (!yanit.ok) {
                    mesajGoster(sonuc.hata || "Kayıt eklenemedi.", "error");
                    return;
                }

                haberFormu.reset();
                mesajGoster(
                    `"${sonuc.baslik}" başlıklı haber veritabanına kaydedildi.`,
                    "success"
                );
            } catch {
                mesajGoster("Sunucuya bağlanılamadı. Lütfen tekrar deneyin.", "error");
            }
        });
    }
});
