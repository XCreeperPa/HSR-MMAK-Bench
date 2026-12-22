# HSR-MMAK-Bench V2 · 2026-12-22

[论文及可复算源码](https://doi.org/10.5281/zenodo.25516773) · [累计作答数据集](https://doi.org/10.5281/zenodo.25516901) · [逐题作答](responses/answers.jsonl) · [补录清单](responses/experiments.csv) · [计时](responses/timing.csv) · [得分](scores.csv)

相较 [12 月 18 日版](../20261218/)，新增 Kimi K3.2 Flash 在 Kimi Code 的三场闭卷测试，low、high、max 分别为 70、75、73 分。Kimi 最高分由 58 升至 75，另九家不变。54 个闭卷配置均分 72.54。与 5 名玩家合计 1,239 个题目位置，开卷 #138 另列。

[累计作答快照](responses/) 与 Zenodo 数据集附件解压后的文件逐字节一致，沿用 22 场，补录历史 35 场，新增 3 场。共 1,260 个位置，含 37 个未交和 12 个主动弃答。保留原始理由和缺失值。low 在 Q08–10 无素材请求。旧版目录及首版核心数据不变。

![厂商闭卷最高分](images/vendor-peak.jpg)

![得分与全场用时](images/effort-collapse.jpg)

![逐题平均得分率](images/saturation-21q.jpg)

![Kimi 四模块对照](images/kimi-modules.jpg)

## 复算

在本目录使用 Python 3.12 运行 `python responses/verify.py` 校验逐题数据和得分。运行 `python build_figures.py` 重绘四张分享图和两张历史对照图，需 NumPy、Matplotlib 和微软雅黑或 Noto Sans CJK SC。baseline.json 保留首轮基线，media-trace.csv 为六场 Astra 的脱敏输入统计。详见[许可](LICENSE.md)与[作答数据说明](responses/README.md)。
