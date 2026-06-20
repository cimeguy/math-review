# 数学三门课复习（Math Review）

考研数学一复习笔记 —— 高等数学、线性代数、概率统计，由 LaTeX 源笔记转化为**三版本可切换的知识网站**，公式用 KaTeX 渲染，支持本地全文搜索。

🌐 **在线访问**：<https://cimeguy.github.io/math-review/>

参考教材：

1. 张宇考研数学基础三十讲
2. 李永乐数学基础过关 660 题

## 三版本切换

同一份严谨原文，叠加可显隐的注解块，右上角一键切换：

- **原版**：只显示严谨复习原文。
- **CS 专业版**：叠加「算法 / 机器学习 / 数值计算」视角注解。
- **大一新生版**：叠加「前置知识 / 通俗解释 / 易错点」注解。

原文只维护一份，CS 与新生版只是在原文之上叠加注解，互不干扰。当前选择记忆在浏览器本地。

此外还支持：本地全文搜索（MiniSearch）、深浅色主题、首页「继续上次阅读」、按章节记忆滚动位置。

## 章节

### 高等数学
1. 函数与极限
2. 导数与微分
3. 导数的应用
4. 不定积分与定积分
5. 向量代数与空间解析几何
6. 多元函数微分学
7. 多元函数积分学
8. 无穷级数
9. 微分方程

### 线性代数
1. 行列式
2. 矩阵
3. 向量
4. 线性方程组
5. 相似矩阵
6. 二次型

### 概率统计
1. 随机事件与概率
2. 随机变量及其分布
3. 数字特征
4. 大数定律与中心极限定理
5. 数理统计

## 技术栈

- [VitePress](https://vitepress.dev/) 1.6 —— 静态站点生成
- [@mdit/plugin-katex](https://github.com/mdit-plugins/mdit-plugins) —— KaTeX 公式渲染（`output: 'html'`）
- markdown-it-container —— `::: cs` / `::: freshman` 注解块
- 三版本切换：`html[data-version]` + CSS 显隐 + localStorage + 自定义 `VersionSwitcher` 组件

## 目录结构

```
.
├── advanced-math/                                  # 高数源 LaTeX 笔记（knowledge / exercise）
├── linear-algebra/                                 # 线代源 LaTeX 笔记
├── probability-theory-and-mathematical-statistics/ # 概率统计源 LaTeX 笔记
├── site/                                           # VitePress 站点
│   └── docs/
│       ├── index.md                                # 首页
│       ├── advanced-math/   *.md                   # 高数各章 Markdown
│       ├── linear-algebra/  *.md                   # 线代各章
│       ├── probability/     *.md                   # 概率统计各章
│       └── .vitepress/
│           ├── config.mts                          # 导航 / 侧边栏 / KaTeX / 搜索
│           └── theme/                               # 自定义主题、版本切换、继续阅读
├── tools/
│   ├── tex2md.py                                   # LaTeX → Markdown 转换
│   ├── tikz2svg.py                                 # TikZ → SVG 配图（需本地 LaTeX）
│   └── katexcheck.js                               # 校验 Markdown 内 KaTeX 公式能否渲染
└── PLAN.md                                          # 项目计划与架构设计
```

## 本地开发

```bash
cd site
npm install
npm run dev      # 本地预览
npm run build    # 生产构建，产物在 docs/.vitepress/dist
```

校验某章公式是否都能被 KaTeX 渲染：

```bash
node tools/katexcheck.js site/docs/advanced-math/1-function-and-limit.md
```

## 部署

推送到 `master` / `main` 即由 GitHub Actions（`.github/workflows/deploy.yml`）自动构建并发布到 GitHub Pages。

> 注意：`site/docs/.vitepress/config.mts` 中的 `base` 需与仓库名一致（当前为 `/math-review/`）。
