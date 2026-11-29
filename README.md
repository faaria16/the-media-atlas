# The Media Atlas

**An Algorithm-Driven Movie Search and Recommendation Engine**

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

the-media-atlas/
│
├── app/
│   ├── static/
│   │   ├── script.js
│   │   └── style.css
│   ├── templates/
│   │   └── index.html
│   ├── __init__.py
│   ├── data.py
│   └── routes.py
│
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
│
├── data/
│   ├── processed/
│   │   ├── movies_cleaned.json
│   │   └── movies_balanced_cleaned.json
│   └── raw/
│       ├── movies.json
│       └── movies_balanced.json
│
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
│
├── run.py
├── requirements.txt
└── README.md


## Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git

A TMDB API access token is required only if you intend to collect or refresh the movie dataset. It is not required to run the application with the provided cleaned dataset.

### 1. Clone the repository

```bash
git clone https://github.com/faaria16/the-media-atlas.git
cd the-media-atlas
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables (Optional)

If you intend to use the TMDB data collection scripts, create a `.env` file in the project root:

```env
TMDB_ACCESS_TOKEN=your_tmdb_access_token
```

Never commit your actual API token. The application can run without this file when the cleaned dataset is available.

### 5. Run the application

```bash
python run.py
```

Open the application at:

http://127.0.0.1:5000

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

The large-scale ranking experiment demonstrates how the Top-K Min-Heap approach performs compared with Full Sorting as the dataset grows.

## Academic Context

This project was developed as part of an Analysis of Algorithms course. Its primary objective is to demonstrate the implementation, theoretical analysis, and empirical comparison of different search and ranking techniques.

The benchmarking process evaluates execution time, memory consumption, and algorithmic behavior across varying dataset sizes.

## Data Attribution

This product uses the TMDB API but is not endorsed or certified by TMDB.

Movie metadata and images are provided by [The Movie Database (TMDB)](https://www.themoviedb.org/).

## Project Status

The Media Atlas is an academic project under active development. Features and documentation may evolve as the application is refined.
