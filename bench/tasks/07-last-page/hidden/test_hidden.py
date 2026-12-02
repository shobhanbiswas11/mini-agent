from shrinkly.paginate import paginate

def test_the_last_partial_page_exists():
    assert paginate([1, 2, 3, 4, 5], 3, 2) == {"items": [5], "page": 3, "total_pages": 3}
    assert paginate([1, 2, 3, 4], 9, 2)["total_pages"] == 2
    assert paginate([], 1, 10) == {"items": [], "page": 1, "total_pages": 1}
