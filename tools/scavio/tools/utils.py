from typing import Any

from scavio import ScavioClient

# Keys under which Scavio responses carry their result lists, in priority order.
_LIST_KEYS = ("results", "posts", "products", "videos", "items")


def get_client(credentials: dict[str, Any]) -> ScavioClient:
    """Build a ScavioClient from plugin credentials."""
    return ScavioClient(api_key=credentials.get("scavio_api_key"))


def _extract_items(response: dict[str, Any]) -> list:
    """Find the result list in a Scavio response (top-level or nested under `data`)."""
    for container in (response, response.get("data")):
        if isinstance(container, list):
            return container
        if isinstance(container, dict):
            for key in _LIST_KEYS:
                value = container.get(key)
                if isinstance(value, list):
                    return value
    return []


def _text(value: Any) -> str:
    """Coerce a field to plain text (handles YouTube `runs` richtext objects)."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        runs = value.get("runs")
        if isinstance(runs, list):
            return "".join(run.get("text", "") for run in runs if isinstance(run, dict))
        if isinstance(value.get("text"), str):
            return value["text"]
        label = value.get("accessibility", {}).get("accessibilityData", {}).get("label")
        if isinstance(label, str):
            return label
    return ""


def _item_url(r: dict[str, Any]) -> str:
    url = r.get("url") or r.get("link") or ""
    if not url and r.get("videoId"):
        url = f"https://www.youtube.com/watch?v={r['videoId']}"
    return url


def format_results(response: dict[str, Any], limit: int = 10) -> str:
    """Format a Scavio response's result list as readable markdown."""
    items = _extract_items(response)
    if not items:
        return "No results found."
    lines: list[str] = []
    for idx, r in enumerate(items[:limit], 1):
        if not isinstance(r, dict):
            continue
        title = _text(r.get("title") or r.get("name") or r.get("caption") or "")
        url = _item_url(r)
        snippet = _text(r.get("content") or r.get("description") or r.get("snippet") or "")
        price = r.get("price") or r.get("highest_price")
        lines.append(f"{idx}. [{title}]({url})" if url else f"{idx}. {title}")
        if price:
            lines.append(f"   Price: {price}")
        if snippet:
            lines.append(f"   {snippet}")
    return "\n".join(lines) if lines else "No results found."
