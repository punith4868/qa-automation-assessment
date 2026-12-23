import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL")

if not BASE_URL:
    raise ValueError("API_BASE_URL is missing in .env")