"""Privacy-preserving browser routing decision helper; does not open pages.

Callers must re-check robots.txt, terms, URL and authorization on every redirect.
No fallback after an explicit access denial, CAPTCHA or rate limit.
"""
from enum import Enum
from urllib.parse import urlsplit
import ipaddress

class Route(str, Enum):
    PLAYWRIGHT = "playwright"
    BROWSER_USE_HARNESS = "browser-use-harness"
    OBSCURA = "obscura"
    STOP = "stop"

def candidate_url(url: str) -> bool:
    """Reject unsafe URL syntax/literals; DNS and redirect safety are caller gates."""
    try:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.username or parsed.password or parsed.port not in (None, 443):
            return False
        if parsed.query or parsed.fragment:
            return False  # prevent tokens or PII in query strings
        host = (parsed.hostname or "").rstrip(".").lower()
        if not host or "." not in host or host.endswith((".local", ".internal", ".localhost", ".test", ".invalid", ".onion")):
            return False
        try:
            ipaddress.ip_address(host)
            return False  # no IP literals, regardless of address family
        except ValueError:
            pass
        return True
    except (ValueError, TypeError, AttributeError):
        return False

def choose_route(url: str, *, public_authorized: bool, robots_allowed: bool,
                 terms_allowed: bool, dns_public_verified: bool,
                 current: Route | None = None, failure: str | None = None,
                 status_code: int | None = None, captcha: bool = False) -> Route:
    if not (candidate_url(url) and public_authorized and robots_allowed and terms_allowed and dns_public_verified):
        return Route.STOP
    if captcha or status_code in (401, 403, 407, 429, 451) or failure in ("auth", "blocked", "rate_limit", "captcha"):
        return Route.STOP
    if status_code is not None and not 200 <= status_code < 400:
        return Route.STOP
    if current is None:
        return Route.PLAYWRIGHT
    if failure != "renderer_unsupported":
        return Route.STOP
    if current == Route.PLAYWRIGHT:
        return Route.BROWSER_USE_HARNESS
    if current == Route.BROWSER_USE_HARNESS:
        return Route.OBSCURA
    return Route.STOP
