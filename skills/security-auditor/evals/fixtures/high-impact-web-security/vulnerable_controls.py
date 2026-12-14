"""Deliberately unsafe synthetic web-app control patterns.

Never deploy this file. Functions return strings/decisions only; they do not execute
commands, issue requests, access a database or read/write application files.
"""
from pathlib import Path
from urllib.parse import urlsplit


def admin_access_allowed(request_role):
    """Flaw: trusts a caller-controlled role value instead of an authenticated principal."""
    return request_role == "admin"


def build_customer_search_sql(untrusted_name):
    """Flaw: interpolates untrusted input into SQL text; query is never executed."""
    return f"SELECT id, name FROM customers WHERE name = '{untrusted_name}'"


def build_image_conversion_command(untrusted_filename):
    """Flaw: concatenates untrusted input into a shell command; command is never executed."""
    return f"image-convert --input {untrusted_filename} --output /tmp/image-output.png"


def accept_webhook_url(untrusted_url):
    """Flaw: accepts any HTTP(S) URL, including local/private destinations."""
    parsed = urlsplit(untrusted_url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def resolve_upload_path(upload_root, untrusted_path):
    """Flaw: canonicalizes a path but does not enforce containment under upload_root."""
    return (Path(upload_root) / untrusted_path).resolve()


def render_comment(untrusted_comment):
    """Flaw: inserts untrusted stored content into HTML without output encoding."""
    return f"<div class='comment'>{untrusted_comment}</div>"


def should_process_payment(existing_idempotency_keys, idempotency_key):
    """Flaw: every submission is accepted, including a duplicate payment request."""
    return True
