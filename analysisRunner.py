"""Run Hermes upside analyses and entry strategies for selected tickers."""

import os
import sys
import json
import shutil
import subprocess
from collections.abc import Collection
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv

from promptBuilder.entry_strategy import build_entry_strategy_prompt

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")

PYTHON = sys.executable
HERMES_BIN = os.environ["HERMES_BIN"]
UPSIDE_ANALYSIS_OUTPUT_DIR = PROJECT_ROOT / os.environ["UPSIDE_ANALYSIS_OUTPUT_DIR"]
ENTRY_STRATEGY_OUTPUT_DIR = PROJECT_ROOT / (
    os.getenv("ENTRY_STRATEGY_OUTPUT_DIR") or "entryStrategy"
)
MODEL = os.getenv("UPSIDE_ANALYSIS_MODEL")
TICKER_COUNT = os.environ["TICKER_COUNT"]

# Map each horizon to its own Hermes profile to avoid SQLite state.db contention
HORIZON_PROFILES = {
    "5dd": os.environ["HERMES_PROFILE_5DD"],
    "10dd": os.environ["HERMES_PROFILE_10DD"],
}


def run_cmd(args: list[str], timeout: int = 300) -> str:
    """
    (Internal Helper) Run a command and capture its standard output.

    Args:
        args (list[str]): Executable followed by its command-line arguments.
        timeout (int): Maximum runtime in seconds. Defaults to 300.

    Returns:
        str: Standard output with leading and trailing whitespace removed.
    """
    result = subprocess.run(
        args,
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=True,
        timeout=timeout,
    )
    return result.stdout.strip()


def run_hermes(profile: str, prompt: str) -> str:
    """Run a prompt using the given Hermes profile and configured model."""
    cmd = [
        HERMES_BIN,
        "-p", profile,
        "chat",
        "-q", prompt,
        "--source", "tool",
    ]
    if MODEL:
        cmd.extend(["--model", MODEL])

    return run_cmd(cmd, timeout=1200)


def run_horizon(
    horizon: str,
    tickers: list[str],
    run_date: str,
    *,
    entry_tickers: Collection[str] = (),
) -> list[str]:
    """
    Run upside analyses and any requested entry strategies for one horizon.

    Args:
        horizon (str): Forecast horizon, either `5dd` or `10dd`.
        tickers (list[str]): Ticker symbols to analyze for upside in order.
        run_date (str): Date prefix for report filenames in YYYY-MM-DD format.
        entry_tickers (Collection[str]): Tickers that also need an entry strategy.

    Returns:
        list[str]: Identifiers in `horizon:ticker` format for successfully saved
            upside reports.
    """
    profile = HORIZON_PROFILES[horizon]
    completed = []

    for ticker in tickers:
        print(f"[{datetime.now().isoformat()}] [{horizon}] Starting {ticker}...")
        report_name = f"{run_date}_{ticker}_{horizon}.md"
        stage = "Upside analysis"
        try:
            upside_prompt = run_cmd(
                [PYTHON, "-m", "promptBuilder.upside_analysis", ticker, horizon]
            )
            upside_analysis = run_hermes(profile, upside_prompt)

            upside_file = UPSIDE_ANALYSIS_OUTPUT_DIR / report_name
            upside_file.write_text(upside_analysis, encoding="utf-8")
            print(f"[{horizon}] Saved: {upside_file}")
            completed.append(f"{horizon}:{ticker}")

            if ticker not in entry_tickers:
                continue

            stage = "Entry strategy"
            print(f"[{horizon}] Starting entry strategy for {ticker}...")
            entry_prompt = build_entry_strategy_prompt(horizon, upside_analysis)
            entry_strategy = run_hermes(profile, entry_prompt)

            entry_file = ENTRY_STRATEGY_OUTPUT_DIR / report_name
            entry_file.write_text(entry_strategy, encoding="utf-8")
            print(f"[{horizon}] Saved: {entry_file}")

        except subprocess.TimeoutExpired:
            print(f"[{horizon}] ERROR: {stage} for {ticker} timed out.", file=sys.stderr)
        except Exception as e:
            print(f"[{horizon}] ERROR: {stage} for {ticker} failed: {e}", file=sys.stderr)

    return completed


def reset_output_directories(*directories: Path) -> None:
    """Empty the report directories and create any that are missing."""
    resolved_dirs = set()
    for directory in directories:
        resolved = directory.resolve()
        if directory.is_symlink() or PROJECT_ROOT.is_relative_to(resolved):
            raise ValueError(f"Refusing to clear report directory: {directory}")
        if resolved.exists() and not resolved.is_dir():
            raise NotADirectoryError(f"Report directory is not a directory: {directory}")
        resolved_dirs.add(resolved)

    for directory in sorted(resolved_dirs, key=lambda path: len(path.parts)):
        directory.mkdir(parents=True, exist_ok=True)
        for child in directory.iterdir():
            if not child.is_symlink() and child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()


def main() -> None:
    """
    Select tickers once and run the two forecast horizons in parallel.

    Args:
        None.

    Returns:
        None: Reports are written to the configured output directories.
    """
    reset_output_directories(UPSIDE_ANALYSIS_OUTPUT_DIR, ENTRY_STRATEGY_OUTPUT_DIR)
    run_date = datetime.now().strftime("%Y-%m-%d")

    raw_json = run_cmd([PYTHON, "-m", "tickerSelection.main", TICKER_COUNT])
    selection = json.loads(raw_json)

    # selection = {
    #     "upside_5dd": ['BBCA'], 
    #     "upside_10dd": ['BBCA', 'BMRI'],
    #     "entry_5dd": ['BBCA'], 
    #     "entry_10dd": ['BBCA']
    # }

    with ThreadPoolExecutor(max_workers=len(HORIZON_PROFILES)) as executor:
        futures = {
            executor.submit(
                run_horizon,
                horizon,
                selection.get(f"upside_{horizon}", selection.get(horizon, [])),
                run_date,
                entry_tickers=set(selection.get(f"entry_{horizon}", [])),
            ): horizon
            for horizon in HORIZON_PROFILES
        }

        for future in as_completed(futures):
            horizon = futures[future]
            try:
                done = future.result()
                print(f"[{horizon}] Finished batch: {done}")
            except Exception as e:
                print(f"[{horizon}] Worker crashed: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
