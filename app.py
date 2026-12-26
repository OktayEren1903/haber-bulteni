import os
import sqlite3
from pathlib import Path

from flask import Flask, current_app, g, jsonify, render_template, request

from seed import seed_db

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "site.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_db():
    if "db" not in g:
        db_path = current_app.config["DATABASE"]
        os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
        connection = sqlite3.connect(db_path)
        connection.row_factory = sqlite3.Row
        g.db = connection
    return g.db


def close_db(_error=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db(db_path):
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    connection = sqlite3.connect(db_path)
    try:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        connection.commit()
    finally:
        connection.close()


def satir_sozlugu(satir):
    return {
        "id": satir["id"],
        "baslik": satir["baslik"],
        "aciklama": satir["aciklama"],
        "bilgi": satir["bilgi"] or "",
        "olusturma": satir["olusturma"],
    }


def create_app(db_path=None):
    flask_app = Flask(__name__)
    flask_app.json.ensure_ascii = False
    flask_app.config["DATABASE"] = str(db_path or DB_PATH)

    init_db(flask_app.config["DATABASE"])
    flask_app.teardown_appcontext(close_db)

    @flask_app.route("/")
    def index():
        db = get_db()
        toplam = db.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
        rastgele = db.execute(
            "SELECT * FROM icerik ORDER BY RANDOM() LIMIT 1"
        ).fetchone()
        return render_template(
            "index.html",
            toplam=toplam,
            rastgele_haber=satir_sozlugu(rastgele) if rastgele else None,
            aktif_sayfa="anasayfa",
        )

    @flask_app.route("/icerikler")
    def icerikler():
        return render_template("icerikler.html", aktif_sayfa="icerikler")

    @flask_app.route("/ekle")
    def ekle():
        return render_template("ekle.html", aktif_sayfa="ekle")

    @flask_app.route("/hakkinda")
    def hakkinda():
        return render_template("hakkinda.html", aktif_sayfa="hakkinda")

    @flask_app.route("/api/icerikler", methods=["GET"])
    def api_icerikleri_getir():
        db = get_db()
        satirlar = db.execute("SELECT * FROM icerik ORDER BY id DESC").fetchall()
        return jsonify([satir_sozlugu(s) for s in satirlar]), 200

    @flask_app.route("/api/icerikler", methods=["POST"])
    def api_icerik_ekle():
        veri = request.get_json(silent=True)
        if not isinstance(veri, dict):
            return jsonify({"hata": "Geçerli bir JSON nesnesi gönderin."}), 400

        baslik = veri.get("baslik", "")
        aciklama = veri.get("aciklama", "")
        bilgi = veri.get("bilgi", "")

        if not isinstance(baslik, str) or not baslik.strip():
            return jsonify({"hata": "Haber başlığı boş bırakılamaz."}), 400
        if not isinstance(aciklama, str) or not aciklama.strip():
            return jsonify({"hata": "Haber açıklaması boş bırakılamaz."}), 400
        if not isinstance(bilgi, str):
            return jsonify({"hata": "Kategori / kaynak alanı metin olmalıdır."}), 400

        baslik = baslik.strip()
        aciklama = aciklama.strip()
        bilgi = bilgi.strip() or "Genel • Ziyaretçi Katkısı"

        if len(baslik) > 200:
            return jsonify({"hata": "Haber başlığı en fazla 200 karakter olabilir."}), 400

        db = get_db()
        imlec = db.execute(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            (baslik, aciklama, bilgi),
        )
        db.commit()
        yeni = db.execute(
            "SELECT * FROM icerik WHERE id = ?", (imlec.lastrowid,)
        ).fetchone()
        return jsonify(satir_sozlugu(yeni)), 201

    return flask_app


app = create_app()


if __name__ == "__main__":
    seed_db()
    app.run(debug=True)
