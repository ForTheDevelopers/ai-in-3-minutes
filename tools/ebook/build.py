"""把仓库里的文章构建成「3分钟搞懂AI」电子书（PDF + EPUB）。

用法：
    python3 tools/ebook/build.py                  # 全书
    python3 tools/ebook/build.py --chapters 01    # 样张：只放指定章节，可写多个

依赖：pandoc ≥ 3.1、typst ≥ 0.12（只出 EPUB 时可以没有）、Pillow；
字体：思源宋体 / 思源黑体（Noto Serif / Sans CJK SC）、JetBrains Mono、Noto Color Emoji。

仓库里的文章不改，下面这些转换只在构建时做：
- 去掉上一篇 / 下一篇 / 返回目录 / 返回首页导航
- 去掉每篇的「相关阅读」「资料来源」和「时效性提醒」：电子书按顺序读，不需要跳转推荐；
  资料来源留在线上版；时效问题由版本说明统一交代，每篇开头也有更新日期
- 去掉文章开头的「更新于」日期：全书统一以版本说明里的定稿时间为准
- 去掉动图：电子书里动不起来，只剩一帧反而看不懂
- 前言、阅读指南、版本说明里提到这些内容的句子，按 TEXT_PATCHES 换成电子书的说法
- 站内链接改成书内跳转；目标不在本次构建里的（样张）只留文字
- 图片缩小、压缩；originals.txt 里的原创配图右下角加「开发者Club · devclub.cc」
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DOCS = REPO / "docs"
BUILD = HERE / "build"
DIST = HERE / "dist"

TITLE = "3分钟搞懂AI"
SUBTITLE = "花几分钟，把一个 AI 概念真正弄明白"
AUTHOR = "开发者Club"
VERSION = "v1.0"  # 和版本说明、CHANGELOG 的写法一致
EDITION_DATE = "2026 年 12 月"
SITE = "https://devclub.cc/series/3min-ai"
GITHUB = "https://github.com/ForTheDevelopers/ai-in-3-minutes"
QRCODE = REPO / "assets" / "wechat-qrcode.jpg"
MARK = REPO / "assets" / "brand" / "mark.png"
STAMP_TEXT = "开发者Club · devclub.cc"
STAMP_FONT = Path.home() / "Library/Fonts/NotoSansCJKsc-Medium.otf"
MAX_IMAGE_WIDTH = 1400

FRONT = ["01-preface", "02-reading-guide", "03-about-this-edition"]
BACK = ["01-glossary", "02-afterword"]

NAV_RE = re.compile(r"^(← 上一篇|\[返回目录\]|\[← 返回首页\]|\[返回首页\])|上一篇：\[|下一篇：\[")
LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)")
IMAGE_LINE_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$")
# 图片下面的图注有两种写法：*图注：……* 和 <p align="center">图：……</p>（动图用「动画：」）
CAPTION_RE = re.compile(r"^(?:\*图注：(.+)\*|<p align=\"center\">(?:图|动画)：(.+)</p>)\s*$")
HEADING_RE = re.compile(r"^(#{1,6}) (.+)$")
BARE_URL_RE = re.compile(r"(?<![(<\[/])https?://[^\s)）\]，。；、>]+")
SECTION_RE = re.compile(r"^\*\*(相关阅读|资料来源)\*\*：?\s*$")
DROP_HEADING_RE = re.compile(r"^时效(性)?提醒$")
UPDATE_DATE_RE = re.compile(r" · 更新于 \d{4}-\d{2}-\d{2}")

# 书籍部分里说到「文末相关阅读 / 资料来源」的句子，电子书里换掉。原文改了会直接报错，提醒来这里同步
TEXT_PATCHES = {
    "00-start/01-preface.md": [
        ("并在每篇文末列出资料来源。", "每篇引用的资料来源都列在线上版对应文章的末尾。"),
        ("每篇文章都标注了更新日期，全书的知识截止时间", "全书的知识截止时间"),
    ],
    "00-start/02-reading-guide.md": [
        ("每篇文章的开头都标有难度和更新日期。", "每篇文章的开头都标有难度。"),
        ("| 更新日期 | 这篇文章的信息核对到哪一天，日期之后的变化没有反映在文中 |\n", ""),
        ("- **相关阅读**：文末列出和本篇关系最紧密的几篇文章，方便顺着读下去\n"
         "- **资料来源**：文末列出本篇引用的官方公告、论文、财报和权威报道\n", ""),
        ("都来自文末列出的资料来源。正文里为了阅读流畅，一般不在每个数字后面标出处，需要核对时请查看文末的资料来源。",
         "都来自官方公告、论文、财报和权威报道。正文里为了阅读流畅，不在每个数字后面标出处；"
         "电子书也没有收录各篇的资料来源，需要核对时，请查看线上版对应文章末尾的资料来源。"),
    ],
    "00-start/03-about-this-edition.md": [
        ("2026 年 12 月，各篇的具体截止日期以篇首的更新日期为准", "2026 年 12 月"),
        ("出处已在对应位置或文末资料来源中注明。", "出处已在图注或线上版对应文章的资料来源中注明。"),
    ],
}


@dataclass
class Doc:
    path: Path          # 仓库里的 md 文件
    anchor: str         # 书内锚点
    level: int          # 标题在书里的级别：部分 / 章 = 1，文章 = 2
    title: str = ""


def anchor_for(path: Path) -> str:
    rel = path.relative_to(DOCS).with_suffix("")
    parts = rel.parts
    if parts[0] in ("00-start", "99-appendix"):
        return "p-" + parts[1].split("-", 1)[1]
    if parts[-1] == "README" and len(parts) == 2:
        return "c-" + parts[0]
    return "a-" + "-".join(parts[:2])


def collect(chapters: list[str] | None) -> list[Doc]:
    docs = [Doc(DOCS / "00-start" / f"{n}.md", "", 1) for n in FRONT]
    for chapter in sorted(p for p in DOCS.iterdir() if re.match(r"^(0[1-9]|10)-", p.name)):
        if chapters and chapter.name[:2] not in chapters:
            continue
        docs.append(Doc(chapter / "README.md", "", 1))
        for article in sorted(p for p in chapter.iterdir() if p.is_dir()):
            docs.append(Doc(article / "README.md", "", 2))
    docs += [Doc(DOCS / "99-appendix" / f"{n}.md", "", 1) for n in BACK]
    for d in docs:
        d.anchor = anchor_for(d.path)
    return docs


# ---------- 图片 ----------

def load_originals() -> set[str]:
    path = HERE / "originals.txt"
    if not path.exists():
        return set()
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")}


def stamp(img: Image.Image) -> Image.Image:
    """右下角加一行半透明小字。"""
    img = img.convert("RGBA")
    size = max(14, img.width // 60)
    font = ImageFont.truetype(str(STAMP_FONT), size)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    box = draw.textbbox((0, 0), STAMP_TEXT, font=font)
    pad = size // 2
    x = img.width - (box[2] - box[0]) - pad * 2
    y = img.height - (box[3] - box[1]) - pad * 2
    draw.text((x, y), STAMP_TEXT, font=font, fill=(60, 60, 60, 150),
              stroke_width=max(1, size // 10), stroke_fill=(255, 255, 255, 150))
    return Image.alpha_composite(img, layer)


def process_image(src: Path, originals: set[str]) -> str:
    """缩小、压缩、按需加角标，返回 build/ 下的相对路径。"""
    rel = src.relative_to(REPO).as_posix()
    name = "-".join(src.relative_to(DOCS).parts[:2] + (src.stem,)) + ".jpg"
    dst = BUILD / "images" / name
    # 原图、角标名单或脚本本身改过，就重新生成
    deps = [src, HERE / "originals.txt", Path(__file__)]
    newest = max(d.stat().st_mtime for d in deps if d.exists())
    if dst.exists() and dst.stat().st_mtime >= newest:
        return f"images/{name}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    img = Image.open(src)
    if img.width > MAX_IMAGE_WIDTH:
        img = img.resize((MAX_IMAGE_WIDTH, round(img.height * MAX_IMAGE_WIDTH / img.width)), Image.LANCZOS)
    if rel in originals:
        img = stamp(img)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGB", img.size, "white")
        bg.paste(img, mask=img.split()[-1])
        img = bg
    img.convert("RGB").save(dst, "JPEG", quality=82, optimize=True, progressive=True)
    return f"images/{name}"


# ---------- 文本转换 ----------

def soft_break_url(url: str) -> str:
    """长网址在 PDF 里不会自动换行，在分隔符后面插零宽空格。"""
    return re.sub(r"([/.\-_?=&#])", "\\1\u200b", url)


def link_bare_urls(line: str) -> str:
    pieces = line.split("`")
    for i in range(0, len(pieces), 2):  # 只处理行内代码以外的部分
        pieces[i] = BARE_URL_RE.sub(lambda m: f"[{soft_break_url(m.group(0))}]({m.group(0)})", pieces[i])
    return "`".join(pieces)


INLINE_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)\s]+\)")


def split_inline_images(lines: list[str]) -> list[str]:
    """图片和正文、图注挤在同一行时，拆成单独的段落，后面才能按图片和图注处理。"""
    out: list[str] = []
    in_code = False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
        m = None if in_code else INLINE_IMAGE_RE.search(line)
        if not m or line.strip() == m.group(0):
            out.append(line)
            continue
        before, after = line[:m.start()].strip(), line[m.end():].strip()
        out += ([before, ""] if before else []) + [m.group(0)] + (["", after] if after else [])
    return out


class Book:
    def __init__(self, docs: list[Doc]) -> None:
        self.docs = docs
        self.by_path = {d.path.resolve(): d for d in docs}
        self.originals = load_originals()

    def internal_link(self, doc: Doc, m: re.Match) -> str:
        label, href = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", href) or href.startswith("#"):
            return m.group(0)
        target = (doc.path.parent / href.split("#")[0]).resolve()
        if target.is_dir():
            target = target / "README.md"
        hit = self.by_path.get(target)
        return f"[{label}](#{hit.anchor})" if hit else label

    def read(self, doc: Doc) -> list[str]:
        text = doc.path.read_text(encoding="utf-8")
        for old, new in TEXT_PATCHES.get(doc.path.relative_to(DOCS).as_posix(), []):
            if text.count(old) != 1:
                raise SystemExit(f"{doc.path.name} 里找不到要替换的句子，原文可能改过：{old[:30]}…")
            text = text.replace(old, new)
        lines = split_inline_images(text.rstrip().split("\n"))
        # 去掉结尾的导航和它上面的分隔线
        while lines and (NAV_RE.search(lines[-1]) or lines[-1].strip() in ("", "---")):
            lines.pop()
        return lines

    def convert(self, doc: Doc) -> str:
        lines = self.read(doc)
        out: list[str] = []
        in_code = False
        dropping = False  # 正在跳过的小节：时效性提醒、相关阅读、资料来源
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("```"):
                in_code = not in_code
            if in_code or line.startswith("```"):
                if not dropping:
                    out.append(line)
                i += 1
                continue
            m = HEADING_RE.match(line)
            if m:
                hashes, text = m.groups()
                dropping = bool(DROP_HEADING_RE.match(text.strip()))
                if dropping:
                    i += 1
                    continue
                if not doc.title:
                    doc.title = text.strip()
                    out.append(f"{'#' * doc.level} {doc.title} {{#{doc.anchor}}}")
                else:
                    out.append(f"{'#' * min(6, len(hashes) + 1)} {text}")
                i += 1
                continue
            if SECTION_RE.match(line):
                dropping = True
            if dropping:
                i += 1
                continue
            im = IMAGE_LINE_RE.match(line)
            if im:
                alt, href = im.groups()
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                cap = CAPTION_RE.match(lines[j]) if j < len(lines) else None
                src = (doc.path.parent / href).resolve()
                if src.suffix.lower() != ".gif":
                    caption = (cap.group(1) or cap.group(2)).strip() if cap else alt
                    out.append(f"![{caption}]({process_image(src, self.originals)})")
                i = j + 1 if cap else i + 1
                continue
            if line.startswith("> "):
                line = UPDATE_DATE_RE.sub("", line)
            line = LINK_RE.sub(lambda mm: self.internal_link(doc, mm), line)
            line = link_bare_urls(line).replace("⭐", "★")
            out.append(line)
            i += 1
        # 去掉小节后结尾可能剩下的空行和分隔线
        while out and out[-1].strip() in ("", "---"):
            out.pop()
        return "\n".join(out)


def copyright_page() -> str:
    return f"""# 版权信息 {{#p-copyright}}

