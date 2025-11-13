
import pandas as pd

df=pd.read_excel('youtube_data.xlsx')
# print(df)
# print(df.head())
# print(df.describe())
# print(df[['Likes', 'Comments', 'Views']].corr())



# y = a*X + b

Likes=df['Likes']
Comments=df['Comments']
Views=df['Views']
print(Likes)
print(Comments)
print(Views)