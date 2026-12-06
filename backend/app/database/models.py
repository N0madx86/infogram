from datetime import datetime

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    JSON,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(200))

    normalized_name: Mapped[str] = mapped_column(
        String(200), unique=True, index=True
    )

    # Stores the MiniLM embedding representing this topic
    embedding: Mapped[list[float] | None] = mapped_column(
        JSON, nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    clusters: Mapped[list["Cluster"]] = relationship(
        back_populates="topic"
    )

    trends: Mapped[list["TopicTrend"]] = relationship(
        back_populates="topic"
    )


class Cluster(Base):
    __tablename__ = "clusters"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    topic_id: Mapped[int | None] = mapped_column(
        ForeignKey("topics.id"), nullable=True, index=True
    )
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

    topic: Mapped["Topic | None"] = relationship(
        back_populates="clusters"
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

    sentiment: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )
    sarcasm: Mapped[bool | None] = mapped_column(
        Boolean, nullable=True
    )

    is_duplicate: Mapped[bool] = mapped_column(
        Boolean, default=False
    )
    duplicate_of: Mapped[str | None] = mapped_column(
        String(1000), nullable=True
    )

    cluster_id: Mapped[int | None] = mapped_column(
        ForeignKey("clusters.id"), nullable=True, index=True
    )
    cluster: Mapped["Cluster | None"] = relationship(
        back_populates="feed_items"
    )


class DailyTrend(Base):
    __tablename__ = "daily_trends"

    __table_args__ = (
        UniqueConstraint(
            "recorded_date",
            "content_type",
            name="uq_daily_trend_date_type",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    recorded_date: Mapped[datetime] = mapped_column(Date, index=True)
    content_type: Mapped[str] = mapped_column(String(20))

    total_items: Mapped[int] = mapped_column(Integer, default=0)
    source_count: Mapped[int] = mapped_column(Integer, default=0)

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


class TopicTrend(Base):
    __tablename__ = "topic_trends"

    __table_args__ = (
        UniqueConstraint(
            "topic_id",
            "recorded_date",
            "content_type",
            name="uq_topic_trend_date_type",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    topic_id: Mapped[int] = mapped_column(
        ForeignKey("topics.id"), index=True
    )
    recorded_date: Mapped[datetime] = mapped_column(Date, index=True)
    content_type: Mapped[str] = mapped_column(String(20))

    item_count: Mapped[int] = mapped_column(Integer, default=0)
    source_count: Mapped[int] = mapped_column(Integer, default=0)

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

    topic: Mapped["Topic"] = relationship(
        back_populates="trends"
    )
