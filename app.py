import streamlit as st
import pickle
import pandas as pd
import requests
from sklearn.metrics.pairwise import linear_kernel

API_KEY = "0e23e05b470e8fa46028fa505e9495b1"


# ---------- CACHE TRENDING MOVIES ----------
@st.cache_data(show_spinner=False)
def get_trending_movies():

    url = f"https://api.themoviedb.org/3/trending/movie/day?api_key={API_KEY}"
    response = requests.get(url)
    data = response.json()

    trending = []

    for movie in data.get("results", [])[:10]:

        poster = (
            "https://image.tmdb.org/t/p/w500" + movie["poster_path"]
            if movie.get("poster_path")
            else "https://placehold.co/300x450?text=Poster"
        )

        trending.append((movie["title"], poster))

    return trending


# ---------- MOVIE DETAILS ----------
@st.cache_data(show_spinner=False)
def fetch_movie_data(movie_name):

    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
    response = requests.get(url)
    data = response.json()

    if data.get("results"):

        movie = data["results"][0]

        poster = (
            "https://image.tmdb.org/t/p/w500" + movie["poster_path"]
            if movie.get("poster_path")
            else "https://placehold.co/300x450?text=Poster"
        )

        rating = movie.get("vote_average", "N/A")
        overview = movie.get("overview", "No overview available")
        year = movie["release_date"][:4] if movie.get("release_date") else "N/A"

        trailer = f"https://www.youtube.com/results?search_query={movie_name}+trailer"

        return poster, rating, overview, year, trailer

    return (
        "https://placehold.co/300x450?text=Poster",
        "N/A",
        "No overview available",
        "N/A",
        ""
    )


# ---------- LOAD MODEL ----------
tfidf = pickle.load(open("tfidf.pkl", "rb"))
tfidf_matrix = pickle.load(open("tfidf_matrix.pkl", "rb"))
movies = pickle.load(open("movies.pkl", "rb"))
indices = pickle.load(open("indices.pkl", "rb"))

if isinstance(indices, pd.Series):
    indices = indices.to_dict()


# ---------- RECOMMEND FUNCTION ----------
def recommend(title, n):

    if title not in indices:
        return []

    idx = indices[title]

    cosine_sim = linear_kernel(tfidf_matrix[idx], tfidf_matrix).flatten()

    sim_idx = cosine_sim.argsort()[-(n + 1):][::-1]
    sim_idx = [i for i in sim_idx if i != idx]

    return movies["title"].iloc[sim_idx[:n]].tolist()


# ---------- UI ----------
st.set_page_config(page_title="Netflix Movie Recommender", layout="wide")

st.markdown("""
<style>
body {background:#141414;}
.title{
font-size:60px;
color:#E50914;
text-align:center;
font-weight:bold;
}
.subtitle{
color:white;
text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="title">NETFLIX</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI Movie Recommendation System</p>', unsafe_allow_html=True)

st.divider()

# ---------- TRENDING ----------
st.subheader("🔥 Trending Movies")

trending = get_trending_movies()

cols = st.columns(5)

for col, movie in zip(cols, trending[:5]):
    with col:
        st.image(movie[1])
        st.caption(movie[0])

st.divider()

# ---------- SEARCH ----------
movie_list = ["None"] + movies["title"].tolist()

movie_name = st.selectbox("🔎 Search Movie", movie_list)

num_recommendations = st.slider("🎯 Number of Recommendations", 1, 20, 5)

# ---------- BUTTON ----------
if st.button("Recommend 🍿"):

    if movie_name == "None":
        st.warning("Please select a movie")
    else:

        with st.spinner("Finding movies..."):

            results = recommend(movie_name, num_recommendations)

        st.subheader("🎬 Recommended Movies")

        for i in range(0, len(results), 5):

            cols = st.columns(5)

            for col, movie in zip(cols, results[i:i+5]):

                poster, rating, overview, year, trailer = fetch_movie_data(movie)

                with col:

                    st.image(poster)

                    st.markdown(f"**{movie} ({year})**")

                    st.markdown(f"⭐ {rating}")

                    with st.expander("Overview"):
                        st.write(overview)

                    if trailer:
                        st.link_button("▶ Trailer", trailer)