import time
import pandas as pd
from pytrends.request import TrendReq


def build_client(hl: str = "en-US", tz: int = 360) -> TrendReq:
    return TrendReq(hl=hl, tz=tz, timeout=(10, 25), retries=2, backoff_factor=0.5)


def fetch_interest_over_time(
    keywords: list[str],
    timeframe: str = "today 12-m",
    geo: str = "",
) -> pd.DataFrame:
    pytrends = build_client()
    pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=geo)
    df = pytrends.interest_over_time()
    if df.empty:
        raise ValueError("No interest-over-time data returned. Try different keywords or timeframe.")
    if "isPartial" in df.columns:
        df = df.drop(columns=["isPartial"])
    return df


def fetch_interest_by_region(
    keywords: list[str],
    timeframe: str = "today 12-m",
    geo: str = "",
    resolution: str = "COUNTRY",
) -> pd.DataFrame:
    pytrends = build_client()
    pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=geo)
    df = pytrends.interest_by_region(resolution=resolution, inc_low_vol=True, inc_geo_code=False)
    df = df[(df != 0).any(axis=1)]
    return df


def fetch_related_queries(
    keywords: list[str],
    timeframe: str = "today 12-m",
    geo: str = "",
) -> dict[str, dict[str, pd.DataFrame]]:
    pytrends = build_client()
    results: dict[str, dict[str, pd.DataFrame]] = {}
    for kw in keywords:
        pytrends.build_payload([kw], cat=0, timeframe=timeframe, geo=geo)
        time.sleep(1)
        related = pytrends.related_queries()
        results[kw] = {
            "top": related[kw]["top"] if related[kw]["top"] is not None else pd.DataFrame(),
            "rising": related[kw]["rising"] if related[kw]["rising"] is not None else pd.DataFrame(),
        }
    return results


def top_rising_queries(related: dict[str, dict[str, pd.DataFrame]], n: int = 10) -> dict[str, pd.DataFrame]:
    rising: dict[str, pd.DataFrame] = {}
    for kw, data in related.items():
        df = data["rising"]
        if not df.empty:
            rising[kw] = df.head(n)
    return rising


def summarize_interest(df: pd.DataFrame) -> pd.DataFrame:
    return df.describe().T[["mean", "std", "min", "max"]].round(2)
