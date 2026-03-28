import os
import streamlit as st
import time
import asyncio

# 1. Setup for Python 3.14 asyncio compatibility
try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

# LangChain ecosystem imports
from langchain_openai import OpenAI, OpenAIEmbeddings
from langchain.chains import RetrievalQAWithSourcesChain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

# 2. Load and Verify API Key
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

st.title("AI News Research Tool 📈")

if not api_key:
    st.error("🚨 .env file not found or OPENAI_API_KEY is empty!")
    st.stop()
else:
    # Sidebar status indicator
    st.sidebar.success("🔑 Key loaded...")

# 3. Sidebar UI for URLs
st.sidebar.title("News Article URLs")
urls = []
for i in range(3):
    url = st.sidebar.text_input(f"URL {i + 1}")
    urls.append(url)

process_url_clicked = st.sidebar.button("Process URLs")
folder_path = "faiss_index"  # Local folder for FAISS

# 4. Processing Logic (The "Process URLs" Button)
if process_url_clicked:
    valid_urls = [u.strip() for u in urls if u.strip()]
    if not valid_urls:
        st.sidebar.error("Please enter at least one URL.")
    else:
        # Load data from the web
        loader = UnstructuredURLLoader(urls=valid_urls)
        loading_status = st.empty()
        loading_status.text("Data Loading... Started... ✅")
        data = loader.load()

        # Split data into manageable chunks
        text_splitter = RecursiveCharacterTextSplitter(
            separators=['\n\n', '\n', '.', ','],
            chunk_size=1000
        )
        loading_status.text("Text Splitting... Started... ✅")
        docs = text_splitter.split_documents(data)

        # Create Embeddings and FAISS index
        loading_status.text("Building Vector Store (OpenAI API call)... ⏳")
        embeddings = OpenAIEmbeddings()

        # Build the vector store
        vectorstore_openai = FAISS.from_documents(docs, embeddings)
        loading_status.text("Embedding Vector Built! ✅")
        time.sleep(1)

        # Native FAISS saving (Fixes the Pickle RLock error)
        vectorstore_openai.save_local(folder_path)
        loading_status.text("Index saved locally. Ready for questions!")

# 5. Question & Answer Logic
query = st.text_input("Question: ")
if query:
    if os.path.exists(folder_path):
        # Native FAISS loading
        embeddings = OpenAIEmbeddings()
        vectorstore = FAISS.load_local(
            folder_path,
            embeddings,
            allow_dangerous_deserialization=True  # Required for loading local files
        )

        # Use gpt-3.5-turbo-instruct for best compatibility with the OpenAI class
        llm = OpenAI(model_name="gpt-3.5-turbo-instruct", temperature=0.9, max_tokens=500)

        chain = RetrievalQAWithSourcesChain.from_llm(
            llm=llm,
            retriever=vectorstore.as_retriever()
        )

        with st.spinner("Searching articles..."):
            result = chain.invoke({"question": query})

        st.header("Answer")
        st.write(result["answer"])

        # Display sources
        sources = result.get("sources", "")
        if sources:
            st.subheader("Sources:")
            for source in sources.split("\n"):
                if source.strip():
                    st.write(f"- {source}")
    else:
        st.warning("Please process URLs first to create the knowledge base.")