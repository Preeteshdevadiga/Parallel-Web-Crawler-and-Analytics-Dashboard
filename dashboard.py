import streamlit as st
import pandas as pd

def display_dashboard(data):
    df = pd.DataFrame(data)

    st.title("Parallel Web Crawler Analytics Dashboard")

    # Search feature
    search_query = st.text_input("Search by URL or Title")

    if search_query:
        df = df[
            df["url"].str.contains(search_query, case=False, na=False) |
            df["title"].str.contains(search_query, case=False, na=False)
        ]

    st.dataframe(df)

    st.subheader("Text Length Analysis")
    st.bar_chart(df[['length']])


# Sample test data
sample_data = [
    {"url": "https://google.com", "title": "Google", "length": 1200},
    {"url": "https://github.com", "title": "GitHub", "length": 1800},
    {"url": "https://openai.com", "title": "OpenAI", "length": 1500}
]

display_dashboard(sample_data)