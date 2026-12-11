// 封面。build.py 用它出 EPUB 的封面图，PDF 模板也导入这里的 cover 函数。
// 单独编译：typst compile --root <仓库> --input version=v1.0.0 --input date="2026 年 12 月" cover.typ cover.png

#let orange = rgb("#FF5A1F")
#let ink = rgb("#111111")
#let cream = rgb("#F3F0E8")
#let sub = rgb("#6b665d")

// 居中构图：标识、书名、副标题沿中轴排下来，上下用色带收住
#let cover(version: "", date: "") = page(
  width: 148mm, height: 210mm, margin: 0pt, fill: cream, header: none, footer: none,
)[
  #set text(font: ("Noto Sans CJK SC",), fill: ink, lang: "zh", cjk-latin-spacing: none)
  #set align(center)
  // 间距全部由下面的 v() 控制，不叠加按字号计算的段距
  #set par(spacing: 0pt, leading: 0.5em)
  #place(top, rect(width: 100%, height: 7mm, fill: orange))
  #place(bottom, rect(width: 100%, height: 7mm, fill: ink))

  #v(50mm)
  #image("../../assets/brand/mark.png", width: 32mm)
  #v(16mm)
  #text(size: 36pt, weight: "bold", tracking: 0.02em)[3分钟搞懂AI]
  #v(7mm)
  #text(size: 12.5pt, fill: sub)[花几分钟，把一个 AI 概念真正弄明白]
  #v(10mm)
  #line(length: 18mm, stroke: 2pt + orange)
  #v(6mm)
  #text(size: 9.5pt, fill: sub, tracking: 0.05em)[10 章 · 110 篇 · 从神经网络到 Agent]
  // 弹性留白把作者信息推到底部，内容再多也不会重叠
  #v(1fr)
  #text(size: 12pt, weight: "medium")[开发者Club]
  #v(3mm)
  #text(size: 8.5pt, fill: sub)[devclub.cc · #version · #date]
  #v(22mm)
]

// 单独编译时出封面图；被 import 时这段内容不会输出
#cover(version: sys.inputs.at("version", default: ""), date: sys.inputs.at("date", default: ""))
