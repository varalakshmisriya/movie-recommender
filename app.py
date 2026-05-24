import streamlit as st
st.set_page_config(page_title="Netflix Movies", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #141414;
    color: white;
}

.movie-card {
    background-color: #1f1f1f;
    padding: 10px;
    border-radius: 12px;
    margin-bottom: 20px;
    text-align: center;
}

/* FIX BUTTONS */
.stButton > button {
    background-color: white !important;
    color: black !important;
    border-radius: 8px;
    font-weight: bold;
}

.stLinkButton a {
    background-color: white !important;
    color: black !important;
    padding: 6px 12px;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)
# Movie data
movies = {
    "Action": [
        {
            "name": "Mad Max: Fury Road",
             "poster": "https://upload.wikimedia.org/wikipedia/en/6/6e/Mad_Max_Fury_Road.jpg",
            "rating": "8.1",
            "trailer": "https://www.youtube.com/watch?v=hEJnMQG9ev8"
        },
        {
            "name": "John Wick",
            "poster": "https://upload.wikimedia.org/wikipedia/en/9/98/John_Wick_TeaserPoster.jpg",
            "rating": "7.4",
            "trailer": "https://www.youtube.com/watch?v=C0BMx-qxsP4"
        },
        {
            "name": "Avengers: Endgame",
            "poster": "https://m.media-amazon.com/images/I/81ExhpBEbHL.jpg",
            "rating": "8.4",
            "trailer": "https://www.youtube.com/watch?v=TcMBFSGVi1c"
        }
    ],

    "Sci-Fi": [
        {
            "name": "Interstellar",
            "poster": "https://m.media-amazon.com/images/I/91kFYg4fX3L._AC_SL1500_.jpg",
            "rating": "8.7",
            "trailer": "https://www.youtube.com/watch?v=zSWdZVtXT7E"
        },
        {
            "name": "Inception",
            "poster": "https://m.media-amazon.com/images/I/91Rc8cAmnAL._AC_SL1500_.jpg",
            "rating": "8.8",
            "trailer": "https://www.youtube.com/watch?v=YoHD9XEInc0"
        },
        {
            "name": "The Matrix",
            "poster": "https://m.media-amazon.com/images/I/51EG732BV3L.jpg",
            "rating": "8.7",
            "trailer": "https://www.youtube.com/watch?v=vKQi3bBA1y8"
        }
    ],

    "Fantasy": [
        {
            "name": "Harry Potter",
            "poster": "https://m.media-amazon.com/images/I/81YOuOGFCJL.jpg",
            "rating": "7.6",
            "trailer": "https://www.youtube.com/watch?v=VyHV0BRtdxo"
        },
        {
            "name": "The Hobbit",
            "poster": "https://m.media-amazon.com/images/I/91b0C2YNSrL._AC_SL1500_.jpg",
            "rating": "7.8",
            "trailer": "https://www.youtube.com/watch?v=JTSoD4BBCJc"
        },
        {
            "name": "The Lord of the Rings",
            "poster": "https://m.media-amazon.com/images/I/81EBp0vOZZL._AC_SL1500_.jpg",
            "rating": "8.9",
            "trailer": "https://www.youtube.com/watch?v=r5X-hFf6Bwo"
        }
    ]
}
# Page title
st.title("🎬 AI Movie Recommendation System")

genre = st.selectbox("Select a Genre", list(movies.keys()))
if st.button("Recommend Movies"):

    st.subheader(f"Top {genre} Movies")

    cols = st.columns(3)

    for i, movie in enumerate(movies[genre]):

        with cols[i % 3]:

            st.markdown('<div class="movie-card">', unsafe_allow_html=True)

            st.image(movie["poster"], use_container_width=True)

            st.markdown(f"### {movie['name']}")
            st.write(f"⭐ {movie['rating']}")

            st.link_button("🎥 Trailer", movie["trailer"])

            st.markdown('</div>', unsafe_allow_html=True)