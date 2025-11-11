
# 🤖 Financial Document Intelligence Agent  
### ADE + Bedrock + FAISS + Streamlit

This project implements an **Agentic AI workflow** that extracts, indexes, and analyzes financial documents (PDFs).  
It combines **LandingAI ADE** for structured extraction, **AWS Bedrock** for embeddings and LLM reasoning, and **FAISS** for vector search — all wrapped in an interactive **Streamlit** interface.

---

## 🚀 Features
- 📄 **ADE (Agentic Document Extraction)** — Extracts fields, values, and insights from financial PDFs.  
- 🧮 **FAISS Vector Indexing** — Enables efficient similarity search across extracted text.  
- 🤖 **LLM Reasoning (AWS Bedrock)** — Uses *Claude 3 Sonnet* for financial Q&A and summaries.   
- 🌐 **Streamlit UI** — Simple and intuitive user interface.  
- ⚡ **uv Environment** — Fast, modern Python environment management.

---

## 🧰 Tech Stack

| Component | Description |
|------------|--------------|
| **Streamlit** | Front-end web UI |
| **LandingAI ADE** | PDF extraction engine |
| **AWS Bedrock** | Embeddings and LLM models |
| **FAISS** | Vector similarity search |
| **uv** | Python dependency manager |

---

## 📁 Project Structure
financial-doc-agent/
├── main.py # Main Streamlit app
├── README.md # Project documentation
├── pyproject.toml # uv project configuration


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/financial-doc-agent.git
cd financial-doc-agent
```

### 2️⃣ Install uv (if not installed)
```bash
pip install uv
```

### 3️⃣ Create environment and install dependencies
```bash
uv init  # Creates pyproject.toml if missing
uv add streamlit langchain langgraph landingai langchain-community faiss-cpu boto3
```

---

#### 🔑 Environment Variables

Before running, set these environment variables (or add them as Kaggle secrets):

LANDINGAI_API_KEY	    API key for LandingAI ADE
AWS_ACCESS_KEY_ID	    AWS key for Bedrock access
AWS_SECRET_ACCESS_KEY	AWS secret key
AWS_DEFAULT_REGION      AWS Default Region

```bash
export LANDINGAI_API_KEY="your_landingai_key"
export AWS_ACCESS_KEY_ID="your_aws_key"
export AWS_SECRET_ACCESS_KEY="your_aws_secret"
export AWS_DEFAULT_REGION="your_aws_default_region"
```

# ▶️ Run the App
```bash
uv run streamlit run .\main.py    
```


# 💬 How to Use

Upload one or more financial PDF documents.
Enter your query, e.g. “Summarize total spend by category.” or “Find vendors with high invoice amounts.”

## Click Run Your Query 🚀.

### View:
🧠 LLM-generated summary/answer

Now you can ask any query related to uploaded document or multiple documents.

To upload documents again Click on "📤 Upload Documents Again" button

---
# 🧑‍💻 Author

Surendra Singh
🏆 Built for Financial AI Hackathon
(ADE + Bedrock + FAISS + Streamlit)

📜 License

MIT License © 2025 Surendra Singh