from shrinkly.stats import record_click, top_links

def test_ties_keep_first_click_order():
    counts = {}
    for code in ["zeta", "alpha", "mid", "alpha"]:
        record_click(counts, code)
    assert [code for code, _ in top_links(counts, 3)] == ["alpha", "zeta", "mid"]
