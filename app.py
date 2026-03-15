import requests
import streamlit as st
import pickle

st.set_page_config(page_title="Movie Recommender", layout="wide")
def fetch_poster(movie_id):
    response =requests.get("https://api.themoviedb.org/3/movie/{}?api_key=5e9c871dedf5493134cf28fb83337fbe".format(movie_id))
    data = response.json()
    print(data)
    return "https://image.tmdb.org/t/p/w500/"+data['poster_path']
# Function is used to get 5 recommend movie name
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)),
                        reverse=True,
                        key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movie_list:
        movie_id =movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]]['title'])
        # Fetch the Movie Poster from the API
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies,recommended_movies_posters


# Load the pkl file
movies = pickle.load(open('movies.pkl', 'rb'))   # keep as dataframe
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    'How Would you like to recommend?',
    movies['title'].values
)

# Show the recommend 5 movied
if st.button('Recommend'):
    names,posters = recommend(selected_movie_name)

    col1, col2, col3,col4,col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])


