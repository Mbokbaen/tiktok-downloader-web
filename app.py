import streamlit as st
import yt_dlp
import os
import time

# --- Konfigurasi Halaman Website ---
st.set_page_config(page_title="TikTok Downloader Pro", page_icon="🎵")

st.title("🎵 TikTok Video & Audio Downloader")
st.write("Masukkan link, pilih resolusi, dan download tanpa watermark.")

# --- Fungsi Download ---
def download_video(url, format_str):
    ydl_opts = {
        'outtmpl': '%(title)s_%(id)s.%(ext)s',
        'format': format_str,
        'noplaylist': True,
        'ignoreerrors': True,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        if 'entries' in info:
            info = info['entries'][0]
        filename = ydl.prepare_filename(info)
        return filename

# --- Input URL ---
url = st.text_input("Paste Link TikTok di sini:", placeholder="https://vt.tiktok.com/...")

# --- Pilihan Resolusi (Dropdown) ---
resolusi_dict = {
    "Original (Best Quality)": "bestvideo+bestaudio/best",
    "Audio Only (MP3)": "bestaudio/best",
    "4K @ 60fps (Target)": "bestvideo[height>=2160][fps>=50]+bestaudio/best",
    "1080p @ 60fps (Target)": "bestvideo[height=1080][fps>=50]+bestaudio/best",
    "720p (Data Saver)": "bestvideo[height=720]+bestaudio/best"
}

pilihan = st.selectbox("Pilih Format/Resolusi:", list(resolusi_dict.keys()))

# --- Tombol Eksekusi ---
if st.button("🚀 Proses Video"):
    if url:
        try:
            with st.spinner('Sedang mendownload dari server TikTok...'):
                # Tentukan format download
                format_selected = resolusi_dict[pilihan]
                
                # Proses Download ke Server Streamlit Dulu
                file_path = download_video(url, format_selected)
                
                # Cek jika file MP3 diminta (Konversi manual rename jika perlu)
                final_path = file_path
                mime_type = "video/mp4"
                
                if "Audio" in pilihan:
                    base, ext = os.path.splitext(file_path)
                    # Rename simple untuk audio (yt-dlp defaultnya webm/m4a)
                    # Di versi simple ini kita kirim file aslinya tapi browser akan play audio
                    mime_type = "audio/mpeg"

                st.success(f"Berhasil! File siap didownload.")
                
                # Membaca file binary untuk tombol download
                with open(final_path, "rb") as file:
                    btn = st.download_button(
                        label="⬇️ Klik untuk Simpan File",
                        data=file,
                        file_name=final_path,
                        mime=mime_type
                    )
                
                # Membersihkan file sampah di server setelah dibaca
                os.remove(final_path)

        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")
    else:
        st.warning("Mohon masukkan link terlebih dahulu.")
