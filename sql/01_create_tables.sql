-- Tahap 3: tabel warehouse. Jalankan sekali di Supabase SQL Editor.
-- Aman dijalankan ulang: tabel yang sudah ada tidak dihapus.

-- 1. Audit: satu baris per proses load, termasuk yang gagal.
create table if not exists pipeline_runs (
    load_id           text primary key,
    ingestion_run_id  text        not null,
    window_start      timestamptz not null,
    window_end        timestamptz not null,
    status            text        not null check (status in ('running', 'success', 'failed')),
    started_at        timestamptz not null default now(),
    finished_at       timestamptz,
    records_input     integer,
    records_clean     integer,
    records_rejected  integer,
    reject_reasons    jsonb,
    rows_inserted     integer,
    rows_updated      integer,
    rows_unchanged    integer,
    error_message     text,
    check (window_start < window_end)
);

-- 2. Fakta: satu baris per gempa. Primary key dari USGS menjadi dasar UPSERT.
create table if not exists events (
    event_id         text primary key,
    event_time       timestamptz      not null,
    updated_at       timestamptz,
    event_date       date             not null,   -- tanggal UTC
    magnitude        double precision not null,
    magnitude_type   text,
    magnitude_level  text             not null,
    depth_km         double precision not null,
    depth_level      text             not null,
    latitude         double precision not null check (latitude between -90 and 90),
    longitude        double precision not null check (longitude between -180 and 180),
    place            text,
    status           text,
    net              text,
    tsunami          integer,
    sig              integer,
    nst              integer,
    dmin             double precision,
    rms              double precision,
    gap              double precision,
    felt             integer,
    alert            text,
    url              text,
    last_load_id     text not null references pipeline_runs (load_id)
);
create index if not exists events_event_date_idx on events (event_date);
create index if not exists events_magnitude_idx  on events (magnitude);

-- 3. Ringkasan harian: dibaca dashboard supaya tidak menghitung ulang tabel fakta.
create table if not exists daily_summary (
    event_date       date    not null,
    magnitude_level  text    not null,
    event_count      integer not null,
    avg_magnitude    double precision,
    max_magnitude    double precision,
    avg_depth_km     double precision,
    primary key (event_date, magnitude_level)
);

-- Tutup akses lewat API publik Supabase. Koneksi database langsung tetap bisa.
alter table pipeline_runs enable row level security;
alter table events        enable row level security;
alter table daily_summary enable row level security;
