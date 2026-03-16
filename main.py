#!/usr/bin/env python3
"""
main.py – CLI entry point for Web Price Tracker.

Usage:
    python main.py <URL> <TARGET_PRICE> [OPTIONS]
"""

import sys
import argparse

from tracker.scraper import fetch_page, parse_title, parse_price
from tracker.alert import check_price_drop, display_alert
from tracker.storage import log_price


def build_parser() -> argparse.ArgumentParser:
    """Construct and return the argument parser."""
    parser = argparse.ArgumentParser(
        prog="web_price_tracker",
        description="Track a product price and alert when it drops below your target.",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument(
        "url",
        help="Full URL of the product page to track.",
    )
    parser.add_argument(
        "target",
        type=float,
        help="Alert threshold price (e.g. 49.99). Alert fires when current < target.",
    )
    parser.add_argument(
        "--price-selector",
        default=".price",
        metavar="SELECTOR",
        help="CSS selector for the price element.\nDefault: '.price'",
    )
    parser.add_argument(
        "--title-selector",
        default="h1",
        metavar="SELECTOR",
        help="CSS selector for the product title element.\nDefault: 'h1'",
    )
    parser.add_argument(
        "--log",
        action="store_true",
        help="Save each check to 'price_history.csv' for historical tracking.",
    )
    parser.add_argument(
        "--log-file",
        default="price_history.csv",
        metavar="FILE",
        help="Custom CSV file path for price history logs.\nDefault: price_history.csv",
    )
    return parser


def run(args: argparse.Namespace) -> int:
    """Core execution logic. Returns exit code: 0 = success, 1 = failure."""
    html = fetch_page(args.url)
    if html is None:
        print("[FATAL] Could not retrieve page. Exiting.", file=sys.stderr)
        return 1

    title = parse_title(html, args.title_selector)
    price = parse_price(html, args.price_selector)

    if price is None:
        print(
            "[FATAL] Could not extract price. "
            "Try a different --price-selector.",
            file=sys.stderr,
        )
        return 1

    result = check_price_drop(
        url=args.url,
        title=title,
        current_price=price,
        target_price=args.target,
    )
    display_alert(result)

    if args.log:
        log_price(
            url=args.url,
            title=title,
            current_price=price,
            target_price=args.target,
            alert_triggered=result.dropped,
            log_file=args.log_file,
        )

    return 0


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    sys.exit(run(args))


if __name__ == "__main__":
    main()
