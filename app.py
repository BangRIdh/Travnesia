import streamlit as st
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import urllib.parse

# ==========================================
# 1. KONFIGURASI HALAMAN & CUSTOM UI (CSS NATUR)
# ==========================================
st.set_page_config(
    page_title="Travnesia | Rekomendasi Cerdas untuk Petualangan Nusantara",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Injeksi CSS Ultra-Premium
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
    
    .stApp {
        background-image: linear-gradient(rgba(17, 34, 17, 0.4), rgba(17, 34, 17, 0.3)), 
                          url('https://images.unsplash.com/photo-1501555088652-021faa106b9b?q=80&w=1920&auto=format&fit=crop');
        background-size: cover !important;
        background-position: center center !important;
        background-attachment: fixed !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .hero-wrapper {
        background: rgba(17, 34, 17, 0.65);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 32px;
        padding: 60px 40px;
        text-align: center;
        color: #f4f6f4;
        margin-bottom: 40px;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .hero-title { font-size: 4rem; font-weight: 900; letter-spacing: -1.5px; color: #ffffff; margin-bottom: 15px; line-height: 1.1; }
    .hero-title span { background: linear-gradient(135deg, #ff9f43, #ff6b6b); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .hero-subtitle { font-size: 1.2rem; font-weight: 400; color: #dae3db; max-width: 700px; margin: 0 auto; line-height: 1.6; }
    
    .stTextArea textarea { 
        border-radius: 24px !important; font-size: 1.15rem !important; padding: 24px !important; border: 2px solid #2e5339 !important; 
        box-shadow: 0 10px 30px rgba(0,0,0,0.15) !important; transition: all 0.3s ease !important; 
        background-color: #1c352d !important; color: #ffffff !important; font-weight: 500 !important;
    }
    .stTextArea textarea:focus { border-color: #ff9f43 !important; box-shadow: 0 15px 40px rgba(255, 159, 67, 0.3) !important; color: #ffffff !important; }
    .stTextArea textarea::placeholder { color: #a3b899 !important; opacity: 1 !important; }
    
    .stExpander { border: 2px solid #1c352d !important; background-color: #2e5339 !important; border-radius: 24px !important; box-shadow: 0 10px 25px rgba(0,0,0,0.1) !important; }
    .stExpander summary { color: #ffffff !important; font-weight: 700 !important; }
    .stExpander label { color: #ff9f43 !important; font-weight: 700 !important; }
    
    .stButton button { 
        border-radius: 24px !important; font-weight: 800 !important; font-size: 1.15rem !important; padding: 14px 0 !important; 
        background: linear-gradient(135deg, #e67e22, #d35400) !important; color: #ffffff !important; border: none !important; 
        box-shadow: 0 10px 25px rgba(211, 84, 0, 0.3) !important; transition: all 0.3s ease !important; letter-spacing: 0.5px;
    }
    .stButton button:hover { transform: translateY(-3px) scale(1.01) !important; box-shadow: 0 15px 35px rgba(211, 84, 0, 0.45) !important; }
    
    .dest-card {
        background-color: rgba(255, 255, 255, 0.60) !important; backdrop-filter: blur(16px) saturate(120%); -webkit-backdrop-filter: blur(16px) saturate(120%);
        padding: 35px; border-radius: 28px; box-shadow: 0 10px 35px rgba(0,0,0,0.05); margin-bottom: 30px; border: 2px solid rgba(255, 255, 255, 0.4) !important;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1); height: 100%; display: flex; flex-direction: column; position: relative;
    }
    .dest-card:hover { transform: translateY(-10px); box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15); border: 2px solid #e67e22 !important; background-color: rgba(255, 255, 255, 0.70) !important; }
    
    .dest-title { color: #112211; font-size: 1.5rem; font-weight: 800; margin-bottom: 15px; line-height: 1.3; letter-spacing: -0.5px;}
    .badge-container { margin-bottom: 22px; display: flex; flex-wrap: wrap; gap: 8px; }
    .badge-cat { background: rgba(28, 53, 45, 0.1); color: #1c352d; padding: 6px 16px; border-radius: 20px; font-size: 0.75rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.5px; border: 1px solid rgba(28, 53, 45, 0.15);}
    .badge-loc { background: rgba(230, 126, 34, 0.1); color: #d35400; padding: 6px 16px; border-radius: 20px; font-size: 0.75rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.5px; border: 1px solid rgba(230, 126, 34, 0.15);}
    
    @keyframes pulse-glow { 0% { box-shadow: 0 0 0 0 rgba(230, 126, 34, 0.5); } 70% { box-shadow: 0 0 0 12px rgba(230, 126, 34, 0); } 100% { box-shadow: 0 0 0 0 rgba(230, 126, 34, 0); } }
    .dest-score { 
        position: absolute; top: 30px; right: 30px; background: linear-gradient(135deg, #e67e22, #d35400); color: #fff; padding: 6px 16px; 
        border-radius: 20px; font-weight: 900; font-size: 0.8rem; animation: pulse-glow 2s infinite; letter-spacing: 0.5px; box-shadow: 0 4px 10px rgba(211, 84, 0, 0.3);
    }
    .dest-desc { color: #2e3b32; line-height: 1.8; text-align: justify; font-size: 0.95rem; flex-grow: 1; margin-bottom: 30px; font-weight: 600;}
    .btn-maps {
        display: block; background-color: #1c352d; color: #ffffff !important; text-decoration: none !important; padding: 15px 20px; border-radius: 18px; 
        font-weight: 700; font-size: 0.95rem; text-align: center; transition: all 0.3s ease; letter-spacing: 0.5px; box-shadow: 0 5px 15px rgba(28, 53, 45, 0.2);
    }
    .btn-maps:hover { background-color: #e67e22; transform: scale(1.02); box-shadow: 0 8px 20px rgba(230, 126, 34, 0.3);}
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. PEMUATAN & PEMBERSIHAN DATA
# ==========================================
@st.cache_data
def load_and_clean_data():
    try:
        df = pd.read_csv("wisata_indonesia_dengan_deskripsi.csv")
        df['deskripsi'] = df['deskripsi'].fillna('')
        mask_invalid = df['deskripsi'].str.lower().str.contains('deskripsi tidak ditemukan', na=False)
        df = df[~mask_invalid]
        
        def clean_text(text):
            text = re.sub(r'[^a-zA-Z\s]', '', text)
            return text.lower().strip()
            
        df['teks_bersih'] = df['deskripsi'].apply(clean_text)
        return df.reset_index(drop=True)
    except Exception as e:
        st.error(f"Sistem Gagal Memuat Data: {e}")
        st.stop()

df_wisata = load_and_clean_data()

# ==========================================
# 3. MODEL NLP CERDAS
# ==========================================
@st.cache_resource
def build_nlp_model(data_series):
    stop_words_id = [
        'yang', 'di', 'ke', 'dari', 'pada', 'dalam', 'untuk', 'dengan', 'dan', 'atau', 
        'ini', 'itu', 'juga', 'saya', 'aku', 'ingin', 'mau', 'pengen', 'cari', 'tempat', 
        'wisata', 'liburan', 'suasana', 'sebuah', 'adalah', 'sangat', 'banget', 'buat', 'kota', 'kabupaten'
    ]
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2), stop_words=stop_words_id)
    tfidf_matrix = vectorizer.fit_transform(data_series)
    return vectorizer, tfidf_matrix

vectorizer, tfidf_matrix = build_nlp_model(df_wisata['teks_bersih'])
kategori_database_unik = list(df_wisata['kategori'].dropna().str.lower().unique())

# ==========================================
# 4. HERO BANNER & AREA INPUT
# ==========================================
st.markdown("""
<div class="hero-wrapper">
    <div class="hero-title"><span>TRAVNESIA.</span></div>
    <div class="hero-subtitle">Mulai petualanganmu menjelajahi pesona tersembunyi Nusantara. Cukup ceritakan vibe perjalanan impianmu—mulai dari sejuknya pelukan kabut di dataran tinggi, jernihnya air terjun di pedalaman hutan, hingga eksotisnya hamparan pantai tropis Indonesia. Biarkan AI kami yang menuntun langkahmu.</div>
</div>
""", unsafe_allow_html=True)

col_space1, col_input, col_space2 = st.columns([1, 2.5, 1])

with col_input:
    user_input = st.text_area(
        label="Input Deskripsi",
        placeholder="✍️ Spill liburan impianmu di sini... (Contoh: Pengen ke alun alun di solo atau cari goa esktotis di jawa timur)",
        label_visibility="collapsed",
        height=130
    )
    
    with st.expander("🌲 Atur Fokus Destinasi & Akurasi AI"):
        kategori_unik = sorted(df_wisata['kategori'].dropna().astype(str).str.title().unique().tolist())
        daftar_kategori = ['Semua Kategori'] + kategori_unik
        
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            pilihan_kategori = st.selectbox("Kategori Wisata:", options=daftar_kategori)
        with col_f2:
            minimum_score = st.slider("Ambang Batas Kecocokan (%)", min_value=1, max_value=100, value=25)
            threshold = minimum_score / 100.0

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.button("🍃 Mulai Petualangan", type="primary", use_container_width=True)

# ==========================================
# 5. LOGIKA REKOMENDASI (UNIVERSAL STRICTION ENGINE)
# ==========================================
if submitted:
    if not user_input.strip():
        with col_input:
            st.warning("⚠️ Masukkan cerita suasanamu terlebih dahulu sebelum menjelajah.")
    else:
        with st.spinner("AI sedang mengisolasi kategori dan zona geografis secara absolut..."):
            clean_input = " " + re.sub(r'[^a-zA-Z\s]', '', user_input).lower().strip() + " "
            user_vector = vectorizer.transform([clean_input.strip()])
            base_scores = cosine_similarity(user_vector, tfidf_matrix).flatten()
            final_scores = np.zeros(len(df_wisata))
            
            stop_words_boosting = {
                'yang', 'di', 'ke', 'dari', 'pada', 'dalam', 'untuk', 'dengan', 'dan', 'atau', 
                'ini', 'itu', 'juga', 'saya', 'aku', 'ingin', 'mau', 'pengen', 'cari', 'tempat', 
                'wisata', 'liburan', 'suasana', 'sebuah', 'adalah', 'sangat', 'banget', 'buat', 
                'kota', 'kabupaten', 'daerah', 'provinsi', 'destinasi', 'jalan', 'pergi', 'main'
            }
            
            kata_raw = clean_input.strip().split()
            kata_kunci_user = set()
            
            for w in kata_raw:
                if len(w) > 2 and w not in stop_words_boosting:
                    kata_kunci_user.add(w)
            for i in range(len(kata_raw)-1):
                kata_kunci_user.add(f"{kata_raw[i]} {kata_raw[i+1]}")
            
            kamus_lokasi = {
                "solo": ["surakarta", "solo", "boyolali", "karanganyar", "sukoharjo", "sragen", "klaten", "wonogiri"],
                "jogja": ["yogyakarta", "sleman", "bantul", "gunungkidul", "kulon progo"],
                "yogya": ["yogyakarta", "sleman", "bantul"],
                "jkt": ["jakarta", "kepulauan seribu", "jabodetabek"],
                "bdg": ["bandung", "lembang", "ciwidey"],
                "jawa barat": ["jawa barat", "bandung", "bogor", "garut", "cianjur", "sukabumi", "tasikmalaya", "subang", "kuningan", "majalengka", "ciwidey", "lembang"],
                "jawa tengah": ["jawa tengah", "semarang", "magelang", "solo", "boyolali", "wonosobo", "karanganyar", "sukoharjo", "tegal", "pekalongan", "banyumas", "purwokerto", "surakarta", "klaten", "sragen", "wonogiri", "jepara", "kudus", "rembang", "pati", "purworejo", "kebumen", "yogyakarta", "jogja", "yogya", "sleman", "bantul", "gunungkidul", "kulon progo"],
                "jawa timur": ["jawa timur", "surabaya", "malang", "batu", "banyuwangi", "mojokerto", "probolinggo", "pasuruan", "kediri", "jember", "blitar", "madiun", "tuban", "lamongan"],
                "jabar": ["jawa barat", "bandung", "bogor", "garut"],
                "jateng": ["jawa tengah", "semarang", "magelang", "solo"],
                "jatim": ["jawa timur", "surabaya", "malang", "batu"],
                "bali": ["denpasar", "badung", "gianyar", "buleleng", "kuta", "ubud"],
                "lombok": ["mataram", "nusa tenggara barat"]
            }
            
            kamus_vibe = {
                "healing": ["alam", "pantai", "sejuk", "tenang", "pegunungan", "air terjun", "hutan"],
                "hidden gem": ["tersembunyi", "sepi", "alam", "desa wisata", "eksotis"],
                "instagramable": ["tematik", "foto", "estetik", "modern", "mall", "taman hiburan"],
                "aesthetic": ["tematik", "foto", "seni", "museum", "candi"],
                "muncak": ["gunung", "pendakian", "puncak", "bukit", "kawah", "sindoro"],
                "chill": ["pantai", "kafe", "senja", "santai"],
                "panas": ["pantai", "pesisir", "panas", "terik", "tropis"],
                "dingin": ["dingin", "sejuk", "gunung", "pegunungan", "dataran tinggi", "kawah"],
                "dataran rendah": ["pantai", "pesisir", "dataran rendah", "lembah", "kota"],
                "dataran tinggi": ["gunung", "pegunungan", "dataran tinggi", "bukit", "puncak", "kawah", "sejuk"]
            }
            
            arah_terdeteksi = None
            if "tengah" in kata_raw or "jateng" in kata_raw: arah_terdeteksi = "tengah"
            elif "barat" in kata_raw or "jabar" in kata_raw: arah_terdeteksi = "barat"
            elif "timur" in kata_raw or "jatim" in kata_raw: arah_terdeteksi = "timur"
            
            lokasi_terdeteksi = set()
            for kata in kata_kunci_user:
                if kata in kamus_lokasi:
                    lokasi_terdeteksi.add(kata)
            
            intent_kategori_wajib = set()
            for kata in kata_kunci_user:
                if kata in kategori_database_unik:
                    intent_kategori_wajib.add(kata)
                    if kata == "gunung": intent_kategori_wajib.update(["wisata alam", "cagar alam"])
                if kata in ["alun", "alunalun", "alun-alun"]: intent_kategori_wajib.update(["taman", "budaya", "sejarah", "kota", "alun-alun", "alun"])
                if kata in ["goa", "gua"]: intent_kategori_wajib.update(["goa", "gua", "wisata alam", "alam"])
                if kata in ["airterjun", "curug", "grojogan"]: intent_kategori_wajib.update(["air terjun", "alam", "wisata alam"])
                if kata in ["candi", "pura", "vihara"]: intent_kategori_wajib.update(["candi", "budaya", "sejarah", "religi"])
            
            tambahan_kata = set()
            for kata in kata_kunci_user:
                if kata in kamus_lokasi: tambahan_kata.update(kamus_lokasi[kata])
                if kata in kamus_vibe: tambahan_kata.update(kamus_vibe[kata])
            kata_kunci_user.update(tambahan_kata)
            
            vibe_mutlak = ["panas", "dingin", "dataran rendah", "dataran tinggi", "sejuk", "pegunungan", "pantai", "gunung"]

            for idx, row in df_wisata.iterrows():
                skor_nlp = base_scores[idx]
                bonus = 0.0
                
                kota_data = f" {str(row['kota_kabupaten']).lower()} "
                provinsi_data = f" {str(row.get('provinsi', '')).lower()} "
                kategori_data = f" {str(row['kategori']).lower()} "
                nama_data = f" {str(row['nama_wisata']).lower()} "
                deskripsi_data = f" {str(row['deskripsi']).lower()} "
                
                if arah_terdeteksi:
                    if arah_terdeteksi == "tengah" and ("barat" in provinsi_data or "timur" in provinsi_data or "barat" in kota_data or "timur" in kota_data):
                        final_scores[idx] = 0.0
                        continue
                    if arah_terdeteksi == "barat" and ("tengah" in provinsi_data or "timur" in provinsi_data or "tengah" in kota_data or "timur" in kota_data):
                        final_scores[idx] = 0.0
                        continue
                    if arah_terdeteksi == "timur" and ("tengah" in provinsi_data or "barat" in provinsi_data or "tengah" in kota_data or "barat" in kota_data):
                        final_scores[idx] = 0.0
                        continue
                
                cocok_lokasi_wajib = True
                if lokasi_terdeteksi:
                    cocok_lokasi_wajib = False
                    for lok in lokasi_terdeteksi:
                        for wilayah_terkait in kamus_lokasi[lok]:
                            if wilayah_terkait in kota_data or wilayah_terkait in provinsi_data:
                                cocok_lokasi_wajib = True
                
                cocok_kategori_wajib = True
                if intent_kategori_wajib:
                    cocok_kategori_wajib = False
                    for kat_wajib in intent_kategori_wajib:
                        if kat_wajib in kategori_data or kat_wajib in nama_data:
                            cocok_kategori_wajib = True
                
                if lokasi_terdeteksi and not cocok_lokasi_wajib:
                    final_scores[idx] = 0.0
                    continue
                if intent_kategori_wajib and not cocok_kategori_wajib:
                    final_scores[idx] = 0.0
                    continue
                
                for kata in kata_kunci_user:
                    kata_pad = f" {kata} "
                    if kata_pad in kota_data or kata_pad in provinsi_data: bonus += 1.0  
                    elif kata_pad in nama_data: bonus += 1.0  
                    elif kata_pad in kategori_data: bonus += 1.0  
                    elif kata_pad in deskripsi_data:
                        if kata in vibe_mutlak: bonus += 0.8
                        else: bonus += 0.1
                
                final_scores[idx] = skor_nlp + bonus
            
            sorted_indices = final_scores.argsort()[::-1]
            
            valid_indices = []
            for idx in sorted_indices:
                if final_scores[idx] >= threshold:
                    kategori_title = str(df_wisata.iloc[idx]['kategori']).title()
                    if pilihan_kategori == 'Semua Kategori' or kategori_title == pilihan_kategori:
                        valid_indices.append(idx)
            
            st.markdown("---")
            
            if not valid_indices:
                st.info(f"🔍 Belum ada tempat yang pas dengan kriteria itu. Coba kustomisasi kata kuncimu!")
            else:
                st.markdown(f"<h3 style='text-align: center; margin-bottom: 50px; font-family: \"Plus Jakarta Sans\", sans-serif; font-weight: 900; font-size: 2.3rem; background: linear-gradient(135deg, #ff9f43, #ff6b6b); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🍁 Menemukan {len(valid_indices)} Destinasi Paling Cocok</h3>", unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                
                for loop_id, idx in enumerate(valid_indices):
                    skor = final_scores[idx]
                    akurasi_persen = min(int(skor * 100), 100)
                    
                    deskripsi_lengkap = df_wisata.iloc[idx]['deskripsi']
                    deskripsi_singkat = deskripsi_lengkap[:160] + "..." if len(deskripsi_lengkap) > 160 else deskripsi_lengkap
                    
                    nama_tempat = df_wisata.iloc[idx]['nama_wisata']
                    kategori = str(df_wisata.iloc[idx]['kategori']).title()
                    kota = df_wisata.iloc[idx]['kota_kabupaten']
                    
                    query_maps = urllib.parse.quote(f"{nama_tempat} {kota} Indonesia")
                    maps_url = f"https://www.google.com/maps/search/?api=1&query={query_maps}"
                    
                    card_html = f"""
                    <div class="dest-card">
                        <span class="dest-score">{akurasi_persen}% MATCH</span>
                        <div class="dest-title">{nama_tempat}</div>
                        <div class="badge-container">
                            <span class="badge-cat">🌲 {kategori}</span>
                            <span class="badge-loc">📍 {kota}</span>
                        </div>
                        <div class="dest-desc">
                            "{deskripsi_singkat}"
                        </div>
                        <div style="margin-top: auto;">
                            <a href="{maps_url}" target="_blank" class="btn-maps">Mulai Rute Perjalanan</a>
                        </div>
                    </div>
                    """
                    # REVISI INDENTASI PYTHON STRUKTUR BLOK DI BAWAH INI
                    if loop_id % 2 == 0: 
                        with col1:
                            st.markdown(card_html, unsafe_allow_html=True)
                    else: 
                        with col2:
                            st.markdown(card_html, unsafe_allow_html=True)

# ==========================================
# 6. FOOTER PROFESIONAL
# ==========================================
st.markdown("<br><br><hr style='border: none; border-top: 2px solid rgba(255,255,255,0.2);'>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align: center; color: #dae3db; font-size: 0.95rem; margin-top: 20px; margin-bottom: 50px; font-weight: 600; letter-spacing: 0.5px;'>
    🌿 Travnesia v7.9 — Fixed Structure Production Engine<br>
    Sistem Cerdas Kebanggaan <span style='color: #ff9f43; font-weight: 800;'>Kelompok Doa Ibu</span>
</div>
""", unsafe_allow_html=True)