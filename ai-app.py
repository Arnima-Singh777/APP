# AI Synesthesia Generator - Hackathon MVP
# Author: Your Team
# Description: Converts text input into live emotion-based visual patterns.

import streamlit as st
from textblob import TextBlob
import random

# ---- Page Setup ----
st.set_page_config(page_title="AI Synesthesia Generator", layout="wide")
st.title("🎨 AI Synesthesia Generator")
st.write("Type a sentence and watch your emotions turn into live visual art!")

# ---- Sidebar for Interactive Controls ----
st.sidebar.header("Visualization Controls")
style_option = st.sidebar.selectbox("Select Visualization Style", ["Blocks", "Circles", "Gradient"])
animation_speed = st.sidebar.slider("Animation Speed", 0.1, 1.0, 0.5)
color_theme = st.sidebar.color_picker("Pick Base Color", "#00FF7F")

# ---- Input ----
user_input = st.text_input("Enter your text here:")

# ---- Emotion Detection Function ----
def detect_emotion(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# ---- Emotion to Colors Mapping ----
emotion_colors = {
    "Positive": ["#00FF7F", "#7CFC00", "#32CD32"],
    "Negative": ["#FF4500", "#FF0000", "#8B0000"],
    "Neutral": ["#808080", "#A9A9A9", "#C0C0C0"]
}

# ---- Visualization Function ----
def visualize_emotion(emotion, style, speed, base_color):
    st.write(f"Detected Emotion: **{emotion}**")
    
    for i in range(15):
        color = random.choice(emotion_colors[emotion])
        
        if style == "Blocks":
            st.markdown(
                f"<div style='width:150px;height:150px;background-color:{color}; margin:5px; display:inline-block; border-radius:15px;'></div>",
                unsafe_allow_html=True
            )
        elif style == "Circles":
            st.markdown(
                f"<div style='width:120px;height:120px;background-color:{color}; margin:5px; display:inline-block; border-radius:50%;'></div>",
                unsafe_allow_html=True
            )
        elif style == "Gradient":
            st.markdown(
                f"<div style='width:200px;height:150px;background: linear-gradient(45deg, {base_color}, {color}); margin:5px; display:inline-block; border-radius:15px;'></div>",
                unsafe_allow_html=True
            )

# ---- Run Visualization ----
if user_input:
    emotion = detect_emotion(user_input)
    visualize_emotion(emotion, style_option, animation_speed, color_theme)

st.write("✨ Type different sentences to see new live visualizations!")
