#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tex2md.py — 把考研数学一 LaTeX 笔记转换成 VitePress 兼容的 Markdown。

设计目标（见 PLAN.md 第 5 节）：
- 去掉文档导言区（preamble）、\\maketitle、\\tableofcontents 等非正文内容。
- \\section / \\subsection / \\subsubsection -> ## / ### / ####。
- 数学环境保留为 KaTeX 兼容的 $...$ 与 $$...$$：
    * \\[ ... \\]            -> $$ ... $$
    * equation / align(*)   -> $$ ... $$（其中的 array/aligned/cases 原样保留，KaTeX 支持）
    * 行内 $...$、行间 $$...$$ 原样保留
- \\textbf{x}              -> **x**
- \\textcolor{c}{x}        -> x（颜色丢弃）
- itemize / enumerate     -> markdown 无序 / 有序列表（支持嵌套）
- tabular / center+tabular -> markdown 表格（尽力而为，含 \\multicolumn 展开）
- tikzpicture             -> 省略（替换为提示注释，图形无法在 KaTeX 中渲染）
- \\ding{172..}            -> 圈号 ①②③…
- 其它排版指令（\\medskip 等）丢弃

核心思路：先把所有数学片段（$...$ / $$...$$）抽出来用占位符保护，
再对纯文本做各种替换，最后把数学还原。这样数学内容（含 \\textcolor、\\dfrac、
array 等）原封不动交给 KaTeX 渲染，不会被文本级替换破坏。

用法：
    # 单文件
    python3 tools/tex2md.py advanced-math/knowledge/1-function-and-limit/function-and-limit.tex \\
        -o site/docs/advanced-math/1-function-and-limit.md

    # 批量：把某目录下所有 *.tex 转换到输出目录（保留相对结构）
    python3 tools/tex2md.py --batch advanced-math/knowledge -O site/docs/advanced-math

    # 一次性转换整个仓库的 knowledge（高数/线代/概率）
    python3 tools/tex2md.py --all --repo . -O site/docs
