
import pandas as pd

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


# area=np.array([50,55,60,65,70,80,90,100,120])
# price=np.array([150000,165000,180000,195000,210000,220000,230000,240000,280000])
# # a=np.cov(area,price,bias=True)[0,1]/np.var(area)
# # b=np.mean(price)-a*np.mean(area)
# # print(a)
# # print(b)

# # pred=a*area+b

# # print(pred)