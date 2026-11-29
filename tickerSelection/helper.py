"""Fetch and combine recommendation scores from the ML service."""

import os
import requests
from pathlib import Path
from dotenv import load_dotenv


def _get_daily_recommendations(rolling_window: str) -> dict[str, float | None]:
    """
    (Internal Helper) Fetch ticker scores for one recommendation window.

    Args:
        rolling_window (str): The recommendation window, either "5dd" or "10dd".

    Returns:
        dict[str, float | None]: Scores keyed by ticker. An empty response
            produces an empty dictionary.

    Raises:
        requests.RequestException: The request fails or returns an HTTP error.
    """
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    base_url = os.environ["BASE_ML"]
    url = f"{base_url.rstrip('/')}/analytics/daily_recommendations"
    response = requests.get(
        url,
        params={"rolling_window": rolling_window},
        headers={"Accept": "application/json"},
        timeout=10,
    )
    response.raise_for_status()

    recommendations = response.json()["recommendations"]
    return {item["ticker"]: item["score"] for item in recommendations}


def _get_both_recommendations() -> dict[str, dict[str, float | None]]:
    """
    (Internal Helper) Combine both sets of recommendation scores by ticker.

    Args:
        None.

    Returns:
        dict[str, dict[str, float | None]]: Each ticker maps to its 5dd and
            10dd scores. A missing score is represented by None.
    """
    data_5dd = _get_daily_recommendations("5dd")
    data_10dd = _get_daily_recommendations("10dd")

    return {
        ticker: {
            "score_5dd": data_5dd.get(ticker),
            "score_10dd": data_10dd.get(ticker),
        }
        for ticker in dict.fromkeys([*data_5dd, *data_10dd])
    }