**{TITLE}**

{SUBTITLE}

- 作者：{AUTHOR}
- 版本：{VERSION}（{EDITION_DATE}）
- 线上版：[{soft_break_url(SITE)}]({SITE})
- GitHub：[{soft_break_url(GITHUB)}]({GITHUB})

本书采用[知识共享署名-非商业性使用-相同方式共享 4.0 国际许可协议（CC BY-NC-SA 4.0）](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)发布：可以自由转载、分享和改编，但需要注明出处「{AUTHOR}《{TITLE}》」，不得用于商业用途，改编后的作品也要用同样的协议发布。

书中的官网截图、产品界面截图、论文图表等第三方图片，版权归原作者所有，仅用于介绍和评论，不在上述许可范围内。\n\n各篇文章引用的官方公告、论文、财报和报道，列在线上版对应文章的末尾。

发现内容有误或已经过时，欢迎到 GitHub 提 Issue，或者在公众号「{AUTHOR}」留言。
"""


def follow_page(anchor: str, title: str, lead: str) -> str:
    return f"""# {title} {{#{anchor}}}

{lead}

![微信扫码关注公众号「{AUTHOR}」]({BUILD_QR}){{width=40%}}

- 公众号：**{AUTHOR}**（Code · Coffee · Community）
- 网站：[{soft_break_url(SITE)}]({SITE})
- GitHub：[{soft_break_url(GITHUB)}]({GITHUB})
"""


BUILD_QR = "images/wechat-qrcode.jpg"


def assemble(chapters: list[str] | None) -> tuple[Path, list[Doc]]:
    if BUILD.exists():
        for p in BUILD.iterdir():
            if p.name != "images":
                shutil.rmtree(p) if p.is_dir() else p.unlink()
    (BUILD / "images").mkdir(parents=True, exist_ok=True)
    shutil.copy2(QRCODE, BUILD / BUILD_QR)
    shutil.copy2(MARK, BUILD / "images" / "mark.png")

    docs = collect(chapters)
    book = Book(docs)
    body = {d.anchor: book.convert(d) for d in docs}
    parts = [copyright_page()]
    for d in docs:
        parts.append(body[d.anchor])
        if d.anchor == "p-preface":
            parts.append(follow_page("p-follow", "关注我们", "这本书会持续更新。关注公众号，可以第一时间收到新篇目、修订和新版电子书的消息。"))
    parts.append(follow_page("p-back", "写在最后", "感谢读到这里。AI 变化很快，本书的线上版会持续修订，最新版电子书也会在线上版和 GitHub 发布。"))
    md = BUILD / "book.md"
    md.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    return md, docs


# ---------- 输出 ----------

PANDOC_FROM = "markdown-tex_math_dollars-raw_tex-smart-subscript-superscript-implicit_header_references-citations"


def build_pdf(md: Path, out: Path) -> bool:
    if not shutil.which("typst"):
        print("没有找到 typst，跳过 PDF")
        return False
    typ = BUILD / "book.typ"
    subprocess.run([
        "pandoc", str(md), "-f", PANDOC_FROM, "-t", "typst", "--columns=10000",
        "--template", str(HERE / "template.typ"), "-o", str(typ),
        "-M", f"title={TITLE}", "-M", f"subtitle={SUBTITLE}", "-M", f"author={AUTHOR}",
        "-M", f"version={VERSION}", "-M", f"edition-date={EDITION_DATE}", "-M", f"site={SITE}",
    ], check=True, cwd=BUILD)
    subprocess.run(["typst", "compile", "--root", str(REPO), str(typ), str(out)], check=True, cwd=BUILD)
    return True


def build_cover_png() -> Path | None:
    if not shutil.which("typst"):
        return None
    png = BUILD / "cover.png"
    subprocess.run(["typst", "compile", "--root", str(REPO), "--format", "png", "--ppi", "200",
                    "--input", f"version={VERSION}", "--input", f"date={EDITION_DATE}",
                    str(HERE / "cover.typ"), str(png)], check=True, cwd=BUILD)
    return png


def build_epub(md: Path, out: Path) -> None:
    cmd = [
        "pandoc", str(md), "-f", PANDOC_FROM, "-t", "epub3", "-o", str(out),
        "--toc", "--toc-depth=2", "--split-level=2", "--css", str(HERE / "epub.css"),
        "-M", f"title={TITLE}", "-M", f"subtitle={SUBTITLE}", "-M", f"author={AUTHOR}",
        "-M", "lang=zh-CN", "-M", f"rights=CC BY-NC-SA 4.0，{AUTHOR}",
        "-M", f"publisher={AUTHOR}", "-M", f"date={VERSION}",
        "--resource-path", str(BUILD),
    ]
    cover = build_cover_png()
    if cover:
        cmd += ["--epub-cover-image", str(cover)]
    subprocess.run(cmd, check=True, cwd=BUILD)


def main() -> None:
    ap = argparse.ArgumentParser(description="构建「3分钟搞懂AI」电子书")
    ap.add_argument("--chapters", nargs="*", help="只构建这些章节（如 01 02），用来出样张")
    args = ap.parse_args()
    chapters = [c.zfill(2) for c in args.chapters] if args.chapters else None

    md, _ = assemble(chapters)
    DIST.mkdir(exist_ok=True)
    suffix = f"-样张-第{'、'.join(str(int(c)) for c in chapters)}章" if chapters else ""
    stem = f"{TITLE}-{VERSION}{suffix}"
    build_epub(md, DIST / f"{stem}.epub")
    print(f"wrote {DIST / f'{stem}.epub'}")
    if build_pdf(md, DIST / f"{stem}.pdf"):
        print(f"wrote {DIST / f'{stem}.pdf'}")


if __name__ == "__main__":
    main()
