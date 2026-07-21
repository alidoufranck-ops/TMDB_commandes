import argparse
from tmdb import get_movies


def display_movies(movies):

    for index, movie in enumerate(movies, start=1):

        print(f"{index}. {movie['title']}")
        print(f"   📅 Date de sortie : {movie['release_date']}")
        print(f"   ⭐ Note : {movie['vote_average']}")
        print(f"   👥 Votes : {movie['vote_count']}")
        print("-" * 40)



parser = argparse.ArgumentParser()

parser.add_argument(
    "--type",
    required=True,
    choices=["popular", "top_rated", "upcoming", "now_playing"]
)

args = parser.parse_args()


data = get_movies(args.type)


if data is None:
    exit()


display_movies(data["results"])