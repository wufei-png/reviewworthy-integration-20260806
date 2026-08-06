def normalize(value: str) -> str:
    return value.strip()


def is_valid(value: str) -> bool:
    return bool(normalize(value))
