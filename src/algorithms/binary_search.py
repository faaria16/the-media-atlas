def binary_search_exact(movies, query):
    """
    Find all movies with an exact title using binary search.
    The movies list must be sorted alphabetically by title.
    Returns all matching movies and the number of comparisons.
    """
    query = query.strip().lower()

    low = 0
    high = len(movies) - 1
    comparisons = 0
    match_index = -1

    # Find one occurrence using binary search.
    while low <= high:
        mid = (low + high) // 2

        title = movies[mid]["title"].strip().lower()
        comparisons += 1

        if title == query:
            match_index = mid
            break

        elif title < query:
            low = mid + 1

        else:
            high = mid - 1

    if match_index == -1:
        return [], comparisons

    # Expand left to collect duplicate titles.
    first = match_index

    while first > 0:
        comparisons += 1
        if movies[first - 1]["title"].strip().lower() == query:
            first -= 1
        else:
            break

    # Expand right to collect duplicate titles.
    last = match_index

    while last < len(movies) - 1:
        comparisons += 1
        if movies[last + 1]["title"].strip().lower() == query:
            last += 1
        else:
            break

    return movies[first:last + 1], comparisons
