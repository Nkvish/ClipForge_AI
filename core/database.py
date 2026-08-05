from pathlib import Path
import sqlite3

DATABASE_FOLDER = Path("database")
DATABASE_FOLDER.mkdir(exist_ok=True)

DB_FILE = DATABASE_FOLDER / "clipforge.db"


class Database:

    def __init__(self):

        self.conn = sqlite3.connect(DB_FILE, check_same_thread=False)

        self.cur = self.conn.cursor()

    def initialize(self):

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS videos(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            youtube_url TEXT UNIQUE,

            title TEXT,

            status TEXT,

            created_at TEXT

        )
        """)

        self.conn.commit()

    def get_pending(self):

        self.cur.execute("""

        SELECT *

        FROM videos

        WHERE status='NEW'

        """)

        return self.cur.fetchall()

    def add_video(self, url):

        self.cur.execute("""

        INSERT OR IGNORE INTO videos

        (youtube_url,status)

        VALUES(?,?)

        """,(url,"NEW"))

        self.conn.commit()

    def mark_processing(self,id):

        self.cur.execute("""

        UPDATE videos

        SET status='PROCESSING'

        WHERE id=?

        """,(id,))

        self.conn.commit()


database=Database()