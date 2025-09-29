import streamlit as st
import pickle
import pandas as pd
import requests

st.markdown(
    """
    <style>
    /* Change the entire background color */
    body {
        background-color: #101118; /* Example: Light blue */
    }

    /* Style the main content area */
    .stApp {
        background-color: #f0f8ff; /* Match the body color or use a different one */
        background-image: url('https://via.placeholder.com/1920x1080'); /* Add background image (optional) */
        background-size: cover; /* Ensure the image covers the entire area */
        background-repeat: no-repeat; /* Prevent tiling */
        background-attachment: fixed; /* Make the image fixed when scrolling */
    }
    </style>
    """,
    unsafe_allow_html=True
)


def fetch_poster(movie_id):
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=2689d6f4095ee74422274828f20eabe2'
    response = requests.get(url)
    data = response.json()
    if 'poster_path' in data and data['poster_path']:
        return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    else:
        return "https://via.placeholder.com/500x750?text=No+Poster+Available"

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances=similarity[movie_index]
    movies_list= sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies= []
    recommended_movies_posters = []

    for i in movies_list:
        movie_id=movies.iloc[i[0]].movie_id
        #fetch poster from api
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies,recommended_movies_posters




movies_dict=pickle.load(open('movie_dict.pkl','rb'))
movies=pd.DataFrame(movies_dict)

similarity=pickle.load(open('similarity.pkl','rb'))


st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'what?',
    movies['title'].values
)

if st.button('Recommend'):
    names,posters=recommend(selected_movie_name)

    col1,col2,col3,col4,col5=st.columns(5)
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