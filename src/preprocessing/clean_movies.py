
import json
from pathlib import Path


# --------------------------------------------------
# 1. FILE CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "movies.json"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "movies_cleaned.json"


# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

def load_movies():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset


# --------------------------------------------------
# 3. CLEAN MOVIE DATA
# --------------------------------------------------

def clean_movies(dataset):

    cleaned_movies = []
    seen_ids = set()

    missing_titles = 0
    missing_overviews = 0
    missing_dates = 0
    duplicates = 0

    for movie in dataset["movies"]:

        movie_id = movie.get("id")
        title = movie.get("title")
        overview = movie.get("overview")
        release_date = movie.get("release_date")

        # Remove records without a valid ID
        if not movie_id:
            continue

        # Remove duplicate movie IDs
        if movie_id in seen_ids:
            duplicates += 1
            continue

        seen_ids.add(movie_id)

        # Track missing information
        if not title or not title.strip():
            missing_titles += 1
            continue

        if not overview or not overview.strip():
            missing_overviews += 1

        if not release_date:
            missing_dates += 1

        # Normalize text fields
        movie["title"] = title.strip()
        movie["original_title"] = (
            movie.get("original_title") or ""
        ).strip()

        movie["overview"] = (
            overview or ""
        ).strip()

        movie["original_language"] = (
            movie.get("original_language") or ""
        ).strip()

        # Normalize genre information
        if not isinstance(movie.get("genre_ids"), list):
            movie["genre_ids"] = []

        # Normalize numerical fields
        for field in ["popularity", "vote_average", "vote_count"]:
            try:
                movie[field] = float(movie[field] or 0)
            except (ValueError, TypeError):
                movie[field] = 0.0

        cleaned_movies.append(movie)

    report = {
        "original_count": len(dataset["movies"]),
        "cleaned_count": len(cleaned_movies),
        "missing_titles": missing_titles,
        "missing_overviews": missing_overviews,
        "missing_release_dates": missing_dates,
        "duplicate_ids": duplicates,
        "removed_records": len(dataset["movies"]) - len(cleaned_movies)
    }

    return cleaned_movies, report


# --------------------------------------------------
# 4. SAVE CLEANED DATA
# --------------------------------------------------

def save_cleaned_movies(movies, original_metadata):

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    cleaned_dataset = {
        "metadata": {
            **original_metadata,
            "cleaning_applied": True,
            "total_cleaned": len(movies)
        },
        "movies": movies
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            cleaned_dataset,
            file,
            indent=4,
            ensure_ascii=False
        )


# --------------------------------------------------
# 5. MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    dataset = load_movies()

    cleaned_movies, report = clean_movies(dataset)

    save_cleaned_movies(
        cleaned_movies,
        dataset["metadata"]
    )

    print("\nDATA CLEANING REPORT")
    print("=" * 40)

    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\nCleaning completed!")
    print(f"Saved to: {OUTPUT_FILE}")
