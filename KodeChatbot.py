import os
import requests
import streamlit as st

# Config Gemnini API
API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    st.error("❌ API key tidak ditemukan! Pastikan sudah di-set dengan environment variable `GEMINI_API_KEY`.")
    st.stop()

MODEL = "gemini-2.0-flash-thinking-exp-01-21"
ENDPOINT = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

# Menggunakan fungsi Gemnini API
def call_gemini(prompt: str) -> str:
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    
    response = requests.post(ENDPOINT, headers=headers, json=payload)

    if response.status_code == 200:
        try:
            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]
        except (KeyError, IndexError):
            return "⚠️ Terjadi kesalahan dalam membaca respons dari model."
    else:
        return f"❌ Gagal memanggil Gemini API ({response.status_code}): {response.text}"


# UI Streamlit
st.set_page_config(page_title="Grammar Buddy", page_icon="📝", layout="wide")

st.title("📝 Grammar Buddy")
st.write("Periksa dan pelajari grammar Bahasa Inggris atau Indonesia dengan gaya santai 💬")

# Sidebar navigasi
menu = st.sidebar.radio("📂 Menu", ["Tambah Chat Baru", "Histori Chat"])

# Simpan riwayat chat di session_state
if "history" not in st.session_state:
    st.session_state.history = []

# Halaman: Tambah Chat Baru
if menu == "Tambah Chat Baru":
    st.subheader("💬 Chat Baru")

    user_input = st.text_area("Tulis kalimatmu di sini:", placeholder="Contoh: She go to school every day.", height=150)

    # Dropdown Gaya Penjelasan
    tone = st.selectbox("Gaya Penjelasan", ["Santai & singkat", "Rinci & edukatif"], index=0)

    # Tombol di bawah dropdown
    if st.button("Periksa Grammar ✍️", use_container_width=True):
        if not user_input.strip():
            st.warning("Isi dulu kalimatmu ya 😄")
        else:
            with st.spinner("🤔 Sedang memeriksa grammar..."):
                # Bangun prompt sesuai pilihan pengguna
                prompt = (
                    f"Perbaiki grammar teks berikut: {user_input}\n"
                    f"Berikan versi yang benar serta penjelasan {'secara rinci' if 'Rinci' in tone else 'secara singkat'} "
                    f"dengan gaya santai dan mudah dipahami."
                )
                reply = call_gemini(prompt)

            # Tampilkan hasil di UI
            st.success("✅ Grammar telah diperiksa!")
            st.markdown(f"**🧑 Kamu:** {user_input}")
            st.markdown(f"**🤖 Grammar Buddy:** {reply}")

            # Simpan ke histori
            st.session_state.history.append({"user": user_input, "bot": reply})

# Halaman: Histori Chat
elif menu == "Histori Chat":
    st.subheader("📜 Riwayat Percakapan")

    if not st.session_state.history:
        st.info("Belum ada percakapan. Coba buat chat baru dulu 👈")
    else:
        for i, chat in enumerate(reversed(st.session_state.history)):
            with st.expander(f"Chat #{len(st.session_state.history) - i}"):
                st.markdown(f"**🧑 Kamu:** {chat['user']}")
                st.markdown(f"**🤖 Grammar Buddy:** {chat['bot']}")
                st.markdown("---")

        if st.button("🗑️ Hapus Semua Riwayat"):
            st.session_state.history = []
            st.success("Riwayat percakapan telah dihapus ✅")

# Footer
st.markdown("---")
st.caption("🚀 Dibuat dengan ❤️ menggunakan Streamlit & Gemini API")