from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import FeedItem, Cluster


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
