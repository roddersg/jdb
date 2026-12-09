# String utils


def strlimit(s: str, limit: int) -> str:
    """Limit the length of a string, truncate and add ..."""
    if len(s) > (limit-3):
        return s[:limit] + "..."
    return s