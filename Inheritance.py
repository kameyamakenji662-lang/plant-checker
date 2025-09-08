import streamlit as st
import datetime

st.title("Indoor Plant Care Tracker")

# Database of plants
plants = {
    "Succulent": {"water": "Every 7–10 days", "sunlight": "Bright, indirect light", "fertilizer": "Once a month"},
    "Snake Plant": {"water": "Every 14 days", "sunlight": "Low to medium light", "fertilizer": "Every 2 months"},
    "Peace Lily": {"water": "Every 2–3 days", "sunlight": "Medium, indirect light", "fertilizer": "Once a month"},
    "Fern": {"water": "Every 2 days", "sunlight": "Shady, humid area", "fertilizer": "Once a month"},
    "Aloe Vera": {"water": "Every 7 days", "sunlight": "Bright, indirect light", "fertilizer": "Once a month"}
}

# Step 1: User picks plant
plant_choice = st.selectbox("What type of indoor plant do you have?", list(plants.keys()))

if plant_choice:
    rec = plants[plant_choice]
    st.subheader(f"Care Guide for {plant_choice}")
    st.write(f"Watering: {rec['water']}")
    st.write(f"Sunlight: {rec['sunlight']}")
    st.write(f"Fertilizer: {rec['fertilizer']}")

    # Step 2: User logs today's care
    st.subheader("Log Today’s Care")
    watered = st.checkbox("I watered my plant today")
    sunlight_hours = st.slider("Hours of sunlight today", 0, 12, 4)
    fertilized = st.checkbox("I fertilized my plant today")

    # Step 3: Indicators
    health_status = "Healthy"
    if watered and "Every 14 days" in rec['water']:
        health_status = "Too frequent watering!"
    elif not watered and "Every 2–3 days" in rec['water']:
        health_status = "Might be thirsty!"
    elif sunlight_hours < 2:
        health_status = "Not enough sunlight!"
    elif sunlight_hours > 8:
        health_status = "Too much sunlight!"

    st.subheader("Plant Health Indicator")
    st.write(health_status)

    # Save logs (optional CSV for research)
    if st.button("Save Log"):
        with open("plant_logs.csv", "a") as f:
            f.write(f"{datetime.date.today()},{plant_choice},{watered},{sunlight_hours},{fertilized},{health_status}\n")
        st.success("Log saved!")









