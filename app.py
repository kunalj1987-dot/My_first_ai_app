
import os
import streamlit as st
from groq import Groq

# Easy settings you can change later
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(page_title=APP_TITLE, page_icon="🤖")

st.title(APP_TITLE)
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "Choose a task:",
    ["Summarize", "Translate", "Write"]
)

# Text box
user_text = st.text_area(
    "Enter your text:",
    placeholder="Type or paste your text here...",
    height=150
)

# Go button
if st.button("Go"):
    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif not os.environ.get("GROQ_API_KEY"):
        st.error(
            "The AI key is missing. Please add GROQ_API_KEY "
            "in your Render environment settings."
        )

    else:
        try:
            client = Groq(
                api_key=os.environ.get("GROQ_API_KEY")
            )

            instructions = {
                "Summarize": "Summarize the following text in simple, clear English.",
                "Translate": "Translate the following text into Hindi.",
                "Write": "Write a short, clear and useful piece of writing based on the following text."
            }

            with st.spinner("AI is thinking..."):
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": instructions[task]
                        },
                        {
                            "role": "user",
                            "content": user_text
                        }
                    ]
                )

            answer = response.choices[0].message.content

            st.subheader("AI's Answer")
            st.write(answer)

        except Exception:
            st.error(
                "Sorry, something went wrong. Please try again."
            )
