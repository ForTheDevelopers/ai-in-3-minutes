"""找出仓库里哪些配图是原创的，写到 originals.txt，构建电子书时只给这些图加角标。

用法（作者本机）：
    python3 tools/ebook/classify_images.py <源文章目录>

判断规则：
- 动图（.gif）都是作者自己做的动画，算原创
- 源目录里有同名 prompts/<名字>.md 的，是 AI 按提示词生成的配图，算原创
- 其余的是官网截图、论文图表、README 截图等第三方图片，不加角标
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DOCS = REPO / "docs"


def prompt_stems(source_root: Path) -> set[str]:
    return {p.stem for p in source_root.rglob("prompts/*.md")}


def classify(source_root: Path) -> tuple[list[str], list[str]]:
    stems = prompt_stems(source_root)
    originals, others = [], []
    for img in sorted(DOCS.glob("*/*/images/*")):
        rel = img.relative_to(REPO).as_posix()
        if img.suffix.lower() == ".gif" or img.stem in stems:
            originals.append(rel)
        else:
            others.append(rel)
    return originals, others


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    source_root = Path(sys.argv[1]).expanduser()
    if not source_root.is_dir():
        raise SystemExit(f"找不到源目录：{source_root}")
    originals, others = classify(source_root)
    header = "# 原创配图（构建电子书时加角标），由 classify_images.py 生成，可手工增删\n"
    (HERE / "originals.txt").write_text(header + "\n".join(originals) + "\n", encoding="utf-8")
    print(f"原创 {len(originals)} 张，第三方 {len(others)} 张，已写入 originals.txt")


if __name__ == "__main__":
    main()
