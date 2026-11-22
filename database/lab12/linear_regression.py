import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Жарнама бюджеті (тенге)
X = np.array([
    10000, 20000, 30000, 40000, 50000,
    60000, 70000, 80000, 90000, 100000
]).reshape(-1, 1)

# Сатылған тауарлар саны 
y = np.array([15, 25, 34, 45, 53, 64, 73, 82, 91, 103])

# Деректерді оқыту және тестке бөлу 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Модельді құру және оқыту 
model = LinearRegression()
model.fit(X_train, y_train)

# Тест деректері бойынша болжау 
y_pred = model.predict(X_test)

# Модель параметрлерін шығару 
print("Weight:", model.coef_[0])
print("Bias:", model.intercept_)

# Модель сапасын бағалау 
print("MAE:", mean_absolute_error(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

# Жаңа жарнама бюджеті үшін болжау 
new_budget = np.array([[110000]])
prediction = model.predict(new_budget)

print("Болжамды сатылым саны:", round(prediction[0]))

# График салу 
plt.scatter(X, y, label="Нақты деректер")
plt.plot(X, model.predict(X), color="red", label="Регрессия сызығы")

plt.xlabel("Жарнама бюджеті (тенге)")
plt.ylabel("Сатылған тауарлар саны")
plt.title("Тауар сатылымын болжау")
plt.legend()
plt.show()