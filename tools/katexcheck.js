#!/usr/bin/env node
// 校验一个 .md 文件里所有 KaTeX 公式能否渲染。用法: node tools/katexcheck.js <file.md>
const katex = require('/Users/gaoli44/Desktop/Math/site/node_modules/katex')
const fs = require('fs')

const file = process.argv[2]
if (!file) { console.error('用法: node tools/katexcheck.js <file.md>'); process.exit(2) }
const md = fs.readFileSync(file, 'utf8')

let total = 0, fails = 0
// 先抽行间 $$...$$
for (const m of md.matchAll(/\$\$([\s\S]+?)\$\$/g)) {
  total++
  try { katex.renderToString(m[1], { displayMode: true, throwOnError: true }) }
  catch (e) { fails++; console.log('BLOCK 失败:', JSON.stringify(m[1].slice(0, 70)), '=>', e.message.split('\n')[0]) }
}
// 去掉行间公式后抽行内 $...$
const rest = md.replace(/\$\$[\s\S]+?\$\$/g, '')
for (const m of rest.matchAll(/\$([^$\n]+?)\$/g)) {
  total++
  try { katex.renderToString(m[1], { throwOnError: true }) }
  catch (e) { fails++; console.log('INLINE 失败:', JSON.stringify(m[1].slice(0, 70)), '=>', e.message.split('\n')[0]) }
}
console.log(`\nKaTeX 校验: 共 ${total} 个公式, ${fails} 个失败`)
process.exit(fails ? 1 : 0)
