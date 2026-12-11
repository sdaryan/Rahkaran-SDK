"""
استثناءات SDK راهکاران
Rahkaran SDK Exceptions
"""


class RahkaranError(Exception):
    """
    استثناء پایه‌ای SDK راهکاران
    Base exception for Rahkaran Client.
    """
    pass


class RahkaranAuthError(RahkaranError):
    """
    خطای احراز هویت (401/403)
    Raised when authentication fails (401/403).
    """
    pass


class RahkaranServerError(RahkaranError):
    """
    خطای سرور (5xx)
    Raised when the server returns a 5xx error.
    """
    pass


class RahkaranClientError(RahkaranError):
    """
    خطای درخواست نادرست (400)
    Raised when the client sends a bad request (400).
    """
    pass


class RahkaranNetworkError(RahkaranError):
    """
    خطای شبکه
    Raised when a network error occurs.
    """
    pass


class RahkaranTimeoutError(RahkaranError):
    """
    خطای timeout
    Raised when a request times out.
    """
    pass
