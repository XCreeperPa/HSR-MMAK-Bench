# HSR-MMAK-Bench V2 · 2026-12-23

[论文及可复算源码](https://doi.org/10.5281/zenodo.25547619) · [累计作答数据集](https://doi.org/10.5281/zenodo.25547636) · [逐题作答](responses/answers.jsonl) · [补录清单](responses/experiments.csv) · [计时](responses/timing.csv) · [得分](scores.csv)

相较[12 月 22 日第二批](../20261222-claude56/)，新增 Claude Sonnet 5.6 通过 Claude Code 接入 Claude Pro 的五场闭卷测试，low、medium、high、xhigh、max 分别为 82、81、85、85、86 分。64 个闭卷配置均分 74.86，与 5 名玩家合计 1,449 个题目位置，开卷 #138 另列。

[累计作答快照](responses/) 与 Zenodo 数据集附件解压后逐字节一致。沿用 65 场，新增 5 场、105 个题目位置，无历史补录。共 1,470 个位置，含 1,421 个有效作答、37 个未交和 12 个主动弃答。保留原始理由和历史缺失值。

![厂商闭卷最高分](images/vendor-peak.jpg)

![得分与全场用时](images/effort-collapse.jpg)

![逐题平均得分率](images/saturation-21q.jpg)

![Claude 四模块对照](images/claude-modules.jpg)

## 复算

在本目录使用 Python 3.12 运行 `python responses/verify.py` 校验逐题数据和得分。运行 `python build_figures.py` 重绘四张分享图和两张历史对照图，需 NumPy、Matplotlib 和微软雅黑或 Noto Sans CJK SC。baseline.json 保留首轮基线，media-trace.csv 为六场 Astra 的脱敏输入统计。详见[许可](LICENSE.md)与[作答数据说明](responses/README.md)。
