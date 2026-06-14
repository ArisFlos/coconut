<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  mouthShape: string
  isSpeaking: boolean
}>()

const mouthClass = computed(() => {
  if (!props.isSpeaking) return 'mouth-rest'
  return `mouth-${props.mouthShape || 'rest'}`
})
</script>

<template>
  <div class="digital-avatar">
    <div class="avatar-face">
      <div class="eyes">
        <div class="eye left">
          <div class="pupil" />
        </div>
        <div class="eye right">
          <div class="pupil" />
        </div>
      </div>
      <div :class="['mouth', mouthClass]">
        <div class="mouth-inner" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.digital-avatar {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
}

.avatar-face {
  width: 160px;
  height: 180px;
  background: linear-gradient(135deg, #ffd1a4, #f4a460);
  border-radius: 50% 50% 45% 45%;
  position: relative;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.eyes {
  display: flex;
  justify-content: center;
  gap: 30px;
  padding-top: 50px;
}

.eye {
  width: 24px;
  height: 28px;
  background: #fff;
  border-radius: 50%;
  position: relative;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.1);
}

.pupil {
  width: 10px;
  height: 10px;
  background: #2c3e50;
  border-radius: 50%;
  position: absolute;
  top: 9px;
  left: 7px;
  animation: eyeMove 4s ease-in-out infinite;
}

@keyframes eyeMove {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(3px); }
  75% { transform: translateX(-3px); }
}

.mouth {
  position: absolute;
  bottom: 38px;
  left: 50%;
  transform: translateX(-50%);
  transition: all 0.15s ease;
}

.mouth-rest {
  width: 40px;
  height: 6px;
  background: #c0392b;
  border-radius: 3px;
}

.mouth-closed {
  width: 40px;
  height: 6px;
  background: #c0392b;
  border-radius: 3px;
}

.mouth-open {
  width: 30px;
  height: 22px;
  background: #2c1810;
  border-radius: 50%;
}

.mouth-wide {
  width: 50px;
  height: 8px;
  background: #c0392b;
  border-radius: 4px;
}

.mouth-round {
  width: 28px;
  height: 18px;
  background: #2c1810;
  border-radius: 50%;
}
</style>
