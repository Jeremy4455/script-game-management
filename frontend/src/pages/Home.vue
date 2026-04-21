<template>
  <div class="page-container">
    <el-row :gutter="20" class="hero-section">
      <el-col :span="24" class="hero-banner">
        <h1>欢迎来到剧本杀世界</h1>
        <p>探索精彩剧本，体验沉浸式推理乐趣</p>
        <el-button type="primary" size="large" @click="$router.push('/scripts')">浏览剧本</el-button>
        <el-button size="large" @click="$router.push('/sessions')">查看拼本</el-button>
      </el-col>
    </el-row>

    <h2 class="section-title">热门剧本</h2>
    <el-row :gutter="20" v-loading="loading">
      <el-col :xs="24" :sm="12" :md="8" :lg="6" v-for="script in hotScripts" :key="script.id">
        <el-card shadow="hover" class="script-card" @click="$router.push(`/scripts/${script.id}`)">
          <template #header>
            <div class="card-header">
              <span class="script-name">{{ script.name }}</span>
              <el-tag size="small" :type="getDifficultyType(script.difficulty)">
                {{ '★'.repeat(script.difficulty) }}
              </el-tag>
            </div>
          </template>
          <div class="script-info">
            <p><el-icon><User /></el-icon> {{ script.player_count }}人</p>
            <p><el-icon><Clock /></el-icon> {{ script.duration }}小时</p>
            <p><el-icon><Star /></el-icon> {{ script.average_rating?.toFixed(1) || '暂无' }}</p>
          </div>
          <div class="script-tags">
            <el-tag v-for="tag in (script.tags || []).slice(0, 3)" :key="tag" size="small" type="info">{{ tag }}</el-tag>
          </div>
          <div class="script-price">¥{{ script.price }}</div>
        </el-card>
      </el-col>
    </el-row>

    <h2 class="section-title">正在拼本</h2>
    <el-row :gutter="20" v-loading="openLoading">
      <el-col :span="24">
        <el-table :data="openSessions" stripe style="width: 100%">
          <el-table-column prop="script_detail.name" label="剧本" />
          <el-table-column prop="dm_detail.nickname" label="DM" width="100" />
          <el-table-column prop="room_detail.name" label="房间" width="100" />
          <el-table-column label="时间" width="180">
            <template #default="{ row }">{{ formatTime(row.start_time) }}</template>
          </el-table-column>
          <el-table-column label="人数" width="100">
            <template #default="{ row }">{{ row.current_player_count }}/{{ row.script_detail.player_count }}</template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status === 'pending' ? 'success' : 'warning'">
                {{ statusLabel(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="100">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="handleJoin(row)" :disabled="row.current_player_count >= row.script_detail.player_count">
                加入
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { User, Clock, Star } from '@element-plus/icons-vue'
import { getScripts, favoriteScript } from '@/api/scripts'
import { getOpenSessions, joinSession } from '@/api/sessions'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const router = useRouter()
const auth = useAuthStore()
const hotScripts = ref([])
const loading = ref(false)
const openSessions = ref([])
const openLoading = ref(false)

function formatTime(time) {
  if (!time) return '-'
  return new Date(time).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

function statusLabel(status) {
  return { pending: '待开本', in_progress: '进行中', completed: '已完成', cancelled: '已取消' }[status] || status
}

function getDifficultyType(d) {
  if (d <= 2) return 'success'
  if (d <= 3) return 'warning'
  return 'danger'
}

async function fetchHotScripts() {
  loading.value = true
  try {
    const { data } = await getScripts({ page_size: 8 })
    hotScripts.value = data.results || data
  } finally {
    loading.value = false
  }
}

async function fetchOpenSessions() {
  openLoading.value = true
  try {
    const { data } = await getOpenSessions()
    openSessions.value = data.results || data || []
  } finally {
    openLoading.value = false
  }
}

async function handleJoin(session) {
  if (!auth.isLoggedIn) {
    router.push({ name: 'Login', query: { redirect: router.currentRoute.value.fullPath } })
    return
  }
  try {
    await joinSession(session.id, { player_id: auth.userId })
    ElMessage.success('加入成功')
    fetchOpenSessions()
  } catch (e) {
    ElMessage.error(e.response?.data?.error || '加入失败')
  }
}

onMounted(() => {
  fetchHotScripts()
  fetchOpenSessions()
})
</script>

<style scoped>
.page-container { max-width: 1200px; margin: 0 auto; padding: 20px; }
.hero-section { margin-bottom: 30px; }
.hero-banner {
  text-align: center;
  padding: 60px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  color: #fff;
}
.hero-banner h1 { font-size: 36px; margin: 0 0 10px; }
.hero-banner p { font-size: 18px; margin: 0 0 20px; opacity: 0.9; }
.section-title { font-size: 22px; margin: 30px 0 20px; padding-left: 10px; border-left: 4px solid #409eff; }
.script-card { margin-bottom: 20px; cursor: pointer; }
.script-card:hover { transform: translateY(-4px); transition: transform 0.3s; }
.card-header { display: flex; justify-content: space-between; align-items: center; }
.script-name { font-weight: bold; font-size: 16px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.script-info { display: flex; justify-content: space-around; margin: 10px 0; color: #666; font-size: 14px; }
.script-info p { margin: 4px 0; display: flex; align-items: center; gap: 4px; }
.script-tags { margin: 10px 0; display: flex; gap: 6px; flex-wrap: wrap; }
.script-price { font-size: 18px; color: #f56c6c; font-weight: bold; text-align: right; }
</style>
