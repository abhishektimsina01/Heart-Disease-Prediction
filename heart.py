import streamlit as st
import joblib

st.title("Heart disease prediction")

model = joblib.load("heart_disease.pkl")

st.write("fill up the below forms")


