import pickle
import pandas as pd

# Load ML model
model = pickle.load(open("model/model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

# Load songs dataset
songs_df = pd.read_csv("songs.csv")


# 🔹 Emotion Prediction
def predict_emotion(text):
    text_vec = vectorizer.transform([text])
    return model.predict(text_vec)[0]


# 🔹 Song Recommendation (using dataset)
def recommend_songs(emotion):

    if emotion == "happy":
        filtered = songs_df[songs_df["valence"] > 0.7]

    elif emotion == "sad":
        filtered = songs_df[songs_df["valence"] < 0.3]

    elif emotion == "angry":
        filtered = songs_df[songs_df["energy"] > 0.7]

    elif emotion == "romantic":
        filtered = songs_df[songs_df["valence"] > 0.5]

    else:
        filtered = songs_df

    # Get random 10 songs
    filtered = filtered.sample(10)

    results = []

    for _, row in filtered.iterrows():
        song = row["track_name"]
        artist = row["artist_name"]

        youtube_link = f"https://www.youtube.com/results?search_query={song}+{artist}"

        results.append({
            "song": song,
            "artist": artist,
            "youtube": youtube_link
        })

    return results