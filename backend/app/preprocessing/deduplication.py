import hashlib
import re

from app.preprocessing.cleaner import preprocess_item


def create_fingerprint(item: dict) -> str:
    text = f"{item['title']} {item['content']}".lower()

    # Normalize whitespace and punctuation for comparison.
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def deduplicate_items(items: list[dict]) -> list[dict]:
    seen_urls = {}
    seen_fingerprints = {}

    results = []

    for item in items:
        processed = preprocess_item(item)

        url = processed["url"]
        fingerprint = create_fingerprint(processed)

        duplicate_of = None

        if url in seen_urls:
            duplicate_of = seen_urls[url]

        elif fingerprint in seen_fingerprints:
            duplicate_of = seen_fingerprints[fingerprint]

        else:
            seen_urls[url] = url
            seen_fingerprints[fingerprint] = url

        processed["is_duplicate"] = duplicate_of is not None
        processed["duplicate_of"] = duplicate_of

        results.append(processed)

    return results