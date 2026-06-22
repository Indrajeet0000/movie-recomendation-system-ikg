import streamlit as st
import pickle
import pandas as pd

# load data
movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


st.title('🎬 Movie Recommendation System InDrA')

selected_movie_name = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)
    
    for movie in recommendations:
        st.write(movie)
# import streamlit as st
# import pickle
# import requests

# # page config
# st.set_page_config(page_title="Movie Recommender", layout="wide")

# # load data
# movies = pickle.load(open('movies.pkl','rb'))
# similarity = pickle.load(open('similarity.pkl','rb'))

# # poster fetch function (TMDB API)
# def fetch_poster(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=YOUR_API_KEY"
#     data = requests.get(url).json()
#     return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

# # recommendation function
# def recommend(movie):
#     index = movies[movies['title'] == movie].index[0]
#     distances = similarity[index]
    
#     movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

#     names = []
#     posters = []
    
#     for i in movie_list:
#         movie_id = movies.iloc[i[0]].movie_id
#         names.append(movies.iloc[i[0]].title)
#         posters.append(fetch_poster(movie_id))
        
#     return names, posters


# # UI Design
# st.markdown("<h1 style='text-align: center; color: red;'>🎬 Movie Recommendation System</h1>")

# selected_movie = st.selectbox(
#     " Choose a Movie",
#     movies['title'].values
# )

# if st.button("Recommend - related movies"):
#     names, posters = recommend(selected_movie)

#     col1, col2, col3, col4, col5 = st.columns(5)

#     with col1:
#         st.image(posters[0])
#         st.caption(names[0])

#     with col2:
#         st.image(posters[1])
#         st.caption(names[1])

#     with col3:
#         st.image(posters[2])
#         st.caption(names[2])

#     with col4:
#         st.image(posters[3])
#         st.caption(names[3])

#     with col5:
#         st.image(posters[4])
#         st.caption(names[4])