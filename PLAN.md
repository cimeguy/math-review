# 考研数学一：可检索 Skill + 三版本知识网站 — 计划与架构设计

## 1. 项目目标

把本仓库的考研数学一 LaTeX 笔记（高数 / 线代 / 概率统计，约 31 个 `.tex` 文件，每章 1000+ 行）转化为两类产物：

1. **可检索 skill** — 让 Claude 在被问到考研数学一某知识点时，能自动触发并定位到对应章节内容。
2. **三版本知识网站** — 用 VitePress 展示知识点，公式用 KaTeX 渲染，提供本地搜索，并支持三个版本切换：
   - **原版**：现有严谨考研内容，原文照旧。
   - **计算机专业版**：在原文基础上叠加「该知识点在算法 / 机器学习 / 数值计算中的应用」注解。
   - **大一新生版**：在原文基础上叠加「前置知识 / 通俗解释 / 易错点」注解。

核心约束：**三版本分层注解、共享原文**。原文只维护一份，不为每个版本重写正文；CS / 新生版只是在原文之上叠加可切换的注解块。

## 2. 总体架构

```
Math/
├── advanced-math/ linear-algebra/ probability.../   # 原始 LaTeX 笔记（保持不变，作为 single source of truth）
├── model/                                            # 原有 LaTeX 模板
├── tools/
│   └── tex2md.*                                      # tex → markdown 转换脚本（可批量）
├── site/                                             # VitePress 网站
│   ├── package.json
│   ├── docs/
│   │   ├── .vitepress/config.* (KaTeX、本地搜索、侧边栏、版本切换器)
│   │   ├── .vitepress/theme/   (版本切换状态 + 注解块显隐 CSS)
│   │   ├── index.md            (首页)
│   │   └── advanced-math/ ...  (转换生成的 md，含 ::: cs / ::: freshman 注解块)
│   └── .github/workflows/      (GitHub Pages 部署，可选)
└── PLAN.md                                           # 本文件
```

skill 独立安装在 `~/.claude/skills/kaoyan-math-one/`，通过结构化索引指向仓库内源文件。

## 3. Skill 设计

- 位置：`~/.claude/skills/kaoyan-math-one/`
- `SKILL.md`：声明触发条件（用户提到考研数学一 / 高数 / 线代 / 概率统计中的具体知识点、定义、定理、题型），用途，以及「先查 index → 再读对应源文件」的检索流程。
- 结构化索引：按 `科目 → 章 → 节 → 知识点` 组织，每条指向仓库内 `.tex`（或网站生成的 `.md`）的相对路径。索引须覆盖三大科目全部章节，便于精确定位。
- 检索流程：命中知识点 → 给出源文件路径与定位 → 按需读取讲解。

## 4. 网站设计（VitePress + KaTeX）

- **公式**：`markdown-it-katex`（或 VitePress 官方 math 支持），`$...$` 行内、`$$...$$` 行间。
- **搜索**：VitePress 内置本地搜索（MiniSearch），中文分词友好。
- **三版本切换机制**（关键）：
  - 导航栏放一个版本切换器（原版 / CS / 新生），把当前版本写入全局状态（localStorage + 根元素 `data-version` 属性）。
  - 自定义 markdown-it 容器 `::: cs ... :::` 与 `::: freshman ... :::` 渲染成带 `class="ann ann-cs"` / `ann-freshman` 的块。
  - 原文（非容器内的正文）任何版本都显示；注解块通过 CSS 按 `:root[data-version=...]` 控制显隐。原版隐藏全部注解；CS 版只显示 cs；新生版只显示 freshman。
  - 纯客户端切换，无需为每个版本生成独立页面。
- **导航 / 侧边栏**：按三大科目 + 章节自动生成中文目录。
- **部署**：GitHub Pages（`base` 配置 + Actions workflow）。

## 5. tex → markdown 转换策略

可复用脚本批量转换 `knowledge` 下 tex：
- `\section/\subsection/\subsubsection` → `##/###/####` 标题。
- 数学环境（`$...$`、`\[...\]`、`equation`、`align`）→ KaTeX 兼容 `$...$` / `$$...$$`。
- `\textcolor{c}{\textbf{...}}` → markdown 强调（颜色可用 span 或忽略）。
- `itemize/enumerate` → markdown 列表；`array/tabular` → markdown 表格（尽力映射）。
- 去掉文档导言区（preamble）、`\maketitle`、目录等。
- 本阶段先在第 1 章「函数与极限」验证可用，后续批量推广。

## 6. 本阶段交付物

1. 本设计文档（PLAN.md）。
2. 可检索 skill 骨架（覆盖全章节索引）。
3. 可运行 VitePress 骨架（`npm run dev` 可预览，含三版本切换）。
4. tex→md 转换脚本（第 1 章验证通过）。
5. 示范章节：函数与极限，含 CS / 新生两版注解，可现场切换演示。

## 7. 后续（非本阶段）

- 批量转换全部 31 章。
- 为各章补全 CS / 新生注解（按章分批，需人工校对）。
- 习题（exercise）部分上站，可做交互式答案折叠。
- 上线 GitHub Pages。
