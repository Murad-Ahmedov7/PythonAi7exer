
import pandas as pd

df=pd.read_excel('youtube_data.xlsx')
# print(df)
# print(df.head())
# print(df.describe())
print(df[['Likes', 'Comments', 'Views']].corr())



# y = a*X + b

print(likes=df['Likes'])