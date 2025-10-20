import streamlit as st
import time
import random

st.set_page_config(layout="centered", initial_sidebar_state="collapsed")

# --- Diwali Theme ---
st.title("🪔 Happy Diwali\! 🪔")
st.markdown("### Let's light up the sky with some ✨ scripted fireworks ✨")

# --- Fireworks Configuration ---
FIREWORK_COLORS = ["🌟", "💫", "✨", "💥", "🎆", "🎇"] # Emojis for explosion
ROCKET_EMOJI = "🚀"
SLEEP_TIME_ASCEND = 0.05 # How fast the rocket goes up
SLEEP_TIME_EXPLODE = 0.1 # How long explosion stays (per layer)
NUM_FIREWORKS = 3 # How many fireworks will launch

# --- Function to simulate a single firework ---
def launch_firework(firework_id):
    st.subheader(f"Firework #{firework_id}")

    # Create empty containers for dynamic updates
    rocket_placeholder = st.empty()
    explosion_placeholder = st.empty()

    # 1. Rocket Ascends
    rocket_placeholder.markdown(f"") # Clear any previous content
    for i in range(1, 10): # Simulate rocket ascending
        rocket_placeholder.markdown(f"#{firework_id} {ROCKET_EMOJI} " + " " * (10 - i) + "|" * i)
        time.sleep(SLEEP_TIME_ASCEND)
    rocket_placeholder.empty() # Rocket disappears

    # 2. Explosion
    explosion_color = random.choice(FIREWORK_COLORS)
    explosion_pattern = [
        f"  {explosion_color}  ",
        f" {explosion_color}{explosion_color}{explosion_color} ",
        f"{explosion_color}{explosion_color}{explosion_color}{explosion_color}{explosion_color}",
        f" {explosion_color}{explosion_color}{explosion_color} ",
        f"  {explosion_color}  "
    ]

    # Show explosion expanding and then fading
    for i in range(len(explosion_pattern)):
        current_explosion = "\n".join(explosion_pattern[:i+1])
        explosion_placeholder.markdown(f"<div style='text-align:center;'>{current_explosion}</div>", unsafe_allow_html=True)
        time.sleep(SLEEP_TIME_EXPLODE)

    time.sleep(0.5) # Hold the full explosion for a moment

    # Clear the explosion
    explosion_placeholder.empty()
    st.markdown("---") # Separator for the next firework

# --- Main App Logic ---
if st.button("Launch Diwali Fireworks\! 🎆"):
    st.balloons() # Streamlit's built-in celebratory effect!
    st.write("Get ready for the show...")
    time.sleep(1) # Pause before starting

    for i in range(1, NUM_FIREWORKS + 1):
        launch_firework(i)
        time.sleep(0.5) # Short pause between fireworks

    st.success("🎇 Display complete\! Happy Diwali once again\! 🪔")

st.markdown("""
---
**About this app:**
This simple Streamlit app simulates a fireworks display using dynamic text updates and emojis.
It's a fun way to learn about `st.empty()` for live content manipulation\!
""")