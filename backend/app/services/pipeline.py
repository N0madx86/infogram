from datetime import datetime

from app.database.database import SessionLocal
from app.database.repository import FeedRepository
from app.ingestion.rss.collector import collect_rss_items
from app.preprocessing.deduplication import deduplicate_items


class PipelineService:

    def __init__(self):
        self.is_running = False
        self.last_run = None
        self.last_status = "Not started"

    def get_status(self):
        return {
            "is_running": self.is_running,
            "last_run": self.last_run,
            "last_status": self.last_status
        }

    def run_pipeline(self):
        if self.is_running:
            return {"message": "Pipeline is already running"}

        self.is_running = True

        try:
            # Step 1: Collect RSS items
            collection = collect_rss_items()
            raw_items = collection["items"]

            # Step 2: Clean and identify duplicates
            processed_items = deduplicate_items(raw_items)

            # Step 3: Save items to the database
            db = SessionLocal()

            try:
                result = FeedRepository.save_many(
                    db,
                    processed_items
                )
            finally:
                db.close()

            self.last_run = datetime.now().isoformat()
            self.last_status = "Completed"

            return {
                "collected": len(raw_items),
                "processed": len(processed_items),
                "saved": result["saved"],
                "skipped": result["skipped"],
                "failed_sources": collection["failed_sources"]
            }

        except Exception as error:
            self.last_status = f"Failed: {error}"
            raise

        finally:
            self.is_running = False