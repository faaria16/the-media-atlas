
import json
import time

from ranking import rank_movies, top_k_movies


# Load cleaned movie dataset
with open("data/processed/movies_cleaned.json", "r", encoding="utf-8") as file:
    data = json.load(file)

movies = data["movies"]


# Search settings
query = "dark knight"
k = 10


# -----------------------------------------
# 1. FULL SORTING
# -----------------------------------------

start_sort = time.perf_counter()

sorted_results = rank_movies(movies, query)
top_sorted = sorted_results[:k]

end_sort = time.perf_counter()


# -----------------------------------------
# 2. TOP-K USING MIN-HEAP
# -----------------------------------------

start_heap = time.perf_counter()

heap_results = top_k_movies(movies, query, k)

end_heap = time.perf_counter()


# -----------------------------------------
# 3. DISPLAY RESULTS
# -----------------------------------------

print("FULL SORTING")
print(f"Movies ranked: {len(sorted_results)}")
print(f"Top {k} results:")

for position, item in enumerate(top_sorted, start=1):
    movie = item["movie"]
    print(
        f"{position}. {movie['title']} "
        f"| Score: {item['score']:.4f}"
    )

print(f"Sorting time: {(end_sort - start_sort) * 1000:.6f} ms")


print("\nTOP-K MIN-HEAP")
print(f"Movies returned: {len(heap_results)}")

for position, item in enumerate(heap_results, start=1):
    movie = item["movie"]
    print(
        f"{position}. {movie['title']} "
        f"| Score: {item['score']:.4f}"
    )

print(f"Heap time: {(end_heap - start_heap) * 1000:.6f} ms")


# -----------------------------------------
# 4. VERIFY RESULTS
# -----------------------------------------

sorted_ids = [
    item["movie"]["id"] for item in top_sorted
]

heap_ids = [
    item["movie"]["id"] for item in heap_results
]

print("\nVALIDATION")

if sorted_ids == heap_ids:
    print("SUCCESS: Both algorithms returned the same top results.")
else:
    print("WARNING: The results differ. Investigate the implementation.")
