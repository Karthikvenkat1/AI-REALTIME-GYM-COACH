# AI Realtime Gym Coach 💪

An AI-powered real-time fitness coaching application that tracks body movements, counts exercise repetitions, monitors workout performance, and provides voice-based feedback.

## 🚀 Features

- **Real-Time Pose Detection:** Tracks human body movements using MediaPipe.
- **Exercise Recognition:** Supports exercises such as:
  - Biceps Curl
  - Push-ups
  - Squats
  - Lunges
  - Shoulder Press
- **Automatic Rep Counting:** Counts repetitions based on body posture and movement.
- **AI Fitness Coaching:** Provides intelligent workout guidance and feedback.
- **Voice Assistant:** Delivers audio instructions and feedback.
- **Workout Tracking:** Stores exercise performance and workout metrics.
- **Interactive Dashboard:** Built with Streamlit.

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenCV
- MediaPipe
- NumPy
- Pandas
- SQLite
- Text-to-Speech (TTS)
- AI / LLM Integration

## 📁 Project Structure

```text
AI-REALTIME-GYM-COACH/
│
├── core/
├── detectors/
├── ml_models/
├── services/
│   ├── auth/
│   ├── coaching/
│   ├── config/
│   ├── persistence/
│   ├── state/
│   ├── tracking/
│   ├── ui/
│   └── vision/
│
├── static/
├── .streamlit/
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Karthikvenkat1/AI-REALTIME-GYM-COACH.git
```

### 2. Navigate to the project directory

```bash
cd AI-REALTIME-GYM-COACH
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run main.py
```

## 🎯 Project Objective

The main objective of this project is to make fitness training smarter and more accessible through Artificial Intelligence and Computer Vision. It helps users perform exercises with real-time movement tracking, repetition counting, and coaching feedback.

## 👨‍💻 Developer

**Karthik Velaga**

- GitHub: [Karthikvenkat1](https://github.com/Karthikvenkat1)
- LinkedIn: [Velaga Venkata Karthik](https://www.linkedin.com/in/velaga-venkata-karthik-29bb13328/)

---

⭐ If you find this project interesting, consider giving it a star!
