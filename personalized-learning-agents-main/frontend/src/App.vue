<script setup lang="ts">
import { computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from './stores/user'
import { useAuthStore } from './stores/auth'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const authStore = useAuthStore()

const menuItems = [
  { path: '/', label: '首页', icon: 'HomeFilled' },
  { path: '/chat', label: 'AI 对话', icon: 'ChatDotRound' },
  { path: '/profile', label: '学习画像', icon: 'UserFilled' },
  { path: '/resources', label: '学习资源', icon: 'Document' },
  { path: '/mistakes', label: '错题本', icon: 'CollectionTag' },
  { path: '/path', label: '专注淀粉肠', icon: 'Food' },
  { path: '/config', label: 'API 配置', icon: 'Setting' },
]

const isAuthPage = computed(() => route.path === '/auth')

watch(
  () => route.path,
  (p) => {
    if (!authStore.isLoggedIn && p !== '/auth') {
      router.replace('/auth')
    }
    if (authStore.isLoggedIn && p === '/auth') {
      router.replace('/')
    }
  },
  { immediate: true },
)

function navigate(path: string) {
  router.push(path)
}

function logout() {
  authStore.clearAuth()
  userStore.clearUserId()
  router.push('/auth')
}
</script>

<template>
  <router-view v-if="isAuthPage" />

  <el-container v-else class="app-container">
    <el-header class="app-header" height="60px">
      <div class="header-left">
        <span class="logo-text">个性化学习</span>
      </div>
      <nav class="header-nav">
        <div
          v-for="item in menuItems"
          :key="item.path"
          class="nav-item"
          :class="{ active: route.path === item.path }"
          @click="navigate(item.path)"
        >
          <el-icon><component :is="item.icon" /></el-icon>
          <span>{{ item.label }}</span>
        </div>
      </nav>
      <div v-if="userStore.userId" class="header-right">
        <span class="user-tag">{{ userStore.userId }}</span>
        <el-button size="small" @click="logout" style="color:var(--text-secondary);border-color:var(--border)">
          <el-icon style="margin-right:4px"><component :is="'SwitchButton'" /></el-icon>
          退出登录
        </el-button>
      </div>
    </el-header>

    <el-main class="app-main">
      <router-view />
    </el-main>
  </el-container>
</template>

<style scoped>
.app-container {
  height: 100vh;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
}

.app-header {
  background-color: var(--page-white);
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  padding: 0 32px;
  width: 100%;
  height: 60px;
  box-sizing: border-box;
  flex-shrink: 0;
  border-bottom: 1px solid var(--border);
}

.header-left {
  display: flex;
  align-items: center;
}

.logo-text {
  color: var(--text-body);
  font-size: 20px;
  font-weight: 600;
  white-space: nowrap;
}

.header-nav {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
}

.nav-item {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 0 16px;
  height: 36px;
  line-height: 1;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  color: var(--text-secondary);
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  white-space: nowrap;
}

.nav-item:hover {
  background-color: rgba(249, 217, 184, 0.2);
  color: var(--link);
}

.nav-item.active {
  background-color: var(--brand);
  color: var(--text-body);
  font-weight: 500;
}

.header-right {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 12px;
  white-space: nowrap;
}

.user-tag {
  color: var(--text-aux);
  font-size: 13px;
}

.app-main {
  background: var(--brand-bg);
  overflow-y: auto;
  flex: 1;
}
</style>

