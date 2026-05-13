import os
import textwrap
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import pandas as pd

OUTPUT_DIR = "output"

sns.set_theme(style="darkgrid", palette="tab10")
plt.rcParams.update({
    "figure.dpi": 150,
    "figure.figsize": (12, 6),
    # Fallback chain: prefer system CJK fonts so region labels with Chinese/Japanese
    # characters render correctly instead of showing missing-glyph boxes.
    "font.sans-serif": [
        "Microsoft YaHei", "Noto Sans CJK SC", "WenQuanYi Micro Hei",
        "Arial Unicode MS", "DejaVu Sans",
    ],
    "axes.unicode_minus": False,
})


def _ensure_output():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def plot_interest_over_time(df: pd.DataFrame, title: str = "Interest Over Time") -> str:
    _ensure_output()
    fig, ax = plt.subplots()
    for col in df.columns:
        ax.plot(df.index, df[col], label=col, linewidth=2)
    ax.set_title(title, fontsize=15, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel("Interest (0–100)")
    ax.legend(title="Keyword")
    ax.yaxis.set_major_locator(mticker.MultipleLocator(20))
    fig.tight_layout()
    path = os.path.join(OUTPUT_DIR, "interest_over_time.png")
    fig.savefig(path)
    plt.close(fig)
    print(f"  Saved: {path}")
    return path


def plot_regional_heatmap(df: pd.DataFrame, top_n: int = 20, title: str = "Interest by Region") -> str:
    _ensure_output()
    # Keep top_n regions by total interest
    top_regions = df.sum(axis=1).nlargest(top_n).index
    df_top = df.loc[top_regions]

    fig, ax = plt.subplots(figsize=(10, max(6, top_n // 2)))
    sns.heatmap(
        df_top,
        annot=True,
        fmt=".0f",
        cmap="YlOrRd",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Interest (0–100)"},
    )
    ax.set_title(title, fontsize=15, fontweight="bold")
    ax.set_xlabel("Keyword")
    ax.set_ylabel("Region")
    fig.tight_layout()
    path = os.path.join(OUTPUT_DIR, "regional_heatmap.png")
    fig.savefig(path)
    plt.close(fig)
    print(f"  Saved: {path}")
    return path


def plot_rising_queries(rising: dict[str, pd.DataFrame], title: str = "Rising Related Queries") -> str:
    _ensure_output()
    keywords = [kw for kw, df in rising.items() if not df.empty]
    if not keywords:
        print("  No rising queries data to plot.")
        return ""

    n_cols = len(keywords)
    fig, axes = plt.subplots(1, n_cols, figsize=(6 * n_cols, 7))
    if n_cols == 1:
        axes = [axes]

    for ax, kw in zip(axes, keywords):
        df = rising[kw].head(10).copy()
        df["query"] = df["query"].apply(lambda x: "\n".join(textwrap.wrap(str(x), 18)))
        bars = ax.barh(df["query"][::-1], df["value"][::-1], color=sns.color_palette("tab10")[keywords.index(kw)])
        ax.set_title(kw, fontsize=13, fontweight="bold")
        ax.set_xlabel("Rising Value (%)")
        ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=8)
        ax.margins(x=0.15)

    fig.suptitle(title, fontsize=15, fontweight="bold", y=1.01)
    fig.tight_layout()
    path = os.path.join(OUTPUT_DIR, "rising_queries.png")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path}")
    return path
