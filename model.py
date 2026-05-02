# building KNN model
from sklearn.neighbors import NearestNeighbors
import pandas as pd
import streamlit as st
import requests
from pre_process import pre_process
df=pre_process()
API_key = 'Enter_your_API_key_here'
url='https://api.themoviedb.org/3/search/movie'
def model():
    st.title('MOVIE RECOMMENDATION SYSTEM (using KNN)')

    x=['Action','Animation', 'Children','Comedy', 'Crime', 'Documentary','Drama', 'Fantasy','Horror','Mystery','Romance','Sci-Fi']
    model= NearestNeighbors(n_neighbors=3, metric='cosine')
    model.fit(df[x])
    movie= st.text_input('Enter Movie Name')
    


    if st.button('Recommend'):
        movie_index=df[df['title'].str.lower()==movie.lower()].index
        if movie_index.empty:
            st.error('Movie not found')
        else:
            movie_index=movie_index[0]
            distance, indices = model.kneighbors([df[x].iloc[movie_index]])
            for i,j in zip(indices[0][1:],distance[0][1:]):
                name,distance = df.iloc[i]['title'], j
                st.write(name)
                name=name.split('(')[0].strip()
                response = requests.get(url, params={'api_key': API_key,'query':name})
                data = response.json()
                poster = data['results'][0]['poster_path']
                poster = 'https://image.tmdb.org/t/p/w500' + poster 
                st.image(poster)
                
model()