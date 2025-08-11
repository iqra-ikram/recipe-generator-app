import streamlit as st
import random

# --- Page config ---
st.set_page_config(page_title="14th August Quiz", page_icon="🇵🇰")

# --- Styling ---
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(180deg, #0f3b1a 0%, #0b2b12 100%);
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }
    h1, h2, h3 {
        color: #a8e6cf;
    }
    </style>
""", unsafe_allow_html=True)

# --- All Questions ---
all_quiz_data = [
    {"question": "Pakistan got independence on?", "options": ["14th August 1947", "23rd March 1940", "15th August 1947"], "answer": "14th August 1947"},
    {"question": "Who was the first Governor-General of Pakistan?", "options": ["Liaquat Ali Khan", "Quaid-e-Azam Muhammad Ali Jinnah", "Allama Iqbal"], "answer": "Quaid-e-Azam Muhammad Ali Jinnah"},
    {"question": "Which city has Minar-e-Pakistan?", "options": ["Karachi", "Lahore", "Islamabad"], "answer": "Lahore"},
    {"question": "The national flag of Pakistan has which two colors?", "options": ["Green & White", "Green & Yellow", "Green & Red"], "answer": "Green & White"},
    {"question": "What is the national language of Pakistan?", "options": ["Punjabi", "Urdu", "Sindhi"], "answer": "Urdu"},
    {"question": "Who wrote Pakistan's national anthem?", "options": ["Hafeez Jullundhri", "Allama Iqbal", "Faiz Ahmed Faiz"], "answer": "Hafeez Jullundhri"},
    {"question": "What is the currency of Pakistan?", "options": ["Rupee", "Taka", "Dollar"], "answer": "Rupee"},
    {"question": "Which is the highest mountain in Pakistan?", "options": ["Nanga Parbat", "K2", "Broad Peak"], "answer": "K2"}
]

# --- Initialize session state ---
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "quiz_over" not in st.session_state:
    st.session_state.quiz_over = False
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = random.sample(all_quiz_data, 5)  # Pick random 5 questions

# --- Header ---
st.title("🇵🇰 14th August Quiz Game 🎉")
st.subheader("Test your knowledge about Pakistan!")

# --- Show question ---
if not st.session_state.quiz_over:
    current_q = st.session_state.quiz_data[st.session_state.q_index]
    st.write(f"**Q{st.session_state.q_index + 1}: {current_q['question']}**")
    user_answer = st.radio("Choose your answer:", current_q["options"], index=None)

    if st.button("Submit"):
        if user_answer:
            if user_answer == current_q["answer"]:
                st.success("✅ Correct!")
                st.session_state.score += 2
            else:
                st.error(f"❌ Wrong! The correct answer is: {current_q['answer']}")
            
            # Move to next question
            st.session_state.q_index += 1

            # End quiz if last question
            if st.session_state.q_index >= len(st.session_state.quiz_data):
                st.session_state.quiz_over = True
        else:
            st.warning("Please select an answer before submitting.")

# --- Show final score ---
if st.session_state.quiz_over:
    st.write("---")
    st.subheader(f"🎯 Your Final Score: {st.session_state.score} / 10")

    if st.session_state.score == 10:
        st.balloons()
        st.success("🎉 Congratulations! You got all answers correct! 🎉")
    else:
        st.info("Keep learning and try again for a perfect score!")

    if st.button("Play Again"):
        st.session_state.score = 0
        st.session_state.q_index = 0
        st.session_state.quiz_over = False
        st.session_state.quiz_data = random.sample(all_quiz_data, 5)  # Shuffle again
