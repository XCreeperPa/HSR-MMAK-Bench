# HSR-MMAK-Bench V2 的快速饱和分析 · 2026-12-12

本修订版在11月主集上追加GPT-6.3 Astra四档闭卷测试，共44个闭卷智能体配置、5名玩家、1,029个题目位置，另列一次开卷对照。新增四档得分依次为89、99、93、95。High用时6分54秒，仅失一道音乐题。两代Astra Max的非音乐题逐题同分，四分增量全部来自音乐。结合六场客户端媒体记录与逐题理由，本文区分了听觉线索、排除错误选项和完整解释新剧情因果的能力。修订版更正了Gemini 4八档共同满分题数（13题），并附可复算的逐题得分表、媒体输入统计与四张图的生成脚本。

[《HSR-MMAK-Bench V2 的快速饱和分析》修订版](https://doi.org/10.5281/zenodo.25110155) · [逐题分数](scores.csv) · [媒体统计](media-trace.csv)

![各厂商闭卷最高分](images/vendor-peak.jpg)

![得分与用时](images/effort-collapse.jpg)

![逐题得分率](images/saturation-21q.jpg)

![Astra 模块对比](images/astra-modules.jpg)

## 如何复算

在本目录运行 `python build_figures.py`（Python 3.12、NumPy、Matplotlib、微软雅黑或 Noto Sans CJK SC）。[Zenodo 源码包](https://zenodo.org/records/25110155) 另附论文源码和四张矢量图。使用 Windows 中文字体、ctex 与 XeLaTeX，连续运行两次 `xelatex main.tex` 生成论文。厂商图为独立附图，按闭卷各家最高单场排列，同分不分先后。厂商样本量和客户端不同，不能由此估计总体排名。

- scores.csv 含44行 closed、5行 player、1行 open。旧行沿用11月14日实验标识，数字为后续服务器试次号。seconds 为记录的全场秒数，#120 延迟结算，图中截为60分钟。submitted 含主动弃答。Q01–21 为修订分，未交题按0分。四模块依次为Q01–04、05–10、11–16、17–21。非音乐分为总分减音乐。编号159、160、162、163为追加四场，剔除后复现11月主集。
- baseline.json 给出逐题满分与10月首轮18个智能体的平均得分率，按题号升序。热力图按未舍入值计共同满分题数。
- media-trace.csv 为六场 Astra 逐题输入计数及对齐统计。输入块不等于工具调用次数，波形匹配只验证来源。未提供私人会话、原始录音或服务端密钥。
- [论文首版](https://doi.org/10.5281/zenodo.24375291) · [首发数据集](https://doi.org/10.5281/zenodo.23749374) · [项目](https://github.com/XCreeperPa/HSR-MMAK-Bench) · [CC BY 4.0](LICENSE.md)
