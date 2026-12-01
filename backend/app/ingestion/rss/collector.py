from app.ingestion.rss.parser import parse_feed
from app.ingestion.rss.sources import RSS_SOURCES


def collect_rss_items():
    all_items = []
    failed_sources = []

    for source in RSS_SOURCES:
        try:
            items = parse_feed(source)
            all_items.extend(items)

            print(
                f"{source['name']}: collected {len(items)} items"
            )

        except Exception as error:
            failed_sources.append({
                "source": source["name"],
                "error": str(error)
            })

            print(f"{source['name']} failed: {error}")

    return {
        "items": all_items,
        "failed_sources": failed_sources
    }