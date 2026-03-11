"""Typed exceptions for ZevPay API errors."""

from typing import Any, Dict, Optional


class ZevPayError(Exception):
    """Base exception for all ZevPay errors."""

    def __init__(
        self,
        message: str = "",
        status_code: int = 0,
        error_code: str = "",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code
        self.details = details


class ValidationError(ZevPayError):
    """400 — Invalid request parameters."""

    def __init__(
        self,
        message: str = "Validation failed",
        error_code: str = "VALIDATION_ERROR",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message, 400, error_code, details)


class AuthenticationError(ZevPayError):
    """401 — Invalid or missing API key."""

    def __init__(
        self,
        message: str = "Invalid or missing API key",
        error_code: str = "AUTHENTICATION_ERROR",
    ):
        super().__init__(message, 401, error_code)


class ForbiddenError(ZevPayError):
    """403 — Insufficient permissions."""

    def __init__(
        self,
        message: str = "Insufficient permissions",
        error_code: str = "PERMISSION_ERROR",
    ):
        super().__init__(message, 403, error_code)


class NotFoundError(ZevPayError):
    """404 — Resource not found."""

    def __init__(
        self,
        message: str = "Resource not found",
        error_code: str = "NOT_FOUND",
    ):
        super().__init__(message, 404, error_code)


class ConflictError(ZevPayError):
    """409 — Duplicate resource."""

    def __init__(
        self,
        message: str = "Duplicate resource",
        error_code: str = "CONFLICT",
    ):
        super().__init__(message, 409, error_code)


class RateLimitError(ZevPayError):
    """429 — Too many requests."""

    def __init__(
        self,
        message: str = "Too many requests",
        error_code: str = "RATE_LIMIT_EXCEEDED",
        retry_after: Optional[int] = None,
    ):
        super().__init__(message, 429, error_code)
        self.retry_after = retry_after


class ApiError(ZevPayError):
    """500+ — Server error."""

    def __init__(
        self,
        message: str = "Internal server error",
        status_code: int = 500,
        error_code: str = "API_ERROR",
    ):
        super().__init__(message, status_code, error_code)
