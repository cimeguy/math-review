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
          { text: '第4章 不定积分与定积分', link: '/advanced-math/4-indefinite-integral-and-definite-integral' },
          { text: '第5章 向量代数与空间解析几何', link: '/advanced-math/5-vector-algebra-and-space-analytic-geometry' },
          { text: '第6章 多元函数微分学', link: '/advanced-math/6-differential-calculus-of-multivariate-functions' },
          { text: '第7章 多元函数积分学', link: '/advanced-math/7-integral-calculus-of-multivariate-functions' },
          { text: '第8章 无穷级数', link: '/advanced-math/8-infinite-series' },
          { text: '第9章 微分方程', link: '/advanced-math/9-differential-equation' },
        ],
      },
      {
        text: '线性代数',
        items: [
          { text: '第1章 行列式', link: '/linear-algebra/1-determinant' },
          { text: '第2章 矩阵', link: '/linear-algebra/2-matrix' },
          { text: '第3章 向量', link: '/linear-algebra/3-vector' },
          { text: '第4章 线性方程组', link: '/linear-algebra/4-linear-equations-system' },
          { text: '第5章 相似矩阵', link: '/linear-algebra/5-similar' },
          { text: '第6章 二次型', link: '/linear-algebra/6-quadratic-form' },
        ],
      },
      {
        text: '概率统计',
        items: [
          { text: '第1章 随机事件与概率', link: '/probability/1-random-events-and-probability' },
          { text: '第2章 随机变量及其分布', link: '/probability/2-random-variables-and-distribution' },
          { text: '第3章 数字特征', link: '/probability/3-digital-features' },
          { text: '第4章 大数定律与中心极限定理', link: '/probability/4-law-of-large-numbers-and-central-limit-theorem' },
          { text: '第5章 数理统计', link: '/probability/5-mathematical-statistics' },
        ],
      },
      {
        text: '习题精讲',
        items: [
          {
            text: '高等数学',
            items: [
              { text: '极限', link: '/advanced-math-exercises/1-limit' },
              { text: '函数', link: '/advanced-math-exercises/2-function' },
              { text: '一元函数微分学', link: '/advanced-math-exercises/3-differentiation-of-functions-of-single-variable' },
              { text: '一元函数积分学', link: '/advanced-math-exercises/4-integal-of-functions-of-single-variable' },
              { text: '向量代数与空间解析几何', link: '/advanced-math-exercises/5-vector-algebra-and-space-analytic-geometry' },
              { text: '多元函数微分学', link: '/advanced-math-exercises/6-differential-calculus-of-multivariate-functions' },
              { text: '多元函数积分学', link: '/advanced-math-exercises/7-integral-calculus-of-multivariate-functions' },
              { text: '无穷级数', link: '/advanced-math-exercises/8-infinite-series' },
              { text: '微分方程', link: '/advanced-math-exercises/9-differential-equation' },
            ],
          },
          {
            text: '线性代数',
            items: [
              { text: '行列式', link: '/linear-algebra-exercises/1-determinant' },
              { text: '矩阵', link: '/linear-algebra-exercises/2-matrix' },
              { text: '向量', link: '/linear-algebra-exercises/3-vector' },
              { text: '线性方程组', link: '/linear-algebra-exercises/4-linear-equations-system' },
              { text: '相似矩阵', link: '/linear-algebra-exercises/5-similar' },
              { text: '二次型', link: '/linear-algebra-exercises/6-quadratic-form' },
            ],
          },
          {
            text: '概率统计',
            items: [
              { text: '随机事件与概率', link: '/probability-exercises/1-random-events-and-probability' },
              { text: '随机变量及其分布', link: '/probability-exercises/2-random-variables-and-distribution' },
              { text: '数字特征', link: '/probability-exercises/3-digital-features' },
              { text: '大数定律与中心极限定理', link: '/probability-exercises/4-law-of-large-numbers-and-central-limit-theorem' },
              { text: '数理统计', link: '/probability-exercises/5-mathematical-statistics' },
            ],
          },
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
            { text: '第4章 不定积分与定积分', link: '/advanced-math/4-indefinite-integral-and-definite-integral' },
            { text: '第5章 向量代数与空间解析几何', link: '/advanced-math/5-vector-algebra-and-space-analytic-geometry' },
            { text: '第6章 多元函数微分学', link: '/advanced-math/6-differential-calculus-of-multivariate-functions' },
            { text: '第7章 多元函数积分学', link: '/advanced-math/7-integral-calculus-of-multivariate-functions' },
            { text: '第8章 无穷级数', link: '/advanced-math/8-infinite-series' },
            { text: '第9章 微分方程', link: '/advanced-math/9-differential-equation' },
          ],
        },
      ],
      '/linear-algebra/': [
        {
          text: '线性代数',
          collapsed: false,
          items: [
            { text: '第1章 行列式', link: '/linear-algebra/1-determinant' },
            { text: '第2章 矩阵', link: '/linear-algebra/2-matrix' },
            { text: '第3章 向量', link: '/linear-algebra/3-vector' },
            { text: '第4章 线性方程组', link: '/linear-algebra/4-linear-equations-system' },
            { text: '第5章 相似矩阵', link: '/linear-algebra/5-similar' },
            { text: '第6章 二次型', link: '/linear-algebra/6-quadratic-form' },
          ],
        },
      ],
      '/probability/': [
        {
          text: '概率统计',
          collapsed: false,
          items: [
            { text: '第1章 随机事件与概率', link: '/probability/1-random-events-and-probability' },
            { text: '第2章 随机变量及其分布', link: '/probability/2-random-variables-and-distribution' },
            { text: '第3章 数字特征', link: '/probability/3-digital-features' },
            { text: '第4章 大数定律与中心极限定理', link: '/probability/4-law-of-large-numbers-and-central-limit-theorem' },
            { text: '第5章 数理统计', link: '/probability/5-mathematical-statistics' },
          ],
        },
      ],
      '/advanced-math-exercises/': [
        {
          text: '高等数学 · 习题',
          collapsed: false,
          items: [
            { text: '极限', link: '/advanced-math-exercises/1-limit' },
            { text: '函数', link: '/advanced-math-exercises/2-function' },
            { text: '一元函数微分学', link: '/advanced-math-exercises/3-differentiation-of-functions-of-single-variable' },
            { text: '一元函数积分学', link: '/advanced-math-exercises/4-integal-of-functions-of-single-variable' },
            { text: '向量代数与空间解析几何', link: '/advanced-math-exercises/5-vector-algebra-and-space-analytic-geometry' },
            { text: '多元函数微分学', link: '/advanced-math-exercises/6-differential-calculus-of-multivariate-functions' },
            { text: '多元函数积分学', link: '/advanced-math-exercises/7-integral-calculus-of-multivariate-functions' },
            { text: '无穷级数', link: '/advanced-math-exercises/8-infinite-series' },
            { text: '微分方程', link: '/advanced-math-exercises/9-differential-equation' },
          ],
        },
      ],
      '/linear-algebra-exercises/': [
        {
          text: '线性代数 · 习题',
          collapsed: false,
          items: [
            { text: '行列式', link: '/linear-algebra-exercises/1-determinant' },
            { text: '矩阵', link: '/linear-algebra-exercises/2-matrix' },
            { text: '向量', link: '/linear-algebra-exercises/3-vector' },
            { text: '线性方程组', link: '/linear-algebra-exercises/4-linear-equations-system' },
            { text: '相似矩阵', link: '/linear-algebra-exercises/5-similar' },
            { text: '二次型', link: '/linear-algebra-exercises/6-quadratic-form' },
          ],
        },
      ],
      '/probability-exercises/': [
        {
          text: '概率统计 · 习题',
          collapsed: false,
          items: [
            { text: '随机事件与概率', link: '/probability-exercises/1-random-events-and-probability' },
            { text: '随机变量及其分布', link: '/probability-exercises/2-random-variables-and-distribution' },
            { text: '数字特征', link: '/probability-exercises/3-digital-features' },
            { text: '大数定律与中心极限定理', link: '/probability-exercises/4-law-of-large-numbers-and-central-limit-theorem' },
            { text: '数理统计', link: '/probability-exercises/5-mathematical-statistics' },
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
