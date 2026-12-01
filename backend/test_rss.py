from app.ingestion.rss.collector import collect_rss_items
from app.preprocessing.deduplication import deduplicate_items


if __name__ == "__main__":
    result = collect_rss_items()

    processed_items = deduplicate_items(result["items"])

    duplicates = [
        item for item in processed_items
        if item["is_duplicate"]
    ]

    unique_items = [
        item for item in processed_items
        if not item["is_duplicate"]
    ]

    print("Collected:", len(result["items"]))
    print("Unique:", len(unique_items))
    print("Duplicates:", len(duplicates))

    for item in unique_items[:5]:
        print("\nTitle:", item["title"])
        print("Content:", item["content"][:200])
        print("Duplicate:", item["is_duplicate"])