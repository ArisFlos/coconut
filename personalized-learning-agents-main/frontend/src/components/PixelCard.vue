<script setup lang="ts">
defineProps<{
  title?: string
  accentColor?: string
  fullHeight?: boolean
}>()
</script>

<template>
  <div class="pixel-card" :class="{ 'full-height': fullHeight }" :style="accentColor ? { '--accent': accentColor } : {}">
    <div v-if="title" class="card-header">
      <span class="card-dots">
        <span class="dot"></span>
        <span class="dot"></span>
        <span class="dot"></span>
      </span>
      <span class="card-title">{{ title }}</span>
      <span class="card-line"></span>
    </div>
    <div class="card-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.pixel-card {
  background: var(--pixel-card-bg, #fff);
  border: 3px solid var(--pixel-border, #3A322E);
  box-shadow:
    4px 4px 0 0 var(--pixel-shadow, rgba(45,45,45,0.18)),
    inset 0 0 0 1px rgba(255,255,255,0.3);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
  image-rendering: pixelated;
}

.pixel-card:hover {
  transform: translate(-1px, -2px);
  box-shadow:
    6px 6px 0 0 var(--pixel-shadow, rgba(45,45,45,0.18)),
    inset 0 0 0 1px rgba(255,255,255,0.3);
}

.pixel-card.full-height {
  height: 100%;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 16px;
  background: var(--accent, var(--pixel-cream));
  border-bottom: 3px solid var(--pixel-border);
}

.card-dots {
  display: flex;
  gap: 4px;
}

.dot {
  width: 8px;
  height: 8px;
  border: 2px solid var(--pixel-border);
  background: var(--pixel-dark);
}

.dot:nth-child(1) { background: var(--pixel-coral); }
.dot:nth-child(2) { background: var(--pixel-yellow); }
.dot:nth-child(3) { background: var(--pixel-orange-light); }

.card-title {
  font-family: var(--pixel-font);
  font-size: 11px;
  color: var(--pixel-dark);
  letter-spacing: 0.5px;
  flex: 1;
}

.card-line {
  width: 24px;
  height: 2px;
  background: var(--pixel-border);
}

.card-body {
  padding: 16px;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
</style>
