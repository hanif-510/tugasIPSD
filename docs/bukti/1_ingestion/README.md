# Bukti tahap 1: Ingestion

Yang perlu ada: output Colab, jumlah record, dan parameter request.

Semua bukti berasal dari run `20261231T061134Z`.

| File | Apa yang dibuktikan |
|---|---|
| `1_hasil-ingestion_2026-12-31.png` | 3.366 record dari 12 hari UTC, semua ID unik, beserta parameter request |
| `1_uji-batas_2026-12-31.png` | Event di batas jendela tidak hilang dan tidak ganda |
| `1_batas-api_2026-12-31.png` | API menolak permintaan di atas 20.000 event (HTTP 400) |
| `1_kondisi-data_2026-12-31.png` | Jenis event, rentang nilai, dan nilai kosong sebagai dasar aturan Tahap 2 |

## Hasil ingestion

![Jumlah record per hari UTC dan parameter request](1_hasil-ingestion_2026-12-31.png)

## Uji batas jendela

![Semua uji batas jendela lulus](1_uji-batas_2026-12-31.png)

## Batas API

![API menolak jendela lebar dengan HTTP 400](1_batas-api_2026-12-31.png)

## Kondisi data untuk Tahap 2

![Jenis event, rentang nilai, dan nilai kosong](1_kondisi-data_2026-12-31.png)
