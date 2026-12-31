# Temuan Dashboard Gempa USGS

Sumber: [Dashboard Gempa IPSD](https://tugasipsd-jyrvjjp2esdrjax7knrd2z.streamlit.app), diamati 31 Desember 2026.

## Filter yang digunakan

| Filter | Nilai |
|---|---|
| Tanggal (UTC) | 18–29 Desember 2026 |
| Tingkat magnitudo | Semua |
| Kedalaman | Dalam (>= 300 km) |
| Cari lokasi | indonesia |

## Temuan 1: Gempa dalam

Dengan filter di atas, hanya ada **1 gempa dalam**.

| Atribut | Nilai |
|---|---|
| Waktu (UTC) | 26-12-2026 21:08 |
| Magnitudo | 5,5 |
| Kedalaman | 639,4 km |
| Lokasi | 190 km SSE of Baubau, Indonesia |

Karena hanya ada satu kejadian, angka rata-rata kedalaman (639,4 km) sama dengan kedalaman gempa tersebut dan tidak menggambarkan pola umum.

## Temuan 2: Kualitas data

Dari **3.366** record masukan, **3.337** lolos pembersihan (sekitar 99,14%) dan **29** ditolak (sekitar 0,86%). Alasan penolakan tidak ditampilkan di dashboard.

## Temuan 3: UPSERT tidak membuat duplikat

Data dari ingestion run yang sama (`20261231T061134Z`) dimuat dua kali.

| Waktu mulai (UTC) | Status | Inserted | Updated | Unchanged |
|---|---|---|---|---|
| 31-12-2026 06:54:35 | success | 3.337 | 0 | 0 |
| 31-12-2026 06:54:42 | success | 0 | 0 | 3.337 |

Pemuatan kedua tidak menambah atau mengubah baris. Ini menunjukkan proses load bersifat idempoten untuk data yang sama.

## Keterbatasan

- Temuan 1 hanya berlaku untuk rentang 12 hari dan filter di atas.
- Pencarian "indonesia" didasarkan pada teks lokasi, sehingga gempa di wilayah Indonesia yang teks lokasinya tidak memuat kata tersebut bisa terlewat.
- Angka audit menggambarkan seluruh proses load, bukan hanya data hasil filter.
- Pengujian UPSERT ini belum mencakup kasus data yang berubah (updated).
