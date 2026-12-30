# Intelligent HTML UI

[Live demo](https://endercloud001.github.io/intelligent-html-ui/) · [简体中文](README.zh-CN.md) · [Download v2.0.0](https://github.com/Endercloud001/intelligent-html-ui/releases/tag/v2.0.0)

An agent skill for turning a question, document, or existing HTML page into a single interactive file that opens offline. The agent chooses what readers can change and checks what they should see.

**How many extra coffees must a shop sell after a ¥5 price cut?** [Move the slider](https://endercloud001.github.io/intelligent-html-ui/) to see why a 25% discount requires 62.5% more sales in this example.

[![Coffee experiment showing 130 cups per day at ¥15](assets/demo-en.png)](https://endercloud001.github.io/intelligent-html-ui/)

## Installation

For a project using Codex, run this from the project root with an unused destination directory.

```sh
git clone --depth 1 https://github.com/Endercloud001/intelligent-html-ui.git .agents/skills/intelligent-html-ui
```

For a manual install, copy [SKILL.md](SKILL.md) and the [scripts](scripts/) directory into `.agents/skills/intelligent-html-ui/`. The other files are examples and documentation. If your agent uses another skill directory, place the same folder there.

## Try it

Ask your agent to create a page or enhance one you already have.

> $intelligent-html-ui Show how a shop selling 80 cups per day at ¥20 each could preserve profit after a price cut. Each cup costs ¥7. Let me try ¥15 and see what happens at ¥7. Save it as coffee.html.

> $intelligent-html-ui Enhance the workflow in my attached HTML. Show which approvals expire after a shared font changes. Reuse the existing diagram, preserve navigation, and save a separate copy.

The agent starts with the relationship to explore. It can leave a simple notice static, reuse an existing diagram, or create a new simulation. The reader needs only a browser. No build step or runtime package is required.

## Examples

The [landing page](https://endercloud001.github.io/intelligent-html-ui/) switches between English and Chinese. These standalone examples are in Chinese.

| Open a page | Try this |
| --- | --- |
| [Coffee pricing](https://endercloud001.github.io/intelligent-html-ui/examples/coffee.html) | Compare ¥15 with ¥7. At cost, even unlimited volume cannot recover the old profit. |
| [Binary search](https://endercloud001.github.io/intelligent-html-ui/examples/binary-search.html) | Find 24, then try 32 in a list ending at 31. |
| [Earth and Mars](https://endercloud001.github.io/intelligent-html-ui/examples/solar-system.html) | Move forward one Martian year and look at Earth's position. |
| [Two city gates](https://endercloud001.github.io/intelligent-html-ui/examples/siege.html) | Switch viewpoints before revealing the noon dispatch in this fictional siege. |

## Verify a page

The optional checker uses Python and Playwright. Run these commands from the skill directory in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/verify.py index.html --check tests/check.py --shots screenshots
python scripts/verify.py examples/coffee.html --check tests/check.py
```

Use `--channel msedge` or `--channel chrome` for an installed browser. Use `--smoke` instead of `--check` for loading, console errors, failed requests and horizontal overflow only. The default widths are 375 and 1366 pixels.

For your own page, write a trusted Python file with a `check(page)` function. The checker executes that code locally. Assert a visible outcome against an independently calculated answer. [The included tests](tests/check.py) check all 31 price settings in the standalone coffee example. Review the screenshots for overlap and readability.

### What changed in v2

During development, the v1 static checker missed six deliberately injected faults in a coffee calculator. The v2 browser checker **with a separate behavior test** caught all six after one iteration. The cases covered a dead slider, incorrect profit math, an initialization error, mobile overflow, a missing remote image and a delayed exception. This was one controlled experiment. A smoke test alone cannot validate business logic.

## License

[MIT](LICENSE) © 2026 Endercloud001
