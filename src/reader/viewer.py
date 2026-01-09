"""Functions for displaying the Real Python feed."""

# Standard library imports
from typing import List, Optional


def show(article: str) -> None:
    """Show one article."""
    print(article)


def show_list(site: str, titles: List[str], limit: Optional[int] = None) -> None:
    """Show list of articles."""
    print(f"The latest tutorials from {site}")

    if limit is not None:
        titles = titles[:limit]

    for article_id, title in enumerate(titles):
        print(f"{article_id:>3} {title}")
