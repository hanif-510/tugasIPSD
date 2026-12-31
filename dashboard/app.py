"""Dashboard gempa IPSD. Semua data dibaca dari Supabase, bukan langsung dari API USGS.

Jalankan dari folder utama repo: python -m streamlit run dashboard/app.py
"""
from datetime import date

import pandas as pd
import plotly.express as px
import psycopg
import streamlit as st

MAGNITUDE_LEVELS = ["micro", "minor", "light", "moderate", "strong", "major", "great"]
DEPTH_LEVELS = ["shallow", "intermediate", "deep"]
MAGNITUDE_LABELS = {"micro": "Mikro (< 3)", "minor": "Minor (3-3,9)", "light": "Ringan (4-4,9)",
                    "moderate": "Sedang (5-5,9)", "strong": "Kuat (6-6,9)",
                    "major": "Besar (7-7,9)", "great": "Sangat besar (>= 8)"}
DEPTH_LABELS = {"shallow": "Dangkal (< 70 km)", "intermediate": "Menengah (70-300 km)", "deep": "Dalam (>= 300 km)"}
DEPTH_COLORS = {"shallow": "#6aabf1", "intermediate": "#2370cd", "deep": "#0e3d7e"}
BLUE = "#257de0"
MAX_ROWS = 5_000          # batas baris untuk peta dan tabel
CACHE_SECONDS = 600       # hasil query disimpan 10 menit

st.set_page_config(page_title="Dashboard Gempa IPSD", layout="wide")


# ---------- Akses database ----------

def query(sql, params=None):
    s = st.secrets["supabase"]
    with psycopg.connect(
        host=s["host"], port=s.get("port", 5432), dbname=s.get("dbname", "postgres"),
        user=s["user"], password=s["password"], sslmode=s.get("sslmode", "require"),
        connect_timeout=15,
    ) as conn:
        conn.read_only = True      # dashboard tidak boleh mengubah data
        cur = conn.execute(sql, params)
        return pd.DataFrame(cur.fetchall(), columns=[c.name for c in cur.description])


EVENT_FILTER = """event_date between %(start)s and %(end)s
    and magnitude_level = any(%(magnitudes)s)
    and depth_level = any(%(depths)s)
    and place_text ilike %(place)s"""
EVENTS = "(select *, coalesce(place, '') as place_text from events) e"


def as_params(start, end, magnitudes, depths, place):
    safe = place.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return {"start": start, "end": end, "magnitudes": list(magnitudes),
            "depths": list(depths), "place": f"%{safe}%"}


@st.cache_data(ttl=CACHE_SECONDS, show_spinner="Membaca database...")
def load_bounds():
    return query("select min(event_date) as first, max(event_date) as last from events").iloc[0]


@st.cache_data(ttl=CACHE_SECONDS, show_spinner="Membaca database...")
def load_kpi(*filters):
    return query(f"""select count(*) as total, max(magnitude) as strongest,
                            count(*) filter (where magnitude >= 5) as m5,
                            avg(depth_km) as depth
                     from {EVENTS} where {EVENT_FILTER}""", as_params(*filters)).iloc[0]


@st.cache_data(ttl=CACHE_SECONDS, show_spinner="Membaca database...")
def load_daily(start, end, magnitudes, depths, place):
    """Jumlah per hari dan tingkat. Memakai tabel ringkasan jika filternya memungkinkan."""
    params = as_params(start, end, magnitudes, depths, place)
    if set(depths) == set(DEPTH_LEVELS) and not place:
        return query("""select event_date, magnitude_level, event_count from daily_summary
                        where event_date between %(start)s and %(end)s
                          and magnitude_level = any(%(magnitudes)s)""", params)
    return query(f"""select event_date, magnitude_level, count(*) as event_count
                     from {EVENTS} where {EVENT_FILTER} group by 1, 2""", params)


