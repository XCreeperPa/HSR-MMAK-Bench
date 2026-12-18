# HSR-MMAK-Bench V2 的快速饱和分析 · 2026-12-18

本次在 12 月 14 日版基础上追加 Gemini Helium 四档闭卷数据（Google Antigravity，#174–177），修订分依次为 84.5、92、92、93。主集共 51 个闭卷配置、5 名玩家、1,176 个题目位置，另列开卷对照一场。更新统计表与配图，原有分析和结论保留。

[论文与 XeLaTeX 源码](https://doi.org/10.5281/zenodo.25392792) · [逐题分数](scores.csv) · [12 月 14 日版](https://doi.org/10.5281/zenodo.25202255)

相较仓库中 12 月 12 日的分析数据，本目录还收录了 12 月 14 日的 DeepSeek v4.1 Flash 1214 三场（69、62、67）。51 个闭卷配置的均分为 72.53，各厂商最高分与 12 月 14 日相同。

![厂商闭卷最高分](images/vendor-peak.jpg)

![得分与全场用时](images/effort-collapse.jpg)

![逐题平均得分率](images/saturation-21q.jpg)

![Helium 四模块对照](images/helium-modules.jpg)

## 复算

在本目录运行 `python build_figures.py`，使用 Python 3.12、NumPy、Matplotlib 与微软雅黑或 Noto Sans CJK SC。脚本从公开得分表和基线重绘四张分享图及两张论文历史对照图。完整论文源码见 Zenodo。

- scores.csv 含51行 closed、5行 player、1行 open。旧行沿用11月14日实验标识，数字为后续服务器试次号。seconds 为记录的全场秒数，#120 延迟结算，本期用时图未纳入该场。submitted 含主动弃答。Q01–21 为修订分，未交题按0分。四模块依次为Q01–04、05–10、11–16、17–21。非音乐分为总分减音乐。编号168、169、170为12月14日追加三场。编号174–177为12月18日追加四场。
- baseline.json 给出逐题满分与10月首轮18个智能体的平均得分率，按题号升序。
- media-trace.csv 保留12月12日六场 Astra 逐题输入计数及对齐统计。未提供私人会话、原始录音或服务端密钥。
- [论文首版](https://doi.org/10.5281/zenodo.24375291) · [12-12修订版](https://doi.org/10.5281/zenodo.25110155) · [12-14修订版](https://doi.org/10.5281/zenodo.25202255) · [首发数据集](https://doi.org/10.5281/zenodo.23749374) · [项目](https://github.com/XCreeperPa/HSR-MMAK-Bench) · [CC BY 4.0](LICENSE.md)
