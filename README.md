# 🎬 Movie Recommender System

A content-based Movie Recommender System built using **Python** and **Streamlit**.
The application recommends similar movies based on the movie selected by the user and displays the movie posters using the **TMDB API**.

---

## Features

* Recommend 5 similar movies instantly
* Fetch movie posters using TMDB API
* Interactive web interface built with Streamlit
* Fast recommendation using cosine similarity

---

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* TMDB API

---

## Project Structure

```
movie-recommender
│
├── app.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/bishowrup/movie-recommender.git
```

Go to the project folder:

```
cd movie-recommender
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the application:

```
streamlit run app.py
```

---

## Demo

Deployed on Heroku.


