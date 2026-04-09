import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title("Colombia 2026 Poll Dashboard")


@st.cache_data
def load_data():
    df = pd.read_csv("polls_2026.csv")
    df["vote"] = pd.to_numeric(df["vote"], errors="coerce")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


df = load_data()

# Sidebar
st.sidebar.header("Filters")
sources = st.sidebar.multiselect(
    "Source",
    options=df["source"].dropna().unique(),
    default=df["source"].dropna().unique()
)
df_filtered = df[df["source"].isin(sources)]

# Raw data
st.subheader("Raw Data")
st.dataframe(df_filtered, use_container_width=True)

# Promedio por candidato
st.subheader("Average Vote by Candidate")
if "candidate" in df_filtered.columns and "vote" in df_filtered.columns:
    agg = (
        df_filtered
        .groupby("candidate")["vote"]
        .mean()
        .round(1)
        .sort_values(ascending=False)
        .reset_index()
    )
    st.bar_chart(agg.set_index("candidate"))

# Trend — con los datos actuales todos tienen la misma fecha
# se muestra tabla de fecha por fuente
if "date" in df_filtered.columns:
    st.subheader("Trend Over Time")
    trend = (
        df_filtered
        .groupby(["date", "source"])["vote"]
        .mean()
        .round(1)
        .reset_index()
    )
    if trend["date"].nunique() > 1:
        st.line_chart(trend.pivot(index="date", columns="source", values="vote"))
    else:   
        st.dataframe(trend, use_container_width=True)