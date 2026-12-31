# Matriks Uji QA

Diuji oleh: Muhammad Afif Haravi (L200240018)
Tanggal: 31 Desember 2026
Run ID: 20261231T123925Z

| No | Yang diuji | Yang diharapkan | Hasil sebenarnya | Status |
|---|---|---|---|---|
| 1 | Total record dan ID unik | Jumlahnya sama | Total 3.367, unik 3.367 | Lulus |
| 2 | Waktu tanpa zona | Ditolak | Ditolak | Lulus |
| 3 | Event di batas jendela | Hanya masuk satu jendela | Event nc75480071 hanya masuk jendela kanan | Lulus |
| 4 | Pemecahan otomatis | Sama dengan hasil normal | 18 request, hasil sama dengan 1 request | Lulus |
| 5 | Jendela lebar | Ditolak, HTTP 400 | 400 Bad Request | Lulus |

## Bukti

![Hasil ingestion](qa_ingestion.png)

![Uji batas jendela](qa_uji-batas.png)

## Catatan
Total record run ini 3.367, sedangkan run Hanif 3.366. Menurut saya, selisih ini
karena USGS masih menambah data untuk hari yang sudah lewat. Tambahannya ada di
tanggal 20 Desember, dari 361 menjadi 362 event. Karena itu, proses load memakai
UPSERT supaya data baru bisa masuk tanpa membuat duplikat.
