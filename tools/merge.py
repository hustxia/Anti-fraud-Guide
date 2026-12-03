# 由分篇合并为全书并重建目录
#
# 用法：
#   python3 tools/merge.py
#
# 行为：
#   1. 依次读取 分篇/part0..part12
#   2. 按「序章 / 篇 / 章 / 附录」重建目录
#   3. 统计有效字数（去空白与 Markdown 符号）并刷新头部
#   4. 覆盖写入 防骗指南-全书.md

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = [
    "part0-序章.md",
    "part1-底层逻辑篇.md",
    "part2-识别篇.md",
    "part3-高发骗局上篇.md",
    "part4-高发骗局下篇.md",
    "part5-AI新型篇.md",
    "part6-线下熟人篇.md",
    "part7-分人群篇.md",
    "part8-工具箱篇.md",
    "part9-黄金24小时篇.md",
    "part10-法律边界篇.md",
    "part11-长期体系篇.md",
    "part12-附录.md",
]


def count_chars(text: str) -> int:
    """有效字数：去掉 Markdown 标记、空白，标点保留。"""
    return len(re.sub(r"[#*\->|`\n\r\s]", "", text))


def build_toc(lines):
    toc = ["## 目录", ""]
    for ln in lines:
        if ln.startswith("# 序章"):
            toc.append(f"- {ln[2:]}")
        elif ln.startswith("# 第") and "篇" in ln and not ln.startswith("## "):
            toc.append("")
            toc.append(f"**{ln[2:]}**")
        elif ln.startswith("## 第"):
            toc.append(f"- {ln[3:]}")
        elif ln.startswith("## 附录") or ln.startswith("# 附录"):
            toc.append(f"- {ln.lstrip('# ')}")
    toc.append("")
    return toc


def main():
    missing = [p for p in PARTS if not (ROOT / "分篇" / p).exists()]
    if missing:
        raise SystemExit(f"缺少分篇文件：{missing}")

    body = "\n\n---\n\n".join(
        (ROOT / "分篇" / p).read_text(encoding="utf-8").strip() for p in PARTS
    )
    lines = body.splitlines()

    toc = build_toc(lines)
    plain = count_chars(body)
    chapters = [l for l in lines if re.match(r"^## 第 \d+ 章", l)]
    sections = [l for l in lines if re.match(r"^# 第[一二三四五六七八九十]+篇", l)]
    appendix = [l for l in lines if re.match(r"^#{1,2} 附录 [A-G]", l)]

    head = (
        "# 防骗指南：识破套路，守住你的钱袋子\n\n"
        "> 一本讲透骗局底层逻辑、可操作、反操纵的防骗手册。\n"
        f"> {len(sections)} 篇 · {len(chapters)} 章 · {len(appendix)} 个附录 · "
        f"约 {round(plain / 10000, 1)} 万字\n\n"
        "本书每一章统一结构：**场景引入 → 套路拆解 → 原理说明 → 真实案例 → 可执行清单 → 一句话铁律**。\n"
        "写作原则：所有骗局最终都落到「钱」或「信息」；数据标注来源，事实/推测/未知分离；不渲染恐慌、不羞辱受害者。\n\n"
        "---\n\n"
    )

    out = head + "\n".join(toc) + "\n\n---\n\n" + body + "\n"
    target = ROOT / "防骗指南-全书.md"
    target.write_text(out, encoding="utf-8")

    print(f"已生成 {target.name}")
    print(f"章节 {len(chapters)} · 篇 {len(sections)} · 附录 {len(appendix)}")
    print(f"有效字数 {plain}（约 {round(plain / 10000, 1)} 万字）")


if __name__ == "__main__":
    main()
