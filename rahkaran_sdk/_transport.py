"""Internal HTTP policy; ERP endpoint names and payloads belong in client.py."""
import codecs
import json
import logging
import time
from urllib.parse import urlsplit

import requests

from .exceptions import (RahkaranAuthError, RahkaranClientError, RahkaranNetworkError,
                         RahkaranServerError, RahkaranTimeoutError)

logger = logging.getLogger(__name__)


def deployment_url(value: str) -> str:
    parts = urlsplit(value)
    if (parts.scheme not in ('https', 'http') or not parts.hostname or
            parts.username is not None or '?' in value or '#' in value):
        raise ValueError('Expected an HTTP(S) deployment URL without credentials, query or fragment')
    return value.rstrip('/')


def send(session, method, url, timeout, max_attempts, backoff, options):
    attempts = max_attempts if method.upper() == 'GET' else 1
    options.setdefault('allow_redirects', False)
    for index in range(attempts):
        try:
            return session.request(method, url, timeout=timeout, **options)
        except requests.Timeout:
            raise RahkaranTimeoutError(f'Request timed out after {timeout} seconds') from None
        except requests.ConnectionError:
            if index + 1 == attempts:
                raise RahkaranNetworkError('Connection failed') from None
            delay = backoff * 2 ** index
            logger.warning('Connection failed; retrying GET in %ss (%s/%s)', delay, index + 2, attempts)
            time.sleep(delay)
        except requests.RequestException:
            raise RahkaranNetworkError('HTTP request failed') from None


def decode(response):
    status = response.status_code
    if 300 <= status < 400:
        raise RahkaranClientError(f'Unexpected redirect ({status}); check base_url')
    if status in (401, 403):
        raise RahkaranAuthError(f'Unauthorized ({status})')
    if status >= 500:
        raise RahkaranServerError(f'Server error ({status})')
    if status >= 400:
        raise RahkaranClientError(f'Client error ({status})')
    if not response.content:
        return {}
    try:
        # Avoid decoding every successful response twice just to check for a BOM.
        if response.content.startswith(codecs.BOM_UTF8):
            return json.loads(response.content)
        return response.json()
    except ValueError:
        logger.warning('Expected JSON but received non-JSON content')
        return {'raw_text': response.text}
