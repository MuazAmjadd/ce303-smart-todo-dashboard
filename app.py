import json
import streamlit as st
from api_fetcher import fetch_bahawalpur_data

st.set_page_config(page_title="Week 1 Prototype - Smart Todo", layout="wide")
st.title("Week 1 Benchmark: Verified 5th-Sem Timetable, API & Voice Prototype")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Aladhan & Open-Meteo API Test (Bahawalpur)")
    if st.button("Fetch Live Schedule & Weather"):
        result = fetch_bahawalpur_data()
        st.info(f"Data Source Mode: **{result.get('source')}**")
        st.json(result)

with col2:
    st.subheader("2. Streamlit Microphone Input Test (st.audio_input)")
    audio_bytes = st.audio_input("Record a test task command (e.g., 'Add EMT problem set at 7 PM')")
    if audio_bytes is not None:
        st.success(f"Captured {audio_bytes.size} bytes of audio successfully!")
        st.audio(audio_bytes)

st.divider()
st.subheader("3. Verified 5th-Semester Anchor Timetable (Room #21)")
with open("semester5_timetable.json", "r", encoding="utf-8") as f:
    tt = json.load(f)

selected_day = st.selectbox("Select Day to Inspect Structural Anchors", list(tt["schedule"].keys()))
st.table(tt["schedule"][selected_day])
