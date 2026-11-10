import json
import time

from hash_search import (
    build_movie_hash_table,
    hash_search_exact
)

DATA_FILE = "data/processed/movies_cleaned.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

movies = data["movies"]

# Build hash table separately
start_build = time.perf_counter()
movie_hash_table = build_movie_hash_table(movies)
end_build = time.perf_counter()

# Test exact search
query = "The Dark Knight"

start_search = time.perf_counter()
results = hash_search_exact(movie_hash_table, query)
end_search = time.perf_counter()

print("HASH-BASED SEARCH")
print(f"Query: {query}")
print(f"Results found: {len(results)}")
print(f"Unique title keys: {len(movie_hash_table)}")
print(f"Build time: {(end_build - start_build) * 1000:.6f} ms")
print(f"Search time: {(end_search - start_search) * 1000:.6f} ms")

for movie in results:
    print(f"- {movie['title']} ({movie['release_date']})")
