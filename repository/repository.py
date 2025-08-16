import uuid

import psycopg2
import uuid
import psycopg2.extras

class Repository:
    def __init__(self, conn_link: str):
        self.conn = psycopg2.connect(conn_link)
        psycopg2.extras.register_uuid()
        self._create_tables()

    def _create_tables(self):
        with self.conn, self.conn.cursor() as cur:
            cur.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                uuid UUID PRIMARY KEY,
                message TEXT NOT NULL,
                location_long DOUBLE PRECISION NOT NULL,
                location_lat  DOUBLE PRECISION NOT NULL,
                original_poster TEXT NOT NULL
            );
            """)

            cur.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                message_uuid UUID NOT NULL REFERENCES messages(uuid) ON DELETE CASCADE,
                userid UUID NOT NULL,
                name TEXT NOT NULL,
                message TEXT NOT NULL,
                latitude DOUBLE PRECISION NOT NULL,
                longitude DOUBLE PRECISION NOT NULL
            );
            """)

    def _insert(self, MessageText, LocationTuple, MessagePoster):
        try:
            generated_uuid = uuid.uuid4()
            with self.conn, self.conn.cursor() as cur:
                insert_query = """INSERT INTO messages (uuid, message, location_long, location_lat, original_poster)
                    VALUES (%s, %s, %s, %s, %s)"""
                data_to_insert = (generated_uuid, MessageText, LocationTuple[0],LocationTuple[1], MessagePoster)
                cur.execute(insert_query, data_to_insert)
                self.conn.commit()
        except Exception as e:
            print(e)
            return None

    def _retrieve(self, uuid):
        try:
            with self.conn, self.conn.cursor() as cur:
                cur.execute("""SELECT * FROM messages WHERE uuid = %s""", (uuid,))
                return cur.fetchone()
        except Exception as e:
            print(e)