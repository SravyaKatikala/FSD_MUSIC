from flask import Flask, render_template, request
from model.predict import predict_emotion, recommend_songs
import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sravya@1",   # ← change this
    database="emotion_music"
)

cursor = db.cursor()
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


from model.predict import predict_emotion, recommend_songs
@app.route("/predict", methods=["POST"])
def predict():
    user_text = request.form["text"]

    emotion = predict_emotion(user_text)
    songs = recommend_songs(emotion)

    # Convert songs list to string for DB
    songs_str = ", ".join([s["song"] for s in songs])

    query = "INSERT INTO history (user_text, emotion, songs) VALUES (%s, %s, %s)"
    values = (user_text, emotion, songs_str)

    cursor.execute(query, values)
    db.commit()

    return render_template("result.html",
                           emotion=emotion,
                           songs=songs)

@app.route("/history")
def history():

    query = "SELECT user_text, emotion, songs, created_at FROM history ORDER BY id DESC"
    cursor.execute(query)

    data = cursor.fetchall()

    return render_template("history.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)