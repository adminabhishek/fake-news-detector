import streamlit as st
import requests
import json

# Streamlit page setup
st.set_page_config(page_title="Fake News Detector (Evidence)", page_icon="🕵️", layout="centered")
st.title("Fake News Detector — with Evidence & Sources")

# Input fields
api_url = st.text_input("API URL", value="http://127.0.0.1:8000/check")
text = st.text_area("Paste headline or short article:", height=140)

# Analyze button logic
if st.button("Analyze") and text.strip():
    with st.spinner("Checking live sources and running NLI..."):
        try:
            # Call the backend API
            response = requests.post(api_url, json={"text": text})
            
            if response.status_code == 200:
                data = response.json()
                label = data.get("label", "Unknown")
                rationale = data.get("rationale", "")
                evidence = data.get("evidence", [])

                st.success(f"Prediction: {label}")
                if rationale:
                    st.write(f"**Rationale:** {rationale}")
                if evidence:
                    for idx, ev in enumerate(evidence, 1):
                        st.markdown(f"**Evidence {idx}:** {ev.get('sentence', '')}")
                        st.markdown(f"- URL: [{ev.get('url', '')}]({ev.get('url', '')})")
                        st.markdown(f"- Domain: {ev.get('domain', '')}")
                        st.markdown(f"- NLI: {ev.get('nli', {})}")
                else:
                    st.write("No evidence found.")
            else:
                st.error(f"API Error: {response.status_code} - {response.text}")
        
        except Exception as e:
            st.error(f"Request failed: {e}")
