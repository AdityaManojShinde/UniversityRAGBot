import streamlit as st
import logging
from typing import List, Dict, Any
import uuid
import requests
from streamlit.runtime.uploaded_file_manager import UploadedFile

# --- Configuration ---
API_BASE_URL = "http://127.0.0.1:8000"
logger = logging.getLogger(__name__)

# --- API Client Functions ---

def agent_chat(user_message: str) -> str:
    """
    Sends a single user message to the agent and gets the response.
    Manages the session ID from st.session_state.
    """
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    
    session_id = st.session_state.session_id
    
    payload = {
        "session_id": session_id,
        "message": user_message
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/chat", json=payload)
        response.raise_for_status()
        return response.json().get("response", "Error: No response content found.")
        
    except requests.exceptions.RequestException as e:
        error_message = f"Error: Could not connect to the agent. {e}"
        logger.error(error_message)
        return error_message

# CRITICAL: Do NOT add @st.cache_data or any caching decorator here.
# The list needs to be fetched fresh on each run to reflect deletions.
def list_documents() -> List[str]:
    """Fetches the list of ingested documents from the API."""
    try:
        response = requests.get(f"{API_BASE_URL}/documents")
        response.raise_for_status()
        return response.json().get("source_files", [])
    except requests.exceptions.RequestException as e:
        logger.error("Failed to fetch documents: %s", e)
        return []

def upload_files(files: List[UploadedFile]) -> Dict[str, Any]:
    """Uploads a list of files to the RAG pipeline."""
    if not files:
        return {"message": "No files selected."}
        
    api_files = [("files", (file.name, file.getvalue(), file.type)) for file in files]
        
    try:
        response = requests.post(f"{API_BASE_URL}/upload", files=api_files)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error("Failed to upload files: %s", e)
        return {"error": str(e)}

def delete_file(filename: str) -> Dict[str, Any]:
    """Deletes a specific file from the RAG pipeline."""
    try:
        payload = {"filename": filename}
        response = requests.post(f"{API_BASE_URL}/delete", json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error("Failed to delete file %s: %s", filename, e)
        return {"error": str(e)}

def health_check() -> Dict[str, Any]:
    """Checks if the API server is running."""
    try:
        response = requests.get(f"{API_BASE_URL}/")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error("Health check failed: %s", e)
        return {"error": str(e), "status": "failed"}