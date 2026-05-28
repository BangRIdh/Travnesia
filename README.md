# 🌿 TRAVNESIA — Nature & Adventure Intelligent Engine

<p align="center">
  <img src="https://images.unsplash.com/photo-1501555088652-021faa106b9b?q=80&w=600&auto=format&fit=crop" alt="TRAVNESIA Banner" width="100%" style="border-radius: 16px;"/>
</p>

**TRAVNESIA** adalah platform pencarian destinasi wisata cerdas berbasis web yang dirancang khusus untuk memenuhi gaya penjelajahan Gen Z dan semua kalangan petualang. Dengan memadukan estetika visual *Earthy & Forest Tones* sekelas aplikasi travel premium serta kecerdasan buatan, TRAVNESIA mampu memetakan koordinat rasa dan lokasi liburan secara personal berdasarkan cerita suasana yang diinput oleh pengguna.

Aplikasi ini dikembangkan secara eksklusif oleh **Kelompok 6** untuk memenuhi proyek Sistem Cerdas.

---

## ✨ Fitur Unggulan (Premium Features)

* **🧠 Dynamic Dual-Sensing Engine (NLP):** Menggunakan kombinasi `TfidfVectorizer` (Unigram & Bigram) untuk menangkap frasa spesifik secara utuh seperti *"dataran tinggi"* atau *"dataran rendah"*.
* **🛡️ Hard Directional & Universal Category Isolation:** Logika *cross-validation* mutakhir yang secara mutlak mengunci daerah dan kategori. Jika mencari *"pantai Jawa Tengah"*, sistem akan memblokir gunung di Jateng serta pantai di Jabar/Jatim secara absolut (Anti-Bocor Antardaerah).
* **🗺️ Google Maps Integration:** Setiap kartu hasil pencarian dilengkapi dengan tombol rute perjalanan instan yang terintegrasi langsung ke Google Maps koordinat objek wisata terkait.
* **🎨 Perfectionist UI Aesthetic:** Antarmuka modern bertema alam dengan efek *Glassmorphism Soft UI* (Transparansi kartu 60%), *Backdrop-filter blur*, *Animated gradient title*, serta logo *Glowing Pulse Match Score* untuk micro-interaction yang memukau.

---

## 🛠️ Teknologi yang Digunakan (Tech Stack)

* **Language:** Python 3.x
* **Framework:** Streamlit (Custom CSS Injection)
* **Machine Learning / NLP:** Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`), NumPy, Re (Regular Expression)
* **Data Management:** Pandas DataFrame (Dataset Pariwisata Nusantara)

---

## 🚀 Cara Menjalankan Proyek (Getting Started)

### 1. Kloning Repositori
```bash
git clone [https://github.com/username-kamu/travnesia.git](https://github.com/username-kamu/travnesia.git)
cd travnesia
