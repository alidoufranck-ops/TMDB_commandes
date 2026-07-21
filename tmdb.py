import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("cle_API")


def get_popular_movies():
    url = "https://api.themoviedb.org/3/movie/popular"

    params = {
        "api_key": API_KEY
    }

    response = requests.get(url, params=params)

    return response.json()
