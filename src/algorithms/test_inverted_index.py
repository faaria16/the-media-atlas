
import json
import time

from inverted_index import build_inverted_index, inverted_index_search


# Load cleaned movie dataset
with open("data/processed/movies_cleaned.json", "r", encoding="utf-8") as file:
    data = json.load(file)

movies = data["movies"]


# Build inverted index
start_build = time.perf_counter()

movie_index = build_inverted_index(movies)

end_build = time.perf_counter()


# Search for movies
query = "dark knight"

# Test OR search
start_search = time.perf_counter()

or_results, or_postings = inverted_index_search(
    movie_index, movies, query, match_mode="OR"
)

end_search = time.perf_counter()

print("\nOR SEARCH")
print(f"Results found: {len(or_results)}")
print(f"Postings accessed: {or_postings}")
print(f"Search time: {(end_search - start_search) * 1000:.6f} ms")


# Test AND search
start_search = time.perf_counter()

and_results, and_postings = inverted_index_search(
    movie_index, movies, query, match_mode="AND"
)

end_search = time.perf_counter()

print("\nAND SEARCH")
print(f"Results found: {len(and_results)}")
print(f"Postings accessed: {and_postings}")
print(f"Search time: {(end_search - start_search) * 1000:.6f} ms")


# Display AND results
for movie in and_results:
    print(f"- {movie['title']}")
