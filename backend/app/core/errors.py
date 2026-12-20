"""Typy błędów aplikacyjnych używane do spójnych odpowiedzi API."""


class ApplicationError(Exception):
    """Jawny błąd aplikacyjny bez ujawniania szczegółów implementacji."""

    status_code = 400
    code = "application_error"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
