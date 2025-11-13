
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

# Y_pred = m * area + b

# Başlanğıc dəyərlər (təsadüfi seçilmiş əmsallar)

m=0
b=0


# # Proqnoz (Y_pred = təxmin edilən qiymətlər)
# Y_pred = m * area + b
# print(Y_pred)   # ilkin proqnozlar

# Hyperparametrlər

L=0.0001 # learning rate (öyrənmə sürəti)
epochs=1000
n=len(Likes)

# Gradient descent dövrü

for i in range (epochs):


# Hər 100 iteration-da error-u yazdır.


# # Verilənlər (X = sahə, Y = qiymət)
# area = np.array([50, 55, 60, 65, 70, 80, 90, 100, 120])
# price = np.array([150000, 165000, 180000, 195000, 210000, 220000, 230000, 240000, 280000])

# # Başlanğıc dəyərlər (təsadüfi seçilmiş əmsallar)
# m = 1300     # xəttin meyli (slope)
# b = 80000    # y-kəsişmə nöqtəsi (intercept)

# # Proqnoz (Y_pred = təxmin edilən qiymətlər)
# Y_pred = m * area + b
# print(Y_pred)   # ilkin proqnozlar

# # Hyperparametrlər
# L = 0.0001      # learning rate (öyrənmə sürəti)
# epochs = 40000  # təkrarlama sayı
# n = len(area)   # nümunələrin sayı

# # Gradient descent dövrü
# for i in range(epochs):
#     # Mövcud modelə görə proqnoz
#     Y_pred = m * area + b

#     # Gradientlərin hesablanması
#     # D_m və D_b - xəta funksiyasının törəmələri (slope və intercept üçün)
#     D_m = (-2/n) * sum(area * (price - Y_pred))  # m üzrə dəyişmə
#     D_b = (-2/n) * sum(price - Y_pred)           # b üzrə dəyişmə

#     # Əmsalların yenilənməsi
#     m = m - L * D_m
#     b = b - L * D_b

# # Nəticə əmsallar (m və b)
# print("Öyrənilmiş m:", m)
# print("Öyrənilmiş b:", b)

# # Modelin keyfiyyət göstəriciləri
# mae = mean_absolute_error(price, Y_pred)  # orta mütləq xəta
# mse = mean_squared_error(price, Y_pred)   # orta kvadrat xəta
# r2 = r2_score(price, Y_pred)              # R^2 skor (modelin uyğunluğu)

# print("================")
# print("MAE:", mae)
# print("MSE:", mse)
# print("R2 Score:", r2)