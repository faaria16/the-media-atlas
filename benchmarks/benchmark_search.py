
import csv
import json
import random
import statistics
import time
from collections import Counter
from pathlib import Path

from src.algorithms.linear_search import linear_search_exact
from src.algorithms.binary_search import binary_search_exact
from src.algorithms.hash_search import (
    build_movie_hash_table,
    hash_search_exact
)
from src.algorithms.inverted_index import (
    build_inverted_index,
    inverted_index_search
)


# Configuration
DATA_PATH = Path("data/processed/movies_cleaned.json")
OUTPUT_DIR = Path("benchmarks/results")

DATASET_SIZES = [100, 250, 500, 1000]
REPETITIONS = 20
RANDOM_SEED = 42
KEYWORD_QUERY = "dark knight"


def load_movies():
    """Load the cleaned movie dataset."""

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        for key in ("movies", "results", "data"):
            if key in data and isinstance(data[key], list):
                data = data[key]
                break

    if not isinstance(data, list):
        raise ValueError("Dataset must contain a list of movies.")

    return data


def median_time(function):
    """Measure median execution time in milliseconds."""

    function()  # Warm-up
    times = []

    for _ in range(REPETITIONS):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        times.append((end - start) * 1000)

    return statistics.median(times)


def find_unique_title(movies):
    """Find a title occurring exactly once."""

    counts = Counter(
        movie["title"].strip().lower()
        for movie in movies
    )

    for movie in movies:
        title = movie["title"].strip()

        if counts[title.lower()] == 1:
            return title

    raise ValueError("No unique movie title found.")


def save_csv(path, rows):
    """Save benchmark rows to a CSV file."""

    if not rows:
        return

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def benchmark():
    movies = load_movies()
    rng = random.Random(RANDOM_SEED)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    exact_rows = []
    index_rows = []

    print("=" * 70)
    print("THE MEDIA ATLAS - SEARCH ALGORITHM BENCHMARK")
    print("=" * 70)
    print(f"Available movies: {len(movies)}")
    print(f"Repetitions: {REPETITIONS}")
    print()

    for size in DATASET_SIZES:

        if size > len(movies):
            print(f"Skipping {size}: insufficient movies.")
            continue

        sample = rng.sample(movies, size)
        exact_query = find_unique_title(sample)

        print("-" * 70)
        print(f"DATASET SIZE: {size}")
        print("-" * 70)

        # -----------------------------------------------
        # EXACT-TITLE SEARCH
        # -----------------------------------------------

        # Linear search
        linear_results, linear_comparisons = linear_search_exact(
            sample, exact_query
        )

        linear_time = median_time(
            lambda: linear_search_exact(sample, exact_query)
        )

        # Binary search preprocessing
        sort_time = median_time(
            lambda: sorted(
                sample,
                key=lambda movie: movie["title"].strip().lower()
            )
        )

        sorted_movies = sorted(
            sample,
            key=lambda movie: movie["title"].strip().lower()
        )

        binary_result, binary_comparisons = binary_search_exact(
            sorted_movies, exact_query
        )

        binary_time = median_time(
            lambda: binary_search_exact(sorted_movies, exact_query)
        )

        # Hash table preprocessing
        hash_build_time = median_time(
            lambda: build_movie_hash_table(sample)
        )

        hash_table = build_movie_hash_table(sample)
        hash_results = hash_search_exact(hash_table, exact_query)

        hash_search_time = median_time(
            lambda: hash_search_exact(hash_table, exact_query)
        )

        # Correctness check
        if len(linear_results) != 1:
            raise AssertionError("Unexpected linear search result.")

        if binary_result is None or len(hash_results) != 1:
            raise AssertionError("Binary or hash search failed.")

        if not (
            linear_results[0]["id"]
            == binary_result["id"]
            == hash_results[0]["id"]
        ):
            raise AssertionError("Exact search results do not match.")

        print(f"Exact query: {exact_query}")
        print("Exact search correctness: PASSED")

        exact_rows.extend([
            {
                "dataset_size": size,
                "algorithm": "Linear Search",
                "query": exact_query,
                "median_search_time_ms": linear_time,
                "preprocessing_time_ms": 0,
                "comparisons": linear_comparisons,
                "repetitions": REPETITIONS,
                "correctness": "PASSED"
            },
            {
                "dataset_size": size,
                "algorithm": "Binary Search",
                "query": exact_query,
                "median_search_time_ms": binary_time,
                "preprocessing_time_ms": sort_time,
                "comparisons": binary_comparisons,
                "repetitions": REPETITIONS,
                "correctness": "PASSED"
            },
            {
                "dataset_size": size,
                "algorithm": "Hash Search",
                "query": exact_query,
                "median_search_time_ms": hash_search_time,
                "preprocessing_time_ms": hash_build_time,
                "comparisons": "N/A",
                "repetitions": REPETITIONS,
                "correctness": "PASSED"
            }
        ])

        print()
        print(f"Linear: {linear_time:.4f} ms")
        print(f"Binary: {binary_time:.4f} ms")
        print(f"Hash:   {hash_search_time:.4f} ms")
        print(f"Sorting cost: {sort_time:.4f} ms")
        print(f"Hash build cost: {hash_build_time:.4f} ms")

        # -----------------------------------------------
        # INVERTED INDEX SEARCH
        # -----------------------------------------------

        index_build_time = median_time(
            lambda: build_inverted_index(sample)
        )

        index = build_inverted_index(sample)

        or_results, or_postings = inverted_index_search(
            index, sample, KEYWORD_QUERY, "OR"
        )

        and_results, and_postings = inverted_index_search(
            index, sample, KEYWORD_QUERY, "AND"
        )

        or_time = median_time(
            lambda: inverted_index_search(
                index, sample, KEYWORD_QUERY, "OR"
            )
        )

        and_time = median_time(
            lambda: inverted_index_search(
                index, sample, KEYWORD_QUERY, "AND"
            )
        )

        print()
        print(f"Keyword query: {KEYWORD_QUERY}")
        print(f"Index build cost: {index_build_time:.4f} ms")
        print(f"OR results: {len(or_results)}")
        print(f"AND results: {len(and_results)}")

        index_rows.extend([
            {
                "dataset_size": size,
                "algorithm": "Inverted Index OR",
                "query": KEYWORD_QUERY,
                "median_search_time_ms": or_time,
                "index_build_time_ms": index_build_time,
                "results_found": len(or_results),
                "postings_accessed": or_postings,
                "repetitions": REPETITIONS
            },
            {
                "dataset_size": size,
                "algorithm": "Inverted Index AND",
                "query": KEYWORD_QUERY,
                "median_search_time_ms": and_time,
                "index_build_time_ms": index_build_time,
                "results_found": len(and_results),
                "postings_accessed": and_postings,
                "repetitions": REPETITIONS
            }
        ])

        print()

    # Save both CSV files
    save_csv(
        OUTPUT_DIR / "exact_search_results.csv",
        exact_rows
    )

    save_csv(
        OUTPUT_DIR / "inverted_index_results.csv",
        index_rows
    )

    print("=" * 70)
    print("BENCHMARK RESULTS SAVED")
    print("=" * 70)
    print(OUTPUT_DIR / "exact_search_results.csv")
    print(OUTPUT_DIR / "inverted_index_results.csv")


if __name__ == "__main__":
    benchmark()