"""

import argparse
import os
import re
import sys

# ---------------------------------------------------------------------------
# 数学保护：把 $$...$$ 和 $...$ 抽出来用占位符替换
# ---------------------------------------------------------------------------

MATH_TOKEN = "\x00MATH{}\x00"  # 用控制字符做占位，正文里不会出现


def protect_math(text):
    """返回 (替换后的文本, 数学片段列表)。先处理 $$ 再处理 $。"""
    store = []

    def stash(m):
        store.append(m.group(0))
        return MATH_TOKEN.format(len(store) - 1)

    # 行间公式 $$...$$（可跨行）
    text = re.sub(r"\$\$.*?\$\$", stash, text, flags=re.DOTALL)
    # 行内公式 $...$（可跨行，原文有 $ \begin{aligned}...\end{aligned} $ 这种）
    text = re.sub(r"\$.*?\$", stash, text, flags=re.DOTALL)
    return text, store


def restore_math(text, store):
    def put(m):
        return store[int(m.group(1))]

    return re.sub(r"\x00MATH(\d+)\x00", put, text)


# ---------------------------------------------------------------------------
# 预处理：剥离 preamble、把 \[ \] 与 equation/align 等顶层数学环境包成 $$
# ---------------------------------------------------------------------------

def strip_preamble(text):
    """丢弃 \\begin{document} 之前以及第一个 \\section 之前的所有内容；
    并丢弃 \\end{document} 之后的内容。"""
    # 去掉 \end{document} 之后
    end = text.find(r"\end{document}")
    if end != -1:
        text = text[:end]
    # 从第一个分节命令开始（这样自动跳过 maketitle/toc/pagestyle 等）
    m = re.search(r"\\(section|chapter)\b", text)
    if m:
        text = text[m.start():]
    return text


def wrap_display_envs(text):
    r"""把顶层数学环境转成 $$...$$。
    - \[ ... \]                       -> $$ ... $$
    - \begin{equation|align|gather|multline}[*] ... \end{...} -> $$ ... $$
    注意：aligned / array / matrix / cases / split 是 *内层* 环境，
    本来就写在 $...$ / $$...$$ 里，不在这里处理。"""
    text = re.sub(r"\\\[(.*?)\\\]", lambda m: "$$" + m.group(1) + "$$", text, flags=re.DOTALL)

    top_envs = ["equation", "align", "gather", "multline", "eqnarray", "displaymath"]
    for env in top_envs:
        pat = re.compile(r"\\begin\{" + env + r"\*?\}(.*?)\\end\{" + env + r"\*?\}", re.DOTALL)
        text = pat.sub(lambda m: "$$" + m.group(1).strip() + "$$", text)
    return text


# ---------------------------------------------------------------------------
# 块级结构：tikz、tabular、center、minipage
# ---------------------------------------------------------------------------

def remove_tikz(text):
    """tikzpicture 是矢量绘图，KaTeX/Markdown 无法渲染，替换为提示。"""
    return re.sub(
        r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}",
        "\n<!-- 此处原文为 TikZ 图示，网站暂略 -->\n",
        text,
        flags=re.DOTALL,
    )


def _split_tabular_rows(body):
    """按 \\\\ 切行，去掉 \\hline，过滤空行。"""
    body = re.sub(r"\\hline", "", body)
    rows = re.split(r"\\\\", body)
    out = []
    for r in rows:
        r = r.strip()
        if r:
            out.append(r)
    return out


def _expand_multicolumn(cell):
    """\\multicolumn{n}{align}{content} -> [content, '', '', ...]（共 n 个单元）。"""
    m = re.match(r"\s*\\multicolumn\{(\d+)\}\{[^}]*\}\{(.*)\}\s*$", cell, re.DOTALL)
    if m:
        n = int(m.group(1))
        content = m.group(2).strip()
        return [content] + [""] * (n - 1)
    return [cell.strip()]


def tabular_to_md(spec, body):
    """把 tabular 主体转成 markdown 表格。"""
    # 列数：数 spec 里的列类型字母（l/c/r/p{}），忽略 | 和空格
    ncol = len(re.findall(r"[lcrp]", spec))
    rows = _split_tabular_rows(body)
    if not rows:
        return ""
    md_rows = []
    for r in rows:
        cells = r.split("&")
        expanded = []
        for c in cells:
            expanded.extend(_expand_multicolumn(c))
        # 规整到列数
        if ncol:
            if len(expanded) < ncol:
                expanded += [""] * (ncol - len(expanded))
            elif len(expanded) > ncol:
                expanded = expanded[:ncol]
        expanded = [c.strip() or " " for c in expanded]
        md_rows.append("| " + " | ".join(expanded) + " |")
    # 插入表头分隔行
    width = ncol if ncol else (md_rows[0].count("|") - 1)
    sep = "| " + " | ".join(["---"] * width) + " |"
    return "\n" + md_rows[0] + "\n" + sep + "\n" + "\n".join(md_rows[1:]) + "\n"


def convert_tables(text):
    """处理 center+tabular 与裸 tabular。"""
    # center 包裹的 tabular
    def repl_center(m):
        inner = m.group(1)
        tm = re.search(r"\\begin\{tabular\}\{([^}]*)\}(.*?)\\end\{tabular\}", inner, re.DOTALL)
        if tm:
            return tabular_to_md(tm.group(1), tm.group(2))
        return inner  # center 里没有表格，去壳保留内容

    text = re.sub(r"\\begin\{center\}(.*?)\\end\{center\}", repl_center, text, flags=re.DOTALL)

    # 裸 tabular
    text = re.sub(
        r"\\begin\{tabular\}\{([^}]*)\}(.*?)\\end\{tabular\}",
        lambda m: tabular_to_md(m.group(1), m.group(2)),
        text,
        flags=re.DOTALL,
    )
    return text


def strip_minipage(text):
    """去掉 minipage 包裹但保留其文本内容。"""
    text = re.sub(r"\\begin\{minipage\}(\[[^\]]*\])?\{[^}]*\}", "", text)
    text = re.sub(r"\\end\{minipage\}", "", text)
    text = text.replace(r"\hfill", "")
    return text


# ---------------------------------------------------------------------------
# 列表：itemize / enumerate（支持嵌套）
# ---------------------------------------------------------------------------

def convert_lists(text):
    r"""把 itemize/enumerate 转成 markdown 列表。
    用一个栈跟踪嵌套层级与有序列表计数。"""
    lines = text.split("\n")
    out = []
    stack = []  # 每层: {'type': 'ul'|'ol', 'count': int}

    def indent():
        return "  " * (len(stack) - 1)

    for line in lines:
        s = line.strip()
        mb = re.match(r"\\begin\{(itemize|enumerate)\}", s)
        me = re.match(r"\\end\{(itemize|enumerate)\}", s)
        if mb:
            stack.append({"type": "ol" if mb.group(1) == "enumerate" else "ul", "count": 0})
            out.append("")  # 列表前空行，保证 markdown 正确解析
            continue
        if me:
            if stack:
                stack.pop()
            if not stack:
                out.append("")  # 列表后空行
            continue
        if stack and s.startswith(r"\item"):
            content = s[len(r"\item"):].strip()
            lvl = stack[-1]
            if lvl["type"] == "ol":
                lvl["count"] += 1
                marker = f"{lvl['count']}. "
            else:
                marker = "- "
            out.append(indent() + marker + content)
            continue
        out.append(line)
    return "\n".join(out)


# ---------------------------------------------------------------------------
# 行内文本级替换
# ---------------------------------------------------------------------------

DING_BASE = 0x2460  # ① 对应 \ding{172}


def convert_ding(text):
    def repl(m):
        n = int(m.group(1))
        # pifont: 172->① 173->② ... 181->⑩，再往后是 ⑪…
        idx = n - 172
        if 0 <= idx <= 19:
            return chr(DING_BASE + idx)
        return f"({n})"
    return re.sub(r"\\ding\{(\d+)\}", repl, text)


def convert_textbf(text):
    """\\textbf{x} -> <strong>x</strong>（处理最内层，可反复直到无变化）。
    用 HTML <strong> 而非 markdown **，因为中文里 **定义：** 这种紧贴全角标点
    的写法会触发 CommonMark 的 flanking 规则导致不加粗。"""
    pat = re.compile(r"\\textbf\{([^{}]*)\}")
    prev = None
    while prev != text:
        prev = text
        text = pat.sub(
            lambda m: "<strong>" + m.group(1).strip() + "</strong>" if m.group(1).strip() else "",
            text,
        )
    return text


def convert_textcolor(text):
    """\\textcolor{c}{x} -> x（丢颜色，处理最内层）。"""
    pat = re.compile(r"\\textcolor\{[^{}]*\}\{([^{}]*)\}")
    prev = None
    while prev != text:
        prev = text
        text = pat.sub(lambda m: m.group(1), text)
    return text


def convert_headings(text):
    r"""\\section{x} -> ## x 等。先解掉 \\texorpdfstring{a}{b} -> a。"""
    def texor(m):
        return m.group(1)

    # \texorpdfstring{tex}{pdf} -> tex（标题里常用，取第一参数）
    text = re.sub(r"\\texorpdfstring\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{[^{}]*\}", texor, text)

    def heading(level, m):
        title = m.group(1).strip()
        return "\n" + "#" * level + " " + title + "\n"

    text = re.sub(r"\\subsubsection\*?\{(.+?)\}", lambda m: heading(4, m), text)
    text = re.sub(r"\\subsection\*?\{(.+?)\}", lambda m: heading(3, m), text)
    text = re.sub(r"\\section\*?\{(.+?)\}", lambda m: heading(2, m), text)
    return text


