-- Query analisis untuk data gempa 18-29 Desember 2026 (UTC)
-- Disusun oleh: Muhammad Afif Haravi (L200240018)

-- 1. Jumlah gempa per tingkat kedalaman
select depth_level, count(*) as jumlah, max(magnitude) as terbesar
from events
group by depth_level
order by jumlah desc;
-- Hasil: 2.930 dangkal, 392 menengah, 15 dalam (total 3.337)

-- 2. Sepuluh gempa terkuat
select event_time, magnitude, depth_km, place
from events
order by magnitude desc, event_time desc
limit 10;
-- Hasil: yang terkuat M7,1 di East of Hokkaido, Japan (18 Desember)

-- 3. Jumlah gempa per hari (UTC)
select event_date, count(*) as jumlah, max(magnitude) as terbesar
from events
group by event_date
order by event_date;
-- Hasil: paling banyak 20 Desember (356 gempa), paling sedikit 29 Desember (223 gempa)
