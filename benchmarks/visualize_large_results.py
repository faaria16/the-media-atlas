import csv
from pathlib import Path

import matplotlib.pyplot as plt


# File locations
RESULTS_DIR = Path("benchmarks/results")
GRAPHS_DIR = RESULTS_DIR / "graphs"

INPUT_PATH = RESULTS_DIR / "ranking_large_results.csv"

GRAPHS_DIR.mkdir(parents=True, exist_ok=True)


def load_results():
    """Load large-dataset ranking benchmark results."""

    with open(INPUT_PATH, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_graph(filename):
    """Save the generated graph."""

    plt.tight_layout()
    plt.savefig(GRAPHS_DIR / filename, dpi=300)
    plt.close()

    print(f"Saved: {GRAPHS_DIR / filename}")


def plot_ranking_time(rows):
    """Compare execution times of both ranking algorithms."""

    algorithms = ["Full Sorting", "Top-K Min-Heap"]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        times = [
            float(row["median_time_ms"])
            for row in selected
        ]

        plt.plot(sizes, times, marker="o", label=algorithm)

    plt.title("Large Dataset Ranking Execution Time")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Median Execution Time (ms)")
    plt.legend()
    plt.grid(True)

    save_graph("ranking_large_execution_time.png")


def plot_ranking_memory(rows):
    """Compare peak memory usage of both ranking algorithms."""

    algorithms = ["Full Sorting", "Top-K Min-Heap"]

    plt.figure(figsize=(9, 6))

    for algorithm in algorithms:
        selected = [
            row for row in rows
            if row["algorithm"] == algorithm
        ]

        sizes = [int(row["dataset_size"]) for row in selected]
        memory = [
            float(row["peak_memory_kb"])
            for row in selected
        ]

        plt.plot(sizes, memory, marker="o", label=algorithm)

    plt.title("Large Dataset Ranking Peak Memory Usage")
    plt.xlabel("Dataset Size (Number of Movies)")
    plt.ylabel("Peak Allocated Memory (KB)")
    plt.legend()
    plt.grid(True)

    save_graph("ranking_large_memory_usage.png")


def main():
    print("=" * 60)
    print("THE MEDIA ATLAS - LARGE DATASET RESULT VISUALIZATION")
    print("=" * 60)

    rows = load_results()

    if not rows:
        raise ValueError("No benchmark results found.")

    plot_ranking_time(rows)
    plot_ranking_memory(rows)

    print()
    print("Large dataset graphs generated successfully!")
    print(f"Graph folder: {GRAPHS_DIR}")


if __name__ == "__main__":
    main()
