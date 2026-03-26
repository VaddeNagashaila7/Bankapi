from datetime import datetime


class Helpers:

    @staticmethod
    def get_timestamp() -> str:
        """Return current timestamp in ISO format."""
        return datetime.utcnow().isoformat()

    @staticmethod
    def success(message: str, data=None):
        return {
            "status": "success",
            "message": message,
            "data": data
        }

    @staticmethod
    def error(message: str, code: int = 400):
        """Standard error structure."""
        return {
            "status": "error",
            "code": code,
            "message": message
        }