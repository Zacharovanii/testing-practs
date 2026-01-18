class AppException(Exception):
    status_code: int = 400
    message: str = "Application error"
    code: str | None = None

    def __init__(self, message: str | None = None):
        if message:
            self.message = message
