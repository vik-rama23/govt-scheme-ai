import os
import requests
from datetime import datetime

DATA_GOV_API_KEY = os.getenv("DATA_GOV_API_KEY")

# You can change this resource_id anytime
DATASETS = [
    {
        "name": "Central Government Schemes",
        "resource_id": "6d6c2e6b-0fbb-4a61-8c3d-9d9bb8f6a2c3",  # example
        "source": "data.gov.in"
    }
]

BASE_URL = "https://data.gov.in/resources"


def fetch_schemes_from_india_gov():
    """
    Fetch schemes from data.gov.in and normalize
    Returns: List[dict] compatible with upsert_schemes()
    """

    all_schemes = []

    for dataset in DATASETS:
        resource_id = dataset["resource_id"]
        offset = 0
        limit = 1000

        while True:
            url = f"{BASE_URL}/{resource_id}"
            print("url", url)
            params = {
                "api-key": DATA_GOV_API_KEY,
                "format": "json",
                "limit": limit,
                "offset": offset
            }

            resp = requests.get(url, params=params, timeout=30)
            resp.raise_for_status()

            print("response", resp)
            data = resp.json()
            records = data.get("records", [])

            if not records:
                break

            for r in records:
                scheme = normalize_scheme(r, dataset["source"])
                if scheme:
                    all_schemes.append(scheme)

            offset += limit

    return all_schemes


def normalize_scheme(record: dict, source: str) -> dict:
    """
    Convert raw data.gov.in record → your Scheme model format
    """

    return {
        "scheme_code": record.get("scheme_code") or record.get("id"),
        "scheme_name": record.get("scheme_name") or record.get("name"),
        "ministry": record.get("ministry"),
        "benefits": record.get("benefits"),
        "eligibility": record.get("eligibility"),
        "application_process": record.get("application_process"),
        "official_url": record.get("official_website") or record.get("url"),
        "scheme_type": record.get("scheme_type") or "Central",
        "state_name": record.get("state") or "ALL",
        "category": record.get("category"),
        "is_active": True,
        "last_updated": datetime.utcnow()
    }
