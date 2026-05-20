class CrimeNotFoundException(Exception):
    def __init__(self, message="Crime record not found. Please check the crime ID, suspect name, or crime type."):
        super().__init__(message)
