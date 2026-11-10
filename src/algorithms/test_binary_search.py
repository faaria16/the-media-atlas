import json
import time

from binary_search import binary_search_exact

DATA_FILE = "data/processed/movies_cleaned.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

movies = data["movies"]

# Binary search requires sorted data
sorted_movies = sorted(
    movies,
    key=lambda movie: movie["title"].strip().lower()
)

query = "The Dark Knight"

start = time.perf_counter()

result, comparisons = binary_search_exact(
    sorted_movies, query
)

end = time.perf_counter()

print("BINARY SEARCH")
print(f"Query: {query}")
print(f"Comparisons: {comparisons}")
print(f"Runtime: {(end - start) * 1000:.6f} ms")

if result:
    print(f"Movie found: {result['title']}")
else:
    print("Movie not found.")
