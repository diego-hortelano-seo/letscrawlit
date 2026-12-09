"""URL normalisation, scope checks and safe filenames."""
from __future__ import annotations

import re
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit

_DEFAULT_PORTS = {"http": 80, "https": 443}


def normalize(url: str | None, base: str | None = None) -> str | None:
    """Return an absolute, canonical-ish http(s) URL or None if not crawlable."""
    if not url:
        return None
    url = url.strip().replace("\n", "").replace("\r", "").replace("\t", "")
    if not url or url.startswith("#"):
        return None
    if base:
        try:
            url = urljoin(base, url)
        except ValueError:
            return None
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError:
        return None
    scheme = parts.scheme.lower()
    if scheme not in _DEFAULT_PORTS or not parts.hostname:
        return None
    host = parts.hostname.lower().rstrip(".")
    if ":" in host:  # IPv6 literal
        host = f"[{host}]"
    netloc = host if port in (None, _DEFAULT_PORTS[scheme]) else f"{host}:{port}"
    path = _encode(parts.path or "/")
    query = _encode(parts.query)
    return urlunsplit((scheme, netloc, path, query, ""))


_NEEDS_ESCAPE = re.compile(r"[^\x21-\x7e]")  # spaces, control and non-ASCII characters
_ESCAPE = re.compile(r"%[0-9a-fA-F]{2}")


def _encode(part: str) -> str:
    """One spelling per address, as browsers send it: «/cómo», «/c%c3%b3mo» and «/c%C3%B3mo» all become
    «/c%C3%B3mo». Characters that are not printable ASCII are encoded as UTF-8 and escapes are uppercased."""
    part = _NEEDS_ESCAPE.sub(lambda m: "".join(f"%{b:02X}" for b in m.group().encode("utf-8")), part)
    return _ESCAPE.sub(lambda m: m.group().upper(), part)



def same_url(a: str | None, b: str | None) -> bool:
    """Same address even when one is percent-encoded and the other is not («cómo» / «c%C3%B3mo»), or the escapes
    differ only in case. Canonicals written in the HTML are often unencoded, while the browser always encodes them."""
    if a == b:
        return True
    return bool(a and b) and unquote(a) == unquote(b)


def site_key(url: str) -> str:
    """Host without leading 'www.' and port: example.com and www.example.com share scope."""
    host = (urlsplit(url).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def same_site(a: str, b: str) -> bool:
    return bool(a and b) and site_key(a) == site_key(b)


def origin(url: str) -> str:
    p = urlsplit(url)
    return f"{p.scheme}://{p.netloc}"


def safe_filename(value: str, default: str = "export", max_len: int = 80) -> str:
    """Filesystem- and header-safe name: ASCII letters, digits, dot, dash, underscore."""
    value = re.sub(r"^[a-z]+://", "", value or "", flags=re.I)
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
    cleaned = re.sub(r"\.{2,}", "-", cleaned)  # no ".." path segments
    cleaned = re.sub(r"-{2,}", "-", cleaned).strip("-._")[:max_len].strip("-._")
    reserved = {"con", "prn", "aux", "nul", *(f"com{i}" for i in range(10)), *(f"lpt{i}" for i in range(10))}
    if not cleaned or cleaned.split(".")[0].lower() in reserved:
        return default
    return cleaned
