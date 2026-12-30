# Intelligent HTML UI

[在线体验](https://endercloud001.github.io/intelligent-html-ui/?lang=zh) · [English](README.md) · [下载 v2.0.0](https://github.com/Endercloud001/intelligent-html-ui/releases/tag/v2.0.0)

这是一个给编程智能体使用的技能。交给它一个问题、一份文档或已有网页，它会挑出值得读者亲手尝试的部分，生成一份双击就能离线打开的 HTML，并检查操作结果。

**一杯咖啡降价 5 元，每天得多卖几杯？** [拖动售价](https://endercloud001.github.io/intelligent-html-ui/?lang=zh)，看看为什么这家店打了七五折，销量却得提高 62.5% 才能维持利润。

[![售价降至 15 元后，每天需要卖出 130 杯](assets/demo-zh.png)](https://endercloud001.github.io/intelligent-html-ui/?lang=zh)

## 安装

在 Codex 项目根目录执行以下命令。目标目录应为空或尚未创建。

```sh
git clone --depth 1 https://github.com/Endercloud001/intelligent-html-ui.git .agents/skills/intelligent-html-ui
```

也可以把 [SKILL.md](SKILL.md) 和 [scripts](scripts/) 目录复制到 `.agents/skills/intelligent-html-ui/`。其余文件用于展示和测试。其他支持此类技能的智能体可将同样的目录放到各自的技能路径下。

## 使用

**从问题生成新页面**

> $intelligent-html-ui 咖啡店原价 20 元，每天卖 80 杯，每杯成本 7 元。降价后要卖多少杯才能维持利润？让我试试 15 元和 7 元两种情况，保存为 coffee.html。

**增强已有 HTML**

> $intelligent-html-ui 在附件原有的流程图上，演示修改共享字体后哪些审批会失效。保留导航和原有功能，另存为新文件。

简单通知可以保持静态，审批演练可以复用原来的流程图，轨道实验则可以直接拖动时间。打开成品只需要浏览器，无需构建或安装运行库。

## 一个文件，五个实验

[打开中文演示](https://endercloud001.github.io/intelligent-html-ui/?lang=zh)，或下载 [index.html](index.html) 后离线打开。五个场景在同一页内切换，切换语言时保留输入。下列链接可以直接打开指定场景，使用默认参数。

| 场景 | 试一试 |
| --- | --- |
| [咖啡定价](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#pricing) | 把单价从 20 元降到 15 元，看看图中多出来多少杯咖啡。 |
| [咖啡店月利润](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#profit) | 设置单价 16.5 元、日销 80 杯。月利润为 1,760 元，每天比保本线多卖 7 杯。 |
| [二分与线性查找](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#search) | 在二分查找命中 24 时暂停，看看线性查找还差多少步，再试试 32。 |
| [地球与火星](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#orbit) | 观察两条轨道的运动轨迹，再跳到火星恰好绕完一圈的时刻。 |
| [城市路网](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#traffic) | 让 4,000 辆车从 A 到 B，比较关闭近路、自由选路和统一调度。再把车流降到 2,000 辆，看看结论是否反转。 |

查找与轨道场景首次进入时自动演示一次，支持暂停、续播和重播。手动调整、切换场景或让标签页进入后台都会暂停播放。开启系统“减少动态效果”后可手动播放。定价与月利润共享售价，模拟结果只说明达到目标需要的销量，实际客流仍未知。

### 近路为什么会让人迟到？

在这个简化的布雷斯悖论模型中，4,000 辆车均分两条原路时，每人用时 65 分钟。开放零耗时近路后，所有人都选了同一条路径，两段拥堵路各耗时 40 分钟。统一调度只让 500 辆车走近路，平均用时降至约 64.69 分钟。这个结果只适用于给定的路段耗时规则。

[![城市路网中 4,000 辆车自由选路，平均通行时间为 80 分钟](assets/traffic-zh.png)](https://endercloud001.github.io/intelligent-html-ui/?lang=zh#traffic)

流动标记表示车流方向，线宽表示车流量。可以暂停车流，开启系统“减少动态效果”时默认静止。[查看改版后的月利润账单](assets/profit-zh.png) · [旧版独立示例](examples/)

## 验证页面

验证工具使用 Python 和 Playwright。只阅读示例时可以跳过这一步。要运行验证，请在技能目录下的 Python 虚拟环境中执行以下命令。

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/verify.py index.html --check tests/check.py --shots screenshots
python scripts/verify.py examples/coffee.html --check tests/check.py
```

使用本机已安装的 Edge 或 Chrome 时，可添加 `--channel msedge` 或 `--channel chrome`。把 `--check tests/check.py` 改成 `--smoke` 可以只检查加载、控制台错误、失败请求和页面横向溢出。默认测试宽度为 375 和 1366 像素。

测试自己的页面时，另写一个包含 `check(page)` 的 Python 文件。验证器会在本地执行该文件，只使用你信任的代码。先独立算出预期结果，再核对浏览器里的可见内容。[示例测试](tests/check.py) 覆盖了咖啡定价页的全部 31 档售价。文字遮挡和阅读体验仍需查看截图。

### V2 的验证改进

开发时，我们给一份咖啡店计算器注入了六种故障，包括滑块失效、利润公式写反、初始化异常、手机页面溢出、远程图片加载失败和延迟报错。V1 静态检查漏掉了全部六项。V2 的浏览器检查配合独立业务断言，经过一轮修正后检出六项。这个结果只覆盖该组实验，单独运行加载检查无法判断利润公式是否正确。

## 许可证

[MIT](LICENSE) © 2026 Endercloud001
