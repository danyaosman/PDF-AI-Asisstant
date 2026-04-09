import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader


def main():
    load_dotenv()
    st.set_page_config(page_title="PDF Assistant", page_icon=":books:")

    st.header("PDF Assistant :books:")

    st.text_input("Ask a question about your documents:")
    
    with st.sidebar:
        st.subheader("Your PDF documents")
        pdf_docs = st.file_uploader(
            "Upload your PDF files here", type=["pdf"], accept_multiple_files=True)
        if st.button("Process"):
            with st.spinner("Processing..."):



if __name__ == '__main__':
    main()