
def linear_search_exact(movies, query):
    """
    Find movies whose titles exactly match the query.
    Uses case-insensitive comparison.
    """
    results = []
    comparisons = 0
    query = query.strip().lower()

    for movie in movies:
        comparisons += 1

        if movie["title"].strip().lower() == query:
            results.append(movie)

    return results, comparisons


def linear_search_partial(movies, query):
    """
    Find movies whose titles contain the query.
    Uses case-insensitive comparison.
    """
    results = []
    comparisons = 0
    query = query.strip().lower()

    for movie in movies:
        comparisons += 1

        if query in movie["title"].lower():
            results.append(movie)

    return results, comparisons
