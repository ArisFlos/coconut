<script setup lang="ts">
import { ref } from 'vue'
import { chatStream } from '../api/chat'
import { useUserStore } from '../stores/user'
import { useDigitalTutor } from '../composables/useDigitalTutor'
import type { Segment } from '../composables/useDigitalTutor'
import DigitalAvatar from '../components/tutor/DigitalAvatar.vue'
import SausageIcon from '../components/SausageIcon.vue'

const userStore = useUserStore()

const {
  isPlaying,
  currentMouthShape,
  displayText,
  progress,
  currentSegment,
  loadSegments,
  play,
  stop,
} = useDigitalTutor()

const topic = ref('')
const isGenerating = ref(false)
const error = ref('')
const topicTitle = ref('')
const segmentsLoaded = ref(false)

function startGenerate() {
  const text = topic.value.trim()
  if (!text || isGenerating.value) return

  error.value = ''
  isGenerating.value = true
  topicTitle.value = text

  let accumulated = ''
  chatStream(
    userStore.userId,
    text,
    [],
    (chunk: string) => {
      accumulated += chunk
    },
    () => {
      isGenerating.value = false
      try {
        const data = JSON.parse(accumulated)
        const segments: Segment[] = data.content?.segments || []
        if (segments.length === 0) {
          error.value = '未能生成讲解内容'
          return
        }
        loadSegments(segments)
        segmentsLoaded.value = true
      } catch {
        error.value = '解析讲解数据失败'
      }
    },
    (err: Error) => {
      isGenerating.value = false
      error.value = err.message
    },
  )
}

function handleKeydown(e: KeyboardEvent) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    startGenerate()
  }
}
</script>

<template>
  <div class="tutor-view">
    <h2 class="page-title animate-up animate-delay-1">数字人讲师</h2>

    <div class="input-area animate-up animate-delay-2">
      <el-input
        v-model="topic"
        placeholder="输入想学习的主题，如「Python 装饰器是什么」"
        :disabled="isGenerating"
        @keydown="handleKeydown"
        size="large"
        clearable
      />
      <el-button
        type="primary"
        :disabled="!topic.trim() || isGenerating"
        :loading="isGenerating"
        @click="startGenerate"
        size="large"
      >
        生成讲解
      </el-button>
    </div>

    <el-alert v-if="error" :title="error" type="error" show-icon closable @close="error = ''" />

    <div v-if="segmentsLoaded" class="tutor-stage">
      <div class="avatar-panel">
        <DigitalAvatar :mouthShape="currentMouthShape" :isSpeaking="isPlaying" />

        <div class="controls">
          <el-button
            v-if="!isPlaying"
            type="success"
            :icon="'VideoPlay'"
            size="large"
            circle
            @click="play"
          />
          <el-button
            v-else
            type="danger"
            :icon="'VideoPause'"
            size="large"
            circle
            @click="stop"
          />
        </div>

        <el-progress
          v-if="isPlaying"
          :percentage="Math.round(progress)"
          :stroke-width="6"
          :show-text="false"
        />

        <div class="segment-info" v-if="currentSegment">
          <span class="segment-label">片段 {{ currentSegment.index + 1 }}</span>
        </div>
      </div>

      <div class="text-panel">
        <h3 class="topic-title">{{ topicTitle }}</h3>
        <div class="display-text">
          {{ displayText }}
          <span v-if="isPlaying" class="cursor">|</span>
        </div>
      </div>
    </div>

    <div v-else-if="!isGenerating" class="placeholder">
      <div class="sa-empty">
        <SausageIcon :size="72" animate />
        <p class="sa-empty-text">输入主题，让数字人为你讲解</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tutor-view {
  max-width: 1000px;
  margin: 0 auto;
  padding: 28px 20px 34px;
  background: linear-gradient(180deg, #F9D9B8 0%, #FFF5EB 45%, #FFFBF5 100%);
}

.page-title {
  margin-bottom: 24px;
  color: #3A332E;
  font-size: 24px;
  font-weight: 600;
}

.input-area {
  display: flex;
  gap: 12px;
  margin-bottom: 24px;
}

.input-area .el-input { flex: 1; }

.tutor-stage {
  display: flex;
  gap: 32px;
  align-items: flex-start;
}

.avatar-panel {
  flex-shrink: 0;
  width: 260px;
  background: #FFFBF5;
  border-radius: 12px;
  border: 1.5px solid #EFE6DC;
  padding: 20px;
  text-align: center;
}

.controls {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin: 16px 0 12px;
}

.segment-info {
  margin-top: 8px;
}

.segment-label {
  font-size: 12px;
  color: #948A80;
}

.text-panel {
  flex: 1;
  min-width: 0;
  background: #FFFBF5;
  border-radius: 12px;
  border: 1.5px solid #EFE6DC;
  padding: 24px;
  min-height: 300px;
}

.topic-title {
  margin: 0 0 16px;
  color: #3A332E;
  font-size: 16px;
  font-weight: 500;
  padding-bottom: 12px;
  border-bottom: 2px solid #DBA878;
}

.display-text {
  font-size: 14px;
  line-height: 2;
  color: #3A332E;
  white-space: pre-wrap;
  word-break: break-word;
}

.cursor {
  animation: blink 0.8s infinite;
  font-weight: 700;
  color: #DBA878;
}

@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}

.placeholder {
  margin-top: 60px;
}
@keyframes floatUpIn {
  from { opacity: 0; transform: translateY(14px); }
  to { opacity: 1; transform: translateY(0); }
}
.animate-up {
  opacity: 0;
  animation: floatUpIn 0.55s cubic-bezier(0.2, 0.75, 0.22, 1) forwards;
}
.animate-delay-1 { animation-delay: 0.08s; }
.animate-delay-2 { animation-delay: 0.16s; }
.animate-delay-3 { animation-delay: 0.24s; }

.sa-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 16px;
  padding: 40px 20px;
}
.sa-empty-text {
  margin: 0;
  font-size: 14px;
  color: #948A80;
  text-align: center;
  line-height: 1.8;
}
</style>
