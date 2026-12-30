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

## Five experiments in one file

[Open the bilingual demo](https://endercloud001.github.io/intelligent-html-ui/) or download [index.html](index.html) and open it offline. All five views share a page. Changing the language preserves your inputs. Each link below opens a specific view with its default values.

| Experiment | What to try |
| --- | --- |
| [Coffee pricing](https://endercloud001.github.io/intelligent-html-ui/#pricing) | Drag the price from ¥20 to ¥15. Count the extra cups needed to preserve profit. |
| [Monthly profit](https://endercloud001.github.io/intelligent-html-ui/#profit) | Try ¥16.50 and 80 cups a day. The shop earns ¥1,760 per month and sells seven cups a day above break-even. |
| [Linear vs. binary search](https://endercloud001.github.io/intelligent-html-ui/#search) | Pause when binary search finds 24. Step through the remaining linear comparisons, then try 32. |
| [Earth and Mars](https://endercloud001.github.io/intelligent-html-ui/#orbit) | Follow the orbital trails, then jump to one Martian year. |
| [City traffic](https://endercloud001.github.io/intelligent-html-ui/#traffic) | Compare a closed shortcut, free route choice and coordinated routing at 4,000 cars. Try 2,000 and see what changes. |

Search and orbits play once on first entry. Pause, resume or replay with the playback control. Manual changes, switching views or hiding the tab pause playback. With reduced motion enabled, start playback manually. The pricing and profit views share a price, but the experiment makes no prediction about actual demand.

### How can a shortcut slow everyone down?

In this simplified model of Braess’s paradox, 4,000 drivers split evenly across two routes take 65 minutes each. After the zero-minute link opens, everyone takes the same path and spends 40 minutes on each congested segment. Coordinating routes sends only 500 cars over the link and brings the mean down to about 64.69 minutes. These numbers follow the model’s specific travel-time assumptions.

[![Four thousand drivers take the shortcut for an 80-minute trip](assets/traffic-en.png)](https://endercloud001.github.io/intelligent-html-ui/#traffic)

Moving marks indicate direction and line width shows volume. Pause the flow at any time. Reduced motion starts it paused. [Preview the redesigned monthly statement](assets/profit-en.png) · [Original standalone examples](examples/)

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
