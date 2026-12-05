import os, re, json

SRC = r"C:/Users/smart/Desktop/自科论文/.extract/pages"
OUT = r"C:/Users/smart/Desktop/自科论文/.extract/corpus"
os.makedirs(OUT, exist_ok=True)
OFFSET = 16  # PDF 索引 - 16 = 书页码

# 10 部经典的导引区间（PDF 索引，含首含尾）
GUIDES = [
    ("G01", "《理想国》导引", 19, 22, "周祝红"),
    ("G02", "《形而上学》导引", 35, 39, "周祝红"),
    ("G03", "《西方科学的起源》导引", 59, 61, "祁宁"),
    ("G04", "《自然哲学之数学原理》导引", 95, 97, "祁宁"),
    ("G05", "《狭义与广义相对论浅说》导引", 127, 129, "祁宁"),
    ("G06", "《物种起源》导引", 175, 183, "杜润蕾"),
    ("G07", "《DNA：生命的秘密》导引", 231, 239, "杜润蕾"),
    ("G08", "《惊人的假说》导引", 283, 291, "王传毅"),
    ("G09", "《几何原本》导引", 371, 375, "黄正华"),
    ("G10", "《科学与假设》导引", 411, 418, "王传毅"),
]

def load(i):
    p = os.path.join(SRC, f"{i:04d}.txt")
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read().strip()

# 全文
parts = []
for i in range(476):
    t = load(i)
    if not t:
        continue
    parts.append(f"\n\n<!-- pdf:{i} book:{i-OFFSET} -->\n[书页 {i-OFFSET}]\n{t}")
full = "# 自然科学经典导引（第三版）— OCR 全文\n\n" + "".join(parts)
with open(os.path.join(OUT, "full_text.md"), "w", encoding="utf-8") as f:
    f.write(full)

# 导引合集
gp = ["# 十篇“导引”（编者导读）全文 — 方法论核心语料\n"]
for gid, title, a, b, author in GUIDES:
    gp.append(f"\n\n## {gid} {title}（{author}，书页 {a-OFFSET}–{b-OFFSET}）\n")
    for i in range(a, b + 1):
        gp.append(f"\n[书页 {i-OFFSET}]\n" + load(i))
guides = "".join(gp)
with open(os.path.join(OUT, "guides.md"), "w", encoding="utf-8") as f:
    f.write(guides)

print("full_text chars", len(full))
print("guides chars", len(guides))
for gid, title, a, b, author in GUIDES:
    n = sum(len(load(i)) for i in range(a, b + 1))
    print(gid, title, f"pdf {a}-{b}", "chars", n)
