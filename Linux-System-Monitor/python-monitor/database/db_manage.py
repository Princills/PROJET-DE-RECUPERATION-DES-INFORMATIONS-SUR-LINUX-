import sqlite3
from pathlib import Path
from datetime import datetime


class DatabaseManager:

    def __init__(self):

        Path("database").mkdir(
            exist_ok=True
        )

        self.db_path = (
            "database/monitoring.db"
        )

        self.connection = sqlite3.connect(
            self.db_path
        )

        self.create_tables()

    def create_tables(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS monitoring
            (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                timestamp TEXT,

                cpu REAL,

                ram REAL,

                disk REAL,

                upload REAL,

                download REAL
            )
            """
        )

        self.connection.commit()

    def insert_metrics(
        self,
        cpu,
        ram,
        disk,
        upload,
        download
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            INSERT INTO monitoring
            (
                timestamp,
                cpu,
                ram,
                disk,
                upload,
                download
            )
            VALUES
            (
                ?,?,?,?,?,?
            )
            """,
            (
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                cpu,
                ram,
                disk,
                upload,
                download
            )
        )

        self.connection.commit()

    def get_last_records(
        self,
        limit=100
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM monitoring
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        )

        return cursor.fetchall()

    def delete_all(self):

        cursor = self.connection.cursor()

        cursor.execute(
            "DELETE FROM monitoring"
        )

        self.connection.commit()

    def close(self):

        self.connection.close()
