import os
import logging
import requests
from dotenv import load_dotenv
load_dotenv()
API = os.getenv("API_BASE", "https://jsonplaceholder.typicode.com")
logging.basicConfig(level=logging.INFO)
def get_data(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        logging.error("Request failed: %s", error)
        return None
users = get_data(API + "/users")
if users: print("Users:", len(users), "| First:", users[0]["name"])
response = get_data(API + "/posts/1")
print("Post:", response.get("title") if response else "No post")
print("Done")
