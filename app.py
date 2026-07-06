import streamlit as st
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="Community Decision AI", page_icon="🏙️")

st.title("🏙️ Community Decision AI")
st.write("Upload a CSV file and ask AI questions about your data.")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    question = st.text_input("Ask a question about the dataset")

    if st.button("Analyze"):
        with st.spinner("Analyzing your data..."):

            prompt = f"""
            You are an AI Decision Intelligence Assistant.

            Analyze the following dataset:

            {df.head(100).to_string()}

            User Question:
            {question}

            Respond with:

            1. Direct Answer
            2. Key Insights
            3. Recommendations
            """

            response = model.generate_content(prompt)

            st.success("Analysis Complete!")

            st.write(response.text)