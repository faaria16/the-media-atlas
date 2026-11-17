
import csv
from pathlib import Path

import matplotlib.pyplot as plt


# File locations
RESULTS_DIR = Path("benchmarks/results")
GRAPHS_DIR = RESULTS_DIR / "graphs"

GRAPHS_DIR.mkdir(parents=True, exist_ok=True)


def read_csv(filename):
    """Read a CSV file and return its rows."""

    path = RESULTS_DIR / filename

    with open(path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_graph(filename):
    """Save the current graph."""

    plt.tight_layout()
    plt.savefig(GRAPHS_DIR / filename, dpi=300)
    plt.close()

    print(f"Saved: {GRAPHS_DIR / filename}")


def plot_ranking_time():
    rows = read_csv("ranking_results.csv")

    algorithms = ["Full Sorting", "Top-K Min-Heap"]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        times = [float(row["median_time_ms"]) for row in selected]

        plt.plot(sizes, times, marker="o", label=algorithm)

    plt.title("Ranking Algorithm Execution Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Execution Time (ms)")
    plt.legend()
    plt.grid(True)

    save_graph("ranking_execution_time.png")


def plot_ranking_memory():
    rows = read_csv("ranking_results.csv")

    algorithms = ["Full Sorting", "Top-K Min-Heap"]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        memory = [float(row["peak_memory_kb"]) for row in selected]

        plt.plot(sizes, memory, marker="o", label=algorithm)

    plt.title("Ranking Algorithm Peak Memory Usage")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Peak Memory Usage (KB)")
    plt.legend()
    plt.grid(True)

    save_graph("ranking_memory_usage.png")


def plot_exact_search_time():
    rows = read_csv("exact_search_results.csv")

    algorithms = [
        "Linear Search",
        "Binary Search",
        "Hash Search"
    ]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        times = [
            float(row["median_search_time_ms"])
            for row in selected
        ]

        plt.plot(sizes, times, marker="o", label=algorithm)

    plt.title("Exact-Title Search Execution Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Search Time (ms)")
    plt.legend()
    plt.grid(True)

    save_graph("exact_search_execution_time.png")


def plot_preprocessing_time():
    rows = read_csv("exact_search_results.csv")

    algorithms = ["Binary Search", "Hash Search"]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        times = [
            float(row["preprocessing_time_ms"])
            for row in selected
        ]

        plt.plot(sizes, times, marker="o", label=algorithm)

    plt.title("Search Algorithm Preprocessing Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Preprocessing Time (ms)")
    plt.legend()
    plt.grid(True)

    save_graph("search_preprocessing_time.png")


def plot_inverted_index_time():
    rows = read_csv("inverted_index_results.csv")

    algorithms = [
        "Inverted Index OR",
        "Inverted Index AND"
    ]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        times = [
            float(row["median_search_time_ms"])
            for row in selected
        ]

        plt.plot(sizes, times, marker="o", label=algorithm)

    plt.title("Inverted Index Search Execution Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Search Time (ms)")
    plt.legend()
    plt.grid(True)

    save_graph("inverted_index_execution_time.png")


def plot_inverted_index_build_time():
    rows = read_csv("inverted_index_results.csv")

    sizes = sorted({
        int(row["dataset_size"])
        for row in rows
    })

    build_times = []

    for size in sizes:
        matching = next(
            row for row in rows
            if int(row["dataset_size"]) == size
        )

        build_times.append(
            float(matching["index_build_time_ms"])
        )

    plt.figure(figsize=(9, 6))

    plt.plot(sizes, build_times, marker="o")

    plt.title("Inverted Index Construction Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Index Build Time (ms)")
    plt.grid(True)

    save_graph("inverted_index_build_time.png")


def main():
    print("=" * 55)
    print("THE MEDIA ATLAS - RESULT VISUALIZATION")
    print("=" * 55)

    plot_ranking_time()
    plot_ranking_memory()
    plot_exact_search_time()
    plot_preprocessing_time()
    plot_inverted_index_time()
    plot_inverted_index_build_time()

    print()
    print("All graphs generated successfully!")
    print(f"Graph folder: {GRAPHS_DIR}")


if __name__ == "__main__":
    main()
