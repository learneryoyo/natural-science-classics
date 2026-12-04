# 覆盖审计（coverage-audit）

> 基准：`BOOK_OVERVIEW.md`「原书关键任务清单」（12 项，独立于旧版 verified，不从候选反推）。
> 逐项核查：任务 → 原文位置 → 候选 → decision → 最终去向。

## 逐项核查

| task_id | 读者任务 | 原文位置 | 相关候选 | decision | 最终去向 |
|---|---|---|---|---|---|
| task-01 | 判断一个主张/实践"算不算科学" | 书页 43–44、47–52 | f20、p21、ce01、ce02、c25、g10、g11 | verified | **promoted**: `sci-demarcation` |
| task-02 | 从一段经典原文重建作者的论证链 | 书页 160–163、271 | f21、f12、p22、c08、c19 | verified | **promoted**: `argument-reconstruction` |
| task-03 | 用四因说解释一个自然/人工对象 | 书页 19–23 | f03、f04、c02、c03、p22 | verified | **promoted**: `teleology-to-mechanism` |
| task-04 | 识别并替换一个目的论解释 | 书页 22、163；47 起（原文待核） | f22、ce09、p13、ce04 | verified | **promoted**: `teleology-to-mechanism`（B/E 段）；原文缺口记 NR-01 |
| task-05 | 重建一个公理化体系 | 书页 355–359、79–82、105–109 | f05、f19、p01–p04、ce12 | verified | **promoted**: `axiomatic-reconstruction` |
| task-06 | 判定一个假设属于哪一类并决定怎么处理 | 书页 396–400、429–448 | f17、p05–p11、ce16、c24 | verified | **promoted**: `hypothesis-triage` |
| task-07 | 用自然选择解释一个适应现象，并排除误读 | 书页 159–167、168–183 | f10、f11、p12–p14、ce04–ce09、c09–c13 | verified | **promoted**: `natural-selection-explanation` |
| task-08 | 判断一个"生命/心智"主张能否被自然科学处理 | 书页 267–275 | f16、p17、p18、ce14、ce15、ce20、c22 | verified | **router**: `explanation-levels`（经来源路由入口可达） |
| task-09 | 换参照系后判断哪些量变、哪些不变 | 书页 111–117、127–131、153 | f07、f08、f09、p19、p20、ce03、c05、c06 | verified | **promoted**: `reference-frame-invariance` |
| task-10 | 评价一次理论更替 | 书页 396–402、153 | f18、f19、p08、p11、ce18、ce19、c24 | verified | **router**: `theory-change-evaluation`；来源层级缺口记 NR-02 |
| task-11 | 从分子层面解释一个遗传/变异现象 | 书页 215–223 | f14、p15、p16、ce10、ce11、ce13、c14–c18 | verified | **router**: `molecular-info-flow` |
| task-12 | 判断还原论解释的适用边界 | 书页 222、274 | f15、ce17、ce20 | verified | **router**: `explanation-levels` |

## 无任务映射的能力（按方法论要求登记）

| 能力 | 无映射原因 | 处理 |
|---|---|---|
| `research-target-selection` | 原书任务清单的 12 项均为"解释/判定"类，没有"选题"类任务；该框架来自沃森/克里克导引的研究策略段 | 保留为 router 能力卡（verified，不淘汰），不进 promoted |
| f01 洞穴四层认识、f02 知识三层 | 属认识论分级隐喻/判准，无可执行的完成标准 | 降为 reference（见 `references.md`） |

## critical / high 任务复核

| 任务 | 复核结论 |
|---|---|
| task-01 critical | 有候选、有明确去向（promoted），V1/V2/V3 全通过 |
| task-02 critical | 同上 |
| task-05 critical | 同上 |
| task-06 critical | 同上 |
| task-07 critical | 同上 |
| task-03 high | 同上 |
| task-04 high | 同上，但原文段待核（NR-01），交付时说明 |
| task-08 high | 有候选、有明确去向（router），可达性在阶段 4 测 |
| task-09 high | promoted，全通过 |
| task-10 high | router，来源层级已标注（NR-02） |
| task-11 high | router，全通过 |
| task-12 medium | router，与 task-08 共用 `explanation-levels` |

## 未解释遗漏

无。12 项任务均有候选与明确去向；2 项来源缺口（NR-01、NR-02）已在 `needs-review.md` 登记，并已在对应能力卡中降级表述，不冒充原文。

## 候选覆盖统计

| 候选池 | 条数 | 进入能力单元 | 降为 reference | 去重淘汰 | 待核查 |
|---|---|---|---|---|---|
| frameworks | 22 | 18 | 2（f01、f02） | 2（f11、c24 相关） | 0 |
| principles | 22 | 17 | 2（p21、p22 部分） | 1（p13） | 0 |
| cases | 25 | 20（作 A1 素材） | 4（传记类） | 1（c25） | 0 |
| counter-examples | 20 | 16 | 0 | 1（ce09） | 1（ce19 来源层级） |
| glossary | 43 | 43（全部进 GLOSSARY） | — | 0 | 1（范式仅提及） |

> 说明：同一候选可同时支撑多个能力单元（如 f19 同时进 `axiomatic-reconstruction` 与 `theory-change-evaluation`），故上表"进入能力单元"列相加不等于能力数。
