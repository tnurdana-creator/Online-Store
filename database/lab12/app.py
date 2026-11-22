import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

# Жарнама бюджеті бойынша деректер
X = np.array([
    10000, 20000, 30000, 40000, 50000,
    60000, 70000, 80000, 90000, 100000
]).reshape(-1, 1)

# Сатылған тауарлар саны
y = np.array([15, 25, 34, 45, 53, 64, 73, 82, 91, 103])

# Модельді құру және оқыту
model = LinearRegression()
model.fit(X, y)

# Қосымшаның атауы
st.title("Интернет-дүкендегі сатылымды болжау")

# Бағдарламаның сипаттамасы
st.write(
    "Бұл бағдарлама жарнама бюджетіне байланысты "
    "сатылатын тауарлар санын болжайды."
)

# Пайдаланушыдан жарнама бюджетін алу
budget = st.number_input(
    "Жарнама бюджетін енгізіңіз (теңге):",
    min_value=0,
    max_value=200000,
    value=50000,
    step=10000
)

# Болжамды есептеу
if st.button("Сатылымды болжау"):
    prediction = model.predict(np.array([[budget]]))
    sales = max(0, round(prediction[0]))

    # Болжам нәтижесін экранға шығару
    st.success(f"Болжамды сатылым саны: {sales} тауар")