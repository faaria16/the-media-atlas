from flask import Blueprint, jsonify, request

from app.data import load_movies

from src.algorithms.linear_search import linear_search_partial
from src.algorithms.binary_search import binary_search_exact
from src.algorithms.hash_search import build_movie_hash_table, hash_search_exact
from src.algorithms.inverted_index import build_inverted_index, inverted_index_search
from src.algorithms.ranking import rank_movies, top_k_movies


main = Blueprint("main", __name__)

# Load movies and prepare search structures once at startup.
movies = load_movies()

dataset_max_popularity = max(
    (max(0, movie.get("popularity", 0)) for movie in movies),
    default=0
)

sorted_movies = sorted(
    movies,
    key=lambda movie: movie["title"].strip().lower()
)

movie_hash_table = build_movie_hash_table(movies)
movie_inverted_index = build_inverted_index(movies)


@main.route("/")
def home():
    return jsonify({
        "project": "The Media Atlas",
        "message": "Welcome to The Media Atlas API!",
        "status": "running",
        "total_movies": len(movies)
    })


@main.route("/health")
def health():
    return jsonify({"status": "healthy"})


@main.route("/search", methods=["GET"])
def search():
    query = request.args.get("q", "").strip()
    algorithm = request.args.get("algorithm", "inverted_index").lower()
    match_mode = request.args.get("match_mode", "OR").upper()

    if not query:
        return jsonify({"error": "Please provide a search query using ?q="}), 400

    if algorithm == "linear":
        results, operations = linear_search_partial(movies, query)

    elif algorithm == "binary":
        movie, operations = binary_search_exact(sorted_movies, query)
        results = [movie] if movie else []

    elif algorithm == "hash":
        results = hash_search_exact(movie_hash_table, query)
        operations = None

    elif algorithm == "inverted_index":
        results, operations = inverted_index_search(
            movie_inverted_index,
            movies,
            query,
            match_mode=match_mode
        )

    else:
        return jsonify({"error": "Unknown search algorithm"}), 400

    ranked_results = rank_movies(
        results,
        query,
        max_popularity=dataset_max_popularity
    )

    return jsonify({
        "query": query,
        "algorithm": algorithm,
        "match_mode": match_mode,
        "total_results": len(ranked_results),
        "operations": operations,
        "results": ranked_results[:20]
    })


@main.route("/recommendations")
def recommendations():
    query = request.args.get("q", "").strip()
    k = request.args.get("k", default=10, type=int)

    if not query:
        return jsonify({"error": "Please provide a search query using ?q="}), 400

    if k < 1 or k > 50:
        return jsonify({"error": "k must be between 1 and 50"}), 400

    results = top_k_movies(
        movies,
        query,
        k,
        max_popularity=dataset_max_popularity
    )


    return jsonify({
        "query": query,
        "total_results": len(results),
        "results": results
    })
