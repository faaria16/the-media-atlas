def binary_search_exact(movies, query):
    """
    Search for a movie by exact title using binary search.
    The movies list must be sorted alphabetically by title.
    """
    query = query.strip().lower()

    low = 0
    high = len(movies) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2

        title = movies[mid]["title"].strip().lower()
        comparisons += 1

        if title == query:
            return movies[mid], comparisons

        elif title < query:
            low = mid + 1

        else:
            high = mid - 1

    return None, comparisons
