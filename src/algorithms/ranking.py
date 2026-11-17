import re


def tokenize(text):
    """Convert text into lowercase words."""
    return re.findall(r"\b\w+\b", text.lower())


def calculate_relevance(movie, query):
    """
    Calculate how relevant a movie is to the search query.

    Title matches receive more weight than overview matches.
    """
    query_words = set(tokenize(query))

    if not query_words:
        return 0

    title_words = set(tokenize(movie.get("title", "")))
    overview_words = set(tokenize(movie.get("overview", "")))

    title_matches = len(query_words.intersection(title_words))
    overview_matches = len(query_words.intersection(overview_words))

    score = (title_matches * 3) + overview_matches

    maximum_score = len(query_words) * 4

    return score / maximum_score


def score_movie(movie, query, max_popularity):
    """Calculate the ranking score for one movie."""

    relevance = calculate_relevance(movie, query)

    rating = max(0, min(10, movie.get("vote_average", 0))) / 10

    popularity = max(0, movie.get("popularity", 0))

    if max_popularity > 0:
        popularity = popularity / max_popularity
    else:
        popularity = 0

    final_score = (
        relevance * 0.60
        + rating * 0.25
        + popularity * 0.15
    )

    return {
        "movie": movie,
        "score": final_score
    }


def score_movies(movies, query):
    """Calculate combined scores for all movies."""

    if not movies:
        return []

    max_popularity = max(
        (max(0, movie.get("popularity", 0)) for movie in movies),
        default=0
    )

    return [
        score_movie(movie, query, max_popularity)
        for movie in movies
    ]


def rank_movies(movies, query, max_popularity=None):
    """
    Rank all matching movies using comparison-based sorting.
    """

    if max_popularity is None:
        max_popularity = max(
            (max(0, movie.get("popularity", 0)) for movie in movies),
            default=0
        )

    scored_movies = [
        score_movie(movie, query, max_popularity)
        for movie in movies
    ]

    return sorted(
        scored_movies,
        key=lambda item: item["score"],
        reverse=True
    )


def _sift_up(heap, position):
    """Restore min-heap order after inserting an element."""
    while position > 0:
        parent = (position - 1) // 2

        if heap[parent][0] <= heap[position][0]:
            break

        heap[parent], heap[position] = (
            heap[position], heap[parent]
        )

        position = parent


def _sift_down(heap, position):
    """Restore min-heap order after replacing the root."""
    size = len(heap)

    while True:
        smallest = position
        left = 2 * position + 1
        right = 2 * position + 2

        if left < size and heap[left][0] < heap[smallest][0]:
            smallest = left

        if right < size and heap[right][0] < heap[smallest][0]:
            smallest = right

        if smallest == position:
            break

        heap[position], heap[smallest] = (
            heap[smallest], heap[position]
        )

        position = smallest


def top_k_movies(movies, query, k=10):
    """
    Retrieve the K highest-scoring movies using a custom min-heap.

    Only K scored movie records are stored in the heap.
    """

    if k <= 0 or not movies:
        return []

    max_popularity = max(
        (max(0, movie.get("popularity", 0)) for movie in movies),
        default=0
    )

    heap = []

    for position, movie in enumerate(movies):

        item = score_movie(movie, query, max_popularity)

        entry = (item["score"], position, item)

        if len(heap) < k:
            heap.append(entry)
            _sift_up(heap, len(heap) - 1)

        elif entry[0] > heap[0][0]:
            heap[0] = entry
            _sift_down(heap, 0)

    results = []

    while heap:
        results.append(heap[0][2])

        if len(heap) == 1:
            heap.pop()
        else:
            heap[0] = heap.pop()
            _sift_down(heap, 0)

    # Sort only the K selected results.
    results.sort(key=lambda item: item["score"], reverse=True)

    return results
