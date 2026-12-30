"""Behavior checks for the public examples. Run with scripts/verify.py."""
from pathlib import Path
from urllib.parse import urlsplit


def check(page):
    name = Path(urlsplit(page.url).path).name or "index.html"
    if name == "index.html":
        assert page.inner_text("#count") == "130"
        page.fill("#price", "12")
        assert page.inner_text("#count") == "208"
        page.click("#language")
        assert page.inner_text("#count") == "208"
        assert "128" in page.inner_text("#extra")
        page.fill("#price", "20")
        assert page.inner_text("#count") == "80"
    elif name == "coffee.html":
        for cents in range(500, 2001, 50):
            page.fill("#price", str(cents / 100))
            if cents <= 700:
                assert "达不到" in page.inner_text("#answer")
            else:
                cups = int(page.inner_text("#answer strong"))
                margin = cents - 700
                assert (cups - 1) * margin < 104000 <= cups * margin, cents
    elif name == "binary-search.html":
        for selector, expected in [("#again", (24, 2)), ("#miss", (31, 5))]:
            page.click(selector)
            page.click("#end")
            panels = page.locator("#boards section").all_inner_texts()
            assert len(panels) == 2
            for text, count in zip(panels, expected):
                assert f"已比较 {count} 次" in text
                assert ("未找到" in text) == (selector == "#miss")
    elif name == "solar-system.html":
        page.click("#marsYear")
        assert "1.881 圈" in page.inner_text("#read")
        page.click("#zero")
        assert page.inner_text("#read").count("0.000 圈") == 2
    elif name == "siege.html":
        page.get_by_text("南门", exact=True).click()
        assert "撤退" in page.inner_text("#note")
        assert "假的" not in page.inner_text("#note")
        page.get_by_text("正午", exact=True).click()
        assert "假的" in page.inner_text("#note")
    else:
        raise ValueError(f"No test for {name}")
