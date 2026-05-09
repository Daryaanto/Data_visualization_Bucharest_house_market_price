
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Analiza prețurilor imobiliare București",
    layout="wide"
)

st.title("Analiza prețurilor apartamentelor din București")
st.write(
    "Dashboard interactiv pentru vizualizarea prețurilor apartamentelor "
    "în funcție de sector, zonă, număr de camere, suprafață și preț/mp."
)

@st.cache_data
def load_data():
    df = pd.read_csv("bucuresti_apartamente_imobiliare_dataset_extins_v3.csv")

    # păstrăm doar coloanele necesare
    columns_needed = [
        "sector",
        "zone",
        "property_type",
        "rooms",
        "surface_mp",
        "floor",
        "construction_status",
        "price_eur",
        "plus_tva",
        "price_per_m2_eur"
    ]

    df = df[columns_needed]

    # curățare date
    df = df.dropna(subset=["price_eur", "surface_mp", "rooms", "sector", "zone"])
    df = df[df["price_eur"] > 0]
    df = df[df["surface_mp"] > 0]
    df = df[df["rooms"] > 0]

    # recalculare preț/mp
    df["price_per_m2_eur"] = (df["price_eur"] / df["surface_mp"]).round(2)

    # conversii
    df["rooms"] = df["rooms"].astype(int)
    df["sector"] = df["sector"].astype(str)
    df["zone"] = df["zone"].astype(str)

    return df


df = load_data()

st.sidebar.header("Filtre")

sector_options = ["Toate"] + sorted(df["sector"].dropna().unique().tolist())
selected_sector = st.sidebar.selectbox("Alege sectorul", sector_options)

rooms_options = ["Toate"] + sorted(df["rooms"].dropna().unique().tolist())
selected_rooms = st.sidebar.selectbox("Alege numărul de camere", rooms_options)

min_price = int(df["price_eur"].min())
max_price = int(df["price_eur"].max())

selected_price = st.sidebar.slider(
    "Interval preț (€)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price),
    step=10000
)

filtered_df = df.copy()

if selected_sector != "Toate":
    filtered_df = filtered_df[filtered_df["sector"] == selected_sector]

if selected_rooms != "Toate":
    filtered_df = filtered_df[filtered_df["rooms"] == selected_rooms]

filtered_df = filtered_df[
    (filtered_df["price_eur"] >= selected_price[0]) &
    (filtered_df["price_eur"] <= selected_price[1])
]

st.subheader("Date filtrate")
st.write(f"Număr de apartamente afișate: **{len(filtered_df)}**")

if filtered_df.empty:
    st.warning("Nu există apartamente pentru filtrele selectate.")
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Preț mediu", f"{filtered_df['price_eur'].mean():,.0f} €")

with col2:
    st.metric("Preț mediu/mp", f"{filtered_df['price_per_m2_eur'].mean():,.0f} €/mp")

with col3:
    st.metric("Suprafață medie", f"{filtered_df['surface_mp'].mean():.1f} mp")

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Preț/mp pe sector",
    "Preț mediu pe sector",
    "Suprafață vs Preț",
    "Distribuția prețurilor",
    "Preț pe camere"
])

with tab1:
    sector_stats = filtered_df.groupby("sector", as_index=False).agg(
        avg_price_per_m2=("price_per_m2_eur", "mean"),
        number_of_listings=("price_eur", "count")
    )

    fig = px.bar(
        sector_stats.sort_values("avg_price_per_m2", ascending=False),
        x="sector",
        y="avg_price_per_m2",
        text="avg_price_per_m2",
        title="Prețul mediu pe metru pătrat în funcție de sector",
        labels={
            "sector": "Sector",
            "avg_price_per_m2": "Preț mediu/mp (€)"
        }
    )
    fig.update_traces(texttemplate="%{text:.0f}", textposition="outside")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    sector_price = filtered_df.groupby("sector", as_index=False).agg(
        avg_price=("price_eur", "mean"),
        number_of_listings=("price_eur", "count")
    )

    fig = px.bar(
        sector_price.sort_values("avg_price", ascending=False),
        x="sector",
        y="avg_price",
        text="avg_price",
        title="Prețul mediu al apartamentelor în funcție de sector",
        labels={
            "sector": "Sector",
            "avg_price": "Preț mediu (€)"
        }
    )
    fig.update_traces(texttemplate="%{text:.0f}", textposition="outside")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    fig = px.scatter(
        filtered_df,
        x="surface_mp",
        y="price_eur",
        color="sector",
        size="rooms",
        hover_data=["zone", "rooms", "price_per_m2_eur"],
        title="Relația dintre suprafață și preț",
        labels={
            "surface_mp": "Suprafață (mp)",
            "price_eur": "Preț (€)",
            "sector": "Sector",
            "rooms": "Camere"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    fig = px.histogram(
        filtered_df,
        x="price_eur",
        nbins=20,
        title="Distribuția prețurilor apartamentelor",
        labels={
            "price_eur": "Preț (€)"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with tab5:
    rooms_stats = filtered_df.groupby("rooms", as_index=False).agg(
        avg_price=("price_eur", "mean"),
        avg_price_per_m2=("price_per_m2_eur", "mean"),
        number_of_listings=("price_eur", "count")
    )

    fig = px.bar(
        rooms_stats,
        x="rooms",
        y="avg_price",
        text="avg_price",
        title="Prețul mediu în funcție de numărul de camere",
        labels={
            "rooms": "Număr camere",
            "avg_price": "Preț mediu (€)"
        }
    )
    fig.update_traces(texttemplate="%{text:.0f}", textposition="outside")
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Tabel cu datele filtrate")
st.dataframe(filtered_df, use_container_width=True)

csv = filtered_df.to_csv(index=False, encoding="utf-8-sig")
st.download_button(
    label="Descarcă datele filtrate CSV",
    data=csv,
    file_name="date_filtrate_imobiliare.csv",
    mime="text/csv"
)
