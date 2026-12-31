# Time-Windowed Cloud Data Platform

Final Project mata kuliah Infrastruktur dan Platform Sains Data (IPSD).
Pipeline ini mengambil data gempa USGS per jendela waktu UTC, membersihkannya dengan PySpark, menyimpannya di Supabase, lalu menampilkannya di dashboard Streamlit.

**Kelompok:** _isi nomor_ | **Dashboard:** _isi URL setelah deploy_

## Alur data

```mermaid
flowchart LR
    A[USGS API] -->|HTTPS, GeoJSON| B[1. Ingestion UTC<br/>Colab]
    B -->|JSON Lines| C[2. Quality gate<br/>PySpark]
    C -->|UPSERT| D[(3. Supabase<br/>PostgreSQL)]
    D -->|Query SQL| E[4. Dashboard<br/>Streamlit]
```

## Isi folder

| Folder | Isi | Penanggung jawab |
|---|---|---|
| [`notebooks/`](notebooks/) | Notebook Colab, dinomori sesuai urutan menjalankan | Hanif (01, 03), Afif (02) |
| [`sql/`](sql/) | Skrip tabel, UPSERT, dan cek duplikat untuk Supabase | Afif (01, 03), Hanif (02) |
| [`dashboard/`](dashboard/) | Aplikasi Streamlit (`app.py`) | Valentino |
| [`data/`](data/) | Hasil run lokal (tidak di-commit) dan contoh data kecil | Hanif |
| [`docs/`](docs/) | Diagram, uji QA, screenshot bukti, dan laporan | Semua, dikoordinasi Hanif |
| `.streamlit/` | Contoh format secrets untuk dashboard | Valentino |

## Status

| Tahap | Status |
|---|---|
| 1. Ingestion UTC | In Progress |
| 2. Quality gate PySpark | Not Started |
| 3. Warehouse Supabase | Not Started |
| 4. Dashboard Streamlit | Not Started |
| 5. Arsitektur, QA, laporan | Not Started |

## Anggota

| Nama | NIM | GitHub | Peran |
|---|---|---|---|
| Hanif | L200240048 | hanif-510 | 1. Ingestion & Time-Window Engineer, load Supabase (bagian Peran 2), koordinator laporan |
| Muhammad Afif Haravi | L200240018 | _isi_ | 2. Spark & Warehouse Engineer |
| Muhammad Valentino Khansa | L200240016 | _isi_ | 3. Dashboard & Cloud Deployment Engineer |

Peran 4 (Architecture, QA & Reporting) dikerjakan bersama.

## Aturan kerja

- Setiap anggota melakukan commit dengan akun GitHub sendiri.
- Satu notebook dikerjakan satu orang pada satu waktu, supaya tidak terjadi konflik merge.
- Password dan connection string **tidak boleh** masuk repo. Simpan di Colab Secrets dan Streamlit Secrets.
