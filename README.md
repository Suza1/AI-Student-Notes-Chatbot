# 📘 AI Student Notes Chatbot (RAG + Tutor Fallback)
# 📖 Overview

Preparing for exams or revising from long notes can be stressful 😵. This project solves that problem by providing a personal AI-powered chatbot that works directly with your own study material.

The AI Student Notes Chatbot indexes your uploaded notes (TXT, DOCX, or PDF) and generates exam-style answers strictly from them. This means you can ask questions from your syllabus, and the chatbot will respond using only your uploaded content.

But what if the answer is not in your notes? 🤔
No worries — the chatbot automatically switches to Tutor Mode, where it uses general knowledge to give you the best possible response.

In short, this tool works like a personal AI study assistant, helping students save time, revise effectively, and get structured answers anytime.

# ✨ Features

# 📂 Upload Notes:
  Supports TXT, DOCX, and PDF formats.

# 🔎 RAG (Retrieval Augmented Generation):
  Fetches answers directly from your notes.

# 🧑‍🏫 Tutor Fallback Mode: 
  If your notes don’t have the answer, the chatbot uses general knowledge.

# 🎛️ Custom Answer Styles: 
  Choose between Concise, Medium, or Detailed explanations.

# ⚡ Multiple Models: 
  Works with HuggingFace models like Flan-T5, Tiny GPT-2, etc.

# ✅ Cited Answers: 
  Displays which part of your notes the answer was taken from.

# 🛠️ Tech Stack

Streamlit – For building the interactive user interface.

LangChain – Manages the RAG pipeline and LLM flow.

FAISS – Vector database for efficient note search.

HuggingFace Transformers – Provides LLMs & embeddings.

Sentence-Transformers (all-MiniLM-L6-v2) – Embedding model for semantic search.

# ⚙️ Installation & Setup

Clone the repository

git clone https://github.com/Suza1/AI-Student-Notes-Chatbot.git

cd AI-Student-Notes-Chatbot


Create a virtual environment & install dependencies

pip install -r requirements.txt


Or manually install:

pip install streamlit langchain langchain-community transformers torch sentence-transformers faiss-cpu PyPDF2 python-docx


Add your HuggingFace API key (Get a free key here
)
  
https://huggingface.co/settings/tokens


# Mac/Linux
export HUGGINGFACEHUB_API_TOKEN=your_token_here  

# Windows (CMD)
setx HUGGINGFACEHUB_API_TOKEN "your_token_here"


# Run the Streamlit app

streamlit run app.py

# 📂 Usage

Upload your notes (TXT, DOCX, or PDF).

Select your preferred answer style and model.

Ask any question related to your uploaded notes (or general knowledge).

Get structured, exam-style answers with cited sources.

# 👉 Example Use Case:

Upload your lecture notes on Artificial Intelligence.

Ask: “Explain BFS and DFS with examples”.

The chatbot will search your notes and return a clear, exam-ready answer.

# 🎯 Why This Project is Important

 🎓 For Students: Saves revision time, turns long notes into a Q&A assistant.

 📚 For Teachers: Quickly prepare Q&A sets from lecture material.

 ⚡ For Self-learners: Acts as a personal tutor for new topics.

 🔍 For Anyone: Easy access to information from your own documents.

 This tool is especially useful for exam prep, where structured answers and quick lookups are essential.

# 🚀 Future Improvements

 📂 Support for uploading multiple PDFs at once.

 🤖 Integration with OpenAI and Llama models.

 🧮 Better formula & math rendering with LaTeX.

 🌐 Option to deploy as a web app for students worldwide.

# 🤝 Contributing

Contributions are welcome!

Open an issue for bugs or feature requests.
   
Submit a pull request to suggest improvements.

# 📜 License

This project is licensed under the MIT License – feel free to use and improve it!
