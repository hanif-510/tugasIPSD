# dashboard

Aplikasi Streamlit yang membaca data dari Supabase, bukan langsung dari API.

| File | Fungsi | Status |
|---|---|---|
| `app.py` | Filter, peta, grafik, tabel, dan riwayat load | Tersedia |
| `requirements.txt` | Daftar paket untuk Streamlit Community Cloud | Tersedia |

## Menjalankan di laptop

Dari folder utama repo:

1. `python -m pip install -r dashboard/requirements.txt`
2. Salin `.streamlit/secrets.toml.example` menjadi `.streamlit/secrets.toml`, lalu isi host, user, dan password Supabase (Session pooler).
3. `python -m streamlit run dashboard/app.py`

`secrets.toml` diabaikan Git dan tidak boleh di-commit.
