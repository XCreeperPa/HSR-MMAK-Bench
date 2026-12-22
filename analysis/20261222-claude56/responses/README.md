# HSR-MMAK-Bench V2 逐题作答数据 · 2026-12-22

本次基于[同日已发布数据](https://doi.org/10.5281/zenodo.25516901)生成累计快照。无需拼接旧版。沿用[首版](https://doi.org/10.5281/zenodo.23749374)的题库、39 项素材、评分键及身体框规则。本包附题目、参考答案及评分代码。素材和完整 MIT 平台请取首版。11 月 4 日[成绩补充包](https://doi.org/10.5281/zenodo.23955375)没有增加逐题作答。

## 覆盖范围

主集 59 场闭卷和 5 名玩家，共 1,344 个题目位置。另列开卷 #138 的 21 个位置。合计 65 场、1,365 个位置，其中有效作答 1,316，明确弃答 12，未交 37。20 个位置标记素材交付不完整，按原规则保留分数。Kimi low #187 的 Q08–10 无素材请求，均为零分。

[experiments.csv](experiments.csv) 的 coverage 给出逐场清单。retained 沿用上版 60 场（首版 22 场、历史补录 35 场、Kimi K3.2 Flash 3 场），1,260 条作答逐字节不变。AI13、AI14 的模型名更正为 Kimi K3.1 Pro。new 为 Claude Opus 5.6 #182–186 五档，增加 105 个位置，无历史补录。#194–198 为待测码，未纳入。
首版 AI18（额度中断）、AI19 与 AI20（固定执行器）共 63 个位置仍可在原版查阅。11 月网页转交 #113、#115、#116 已移出主集。#119、#124、#188 为异常或作废场，未计入。

## 文件和字段

- [answers.jsonl](answers.jsonl) 每行一条，主键为 bank_version、experiment_id、question_id。module 为 1–4。answer.selected_options 为原选项，reasons 为各选项提交理由。annotations 与 answer.annotations 保留角色 character_id、原图像素坐标 x、y 及 reason。左上为原点。original_score 为服务原分，analysis_score 为论文修订分，max_score 为题目满分。
- status 的 valid_answer 为有效提交，explicit_abstention 为显式空答，not_submitted 为未交。后两者得零分。failure_cause_recorded 仅保留已记录原因。首版还区分 technical_failure、output_failure、request_timeout，本期纳入范围无此三类。delivery_incomplete 为提交时素材未完整交付标记，1 为未完整，0 为完整，空值为无记录。服务端交付记录不能证实客户端实际读入。
- 智能体 972 道有效选择题的 3,888 条选项理由均非空。AI02 和 #134 的 Q01–03 各有 19 个点的理由为空。玩家 85 道选择题和 170 个标注点沿用首版无理由记录。保留模板、错误、矛盾及空值。未补写缺失理由。
- [experiments.csv](experiments.csv) 用 experiment_id 对应答卷，score_id 对应 [scores.csv](scores.csv) 的 id，leaderboard_id 对应榜单。玩家沿用 HSR-Player 匿名编号。group 为 closed、player、open。model、effort、host 分别为模型或匿名代号、档位、应用。seconds 是全场记录秒数，#120 含延迟结算。submitted 含显式弃答。original_total 和 analysis_total 分别为原分与修订总分。scores.csv 的 annotation、music、image、video 对应 Q01–04、05–10、11–16、17–21，score 为其和，nonmusic 不含音乐。
- [timing.csv](timing.csv) 按 experiment_id 和 question_id 对齐。duration_with_delivery_ms、duration_post_delivery_ms、duration_client_ready_ms 分别为含交付、交付后、客户端就绪后的毫秒数。local_request_loop_seconds 为历史本地请求循环秒数。空值表示无记录。
- 仅发布获准公开的匿名字段、提交内容和相对时长。排除身份映射、绝对时间、凭据、私有路径、后台备注、问卷、原始会话与事件日志。数据来源修订号 2473。

## 复算

使用 Python 3.12 在本目录运行 python verify.py。脚本校验 SHA256SUMS.txt，按 questions.json、reference-answers.json 及 scoring/ 逐题复算。每个目标只记最高一次，头部 1 分，仅在修订身体框内 0.5 分。选择题按冻结键评分。校验结果与论文各题、模块和总分对齐。原创说明和分析采用 CC BY 4.0，代码采用 MIT，详见 LICENSE.md。
