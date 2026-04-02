# 📈 AI-Powered News Research Tool

An intelligent desktop application that allows users to process multiple news articles simultaneously and perform deep research using Retrieval-Augmented Generation (RAG). Built with **LangChain**, **OpenAI**, and **Streamlit**, this tool automates the process of reading, chunking, and querying complex news data.

---

## 🚀 Features

* **Multi-URL Processing:** Load and parse up to 3 news articles at once.
* **Automated Knowledge Base:** Uses FAISS (Facebook AI Similarity Search) to create a local vector database from the articles.
* **Smart Retrieval:** Employs OpenAI Embeddings to understand the semantic context of your questions.
* **Source Transparency:** Every answer includes the specific URL source it was derived from.
* **Intuitive UI:** A clean, dark-themed Streamlit interface for a seamless research experience.

---

## 🛠️ Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io/)
- **LLM Framework:** [LangChain](https://www.langchain.com/)
- **Model:** OpenAI (GPT-3.5/4)
- **Vector Store:** [FAISS](https://github.com/facebookresearch/faiss)
- **Data Loading:** UnstructuredURLLoader

---

## 📦 Installation & Setup

Follow these steps to get the project running on your local machine:

### 1. Clone the Repository
```bash
git clone [https://github.com/trishab2005/AI-Powered_News_Research_Tool-python.git](https://github.com/trishab2005/AI-Powered_News_Research_Tool-python.git)
cd AI-Powered_News_Research_Tool-python
```
### 2. SetUp Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
### 3. Install dependencies 
```bash
pip install -r requirements.txt
```
### 4. Configure environment variables

```bash
# Create a .env file in the root directory and add your OpenAI API key:
OPENAI_API_KEY=your_api_key_here
```
--
## 🛠️ Usage:

- **Launch the App:**
```bash
streamlit run main.py
```
- **Input URLs: Paste the links of the news articles you want to analyze in the sidebar.**
- **Process: Click the "Process URLs" button to trigger the data loading and embedding generation** 
- **Ask Questions: Type your query in the main search bar (e.g., "What are the economic implications of the AI breakthroughs mentioned?") and get instant, grounded answers.** 

## 👩‍💻 Project Structure :
```bash
├── main.py              # Main Streamlit application
├── requirements.txt     # List of required Python packages
├── .env                 # API Key storage (ignored by git)
├── faiss_store_openai/  # Local directory for saving the vector database index
└── README.md            # Project documentation
```
## Screenshot :
<img width="1440" height="737" alt="Screenshot 2026-03-28 at 6 26 13 PM" src="https://github.com/user-attachments/assets/524c9f34-d2d1-4321-9d18-ef8caea421a6" />
<img width="1440" height="900" alt="Screenshot 2026-04-02 at 6 22 32 PM" src="https://github.com/user-attachments/assets/ca7239bd-d5aa-42a4-bfd4-d3cec6e2c87a" />