def cleanup_commands(text):
    """丢弃纯排版命令，处理转义字符。"""
    # 间距/分页/字体开关等：整条丢弃
    drop = [
        r"\\medskip", r"\\bigskip", r"\\smallskip", r"\\newpage", r"\\clearpage",
        r"\\noindent", r"\\centering", r"\\par\b", r"\\vfill",
        r"\\renewcommand\{[^}]*\}\{[^}]*\}", r"\\setlength\{[^}]*\}\{[^}]*\}",
        r"\\pagestyle\{[^}]*\}", r"\\thispagestyle\{[^}]*\}",
        r"\\label\{[^}]*\}",
    ]
    for d in drop:
        text = re.sub(d, "", text)
    # 文本级的 \quad \qquad -> 空格（数学里的已被保护）
    text = re.sub(r"\\qquad", "    ", text)
    text = re.sub(r"\\quad", "  ", text)
    text = re.sub(r"\\,|\\;|\\:|\\!", " ", text)
    # 转义字符
    repl = {r"\%": "%", r"\&": "&", r"\#": "#", r"\_": "_", r"\$": "$",
            r"\{": "{", r"\}": "}"}
    for k, v in repl.items():
        text = text.replace(k, v)
    return text


def strip_comments(text):
    """去掉 LaTeX 行注释（% 到行尾），但不动 \\%（此时数学已被保护）。"""
    out = []
    for line in text.split("\n"):
        line = re.sub(r"(?<!\\)%.*$", "", line)
        out.append(line)
    return "\n".join(out)


