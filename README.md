# Voice-Enabled Smart Schedule & Academic Workload Analytics Dashboard

**Course:** CE-303: Computer Programming in Python  
**Instructor:** Dr. M. Abbas Abbasi  
**Department:** Department of Electronic Engineering, IUB  
**Student:** Muhammad Muaz Amjad (Roll No: F24BETEN1M01001)  

---

## Project Overview
A 100% free, pure-Python interactive web application deployed on Streamlit Community Cloud that eliminates 11th-hour backlog buildup for engineering students. It unifies:
- **Actionable Color-Coded Time-Blocking** with interactive strikethrough checkboxes (fixing static Google Calendar blocks and paywalled TickTick grids).
- **Hands-Free AI Voice-to-Task Parsing** using Streamlit's native browser microphone input (`st.audio_input`) and Regex/NLP extraction.
- **Live Public APIs with Offline Resilience** fetching daily prayer timings (Aladhan API) and weather alerts (Open-Meteo API) for Bahawalpur, cached locally in `schedule_cache.json`.
- **Engineering Workload Analytics & 'What-If' Simulator** powered by Pandas, NumPy, and Matplotlib.
- **Gamification & Consistency Engine** awarding priority-weighted XP, 1.5x on-time execution multipliers, and streak tracking (`user_progress.json`).

---

## Week 1 Deliverables & Benchmark Findings

### 1. Repository & Modular Architecture
- `app.py`: Week 1 Streamlit prototype testing live API retrieval, microphone audio capture, and verified 5th-semester structural anchors.
- `api_fetcher.py`: Live JSON client for Aladhan & Open-Meteo APIs (Bahawalpur: `29.3956° N, 71.6836° E`) with automatic `schedule_cache.json` offline fallback.
- `semester5_timetable.json`: Verified Fall-2026 5th-Semester timetable (Room #21) covering `DSP`, `LCS`, `CE303` (Python), `DLD`, and `EMT` lectures and afternoon labs.
- `sample_messy_tasks.csv`: 350-row synthetic academic dataset intentionally seeded with anomalies (18 duplicate rows, 23 missing timestamps, malformed course IDs, out-of-range times, and corrupted priority tags) for Week 2 Regex/Pandas cleaning.
- Modular stubs prepared for Weeks 2–3: `data_cleaner.py`, `voice_parser.py`, `analytics_engine.py`, `visualizer.py`, and `gamification.py`.

### 2. UI Framework Benchmark: Streamlit vs. Gradio
During Week 1 benchmarking, **Streamlit** was selected over **Gradio** for the following technical reasons:
- **Native Audio Capture (`st.audio_input`):** Built-in browser microphone widget captures clean WAV buffers across desktop and Android browsers without external JavaScript wrappers.
- **Dynamic Checklist State Management:** Streamlit's `st.session_state` and instant widget callbacks handle real-time checkbox strikethroughs, XP point recalculations, and `'What-If'` simulator sliders more naturally than Gradio's static `Interface` blocks.
- **Zero-Cost CI/CD Hosting:** Direct integration with GitHub repositories for free, continuous deployment on Streamlit Community Cloud.

---

## Quick Start (Local Verification)
```bash
pip install -r requirements.txt
streamlit run app.py
```
