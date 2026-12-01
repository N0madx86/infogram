from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class Cluster(Base):
    __tablename__ = "clusters"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)

    item_count: Mapped[int] = mapped_column(Integer, default=0)
    positive_pct: Mapped[float] = mapped_column(Float, default=0.0)
    negative_pct: Mapped[float] = mapped_column(Float, default=0.0)
    neutral_pct: Mapped[float] = mapped_column(Float, default=0.0)
    sarcasm_pct: Mapped[float] = mapped_column(Float, default=0.0)

    dominant_sentiment: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    feed_items: Mapped[list["FeedItem"]] = relationship(
        back_populates="cluster"
    )


class FeedItem(Base):
    __tablename__ = "feed_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    source_name: Mapped[str] = mapped_column(String(100))
    source_type: Mapped[str] = mapped_column(String(30))

    title: Mapped[str] = mapped_column(String(500))
    url: Mapped[str] = mapped_column(String(1000), unique=True)

    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    content_type: Mapped[str | None] = mapped_column(String(30))

    published_at: Mapped[datetime | None] = mapped_column(
        DateTime, nullable=True
    )
    collected_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    sentiment: Mapped[str | None] = mapped_column(String(20), nullable=True)
    sarcasm: Mapped[bool | None] = mapped_column(Boolean, nullable=True)

    cluster_id: Mapped[int | None] = mapped_column(
        ForeignKey("clusters.id"), nullable=True
    )

    cluster: Mapped["Cluster | None"] = relationship(
        back_populates="feed_items"
    )
