import requests
import streamlit as st

API_URL = "http://localhost:8888/generate/text"

st.title("Text Generation Client")

prompt = st.text_area("Prompt", placeholder="Ask me anything, or paste a URL to summarize it...")
temperature = st.slider("Temperature", min_value=0.0, max_value=2.0, value=1.0, step=0.1)

if st.button("Generate", disabled=not prompt.strip()):
    with st.spinner("Generating..."):
        try:
            response = requests.post(
                API_URL,
                json={"prompt": prompt, "temperature": temperature},
                timeout=120,
            )
            response.raise_for_status()
            st.write(response.json()["content"])
        except requests.RequestException as e:
            st.error(f"Request failed: {e}")
