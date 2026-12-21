def normalize_label(value: str) -> str:
    """Validate and trim a non-empty string label."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Input string must not be empty or whitespace-only.")
    return value.strip()
