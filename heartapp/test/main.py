import pickle
import os
with open('heart-data.pkl', 'rb') as file:
    model = pickle.load(file)
env=[[52,	1,	0,	125,	212,	0,	1,	168,	0,	1.0,	2,	2,	3]]
print(model.predict(env))