import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Setup data sederhana untuk model cepat
@st.cache_data
def load_and_train():
    df = pd.read_csv('train.csv')
    X = df.drop('price_range', axis=1)
    y = df['price_range']
    model = RandomForestClassifier().fit(X, y)
    return model

model = load_and_train()

st.title("🚀 Mobile Price Classifier")
st.write("Prediksi kategori harga berdasarkan spesifikasi.")

# Input sesuai fitur dataset
ram = st.number_input("RAM (MB)", 256, 4000, 1024)
battery = st.number_input("Battery (mAh)", 500, 2000, 1000)
px_h = st.number_input("Pixel Height", 0, 2000, 500)
px_w = st.number_input("Pixel Width", 500, 2000, 1000)

if st.button("Cek Kategori Harga"):
    # Buat array input (isi fitur lain dengan rata-rata agar tidak error)
    input_data = np.array([[battery, 0, 1.5, 1, 5, 1, 16, 0.5, 150, 4, 10, px_h, px_w, ram, 10, 5, 10, 1, 1, 1]])
    prediction = model.predict(input_data)
    
    mapping = {0: "Low Cost", 1: "Medium Cost", 2: "High Cost", 3: "Very High Cost"}
    st.success(f"Hasil Klasifikasi: {mapping[prediction[0]]}")