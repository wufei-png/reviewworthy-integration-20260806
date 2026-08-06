def normalize(value: str) -> str:
    return value.strip()


def is_blank(value: str) -> bool:
    return not normalize(value)
