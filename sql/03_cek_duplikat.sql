-- Tahap 3: bukti bahwa run ulang tidak membuat duplikat.
-- Jalankan satu per satu di Supabase SQL Editor, setelah notebook 03 selesai.

-- 1. total_baris harus sama dengan id_unik, dan duplikat harus 0.
select count(*)                            as total_baris,
       count(distinct event_id)            as id_unik,
       count(*) - count(distinct event_id) as duplikat
from events;

-- 2. Load kedua harus menunjukkan rows_inserted = 0.
select load_id, status, records_clean, rows_inserted, rows_updated, rows_unchanged
from pipeline_runs
order by started_at;

-- 3. Jumlah di ringkasan harus sama dengan tabel fakta.
select (select count(*) from events)                as baris_fakta,
       (select sum(event_count) from daily_summary) as jumlah_ringkasan;
