"""Build a stock entry strategy prompt from a completed upside analysis."""

import argparse
import re
import sys
from pathlib import Path


INSTRUCTION_FILES = {
    "5dd": "stock-entry-strategy-5-instructions.md",
    "10dd": "stock-entry-strategy-10-instructions.md",
}


def build_entry_strategy_prompt(forecast_type: str, upside_analysis: str) -> str:
    """Combine the horizon's entry instructions with the Markdown upside report."""
    if forecast_type not in INSTRUCTION_FILES:
        raise ValueError('forecast_type must be "5dd" or "10dd"')

    instructions_dir = Path(__file__).resolve().parent.parent / "instructions"
    instructions_path = instructions_dir / INSTRUCTION_FILES[forecast_type]
    instructions = instructions_path.read_text(encoding="utf-8").rstrip()

    # Keep any code fences in the report inside the surrounding Markdown block.
    longest_backtick_run = max(map(len, re.findall(r"`+", upside_analysis)), default=0)
    fence = "`" * max(3, longest_backtick_run + 1)
    return (
        f"{instructions}\n\n"
        f"## Stock-analysis report `[ANALYSIS_REPORT]`\n\n"
        f"{fence}markdown\n{upside_analysis}\n{fence}"
    )


def main() -> str:
    """Read the forecast type and the Markdown report from standard input."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("forecast_type", choices=tuple(INSTRUCTION_FILES))
    args = parser.parse_args()

    return build_entry_strategy_prompt(args.forecast_type, sys.stdin.read())


if __name__ == "__main__":
    print(main())
