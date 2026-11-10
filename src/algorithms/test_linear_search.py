import json
import time

from linear_search import (
    linear_search_exact,
    linear_search_partial
)

DATA_FILE = "data/processed/movies_cleaned.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

movies = data["movies"]

# Test exact search
query = "The Dark Knight"

start = time.perf_counter()
results, comparisons = linear_search_exact(movies, query)
end = time.perf_counter()

print("EXACT SEARCH")
print(f"Query: {query}")
print(f"Results found: {len(results)}")
print(f"Comparisons: {comparisons}")
print(f"Runtime: {(end - start) * 1000:.6f} ms")

for movie in results:
    print(f"- {movie['title']} ({movie['release_date']})")

# Test partial search
query = "Dark"

start = time.perf_counter()
results, comparisons = linear_search_partial(movies, query)
end = time.perf_counter()

print("\nPARTIAL SEARCH")
print(f"Query: {query}")
print(f"Results found: {len(results)}")
print(f"Comparisons: {comparisons}")
print(f"Runtime: {(end - start) * 1000:.6f} ms")

for movie in results:
    print(f"- {movie['title']}")
