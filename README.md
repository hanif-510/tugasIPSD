# Time-Windowed Cloud Data Platform

Final Project mata kuliah Infrastruktur dan Platform Sains Data (IPSD).
Pipeline ini mengambil data gempa USGS per jendela waktu UTC, membersihkannya dengan PySpark, menyimpannya di Supabase, lalu menampilkannya di dashboard Streamlit.

**Kelompok:** _isi nomor_ | **Dashboard:** [Buka dashboard](https://tugasipsd-jyrvjjp2esdrjax7knrd2z.streamlit.app/)

## Alur data

```mermaid
flowchart LR
    A[USGS API] -->|HTTPS, GeoJSON| B[1. Ingestion UTC<br/>Colab]
    B -->|JSON Lines| C[2. Quality gate<br/>PySpark]
    C -->|UPSERT| D[(3. Supabase<br/>PostgreSQL)]
    D -->|Query SQL| E[4. Dashboard<br/>Streamlit]
```

## Isi folder

| Folder | Isi | Penanggung jawab | Status |
|---|---|---|---|
| [`notebooks/`](notebooks/) | Notebook Colab, dinomori sesuai urutan menjalankan | Hanif | Selesai |
| [`sql/`](sql/) | Skrip tabel, UPSERT, dan cek duplikat untuk Supabase | Hanif, Afif | Selesai |
| [`dashboard/`](dashboard/) | Aplikasi Streamlit (`app.py`) | Hanif | Selesai |
| [`data/`](data/) | Hasil run lokal dan contoh data kecil | Valen, Afif | Sebagian |
| [`docs/`](docs/) | Diagram, uji QA, screenshot bukti, dan laporan | Afif, Hanif | Sebagian: bukti tahap 1-4 |
| `.streamlit/` | Contoh format secrets untuk dashboard | Semua | Sebagian: contoh format |

## Status

| Tahap | Status | Hasil | Bukti |
|---|---|---|---|
| 1. Ingestion UTC | Done (Verified) | 3.366 record dari 12 hari UTC, semua ID unik | [Lihat](docs/bukti/1_ingestion/) |
| 2. Quality gate PySpark | Done (Verified) | 3.337 bersih, 29 dikarantina | [Lihat](docs/bukti/2_quality_gate/) |
| 3. Warehouse Supabase | Done (Verified) | 3.337 baris, run ulang menghasilkan 0 duplikat | [Lihat](docs/bukti/3_warehouse/) |
| 4. Dashboard Streamlit | Done (Verified) | Online di Streamlit Cloud, 4 filter, membaca 3.337 gempa | [Lihat](docs/bukti/4_dashboard/) |
| 5. Arsitektur, QA, laporan | Not Started | - | - |

Data: gempa USGS 18-29 Desember 2026 (UTC), run ingestion `20261231T061134Z`.

## Anggota

| Nama | NIM | GitHub | Peran | Sudah selesai |
|---|---|---|---|---|
| Hanif | L200240048 | [hanif-510](https://github.com/hanif-510) | 1. Ingestion & Time-Window Engineer, koordinator laporan | Tahap 1, 2, 3, dan 4 |
| Muhammad Afif Haravi | L200240018 | _isi_ | 2. Spark & Warehouse Engineer | - |
| Muhammad Valentino Khansa | L200240016 | _isi_ | 3. Dashboard & Cloud Deployment Engineer | - |

Peran 4 (Architecture, QA & Reporting) dikerjakan bersama.

## Aturan kerja

- Setiap anggota melakukan commit dengan akun GitHub sendiri.
- Satu notebook dikerjakan satu orang pada satu waktu, supaya tidak terjadi konflik merge.
- Password dan connection string **tidak boleh** masuk repo. Simpan di Colab Secrets dan Streamlit Secrets.
