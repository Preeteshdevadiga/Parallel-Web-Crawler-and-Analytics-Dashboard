import streamlit as st
import pandas as pd

def display_dashboard(data):
    df = pd.DataFrame(data)
    st.title("Parallel Web Crawler Analytics Dashboard")
    st.dataframe(df)
    st.bar_chart(df[['length']])
