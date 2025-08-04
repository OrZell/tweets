import pandas as pd

dataframe = pd.read_csv('data/tweets_dataset.csv')

text = dataframe['Text'].tolist()

text = [x.split(' ') for x in text]

f = []

g = {}

for i in range(len(text)):
    f += text[i]

for i in f:
    if i in g:
        g[i] += 1
    else:
        g[i] = 1

g = sorted(g.items(), key= lambda x : x[1], reverse=True)

print(g)