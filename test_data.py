
from app.data import load_movies

movies = load_movies()

print("DATASET LOADED SUCCESSFULLY")
print(f"Total movies: {len(movies)}")

print("\nFirst movie:")
print(f"Title: {movies[0]['title']}")
print(f"Overview: {movies[0]['overview'][:150]}...")
