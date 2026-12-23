import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("ORANGEHRM_URL")

if not BASE_URL:
    raise ValueError("URL is missing in .env")