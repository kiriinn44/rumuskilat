import streamlit as st
from cabang.aritmatika import tampilkan_aritmatika
from cabang.geometri import tampilkan_geometri
from perkakas.konverter import tampilkan_konverter
from perkakas.konverter_uang import tampilkan_konverter_uang
from perkakas.kalkulator_diskon import tampilkan_kalkulator_diskon
from perkakas.hitung_nilai import tampilkan_hitung_nilai

st.set_page_config(page_title="RumusKilat", page_icon="⚡", layout="wide")

st.markdown(
    """
    <style>
    .stApp,
    [data-testid="stAppViewContainer"] {
        background: #1e293b;
        color: #e2e8f0;
    }
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] label {
        color: #e2e8f0;
    }
    [data-baseweb="select"] > div {
        background-color: #1e293b !important;
        border-color: #475569 !important;
    }
    [data-baseweb="select"] * {
        color: #f1f5f9 !important;
    }
    div[data-baseweb="menu"] > ul,
    div[data-baseweb="popover"] div[data-baseweb="menu"] ul,
    [data-testid="stSelectboxVirtualDropdown"] ul,
    [data-testid="stSelectboxVirtualDropdown"] li,
    div[role="listbox"] > div,
    div[role="option"],
    div[data-baseweb="menu"] li,
    div[data-baseweb="menu"] div {
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
    }
    div[data-baseweb="menu"] li:hover,
    div[data-baseweb="menu"] div:hover,
    [data-testid="stSelectboxVirtualDropdown"] *:hover,
    div[data-baseweb="menu"] li:focus,
    div[data-baseweb="menu"] div:focus,
    [data-testid="stSelectboxVirtualDropdown"] *:focus,
    div[role="listbox"] > div:hover,
    div[role="listbox"] > div:focus,
    div[role="option"]:hover,
    div[role="option"]:focus,
    div[role="option"][aria-selected="true"],
    [data-testid="stSelectboxVirtualDropdown"] [aria-selected="true"],
    div[data-baseweb="menu"] li[aria-selected="true"],
    div[data-baseweb="menu"] div[aria-selected="true"],
    div[role="listbox"] > div[aria-selected="true"] {
        background-color: #2E3D52 !important;
        border-radius: 8px !important;
        color: #F1F5F9 !important;
    }
    div[data-baseweb="menu"] li:hover *,
    div[data-baseweb="menu"] div:hover *,
    [data-testid="stSelectboxVirtualDropdown"] *:hover *,
    div[data-baseweb="menu"] li:focus *,
    div[data-baseweb="menu"] div:focus *,
    [data-testid="stSelectboxVirtualDropdown"] *:focus *,
    div[role="option"][aria-selected="true"] *,
    [data-testid="stSelectboxVirtualDropdown"] [aria-selected="true"] *,
    div[data-baseweb="menu"] li[aria-selected="true"] *,
    div[data-baseweb="menu"] div[aria-selected="true"] *,
    div[role="listbox"] > div[aria-selected="true"] * {
        color: #F1F5F9 !important;
    }
    [data-testid="stSidebar"] {
        background: #101a2d;
    }
    [data-testid="stSidebar"] * {
        color: #e8eefb;
    }
    [data-testid="stSidebar"] [data-testid="stExpander"] {
        background: #1a2840;
        border: 1px solid #2a3b59;
        border-radius: 16px;
        margin-bottom: 10px;
    }
    [data-testid="stSidebar"] [data-testid="stExpander"] summary {
        font-weight: 700;
    }
    [data-testid="stSidebar"] .stButton button {
        width: 100%;
        border: 1px solid #354968;
        border-radius: 12px;
        background: #22334f;
        text-align: left;
        transition: background 150ms ease, border-color 150ms ease;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        background: #2E3D52;
        border-color: #82aaff;
    }
    .welcome-card {
        padding: 2rem;
        border: 1px solid #3b4b62;
        border-radius: 16px;
        background: #293548;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.2);
    }
    .welcome-eyebrow {
        color: #4263eb;
        font-size: 0.85rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .welcome-card h1 {
        margin: 0.4rem 0;
        color: #f8fafc;
        font-size: clamp(2rem, 5vw, 3.2rem);
    }
    .welcome-card p {
        margin-bottom: 0;
        color: #cbd5e1;
        font-size: 1.05rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MENU = {
    "⚡ RumusKilat": {
        "keterangan": "Belajar matematika",
        "halaman": {
            "Aritmatika": tampilkan_aritmatika,
            "Geometri": tampilkan_geometri,
        },
    },
    "🧰 Perkakas": {
        "keterangan": "Alat bantu harian",
        "halaman": {
            "Konverter Satuan": tampilkan_konverter,
            "Konverter Uang": tampilkan_konverter_uang,
            "Kalkulator Diskon": tampilkan_kalkulator_diskon,
            "Hitung Nilai": tampilkan_hitung_nilai,
        },
    },
}

if "halaman_aktif" not in st.session_state:
    st.session_state.halaman_aktif = None
if "kategori_aktif" not in st.session_state:
    st.session_state.kategori_aktif = None

with st.sidebar:
    st.title("RumusKilat ⚡")
    st.caption("Pilih fitur untuk mulai")

    if st.button("🏠 Beranda", key="menu_beranda", use_container_width=True):
        st.session_state.halaman_aktif = None
        st.session_state.kategori_aktif = None

    for kategori, data in MENU.items():
        with st.expander(
            kategori,
            expanded=st.session_state.kategori_aktif == kategori,
        ):
            st.caption(data["keterangan"])
            for nama_halaman in data["halaman"]:
                if st.button(
                    nama_halaman,
                    key=f"menu_{kategori}_{nama_halaman}",
                    use_container_width=True,
                ):
                    st.session_state.halaman_aktif = nama_halaman
                    st.session_state.kategori_aktif = kategori

halaman_terpilih = st.session_state.halaman_aktif
for data in MENU.values():
    halaman = data["halaman"].get(halaman_terpilih)
    if halaman is not None:
        halaman()
        break
else:
    st.markdown(
        """
        <section class="welcome-card">
            <div class="welcome-eyebrow">Belajar dan berhitung lebih mudah</div>
            <h1>Selamat datang di RumusKilat ⚡</h1>
            <p>
                Pilih materi matematika atau perkakas harian dari menu di sebelah kiri.
                Semua fitur tersedia dalam satu tempat.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )