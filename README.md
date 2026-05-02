# 🎬 Movie Recommendation System (KNN + Streamlit + TMDB API) vers.2

## 📌 Overview

This project is an **interactive movie recommendation system** built using **K-Nearest Neighbors (KNN)** and **cosine similarity**.
It recommends movies based on **genre similarity** and displays **movie posters using an external API**.

This version extends the baseline model by adding:

* a **web-based UI using Streamlit**
* **real-time movie posters via TMDB API**

---

## ⚙️ How It Works

1. The dataset contains movies and their genres (e.g., `Action|Comedy|Drama`)
2. Each movie is converted into a **binary genre vector**
3. A **KNN model** is trained using these vectors
4. When a user enters a movie:

   * Similar movies are found using **cosine similarity**
   * Posters are fetched using the **TMDB API**
   * Results are displayed in a web interface

---

## 🧠 Key Concepts Used

* K-Nearest Neighbors (KNN)
* Cosine Similarity
* Feature Engineering (Genre Encoding)
* Streamlit (for UI)
* REST API Integration (TMDB)

---

## 🖥️ Features

* 🎬 Movie recommendations based on genre similarity
* 🌐 Interactive web interface
* 🖼️ Movie posters fetched dynamically via API
* ⚡ Simple and fast user interaction

---

## 📂 Project Structure

```id="xg5q1z"
.
├── pre_process.py   # Data preprocessing and feature engineering
├── app.py           # Streamlit app (model + UI + API integration)
├── env/
│   └── movies.csv   # Dataset
```

---

## ▶️ How to Run

1. Install dependencies:

   ```bash
   pip install pandas scikit-learn streamlit requests
   ```

2. Add your TMDB API key
   Replace in code or use environment variables:

   ```python
   API_key = "your_api_key_here"
   ```

3. Run the app:

   ```bash
   streamlit run app.py
   ```

4. Enter a movie name and click **Recommend**

---

## 💡 Example

* Input: `Toy Story`
* Output:

  * Recommended similar movies
  * Posters displayed alongside results

---

## ⚠️ Limitations

* Requires **exact movie name match**
* Uses **binary genre encoding**
* Does not consider:

  * user preferences
  * ratings
  * popularity
* API may fail for:

  * missing posters
  * unmatched movie titles

---

## 🚀 Future Improvements

* Add **fuzzy search** for better input handling
* Improve recommendation using:

  * ratings
  * collaborative filtering
* Use **weighted or fuzzy genre representation**
* Optimize performance with caching
* Deploy app online

---

## 🎯 Goal

This project demonstrates how to build a **complete ML application**, combining:

* machine learning
* user interface
* external API integration

---

## 📜 License

This project is for learning and educational purposes.
