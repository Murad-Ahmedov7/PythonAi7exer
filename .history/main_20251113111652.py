
import pandas as pd
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score


df=pd.read_excel('youtube_data.xlsx')
# print(df)
# print(df.head())
# print(df.describe())
# print(df[['Likes', 'Comments', 'Views']].corr())


print(df)
# y = a*X + b

Likes=df['Likes']
Comments=df['Comments']
Views=df['Views']



# # Slope(emsal)
# a = Likes.cov(Views) / Likes.var()

# # Intercept
# b = Views.mean() - a * Likes.mean()

# print("Slope (a):", a)
# print("Intercept (b):", b)


# pred=a*Likes+b

# print(pred)


# Slope(emsal)
# a2=Comments.cov(Views)/Comments.var()

# # Intercept
# b2 = Views.mean() - a2 * Comments.mean()

# print("Slope (a2):", a2)
# print("Intercept (b2):", b2)

# pred2=a2*Comments+b2

# print(pred2)




#Gradient Descent