@st.cache_data(ttl=CACHE_SECONDS, show_spinner="Membaca database...")
def load_events(*filters):
    df = query(f"""select event_id, event_time, magnitude, magnitude_level, depth_km, depth_level,
                          latitude, longitude, place, url
                   from {EVENTS} where {EVENT_FILTER}
                   order by magnitude desc, event_time desc limit {MAX_ROWS}""", as_params(*filters))
    df["event_time"] = pd.to_datetime(df["event_time"], utc=True)
    df["place"] = df["place"].fillna("Lokasi tidak tersedia")
    return df


@st.cache_data(ttl=CACHE_SECONDS, show_spinner="Membaca database...")
def load_runs():
    return query("""select load_id, ingestion_run_id, status, started_at, records_input, records_clean,
                           records_rejected, rows_inserted, rows_updated, rows_unchanged
                    from pipeline_runs order by started_at desc limit 20""")


# ---------- Tampilan ----------

def number(value, digits=0):
    """Format angka Indonesia: 3.337 dan 21,4."""
    return f"{value:,.{digits}f}".translate(str.maketrans(",.", ".,"))


def style(fig, height):
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=10, b=0), separators=",.",
                      font_color="#191919", plot_bgcolor="white", paper_bgcolor="white",
                      hoverlabel=dict(bgcolor="white", font_color="#191919"))
    return fig


def map_chart(df):
    df = df.assign(size=df["magnitude"].clip(lower=0.5) ** 2,
                   waktu=df["event_time"].dt.strftime("%d-%m-%Y %H:%M UTC"),
                   kedalaman=df["depth_level"].map(DEPTH_LABELS))
    fig = px.scatter_geo(
        df, lat="latitude", lon="longitude", size="size", size_max=16, color="kedalaman",
        color_discrete_map={DEPTH_LABELS[k]: v for k, v in DEPTH_COLORS.items()},
        category_orders={"kedalaman": list(DEPTH_LABELS.values())},
        custom_data=["place", "magnitude", "depth_km", "waktu"], projection="natural earth")
    fig.update_traces(marker=dict(opacity=0.75, line=dict(width=0.5, color="white"), sizemin=3),
                      hovertemplate="<b>%{customdata[0]}</b><br>Magnitudo %{customdata[1]:.1f}"
                                    "<br>Kedalaman %{customdata[2]:.1f} km<br>%{customdata[3]}<extra></extra>")
    fig.update_geos(showland=True, landcolor="#efefef", showocean=True, oceancolor="#fafafa",
                    showcountries=True, countrycolor="#d0d0d0", coastlinecolor="#b8b8b8", showframe=False)
    fig.update_layout(legend=dict(title="Kedalaman", orientation="h", y=-0.02, itemsizing="constant"))
    return style(fig, 460)


def daily_chart(df, start, end):
    days = pd.date_range(start, end).date
    counts = df.groupby("event_date")["event_count"].sum().reindex(days, fill_value=0)
    fig = px.bar(x=counts.index, y=counts.values)
    fig.update_traces(marker=dict(color=BLUE, cornerradius=4),
                      hovertemplate="%{x|%d-%m-%Y}<br><b>%{y} gempa</b><extra></extra>")
    fig.update_xaxes(title=None, tickformat="%d-%m", showgrid=False)
    fig.update_yaxes(title="Jumlah gempa", gridcolor="#e8e8e8", rangemode="tozero")
    fig.update_layout(bargap=0.25)
    return style(fig, 320)


def level_chart(df, levels):
    counts = df.groupby("magnitude_level")["event_count"].sum().reindex(levels, fill_value=0)
    fig = px.bar(x=counts.values, y=counts.index, orientation="h",
                 text=[number(v) for v in counts.values])
    fig.update_traces(marker=dict(color=BLUE, cornerradius=4), textposition="outside", cliponaxis=False,
                      hovertemplate="%{y}<br><b>%{x} gempa</b><extra></extra>")
    fig.update_xaxes(visible=False, range=[0, max(counts.max(), 1) * 1.15])
    fig.update_yaxes(title=None, autorange="reversed")
    fig.update_layout(bargap=0.3)
    return style(fig, 320)


st.title("Dashboard Gempa USGS")

try:
    bounds = load_bounds()
