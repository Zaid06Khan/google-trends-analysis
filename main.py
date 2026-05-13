#!/usr/bin/env python3
"""Google Trends analysis CLI."""

import argparse
import sys
import time

import analysis
import visualize


DEFAULT_KEYWORDS = ["Python", "JavaScript", "Rust"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="trends",
        description="Analyze and visualize Google Trends data.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py -k "Python" "JavaScript" "Rust"
  python main.py -k "ChatGPT" "Gemini" -t "today 3-m" -r "US"
  python main.py -k "React" "Vue" "Angular" -t "2023-01-01 2024-01-01"
        """,
    )
    parser.add_argument(
        "-k", "--keywords",
        nargs="+",
        default=DEFAULT_KEYWORDS,
        metavar="KEYWORD",
        help=f"1–5 keywords to compare (default: {DEFAULT_KEYWORDS})",
    )
    parser.add_argument(
        "-t", "--timeframe",
        default="today 12-m",
        help='Time range, e.g. "today 12-m", "today 3-m", "2023-01-01 2024-01-01" (default: today 12-m)',
    )
    parser.add_argument(
        "-r", "--region",
        default="",
        metavar="GEO",
        help='ISO country code to restrict results, e.g. "US", "GB" (default: worldwide)',
    )
    parser.add_argument(
        "--top-n",
        type=int,
        default=20,
        help="Number of top regions to show in heatmap (default: 20)",
    )
    parser.add_argument(
        "--no-rising",
        action="store_true",
        help="Skip fetching related/rising queries (faster)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    keywords = args.keywords[:5]  # Google Trends supports max 5

    print(f"\nGoogle Trends Analysis")
    print(f"  Keywords : {', '.join(keywords)}")
    print(f"  Timeframe: {args.timeframe}")
    print(f"  Region   : {args.region or 'Worldwide'}")
    print()

    # --- Interest over time ---
    print("[1/3] Fetching interest over time...")
    try:
        iot_df = analysis.fetch_interest_over_time(keywords, args.timeframe, args.region)
    except Exception as exc:
        print(f"  ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"  Retrieved {len(iot_df)} data points.")
    print("\n  Summary:")
    print(analysis.summarize_interest(iot_df).to_string())
    visualize.plot_interest_over_time(iot_df, title=f"Interest Over Time — {', '.join(keywords)}")

    # --- Regional interest ---
    print("\n[2/3] Fetching interest by region...")
    time.sleep(1)
    try:
        region_df = analysis.fetch_interest_by_region(keywords, args.timeframe, args.region)
        print(f"  Retrieved {len(region_df)} regions.")
        visualize.plot_regional_heatmap(region_df, top_n=args.top_n, title=f"Regional Interest — {', '.join(keywords)}")
    except Exception as exc:
        print(f"  WARNING: Could not fetch regional data — {exc}", file=sys.stderr)

    # --- Related / rising queries ---
    if not args.no_rising:
        print("\n[3/3] Fetching related queries...")
        time.sleep(1)
        try:
            related = analysis.fetch_related_queries(keywords, args.timeframe, args.region)
            rising = analysis.top_rising_queries(related)
            visualize.plot_rising_queries(rising, title=f"Rising Queries — {', '.join(keywords)}")
        except Exception as exc:
            print(f"  WARNING: Could not fetch related queries — {exc}", file=sys.stderr)
    else:
        print("\n[3/3] Skipped related queries (--no-rising).")

    print("\nDone. Charts saved to ./output/")


if __name__ == "__main__":
    main()
