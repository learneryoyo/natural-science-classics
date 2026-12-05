# tools — 文本化流水线（可复现）

源书是纯扫描 PDF（476 页，无文本层），蒸馏前需要先做 OCR。两个脚本按顺序执行。

## 1. `ocr_pages.py`

- 依赖：`pymupdf`、`rapidocr_onnxruntime`、`onnxruntime`
- 做法：PyMuPDF 按 160 DPI 渲染每页 → RapidOCR 识别 → 写 `pages/NNNN.txt`
- 可续跑：已存在且非空的 txt 会跳过
- 并行：5 进程，每进程 3 个 ONNX 线程
- 注意：脚本**不删除**中间 PNG。宿主的文件删除保护钩子会拦截 `os.remove` 并导致 worker 进程退出，曾造成"隔页丢失"（偶数页有结果、奇数页没有）。宁可留 PNG，事后手动清理。

```bash
python tools/ocr_pages.py
```

## 2. `build_corpus.py`

把逐页 txt 拼成两份语料（输出到 `corpus/`，**不入库**）：

- `full_text.md` — 全文，每页带 `<!-- pdf:N book:M -->` 与 `[书页 M]` 标记（`M = N - 16`，因为书前有 16 页封面/版权/序/目录）
- `guides.md` — 十篇编者"导引"的合集（54k 字），是全书方法论密度最高的部分，也是 extractor 的主语料

```bash
python tools/build_corpus.py
```

## 已知文本质量问题

- OCR 有字形错误（"因徒"→"囚徒"、"天家"→"大家"、"理型"偶尔作"理形"）
- 英文段落的空格丢失严重（`butevenwhen`），做英文引用时需按词义补空格
- 图表、脚注编号可能与正文混排

蒸馏时对引文做**最小校正**，并在能力卡 R 段注明"OCR 校正"。
