"""Build an upside analysis prompt from instructions and technical data."""

import argparse
from pathlib import Path

if __package__:
    from .helper import _fetch_technical_data
else:
    from helper import _fetch_technical_data


INSTRUCTION_FILES = {
    "5dd": "stock-upside-analysis-5-instructions.md",
    "10dd": "stock-upside-analysis-10-instructions.md",
}


def build_upside_prompt(ticker: str, forecast_type: str) -> str:
    """
    Build an upside analysis prompt for a ticker and forecast window.

    Args:
        ticker (str): Stock ticker symbol.
        forecast_type (str): Forecast window, either "5dd" or "10dd".

    Returns:
        str: The matching analysis instructions followed by a JSON data block.
    """
    if forecast_type not in INSTRUCTION_FILES:
        raise ValueError('forecast_type must be "5dd" or "10dd"')

    instructions_dir = Path(__file__).resolve().parent.parent / "instructions"
    instructions_path = instructions_dir / INSTRUCTION_FILES[forecast_type]
    instructions = instructions_path.read_text(encoding="utf-8").rstrip()
    input_data = _fetch_technical_data(ticker, forecast_type)

    return (
        f"{instructions}\n\n"
        f"The following are the technical and OHLCV input data for creating "
        f"{ticker}'s {forecast_type} upside analysis\n\n"
        f"```json\n{input_data}\n```"
    )


def main() -> str:
    """
    Parse the ticker and forecast type and return the upside analysis prompt.

    Args:
        None.

    Returns:
        str: The completed upside analysis prompt.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticker", help="Stock ticker symbol, e.g. HRTA")
    parser.add_argument("forecast_type", choices=tuple(INSTRUCTION_FILES))
    args = parser.parse_args()

    return build_upside_prompt(args.ticker, args.forecast_type)


if __name__ == "__main__":
    print(main())
