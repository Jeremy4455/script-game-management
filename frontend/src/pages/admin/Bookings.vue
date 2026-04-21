<template>
  <div class="page-container">
    <div class="page-header">
      <h2>预约管理</h2>
    </div>

    <el-table :data="bookings" v-loading="loading" stripe>
      <el-table-column prop="script_name" label="剧本" />
      <el-table-column prop="player" label="玩家ID" width="80" />
      <el-table-column label="预约时间" width="180">
        <template #default="{ row }">{{ formatTime(row.booking_time) }}</template>
      </el-table-column>
      <el-table-column label="定金" width="100">
        <template #default="{ row }">¥{{ row.deposit }}</template>
      </el-table-column>
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="{ row }">
          <el-button v-if="row.status === 'pending'" type="success" size="small" @click="updateStatus(row, 'confirmed')">确认</el-button>
          <el-button v-if="row.status === 'confirmed'" type="primary" size="small" @click="updateStatus(row, 'paid')">标记已付</el-button>
          <el-button v-if="['pending', 'confirmed'].includes(row.status)" type="danger" size="small" @click="updateStatus(row, 'cancelled')">取消</el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getBookings, updateBooking } from '@/api/bookings'
import { ElMessage } from 'element-plus'

const bookings = ref([])
const loading = ref(false)

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN')
}

function statusType(s) {
  return { pending: 'warning', confirmed: 'success', paid: '', cancelled: 'info', refunded: 'info' }[s] || ''
}

function statusLabel(s) {
  return { pending: '待确认', confirmed: '已确认', paid: '已支付', cancelled: '已取消', refunded: '已退款' }[s] || s
}

async function fetchBookings() {
  loading.value = true
  try {
    const { data } = await getBookings()
    bookings.value = data.results || data
  } finally {
    loading.value = false
  }
}

async function updateStatus(booking, status) {
  try {
    await updateBooking(booking.id, { status })
    ElMessage.success('状态已更新')
    fetchBookings()
  } catch {
    ElMessage.error('更新失败')
  }
}

onMounted(fetchBookings)
</script>

<style scoped>
.page-container { padding: 10px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
h2 { margin: 0; }
</style>
