<script setup lang="ts">
import { watch, onMounted, onUnmounted } from 'vue'
import DefaultTheme from 'vitepress/theme'
import { useRoute, useData } from 'vitepress'
import VersionSwitcher from './VersionSwitcher.vue'

const { Layout } = DefaultTheme

// 记录最后阅读的内容页（首页 / 404 不记），供首页「继续阅读」按钮读取
const route = useRoute()
const { page } = useData()

// 生产环境 route.path 带 base，首页是 '/math-review/'（以 / 结尾），
// 内容页一定以具体的 .html 结尾。故用「以 / 结尾」判定首页/目录页并排除。
const isContentPage = (path: string) =>
  !!path && !path.endsWith('/') && !path.endsWith('/index.html')

const scrollKey = (path: string) => `math-scroll:${path}`

watch(
  () => route.path,
  (path) => {
    if (typeof localStorage === 'undefined') return
    if (!isContentPage(path)) return
    const title = page.value?.title || path
    localStorage.setItem('math-last-page', JSON.stringify({ path, title }))
    // 切到新页后恢复该页上次的滚动位置（无 #锚点 时才恢复，避免和锚点定位打架）
    if (location.hash) return
    const saved = localStorage.getItem(scrollKey(path))
    if (saved == null) return
    const y = Number(saved)
    // 等内容/公式渲染稳定后再滚，盖过 VitePress 默认的滚动到顶
    requestAnimationFrame(() =>
      setTimeout(() => window.scrollTo({ top: y, behavior: 'auto' }), 80)
    )
  },
  { immediate: true }
)

// 滚动时节流保存当前页进度
let ticking = false
function onScroll() {
  if (ticking) return
  ticking = true
  requestAnimationFrame(() => {
    ticking = false
    const path = route.path
    if (typeof localStorage !== 'undefined' && isContentPage(path)) {
      localStorage.setItem(scrollKey(path), String(window.scrollY))
    }
  })
}

onMounted(() => window.addEventListener('scroll', onScroll, { passive: true }))
onUnmounted(() => window.removeEventListener('scroll', onScroll))
</script>

<template>
  <Layout>
    <!-- 把版本切换器注入到导航栏内容之后 -->
    <template #nav-bar-content-after>
      <VersionSwitcher />
    </template>
  </Layout>
</template>
