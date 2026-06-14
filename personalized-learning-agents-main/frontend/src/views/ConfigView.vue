<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../api'
import { ElMessage } from 'element-plus'

interface ApiForm {
  base_url: string
  api_key: string
  api_secret: string
  model: string
}

const mainForm = ref<ApiForm>({ base_url: '', api_key: '', api_secret: '', model: '' })
const videoForm = ref<ApiForm>({ base_url: '', api_key: '', api_secret: '', model: '' })
const mainModels = ref<string[]>([])
const videoModels = ref<string[]>([])
const loadingMain = ref(false)
const loadingVideo = ref(false)
const savingMain = ref(false)
const savingVideo = ref(false)
const activeTab = ref('main')

onMounted(() => {
  loadMainConfig()
  loadVideoConfig()
})

async function loadMainConfig() {
  try {
    const r = await api.get('/config/main')
    mainForm.value.base_url = r.data.base_url
    mainForm.value.model = r.data.model
  } catch {}
}

async function loadVideoConfig() {
  try {
    const r = await api.get('/config/video')
    videoForm.value.base_url = r.data.base_url
    videoForm.value.model = r.data.model
  } catch {}
}

async function saveMain() {
  savingMain.value = true
  try {
    await api.post('/config/main', mainForm.value)
    ElMessage.success('主 API 配置已保存')
  } catch {
    ElMessage.error('保存失败')
  } finally {
    savingMain.value = false
  }
}

async function saveVideo() {
  savingVideo.value = true
  try {
    await api.post('/config/video', videoForm.value)
    ElMessage.success('视频 API 配置已保存')
  } catch {
    ElMessage.error('保存失败')
  } finally {
    savingVideo.value = false
  }
}

async function fetchMainModels() {
  if (!mainForm.value.base_url || !mainForm.value.api_key) {
    ElMessage.warning('请先填写 URL 和密钥')
    return
  }
  loadingMain.value = true
  try {
    await saveMain()
    const r = await api.get('/config/main/models')
    if (r.data.error) {
      ElMessage.error(`获取失败：${r.data.error}`)
      mainModels.value = []
    } else {
      mainModels.value = r.data.models || []
      if (mainModels.value.length === 0) {
        ElMessage.warning('未能获取模型列表，接口可能不支持此功能')
      }
    }
  } catch {
    ElMessage.error('获取模型列表失败')
  } finally {
    loadingMain.value = false
  }
}

async function fetchVideoModels() {
  if (!videoForm.value.base_url || !videoForm.value.api_key) {
    ElMessage.warning('请先填写 URL 和密钥')
    return
  }
  loadingVideo.value = true
  try {
    await saveVideo()
    const r = await api.get('/config/video/models')
    if (r.data.error) {
      ElMessage.error(`获取失败：${r.data.error}`)
      videoModels.value = []
    } else {
      videoModels.value = r.data.models || []
      if (r.data.message) {
        ElMessage.success(r.data.message)
      }
    }
  } catch {
    ElMessage.error('获取模型列表失败')
  } finally {
    loadingVideo.value = false
  }
}
</script>

<template>
  <div class="config-view">
    <h2 class="page-title animate-up animate-delay-1">API 配置</h2>

    <el-tabs v-model="activeTab" class="animate-up animate-delay-2">
      <el-tab-pane label="主 API" name="main">
        <el-card class="config-card">
          <p class="desc">用于 AI 对话、画像构建、资源生成、路径规划的 API</p>

          <el-form label-width="100px">
            <el-form-item label="Base URL">
              <el-input v-model="mainForm.base_url" placeholder="https://api.openai.com/v1" />
            </el-form-item>
            <el-form-item label="API Key">
              <el-input v-model="mainForm.api_key" type="password" show-password placeholder="sk-..." />
            </el-form-item>
            <el-form-item label="API Secret">
              <el-input v-model="mainForm.api_secret" type="password" show-password placeholder="讯飞等需填充" />
            </el-form-item>

            <el-form-item label="模型">
              <el-select v-model="mainForm.model" placeholder="先获取列表或手动输入" style="width: 100%" allow-create filterable>
                <el-option v-for="m in mainModels" :key="m" :label="m" :value="m" />
              </el-select>
              <el-button :loading="loadingMain" @click="fetchMainModels" style="margin-left: 8px">
                获取模型
              </el-button>
            </el-form-item>

            <el-form-item>
              <el-button type="primary" :loading="savingMain" @click="saveMain">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-tab-pane>

      <el-tab-pane label="视频 API" name="video">
        <el-card class="config-card">
          <p class="desc">用于生成教学视频资源的 API。讯飞 VMS 格式：BaseURL 填服务地址，API Key 填 Key，API Secret 填 Secret，模型填场景 ID</p>

          <el-form label-width="100px">
            <el-form-item label="Base URL">
              <el-input v-model="videoForm.base_url" placeholder="https://api.example.com/v1" />
            </el-form-item>
            <el-form-item label="API Key">
              <el-input v-model="videoForm.api_key" type="password" show-password placeholder="sk-..." />
            </el-form-item>
            <el-form-item label="API Secret">
              <el-input v-model="videoForm.api_secret" type="password" show-password placeholder="可选" />
            </el-form-item>

            <el-form-item label="模型">
              <el-select v-model="videoForm.model" placeholder="先获取列表或手动输入" style="width: 100%" allow-create filterable>
                <el-option v-for="m in videoModels" :key="m" :label="m" :value="m" />
              </el-select>
              <el-button :loading="loadingVideo" @click="fetchVideoModels" style="margin-left: 8px">
                获取模型
              </el-button>
            </el-form-item>

            <el-form-item>
              <el-button type="primary" :loading="savingVideo" @click="saveVideo">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<style scoped>
.config-view { max-width: 700px; padding: 28px 20px 34px; margin: 0 auto; box-sizing: border-box; background: linear-gradient(180deg, #F9D9B8 0%, #FFF5EB 45%, #FFFBF5 100%); }
.page-title { margin-bottom: 24px; color: #3A332E; font-size: 24px; font-weight: 600; }
.config-card { margin-top: 16px; background: #FFFBF5; border: 1px solid #EFE6DC; border-radius: 12px; }
.desc { color: #948A80; font-size: 13px; margin-bottom: 20px; }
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
</style>
