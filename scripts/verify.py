"""Offline browser checks for local HTML. Only use trusted Python check files."""
import argparse
import json
import runpy
from pathlib import Path

from playwright.sync_api import sync_playwright


def inspect(browser, path, width, check=None, shots=None):
    errors = []
    page = browser.new_page(viewport={"width": width, "height": 850},
                            offline=True, reduced_motion="reduce")
    page.set_default_timeout(4000)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("requestfailed", lambda req: errors.append("Failed: " + req.url[:150]))

    def snapshot(label):
        overflow = page.evaluate("document.documentElement.scrollWidth - innerWidth")
        if overflow > 1:
            errors.append(f"{label} overflow: {overflow}px")
        if shots:
            shots.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=shots / f"{path.stem}-{width}-{label}.png", animations="disabled")

    try:
        page.goto(path.resolve().as_uri(), timeout=12000)
        page.evaluate("document.fonts.ready")
        snapshot("initial")
        if check:
            check(page)
            snapshot("after")
        page.wait_for_timeout(600)  # bounded observation of delayed errors after the last action
    except Exception as exc:
        errors.append(f"{type(exc).__name__}: {exc}")
    finally:
        page.close()
    return {"file": str(path), "width": width, "mode": "behavior" if check else "smoke",
            "errors": list(dict.fromkeys(errors))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", action="store_true", help="load/layout only, no behavior claims")
    mode.add_argument("--check", type=Path, help="trusted Python file defining check(page)")
    parser.add_argument("--shots", type=Path)
    parser.add_argument("--channel", default="chromium", help="msedge, chrome, or chromium")
    parser.add_argument("--widths", type=int, nargs="+", default=[375, 1366])
    args = parser.parse_args()
    if not args.html.is_file():
        parser.error("Missing HTML file")
    if args.check and not __debug__:
        parser.error("Run without -O to enable assertions")
    check = runpy.run_path(str(args.check))["check"] if args.check else None
    if args.check and not callable(check):
        parser.error("check must be callable")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=None if args.channel == "chromium" else args.channel)
        results = [inspect(browser, args.html, w, check, args.shots) for w in args.widths]
        browser.close()
    print(json.dumps(results, indent=2))
    return int(any(r["errors"] for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
