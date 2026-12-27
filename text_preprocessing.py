"""Shared text preprocessing for training and the Streamlit application."""

import re


URL_PATTERN = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
NON_ALPHANUMERIC_PATTERN = re.compile(r"[^a-z0-9\s]")


def clean_text(text: str) -> str:
    """Convert text to lowercase, replace URLs, and keep letters and digits."""
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = URL_PATTERN.sub(" url ", text)
    text = NON_ALPHANUMERIC_PATTERN.sub(" ", text)
    return " ".join(text.split())
