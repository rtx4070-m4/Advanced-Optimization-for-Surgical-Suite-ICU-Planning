
import streamlit as st
from src.data_preprocessing import load_data
from src.milp_model import build_model
from src.optimization_solver import solve

st.title("Hospital Optimization Dashboard")

or_cap = st.slider("OR Capacity", 1, 10, 5)
icu_cap = st.slider("ICU Beds", 1, 20, 10)

if st.button("Run Optimization"):
    df = load_data()
    model, x = build_model(df, or_cap, icu_cap)
    solve(model)
    st.success("Optimization Completed")
