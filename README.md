📖 Multi-LLM Story Writing Assistant

This project is a multi-agent LLM pipeline that generates creative stories using three different models with specialized roles:

📝 Planner (Gemini-Pro) → creates the story outline

✍️ Writer (Groq – LLaMA3/Mixtral) → writes the draft story

✅ Editor (Hugging Face – Mistral) → polishes grammar, flow, and tone

It also comes with a Streamlit UI so you can interact with the agents easily.

🚀 Features

🔹 Input your topic

🔹 Choose genre (Fantasy, Sci-Fi, Comedy, etc.)

🔹 Adjust story length (100–500 words)

🔹 Select editing tone (Simple, Formal, Funny, Emotional)

🔹 View outline → draft → final story in the app

🛠️ Tech Stack

Streamlit
 – for UI

LangChain
 – LLM orchestration

Google Gemini
 – outline planning

Groq
 – story writing (LLaMA3 / Mixtral)

Hugging Face
 – story editing (Mistral)

Python 3.9+

📂 Project Structure
story_agent_bot/
│── app.py          # Main Streamlit app
│── .env            # API keys (not uploaded to GitHub)
│── requirements.txt # Dependencies
│── README.md       # Project documentation

⚙️ Setup & Installation

Clone repo

git clone https://github.com/yourusername/story_agent_bot.git
cd story_agent_bot


Create virtual environment (optional but recommended)

python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows


Install dependencies

pip install -r requirements.txt


Setup API keys
Create a .env file in the project root:

GOOGLE_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_hf_api_key


⚠️ Do not share .env on GitHub (it’s in .gitignore).

Run the app

streamlit run app.py


Open the app at http://localhost:8501


Export stories as PDF/Word

Multi-language support

Deploy online with Streamlit Cloud

🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss your idea.

📜 License

This project is licensed under the MIT License.
