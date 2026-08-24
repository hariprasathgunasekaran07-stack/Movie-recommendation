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
top = df.sort_values(
    "Rating",
    ascending=False
).head(10)

fig_top_rated = px.bar(
    top,
    x="Rating",
    y="Title",
    orientation="h",
    text="Rating",
    title="⭐ Top 10 Rated Movies"
)
fig_top_rated.show()

language_count = df["Language"].value_counts()

fig_language = px.pie(
    values=language_count.values,
    names=language_count.index,
    title="🌎 Movies by Language",
    hole=0.4
)
fig_language.show()

year_count = df["Release_Year"].value_counts().sort_index()

fig_year = px.line(
    x=year_count.index,
    y=year_count.values,
    markers=True,
    title="📅 Movies Released by Year"
)
fig_year.show()

fig_rating_popularity = px.scatter(
    df,
    x="Rating",
    y="Popularity_Score",
    size="Votes",
    color="Language",
    hover_name="Title",
    title="⭐ Rating vs Popularity"
)
fig_rating_popularity.show()

fig_budget_revenue = px.scatter(
    df,
    x="Budget_Million_USD",
    y="Revenue_Million_USD",
    size="Votes",
    color="Language",
    hover_name="Title",
    title="💰 Budget vs Revenue"
)
fig_budget_revenue.show() 
