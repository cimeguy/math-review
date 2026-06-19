#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tikz2svg.py —— 把一个 .tex 笔记里的所有 tikzpicture 渲染成 SVG，并把生成的图
按出现顺序回填到对应的 markdown 文件（替换 tex2md.py 留下的图示占位注释）。

依赖（需先安装，脚本会自检）：
  - latex 或 xelatex
  - dvisvgm（latex 路线）  或  pdflatex + pdftocairo/pdf2svg（pdf 路线）
推荐安装：brew install --cask basictex
         然后：sudo tlmgr update --self && sudo tlmgr install standalone dvisvgm preview pgf

用法：
  # 只渲染 SVG（不回填 md）
  python3 tools/tikz2svg.py <in.tex> --out-dir site/docs/public/figures --prefix ch1
  # 渲染并回填到 md（按顺序替换占位注释）
  python3 tools/tikz2svg.py <in.tex> --out-dir site/docs/public/figures --prefix ch1 \
      --md site/docs/advanced-math/1-function-and-limit.md --web-base /figures
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

PLACEHOLDER = "<!-- 此处原文为 TikZ 图示，网站暂略 -->"


def have(cmd: str) -> bool:
    return shutil.which(cmd) is not None


def read(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def extract_preamble_bits(tex: str) -> str:
    """抽取 standalone 文档需要的颜色/库定义，尽量复刻原图所需环境。"""
    bits = []
    for m in re.finditer(r"\\definecolor\{[^}]*\}\{[^}]*\}\{[^}]*\}", tex):
        bits.append(m.group(0))
    for m in re.finditer(r"\\usetikzlibrary\{[^}]*\}", tex):
        bits.append(m.group(0))
    # 去重保序
    seen = set()
    uniq = []
    for b in bits:
        if b not in seen:
            seen.add(b)
            uniq.append(b)
    return "\n".join(uniq)


def extract_tikz(tex: str):
    """按出现顺序返回所有 tikzpicture 环境（含 \begin/\end）。"""
    return re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", tex, flags=re.DOTALL)


STANDALONE_TMPL = r"""\documentclass[tikz,border=4pt]{standalone}
\usepackage{ctex}
\usepackage{amsmath,amssymb}
\usepackage{tikz}
%(preamble)s
\begin{document}
%(body)s
\end{document}
"""


def render_one(tikz: str, preamble: str, out_svg: str, workdir: str, idx: int) -> bool:
    src = STANDALONE_TMPL % {"preamble": preamble, "body": tikz}
    base = os.path.join(workdir, f"fig{idx}")
    with open(base + ".tex", "w", encoding="utf-8") as f:
        f.write(src)

    # 路线一：xelatex/latex -> pdf -> pdftocairo/pdf2svg
    # 路线二：latex -> dvi -> dvisvgm
    # ctex 需要 xelatex（或 lualatex），所以优先 xelatex 出 pdf，再转 svg。
    def run(cmd):
        return subprocess.run(cmd, cwd=workdir, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT).returncode == 0

    ok = False
    if have("xelatex"):
        ok = run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", base + ".tex"])
        if ok and os.path.exists(base + ".pdf"):
            if have("pdftocairo"):
                ok = run(["pdftocairo", "-svg", base + ".pdf", out_svg])
            elif have("pdf2svg"):
                ok = run(["pdf2svg", base + ".pdf", out_svg])
            elif have("dvisvgm"):  # dvisvgm 也能吃 pdf（--pdf）
                ok = run(["dvisvgm", "--pdf", base + ".pdf", "-o", out_svg])
            else:
                print("  [!] 缺少 pdf->svg 工具（pdftocairo/pdf2svg/dvisvgm）", file=sys.stderr)
                ok = False
            return ok and os.path.exists(out_svg)
    # 退路：latex -> dvi -> dvisvgm（不支持 ctex 中文，仅适合无中文图）
    if have("latex") and have("dvisvgm"):
        ok = run(["latex", "-interaction=nonstopmode", "-halt-on-error", base + ".tex"])
        if ok and os.path.exists(base + ".dvi"):
            ok = run(["dvisvgm", base + ".dvi", "-o", out_svg])
            return ok and os.path.exists(out_svg)
    return False


def backfill_md(md_path: str, web_paths: list, prefix: str):
    """把 md 里的占位注释按顺序替换成图片引用。"""
    md = read(md_path)
    count = md.count(PLACEHOLDER)
    if count == 0:
        print(f"  [i] {md_path} 中没有图示占位符，跳过回填")
        return
    it = iter(web_paths)

    def repl(_m):
        try:
            p = next(it)
        except StopIteration:
            return PLACEHOLDER
        return f'\n<img src="{p}" alt="图示" class="tikz-fig" />\n'

    new_md = re.sub(re.escape(PLACEHOLDER), repl, md)
    write(md_path, new_md)
    used = min(count, len(web_paths))
    print(f"  [✓] 回填 {used}/{count} 处占位符（共有 {len(web_paths)} 张图）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--prefix", required=True, help="SVG 文件名前缀，如 ch1")
    ap.add_argument("--md", help="要回填的 markdown 文件（可选）")
    ap.add_argument("--web-base", default="/figures", help="md 中引用图片的基路径")
    args = ap.parse_args()

    if not (have("xelatex") or (have("latex") and have("dvisvgm"))):
        print("✗ 未检测到可用 LaTeX 工具链。请先安装：", file=sys.stderr)
        print("    brew install --cask basictex", file=sys.stderr)
        print("    sudo tlmgr update --self && sudo tlmgr install standalone dvisvgm preview pgf ctex", file=sys.stderr)
        sys.exit(2)

    tex = read(args.tex)
    preamble = extract_preamble_bits(tex)
    figs = extract_tikz(tex)
    if not figs:
        print("  [i] 该 tex 中没有 tikzpicture")
        return
    print(f"发现 {len(figs)} 张 tikz 图，开始渲染...")

    os.makedirs(args.out_dir, exist_ok=True)
    web_paths = []
    with tempfile.TemporaryDirectory() as wd:
        for i, tikz in enumerate(figs, 1):
            name = f"{args.prefix}-{i}.svg"
            out_svg = os.path.join(args.out_dir, name)
            ok = render_one(tikz, preamble, out_svg, wd, i)
            if ok:
                print(f"  [✓] {name}")
                web_paths.append(f"{args.web_base.rstrip('/')}/{name}")
            else:
                print(f"  [✗] 第 {i} 张渲染失败")

    if args.md and web_paths:
        backfill_md(args.md, web_paths, args.prefix)


if __name__ == "__main__":
    main()
