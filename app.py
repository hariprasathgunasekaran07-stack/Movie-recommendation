import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Movie Recommendation Dashboard",
    page_icon="🎬",
    layout="wide"
)

df = pd.read_csv(
    "movie_recommendation_dashboard_dataset.csv"
)

st.title("🎬 Movie Recommendation Dashboard")

st.subheader("Movie Analytics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Movies", len(df))
col2.metric("Average Rating", round(df["Rating"].mean(), 2))
col3.metric("Total Votes", f'{df["Votes"].sum():,}')
col4.metric(
    "Average Runtime",
    f'{df["Runtime_Min"].mean():.0f} min'
)

st.divider()

st.header("⭐ Top Rated Movies")

top_movies = df.sort_values(
    "Rating",
    ascending=False
).head(10)

fig = px.bar(
    top_movies,
    x="Rating",
    y="Title",
    orientation="h",
    text="Rating",
    title="Top 10 Rated Movies"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
