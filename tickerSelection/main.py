"""Select tickers for analysis and expose a command-line entry point."""

import json
import argparse

from tickerSelection.helper import _get_both_recommendations, _get_active_tickers


def select_tickers_to_analyze(
    all_data: dict[str, dict[str, float | None]],
    n_selected: int,
) -> tuple[list[str], list[str], list[str], list[str]]:
    """
    Select up to the requested number of tickers for each window.

    Rank 5dd candidates by descending score and select those whose 5dd score
    equals or exceeds their 10dd score. Rank remaining tickers by 10dd score,
    placing missing scores last. Ties preserve input order.

    Args:
        all_data (dict[str, dict[str, float | None]]): Scores keyed by ticker,
            with "score_5dd" and "score_10dd" entries for each ticker.
        n_selected (int): Non-negative maximum number of tickers per window.
            Zero returns two empty lists.

    Returns:
        tuple[list[str], list[str]]: The 5dd and 10dd selections, in that order.
            Each list is ranked by its window's score, with no ticker shared
            between the lists.

    Raises:
        ValueError: The requested count is negative.
    """
    if n_selected < 0:
        raise ValueError("n_selected must be non-negative")
    if n_selected == 0:
        return [], []

    remaining_data = dict(all_data)
    selected_5dd = []
    sorted_5dd = sorted(
        remaining_data.items(),
        key=lambda item: (item[1]["score_5dd"] is not None, item[1]["score_5dd"]),
        reverse=True,
    )
    for ticker, scores in sorted_5dd:
        score_5dd = scores["score_5dd"]
        score_10dd = scores["score_10dd"]
        if score_5dd is not None and score_10dd is not None and score_5dd >= score_10dd:
            selected_5dd.append(ticker)
            del remaining_data[ticker]
            if len(selected_5dd) == n_selected:
                break

    sorted_10dd = sorted(
        remaining_data.items(),
        key=lambda item: (item[1]["score_10dd"] is not None, item[1]["score_10dd"]),
        reverse=True,
    )
    selected_10dd = [ticker for ticker, _ in sorted_10dd[:n_selected]]

    active_tickers = _get_active_tickers()

    selected_upside_5dd = list(set(selected_5dd).union(active_tickers['5dd']))
    selected_upside_10dd = list(set(selected_10dd).union(active_tickers['10dd']))

    return selected_upside_5dd, selected_upside_10dd, selected_5dd, selected_10dd


def main() -> None:
    """
    Read a per-window ticker limit and print the selections as JSON.

    Args:
        None.

    Returns:
        None: Writes the 5dd and 10dd ticker lists to standard output.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n_selected", type=int, help="Maximum tickers per window")
    args = parser.parse_args()
    if args.n_selected < 0:
        parser.error("n_selected must be non-negative")

    all_data = _get_both_recommendations() if args.n_selected else {}
    selected_upside_5dd, selected_upside_10dd, selected_entry_5dd, selected_entry_10dd = select_tickers_to_analyze(all_data, args.n_selected)
    print(json.dumps({
        "upside_5dd": selected_upside_5dd, "upside_10dd": selected_upside_10dd,
        "entry_5dd": selected_entry_5dd, "entry_10dd": selected_entry_10dd

    }))

if __name__ == "__main__":
    main()
