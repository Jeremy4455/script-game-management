<template>
  <div class="page-container">
    <h2>DM管理</h2>
    <el-table :data="dms" v-loading="loading" stripe>
      <el-table-column prop="username" label="用户名" width="120" />
      <el-table-column prop="nickname" label="花名" width="120" />
      <el-table-column prop="phone" label="联系方式" width="140" />
      <el-table-column prop="specialty" label="擅长类型" />
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.is_active ? 'success' : 'info'">{{ row.is_active ? '在职' : '离职' }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="创建时间" width="180">
        <template #default="{ row }">{{ formatTime(row.created_at) }}</template>
      </el-table-column>
    </el-table>
    <el-empty v-if="!loading && dms.length === 0" description="暂无DM" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getDMs } from '@/api/users'

const dms = ref([])
const loading = ref(false)

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN')
}

async function fetchDMs() {
  loading.value = true
  try {
    const { data } = await getDMs()
    dms.value = data.results || data
  } finally {
    loading.value = false
  }
}

onMounted(fetchDMs)
</script>

<style scoped>
.page-container { padding: 10px; }
h2 { margin-bottom: 20px; }
</style>
