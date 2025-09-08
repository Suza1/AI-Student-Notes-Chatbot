# 📘 AI Student Notes Chatbot (RAG + Tutor Fallback)

## 📖 Overview
This project is an **AI-powered Student Notes Chatbot** that indexes your uploaded notes (TXT, DOCX, PDF) and generates **exam-style answers strictly from them**.  
If the answer is not found in your notes, the chatbot switches to **Tutor Mode** and responds using general knowledge.  

---

## ✨ Features
- 📂 Upload notes in **TXT, DOCX, PDF** format  
- 🔎 **RAG (Retrieval Augmented Generation)** strict search from notes  
- 🧑‍🏫 **Tutor fallback mode** when notes don’t contain the answer  
- 🎛️ Choose **answer style** (Concise, Medium, Detailed)  
- ⚡ Multiple models supported (Flan-T5, Tiny GPT-2, etc.)  
- ✅ Displays **sources from your notes** along with answers  

---

## 🛠️ Tech Stack
- [Streamlit](https://streamlit.io/) – User Interface  
- [LangChain](https://www.langchain.com/) – RAG pipeline  
- [FAISS](https://faiss.ai/) – Vector database  
- [HuggingFace Transformers](https://huggingface.co/) – LLMs & embeddings  
- [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) – Embedding model  

---

## ⚙️ Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Suza1/AI-Student-Notes-Chatbot.git
   cd AI-Student-Notes-Chatbot
2. Create a virtual environment & install dependencies:
   
   pip install -r requirements.txt
   
   pip install streamlit langchain langchain-community transformers torch sentence-transformers faiss-cpu PyPDF2 python-docx

4. Add your HuggingFace API key (get a free key here):

   export HUGGINGFACEHUB_API_TOKEN=your_token_here   # Mac/Linux
   
   setx HUGGINGFACEHUB_API_TOKEN "your_token_here"   # Windows (CMD)   

4. Run the Streamlit app:

   streamlit run app.py

   📂 Usage

   Upload your notes (TXT, DOCX, PDF).

   Select your preferred answer style & model.

   Ask any question related to your notes or outside.

   Get structured, exam-style answers with cited sources.

   🚀 Future Improvements

   Support for multiple PDFs at once

   Integration with OpenAI / Llama models

   Improved formula rendering with LaTeX

   🤝 Contributing

    Contributions are welcome!
   
    Feel free to open an issue or submit a pull request with improvements.

   📜 License

   This project is licensed under the MIT License.
