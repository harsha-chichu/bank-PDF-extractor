import streamlit as st
import vertexai
from google.oauth2 import service_account

# Load credentials from Streamlit secrets
creds_dict = st.secrets["gcp_service_account"]

# Create credentials object
credentials = service_account.Credentials.from_service_account_info(dict(creds_dict))

# Init Vertex AI
vertexai.init(project=creds_dict["project_id"], location="us-central1", credentials=credentials)

# Example usage
from vertexai.preview.generative_models import GenerativeModel
model = GenerativeModel("gemini-2.5-flash-lite")

def ask_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text

st.write(ask_gemini("What is the capital of France?"))
