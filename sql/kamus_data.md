# Kamus Data

Disusun oleh: Muhammad Afif Haravi (L200240018)

## Tabel events
Berisi satu baris untuk setiap gempa yang lolos quality gate.

| Kolom | Tipe | Arti |
|---|---|---|
| event_id | text | Kode unik gempa dari USGS, menjadi primary key |
| event_time | timestamptz | Waktu terjadinya gempa (UTC) |
| updated_at | timestamptz | Waktu terakhir USGS memperbarui data gempa |
| event_date | date | Tanggal gempa menurut UTC |
| magnitude | double precision | Kekuatan gempa |
| magnitude_level | text | Kategori kekuatan, dari micro sampai great |
| depth_km | double precision | Kedalaman pusat gempa dalam kilometer |
| depth_level | text | Kategori kedalaman: shallow, intermediate, deep |
| latitude, longitude | double precision | Koordinat pusat gempa |
| place | text | Keterangan lokasi, bisa kosong |
| last_load_id | text | Proses load terakhir yang menulis baris ini |

## Tabel daily_summary
Ringkasan jumlah gempa, rata-rata dan magnitudo terbesar, serta rata-rata
kedalaman per hari dan tingkat magnitudo. Dipakai untuk grafik di dashboard.

## Tabel pipeline_runs
Catatan setiap proses load: kapan dijalankan, berhasil atau gagal, dan berapa
baris yang baru, diperbarui, atau tetap.

## Kenapa event_id jadi primary key?
Setiap gempa punya kode unik dari USGS, jadi event_id bisa dipakai untuk mengenali
gempa yang sama. Kalau data yang sama dimuat dua kali, database tidak menambah baris
baru, melainkan memperbarui baris yang lama jika isinya berubah (UPSERT). Tanpa
primary key, load kedua akan membuat semua gempa tercatat ganda.

Waktu dan lokasi tidak cocok dijadikan kunci, karena USGS bisa mengoreksi keduanya.
Kalau nilainya berubah, gempa yang sama akan dianggap sebagai gempa baru.
