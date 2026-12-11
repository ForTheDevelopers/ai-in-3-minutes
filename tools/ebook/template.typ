// pandoc 的 typst 模板。版式：A5，正文思源宋体，标题思源黑体，品牌色像素沙漏橙。
// 字重刻意放轻：标题最重用 Bold，正文里的加粗用 Medium，避免黑体压住宋体正文。
$definitions.typst()$

#import "../cover.typ": cover, orange, ink, cream

#let muted = rgb("#8a857c")
#let body-color = rgb("#2b2925")
#let sans = ("Noto Sans CJK SC", "Noto Color Emoji")
#let footer-text = "3分钟搞懂AI · 开发者Club · devclub.cc"

#set document(title: "$title$", author: "$author$")
// 中英文之间的空格以原文为准，不自动加
#set text(
  font: ("Noto Serif CJK SC", "Noto Color Emoji"), size: 10.5pt, fill: body-color,
  lang: "zh", region: "cn", cjk-latin-spacing: none,
)
// 行距约 1.9 倍，段距再拉开一些，手机上读不挤
#set par(justify: true, leading: 1.05em, spacing: 1.55em)
#show strong: set text(font: sans, weight: "medium", fill: ink)

// 标题
#show heading: set text(font: sans, fill: ink)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(22mm)
  block(below: 12mm)[
    #line(length: 14mm, stroke: 2.5pt + orange)
    #v(5mm)
    #text(size: 21pt, weight: "bold", it.body)
  ]
}
#show heading.where(level: 2): it => {
  pagebreak(weak: true)
  v(8mm)
  block(below: 8mm, text(size: 17pt, weight: "bold", it.body))
}
#show heading.where(level: 3): set text(size: 12.5pt, weight: "medium")
#show heading.where(level: 3): set block(above: 2.2em, below: 1.1em)
#show heading.where(level: 4): set text(size: 11pt, weight: "medium")
#show heading.where(level: 4): set block(above: 1.8em, below: 1em)

// 列表
#set list(marker: text(fill: orange)[•], indent: 0.2em, body-indent: 0.6em, spacing: 1em)
#set enum(indent: 0.2em, body-indent: 0.6em, spacing: 1em)
// 列表项短、常带长网址，两端对齐会把空隙堆在网址前面，改成左对齐
#show list: set par(justify: false)
#show enum: set par(justify: false)

// 链接、代码、引用、表格、图片
#show link: set text(fill: rgb("#c2410c"))
#show raw: set text(font: ("JetBrains Mono", "Noto Sans CJK SC"), size: 8.5pt)
#show raw.where(block: true): set par(leading: 0.7em, justify: false)
#show raw.where(block: true): it => block(
  width: 100%, fill: rgb("#f6f4ef"), inset: 9pt, radius: 3pt, it,
)
#show quote.where(block: true): it => block(
  width: 100%, inset: (left: 10pt, y: 4pt), stroke: (left: 2pt + orange),
  text(size: 9.5pt, fill: rgb("#5b574f"), it.body),
)
#set table(stroke: 0.5pt + rgb("#d9d4c8"), inset: (x: 5pt, y: 6pt))
#show table: set text(size: 8.5pt)
#show table: set par(justify: false, leading: 0.75em)
#show table.cell.where(y: 0): set text(font: sans, weight: "medium", fill: ink)
#show table.cell: set align(left)
#show figure.where(kind: table): set block(breakable: true)
#show figure.where(kind: image): set block(breakable: false, above: 1.8em, below: 1.8em)
#show figure.caption: set text(size: 8.5pt, fill: muted)
#show figure.caption: set par(leading: 0.8em)
#set figure(numbering: none, gap: 0.9em)
#set image(width: 100%)

// 目录
#show outline.entry: set text(font: sans, size: 9.5pt)
#show outline.entry.where(level: 1): it => {
  v(0.8em)
  text(weight: "medium", it)
}

// 封面（不编页码）
#cover(version: "$version$", date: "$edition-date$")

// 页眉：当前部分或章的标题；新的一章开始的那一页不显示
// 页脚：出处和页码，起水印的作用
#set page(
  width: 148mm, height: 210mm,
  margin: (x: 16mm, top: 20mm, bottom: 20mm),
  header: context {
    let here-page = here().page()
    let starts = query(heading.where(level: 1)).filter(h => h.location().page() == here-page)
    if starts.len() > 0 { return }
    let prev = query(heading.where(level: 1).before(here()))
    if prev.len() > 0 {
      set text(size: 7.5pt, fill: muted, font: sans)
      align(right, prev.last().body)
    }
  },
  footer: context {
    set text(size: 7.5pt, fill: muted, font: sans)
    footer-text
    h(1fr)
    counter(page).display()
  },
)

#outline(title: [目录], depth: 2)

#counter(page).update(1)

$body$
