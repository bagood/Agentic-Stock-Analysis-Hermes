"""Run Hermes upside analyses and save one Markdown report per successful ticker."""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(PROJECT_ROOT / ".env")

PYTHON = sys.executable
HERMES_BIN = os.environ["HERMES_BIN"]
UPSIDE_ANALYSIS_OUTPUT_DIR = PROJECT_ROOT / os.environ["UPSIDE_ANALYSIS_OUTPUT_DIR"]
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


def run_horizon(horizon: str, tickers: list[str], run_date: str) -> list[str]:
    """
    (Internal Helper) Run Hermes analyses for one forecast horizon and save the reports.

    Args:
        horizon (str): Forecast horizon, either `5dd` or `10dd`.
        tickers (list[str]): Ticker symbols to analyze in order.
        run_date (str): Date prefix for report filenames in YYYY-MM-DD format.

    Returns:
        list[str]: Identifiers in `horizon:ticker` format for reports saved
            successfully. An empty list means no reports were saved.
    """
    profile = HORIZON_PROFILES[horizon]
    completed = []

    for ticker in tickers:
        print(f"[{datetime.now().isoformat()}] [{horizon}] Starting {ticker}...")
        try:
            prompt = run_cmd(
                [PYTHON, "-m", "promptBuilder.upside_analysis", ticker, horizon]
            )

            cmd = [
                HERMES_BIN,
                "-p", profile,
                "chat",
                "-q", prompt,
                "--source", "tool",
            ]
            if MODEL:
                cmd.extend(["--model", MODEL])

            analysis = run_cmd(cmd, timeout=1200)

            out_file = UPSIDE_ANALYSIS_OUTPUT_DIR / f"{run_date}_{ticker}_{horizon}.md"
            out_file.write_text(analysis, encoding="utf-8")
            print(f"[{horizon}] Saved: {out_file}")
            completed.append(f"{horizon}:{ticker}")
        except subprocess.TimeoutExpired:
            print(f"[{horizon}] ERROR: {ticker} timed out.", file=sys.stderr)
        except Exception as e:
            print(f"[{horizon}] ERROR: {ticker} failed: {e}", file=sys.stderr)

    return completed


def main() -> None:
    """
    Select tickers once and run the two forecast horizons in parallel.

    Args:
        None.

    Returns:
        None: Reports are written to the configured output directory.
    """
    UPSIDE_ANALYSIS_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    run_date = datetime.now().strftime("%Y-%m-%d")

    # 1. Select tickers once for both horizons
    raw_json = run_cmd([PYTHON, "-m", "tickerSelection.main", TICKER_COUNT])
    selection = json.loads(raw_json)

    # 2. Run 5dd and 10dd in parallel (1 worker thread per horizon)
    with ThreadPoolExecutor(max_workers=len(HORIZON_PROFILES)) as executor:
        futures = {
            executor.submit(
                run_horizon, horizon, selection.get(horizon, []), run_date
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
