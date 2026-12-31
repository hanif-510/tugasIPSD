# Bukti tahap 1: Ingestion

Yang perlu ada: output Colab, jumlah record, dan parameter request.

| File | Apa yang dibuktikan |
|---|---|
| `1_hasil-ingestion_2026-12-31.png` | 3.362 record dari 12 hari UTC, semua ID unik, beserta parameter request |
| `1_uji-batas_2026-12-31.png` | Event di batas jendela tidak hilang dan tidak ganda |
| `1_batas-api_2026-12-31.png` | API menolak permintaan di atas 20.000 event (HTTP 400), dan kondisi data untuk Tahap 2 |

## Hasil ingestion

![Jumlah record per hari UTC dan parameter request](1_hasil-ingestion_2026-12-31.png)

## Uji batas jendela

![Semua uji batas jendela lulus](1_uji-batas_2026-12-31.png)

## Batas API dan kondisi data

![API menolak jendela lebar dengan HTTP 400](1_batas-api_2026-12-31.png)
