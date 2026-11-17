
import csv
import json
import random
import statistics
import time
import tracemalloc
import gc
from pathlib import Path

from src.algorithms.ranking import rank_movies, top_k_movies


# Configuration
DATA_PATH = Path("data/processed/movies_cleaned.json")
OUTPUT_PATH = Path("benchmarks/results/ranking_results.csv")

DATASET_SIZES = [100, 250, 500, 1000]
K = 10
REPETITIONS = 20
RANDOM_SEED = 42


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


def measure_time(function, movies, query):
    """Measure median execution time in milliseconds."""

    function(movies, query)  # Warm-up
    times = []

    for _ in range(REPETITIONS):
        start = time.perf_counter()
        function(movies, query)
        end = time.perf_counter()

        times.append((end - start) * 1000)

    return statistics.median(times)


def measure_memory(function, movies, query):
    """Measure peak allocated memory in KB."""

    gc.collect()
    tracemalloc.start()

    function(movies, query)

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return peak / 1024


def get_movie_ids(results):
    return [item["movie"]["id"] for item in results]


def benchmark():
    movies = load_movies()
    rng = random.Random(RANDOM_SEED)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    rows = []

    print("=" * 65)
    print("THE MEDIA ATLAS - RANKING ALGORITHM BENCHMARK")
    print("=" * 65)

    print(f"Total movies: {len(movies)}")
    print(f"Top-K: {K}")
    print(f"Repetitions: {REPETITIONS}")
    print()

    query = "dark knight"

    for size in DATASET_SIZES:

        if size > len(movies):
            print(f"Skipping {size}: insufficient movies.")
            continue

        sample = rng.sample(movies, size)

        print(f"Benchmarking {size} movies...")

        # Correctness check
        sorted_results = rank_movies(sample, query)
        heap_results = top_k_movies(sample, query, K)

        sorted_ids = get_movie_ids(sorted_results[:K])
        heap_ids = get_movie_ids(heap_results)

        if sorted_ids != heap_ids:
            raise AssertionError(
                f"Ranking results differ for dataset size {size}."
            )

        print("Correctness: PASSED")

        # Execution time
        sorting_time = measure_time(rank_movies, sample, query)

        heap_time = measure_time(
            lambda data, q: top_k_movies(data, q, K),
            sample,
            query
        )

        # Memory usage
        sorting_memory = measure_memory(rank_movies, sample, query)

        heap_memory = measure_memory(
            lambda data, q: top_k_movies(data, q, K),
            sample,
            query
        )

        rows.append({
            "dataset_size": size,
            "algorithm": "Full Sorting",
            "median_time_ms": sorting_time,
            "peak_memory_kb": sorting_memory,
            "top_k": K,
            "repetitions": REPETITIONS,
            "correctness": "PASSED"
        })

        rows.append({
            "dataset_size": size,
            "algorithm": "Top-K Min-Heap",
            "median_time_ms": heap_time,
            "peak_memory_kb": heap_memory,
            "top_k": K,
            "repetitions": REPETITIONS,
            "correctness": "PASSED"
        })

        print(f"Full Sorting: {sorting_time:.4f} ms, "
              f"{sorting_memory:.2f} KB")

        print(f"Top-K Heap:   {heap_time:.4f} ms, "
              f"{heap_memory:.2f} KB")
        print()

    # Save results
    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("=" * 65)
    print(f"Results saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    benchmark()
