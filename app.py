
import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="CineMatch | Movie Discovery",
    page_icon="🎬",
    layout="wide"
)

# Movie database
movies = [
        
{
    "title": "3 Idiots",
    "genre": "Comedy",
    "rating": 8.4,
    "mood": "Motivated",
    "year": 2009,
    "description": "A story of friendship, college life and following your dreams.",
    "poster": "https://image.tmdb.org/t/p/w500/66A9MqXOyVFCssoloscw79z8Tew.jpg",
    "director": "Rajkumar Hirani",
    "cast": "Aamir Khan, R. Madhavan, Sharman Joshi",
    "trailer": "https://www.youtube.com/results?search_query=3+Idiots+official+trailer",
    "imdb": "https://www.imdb.com/title/tt1187043/"
},
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": 8.7,
        "mood": "Curious",
        "year": 2014,
        "description": "An extraordinary journey through space and time.",
        "poster": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"
    },
    {
        "title": "Inception",
        "genre": "Thriller",
        "rating": 8.8,
        "mood": "Curious",
        "year": 2010,
        "description": "A mind-bending adventure inside dreams.",
        "poster": "https://image.tmdb.org/t/p/w500/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg"
    },
    {
        "title": "The Notebook",
        "genre": "Romance",
        "rating": 7.8,
        "mood": "Romantic",
        "year": 2004,
        "description": "A heartfelt story about love and memories.",
        "poster": "https://image.tmdb.org/t/p/w500/rNzQyW4f8B8cQeg7Dgj3n6eT5k9.jpg"
    },
    {
        "title": "Avengers: Endgame",
        "genre": "Action",
        "rating": 8.4,
        "mood": "Excited",
        "year": 2019,
        "description": "Superheroes unite in an unforgettable adventure.",
        "poster": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg"
    },
    {
        "title": "Finding Nemo",
        "genre": "Animation",
        "rating": 8.2,
        "mood": "Happy",
        "year": 2003,
        "description": "A colourful adventure about family and friendship.",
        "poster": "https://image.tmdb.org/t/p/w500/eHuGQ10FUzK1mdOY69wF5pGgEf5.jpg"
    },
    {
        "title": "Zindagi Na Milegi Dobara",
        "genre": "Drama",
        "rating": 8.2,
        "mood": "Happy",
        "year": 2011,
        "description": "Three friends discover adventure and the meaning of life.",
        "poster": "https://image.tmdb.org/t/p/w500/2u7zbn8EudG6kLlBzUYqP8R1f5V.jpg"
    },
    {
        "title": "The Conjuring",
        "genre": "Horror",
        "rating": 7.5,
        "mood": "Thrilled",
        "year": 2013,
        "description": "A supernatural mystery filled with suspense.",
        "poster": "https://image.tmdb.org/t/p/w500/wVYREutTvI2tmxr6ujrHT704wGF.jpg"
    }
]


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #ffffff;
    color: #222222;
}

h1, h2, h3 {
    color: #222222 !important;
}

p, label, .stMarkdown {
    color: #333333;
}

.movie-card {
    background-color: #f5f5f5;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 15px;
}

.movie-title {
    font-size: 20px;
    font-weight: bold;
    color: #222222;
}

.movie-info {
    color: #555555;
    font-size: 14px;
}

section[data-testid="stSidebar"] {
    background-color: #f0f0f0;
}

</style>
""", unsafe_allow_html=True)


# Session state for watchlist
if "watchlist" not in st.session_state:
    st.session_state.watchlist = []

# Header
st.title("🎬 CineMatch")
st.markdown("### Your personal movie discovery destination")
st.write("Discover movies based on your interests, genre and mood.")

st.divider()

# Sidebar navigation
st.sidebar.title("🍿 CineMatch")

menu = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Search Movies",
        "Genre Explorer",
        "Mood Recommendations",
        "Random Movie",
        "My Watchlist"
    ]
)


# Movie card function
def show_movie(movie):
    with st.container(border=True):
        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(movie["poster"], use_container_width=True)

        with col2:
            st.subheader(movie["title"])
            st.write("🎭 Genre:", movie["genre"])
            st.write("⭐ Rating:", movie["rating"], "/10")
            st.write("📅 Year:", movie["year"])
            st.write(movie["description"])

            if movie.get("director"):
                st.write("🎬 Director:", movie["director"])

            if movie.get("cast"):
                st.write("👥 Cast:", movie["cast"])

            if movie.get("trailer"):
                st.markdown(f"[▶️ Watch Trailer]({movie['trailer']})")

            if movie.get("imdb"):
                st.markdown(f"[🌐 IMDb Page]({movie['imdb']})")

            if movie["title"] in st.session_state.watchlist:
                st.caption("✓ Already in your watchlist")
            elif st.button("➕ Add to Watchlist", key="add_" + movie["title"]):
                st.session_state.watchlist.append(movie["title"])
                st.success("Added to watchlist!")
                st.rerun()


# Home
if menu == "Home":

    st.header("🔥 Featured Movies")

    cols = st.columns(2)

    for index, movie in enumerate(movies):
        with cols[index % 2]:
            show_movie(movie)

# Search
elif menu == "Search Movies":

    st.header("🔍 Find Your Movie")

    search = st.text_input("Enter movie title")

    results = [
        movie for movie in movies
        if search.lower() in movie["title"].lower()
    ]

    if search:
        if results:
            for movie in results:
                show_movie(movie)
        else:
            st.warning("No matching movie found.")

    else:
        st.info("Type a movie name to search.")

# Genre explorer
elif menu == "Genre Explorer":

    st.header("🎭 Explore by Genre")

    genres = sorted(set(movie["genre"] for movie in movies))

    selected_genre = st.selectbox(
        "Choose your favourite genre",
        genres
    )

    results = [
        movie for movie in movies
        if movie["genre"] == selected_genre
    ]

    for movie in results:
        show_movie(movie)

# Mood recommendations
elif menu == "Mood Recommendations":

    st.header("😊 What is your mood today?")

    mood = st.selectbox(
        "Select your mood",
        ["Happy", "Romantic", "Motivated", "Curious", "Excited", "Thrilled"]
    )

    if st.button("✨ Find My Movies"):

        results = [
            movie for movie in movies
            if movie["mood"] == mood
        ]

        if results:
            for movie in results:
                show_movie(movie)
        else:
            st.info("No recommendations available.")

# Random movie
elif menu == "Random Movie":

    st.header("🎲 Surprise Me!")

    st.write("Let CineMatch select a movie for you.")

    if st.button("Pick a Movie"):

        movie = random.choice(movies)
        show_movie(movie)

# Watchlist
elif menu == "My Watchlist":

    st.header("❤️ My Watchlist")

    if st.session_state.watchlist:

        for title in st.session_state.watchlist:

            movie = next(
                (m for m in movies if m["title"] == title),
                None
            )

            if movie:
                show_movie(movie)

            if st.button("Remove from Watchlist", key="remove_" + title):
                st.session_state.watchlist.remove(title)
                st.rerun()

    else:
        st.info("Your watchlist is empty. Add some movies!")

# Footer
st.divider()

st.markdown(
    "<center>🎬 CineMatch | Discover. Explore. Enjoy.</center>",
    unsafe_allow_html=True
)
