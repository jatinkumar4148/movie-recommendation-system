# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** built using **Python, NLP, Scikit-learn, Streamlit, and the TMDB API**. The application recommends movies similar to the one selected by the user and displays their posters through the TMDB API.

---

# 📌 Overview

Finding a movie to watch from thousands of available options can be overwhelming. This project solves that problem by recommending movies based on their content, such as genres, keywords, cast, crew, and overview.

The recommendation engine uses **Natural Language Processing (NLP)** and **Cosine Similarity** to identify movies with similar characteristics.

---

# ✨ Features

* 🎥 Recommend similar movies
* 🖼️ Display movie posters using TMDB API
* 🔍 Easy-to-use Streamlit interface
* ⚡ Fast recommendation generation
* 📚 Content-based filtering approach

---

# 🛠️ Tech Stack

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* NLTK
* Pickle
* Requests

### Framework

* Streamlit

### API

* TMDB API

---

# 📂 Dataset

**Dataset:** TMDB 5000 Movie Dataset

The dataset contains:

* Movie Title
* Genres
* Keywords
* Cast
* Crew
* Overview

---

# ⚙️ How It Works

1. Load the movie dataset.
2. Clean and preprocess the data.
3. Merge important columns into a single **tags** column.
4. Apply NLP preprocessing.
5. Convert text into numerical vectors using **TF-IDF** (or **CountVectorizer**, depending on your implementation).
6. Calculate similarity using **Cosine Similarity**.
7. When a user selects a movie, recommend the **Top 5 most similar movies**.
8. Fetch and display movie posters using the TMDB API.

---

# 📊 Project Workflow

```text
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Feature Engineering
   │
   ▼
Create Tags
   │
   ▼
TF-IDF / CountVectorizer
   │
   ▼
Cosine Similarity
   │
   ▼
Recommendation Engine
   │
   ▼
Streamlit Web App
```

---

# 🚀 Installation

## Clone the repository

```bash
git clone https://github.com/your-username/movie-recommendation-system.git
```

## Move into the project folder

```bash
cd movie-recommendation-system
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the application

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── movie_list.pkl
├── similarity.pkl
├── movies.pkl
├── requirements.txt
├── README.md
├── notebook.ipynb
└── assets/
```

---

# 🎯 Future Improvements

* Hybrid Recommendation System
* Personalized recommendations using user history
* User authentication
* Movie ratings and reviews
* Genre and language filters
* Deep Learning-based recommendation engine

---

# 📸 Demo

1. Select a movie from the dropdown.
2. Click **Recommend**.
3. View the top 5 similar movies with posters.

---

# 📚 Concepts Used

* Content-Based Filtering
* Natural Language Processing (NLP)
* TF-IDF / CountVectorizer
* Cosine Similarity
* Feature Engineering
* Text Vectorization

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Jatin Gound**

B.Tech (CSE - AI & ML)

Aspiring Data Analyst | Machine Learning Enthusiast | AI Engineer

GitHub: https://github.com/jatinkumar4148

