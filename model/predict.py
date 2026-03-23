def predict_emotion(text):

    text = text.lower()

    if "happy" in text or "excited" in text or "great" in text:
        return "happy"

    elif "sad" in text or "lonely" in text or "depressed" in text:
        return "sad"

    elif "angry" in text or "mad" in text or "frustrated" in text:
        return "angry"

    elif "love" in text or "romantic" in text:
        return "romantic"

    else:
        return "neutral"


def recommend_songs(emotion):

    songs = {
        "happy": [
            {"song": "Happy", "artist": "Pharrell Williams"},
            {"song": "Uptown Funk", "artist": "Bruno Mars"},
            {"song": "Can't Stop the Feeling", "artist": "Justin Timberlake"}
        ],

        "sad": [
            {"song": "Fix You", "artist": "Coldplay"},
            {"song": "Let Her Go", "artist": "Passenger"},
            {"song": "Someone Like You", "artist": "Adele"}
        ],

        "angry": [
            {"song": "Believer", "artist": "Imagine Dragons"},
            {"song": "Stronger", "artist": "Kanye West"},
            {"song": "Numb", "artist": "Linkin Park"}
        ],

        "romantic": [
            {"song": "Perfect", "artist": "Ed Sheeran"},
            {"song": "All of Me", "artist": "John Legend"},
            {"song": "Thinking Out Loud", "artist": "Ed Sheeran"}
        ],

        "neutral": [
            {"song": "Blinding Lights", "artist": "The Weeknd"},
            {"song": "Levitating", "artist": "Dua Lipa"}
        ]
    }

    results = []

    for item in songs.get(emotion, []):
        youtube_link = f"https://www.youtube.com/results?search_query={item['song']}+{item['artist']}"

        results.append({
            "song": item["song"],
            "artist": item["artist"],
            "youtube": youtube_link
        })

    return results