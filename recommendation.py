



def recommend_music(emotion):

    music_recommendations = {

        "happy": {
            "category": "Happy Vibes",
            "description": "Positive and energetic music",
            "emoji": "😊",
            "songs": [
                {
                    "title": "FMA Track 000459",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000459.mp3"
                },
                {
                    "title": "FMA Track 000534",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000534.mp3"
                }
            ]
        },

        "sad": {
            "category": "Peaceful Moments",
            "description": "Relaxing and comforting music",
            "emoji": "😌",
            "songs": [
                {
                    "title": "FMA Track 000540",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000540.mp3"
                }
            ]
        },

        "angry": {
            "category": "Calm Music",
            "description": "Soft and relaxing music",
            "emoji": "🌿",
            "songs": [
                {
                    "title": "FMA Track 000546",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000546.mp3"
                },
                {
                    "title": "FMA Track 000574",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000574.mp3"
                }
            ]
        },

        "fear": {
            "category": "Comfort Music",
            "description": "Gentle and soothing music",
            "emoji": "💙",
            "songs": [
                {
                    "title": "FMA Track 000602",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000602.mp3"
                }
            ]
        },

        "surprise": {
            "category": "Energetic Beats",
            "description": "Fun and exciting music",
            "emoji": "⚡",
            "songs": [
                {
                    "title": "FMA Track 000615",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000615.mp3"
                }
            ]
        },

        "neutral": {
            "category": "Focus Music",
            "description": "Peaceful music for concentration",
            "emoji": "🎧",
            "songs": [
                {
                    "title": "FMA Track 000459",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000459.mp3"
                }
            ]
        },

        "disgust": {
            "category": "Soothing Music",
            "description": "Gentle and relaxing music",
            "emoji": "🌸",
            "songs": [
                {
                    "title": "FMA Track 000540",
                    "artist": "Free Music Archive",
                    "audio": "/static/music/000540.mp3"
                }
            ]
        }
    }

    emotion = emotion.lower().strip()

    return music_recommendations.get(
        emotion,
        music_recommendations["neutral"]
    )
