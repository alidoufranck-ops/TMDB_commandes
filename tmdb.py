import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("cle_API")


def get_movies(category):

    url = f"https://api.themoviedb.org/3/movie/{category}"

    params = {
        "api_key": API_KEY
    }
    try:
        response = requests.get(url, params=params)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("Erreur lors de la connexion à TMDB :", error)
        return None
        return response.json()