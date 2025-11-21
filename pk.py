import streamlit as st

st.title("🎮 Simple Quiz Game")

# Score variable (Session State so value refresh par bhi save rahe)
if "score" not in st.session_state:
    st.session_state.score = 0

st.write("*Question:* 2 + 2 = ?")

answer = st.radio(
    "Select your answer:",
    ["1", "2", "3", "4"]
)

if st.button("Submit"):
    if answer == "4":
        st.session_state.score += 1
        st.success("Correct! 🎉 Score +1")
    else:
        st.error("Wrong Answer ❌")

st.write(f"### 🧮 Your Score: {st.session_state.score}")