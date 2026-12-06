from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import (
    FeedItem,
    Cluster,
    Topic,
    DailyTrend,
    TopicTrend,
)

class FeedRepository:

    @staticmethod
    def get_by_url(db: Session, url: str):
        return db.scalar(
            select(FeedItem).where(FeedItem.url == url)
        )

    @staticmethod
    def create(db: Session, item_data: dict):
        item = FeedItem(**item_data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def get_all(db: Session, limit: int = 100):
        return db.scalars(
            select(FeedItem)
            .order_by(FeedItem.collected_at.desc())
            .limit(limit)
        ).all()

    @staticmethod
    def save_many(db: Session, items: list[dict]):
        saved_count = 0
        skipped_count = 0

        try:
            for item_data in items:
                existing = db.scalar(
                    select(FeedItem).where(
                        FeedItem.url == item_data["url"]
                    )
                )

                if existing:
                    skipped_count += 1
                    continue

                item = FeedItem(**item_data)
                db.add(item)
                saved_count += 1

            db.commit()

        except Exception:
            db.rollback()
            raise

        return {
            "saved": saved_count,
            "skipped": skipped_count
        }


class ClusterRepository:

    @staticmethod
    def create(db: Session, cluster_data: dict):
        cluster = Cluster(**cluster_data)

        db.add(cluster)
        db.commit()
        db.refresh(cluster)

        return cluster

    @staticmethod
    def get_by_id(db: Session, cluster_id: int):
        return db.get(Cluster, cluster_id)

    @staticmethod
    def get_all(db: Session, limit: int = 100):
        return db.scalars(
            select(Cluster)
            .order_by(Cluster.created_at.desc())
            .limit(limit)
        ).all()


class TopicRepository:

    @staticmethod
    def get_by_name(db: Session, normalized_name: str):
        return db.scalar(
            select(Topic).where(
                Topic.normalized_name == normalized_name
            )
        )

    @staticmethod
    def create(db: Session, name: str, normalized_name: str):
        topic = Topic(
            name=name,
            normalized_name=normalized_name
        )
        db.add(topic)
        db.commit()
        db.refresh(topic)
        return topic

    @staticmethod
    def get_all(db: Session, limit: int = 100):
        return db.scalars(
            select(Topic)
            .where(Topic.is_active == True)
            .order_by(Topic.created_at.desc())
            .limit(limit)
        ).all()


class TrendRepository:

    @staticmethod
    def save_daily_trend(
        db: Session,
        recorded_date: date,
        content_type: str,
        trend_data: dict
    ):
        trend = db.scalar(
            select(DailyTrend).where(
                DailyTrend.recorded_date == recorded_date,
                DailyTrend.content_type == content_type
            )
        )

        if trend:
            for key, value in trend_data.items():
                setattr(trend, key, value)
        else:
            trend = DailyTrend(
                recorded_date=recorded_date,
                content_type=content_type,
                **trend_data
            )
            db.add(trend)

        db.commit()
        db.refresh(trend)
        return trend

    @staticmethod
    def save_topic_trend(
        db: Session,
        topic_id: int,
        recorded_date: date,
        content_type: str,
        trend_data: dict
    ):
        trend = db.scalar(
            select(TopicTrend).where(
                TopicTrend.topic_id == topic_id,
                TopicTrend.recorded_date == recorded_date,
                TopicTrend.content_type == content_type
            )
        )

        if trend:
            for key, value in trend_data.items():
                setattr(trend, key, value)
        else:
            trend = TopicTrend(
                topic_id=topic_id,
                recorded_date=recorded_date,
                content_type=content_type,
                **trend_data
            )
            db.add(trend)

        db.commit()
        db.refresh(trend)
        return trend

    @staticmethod
    def get_daily_trends(
        db: Session,
        content_type: str = "all",
        limit: int = 30
    ):
        return db.scalars(
            select(DailyTrend)
            .where(DailyTrend.content_type == content_type)
            .order_by(DailyTrend.recorded_date.desc())
            .limit(limit)
        ).all()

    @staticmethod
    def get_topic_trends(
        db: Session,
        topic_id: int,
        content_type: str = "all",
        limit: int = 30
    ):
        return db.scalars(
            select(TopicTrend)
            .where(
                TopicTrend.topic_id == topic_id,
                TopicTrend.content_type == content_type
            )
            .order_by(TopicTrend.recorded_date.desc())
            .limit(limit)
        ).all()
