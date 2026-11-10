import re


def tokenize(text):
    """
    Convert text into lowercase words.
    Example: "The Dark Knight!" -> ["the", "dark", "knight"]
    """
    return re.findall(r"\b\w+\b", text.lower())


def build_inverted_index(movies):
    """
    Build an inverted index using movie titles and overviews.

    Each word maps to the list of movie positions
    in which that word appears.
    """
    index = {}

    for movie_position, movie in enumerate(movies):
        title = movie.get("title", "")
        overview = movie.get("overview", "")

        text = title + " " + overview
        words = set(tokenize(text))

        for word in words:
            if word not in index:
                index[word] = []

            index[word].append(movie_position)

    return index



def inverted_index_search(index, movies, query, match_mode="OR"):
    """
    Search for movies using an inverted index.

    OR: Return movies containing at least one query word.
    AND: Return movies containing every query word.

    Returns:
        results: Matching movie records
        postings_accessed: Number of index entries examined
    """

    query_words = set(tokenize(query))

    # Handle empty queries
    if not query_words:
        return [], 0

    matching_positions = set()
    postings_accessed = 0

    for word in query_words:
        if word in index:
            word_positions = set(index[word])
            postings_accessed += len(index[word])

            if match_mode.upper() == "OR":
                matching_positions.update(word_positions)

            elif match_mode.upper() == "AND":
                if not matching_positions:
                    matching_positions = word_positions
                else:
                    matching_positions.intersection_update(word_positions)

        elif match_mode.upper() == "AND":
            # If any query word is missing, no movie can match all words.
            matching_positions.clear()
            break

        else:
            if match_mode.upper() != "OR":
                raise ValueError("match_mode must be 'OR' or 'AND'")

    results = [
        movies[position]
        for position in sorted(matching_positions)
    ]

    return results, postings_accessed
