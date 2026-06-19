<script setup lang="ts">
import { ref, onMounted } from 'vue'

type Version = 'original' | 'cs' | 'freshman'

const KEY = 'math-version'
const options: { value: Version; label: string }[] = [
  { value: 'original', label: '原版' },
  { value: 'cs', label: 'CS 专业版' },
  { value: 'freshman', label: '大一新生版' },
]

const current = ref<Version>('original')

function apply(v: Version) {
  current.value = v
  if (typeof document !== 'undefined') {
    document.documentElement.setAttribute('data-version', v)
  }
  try {
    localStorage.setItem(KEY, v)
  } catch (e) {
    /* localStorage 不可用时忽略 */
  }
}

onMounted(() => {
  let saved: Version = 'original'
  try {
    const s = localStorage.getItem(KEY) as Version | null
    if (s === 'original' || s === 'cs' || s === 'freshman') saved = s
  } catch (e) {
    /* ignore */
  }
  apply(saved)
})
</script>

<template>
  <div class="version-switcher" role="group" aria-label="版本切换">
    <button
      v-for="opt in options"
      :key="opt.value"
      class="vs-btn"
      :class="{ active: current === opt.value }"
      type="button"
      @click="apply(opt.value)"
    >
      {{ opt.label }}
    </button>
  </div>
</template>

<style scoped>
.version-switcher {
  display: inline-flex;
  align-items: center;
  gap: 2px;
  padding: 2px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
  margin-left: 8px;
}
.vs-btn {
  font-size: 12px;
  line-height: 1;
  padding: 6px 8px;
  border: 0;
  border-radius: 6px;
  background: transparent;
  color: var(--vp-c-text-2);
  cursor: pointer;
  white-space: nowrap;
  transition: background-color 0.2s, color 0.2s;
}
.vs-btn:hover {
  color: var(--vp-c-text-1);
}
.vs-btn.active {
  background: var(--vp-c-brand-1);
  color: #fff;
}

/* 窄屏时按钮文字收缩一点，避免顶到导航栏其它元素 */
@media (max-width: 768px) {
  .version-switcher {
    margin-left: 4px;
  }
  .vs-btn {
    padding: 5px 6px;
  }
}
</style>
