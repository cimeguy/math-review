import { defineConfig } from 'vitepress'
import { katex } from '@mdit/plugin-katex'
import container from 'markdown-it-container'
import type MarkdownIt from 'markdown-it'

// ---------------------------------------------------------------------------
// 三版本注解容器：::: cs ... :::  与  ::: freshman ... :::
// 渲染成带 class 的 div（ann + ann-cs / ann-freshman），并加一个小标题徽章。
// 显隐由 theme/custom.css 按 html[data-version] 控制，原文正文恒显示。
// ---------------------------------------------------------------------------
function annotationContainer(md: MarkdownIt, name: 'cs' | 'freshman', title: string) {
  md.use(container, name, {
    render(tokens: any[], idx: number) {
      if (tokens[idx].nesting === 1) {
        return `<div class="ann ann-${name}">\n<div class="ann-title">${title}</div>\n<div class="ann-body">\n`
      }
      return `</div>\n</div>\n`
    },
  })
}

export default defineConfig({
  title: '数学三门课复习',
  description: '数学三门课复习（高数 / 线代 / 概率统计）三版本知识网站 · 公式 KaTeX 渲染 · 本地搜索',
  lang: 'zh-CN',

  // GitHub Pages 部署用：上线前把 base 改成 "/<仓库名>/"（带前后斜杠）。
  // 例如仓库名为 Math，则 base: '/Math/'。本地开发可保持 '/'。
  base: '/math-review/',

  // 防止三版本切换时页面闪一下未注解状态：首屏渲染前就根据 localStorage
  // 把 data-version 写到 <html> 上（默认 original）。
  head: [
    [
      'script',
      {},
      `;(function(){try{var v=localStorage.getItem('math-version')||'original';document.documentElement.setAttribute('data-version',v);}catch(e){document.documentElement.setAttribute('data-version','original');}})();`,
    ],
  ],

  // 找不到链接时不让构建失败（示范阶段只有第 1 章上站）
  ignoreDeadLinks: true,

  markdown: {
    config: (md) => {
      // KaTeX 数学渲染：$...$ 行内、$$...$$ 行间。
      // 关键：output:'html' 只输出 KaTeX 的 HTML，不输出 MathML annotation。
      // 因为 MathML 的 <annotation> 里塞的是原始 TeX（含 < > {{ 等字符），
      // 而 VitePress 会把 markdown 当 Vue 模板编译，这些字符会让公式被吞成空注释。
      md.use(katex, {
        output: 'html',
        throwOnError: false, // 原文个别笔误（如 \time）不阻断构建，只标红
        strict: false,
      })
      // 三版本注解块
      annotationContainer(md, 'cs', '💻 计算机专业视角')
      annotationContainer(md, 'freshman', '🌱 大一新生提示')
    },
  },

  themeConfig: {
    // 内置本地搜索（MiniSearch），对中文友好
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索知识点', buttonAriaLabel: '搜索知识点' },
          modal: {
            noResultsText: '没有找到相关内容',
            resetButtonTitle: '清除查询条件',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' },
          },
        },
      },
    },

    nav: [
      { text: '首页', link: '/' },
      {
        text: '高等数学',
        items: [
          { text: '第1章 函数与极限', link: '/advanced-math/1-function-and-limit' },
          { text: '第2章 导数与微分', link: '/advanced-math/2-derivatives-and-differential' },
          { text: '第3章 导数的应用', link: '/advanced-math/3-applications-of-derivatives' },
        ],
      },
      { text: '返回主页', link: 'https://cimeguy.github.io' },
    ],

    socialLinks: [
      { icon: 'github', link: 'https://github.com/cimeguy/math-review' },
    ],

    sidebar: {
      '/advanced-math/': [
        {
          text: '高等数学',
          collapsed: false,
          items: [
            { text: '第1章 函数与极限', link: '/advanced-math/1-function-and-limit' },
            { text: '第2章 导数与微分', link: '/advanced-math/2-derivatives-and-differential' },
            { text: '第3章 导数的应用', link: '/advanced-math/3-applications-of-derivatives' },
          ],
        },
      ],
    },

    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    darkModeSwitchLabel: '主题',
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '菜单',
  },
})
