import time
import streamlit as st

st.title("QuickRead")

wpm = st.slider(
    "Words per minute (WPM)",
    min_value=200,
    max_value=800,
    value=480,
    step=10
)

delay = 60 / wpm

user_text = st.text_area(
    "Paste your text here, Command Enter to continue:",
    height=200
)

if user_text:
    words = user_text.split()
    word_box = st.empty()

    for w in words:
        word_box.markdown(f"## {w}")
        time.sleep(delay)