from util.db_util import DBConnection
from model.crime_record import CrimeRecord
from exception.crime_not_found_exception import CrimeNotFoundException


class CrimeRecordManagement:
    def __init__(self):
        self.db = DBConnection()
        self.cursor = self.db.get_cursor()

    def add_crime(self, suspect_name, crime_type, location, status):
        try:
            self.cursor.execute(
                "INSERT INTO CrimeRecords (suspect_name, crime_type, location, status) VALUES (?, ?, ?, ?)",
                (suspect_name, crime_type, location, status)
            )
            self.db.commit()
            return True
        except Exception:
            return False

    def update_status(self, crime_id, status):
        self.cursor.execute(
            "UPDATE CrimeRecords SET status = ? WHERE crime_id = ?",
            (status, crime_id)
        )
        self.db.commit()
        if self.cursor.rowcount == 0:
            raise CrimeNotFoundException()
        return True

    def delete_crime(self, crime_id):
        self.cursor.execute(
            "DELETE FROM CrimeRecords WHERE crime_id = ?",
            (crime_id,)
        )
        self.db.commit()
        if self.cursor.rowcount == 0:
            raise CrimeNotFoundException()
        return True

    def get_all_crimes(self):
        self.cursor.execute("SELECT * FROM CrimeRecords")
        rows = self.cursor.fetchall()
        return [CrimeRecord(r[0], r[1], r[2], r[3], r[4]) for r in rows]

    def search_by_name_and_crime_type(self, suspect_name, crime_type):
        self.cursor.execute(
            "SELECT * FROM CrimeRecords WHERE suspect_name = ? AND crime_type = ?",
            (suspect_name, crime_type)
        )
        rows = self.cursor.fetchall()
        if not rows:
            raise CrimeNotFoundException()
        return [CrimeRecord(r[0], r[1], r[2], r[3], r[4]) for r in rows]

    def filter_exclude_crime_type_and_location(self, excluded_crime_type, location):
        self.cursor.execute(
            "SELECT * FROM CrimeRecords WHERE crime_type != ? AND location = ?",
            (excluded_crime_type, location)
        )
        rows = self.cursor.fetchall()
        return [CrimeRecord(r[0], r[1], r[2], r[3], r[4]) for r in rows]

    def close_connection(self):
        self.db.close()
