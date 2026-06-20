<script setup lang="ts">
import { ref, onMounted } from 'vue'

// 存的是 route.path，浏览器里它已经是带 base 和 .html 的完整路径
// （见 vitepress router：route.path = location.pathname），直接当 href 用，
// 不能再 withBase，否则会把 base 拼两次变成 /math-review/math-review/... 404。
const last = ref<{ path: string; title: string } | null>(null)

onMounted(() => {
  try {
    const raw = localStorage.getItem('math-last-page')
    if (raw) last.value = JSON.parse(raw)
  } catch {
    last.value = null
  }
})
</script>

<template>
  <a v-if="last" class="continue-reading" :href="last.path">
    <span class="cr-icon">📖</span>
    <span class="cr-text">继续上次阅读：<strong>{{ last.title }}</strong></span>
    <span class="cr-arrow">→</span>
  </a>
</template>

<style scoped>
.continue-reading {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin: 8px 0 24px;
  padding: 10px 18px;
  border-radius: 10px;
  border: 1px solid var(--vp-c-brand-1);
  background: color-mix(in srgb, var(--vp-c-brand-1) 8%, var(--vp-c-bg));
  color: var(--vp-c-brand-1);
  font-weight: 500;
  text-decoration: none;
  transition: background 0.2s, transform 0.1s;
}
.continue-reading:hover {
  background: color-mix(in srgb, var(--vp-c-brand-1) 16%, var(--vp-c-bg));
  transform: translateY(-1px);
}
.cr-arrow {
  transition: transform 0.2s;
}
.continue-reading:hover .cr-arrow {
  transform: translateX(3px);
}
</style>
