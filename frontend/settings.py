import streamlit as st
from pathlib import Path
import api_call as api

# --- Page Configuration ---
st.set_page_config(
    page_title="Update RAG Knowledge",
    layout="wide"
)


st.title("Settings & Status")
st.header("Ingested Documents")

with st.spinner("Fetching document list..."):
    # API call to get list of documents
    documents = api.list_documents()
    if not documents:
        st.info("No documents have been ingested yet.")
    else:
        # We only want the filename, not the full path, for display
        filenames = [Path(doc).name for doc in documents]
        st.dataframe(filenames, width='stretch', hide_index=True)

# --- Main Page ---
st.title("Update RAG Knowledge Base 🧠")

# Section 1: File Upload
st.header("Upload New Documents")
st.write("Upload one or more PDF or TXT files to add them to the system.")

uploaded_files = st.file_uploader(
    "Choose files",
    accept_multiple_files=True,
    type=['pdf', 'txt'],
    label_visibility="collapsed"
)

if st.button("Upload and Process Files"):
    if uploaded_files:
        with st.spinner("Uploading and processing files... This may take a moment."):
            # API call to upload file
            response = api.upload_files(uploaded_files)
            if "error" in response:
                st.error(f"An error occurred: {response['error']}")
            else:
                st.success("Files processed successfully!")
                st.json(response)
            # Refresh the document list in the sidebar
            st.rerun()
    else:
        st.warning("Please select one or more files to upload.")

st.divider()

# Section 2: Document Deletion
st.header("Manage Documents")
st.write("Select a document to permanently remove it from the RAG system.")

if documents: # Check if the documents list from the sidebar is not empty
    filenames = [Path(doc).name for doc in documents]
    selected_file = st.selectbox("Select a document to delete:", options=filenames)

    if st.button("Delete Selected File", type="primary"):
        with st.spinner(f"Deleting {selected_file}..."):
            response = api.delete_file(selected_file)
            if "error" in response:
                st.error(f"Failed to delete file: {response['error']}")
            else:
                st.success(f"Successfully deleted {selected_file}!")
            # Refresh the page to update the document list
            st.rerun()
else:
    st.info("There are no documents to manage.")