# Bukti tahap 2: Quality gate

Yang perlu ada: output printSchema() dan jumlah record per alasan penolakan.

Masukan: `events_flat.jsonl` dari run ingestion `20261231T061134Z`.

| File | Apa yang dibuktikan |
|---|---|
| `2_skema_2026-12-31.png` | Skema Spark ditulis eksplisit, 3.366 record terbaca |
| `2_alasan-penolakan_2026-12-31.png` | 3.337 record bersih dan 29 dikarantina, dengan jumlah per alasan penolakan |
| `2_jenis-karantina_2026-12-31.png` | Semua record yang dikarantina adalah event bukan gempa |
| `2_uji-aturan_2026-12-31.png` | Setiap aturan diuji dengan data rusak buatan dan memberi alasan yang tepat |

## Skema eksplisit

![Skema Spark ditulis eksplisit, 3.366 record terbaca](2_skema_2026-12-31.png)

## Jumlah bersih, karantina, dan alasan penolakan

![3.337 record bersih dan 29 dikarantina, dengan jumlah per alasan penolakan](2_alasan-penolakan_2026-12-31.png)

## Jenis event yang dikarantina

![Semua record yang dikarantina adalah event bukan gempa](2_jenis-karantina_2026-12-31.png)

## Uji aturan

![Setiap aturan diuji dengan data rusak buatan dan memberi alasan yang tepat](2_uji-aturan_2026-12-31.png)
