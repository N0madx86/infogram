
import re

from sqlalchemy.orm import Session

from app.database.repository import TopicRepository


def normalize_topic_name(name: str) -> str:
    """
    Convert topic names into a consistent format
    so minor formatting differences don't create duplicates.
    """
    name = name.lower().strip()
    name = re.sub(r"[^\w\s]", "", name)
    name = re.sub(r"\s+", " ", name)

    return name


def get_or_create_topic(db: Session, topic_name: str):
    """
    Retrieve an existing topic or create a new one.
    """
    normalized_name = normalize_topic_name(topic_name)

    if not normalized_name:
        raise ValueError("Topic name cannot be empty.")

    topic = TopicRepository.get_by_name(
        db, normalized_name
    )

    if topic:
        return topic

    return TopicRepository.create(
        db,
        name=topic_name.strip(),
        normalized_name=normalized_name
    )
