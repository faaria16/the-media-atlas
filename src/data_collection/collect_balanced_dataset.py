import json
import os
import time
from datetime import date
from pathlib import Path
import socket

import requests
from dotenv import load_dotenv


# Prefer IPv4 because IPv6 connections to TMDB are unreliable
_original_getaddrinfo = socket.getaddrinfo


def ipv4_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return _original_getaddrinfo(
        host, port, socket.AF_INET, type, proto, flags
    )


socket.getaddrinfo = ipv4_getaddrinfo


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")

ACCESS_TOKEN = os.getenv("TMDB_ACCESS_TOKEN")

if not ACCESS_TOKEN:
    raise ValueError("TMDB access token not found. Check the .env file.")


API_URL = "https://api.themoviedb.org/3/discover/movie"

START_YEAR = 1970
END_YEAR = 2026

END_DATE = date(2026, 11, 30)

TARGET_MOVIES = 100_000
MIN_RUNTIME = 40
MAX_PAGES = 500
REQUEST_DELAY = 0.3

RAW_DIR = PROJECT_ROOT / "data" / "raw"
COLLECTION_DIR = PROJECT_ROOT / "data" / "collection"

OUTPUT_FILE = RAW_DIR / "movies_balanced.json"
PROGRESS_FILE = COLLECTION_DIR / "balanced_progress.json"
STAGING_FILE = COLLECTION_DIR / "balanced_staging.jsonl"


# --------------------------------------------------
# 2. YEARLY TARGET ALLOCATION
# --------------------------------------------------

TOTAL_YEARS = END_YEAR - START_YEAR + 1

BASE_QUOTA = TARGET_MOVIES // TOTAL_YEARS
EXTRA_MOVIES = TARGET_MOVIES % TOTAL_YEARS

YEARLY_TARGETS = {
    year: BASE_QUOTA + (1 if year - START_YEAR < EXTRA_MOVIES else 0)
    for year in range(START_YEAR, END_YEAR + 1)
}


# --------------------------------------------------
# 3. API SESSION
# --------------------------------------------------

session = requests.Session()

session.headers.update({
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "accept": "application/json"
})


# --------------------------------------------------
# 4. TMDB REQUEST HANDLING
# --------------------------------------------------

def request_page(params):
    """Request a TMDB page with retries for temporary failures."""

    for attempt in range(5):

        try:
            response = session.get(
                API_URL,
                params=params,
                timeout=30
            )

            if response.status_code == 429:

                if attempt == 4:
                    response.raise_for_status()

                retry_after = response.headers.get("Retry-After", "10")

                try:
                    wait_time = float(retry_after)
                except ValueError:
                    wait_time = 2 ** attempt

                print(f"Rate limited. Waiting {wait_time} seconds...")
                time.sleep(wait_time)
                continue

            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as error:

            if attempt == 4:
                raise

            wait_time = 2 ** attempt

            print(f"Request failed: {error}")
            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)

    raise RuntimeError("Unable to retrieve TMDB page.")


# --------------------------------------------------
# 5. MOVIE DATA EXTRACTION
# --------------------------------------------------

def extract_movie(movie):
    """Keep only the fields required by The Media Atlas."""

    return {
        "id": movie.get("id"),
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


# --------------------------------------------------
# 6. PROGRESS AND CHECKPOINT MANAGEMENT
# --------------------------------------------------

def load_staged_movies():
    """Load previously collected movies and prevent duplicate IDs."""

    movies = []
    seen_ids = set()

    if not STAGING_FILE.exists():
        return movies, seen_ids

    with open(STAGING_FILE, "r", encoding="utf-8") as file:

        for line in file:

            try:
                movie = json.loads(line)
            except json.JSONDecodeError:
                continue

            movie_id = movie.get("id")

            if not movie_id or movie_id in seen_ids:
                continue

            seen_ids.add(movie_id)
            movies.append(movie)

    return movies, seen_ids


def save_progress(progress):
    """Save progress using an atomic file replacement with retries."""

    import time

    COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    temporary_file = PROGRESS_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)

    for attempt in range(10):
        try:
            os.replace(temporary_file, PROGRESS_FILE)
            return
        except PermissionError:
            if attempt == 9:
                raise

            time.sleep(1)


def load_progress():
    """Load the previous collection checkpoint."""

    if not PROGRESS_FILE.exists():
        return None

    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# --------------------------------------------------
# 7. YEARLY COLLECTION TRACKING
# --------------------------------------------------

def get_year_counts(movies):
    """Count collected movies for each release year."""

    counts = {
        year: 0
        for year in range(START_YEAR, END_YEAR + 1)
    }

    for movie in movies:

        release_date = movie.get("release_date", "")

        if len(release_date) >= 4:

            try:
                year = int(release_date[:4])
            except ValueError:
                continue

            if year in counts:
                counts[year] += 1

    return counts


