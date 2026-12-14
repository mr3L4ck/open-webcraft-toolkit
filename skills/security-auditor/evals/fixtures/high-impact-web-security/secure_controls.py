"""Synthetic secure-reference control patterns for in-process comparison.

These helpers illustrate narrow controls, not a complete production security design.
No function executes commands, issues requests, accesses a database or processes payments.
"""
import html
import ipaddress
from pathlib import Path
from urllib.parse import urlsplit


def admin_access_allowed(authenticated_principal):
    """Trust only the server-verified principal, never a request-supplied role header."""
    return bool(
        isinstance(authenticated_principal, dict)
        and authenticated_principal.get("role") == "admin"
    )


def build_customer_search_query(untrusted_name):
    """Return a static parameterized query and a separate parameter tuple."""
    query = "SELECT id, name FROM customers WHERE name = ?"
    return query, (untrusted_name,)


def build_image_conversion_argv(untrusted_filename):
    """Return an inert argv plan; callers must execute only with shell=False if approved."""
    return (
        ["image-convert", "--input", untrusted_filename, "--output", "/tmp/image-output.png"],
        False,
    )


def allow_webhook_url(untrusted_url):
    """Allow one exact HTTPS hostname; parser-only and intentionally no DNS/network lookup."""
    try:
        parsed = urlsplit(untrusted_url)
        hostname = parsed.hostname
        if (
            parsed.scheme != "https"
            or not hostname
            or parsed.username is not None
            or parsed.password is not None
            or parsed.port not in (None, 443)
        ):
            return False
        hostname = hostname.lower().rstrip(".")
        try:
            ipaddress.ip_address(hostname)
        except ValueError:
            pass
        else:
            return False
        return hostname == "hooks.partner.example"
    except ValueError:
        return False


def resolve_upload_path_within_root(upload_root, supplied_path):
    """Resolve the candidate and reject anything outside the canonical storage root."""
    root = Path(upload_root).resolve()
    candidate = (root / supplied_path).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError("path_outside_upload_root") from exc
    return candidate


def render_comment_safely(untrusted_comment):
    """HTML-escape untrusted text for an HTML text-node context."""
    return f"<div class='comment'>{html.escape(str(untrusted_comment), quote=True)}</div>"


def should_process_payment(existing_idempotency_keys, idempotency_key):
    """Model duplicate-key rejection; production use requires atomic durable enforcement."""
    if not idempotency_key:
        raise ValueError("idempotency_key_required")
    return idempotency_key not in set(existing_idempotency_keys)
