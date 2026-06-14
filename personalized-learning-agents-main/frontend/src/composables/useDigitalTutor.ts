import { ref, computed } from 'vue'

export interface MouthCue {
  offset_ms: number
  shape: string
}

export interface Segment {
  index: number
  text: string
  duration_ms: number
  mouth_cues: MouthCue[]
}

const MOUTH_SHAPES = ['rest', 'open', 'wide', 'round', 'closed'] as const

function getVoice(): SpeechSynthesisVoice | null {
  const voices = speechSynthesis.getVoices()
  if (voices.length === 0) return null
  return voices.find(v => v.lang.startsWith('zh')) || voices[0]
}

function ensureVoices(): Promise<SpeechSynthesisVoice | null> {
  const voice = getVoice()
  if (voice) return Promise.resolve(voice)
  return new Promise((resolve) => {
    const handler = () => {
      speechSynthesis.removeEventListener('voiceschanged', handler)
      resolve(getVoice())
    }
    speechSynthesis.addEventListener('voiceschanged', handler)
  })
}

export function useDigitalTutor() {
  const segments = ref<Segment[]>([])
  const currentSegmentIndex = ref(-1)
  const isPlaying = ref(false)
  const currentMouthShape = ref('rest')
  const displayText = ref('')
  let isStopped = false

  function loadSegments(data: Segment[]) {
    stop()
    segments.value = data
    currentSegmentIndex.value = -1
    isPlaying.value = false
    currentMouthShape.value = 'rest'
    displayText.value = ''
  }

  async function play() {
    if (segments.value.length === 0) return
    stop()
    isStopped = false
    isPlaying.value = true
    await ensureVoices()
    nextSegment(0)
  }

  function nextSegment(index: number) {
    if (isStopped || index >= segments.value.length) {
      stop()
      return
    }

    currentSegmentIndex.value = index
    const seg = segments.value[index]
    displayText.value = ''
    currentMouthShape.value = 'rest'

    const utterance = new SpeechSynthesisUtterance(seg.text)
    utterance.lang = 'zh-CN'
    utterance.rate = 1.0
    utterance.pitch = 1.1

    const voice = getVoice()
    if (voice) utterance.voice = voice

    let shapeIdx = 0
    utterance.onboundary = (event) => {
      if (event.charIndex !== undefined) {
        displayText.value = seg.text.slice(0, event.charIndex)
      }
      shapeIdx++
      currentMouthShape.value = MOUTH_SHAPES[shapeIdx % MOUTH_SHAPES.length]
    }

    utterance.onend = () => {
      displayText.value = seg.text
      currentMouthShape.value = 'rest'
      if (!isStopped) {
        setTimeout(() => nextSegment(index + 1), 300)
      }
    }

    utterance.onerror = (e) => {
      if (e.error !== 'canceled' && !isStopped) {
        nextSegment(index + 1)
      }
    }

    speechSynthesis.speak(utterance)
  }

  function stop() {
    isStopped = true
    speechSynthesis.cancel()
    isPlaying.value = false
    currentMouthShape.value = 'rest'
  }

  const progress = computed(() => {
    if (segments.value.length === 0) return 0
    return ((currentSegmentIndex.value + 1) / segments.value.length) * 100
  })

  const currentSegment = computed(() => {
    if (currentSegmentIndex.value < 0) return null
    return segments.value[currentSegmentIndex.value]
  })

  return {
    segments,
    currentSegmentIndex,
    isPlaying,
    currentMouthShape,
    displayText,
    progress,
    currentSegment,
    loadSegments,
    play,
    stop,
  }
}
