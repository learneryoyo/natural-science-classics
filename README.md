# 自然科学经典导引 · 蒸馏包

把武汉大学通识教材《自然科学经典导引（第三版）》（桑建平主编，武汉大学出版社 2021）蒸馏成一组**可被 AI agent 直接调用**的能力。

不是书摘，不是读后感。产出是 11 张能力卡：每张都有原文依据（R）、自述（I）、书中案例（A1）、触发条件与相邻能力区分（A2）、可执行步骤与输入输出契约（E）、边界（B）。

## 这本书是什么

十部西方科学经典的中英对照节选 + 十篇编者导引，按四编组织：

| 编 | 经典 | 这一编在回答什么 |
|---|---|---|
| 一 古希腊哲学 | 柏拉图《理想国》、亚里士多德《形而上学》 | 知识何以可能：理型论与四因说 |
| 二 物理世界 | 林德伯格《西方科学的起源》、牛顿《原理》、爱因斯坦《浅说》 | 理论何以成立：划界 → 公理化 → 原理理论 |
| 三 生命领域 | 达尔文《物种起源》、沃森《DNA》、克里克《惊人的假说》 | 目的论退场、信息进场、意识的门槛 |
| 四 科学方法 | 欧几里得《几何原本》、庞加莱《科学与假设》 | 公理是骨架，假设是血肉 |

## 蒸馏出了什么

11 个能力单元，7 个可独立触发，4 个经来源路由入口可达：

| 能力 | 一句话 | 去向 |
|---|---|---|
| `sci-demarcation` 科学划界 | 四标准试错 + 四要素核对 + 反辉格检验；判"属不属于科学"，不判"真假" | promoted |
| `argument-reconstruction` 论证链重建 | 主张—理由—隐含前提—限度四栏表，第三栏是命门 | promoted |
| `axiomatic-reconstruction` 公理化体系重建 | 定义→公设→命题→检验四层 + 依赖箭头 + 一处可替换约定 | promoted |
| `hypothesis-triage` 假设分类与处置 | 换掉它结论变不变：不变是中性，只能换是约定，会变是概括 | promoted |
| `natural-selection-explanation` 自然选择解释 | 五步链条缺一不可 + 目的论/随机论/完美论三道自检 | promoted |
| `reference-frame-invariance` 参照系与不变量 | 列量→两系各写→判变/不变→只把不变量当实在→查引力边界 | promoted |
| `teleology-to-mechanism` 目的论识别与机制替换 | 四因分栏 + 标记—追问—改写三步 | promoted |
| `explanation-levels` 层次解释与还原论边界 | 定层→能否推出→断点分类→易问题还是难问题 | router |
| `theory-change-evaluation` 理论更替评价 | 证据/约定/便利/遗留四栏，精确度只进证据栏 | router |
| `molecular-info-flow` 分子信息流定位 | 传递（半保留复制）/表达（中心法则不回流）/变异 | router |
| `research-target-selection` 研究选题四问 | 超前/几年可突破/方法匹配/有可信竞争者 | router |

## 怎么用

**给 agent 用**：把 `dist/natural-science-classics/` 整个目录复制到宿主 skills 目录即可（`SKILL.md` 是入口，`references/capabilities/` 是 11 张卡）。

```bash
cp -r dist/natural-science-classics ~/.claude/skills/
# 或项目级
cp -r dist/natural-science-classics <project>/.claude/skills/
```

**给人读**：先读 [`books/natural-science-classics/DIGEST.md`](books/natural-science-classics/DIGEST.md)（约 8 千字精华长文，含陷阱清单与作者局限）。想深入某一条，再按文中标注的 slug 去读能力卡。

## 仓库结构

```
books/natural-science-classics/     # 蒸馏过程（审计轨迹）
├── BOOK_OVERVIEW.md                # 阶段 0：整书理解 + 12 项关键任务清单
├── candidates/                     # 阶段 1：5 个 extractor 的原始候选（89 条）
├── verified.md                     # 阶段 1.5：三重验证（V1 来源 / V2 可执行 / V3 增益）
├── coverage-audit.md               # 任务 → 候选 → 判定 → 去向 的覆盖审计
├── references.md                   # 有依据但不编译为能力的参考内容
├── needs-review.md                 # 来源/条件/验证缺口（4 项）
├── rejected/                       # 去重淘汰记录（6 条，附 canonical ID）
├── GLOSSARY.md                     # 43 个术语的"作者用法"词典
├── DIGEST.md                       # 面向读者的精华长文
├── test-results.md                 # 阶段 4：盲测与输出评测结果
├── PIPELINE_STATE.md               # 断点续跑状态
└── .cangjie/capabilities/          # 唯一编译事实源
    ├── verified.yaml               # Capability Bundle（11 个能力 + 晋级门评审）
    ├── cards/*.md                  # R/I/A1/A2/E/B 六段能力卡
    ├── destinations.json           # 每个能力的去向映射
    └── book/{overview,glossary}.md
dist/natural-science-classics/      # 编译产物（可直接安装）
tools/                              # 文本化流水线（OCR + 语料构建）
```

## 质量记录

| 项目 | 结果 |
|---|---|
| 候选池 | 89 条（框架 22 / 原则 22 / 案例 25 / 反例 20）→ 11 个能力单元 |
| 三重验证 | 11/11 通过（V1 来源充分、V2 可执行、V3 任务增益） |
| 覆盖审计 | 12 项关键任务全部有候选与明确去向；2 项来源缺口已登记 |
| 触发盲测 | 74/77 = 96%；诱饵 22/22；跨能力混淆 0 误触发 |
| 路由可达 | 4/4 router 能力可达，无双触发 |
| 输出评测 | 3 个代表能力 13/13 断言通过（vs 无 skill 基线 3/13） |

**已知缺口**（如实标注，不掩盖）：
- 8 个能力未做实际输出评测，只做了触发测试。
- 亚里士多德"宇宙论"原文段未逐字核对（`needs-review.md` NR-01）。
- 书中未收录量子力学经典，涉及量子测量方法论的请求会落到边界外。
- 英文原文 OCR 有空格丢失，能力卡 R 段优先引用中文译文。

## 版权

原书文字版权归武汉大学出版社及编者所有。本仓库**不含**原书 PDF 与 OCR 全文（已在 `.gitignore` 中排除），只在能力卡 R 段引用不超过 150 字的片段并标注页码，用于评论与方法论提炼。

仓库自身的方法论产出（能力卡、审计文档、DIGEST、编译产物）以 MIT 许可发布。

## 蒸馏方法

用 [cangjie-skill](https://github.com/) 的 RIA-TV++ v2.5 流水线：Adler 整书理解 → 5 个 extractor 并行提取 → 三重验证 → 晋级门 → RIA++ 能力卡 → Zettelkasten 链接 → 压力测试 → 确定性编译。

源书为纯扫描 PDF（476 页，无文本层），先做 OCR（PyMuPDF 渲染 160 DPI + RapidOCR），再构建语料。脚本见 `tools/`。
