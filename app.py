import streamlit as st
import pandas as pd
from datetime import datetime

# Judul aplikasi
st.set_page_config(page_title="Cari Mobil GT86", page_icon="🚗")
st.title("🔍 Pencarian Mobil Toyota ")

# Baca dataset
data = pd.read_csv("toyota.csv")

# Pastikan nama kolom tidak ada spasi
data.columns = [c.strip() for c in data.columns]

# Tampilkan sedikit data di awal
with st.expander("Lihat semua data"):
    st.dataframe(data.head(20))

# Input pencarian
search = st.text_input("Ketik nama mobil (misal: GT86, 2019, Manual):").strip().lower()

# Jika ada input
if search:
    # Filter data berdasarkan input
    hasil = data[data.apply(lambda row: search in str(row.values).lower(), axis=1)]

    if not hasil.empty:
        st.success(f"✅ Ditemukan {len(hasil)} hasil untuk '{search}'")
        st.dataframe(hasil)

        # Ambil info pertama
        mobil = hasil.iloc[0]
        tahun = int(mobil["year"])
        umur = datetime.now().year - tahun

        st.subheader("📋 Detail Mobil")
        st.write(f"*Model:* {mobil['model']}")
        st.write(f"*Tahun:* {mobil['year']}  →  Umur mobil: *{umur} tahun*")
        st.write(f"*Harga:* £{mobil['price']:,}")
        st.write(f"*Transmisi:* {mobil['transmission']}")
        st.write(f"*Jarak Tempuh:* {mobil['mileage']:,} km")
        st.write(f"*Bahan Bakar:* {mobil['fuelType']}")
        st.write(f"*Kapasitas Mesin (mpg):* {mobil['mpg']}")
        st.write(f"*Pajak:* £{mobil['tax']}")

    else:
        st.warning(f"🚫 Tidak ada hasil untuk '{search}'. Coba kata lain!")
else:
    st.info("✏ Ketik nama mobil untuk mulai pencarian.")