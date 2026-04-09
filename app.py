import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableWithMessageHistory, RunnableLambda
from langchain_core.messages import AIMessage
from langchain_community.chat_message_histories import ChatMessageHistory
from htmlTemplates import *

def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        # creates pdf obj with pages
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text = page.extract_text()
    return text

def get_text_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=100,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vectorstore(chunks):
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_texts(texts=chunks, embedding=embeddings)
    return vectorstore

def get_converstaion_chain(vectorstore):
    llm = ChatOpenAI()
    retriever = vectorstore.as_retriever()

    def rag_chain(inputs):
        question = inputs["question"]
        docs = retriever.invoke(question)
        context = "\n\n".join(doc.page_content for doc in docs)

        # context + question
        response = llm.invoke(f"{context}\n\nQuestion: {question}")
        return AIMessage(content=response.content)

    chain = RunnableLambda(rag_chain)
    store = {}

    def get_session_history(session_id:str):
        if session_id not in store:
            store[session_id] = ChatMessageHistory()
        return store[session_id]
    
    conversation_chain = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="history"
    )
    return conversation_chain

def handle_userinput(user_question):
    response = st.session_state.conversation.invoke(
        {'question': user_question},
        config={"configurable": {"session_id": "user1"}}
        )
    
    st.session_state.chat_history.append(("user", str(user_question)))
    st.session_state.chat_history.append(("bot", str(response.content)))

    for role, message in st.session_state.chat_history:
        if role == "user":
            st.write(user_template.replace("{{MSG}}", message), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message), unsafe_allow_html=True)

def main():
    load_dotenv()
    st.set_page_config(page_title="PDF Assistant", page_icon=":books:")

    st.write(css, unsafe_allow_html=True)
    
    # initialising persistent vars
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.header("PDF Assistant :books:")
    user_question = st.text_input("Ask a question about your documents:")
    if user_question:
        handle_userinput(user_question)


    with st.sidebar:
        st.subheader("Your PDF documents")
        pdf_docs = st.file_uploader(
            "Upload your PDF files here", type=["pdf"], accept_multiple_files=True)
        if st.button("Process"):
            with st.spinner("Processing..."):

                # extract text from pdf
                raw_text = get_pdf_text(pdf_docs)

                # perform chunking
                text_chunks = get_text_chunks(raw_text)

                # create vector store
                vectorstore = get_vectorstore(text_chunks)

                # create conversation chain
                st.session_state.conversation = get_converstaion_chain(vectorstore)
            
            st.write("PDF loaded!")


if __name__ == '__main__':
    main()