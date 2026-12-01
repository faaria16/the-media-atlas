# The Media Atlas

**An Algorithm-Driven Movie Search and Ranking Engine**

The Media Atlas is an academic Analysis of Algorithms project that explores and compares different search and ranking algorithms through an interactive movie search application.

Built using Python, Flask, and data from [The Movie Database (TMDB)](https://www.themoviedb.org/), the project demonstrates how different algorithmic approaches retrieve, organize, and rank movie information.

## Overview

The project focuses on implementing and evaluating multiple search algorithms and examining their performance across datasets of different sizes.

Users can search for movies, select the algorithm used to perform the search, compare matching strategies, and explore ranked results. The application also provides insight into algorithmic operations and performance.

## Dataset

The application uses a locally stored dataset of 100,000 movies collected from TMDB.

- **Release period:** January 1, 1970 – November 30, 2026.
- **Dataset size:** 100,000 unique movies.
- **Collection strategy:** Year-balanced sampling, prioritizing movies by TMDB popularity within each release year.
- **Yearly distribution:** Approximately 1,754–1,755 movies per year across 57 calendar years.
- **Collection filter:** Movies with a runtime of at least 40 minutes, as specified by the TMDB Discover API query.

The dataset is a popularity-ranked sample within each year, not an exhaustive collection of all movies available on TMDB. Movie searches in the application operate on this local dataset rather than querying TMDB live for every search.

## Features

- **Multiple Search Algorithms:** Search movies using Linear Search, Binary Search, Hash Search, and an Inverted Index.
- **Flexible Matching:** Explore exact, partial, OR, and AND matching behavior, depending on the selected algorithm.
- **Movie Ranking:** Rank search results using a relevance-based scoring system that considers title matches, ratings, and popularity.
- **Top-K Ranking:** Retrieve the highest-ranked movies through the recommendation API using a heap-based approach.
- **Interactive Interface:** Browse movie results through an interactive web interface with sorting and detailed movie information.
- **Algorithm Benchmarking:** Measure execution time and memory usage across different dataset sizes.
- **Performance Visualization:** Generate graphs and reports to compare algorithm performance.

## Algorithms Implemented

| Algorithm | Purpose |
|---|---|
| Linear Search | Sequentially searches movie titles and supports partial matching. |
| Binary Search | Efficiently finds exact movie titles in a sorted collection. |
| Hash Search | Uses a hash table for average-case constant-time exact-title lookup. |
| Inverted Index | Retrieves movies through indexed keywords in titles and descriptions. |
| Full Sorting | Ranks all matching movies by their calculated relevance scores. |
| Top-K Heap | Efficiently retrieves the highest-ranked K movies without fully sorting every result. |

## Ranking Methodology

Search results are ranked using a weighted scoring model that considers three factors:

- **Textual Relevance (60%):** Measures how closely the search query matches a movie's title and overview.
- **User Rating (25%):** Considers the movie's TMDB rating.
- **Popularity (15%):** Incorporates the movie's popularity score.

The ranking system combines these factors into a normalized score to determine the ordering of search results.

## Technology Stack

- **Language:** Python
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Data Source:** TMDB API
- **Data Processing:** Pandas
- **Benchmarking and Visualization:** Matplotlib
- **Version Control:** Git and GitHub

## Project Structure

```text
the-media-atlas/
├── app/
│   ├── static/
│   │   ├── images/
│   │   │   └── tmdb_logo.svg
│   │   ├── script.js
│   │   └── style.css
│   ├── templates/
│   │   └── index.html
│   ├── __init__.py
│   ├── data.py
│   └── routes.py
├── benchmarks/
│   ├── results/
│   │   ├── graphs/
│   │   ├── ranking_results.csv
│   │   ├── ranking_large_results.csv
│   │   ├── exact_search_results.csv
│   │   └── inverted_index_results.csv
│   ├── benchmark_ranking.py
│   ├── benchmark_ranking_large.py
│   ├── benchmark_search.py
│   ├── visualize_large_results.py
│   └── visualize_results.py
├── data/
│   ├── processed/              # Generated locally; excluded from Git
│   ├── raw/                    # Generated locally; excluded from Git
│   └── collection/             # Local collection progress; excluded from Git
├── docs/
│   ├── algorithms/
│   │   ├── index.html
│   │   ├── linear-search.html
│   │   ├── binary-search.html
│   │   ├── hash-search.html
│   │   ├── inverted-index.html
│   │   ├── full-sorting.html
│   │   ├── top-k-heap.html
│   │   └── benchmarking.html
│   ├── assets/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   │       └── tmdb_logo.svg
│   ├── pages/
│   │   ├── search.html
│   │   └── about.html
│   └── index.html
├── src/
│   ├── algorithms/
│   │   ├── binary_search.py
│   │   ├── hash_search.py
│   │   ├── inverted_index.py
│   │   ├── linear_search.py
│   │   ├── ranking.py
│   │   └── test_*.py
│   ├── data_collection/
│   │   ├── collect_balanced_dataset.py
│   │   ├── collect_movies.py
│   │   └── test_tmdb.py
│   └── preprocessing/
│       ├── clean_balanced_dataset.py
│       └── clean_movies.py
├── scripts/
│   └── start_app.py
├── start_media_atlas.bat
├── run.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Explore the Live Project Portfolio

Start by visiting the published project portfolio:

**[Visit The Media Atlas](https://faaria16.github.io/the-media-atlas/)**

The portfolio provides an overview of the project, including:

- The four movie search algorithms and their implementations.
- The two ranking algorithms and their approaches.
- Algorithm visualizations and complexity analysis.
- Benchmark results and performance comparisons.
- Project architecture, dataset information, and technologies used.

Explore individual sections:

- [Algorithm Explorer](https://faaria16.github.io/the-media-atlas/algorithms/index.html)
- [About the Project](https://faaria16.github.io/the-media-atlas/pages/about.html)

The portfolio is hosted on GitHub Pages and can be accessed directly through a web browser. No installation or local server is required.

## Run the Movie Search Application

The interactive movie search application is a separate Flask-based application. Unlike the static portfolio, it must run locally on your computer.

### Prerequisites

- Python 3.10 or newer
- Git
- A TMDB account and API Read Access Token (required to generate the movie dataset)

### 1. Clone the Repository

```bash
git clone https://github.com/faaria16/the-media-atlas.git
cd the-media-atlas
```

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Your TMDB API Token

The movie dataset is collected from TMDB.

**A. Obtain a TMDB API Read Access Token**

1. Create an account or sign in at [The Movie Database](https://www.themoviedb.org/).
2. Open your account settings and select **API**.
3. Request API access and complete the application details.
4. Once approved, locate the **API Read Access Token** in your API settings.
5. Copy the Read Access Token, not the API Key.

For further instructions, see the [official TMDB authentication guide](https://developer.themoviedb.org/docs/authentication-application).

**B. Configure your environment**

1. Locate `.env.example` in the project root.
2. Make a copy of the file and name the copy `.env`.
3. Open `.env` in a text editor.
4. Replace the placeholder with your TMDB API Read Access Token.

Your `.env` file should contain:

```env
TMDB_ACCESS_TOKEN=your_actual_token_here
```

Keep your `.env` file private. It is excluded from Git and should never be committed to the repository.

### 5. Generate the Movie Dataset

The cleaned movie dataset is not included in the repository. It must be generated locally before the Flask application can run.

**A. Collect the movie dataset**

Run:

```bash
python -m src.data_collection.collect_balanced_dataset
```

The collection script aims to retrieve a year-balanced sample of 100,000 movies from TMDB, subject to API availability and collection filters. It saves collection progress locally and supports resuming interrupted collections.

Collection may take a considerable amount of time.

**B. Clean the collected dataset**

After collection completes, run:

```bash
python -m src.preprocessing.clean_balanced_dataset
```

The application expects the cleaned dataset at:

```text
data/processed/movies_balanced_cleaned.json
```

### 6. Start the Movie Search Application

Once the cleaned dataset has been generated, start the Flask application.

**Windows:**

Double-click `start_media_atlas.bat` in the project folder.

Alternatively, run:

```bash
python scripts/start_app.py
```

**macOS / Linux:**

With the virtual environment activated, run:

```bash
python scripts/start_app.py
```

The launcher starts the Flask server, checks that the application is ready, and automatically opens it in your default browser.

If the browser does not open automatically, visit:

**http://127.0.0.1:5000**

You can now search for movies, select different search algorithms, explore matching results, and compare ranking approaches.

Keep the terminal window open while using the application. Press `Ctrl+C` in the terminal to stop the server.

**Note:** A TMDB API token is only required when collecting or refreshing the dataset. It is not needed to run the application once the cleaned dataset has been generated.

## Benchmarking

The project includes benchmark scripts for evaluating search and ranking algorithms using execution time, memory consumption, and correctness checks.

### 1. Search Benchmarks

Run the search benchmarks:

```bash
python benchmarks/benchmark_search.py
```

These experiments evaluate Linear Search, Binary Search, Hash Search, and Inverted Index performance using dataset sizes of 100, 250, 500, and 1,000 movies.

The exact-title search algorithms are evaluated using a common exact-match query, while the Inverted Index is evaluated using keyword-based OR and AND queries.

### 2. Ranking Benchmarks

Run the original ranking benchmarks:

```bash
python benchmarks/benchmark_ranking.py
```

These experiments compare Full Sorting and Top-K Min-Heap ranking across dataset sizes of 100, 250, 500, and 1,000 movies.

### 3. Large-Scale Ranking Benchmarks

Run the large-scale ranking experiment:

```bash
python benchmarks/benchmark_ranking_large.py
```

This experiment compares Full Sorting and Top-K Min-Heap ranking across dataset sizes of 1,000, 10,000, 25,000, 50,000, and 100,000 movies, with 10 repetitions per configuration.

The experiment checks whether both algorithms produce identical Top-K results and measures execution time and Python-tracked peak memory allocation.

### Results and Visualizations

Benchmark results are stored in `benchmarks/results/` as CSV files. Performance visualizations are stored in `benchmarks/results/graphs/`.

The large-scale ranking experiment showed that, for a top-10 request on 100,000 movies, Top-K Min-Heap was approximately 8.9% faster than Full Sorting and used approximately 99.89% less Python-tracked peak memory. Both algorithms returned identical top-10 results in all tested configurations.

## Academic Context

This project was developed as part of an Analysis of Algorithms course. Its primary objective is to demonstrate the implementation, theoretical analysis, and empirical comparison of different search and ranking techniques.

The benchmarking process evaluates execution time, memory consumption, and algorithmic behavior across varying dataset sizes.

## Data Attribution

This product uses the TMDB API but is not endorsed or certified by TMDB.

Movie metadata and images are provided by [The Movie Database (TMDB)](https://www.themoviedb.org/).

## Project Status

The Media Atlas is an academic project under active development. Features and documentation may evolve as the application is refined.
