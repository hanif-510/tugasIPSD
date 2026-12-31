-- Tahap 3: logika load. Dijalankan oleh notebooks/03_load_supabase.ipynb,
-- bukan manual di SQL Editor. %(load_id)s diisi oleh notebook.
-- Semua langkah berada dalam satu transaksi: berhasil semua atau batal semua.

-- a. Data bersih disalin dulu ke tabel sementara dengan COPY.
create temp table staging (like events including defaults) on commit drop;
alter table staging alter column last_load_id drop not null;

-- b. Catat tanggal yang terpengaruh, termasuk tanggal lama jika waktu event dikoreksi.
create temp table affected_dates on commit drop as
select event_date from staging
union
select e.event_date from events e join staging s using (event_id);

-- c. UPSERT: event baru ditambah, event lama diperbarui hanya jika isinya berubah
--    dan versinya tidak lebih tua dari yang tersimpan.
insert into events as e
select {columns}, %(load_id)s from staging
on conflict (event_id) do update set
    {assignments}, last_load_id = excluded.last_load_id
where coalesce(excluded.updated_at, '-infinity') >= coalesce(e.updated_at, '-infinity')
  and ({current}) is distinct from ({incoming})
returning (xmax = 0) as inserted;

-- d. Hitung ulang ringkasan hanya untuk tanggal yang terpengaruh.
delete from daily_summary where event_date in (select event_date from affected_dates);
insert into daily_summary
select event_date, magnitude_level, count(*), avg(magnitude), max(magnitude), avg(depth_km)
from events
where event_date in (select event_date from affected_dates)
group by event_date, magnitude_level;
