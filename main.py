from pathlib import Path
import base64
import requests
import streamlit as st
from PIL import Image
from streamlit_lottie import st_lottie

# Konfigurasi Halaman
st.set_page_config(
    page_title="Portofolio | NOOR RIZAL PAHLEVI",
    page_icon="🍍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"


@st.cache_data
def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


@st.cache_data
def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def load_local_image(filename: str):
    file_path = ASSETS_DIR / filename
    if file_path.exists():
        return Image.open(file_path)
    return None


def apply_bikini_bottom_theme(bg_filename: str = "Wenay_Anime.jpg"):
    bg_path = ASSETS_DIR / bg_filename
    if bg_path.exists():
        encoded = get_base64_image(str(bg_path))
        bg_css = f"""
            background-image:
                linear-gradient(180deg, rgba(3, 16, 36, 0.80) 0%, rgba(5, 28, 58, 0.88) 100%),
                url("data:image/jpeg;base64,{encoded}");
            background-size: cover;
            background-position: center top;
            background-repeat: no-repeat;
            background-attachment: scroll;
        """
    else:
        bg_css = """
            background: linear-gradient(180deg, #031024 0%, #06244b 55%, #031024 100%);
        """

    st.markdown(
        f"""
        <style>
        .stApp {{
            {bg_css}
            color: #EAF6FF;
        }}

        /* Animasi gelembung ringan ala Bikini Bottom */
        .bubble-layer {{
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
            z-index: 0;
        }}

        .bubble {{
            position: absolute;
            bottom: -40px;
            border-radius: 50%;
            background: rgba(144, 224, 239, 0.18);
            border: 1px solid rgba(202, 240, 248, 0.28);
            will-change: transform;
            animation: riseBubble linear infinite;
        }}

        .b1 {{ width: 14px; height: 14px; left: 12%; animation-duration: 12s; }}
        .b2 {{ width: 22px; height: 22px; left: 48%; animation-duration: 16s; animation-delay: 2s; }}
        .b3 {{ width: 12px; height: 12px; left: 82%; animation-duration: 11s; animation-delay: 4s; }}

        @keyframes riseBubble {{
            0% {{ transform: translate3d(0, 0, 0); opacity: 0; }}
            20% {{ opacity: 0.65; }}
            100% {{ transform: translate3d(0, -105vh, 0); opacity: 0; }}
        }}

        .block-container {{
            position: relative;
            z-index: 1;
        }}

        .main-header {{
            font-size: 2.3rem;
            font-weight: 700;
            color: #FFD166 !important;
            margin-bottom: 0.25rem;
        }}

        .sub-header {{
            font-size: 1.15rem;
            color: #90E0EF !important;
            margin-bottom: 0.8rem;
        }}

        .card {{
            padding: 20px;
            border-radius: 12px;
            background-color: rgba(7, 29, 58, 0.84);
            border: 1px solid rgba(144, 224, 239, 0.22);
            border-left: 5px solid #FFD166;
            margin-bottom: 16px;
        }}

        h1, h2, h3, h4, p, li, span, label, .stMarkdown {{
            color: #EAF6FF !important;
        }}
        </style>

        <div class="bubble-layer">
            <div class="bubble b1"></div>
            <div class="bubble b2"></div>
            <div class="bubble b3"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


apply_bikini_bottom_theme("Wenay_Anime.jpg")

# LOAD ASSETS
lottie_coding = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")

# --- Bagian 1: Hero / Header ---
col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.markdown('<p class="main-header">Hallo, Saya NOOR RIZAL PAHLEVI 👋</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Software Engineer | Python Developer | Web Developer | Warehouse Operator</p>', unsafe_allow_html=True)
    st.write(
        "Saya dapat membantu anda mengelola software atau website anda, baik work of office maupun work of home. "
        "Selain itu saya juga dapat membantu mengoperasikan warehouse perusahaan anda."
    )

    btn_col1, btn_col2, btn_col3, _ = st.columns([1, 1, 1, 2])
    with btn_col1:
        st.download_button(
            label="📄 Unduh CV",
            data=b"CV Noor Rizal Pahlevi",
            file_name="CV_NOOR_RIZAL_PAHLEVI.txt",
            mime="application/octet-stream",
        )
    with btn_col2:
        st.link_button("🔗 LinkedIn", "https://linkedin.com")
    with btn_col3:
        st.link_button("💻 Github", "https://github.com/hirizal")

with col2:
    profile_img = load_local_image("IMG-20240828-WA0038.jpg")
    if profile_img is not None:
        st.image(profile_img, caption="Noor Rizal Pahlevi", width=240)
    if lottie_coding:
        st_lottie(lottie_coding, height=220, key="coding")

st.divider()

# --- Bagian 2: Tentang Saya ---
col_about, col_skills = st.columns(2, gap="large")

with col_about:
    st.header("Tentang Saya")
    st.write(
        "Saya memiliki pengalaman kerja di warehouse selama 4 tahun. "
        "Selain itu saya memiliki ketertarikan belajar dan bekerja di dunia programmer."
    )

with col_skills:
    st.header("Keahlian Utama")
    st.markdown(
        """
        - **Manajemen Warehouse**
        - **Bahasa Pemrograman:** Python, HTML, CSS dan JavaScript
        - **Keahlian Teknis:** Perbaikan Komputer, Printer dan Laptop
        """
    )

st.divider()

# --- Bagian 3: Proyek Unggulan ---
st.header("Proyek Unggulan")
st.write("Beberapa proyek yang pernah saya kerjakan:")

proj_col1, proj_col2, proj_col3 = st.columns(3, gap="medium")

with proj_col1:
    with st.container(border=True):
        st.subheader("Membuat Aplikasi Kasir POS")
        st.caption("Python -> Streamlit")
        st.write("Aplikasi Kasir POS tanpa aktivasi dan mudah digunakan sekaligus terdapat fitur penyimpanan warehouse.")
        st.link_button("Klik ini 👇", "https://kasir-nr-mart-16.streamlit.app/")

st.divider()

# --- Bagian 4: Pengalaman Kerja ---
st.header("Pengalaman Kerja Saya")

st.markdown(
    """
    <div class="card">
        <h4>Staf Warehouse - TJ Computer</h4>
        <p><i>Juni 2021 - Juli 2024</i></p>
        <ul>
            <li>Bongkar dan muat barang</li>
            <li>Stok opname</li>
            <li>Retur barang rusak</li>
            <li>Packing online shop</li>
            <li>Display barang</li>
            <li>Cleaning area warehouse</li>
        </ul>
    </div>

    <div class="card">
        <h4>Helper Warehouse - PT Indomarco Prismatama</h4>
        <p><i>Mei 2025 - Mei 2026</i></p>
        <ul>
            <li>Picker</li>
            <li>Loading barang</li>
            <li>Barang</li>
            <li>Display barang</li>
            <li>Cleaning area warehouse</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

# --- Bagian 5: Hubungi Saya ---
st.header("Hubungi Saya")
st.write("Tertarik untuk berkolaborasi? Kirimkan pesan anda melalui formulir di bawah ini:")

contact_form = """
<form action="https://formsubmit.co/nrcomputer1604@gmail.com" method="POST">
    <input type="hidden" name="_captcha" value="false">
    <input type="text" name="name" placeholder="Nama Anda" required style="width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 5px; border: 1px solid #ccc; color: #111; background-color: #fff;">
    <input type="email" name="email" placeholder="Email Anda" required style="width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 5px; border: 1px solid #ccc; color: #111; background-color: #fff;">
    <textarea name="message" placeholder="Tulis pesan Anda di sini..." required style="width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 5px; border: 1px solid #ccc; height: 120px; color: #111; background-color: #fff;"></textarea>
    <button type="submit" style="background-color: #1E88E5; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer;">Kirim Pesan</button>
</form>
"""

form_col, _ = st.columns([2, 1])
with form_col:
    st.markdown(contact_form, unsafe_allow_html=True)

# --- FOOTER ---
st.write("")
st.write("")
st.caption("© 2026 Noor Rizal Pahlevi. Dibuat dengan Python dan Streamlit.")
