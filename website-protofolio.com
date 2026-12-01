import streamlit as st
from PIL import Image
import requests
from streamlit_lottie import st_lottie

#konfigurasi Halaman
st.set_page_config(
    page_title="Portofolio | NOOR RIZAL PAHLEVI",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

#fungsi bantuanil
def load_lottieurl(url) :
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

#kustom css tampilan
st.markdown("""
<style>
    .main-header {font-size: 2.5rem; font-weight: 70; color: #1E88E5;}
    .sub-header {font-size: 1.2rem; color: #555;}
    .card{
        padding: 20px;
        border-radius: 1px;
        background-color: #ff8f9fa;
        border-left: 5px solid #1E88E5;
        margin-botton: 15px;
    }
</style>
""", unsafe_allow_html=True)

#LOAD_ASSETS
#GANTI URL ANIMASI 
lottie_coding = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")

#---bagian 1 hero/header
col1, col2 =st.columns([2,1], gap="large")

with col1:
    st.markdown('<p class="main-header">Hallo, Saya NOOR RIZAL PAHLEVI👋</P>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Software Engineer| Python Developer | Web Developer | Warehouse Operator</p>', unsafe_allow_html=True)
    st.write("""
    Saya dapat membantu anda mengelola software atau website anda, baik work of office maupun work of home. selain itu saya juga dapat membantu mengoperasikan warehouse perusahaan anda
    """)

#tombol aksi dan medsos
btn_col1, btn_col2, btn_col3, _=st.columns([1,1,1, 2])
with btn_col1:
        st.download_button(
        label="📄 Unduh CV",
        data=b"pdfbyte",
        file_name="CV_NOOR_RIZAL_PAHLEVI",
        mime="application/octec-stream",
    )
with btn_col2:
        st.link_button("🔗 LinkedIn", "https://LinkedIn.com")
with btn_col3:
        st.link_button("💻 Github", "https://github.com")

with col2:
    img = Image.open(r"f:\Backup 13-9-2024\IMG-20240828-WA0038.jpg")
if lottie_coding:
    st.lottie(lottie_coding, height=250, key="coding")

st.divider()

#bagian 2: tentang saya---
col_about, col_skills = st.columns(2, gap="large")

with col_about:
    st.header("Tentang Saya")
    st.write("""
    Saya memiliki pengalaman kerja di warehouse selama 4 tahun. selain itu saya memiliki ketertarikan belajar dan bekerja di dunia programer
    """)

with col_skills:
    st.header("Keahlian Utama")
    st.markdown("""
    -**Manajemen Warehouse**
    -**Bahasa Pemrogaman:** Python, HTML, CSS dan Java Script
    -**Keahlian Teknis:** Perbaikan Komputer, Printer dan Laptop
    """)

st.divider()

#---Bagian 3: Proyek Unggulan---
st.header("Proyek Unggulan")
st.write("Beberapa proyek yang pernah saya kerjakan:")

proj_col1, proj_col2, proj_col3 = st.columns(3, gap="medium")

with proj_col1:
        with st.container(border=True):
            st.subheader("Membuat Aplikasi Kasir POS")
            st.caption("Python -> Streamlit")
            st.write("Aplikasi Kasir POS tanpa aktivasi dan mudah digunakan sekaligus terdapat fitur penyimpanan warehouse")
            st.link_button("klik ini 👇 ", "https://kasir-nr-mart-16.streamlit.app/")

st.divider()

#---Bagian 4: Pengalaman Kerja---
st.header("Pengalaman Kerja Saya")

st.markdown("""
<div class="card">
    <h4>Staf Warehouse - TJ Computer</4>
    <p><i>Juni 2021 - Juli 2024</i><p>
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
    <p><i>Mei 2025 - Mei 2026</i><p>
    <ul>
        <li>Picker</li>
        <li>Loading barang</li>
        <li>Barang</li>
        <li>Display barang</li>
        <li>Cleaning area warehouse</li>
    <ul>
</div>
""", unsafe_allow_html=True)

st.divider()

#---Bagian 5: Hubungi Saya---
st.header("Hubungi Saya")
st.write("Tertarik untuk berkolaborasi? kirimkan pesan anda melalui formulir di bawah ini:")

contact_form="""
<form action="https://formsubmit.co/nrcomputer1604@gmail.com" method="POST">
    <input type="hidden" name="_captcha" value="false">
    <input type="text" name="name" placeholder="Nama Anda" required style="width: 100%; padding: 10px; margin-bottom; 10px; border-radius: 5px; border: 1px solid #ccc;">
    <input type="email" name="email" placeholder="Email Anda" required style="width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 5px; border: 1px solid #ccc;">
    <textarea name="message" placeholder="Tulis pesan Anda di sini..." required style="width: 100%; padding: 10px; margin-bottom: 10px; border-radius: 5px; border: 1px solid #ccc; height: 120px;"></textarea>
    <button type="submit" style="background-color: #1E88E5; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer;">Kirim Pesan</button>
</form>
"""

form_col, _= st.columns([2, 1])
with form_col:
    st.markdown(contact_form, unsafe_allow_html=True)

# ---FOOTER---
st.write("")
st.write("")
st.caption("© 2026 Noor Rizal Pahlevi. Dibuat dengan Python dan Streamlit.")
