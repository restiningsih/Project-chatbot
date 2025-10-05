# Grammar Buddy

**Grammar Buddy** adalah aplikasi berbasis **Streamlit** yang memanfaatkan **Google Gemini API** untuk membantu kamu memeriksa tata bahasa (*grammar*) dalam Bahasa Inggris atau Indonesia.  
Aplikasi ini juga dapat memberikan penjelasan dengan gaya santai atau edukatif sesuai pilihan pengguna.

---

## Fitur Utama

- **Pemeriksaan Grammar Otomatis** — Perbaiki kalimat Bahasa Inggris/Indonesia dengan AI Gemini.
- **Dua Gaya Penjelasan** — Pilih antara *Santai & Singkat* atau *Rinci & Edukatif*.
- **Riwayat Chat** — Simpan dan lihat kembali hasil percakapan sebelumnya.
- **Keamanan API Key** — Menggunakan environment variable `GEMINI_API_KEY` agar kunci API tidak disimpan langsung dalam kode.
- **Antarmuka Interaktif** — Dibangun dengan Streamlit agar mudah digunakan tanpa coding.

---

## Tools yang Digunakan

- [Python 3.10+](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Google Gemini API](https://ai.google.dev/)
- [Requests](https://docs.python-requests.org/)

---

### Cara Instalasi dan Menjalankan Aplikasi
1. Clone repostisory ini
2. Buat virtual enviroment di terminal command prompt
   conda create -n chatbot python=3.10
   conda activate chatbot
3. Install depedensi
   pip install -r requirements.txt
4. Set API key Gemini di terminal:
   setx GEMINI_API_KEY "YOUR_API_KEY"
5. Jalankan streamlit:
   streamlit run KodeChatbot.py