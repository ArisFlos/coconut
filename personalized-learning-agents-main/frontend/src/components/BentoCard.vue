<script setup lang="ts">
defineProps<{
  title?: string
  accentColor?: string
  fullHeight?: boolean
  noPadding?: boolean
}>()
</script>

<template>
  <div
    class="bento-card"
    :class="{ 'full-height': fullHeight, 'no-padding': noPadding }"
    :style="accentColor ? { '--card-accent': accentColor } : {}"
  >
    <div v-if="title" class="card-header">
      <span class="header-dot" :style="accentColor ? { background: accentColor } : {}"></span>
      <span class="header-title">{{ title }}</span>
    </div>
    <div class="card-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.bento-card {
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-card);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: transform 0.25s cubic-bezier(0.25, 0.1, 0.25, 1),
              box-shadow 0.25s cubic-bezier(0.25, 0.1, 0.25, 1);
  border: 1px solid var(--border-light);
}

.bento-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-card-hover);
}

.bento-card.full-height {
  height: 100%;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 18px 24px 0;
}

.header-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--card-accent, var(--accent-coral));
  flex-shrink: 0;
}

.header-title {
  font-family: var(--font-display);
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: -0.2px;
}

.card-body {
  padding: 20px 24px 24px;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.bento-card.no-padding .card-body {
  padding: 0;
}
</style>
