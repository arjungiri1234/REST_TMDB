import json
import os
import requests
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())  # This is to load your API keys from .env

TMDB_TRENDING_PATH = 'trending/all/week'
TMDB_SEARCH_API_REQUEST = f'https://api.themoviedb.org/3/{TMDB_TRENDING_PATH}?'

#def get_top_10_weekly_trending_movies():
response = requests.get(
    TMDB_SEARCH_API_REQUEST,
    params={
        'api_key': os.getenv('TMDB_API_KEY')
    }
)
# Encodes response into a python json dictionary.
json_data = response.json()
#print(json_data)

# Convert json_data to a formatted pretty
# json string that is easy for humans to read.
# Mouse over function to get definition of indent and sort_keys
pretty_json_data = json.dumps(json_data, indent=4, sort_keys=True)
#print(pretty_json_data)

weekly_trending_movie_object = json_data

# Add Parsing Code Here
results = weekly_trending_movie_object.get("results", [])

movies = list(filter(lambda item: item.get("media_type") == "movie", results))
tvs = list(filter(lambda item: item.get("media_type") == "tv", results))

#  DEBUG CHECK
# print("\nCurrent TV names:")
# for t in tvs:
#     print(t.get("name"))


print("\n----------MOVIES: title, popularity, vote_count ------------")
print(f"{'No':<4} {'Title':<40} {'Popularity':>10} {'Votes':>10}")
print("-" * 70)

for i, m in enumerate(movies[:20], start=1):
    title = m.get("title", "N/A")
    popularity = m.get("popularity", 0)
    vote_count = m.get("vote_count", 0)

    print(f"{i:<4} "
          f"{title:<40.40} "
          f"{popularity:>10.2f} "
          f"{vote_count:>10}")
    
print("\n------------TV: name, popularity, vote_count -----------------")
print(f"{'No':<4} {'Name':<40} {'Popularity':>10} {'Votes':>10}")
print("-" * 70)

for i, t in enumerate(tvs[:20], start=1):
    name = t.get("name", "N/A")
    popularity = t.get("popularity", 0)
    vote_count = t.get("vote_count", 0)

    print(f"{i:<4} "
          f"{name:<40.40} "
          f"{popularity:>10.2f} "
          f"{vote_count:>10}")


#print movies by vote average using sorted (..., key=lambda ...)
sorted_movies_by_vote = sorted(movies, key=lambda x: x.get("vote_average", 0), reverse=True)

print("\n--------------- MOVIES sorted by vote_average: title, vote_average ----------------")
print(f"{'No':<4} {'Title':<40} {'Vote Avg':>10}")
print("-" * 58)

for i, m in enumerate(sorted_movies_by_vote[:20], start=1):
    title = m.get("title", "N/A")
    vote_avg = m.get("vote_average", 0)
    print(f"{i:<4} {title:<40.40} {vote_avg:>10.3f}")

#Sort TV shows by vote_average using sorted (...,key = lambda)
sorted_tvs_by_vote = sorted(tvs, key=lambda x: x.get("vote_average", 0), reverse=True)

print("\n---------TV shows sorted by vote_average: name, vote_average ------------")
print(f"{'No':<4} {'Name':<40} {'Vote Avg':>10}")
print("-" * 58)

for i, t in enumerate(sorted_tvs_by_vote[:20], start=1):
    name = t.get("name", "N/A")
    vote_avg = t.get("vote_average", 0)
    print(f"{i:<4} {name:<40.40} {vote_avg:>10.3f}")


 # ---------------- ACTORS (People) sorted by popularity ----------------
TMDB_TRENDING_PEOPLE_PATH = 'trending/person/week'
TMDB_PEOPLE_REQUEST = f'https://api.themoviedb.org/3/{TMDB_TRENDING_PEOPLE_PATH}?'

people_response = requests.get(
    TMDB_PEOPLE_REQUEST,
    params={'api_key': os.getenv('TMDB_API_KEY')}
)

people_json = people_response.json()
people_results = people_json.get("results", [])

sorted_people = sorted(people_results, key=lambda x: x.get("popularity", 0), reverse=True)

print("\n--------- ACTORS sorted by popularity: name, popularity ------------")
print(f"{'No':<4} {'Name':<35} {'Popularity':>12}")
print("-" * 55)

for i, p in enumerate(sorted_people[:20], start=1):
    name = p.get("name", "N/A")
    popularity = p.get("popularity", 0)
    print(f"{i:<4} {name:<35.35} {popularity:>12.2f}")


# ---------------- CUSTOM QUERY (SEARCH) ----------------
# search - text based search

TMDB_SEARCH_MOVIE_URL = "https://api.themoviedb.org/3/search/movie"

query = "Avatar"   

search_response = requests.get(
    TMDB_SEARCH_MOVIE_URL,
    params={
        "api_key": os.getenv("TMDB_API_KEY"),
        "query": query,
        "include_adult": "false"
    }
)

search_json = search_response.json()
search_results = search_json.get("results", [])

print(f"\n--------- CUSTOM QUERY: search/movie for '{query}' ------------")
print(f"{'No':<4} {'Title':<40} {'Release':<12} {'Vote Avg':>10}")
print("-" * 72)

for i, r in enumerate(search_results[:10], start=1):
    title = r.get("title", "N/A")
    release = r.get("release_date", "N/A")
    vote_avg = r.get("vote_average", 0)
    print(f"{i:<4} {title:<40.40} {release:<12} {vote_avg:>10.3f}")


