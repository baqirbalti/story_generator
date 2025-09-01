import streamlit as st
from apikeys import plan_story, write_story, edit_story

st.set_page_config(page_title="Multi-LLM Story Assistant", layout="centered")

st.title("📖 Multi-LLM Story Writing Assistant")
st.write("This app uses **Gemini (planner)**, **Groq (writer)**, and **Mistral (editor)** to create stories.")

# User inputs
topic = st.text_input("📝 Enter a topic for your story:", "A space dog exploring Mars")
genre = st.selectbox("🎭 Choose a genre:", ["Fantasy", "Sci-Fi", "Mystery", "Comedy", "Adventure"])
length = st.slider("📏 Story length (words)", min_value=100, max_value=500, step=50, value=200)
tone = st.selectbox("🎨 Editing tone:", ["Simple", "Formal", "Funny", "Emotional"])

if st.button("✨ Generate Story"):
    with st.spinner("Planning the story..."):
        outline = plan_story(topic, genre)
    st.subheader("📑 Outline")
    st.write(outline)

    with st.spinner("Writing the draft..."):
        story = write_story(outline, length)
    st.subheader("✍️ Draft Story")
    st.write(story)

    with st.spinner("Editing the story..."):
        final_story = edit_story(story, tone)
    st.subheader("✅ Final Edited Story")
    st.write(final_story)