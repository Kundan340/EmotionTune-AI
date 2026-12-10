# 🎵 EmotionTune AI
### Emotion Detection and Music Recommendation System

EmotionTune AI is an AI-powered web application that estimates facial emotions from a camera image and recommends music based on the detected emotion.

## 🚀 Features

- User registration and login
- Secure password hashing
- Session-based authentication
- Facial emotion detection using DeepFace
- OpenCV integration
- Emotion-based music recommendations
- Interactive web interface
- SQLite database for user accounts

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| DeepFace | Facial emotion analysis |
| OpenCV | Image processing |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| SQLite | User database |
| FMA | Music dataset source |

## ⚙️ How It Works

1. The user registers or logs into the application.
2. The user enables the camera.
3. The application captures an image.
4. DeepFace analyzes the facial expression.
5. The detected emotion is sent to the recommendation module.
6. The system selects music based on the emotion category.
7. The user can listen to the recommended tracks.

## 🏗️ Project Structure

```text
EmotionTune-AI/
│
├── app.py
├── emotion.py
├── recommendation.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
│
├── static/
│   ├── style.css
│   ├── script.js
│   └── music/
│
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kundan340/EmotionTune-AI.git
```

### 2. Open the project folder

```bash
cd EmotionTune-AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🧠 Emotion Detection

The project uses DeepFace to analyze facial expressions and estimate a dominant emotion.

The recommendation module maps detected emotion categories to music collections. These mappings are project-defined recommendations, not emotion labels supplied by the FMA dataset.

## 🎧 Music Dataset

Music recommendations use audio files sourced from the Free Music Archive (FMA).

The audio files are not included in this GitHub repository. Add appropriately licensed audio files to `static/music/` using the filenames expected by `recommendation.py`.

Check the license of each audio track before redistributing or publishing it.

## 🔐 Security

- Passwords are stored using password hashing.
- SQLite queries use parameterized statements.
- Session-based authentication protects application routes.
- Configure a strong secret key through the `SECRET_KEY` environment variable before deployment.

## 👨‍💻 Developer

**Kundan Kumar**

B.Tech – Computer Science and Engineering

Cambridge Institute of Technology, Ranchi

GitHub: https://github.com/Kundan340

---

⭐ If you find this project interesting, feel free to explore the repository!
