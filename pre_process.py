import pandas as pd 
import numpy as np
def pre_process():
    df = pd.read_csv(r'env\movies.csv')
    genre = (df.loc[:,'genres'].values)
    genre_list=[]
    for i in genre:
        i=i.split('|')
        genre_list.append(i)
    df['Action'] = [1 if 'Action' in i else 0 for i in genre_list]
    df['Romance'] = [1 if 'Romance' in i else 0 for i in genre_list]
    df['Crime'] = [1 if 'Crime' in i else 0 for i in genre_list]
    df['Documentary'] = [1 if 'Documentary' in i else 0 for i in genre_list]
    df['Comedy'] = [1 if 'Comedy' in i else 0 for i in genre_list]
    df['Drama'] = [1 if 'Drama' in i else 0 for i in genre_list]
    df['Horror'] = [1 if 'Horror' in i else 0 for i in genre_list]
    df['Thriller'] = [1 if 'Thriller' in i else 0 for i in genre_list]
    df['Children'] = [1 if 'Children' in i else 0 for i in genre_list]
    df['Fantasy'] = [1 if 'Fantasy' in i else 0 for i in genre_list]
    df['Animation'] = [1 if 'Animation' in i else 0 for i in genre_list]
    df['Sci-Fi'] = [1 if 'Sci-Fi' in i else 0 for i in genre_list]
    df['Mystery'] = [1 if 'Mystery' in i else 0 for i in genre_list]
    df['War']= [1 if 'War' in i else 0 for i in genre_list]
    return df



