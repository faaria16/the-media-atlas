
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get TMDB access token
access_token = os.getenv("TMDB_ACCESS_TOKEN")

if not access_token:
    raise ValueError("TMDB access token not found. Check your .env file.")

# TMDB API configuration
url = "https://api.themoviedb.org/3/movie/popular"

headers = {
    "Authorization": f"Bearer {access_token}",
    "accept": "application/json"
}

# Send request
response = requests.get(url, headers=headers, timeout=30)

# Check response
if response.status_code == 200:
    data = response.json()

    print("Successfully connected to TMDB!")
    print(f"Total available results: {data['total_results']}")
    print("\nFirst 5 popular movies:\n")

    for movie in data["results"][:5]:
        print(f"Title: {movie['title']}")
        print(f"Release date: {movie['release_date']}")
        print(f"Rating: {movie['vote_average']}")
        print("-" * 40)

else:
    print("TMDB request failed!")
    print(f"Status code: {response.status_code}")
    print(response.text)
