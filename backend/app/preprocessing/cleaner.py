import html
import re
import unicodedata

from bs4 import BeautifulSoup


def clean_text(text: str | None) -> str:
    if not text:
        return ""

    # Decode HTML entities and remove HTML tags.
    text = html.unescape(text)
    text = BeautifulSoup(text, "html.parser").get_text(" ")

    # Normalize Unicode characters.
    text = unicodedata.normalize("NFKC", text)

    # Remove URLs from article text.
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # Normalize whitespace.
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def preprocess_item(item: dict) -> dict:
    processed = item.copy()

    processed["title"] = clean_text(item.get("title"))
    processed["content"] = clean_text(item.get("content"))

    return processed