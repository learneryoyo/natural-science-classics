---
name: natural-science-classics
description: |
  用《自然科学经典导引》十篇编者导引提炼出的科学思维方法工具箱：判断一个主张算不算科学（划界）、 重建一段文本的论证链、体检一个理论体系的公理地基、给一条假设分类并决定该不该检验、 用自然选择五步解释适应现象并排除目的论/随机论/完美论误读、换参照系判断哪些量变哪些不变、 把"为了……"改写成机制。适合读科学经典、评科普说法、写文献综述、辨伪科学时使用。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.natural-science-classics
  cangjie.capability-count: 11
  cangjie.entrypoint-count: 1
---
# 自然科学经典导引（第三版） — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 具体学科知识查询（公式、常数、密码子表、天文数据）
- 当代论文的实验设计与统计评审
- 临床诊断、用药与健康建议
- 对科学家生平的考据与人物评价
- 量子力学、宇宙学等原书未收录的领域

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 先分类再作答：同一个"为什么"有四种合法答法，同一个"假设"有三类处置方式，答错类别比答错内容更致命
2. 言必有据：每个结论只能用它之前已证的东西，偷用直觉或后文就是论证的洞
3. 区分约定与经验：可自由更换、不受实验反驳的是约定；必须靠实验裁决的才是概括
4. 变异随机、选择有方向：凡"为了适应而努力"的解释都已退回目的论
5. 相关不等于因果：下层机制解释成功，不自动等于上层性质被解释
6. 判界不判真假：说某主张"不是科学"不等于说它"是假的"

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 判断某主张或实践算不算科学；判定是否为伪科学；评价古代研究是否属于科学；给一个学科或方法定位 | references/capabilities/sci-demarcation.md | references/capabilities/theory-change-evaluation.md、references/capabilities/argument-reconstruction.md |
| 拆解一段文本的论证结构；找出论证中未说出的前提；复述他人观点而不失真；自检自己的论证是否跳步 | references/capabilities/argument-reconstruction.md | references/capabilities/axiomatic-reconstruction.md、references/capabilities/teleology-to-mechanism.md |
| 找出一个理论体系的公理与前提；体检一套规则是否自洽；搭建自己的规则体系；理解经典原著的写作体例 | references/capabilities/axiomatic-reconstruction.md | references/capabilities/hypothesis-triage.md、references/capabilities/theory-change-evaluation.md |
| 判断一条假设该不该做实验检验；区分设定与可检验断言；处理两种模型结果相同的选择困境；分清前提错还是框架换 | references/capabilities/hypothesis-triage.md | references/capabilities/axiomatic-reconstruction.md、references/capabilities/theory-change-evaluation.md |
| 解释某生物性状为什么是这样；判断一个"适者生存"说法错在哪；用演化视角分析非生物系统；检查"精妙设计"论证是否为目的论 | references/capabilities/natural-selection-explanation.md | references/capabilities/teleology-to-mechanism.md、references/capabilities/molecular-info-flow.md |
| 解释相对论悖论中谁真的变了；判断某结论是客观还是坐标系选择；确定一个定律的适用边界；把模糊概念改造成可测量概念 | references/capabilities/reference-frame-invariance.md | references/capabilities/hypothesis-triage.md、references/capabilities/theory-change-evaluation.md |
| 判断一个解释是否为目的论；用四因说分析一个对象；把功能解释改写成机制解释；区分功能描述与目的断言 | references/capabilities/teleology-to-mechanism.md | references/capabilities/natural-selection-explanation.md、references/capabilities/argument-reconstruction.md |
| 判断"基因决定X""神经元就是意识"这类断言成立到哪一步；给跨层次研究问题定位；评估某学科是否已解释某现象；区分相关与因果 | references/capabilities/explanation-levels.md | references/capabilities/sci-demarcation.md、references/capabilities/molecular-info-flow.md |
| 评价一次范式转换算不算进步；判断旧理论是否还有价值；讨论科学进步是什么；比较两套体系的优劣 | references/capabilities/theory-change-evaluation.md | references/capabilities/hypothesis-triage.md、references/capabilities/sci-demarcation.md |
| 解释某性状或疾病的分子基础；判断"后天获得能遗传"错在哪；区分突变与表达调控；理解分子生物学史的关键一步 | references/capabilities/molecular-info-flow.md | references/capabilities/natural-selection-explanation.md、references/capabilities/explanation-levels.md |
| 判断一个课题值不值得做；在多个方向中排序；评估宏大目标是否可投入；为大问题找突破口 | references/capabilities/research-target-selection.md | references/capabilities/hypothesis-triage.md |

**非能力类查询**：
- 书名/作者/章节/整书概览 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查（不需要原文依据时） → references/cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/书名类问题不加载能力卡，用「核心原则」与 overview.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 若输入只是一句无出处的转述（"某某说过"），先要求原文或出处，不要凭转述做结构分析
- 若判定需要原文但该段未核对（如亚里士多德宇宙论），标注"依导引转述"，不冒充原文
- 若问题落在原书未覆盖的领域（量子、宇宙学、当代意识理论），说明本书边界并停止套用
