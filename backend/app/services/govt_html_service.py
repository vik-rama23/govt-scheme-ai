import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://www.india.gov.in"

def _get_session():
    session = requests.Session()

    retries = Retry(
        total=3,                 # retry 3 times
        backoff_factor=2,        # wait: 2s, 4s, 8s
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def fetch_schemes_from_india_gov():
    url = "https://www.india.gov.in/my-government/schemes"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        ),
        "Accept-Language": "en-IN,en;q=0.9",
        "Accept": "text/html"
    }

    session = _get_session()

    try:
        resp = session.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
    except Exception as e:
        # 🔴 DO NOT CRASH API
        raise Exception(f"india.gov.in unreachable: {str(e)}")

    soup = BeautifulSoup(resp.text, "lxml")
    schemes = []

    for row in soup.select(".views-row"):
        title = row.select_one("h3 a")
        if not title:
            continue

        schemes.append({
            "scheme_name": title.get_text(strip=True),
            "official_url": BASE_URL + title["href"],
            "source": "india.gov.in"
        })

    if not schemes:
        raise Exception("No schemes parsed from page")

    return schemes
