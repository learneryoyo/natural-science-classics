# PIPELINE_STATE — 自然科学经典导引（第三版）

## 来源

- **书名**: 自然科学经典导引（第三版）
- **主编**: 桑建平（副主编 彭华）
- **出版**: 武汉大学出版社，2021 年 7 月第 3 版
- **ISBN**: 978-7-307-22414-8
- **源文件**: 476 页纯扫描 PDF（无文本层），不入库
- **文本化**: PyMuPDF 160 DPI + RapidOCR → 476 页 txt → `corpus/full_text.md`（613k 字）+ `corpus/guides.md`（54k 字，十篇导引）
- **slug**: `natural-science-classics`
- **输出模式**: single（`--output single --yes`，遵循 single-first；备选 compact pack 为 8 个可发现入口）

## 阶段状态

| 阶段 | 状态 | 产出 |
|---|---|---|
| 文本化 | ✅ 完成 | 476/476 页，`tools/` 脚本可复现 |
| 0 整书理解 | ✅ 完成 | `BOOK_OVERVIEW.md`（含 12 项关键任务清单） |
| 1 并行提取 | ✅ 完成 | `candidates/` 5 份共 89 条（框架 22 / 原则 22 / 案例 25 / 反例 20） |
| 1.5 三重验证 | ✅ 完成 | `verified.md` 11 个能力单元全通过；`coverage-audit.md`；`references.md`；`needs-review.md`；`rejected/` 6 条 |
| 1.6 晋级门 | ✅ 完成 | 7 promoted + 4 router；`destinations.json`；预算 8（1 入口 + 7 晋级） |
| 2 RIA++ 能力卡 | ✅ 完成 | `cards/` 11 张，R/I/A1/A2/E/B 六段齐全 |
| 3 链接 | ✅ 完成 | 21 条 also_read + 各卡"相关能力"段；`GLOSSARY.md` 43 条 |
| 4 压力测试 | ⚠️ 部分完成 | 触发盲测 74/77（96%），诱饵 22/22；输出评测仅 3/11 个能力（13/13 断言） |
| 5 编译交付 | ✅ 完成 | `dist/natural-science-classics`（single，run-20261204-143224-cafbcd）；`DIGEST.md` |

## 已知缺口（交付时须说明）

1. **输出评测未覆盖全部能力**：11 个中只实测 3 个（natural-selection-explanation、sci-demarcation、reference-frame-invariance），其余 8 个只做了触发测试。因此本包按"触发层已验收、输出层部分验收"交付。
2. **NR-01**：亚里士多德"宇宙论"原文段（书页 47 起）未逐字核对，目的论替换的原始表述依导引转述。
3. **NR-02**："精确度不能判体系优劣"出自课程研讨学生发言（书页 402），编者肯定但非作者原文。
4. **NR-03**：英文原文 OCR 空格丢失，英文引用须人工补空格。
5. **NR-04**：书中无量子力学经典，涉及量子测量方法论的请求落在边界外。

## 断点续跑说明

若要补做剩余 8 个能力的输出评测：从阶段 4 继续，用 `books/natural-science-classics/.cangjie/eval/*.test-prompts.json` 的 should_trigger 用例设计任务，按 `test-results.md` 的三变体协议（with_skill / without_skill）执行，结果追加到该文件。

若要改成 pack：`cangjie.py compile --bundle ... --output pack --yes`，产物为 1 个来源路由入口 + 7 个晋级 Skill。
