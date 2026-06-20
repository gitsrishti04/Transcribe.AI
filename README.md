# 🎥 Transcribe AI

AI-powered video and audio assistant that converts recordings into transcripts, summaries, action items, key decisions, and conversational insights.

## ✨ Features

* 🎙️ Transcribe YouTube videos and local audio/video files
* 🇮🇳 Hindi Speech-to-Text using Sarvam AI
* 🇺🇸 English transcription support
* 🧠 AI-generated summaries
* 📌 Action item extraction
* 🔑 Key decision detection
* ❓ Open question identification
* 🏷️ Automatic title generation
* 💬 Chat with your transcript using RAG (Retrieval-Augmented Generation)

## 🚀 How It Works

1. Upload a file or provide a YouTube URL
2. Audio is extracted and transcribed
3. AI generates:

   * Title
   * Summary
   * Action Items
   * Key Decisions
   * Open Questions
4. A RAG knowledge base is created
5. Ask questions about the content in natural language

## 🛠️ Tech Stack

* Python
* Streamlit
* LangChain
* OpenAI
* Mistral AI
* Sarvam AI (Hindi STT)
* Vector Embeddings
* RAG (Retrieval-Augmented Generation)

## ⚙️ Installation

```bash
git clone https://github.com/gitsrishti04/Transcribe.AI.git
cd Transcribe.AI

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key
SARVAM_API_KEY=your_api_key
MISTRAL_API_KEY=your_api_key
```

## ▶️ Run the Application

### Streamlit UI

```bash
streamlit run app.py
```

### CLI Mode

```bash
python main.py
```

## 🎯 Use Cases

* Meeting Notes
* Lecture Summaries
* Podcast Analysis
* Interview Insights
* Customer Call Reviews
* Content Research

## 👩‍💻 Author

**Srishti Khandelwal**

GitHub: https://github.com/gitsrishti04

⭐ If you found this project useful, consider starring the repository.