except (KeyError, FileNotFoundError):
    st.error("Secrets belum lengkap. Isi bagian [supabase] di .streamlit/secrets.toml "
             "atau di menu Secrets Streamlit Cloud.")
    st.stop()
except psycopg.OperationalError:
    st.error("Tidak bisa terhubung ke Supabase. Cek host, user, dan password di Secrets, "
             "lalu pastikan proyek Supabase tidak sedang dijeda.")
    st.stop()

if pd.isna(bounds["first"]):
    st.info("Tabel events masih kosong. Jalankan notebook 03 dulu.")
    st.stop()

first, last = bounds["first"], bounds["last"]
c1, c2, c3, c4 = st.columns(4)
period = c1.date_input("Tanggal (UTC)", (first, last), min_value=first, max_value=last, format="DD/MM/YYYY")
magnitudes = c2.multiselect("Tingkat magnitudo", MAGNITUDE_LEVELS, format_func=MAGNITUDE_LABELS.get, placeholder="Semua")
depths = c3.multiselect("Kedalaman", DEPTH_LEVELS, format_func=DEPTH_LABELS.get, placeholder="Semua")
place = c4.text_input("Cari lokasi", placeholder="contoh: Indonesia").strip()

if isinstance(period, date) or len(period) != 2:
    st.info("Pilih tanggal akhir.")
    st.stop()

start, end = period
filters = (start, end, tuple(magnitudes or MAGNITUDE_LEVELS), tuple(depths or DEPTH_LEVELS), place)
kpi = load_kpi(*filters)
if kpi["total"] == 0:
    st.warning("Tidak ada gempa yang cocok dengan filter ini.")
    st.stop()
events, daily = load_events(*filters), load_daily(*filters)
top = events.iloc[0]

k1, k2, k3, k4 = st.columns(4)
k1.metric("Jumlah gempa", number(kpi["total"]))
k2.metric("Magnitudo terbesar", number(kpi["strongest"], 1), help=top["place"])
k3.metric("Magnitudo 5 ke atas", number(kpi["m5"]))
k4.metric("Rata-rata kedalaman", f"{number(kpi['depth'], 1)} km")
st.caption(f"Terkuat: M{number(top['magnitude'], 1)}, {top['place']}, "
           f"{top['event_time']:%d-%m-%Y %H:%M} UTC.")

st.subheader("Sebaran gempa")
st.plotly_chart(map_chart(events), width="stretch")
st.caption("Ukuran titik menunjukkan magnitudo. Gempa kecil lebih banyak tercatat di Amerika Serikat karena "
           "jaringan sensor USGS lebih rapat di sana, jadi peta ini bukan ukuran kerawanan antarnegara.")
if kpi["total"] > len(events):
    st.caption(f"Peta dan tabel menampilkan {number(len(events))} gempa terkuat dari {number(kpi['total'])}.")

left, right = st.columns([3, 2])
with left:
    st.subheader("Gempa per hari (UTC)")
    st.plotly_chart(daily_chart(daily, start, end), width="stretch")
with right:
    st.subheader("Gempa per tingkat magnitudo")
    st.plotly_chart(level_chart(daily, [m for m in MAGNITUDE_LEVELS if m in filters[2]]), width="stretch")

st.subheader("Daftar gempa")
table = events[["event_time", "magnitude", "depth_km", "place", "url"]]
st.dataframe(table, width="stretch", hide_index=True, height=320, column_config={
    "event_time": st.column_config.DatetimeColumn("Waktu (UTC)", format="DD-MM-YYYY HH:mm", timezone="UTC"),
    "magnitude": st.column_config.NumberColumn("Magnitudo", format="%.1f"),
    "depth_km": st.column_config.NumberColumn("Kedalaman (km)", format="%.1f"),
    "place": "Lokasi",
    "url": st.column_config.LinkColumn("Detail", display_text="USGS"),
})
st.download_button("Unduh CSV", events.to_csv(index=False).encode("utf-8"), "gempa.csv", "text/csv")

with st.expander("Riwayat load data (audit)"):
    st.dataframe(load_runs(), width="stretch", hide_index=True)
