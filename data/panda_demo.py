import pandas as pd

df = pd.read_csv('stud_mark.csv')
df['Average'] = df[['Science', 'English', 'Maths']].mean(axis=1)