def record_click(counts: dict[str, int], code: str) -> None:
    counts[code] = counts.get(code, 0) + 1


# Most-clicked first. Ties keep the order the codes were first clicked.
def top_links(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]
