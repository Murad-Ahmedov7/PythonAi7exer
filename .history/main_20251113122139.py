
import pandas as pd
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import matplotlib.pyplot as plt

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





# m=50
# b=3500

# errors=[]
# Y_pred = m * Likes + b
# print(Y_pred) 


# L=0.000001 
# epochs=1000
# n=len(Likes)


# for i in range (epochs):

#     Y_pred = m * Likes + b

#     D_m = (-2/n) * sum(Likes * (Views - Y_pred))  
#     D_b = (-2/n) * sum(Views - Y_pred)           

#     m = m - L * D_m
#     b = b - L * D_b

#     if i % 100 == 0:
#         mae = mean_absolute_error(Views, Y_pred)  
#         mse = mean_squared_error(Views, Y_pred)   
#         errors.append(mae)

# print("Öyrənilmiş m:", m)
# print("Öyrənilmiş b:", b)


# r2 = r2_score(Views, Y_pred)             

# print("================")
# print("MAE:", mae)
# print("MSE:", mse)
# print("R2 Score:", r2)


# # Qrafik
# plt.plot(range(0,epochs,100), errors, color='teal')
# plt.xlabel('Iteration')
# plt.ylabel('Mean Squared Error')
# plt.title('Gradient Descent: Error vs Iteration')
# plt.show()


# LikesInput=int(input("Like-i daxil edin: "))
# # Slope(emsal)
# a = Likes.cov(Views) / Likes.var()

# # Intercept
# b = Views.mean() - a * Likes.mean()

# print("Slope (a):", a)
# print("Intercept (b):", b)


# # Təxmin
# pred = a * LikesInput + b
# print("Təxmin edilən Views:", pred)