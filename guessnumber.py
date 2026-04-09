import streamlit as st
import random

st.set_page_config(page_title="Guess Game", page_icon="🎮")

st.title("🎯 Guess A Number Game")

# 🎮 Difficulty Selection
difficulty = st.selectbox(
    "Choose Difficulty Level",
    ["Easy (1–10)", "Medium (1–50)", "Hard (1–100)"]
)

# 🎯 Set range based on difficulty
if difficulty == "Easy (1–10)":
    min_val, max_val, max_attempts = 1, 10, 5
elif difficulty == "Medium (1–50)":
    min_val, max_val, max_attempts = 1, 50, 6
else:
    min_val, max_val, max_attempts = 1, 100, 7

# Initialize session state
if "random_number" not in st.session_state:
    st.session_state.random_number = random.randint(min_val, max_val)
    st.session_state.attempt = 1
    st.session_state.game_over = False
    st.session_state.prev_difficulty = difficulty

# 🔁 Reset if difficulty changes
if st.session_state.prev_difficulty != difficulty:
    st.session_state.random_number = random.randint(min_val, max_val)
    st.session_state.attempt = 1
    st.session_state.game_over = False
    st.session_state.prev_difficulty = difficulty

# User name
name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome {name} 😎")
    st.write(f"🤔 I am thinking of a number between **{min_val} and {max_val}**")

# ❤️ Attempts left
remaining = max_attempts - st.session_state.attempt + 1
st.info(f"❤️ Attempts left: {remaining}")

# 📊 Progress bar
progress = (st.session_state.attempt - 1) / max_attempts
st.progress(progress)

# Guess input
guess = st.number_input(
    "🔢 Enter your guess",
    min_value=min_val,
    max_value=max_val,
    step=1
)

# Submit button
if st.button("🚀 Submit Guess") and not st.session_state.game_over:

    if guess == st.session_state.random_number:
        st.balloons()
        st.success(f"🎉 Congratulations {name}! You got it right!")
        st.write(f"✅ You guessed it in **{st.session_state.attempt} attempts**.")
        st.session_state.game_over = True

    elif guess > st.session_state.random_number:
        st.warning("📉 Too HIGH! Try a smaller number")

    elif guess < st.session_state.random_number:
        st.warning("📈 Too LOW! Try a bigger number")

    st.session_state.attempt += 1

    # ❌ Game Over
    if st.session_state.attempt > max_attempts and not st.session_state.game_over:
        st.error("❌ GAME OVER!")
        st.write(f"💡 The correct number was **{st.session_state.random_number}**")
        st.session_state.game_over = True

# 🔄 Restart button
if st.session_state.game_over:
    if st.button("🔄 Play Again"):
        st.session_state.random_number = random.randint(min_val, max_val)
        st.session_state.attempt = 1
        st.session_state.game_over = False
        st.rerun()