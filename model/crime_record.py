class CrimeRecord:
    def __init__(self, crime_id, suspect_name, crime_type, location, status):
        self.crime_id = crime_id
        self.suspect_name = suspect_name
        self.crime_type = crime_type
        self.location = location
        self.status = status

    def __str__(self):
        return f"{self.crime_id} {self.suspect_name} {self.crime_type} {self.location} {self.status}"
