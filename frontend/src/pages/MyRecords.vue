<template>
  <div class="page-container">
    <h2>我的游戏记录</h2>
    <el-table :data="records" v-loading="loading" stripe>
      <el-table-column prop="script_detail.name" label="剧本" />
      <el-table-column prop="dm_detail.nickname" label="DM" width="100" />
      <el-table-column prop="room_detail.name" label="房间" width="100" />
      <el-table-column label="开始时间" width="180">
        <template #default="{ row }">{{ formatTime(row.start_time) }}</template>
      </el-table-column>
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="费用" width="100">
        <template #default="{ row }">¥{{ row.cost }}</template>
      </el-table-column>
    </el-table>
    <el-empty v-if="!loading && records.length === 0" description="暂无游戏记录" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSessions } from '@/api/sessions'

const records = ref([])
const loading = ref(false)

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN')
}

function statusType(s) {
  return { pending: 'warning', in_progress: '', completed: 'success', cancelled: 'info' }[s] || ''
}

function statusLabel(s) {
  return { pending: '待开本', in_progress: '进行中', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function fetchRecords() {
  loading.value = true
  try {
    const { data } = await getSessions({ status: 'completed' })
    records.value = data.results || data
  } finally {
    loading.value = false
  }
}

onMounted(fetchRecords)
</script>

<style scoped>
.page-container { max-width: 1000px; margin: 0 auto; padding: 20px; }
h2 { margin-bottom: 20px; }
</style>
