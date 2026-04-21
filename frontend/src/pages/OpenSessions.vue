<template>
  <div class="page-container">
    <h2>拼本场次</h2>

    <el-form :inline="true" class="filter-form">
      <el-form-item label="标签">
        <el-input v-model="filters.tags" placeholder="悬疑/推理/情感..." clearable />
      </el-form-item>
      <el-form-item label="日期">
        <el-date-picker v-model="filters.date" type="date" placeholder="选择日期" value-format="YYYY-MM-DD" />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="fetchSessions">搜索</el-button>
      </el-form-item>
    </el-form>

    <el-table :data="sessions" v-loading="loading" stripe>
      <el-table-column prop="script_detail.name" label="剧本" min-width="150" />
      <el-table-column label="标签" min-width="120">
        <template #default="{ row }">
          <el-tag v-for="tag in (row.script_detail?.tags || []).slice(0, 2)" :key="tag" size="small" style="margin-right: 4px;">{{ tag }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="dm_detail.nickname" label="DM" width="100" />
      <el-table-column prop="room_detail.name" label="房间" width="100" />
      <el-table-column label="时间" width="180">
        <template #default="{ row }">{{ formatTime(row.start_time) }}</template>
      </el-table-column>
      <el-table-column label="人数" width="120">
        <template #default="{ row }">
          <el-progress
            :percentage="Math.round((row.current_player_count / row.script_detail?.player_count) * 100)"
            :format="() => `${row.current_player_count}/${row.script_detail?.player_count}`"
            :stroke-width="14"
          />
        </template>
      </el-table-column>
      <el-table-column label="费用" width="100">
        <template #default="{ row }">¥{{ row.cost }}</template>
      </el-table-column>
      <el-table-column label="操作" width="120">
        <template #default="{ row }">
          <el-button type="primary" size="small" @click="handleJoin(row)" :disabled="row.current_player_count >= row.script_detail?.player_count">
            {{ row.current_player_count >= row.script_detail?.player_count ? '已满' : '加入' }}
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-empty v-if="!loading && sessions.length === 0" description="暂无拼本场次" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getOpenSessions, joinSession } from '@/api/sessions'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const router = useRouter()
const auth = useAuthStore()
const sessions = ref([])
const loading = ref(false)
const filters = ref({ tags: '', date: '' })

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

async function fetchSessions() {
  loading.value = true
  try {
    const params = {}
    if (filters.value.tags) params.tags = filters.value.tags
    if (filters.value.date) params.date = filters.value.date
    const { data } = await getOpenSessions(params)
    sessions.value = data.results || data || []
  } finally {
    loading.value = false
  }
}

async function handleJoin(session) {
  if (!auth.isLoggedIn) {
    router.push({ name: 'Login', query: { redirect: '/sessions' } })
    return
  }
  try {
    await joinSession(session.id, { player_id: auth.userId })
    ElMessage.success('加入成功')
    fetchSessions()
  } catch (e) {
    ElMessage.error(e.response?.data?.error || '加入失败')
  }
}

onMounted(fetchSessions)
</script>

<style scoped>
.page-container { max-width: 1200px; margin: 0 auto; padding: 20px; }
h2 { margin-bottom: 20px; }
.filter-form { margin-bottom: 20px; }
</style>
