import streamlit as st

# Title
st.title("My First Streamlit App 🚀")

# Text
st.write("Welcome! This is a simple app.")

# User input
name = st.text_input("Enter your name:")

# Button
if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name} 👋")
    else:
        st.warning("Please enter your name")

# Slider
age = st.slider("Select your age:", 0, 100, 25)
st.write(f"Your age is: {age}")