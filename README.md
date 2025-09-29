🎬 Movie Recommender System

This is a content-based Movie Recommendation System built using Python, Streamlit, and The Movie Database (TMDb) API. The app suggests movies similar to a selected movie and displays their posters using TMDb.

🚀 Features

Search and select a movie from the dropdown.

Get 5 movie recommendations based on similarity.

Posters fetched directly from TMDb API.

Clean and simple UI powered by Streamlit.

🛠️ Tech Stack

Python

Streamlit – for the web app interface

Pandas – for handling movie data

Pickle – to load pre-trained similarity data

Requests – to fetch movie posters from TMDb API

🧠 How Bag of Words (BoW) Works in Movie Recommendation
1. What is Bag of Words?

Bag of Words (BoW) is a text representation technique.

Each document (in our case, a movie) is treated as a "bag" of its words.

It doesn’t care about order of words, only frequency or presence.

Example:

Movie 1 (Avatar): "A marine on an alien planet fights for survival."

Movie 2 (Interstellar): "Astronauts travel through space to save humanity."

BoW might represent them as vectors like:

["marine", "alien", "planet", "astronauts", "space", "humanity", ...]
Movie 1 → [1, 1, 1, 0, 0, 0, ...]  
Movie 2 → [0, 0, 0, 1, 1, 1, ...]  

2. How It’s Used in Recommender Systems

Collect metadata for movies

Title, genres, keywords, cast, director, plot description.

Example: "Avatar" → Action, Adventure, James Cameron, Alien planet.

Convert metadata into text

"Action Adventure JamesCameron AlienPlanet SciFi"


Apply BoW / CountVectorizer

Convert text into vectors (numerical representation).

Each movie becomes a vector in a high-dimensional space.

Compute similarity between movies

Use Cosine Similarity (most common).

Measures the angle between two vectors (closer angle → more similar).

Example:

Avatar vector is closest to Aliens vs Predator, Predator, etc.

So these movies are recommended.
