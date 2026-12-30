"""Behavior checks for the public examples. Run with scripts/verify.py."""
from urllib.parse import urlsplit


def check(page):
    name = urlsplit(page.url).path.split("/")[-1] or "index.html"
    if name == "index.html":
        assert page.inner_text("#count") == "130"
        page.fill("#price", "12")
        assert page.inner_text("#count") == "208"
        page.click("#language")
        assert page.inner_text("#count") == "208"
        assert "128" in page.inner_text("#extra")
        page.fill("#price", "20")
        assert page.inner_text("#count") == "80"
        # The price carries across views. Demand stays independently editable.
        page.fill("#price", "15")
        page.click("#tab-profit")
        assert page.inner_text("#net") == "−¥1,360"
        assert page.get_attribute("#panel", "data-state") == "loss"
        page.fill("#price", "16.5")
        assert page.inner_text("#net") == "¥1,760"
        assert page.get_attribute("#panel", "data-state") == "gain"
        assert "73" in page.inner_text("#threshold")
        page.fill("#price", "15")
        page.click("#match")
        assert page.input_value("#daily") == "130"
        assert page.inner_text("#net") == "¥9,040"
        page.fill("#price", "7")
        assert page.is_disabled("#match")
        page.click("#tab-pricing")
        assert page.inner_text("#count") == "—"
        page.click("#tab-search")
        page.click("#again")
        page.click("#end")
        def comparisons():
            return [int(label.split()[0]) for label in page.locator("#boards b").all_inner_texts()]

        assert comparisons() == [24, 2]
        page.click("#miss")
        page.click("#end")
        assert comparisons() == [31, 5]
        page.click("#tab-orbit")
        page.click("#marsYear")
        assert "1.881" in page.inner_text("#earth")
        assert "1.000" in page.inner_text("#mars")
        page.click("#tab-traffic")
        for mode, minutes, link in [("closed", "65", "0"), ("open", "80", "4,000"),
                                    ("plan", "64.69", "500")]:
            page.click("#" + mode)
            assert page.inner_text("#time").split()[0] == minutes
            assert link + " / 4,000" in page.inner_text("#split")
        page.click("#open")
        page.fill("#demand", "2000")
        assert page.inner_text("#time").startswith("40 ")
        page.fill("#demand", "6000")
        assert page.inner_text("#time").startswith("90 ")
        assert "3,000 / 6,000" in page.inner_text("#split")
        paused = page.locator("#panel").get_attribute("class")
        page.click("#flowToggle")
        assert page.locator("#panel").get_attribute("class") != paused
        page.click("#forward")
        assert page.inner_text("#count") == "—"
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
