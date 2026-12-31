# Bukti tahap 3: Warehouse

Yang perlu ada: screenshot Table Editor dan query cek duplikat.

Masukan: hasil Tahap 2 dari run ingestion `20261231T061134Z`.

| File | Apa yang dibuktikan |
|---|---|
| `3_table-editor_2026-12-31.png` | Tabel events di Supabase berisi 3.337 record |
| `3_load-pertama_2026-12-31.png` | Load pertama: 3.337 baris baru |
| `3_run-ulang_2026-12-31.png` | Load data yang sama sekali lagi: 0 baris baru, 0 diperbarui, 0 duplikat |
| `3_cek-duplikat_2026-12-31.png` | Query SQL di Supabase: 3.337 baris, 3.337 ID unik, 0 duplikat |
| `3_uji-koreksi_2026-12-31.png` | UPSERT memperbarui versi yang lebih baru dan mengabaikan versi yang lebih tua |
| `3_audit-ringkasan_2026-12-31.png` | Tabel audit mencatat kedua load, dan ringkasan harian sudah terisi |
| `3_kendala-pembulatan_2026-12-31.png` | Kendala: uji awal gagal karena desimal dibandingkan dengan sama persis; sudah diperbaiki |

## Table Editor

![Tabel events di Supabase berisi 3.337 record](3_table-editor_2026-12-31.png)

## Load pertama

![Load pertama: 3.337 baris baru](3_load-pertama_2026-12-31.png)

## Run ulang

![Load data yang sama sekali lagi: 0 baris baru, 0 diperbarui, 0 duplikat](3_run-ulang_2026-12-31.png)

## Cek duplikat

![Query SQL di Supabase: 3.337 baris, 3.337 ID unik, 0 duplikat](3_cek-duplikat_2026-12-31.png)

## Uji koreksi data

![UPSERT memperbarui versi yang lebih baru dan mengabaikan versi yang lebih tua](3_uji-koreksi_2026-12-31.png)

## Audit dan ringkasan

![Tabel audit mencatat kedua load, dan ringkasan harian sudah terisi](3_audit-ringkasan_2026-12-31.png)

## Kendala yang sudah diselesaikan

![Kendala: uji awal gagal karena desimal dibandingkan dengan sama persis; sudah diperbaiki](3_kendala-pembulatan_2026-12-31.png)
