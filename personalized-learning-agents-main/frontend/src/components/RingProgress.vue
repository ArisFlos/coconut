<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  percentage: number
  label?: string
  color?: string
  size?: number
}>()

const total = computed(() => props.size || 160)
const radius = computed(() => total.value / 2)
const strokeWidth = computed(() => Math.max(10, total.value / 12))
const circumference = computed(() => 2 * Math.PI * (radius.value - strokeWidth.value / 2))
const offset = computed(() => circumference.value * (1 - Math.min(1, Math.max(0, props.percentage / 100))))
const center = computed(() => radius.value)

const ringColor = computed(() => props.color || '#49BBC8')
const bgColor = computed(() => '#EFE6DC')
</script>

<template>
  <div class="ring-progress" :style="{ width: total + 'px', height: total + 'px' }">
    <svg :width="total" :height="total" viewBox="0 0 {{ center * 2 }} {{ center * 2 }}">
      <defs>
        <filter id="ring-shadow" x="-10%" y="-10%" width="120%" height="120%">
          <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="rgba(90,45,12,0.08)" />
        </filter>
      </defs>
      <circle
        :cx="center"
        :cy="center"
        :r="radius - strokeWidth / 2"
        fill="none"
        :stroke="bgColor"
        :stroke-width="strokeWidth"
        stroke-linecap="round"
        filter="url(#ring-shadow)"
      />
      <circle
        :cx="center"
        :cy="center"
        :r="radius - strokeWidth / 2"
        fill="none"
        :stroke="ringColor"
        :stroke-width="strokeWidth"
        :stroke-dasharray="circumference"
        :stroke-dashoffset="offset"
        stroke-linecap="round"
        transform="rotate(-90 {{ center }} {{ center }})"
        class="ring-fill"
      />
      <text
        :x="center"
        :y="center - 6"
        text-anchor="middle"
        dominant-baseline="middle"
        class="ring-value"
      >{{ Math.round(percentage) }}%</text>
      <text
        v-if="label"
        :x="center"
        :y="center + 20"
        text-anchor="middle"
        dominant-baseline="middle"
        class="ring-label"
      >{{ label }}</text>
    </svg>
  </div>
</template>

<style scoped>
.ring-progress {
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.ring-fill {
  transition: stroke-dashoffset 1.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.ring-value {
  font-family: var(--font-display);
  font-size: 28px;
  font-weight: 800;
  fill: var(--text-primary);
  letter-spacing: -1px;
}

.ring-label {
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 500;
  fill: var(--text-secondary);
}
</style>