def dedent_lines(text):
    """去掉每行的前导空白。LaTeX 源里的缩进（如 minipage / enumerate 内部）
    在 markdown 中会被当成「缩进代码块」，必须清掉。列表的层级缩进由
    convert_lists 之后再统一生成。数学已被占位符保护，不受影响。"""
    return "\n".join(line.lstrip() for line in text.split("\n"))


def collapse_blanklines(text):
    text = re.sub(r"[ \t]+\n", "\n", text)        # 行尾空白
    text = re.sub(r"\n{3,}", "\n\n", text)        # 多空行压成一个
    return text.strip() + "\n"


# ---------------------------------------------------------------------------
# 主转换流程
# ---------------------------------------------------------------------------

def extract_title(tex):
    """从 \\title{...} 取标题，取不到则返回 None。"""
    m = re.search(r"\\title\{([^}]*)\}", tex)
    if m:
        return m.group(1).strip()
    return None


def convert(tex, title=None):
    raw_title = title or extract_title(tex) or "未命名章节"

    text = strip_preamble(tex)
    text = wrap_display_envs(text)

    # 保护数学
    text, math_store = protect_math(text)

    # 块级
    text = remove_tikz(text)
    text = convert_tables(text)
    text = strip_minipage(text)

    # 注释（数学已保护）
    text = strip_comments(text)

    # 去缩进（避免 minipage/enumerate 内部缩进被当成代码块）
    text = dedent_lines(text)

    # 结构
    text = convert_headings(text)
    text = convert_lists(text)

    # 行内
    text = convert_textbf(text)
    text = convert_textcolor(text)
    text = convert_ding(text)
    text = cleanup_commands(text)

    # 还原数学
    text = restore_math(text, math_store)

    text = collapse_blanklines(text)

    frontmatter = f"---\ntitle: {raw_title}\n---\n\n"
    body = f"# {raw_title}\n\n" + text
    return frontmatter + body


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def convert_file(in_path, out_path, title=None):
    with open(in_path, "r", encoding="utf-8") as f:
        tex = f.read()
    md = convert(tex, title=title)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"[ok] {in_path} -> {out_path}")


def derive_out_name(tex_path):
    """advanced-math/knowledge/1-function-and-limit/function-and-limit.tex
    -> 1-function-and-limit.md（用所在目录名，更有序）。"""
    d = os.path.basename(os.path.dirname(tex_path))
    return d + ".md"


def batch(in_dir, out_dir):
    count = 0
    for root, _dirs, files in os.walk(in_dir):
        for fn in files:
            if fn.endswith(".tex"):
                tex_path = os.path.join(root, fn)
                out_path = os.path.join(out_dir, derive_out_name(tex_path))
                convert_file(tex_path, out_path)
                count += 1
    print(f"[done] 共转换 {count} 个文件 -> {out_dir}")


# 仓库三大科目 knowledge 目录 -> 站点子目录
SUBJECTS = [
    ("advanced-math/knowledge", "advanced-math"),
    ("linear-algebra/knowledge", "linear-algebra"),
    ("probability-theory-and-mathematical-statistics/knowledge", "probability"),
]


def convert_all(repo, out_root):
    for src_rel, dst_rel in SUBJECTS:
        src = os.path.join(repo, src_rel)
        if not os.path.isdir(src):
            print(f"[skip] 不存在: {src}")
            continue
        batch(src, os.path.join(out_root, dst_rel))


def main(argv=None):
    p = argparse.ArgumentParser(description="tex -> VitePress markdown 转换器")
    p.add_argument("input", nargs="?", help="单个 .tex 输入文件")
    p.add_argument("-o", "--output", help="单文件输出 .md 路径")
    p.add_argument("-t", "--title", help="覆盖 markdown 一级标题/frontmatter title")
    p.add_argument("--batch", metavar="DIR", help="批量：转换该目录下所有 .tex")
    p.add_argument("-O", "--out-dir", help="批量/全量输出目录")
    p.add_argument("--all", action="store_true", help="转换整个仓库三大科目 knowledge")
    p.add_argument("--repo", default=".", help="仓库根目录（配合 --all），默认当前目录")
    args = p.parse_args(argv)

    if args.all:
        out_root = args.out_dir or "site/docs"
        convert_all(args.repo, out_root)
        return 0

    if args.batch:
        if not args.out_dir:
            p.error("--batch 需要配合 -O/--out-dir")
        batch(args.batch, args.out_dir)
        return 0

    if args.input:
        if not args.output:
            p.error("单文件转换需要 -o/--output")
        convert_file(args.input, args.output, title=args.title)
        return 0

    p.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
