import math


# Pages are 1-based.
def paginate(items: list, page: int, per_page: int) -> dict:
    if per_page < 1:
        raise ValueError("per_page must be at least 1")
    total_pages = max(1, math.floor(len(items) / per_page))
    current = min(max(1, page), total_pages)
    start = (current - 1) * per_page
    return {"items": items[start:start + per_page], "page": current, "total_pages": total_pages}
