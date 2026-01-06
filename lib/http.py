# components/http.py  (or wherever you keep it)

import httpx
from typing import Optional, Dict
from datetime import datetime


class HTTPResponse:
    """Container for HTTP response data"""

    def __init__(
        self,
        status_code: int,
        headers: Dict[str, str],
        body: str,
        elapsed_ms: float,
        url: str,
        method: str,
    ):
        self.status_code = status_code
        self.headers = headers
        self.body = body
        self.elapsed_ms = elapsed_ms
        self.url = url
        self.method = method
        self.timestamp = datetime.now()

    @property
    def is_success(self) -> bool:
        """Check if response was successful (2xx status code)"""
        return 200 <= self.status_code < 300

    @property
    def content_type(self) -> Optional[str]:
        """Get main content type from headers (before parameters)"""
        ct = self.headers.get("content-type", "")
        return ct.split(";")[0].strip() or None

    def __repr__(self) -> str:
        return f"<HTTPResponse {self.method} {self.status_code} {self.url}>"


class HTTPRequest:
    """Utility class with static methods for making HTTP requests"""

    @staticmethod
    async def get(
        url: str, headers: Optional[Dict[str, str]] = None, timeout: float = 30.0
    ) -> HTTPResponse:
        return await HTTPRequest._make_request(
            "GET", url, headers=headers, timeout=timeout
        )

    @staticmethod
    async def post(
        url: str,
        body: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0,
    ) -> HTTPResponse:
        return await HTTPRequest._make_request(
            "POST", url, body=body, headers=headers, timeout=timeout
        )

    @staticmethod
    async def put(
        url: str,
        body: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0,
    ) -> HTTPResponse:
        return await HTTPRequest._make_request(
            "PUT", url, body=body, headers=headers, timeout=timeout
        )

    @staticmethod
    async def delete(
        url: str, headers: Optional[Dict[str, str]] = None, timeout: float = 30.0
    ) -> HTTPResponse:
        return await HTTPRequest._make_request(
            "DELETE", url, headers=headers, timeout=timeout
        )

    @staticmethod
    async def patch(
        url: str,
        body: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0,
    ) -> HTTPResponse:
        return await HTTPRequest._make_request(
            "PATCH", url, body=body, headers=headers, timeout=timeout
        )

    @staticmethod
    async def _make_request(
        method: str,
        url: str,
        body: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0,
    ) -> HTTPResponse:
        """Core request logic used by all methods"""
        default_headers = {
            "User-Agent": "API-Cartographer/1.0",
        }

        if headers:
            default_headers.update(headers)

        # Auto-add JSON content-type for requests with body
        if body and method in ("POST", "PUT", "PATCH"):
            lowercase_headers = {k.lower(): v for k, v in default_headers.items()}
            if "content-type" not in lowercase_headers:
                default_headers["Content-Type"] = "application/json"

        start_time = datetime.now()

        try:
            async with httpx.AsyncClient(
                timeout=timeout, follow_redirects=True
            ) as client:
                response = await client.request(
                    method=method.upper(),
                    url=url,
                    headers=default_headers,
                    content=body,
                )

                elapsed_ms = (datetime.now() - start_time).total_seconds() * 1000

                return HTTPResponse(
                    status_code=response.status_code,
                    headers=dict(response.headers),
                    body=response.text,
                    elapsed_ms=elapsed_ms,
                    url=str(response.url),
                    method=method.upper(),
                )

        except httpx.TimeoutException:
            raise Exception(f"Request timed out after {timeout}s")
        except httpx.NetworkError as e:
            raise Exception(f"Network error: {str(e)}")
        except httpx.HTTPError as e:
            raise Exception(f"HTTP error: {str(e)}")
        except Exception as e:
            raise Exception(f"Request failed: {str(e)}")