def append_staged_movies(candidates, seen_ids, year, remaining_quota):
    """Append unique movies from the requested year, up to its quota."""

    if remaining_quota <= 0:
        return []

    COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    added_movies = []

    with open(STAGING_FILE, "a", encoding="utf-8") as file:

        for movie in candidates:

            if len(added_movies) >= remaining_quota:
                break

            movie_id = movie.get("id")
            release_date = movie.get("release_date", "")

            if not movie_id or movie_id in seen_ids:
                continue

            if len(release_date) < 4 or release_date[:4] != str(year):
                continue

            extracted = extract_movie(movie)

            file.write(json.dumps(extracted, ensure_ascii=False) + "\n")

            seen_ids.add(movie_id)
            added_movies.append(extracted)

    return added_movies


# --------------------------------------------------
# 8. INITIALIZE COLLECTION PROGRESS
# --------------------------------------------------

def create_initial_progress():

    return {
        "start_year": START_YEAR,
        "end_year": END_YEAR,
        "target_movies": TARGET_MOVIES,
        "completed_years": [],
        "current_year": START_YEAR,
        "next_page": 1,
        "total_collected": 0,
        "yearly_targets": {
            str(year): quota
            for year, quota in YEARLY_TARGETS.items()
        }
    }


# --------------------------------------------------
# 9. VALIDATE SAVED PROGRESS
# --------------------------------------------------

def validate_progress(progress):

    expected_targets = {
        str(year): quota
        for year, quota in YEARLY_TARGETS.items()
    }

    if progress.get("start_year") != START_YEAR:
        return False

    if progress.get("end_year") != END_YEAR:
        return False

    if progress.get("target_movies") != TARGET_MOVIES:
        return False

    if progress.get("yearly_targets") != expected_targets:
        return False

    return True


# --------------------------------------------------
# 10. COLLECT MOVIES FOR ONE YEAR
# --------------------------------------------------

def collect_year(year, progress, movies, seen_ids, year_counts):

    target = YEARLY_TARGETS[year]
    collected = year_counts[year]

    if collected >= target:
        print(f"{year}: Target already reached ({collected}).")
        return

    if progress["current_year"] == year:
        page = progress["next_page"]
    else:
        page = 1

    print(f"\nCollecting {year}: {collected}/{target} movies")

    params = {
        "primary_release_date.gte": f"{year}-01-01",
        "primary_release_date.lte": min(
    date(year, 12, 31),
    END_DATE
).isoformat(),
        "with_runtime.gte": MIN_RUNTIME,
        "sort_by": "popularity.desc",
        "include_adult": "false",
        "include_video": "false",
        "language": "en-US",
        "page": page
    }

    while collected < target and page <= MAX_PAGES:

        params["page"] = page

        data = request_page(params)

        total_pages = min(data.get("total_pages", 0), MAX_PAGES)

        if total_pages == 0:
            break

        candidates = data.get("results", [])

        remaining = target - collected

        added_movies = append_staged_movies(
            candidates,
            seen_ids,
            year,
            remaining
        )

        added = len(added_movies)

        collected += added
        movies.extend(added_movies)
        year_counts[year] = collected

        progress["current_year"] = year
        progress["next_page"] = page + 1
        progress["total_collected"] = len(movies)

        save_progress(progress)

        print(
            f"{year}: {collected}/{target} "
            f"(page {page}/{total_pages})"
        )

        page += 1

        if page > total_pages:
            break

        time.sleep(REQUEST_DELAY)

    progress["completed_years"] = sorted(
        set(progress.get("completed_years", [])) | {year}
    )

    progress["current_year"] = year + 1
    progress["next_page"] = 1
    progress["total_collected"] = len(movies)

    save_progress(progress)

    print(f"Finished {year}: {collected}/{target} movies")


# --------------------------------------------------
# 11. MAIN COLLECTION WORKFLOW
# --------------------------------------------------

def main():

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    COLLECTION_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading previously collected movies...")

    movies, seen_ids = load_staged_movies()
    year_counts = get_year_counts(movies)

    progress = load_progress()

    if progress is None:
        progress = create_initial_progress()
        save_progress(progress)

    elif not validate_progress(progress):
        raise ValueError(
            "Saved progress does not match the current collection settings."
        )

    progress["total_collected"] = len(movies)

    print(f"Previously collected: {len(movies)} movies")
    print(f"Target: {TARGET_MOVIES} movies")
    print(f"Years: {START_YEAR}–{END_YEAR}")

    for year in range(START_YEAR, END_YEAR + 1):

        if year in progress["completed_years"]:
            print(f"Skipping completed year: {year}")
            continue

        collect_year(
            year,
            progress,
            movies,
            seen_ids,
            year_counts
        )

    # Rebuild the final list directly from staging.
    movies, seen_ids = load_staged_movies()

    output = {
        "metadata": {
            "start_year": START_YEAR,
            "end_year": END_YEAR,
            "target_movies": TARGET_MOVIES,
            "total_collected": len(movies),
            "collection_strategy": (
                "Year-balanced collection, prioritizing popularity "
                "within each release year."
            )
        },
        "movies": movies
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)

    final_counts = get_year_counts(movies)

    print("\nCOLLECTION COMPLETE")
    print(f"Total movies: {len(movies)}")
    print(f"Output file: {OUTPUT_FILE}")

    print("\nYearly collection summary:")

    for year in range(START_YEAR, END_YEAR + 1):
        print(
            f"{year}: {final_counts[year]}/"
            f"{YEARLY_TARGETS[year]}"
        )


if __name__ == "__main__":
    main()
