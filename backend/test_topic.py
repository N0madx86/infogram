
from app.database.database import SessionLocal
from app.services.topic_manager import get_or_create_topic


def test_topic_manager():
    db = SessionLocal()

    try:
        topic1 = get_or_create_topic(
            db, "Artificial Intelligence"
        )

        topic2 = get_or_create_topic(
            db, "ARTIFICIAL INTELLIGENCE"
        )

        print("First topic ID:", topic1.id)
        print("Second topic ID:", topic2.id)
        print("Same topic:", topic1.id == topic2.id)

    finally:
        db.close()


if __name__ == "__main__":
    test_topic_manager()
