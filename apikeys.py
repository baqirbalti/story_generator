
import streamlit as st
import os
from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
from langchain_google_genai import ChatGoogleGenerativeAI  # pyright: ignore[reportMissingImports]
from langchain_groq import ChatGroq  # pyright: ignore[reportMissingImports]
from langchain_huggingface import HuggingFaceEndpoint  # pyright: ignore[reportMissingImports]


# ========== 1. Set API Keys ==========
load_dotenv()  # this reads from .env file

# Environment variables (auto-loaded from .env)
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv("HUGGINGFACEHUB_API_TOKEN")


# ========== 2. Define LLMs ==========
# Planner → Gemini (free daily quota)
planner_llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest")

# Writer → Groq (fast, free, uses LLaMA or Mixtral)
writer_llm = ChatGroq(model="llama-3.1-8b-instant") # Updated to a currently supported Groq-native model

# Editor → Hugging Face (choose lightweight model)
editor_llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest") # Changed to use Gemini for stability

# ========== 3. Story Functions ==========
def plan_story(topic, genre):
    prompt = f"Create a short outline for a {genre} story about: {topic}. Include characters, setting, and conflict."
    return planner_llm.predict(prompt)

def write_story(outline, length):
    prompt = f"Write a short story ({length} words) based on this outline:\n{outline}"
    return writer_llm.predict(prompt)

def edit_story(story, tone):
    prompt = f"Improve this story's grammar, flow, and style, with a {tone} tone, but keep it short and simple:\n{story}"
    return editor_llm.predict(prompt)

# ========== 4. Run Full Pipeline ==========
topic = "A space dog exploring Mars"
genre = "Sci-Fi" # Added genre for the example call
outline = plan_story(topic, genre)
print("Outline:\n", outline)

story = write_story(outline, 200) # Pass 200 for the example call
print("\nDraft Story:\n", story)

final_story = edit_story(story, "formal") # Pass "formal" for the example call
print("\nFinal Edited Story:\n", final_story)
