import streamlit as st
from utils import explore_topic

st.title("Welcome to StudyGuide AI")

st.write(
    "StudyGuide AI helps users explore educational topics in a structured way."
)

topic = st.text_input(
    "Enter a topic you want to learn about (e.g., Cybersecurity, Economics, Astrology):"
)

if topic:
    result = explore_topic(topic)

    st.subheader("📖Description")
    st.write(result["definition"])

    st.subheader("🧠Key Points")
    for points in result["aspects"]:
        st.write("•", points)

    st.subheader("🌍Applications")
    for app in result["applications"]:
        st.write("•", app)