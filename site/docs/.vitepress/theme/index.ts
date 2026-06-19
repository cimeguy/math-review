import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import Layout from './Layout.vue'
import ContinueReading from './ContinueReading.vue'
import 'katex/dist/katex.min.css'
import './custom.css'

const theme: Theme = {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('ContinueReading', ContinueReading)
  },
}

export default theme
