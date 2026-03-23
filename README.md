# 🎧 Mood Music Recommender

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-black.svg)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-green.svg)

> **Turn your mood into music.** A full-stack web application that uses Natural Language Processing (NLP) to analyze your emotional state and recommend the perfect music tracks to match how you feel.

---

## 📖 Table of Contents
- [About the Project](#about-the-project)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Challenges Faced \& Learnings](#challenges-faced--learnings)

---

## 🚀 About the Project
Have you ever struggled to find the right song for exactly how you're feeling? This project attempts to solve that by acting as a bridge between your raw, written emotions and music. By utilizing a Machine Learning model built on **Multinomial Naive Bayes** and **TF-IDF Vectorization**, the app automatically predicts your mood (Happy, Sad, Angry, Calm, etc.) based on a few sentences of text you provide.

Once your emotion is classified, the app curates a list of matching songs and stores your entry in a MySQL database, enabling you to revisit your past emotional states and the music that helped you through them.

### Key Features
- **Emotion Recognition**: Text classification to accurately gauge user sentiment via Scikit-Learn.
- **Smart Song Recommendations**: Dynamically generated song suggestions based on the chosen mood, complete with YouTube/Spotify search links.
- **Persistent History**: A MySQL background database that safely logs every query and recommendation you've ever made.
- **Responsive UI**: A beautiful, modern interface utilizing HTML, CSS, JavaScript, and Bootstrap 5.

---

## 💻 Tech Stack
- **Frontend**: HTML5, Vanilla CSS3, Vanilla JavaScript, Bootstrap 5
- **Backend Framework**: Python (Flask)
- **Machine Learning**: Scikit-Learn (`MultinomialNB`, `TfidfVectorizer`), Pandas, NumPy
- **Database**: MySQL (`mysql-connector-python`)

---

## 📂 Project Structure
```text
project/
 │   app.py                 # Main Flask application routing and DB logic
 │   db.sql                 # MySQL schema and setup script
 │   requirements.txt       # Python dependencies list
 │   emotion_dataset.csv    # Training dataset for the ML model
 │   
 ├───model/                 # ML Models and Prediction Scripts
 │   │   predict.py         # Prediction logic mapping emotions to songs
 │   │   train_model.py     # Script to vectorize text and train Naive Bayes
 │   │   model.pkl          # Compressed ML model (auto-generated)
 │   │   vectorizer.pkl     # Compressed vectorizer (auto-generated)
 │   │   
 ├───static/                # Frontend Assets
 │   ├───css/               
 │   │       style.css      
 │   ├───images/            
 │   │       music.jpg, piano.jpg, vinyl.jpg
 │   └───js/
 │           script.js      # Client-side validation and interactivity
 │           
 └───templates/             # HTML Views
         index.html         # Homepage and mood input form
         result.html        # Classification and recommendations view
         history.html       # View past history fetched from the database
```

---

## 🛠️ Getting Started

Follow these instructions to get a copy of the project running locally on your machine.

### Prerequisites
1. **Python 3.8+** installed.
2. **MySQL Server** installed and running on your local machine. 

### 1. Database Setup
Ensure you have MySQL installed and a user configured (by default, the app expects user `root` with password `Sravya@1`, though you can change this in `app.py`). Use the provided SQL script to create your database:
```bash
mysql -u root -p < db.sql
```

### 2. Install Dependencies
Navigate to the root directory of the project in your terminal and install the required Python libraries:
```bash
pip install -r requirements.txt
```

### 3. Train the Machine Learning Model
Before starting the server, you need to generate the `model.pkl` and `vectorizer.pkl` files by training the Naive Bayes model on your dataset:
```bash
python model/train_model.py
```
*Note: Make sure `emotion_dataset.csv` is present in the root directory.*

### 4. Run the Application
Start the Flask development server:
```bash
python app.py
```
Open your web browser and navigate to `http://127.0.0.1:5000`.

---

## 🧗 Challenges Faced & Learnings

Building this application presented several unique and educational challenges:

1. **Integrating ML into a Web Framework**: Connecting the `scikit-learn` prediction pipeline directly into Flask routes without causing severe latency was challenging. I learned to pre-train the model (`train_model.py`), save it as `.pkl` files using `pickle`, and load them into memory exactly once when `predict.py` initializes, drastically improving response times.
2. **Asset Organization & Flask Mechanics**: Initially, managing CSS, JavaScript, and Image files globally felt chaotic. I learned to properly utilize Flask's `url_for('static', ...)` methodology, completely reorganizing the project into a professional `static/` structural standard (`static/css/`, `static/js/`, `static/images/`).
3. **Database Connectivity**: Designing a clean table schema and dynamically formatting lists of recommended songs safely inside SQL parameters required attention to `mysql.connector` database safety and injection prevention practices. 
4. **NLP Normalization**: Emotion classification requires clean text. Stripping out stopwords from the user input (via `TfidfVectorizer(stop_words="english")`) aggressively increased the reliability and accuracy of the Multinomial Naive Bayes algorithm.
