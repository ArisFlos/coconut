/// <reference types="vite/client" />

declare module 'markdown-it-texmath' {
  import type MarkdownIt from 'markdown-it'
  const plugin: (md: MarkdownIt) => void
  export default plugin
}
