# 🕉 Bhagavad Gita AI Assistant (RAG + Gemini + LangChain)

An AI-powered spiritual assistant that answers life-related questions using the timeless wisdom of the **Bhagavad Gita**. The application leverages **Retrieval-Augmented Generation (RAG)** to retrieve relevant verses from a vector database and uses **Google Gemini** to generate clear, contextual, and easy-to-understand responses.

Built with **Python, LangChain, FAISS, Sentence Transformers, Google Gemini, and Gradio**.

---

# 📌 Features

- 🕉 Ask spiritual and life-related questions based on the Bhagavad Gita
- 🔍 Semantic search using FAISS Vector Database
- 🧠 Sentence Transformer embeddings for intelligent retrieval
- 🤖 Google Gemini powered response generation
- 💬 Modern conversational chat interface using Gradio
- 📝 Structured AI responses with:
  - Understanding
  - Explanation
  - Practical Takeaway
  - Verse References
- 🧠 Short-term conversation memory (last two interactions)
- ⚡ Fast retrieval with locally stored FAISS index
- 📂 CSV-based Bhagavad Gita verse dataset

---

# 🏗 Project Architecture

```
                   User Question
                         │
                         ▼
                 Gradio Web Interface
                         │
                         ▼
                BhagavadGitaChatbot
                         │
                         ▼
             Semantic Search (Retriever)
                         │
                         ▼
            FAISS Vector Database
                         │
                         ▼
            Relevant Bhagavad Gita Verses
                         │
                         ▼
          Prompt Engineering + Chat History
                         │
                         ▼
               Google Gemini LLM
                         │
                         ▼
                Structured AI Response
```

---

# 🚀 Tech Stack

### Programming

- Python

### AI / LLM

- Google Gemini
- LangChain

### Vector Database

- FAISS

### Embeddings

- Sentence Transformers

### Frontend

- Gradio

### Data Processing

- Pandas

### Document Processing

- CSV Dataset

---

# 📂 Project Structure

```
Bhagavad-Gita-AI-Assistant/
│
├── app.py
├── screenshots/
│   ├── full_ui.png
│   ├── home.png
│   ├── karma_response.png
│   └── followup_response.png
│   └── footer.png
│ 
├── chatbot.py
├── retriever.py
├── llm.py
├── prompts.py
├── embeddings.py
├── vectorstore.py
├── config.py
├── requirements.txt
│
├── data/
│   └── bhagavad_gita.csv
│
├── storage/
│   └── faiss_index/
│
└── README.md
```

---

# ⚙ How It Works

### 1. Load Dataset

The Bhagavad Gita verses are loaded from a structured CSV dataset.

↓

### 2. Generate Embeddings

Each verse is converted into vector embeddings using Sentence Transformers.

↓

### 3. Store in FAISS

Embeddings are stored inside a FAISS vector database for efficient semantic search.

↓

### 4. User Query

The user asks a spiritual or life-related question.

↓

### 5. Semantic Retrieval

The retriever finds the most relevant Bhagavad Gita verses.

↓

### 6. Prompt Engineering

Retrieved verses and recent conversation history are combined into a structured prompt.

↓

### 7. Gemini Response

Google Gemini generates an easy-to-understand response grounded in the retrieved verses.

---

# 💡 Example Questions

- What is Karma?
- How can I control anger?
- What is Dharma?
- How should I perform my duty?
- How can I overcome fear?
- How do I deal with attachment?
- How can I stay calm during difficult situations?
- What is the purpose of life according to the Bhagavad Gita?

---

# 🖥 User Interface

The application provides a clean and interactive chat interface built using Gradio where users can:

- Ask questions naturally
- Continue conversations
- Receive structured responses
- Clear chat history
- Explore Bhagavad Gita teachings interactively

---

# 📚 What I Learned

This project helped me gain practical experience with:

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Databases (FAISS)
- Prompt Engineering
- Google Gemini API
- LangChain
- Sentence Transformers
- Conversational AI
- Gradio Web Applications
- AI Project Architecture

---

# 🔮 Future Improvements

- Multi-language support
- Voice-based interaction
- History-aware retrieval
- Hybrid Search (Keyword + Semantic)
- Multiple spiritual texts support
- Docker deployment
- Cloud deployment (Azure/AWS)
- User authentication

---

# ▶ Installation

```bash
git clone https://github.com/your-username/Bhagavad-Gita-AI-Assistant.git

cd Bhagavad-Gita-AI-Assistant

pip install -r requirements.txt

python app.py
```

---

# 📸 Screenshots

![Bhagavad Gita AI Assistant](screenshots/full_ui.png.jpeg)

---

# 🤝 Contributing

Contributions, suggestions, and improvements are always welcome.

Feel free to fork this repository and submit a pull request.

---

# 📄 License

This project is intended for educational and learning purposes.

---

# 👨‍💻 Author

**Himanshu Tomar**

AI • Data Science • Data Engineering • Python

If you found this project useful, consider giving it a ⭐ on GitHub.
