# PDF Assistant (RAG Chatbot)

A conversational AI application that allows users to upload one or more PDF documents and ask questions about their contents. The application uses Retrieval-Augmented Generation (RAG) by combining LangChain, OpenAI embeddings, FAISS vector search, and OpenAI language models to generate context-aware responses based on the uploaded documents.

---

## Features

* Upload multiple PDF documents
* Extract text from PDF files
* Split documents into manageable text chunks
* Generate embeddings using OpenAI Embeddings
* Store document embeddings in a FAISS vector database
* Retrieve relevant document sections for each query
* Generate context-aware answers using OpenAI language models
* Interactive chat interface built with Streamlit
* Maintain conversation history during each session

---

## Technologies Used

* Python
* Streamlit
* LangChain
* OpenAI API
* FAISS
* PyPDF2
* python-dotenv

---

## Project Structure

```text
PDF-Assistant/
│
├── app.py                 # Main Streamlit application
├── htmlTemplates.py       # HTML and CSS templates
├── requirements.txt
├── .env                   # OpenAI API key
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/pdf-assistant.git
cd pdf-assistant
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

### Run the application

```bash
streamlit run app.py
```

The application will open automatically in your web browser.

---

## Usage

1. Launch the application.
2. Upload one or more PDF documents using the sidebar.
3. Click **Process** to extract and index the document contents.
4. Ask questions about the uploaded documents using the chat interface.
5. The application retrieves the most relevant information from the documents and generates context-aware responses.

---

## How It Works

1. PDF documents are uploaded through the Streamlit interface.
2. Text is extracted from each document using PyPDF2.
3. The extracted text is divided into smaller chunks.
4. OpenAI Embeddings convert each chunk into vector representations.
5. The vectors are stored in a FAISS vector database.
6. When a user submits a question, the most relevant text chunks are retrieved.
7. The retrieved context is provided to an OpenAI language model, which generates an answer based on the uploaded documents.

---

## Example Questions

* Summarize this document.
* What are the main findings?
* Explain the methodology used.
* What conclusions does the paper reach?
* List the key points discussed in Chapter 2.

