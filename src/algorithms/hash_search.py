def build_movie_hash_table(movies):
    """
    Build a hash table using normalized movie titles as keys.
    """
    hash_table = {}

    for movie in movies:
        title = movie["title"].strip().lower()

        if title not in hash_table:
            hash_table[title] = []

        hash_table[title].append(movie)

    return hash_table



def hash_search_exact(hash_table, query):
    """
    Find movies using an exact title lookup.
    """
    query = query.strip().lower()
    operations = 1

    results = hash_table.get(query, [])

    return results, operations
