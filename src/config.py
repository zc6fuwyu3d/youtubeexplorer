"""Configuration for ${project}."""
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PROXYSCRAPE_API_KEY")
API_BASE = os.getenv("PROXYSCRAPE_API_BASE", "https://api.proxyscrape.com")
PROXY_PROTOCOL = os.getenv("PROXY_PROTOCOL", "http")
PROXY_TIMEOUT = int(os.getenv("PROXY_TIMEOUT", "5000"))
