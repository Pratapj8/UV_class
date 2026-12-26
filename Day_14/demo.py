# requests helps Python communicate with websites.
import requests
from bs4 import BeautifulSoup

url = "https://example.com"

# requests.get() requests a webpage.
response = requests.get(url, timeout=10)
