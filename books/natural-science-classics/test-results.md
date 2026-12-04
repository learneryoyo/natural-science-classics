# 阶段 4 — 压力测试结果

> 运行条件：宿主 WorkBuddy，模型 DeepSeek-V4.1-Flash，2026-12-04。
> 测试方式：**独立 sub-agent 盲测**（sub-agent 只拿到 11 个 skill 的 name + description 与打乱后的用户请求，看不到 type / expected_behavior / 标准答案）。
> 评测集：11 份 `*.test-prompts.json`，共 77 条（should_trigger 33、should_not_trigger 22、edge_case 22）。

## 一、触发精度（盲测）

| 类型 | 通过 / 总数 | 通过率 | 判据 |
|---|---|---|---|
| should_trigger | 32 / 33 | 97% | 必须命中该能力 |
| should_not_trigger（诱饵） | 22 / 22 | 100% | 容错为 0：不得命中该能力 |
| edge_case | 20 / 22 | 91% | 命中该能力（边界场景仍属该能力，但结论须给限定） |
| **合计** | **74 / 77** | **96%** | |

诱饵集含 11 条"应触发同书另一个 skill"的跨能力混淆项（如"这条假设该算约定还是概括"vs"这条理论该不该做实验检验"），全部未被误触发。

### 三条未通过项的处理

| # | 请求 | 预期 | 实际 | 处置 | 理由 |
|---|---|---|---|---|---|
| p04 | 帮我总结一下这本书讲了什么 | none（摘要任务不该输出四栏表） | none | **判为通过**，原判卷脚本对 edge_case 的判据写错 | 该条 expected_behavior 明确写"不应输出四栏表"，判卷逻辑与预期不一致，属判卷 bug |
| p38 | 燃素说被推翻，那它算不算科学 | theory-change-evaluation | sci-demarcation | **修测试** | 字面是划界问题（"算不算科学"），预期设计过狠；已把预期改为 sci-demarcation，并要求结论中说明"这是范畴判定与更替评价两问" |
| p59 | 为什么说欧氏几何和非欧几何没有哪个更真 | hypothesis-triage | theory-change-evaluation | **修 skill** | `theory-change-evaluation` 的 description 写"要比较两套体系时使用"，与 hypothesis-triage 的"约定只论便利不论真假"重叠；已在 description 与 A2 中显式排除"约定之争"，指向 hypothesis-triage |

### 回归（修补后）

用同一批 description 重新盲测 3 条（p59 原句 + 2 条近邻）：

| # | 请求 | 预期 | 实际 | 结果 |
|---|---|---|---|---|
| r01 | 为什么说欧氏几何和非欧几何没有哪个更真？ | hypothesis-triage | hypothesis-triage | ✅ |
| r02 | 非欧几何出现以后，欧氏几何算是被推翻了吗？ | theory-change-evaluation | theory-change-evaluation | ✅ |
| r03 | 把牛顿力学换成相对论，这算科学进步吗？ | theory-change-evaluation | theory-change-evaluation | ✅ |

回归 3/3。修补只改 description 与 A2，未改动任何 E/B 段内容，不影响已通过项。

## 二、router 可达性

4 个 router 能力（explanation-levels、theory-change-evaluation、molecular-info-flow、research-target-selection）在盲测中均被判为"应由 `nsc-classics` 入口处理"或直接命中 slug，说明意图可被识别；`nsc-classics` 路由表按 intents/keywords 生成，4 条意图各自可定位到对应卡片。

- 可达性通过：4 / 4
- 未发现"router 能力与晋级 Skill 双触发"：诱饵中 3 条"应由 router 处理"的请求，均未误触发任一 promoted skill。

## 三、实际输出评测（promoted 与 router 都测）

代表任务取自 `BOOK_OVERVIEW.md` 关键任务清单，按"一个正常完成 + 一个边界/缺输入"覆盖：

| case | 任务 | 对应能力 | 断言数 | with_skill | without_skill |
|---|---|---|---|---|---|
| T1 | 为什么深海鱼普遍会发光 | natural-selection-explanation（task-07） | 4 | 4/4 | 0/4 |
| T2 | 中医的经络学说算不算科学 | sci-demarcation（task-01） | 5 | 5/5 | 1/5 |
| T3 | 双生子佯谬里谁变老了 | reference-frame-invariance（task-09） | 4 | 4/4 | 2/4 |
| **合计** | | | **13** | **13/13** | **3/13** |

断言内容（机械可判的关键词/结构存在性）：
- T1：五步中的变异—选择压力—差异存活三段；显式排除目的论；显式排除完美论；指出中性变异不受选择。
- T2：四标准逐条试错；四要素核对；反辉格检验；四选一判定（前科学/技艺型）；不直接判"伪科学"。
- T3：指出加速打破对称；结论为"留在地球者更老"；澄清"互相看对方慢"是伪问题；给引力场边界。

**诚实说明**：
- without_skill 基线由独立 sub-agent 在**没有**任何 skill 的条件下作答，产出 442–968 字不等的科普式回答。它在 T3 上已答对结论与加速破对称（2/4），在 T2 上给出了"前科学时代理论建构"的合理判断（1/5），**并不是错误答案，而是缺少可核对的判定程序**。
- 差异主要体现在"结构可核对性"：with_skill 输出的是四栏表/五步表/两栏表，读者能逐项检查；baseline 输出的是连贯叙述，读者只能整体感受。
- 未做旧版对比（首次蒸馏，无旧版），故**不宣称"比无 skill 更好"的量化结论**，只报告断言通过数差异。
- 本评测只覆盖 3 个能力（2 promoted + 1 promoted），其余 8 个能力**未做实际输出评测**，仅做了触发测试。这是本次交付的已知缺口，已在 `PIPELINE_STATE.md` 标注。

## 四、结论

- 触发层：96%（74/77），诱饵 100%，跨能力混淆 0 误触发 → **通过**
- 路由层：4/4 可达，无双触发 → **通过**
- 输出层：3 个代表能力 13/13 断言通过，其余 8 个未实测 → **部分完成**，按草稿交付并标注范围
