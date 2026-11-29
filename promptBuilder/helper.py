"""Fetch technical data for upside analysis prompts."""

import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv


def _fetch_technical_data(ticker: str, forecast_type: str) -> str:
    """
    (Internal Helper) Fetch technical and OHLCV data from the ML service.

    Args:
        ticker (str): Stock ticker symbol.
        forecast_type (str): Forecast window, either "5dd" or "10dd".

    Returns:
        str: The API response formatted as indented JSON.
    """
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    base_url = os.environ["BASE_ML"]
    response = requests.get(
        f"{base_url.rstrip('/')}/technical",
        params={"ticker": ticker, "forecast_type": forecast_type},
        headers={"Accept": "application/json"},
        timeout=10,
    )
    response.raise_for_status()

    return json.dumps(response.json(), indent=2)
