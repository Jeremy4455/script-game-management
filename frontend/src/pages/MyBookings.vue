<template>
  <div class="page-container">
    <h2>我的预约</h2>
    <el-table :data="bookings" v-loading="loading" stripe>
      <el-table-column prop="script_name" label="剧本" />
      <el-table-column label="预约时间" width="180">
        <template #default="{ row }">{{ formatTime(row.booking_time) }}</template>
      </el-table-column>
      <el-table-column label="定金" width="100">
        <template #default="{ row }">¥{{ row.deposit }}</template>
      </el-table-column>
      <el-table-column label="状态" width="120">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="120">
        <template #default="{ row }">
          <el-button v-if="row.status === 'pending'" type="danger" size="small" @click="handleCancel(row)">取消</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-empty v-if="!loading && bookings.length === 0" description="暂无预约" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getBookings, updateBooking } from '@/api/bookings'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const auth = useAuthStore()
const bookings = ref([])
const loading = ref(false)

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN')
}

function statusType(s) {
  return { pending: 'warning', confirmed: 'success', paid: 'success', cancelled: 'info', refunded: 'info' }[s] || ''
}

function statusLabel(s) {
  return { pending: '待确认', confirmed: '已确认', paid: '已支付', cancelled: '已取消', refunded: '已退款' }[s] || s
}

async function fetchBookings() {
  loading.value = true
  try {
    const { data } = await getBookings({ player: auth.userId })
    bookings.value = data.results || data
  } finally {
    loading.value = false
  }
}

async function handleCancel(booking) {
  try {
    await updateBooking(booking.id, { status: 'cancelled' })
    ElMessage.success('已取消预约')
    fetchBookings()
  } catch (e) {
    ElMessage.error('取消失败')
  }
}

onMounted(fetchBookings)
</script>

<style scoped>
.page-container { max-width: 1000px; margin: 0 auto; padding: 20px; }
h2 { margin-bottom: 20px; }
</style>
