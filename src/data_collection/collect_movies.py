
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

# Find the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load credentials from the project's .env file
load_dotenv(PROJECT_ROOT / ".env")

ACCESS_TOKEN = os.getenv("TMDB_ACCESS_TOKEN")

if not ACCESS_TOKEN:
    raise ValueError(
        "TMDB access token not found. Check the .env file."
    )

API_URL = "https://api.themoviedb.org/3/movie/popular"

# Collect 1000 movies for our second test
TARGET_MOVIES = 1000

# Where our collected data will be saved
OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_FILE = OUTPUT_DIR / "movies.json"


# --------------------------------------------------
# 2. API CONFIGURATION
# --------------------------------------------------

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "accept": "application/json"
}

session = requests.Session()
session.headers.update(headers)


# --------------------------------------------------
# 3. COLLECT MOVIE DATA
# --------------------------------------------------

def collect_movies(target_count):

    movies = []
    seen_ids = set()

    page = 1
    total_pages = None

    print("Starting movie collection...")
    print(f"Target: {target_count} movies\n")

    while len(movies) < target_count:

        try:
            response = session.get(
                API_URL,
                params={"page": page},
                timeout=30
            )

            response.raise_for_status()
            data = response.json()

        except requests.exceptions.RequestException as error:
            print(f"API request failed on page {page}: {error}")
            break

        if total_pages is None:
            total_pages = data.get("total_pages", 0)
            print(f"Pages available: {total_pages}\n")

        results = data.get("results", [])

        if not results:
            print("No more movie records returned.")
            break

        for movie in results:

            movie_id = movie.get("id")

            # Avoid collecting duplicate movie IDs
            if not movie_id or movie_id in seen_ids:
                continue

            seen_ids.add(movie_id)

            # Keep only the fields needed by our project
            movie_record = {
                "id": movie_id,
                "title": movie.get("title"),
                "original_title": movie.get("original_title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "genre_ids": movie.get("genre_ids", []),
                "popularity": movie.get("popularity"),
                "vote_average": movie.get("vote_average"),
                "vote_count": movie.get("vote_count"),
                "original_language": movie.get("original_language"),
                "poster_path": movie.get("poster_path")
            }

            movies.append(movie_record)

            if len(movies) >= target_count:
                break

        print(
            f"Page {page}: collected {len(movies)} / "
            f"{target_count} movies"
        )

        if page >= total_pages:
            break

        page += 1

        # Be considerate of the API
        time.sleep(0.25)

    return movies


# --------------------------------------------------
# 4. SAVE MOVIES TO JSON
# --------------------------------------------------

def save_movies(movies):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    dataset = {
        "metadata": {
            "source": "The Movie Database (TMDB)",
            "endpoint": "/3/movie/popular",
            "collection_type": "Popular movies",
            "total_collected": len(movies),
            "collected_at_utc": datetime.now(
                timezone.utc
            ).isoformat()
        },
        "movies": movies
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            dataset,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nMovie collection completed!")
    print(f"Total movies saved: {len(movies)}")
    print(f"Saved to: {OUTPUT_FILE}")


# --------------------------------------------------
# 5. MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    collected_movies = collect_movies(TARGET_MOVIES)

    if collected_movies:
        save_movies(collected_movies)
    else:
        print("No movies were collected.")
