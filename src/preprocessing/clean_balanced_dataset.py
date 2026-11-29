import json
from pathlib import Path


# --------------------------------------------------
# 1. FILE CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "movies_balanced.json"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "movies_balanced_cleaned.json"


# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

def load_movies():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset["movies"]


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
    invalid_ids = 0

    for movie in dataset:

        movie_id = movie.get("id")
        title = movie.get("title")
        overview = movie.get("overview")
        release_date = movie.get("release_date")

        # Remove records without a valid ID
        if not movie_id:
            invalid_ids += 1
            continue

        # Remove duplicate movie IDs
        if movie_id in seen_ids:
            duplicates += 1
            continue

        seen_ids.add(movie_id)

        # Remove records without a valid title
        if not isinstance(title, str) or not title.strip():
            missing_titles += 1
            continue

        # Track missing information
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
                movie[field] = float(movie.get(field) or 0)
            except (ValueError, TypeError):
                movie[field] = 0.0

        cleaned_movies.append(movie)

    report = {
        "original_count": len(dataset),
        "cleaned_count": len(cleaned_movies),
        "missing_titles": missing_titles,
        "missing_overviews": missing_overviews,
        "missing_dates": missing_dates,
        "duplicate_ids": duplicates,
        "invalid_ids": invalid_ids,
        "removed_records": len(dataset) - len(cleaned_movies)
    }

    return cleaned_movies, report


# --------------------------------------------------
# 4. SAVE CLEANED DATA
# --------------------------------------------------

def save_cleaned_movies(movies, report):

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    cleaned_dataset = {
        "metadata": {
            "source": "TMDB API",
            "date_range": "1970-01-01 to 2026-11-30",
            "target_movies": 100000,
            "collection_strategy": (
                "Year-balanced collection, prioritizing "
                "popularity within each release year."
            ),
            "total_collected": report["original_count"],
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

    save_cleaned_movies(cleaned_movies, report)

    print("\nDATA CLEANING REPORT")
    print("=" * 40)

    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\nCleaning completed!")
    print(f"Saved to: {OUTPUT_FILE}")
