
from sqlalchemy import inspect

from app.database.database import create_tables, engine


def migrate_database():
    # Create tables that don't exist yet.
    create_tables()

    # Check existing columns before modifying anything.
    inspector = inspect(engine)

    migrations = {
        "topics": {
            "embedding": "JSON",
        },
        "clusters": {
            "topic_id": (
                "INTEGER REFERENCES topics(id)"
            ),
        },
        "feed_items": {
            "is_duplicate": (
                "BOOLEAN NOT NULL DEFAULT 0"
            ),
            "duplicate_of": (
                "VARCHAR(1000)"
            ),
        },
    }

    with engine.begin() as connection:
        for table, columns in migrations.items():
            existing_columns = {
                column["name"]
                for column in inspector.get_columns(table)
            }

            for column_name, definition in columns.items():
                if column_name not in existing_columns:
                    connection.exec_driver_sql(
                        f"ALTER TABLE {table} "
                        f"ADD COLUMN {column_name} {definition}"
                    )
                    print(f"Added {table}.{column_name}")

        connection.exec_driver_sql(
            """
            CREATE INDEX IF NOT EXISTS ix_clusters_topic_id
            ON clusters (topic_id)
            """
        )

    print("Database migration completed successfully.")


if __name__ == "__main__":
    migrate_database()
