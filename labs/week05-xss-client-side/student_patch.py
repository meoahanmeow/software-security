"""Week 5 student work: replace the three intentionally unsafe returns."""
import html
import hmac

LAB_SESSION = "abc123"  # sandbox-only session value used by student_app.py


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    # Encode & < > " ' so the browser shows the input as text, never as tags.
    return html.escape(value, quote=True)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    # Same HTML-text-context encoding for stored comments, applied at output time.
    return html.escape(value, quote=True)


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    """Accept a comment only for the lab session with the matching secret token."""
    if session_cookie != LAB_SESSION:
        return False
    if not submitted_token or not expected_token:
        return False  # an empty token must never match an empty expected value
    # Constant-time comparison of the bytes so timing does not leak the token.
    return hmac.compare_digest(submitted_token.encode("utf-8"), expected_token.encode("utf-8"))
