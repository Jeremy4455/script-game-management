<template>
  <div class="dashboard">
    <h2>仪表盘</h2>
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-number">{{ stats.sessionCount }}</div>
            <div class="stat-label">开本场次</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-number">{{ stats.roomCount }}</div>
            <div class="stat-label">房间数</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-number">{{ stats.dmCount }}</div>
            <div class="stat-label">DM人数</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-number">{{ stats.bookingCount }}</div>
            <div class="stat-label">预约数</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>今日场次</template>
          <el-table :data="todaySessions" stripe>
            <el-table-column prop="script_detail.name" label="剧本" />
            <el-table-column prop="start_time" label="时间" width="160">
              <template #default="{ row }">{{ formatTime(row.start_time) }}</template>
            </el-table-column>
            <el-table-column prop="dm_detail.nickname" label="DM" width="100" />
            <el-table-column label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>待确认预约</template>
          <el-table :data="pendingBookings" stripe>
            <el-table-column prop="script_name" label="剧本" />
            <el-table-column label="时间" width="160">
              <template #default="{ row }">{{ formatTime(row.booking_time) }}</template>
            </el-table-column>
            <el-table-column label="操作" width="100">
              <template #default="{ row }">
                <el-button type="success" size="small" @click="confirmBooking(row)">确认</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSessions } from '@/api/sessions'
import { getBookings, updateBooking } from '@/api/bookings'
import { getDMs } from '@/api/users'
import { getRooms } from '@/api/sessions'
import { ElMessage } from 'element-plus'

const stats = ref({ sessionCount: 0, roomCount: 0, dmCount: 0, bookingCount: 0 })
const todaySessions = ref([])
const pendingBookings = ref([])

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

function statusType(s) {
  return { pending: 'warning', in_progress: '', completed: 'success', cancelled: 'info' }[s] || ''
}

function statusLabel(s) {
  return { pending: '待开本', in_progress: '进行中', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function confirmBooking(booking) {
  try {
    await updateBooking(booking.id, { status: 'confirmed' })
    ElMessage.success('已确认')
    fetchPendingBookings()
  } catch {
    ElMessage.error('确认失败')
  }
}

async function fetchStats() {
  try {
    const [sessions, rooms, dms, bookings] = await Promise.all([
      getSessions({ page_size: 1 }),
      getRooms(),
      getDMs({ page_size: 1 }),
      getBookings({ page_size: 1 }),
    ])
    stats.value.sessionCount = sessions.data.count || 0
    stats.value.roomCount = (rooms.data.results || rooms.data || []).length
    stats.value.dmCount = dms.data.count || 0
    stats.value.bookingCount = bookings.data.count || 0
  } catch {}
}

async function fetchTodaySessions() {
  try {
    const today = new Date().toISOString().split('T')[0]
    const { data } = await getSessions({ date: today })
    todaySessions.value = data.results || data
  } catch {}
}

async function fetchPendingBookings() {
  try {
    const { data } = await getBookings({})
    pendingBookings.value = (data.results || data || []).filter(b => b.status === 'pending')
  } catch {}
}

onMounted(() => {
  fetchStats()
  fetchTodaySessions()
  fetchPendingBookings()
})
</script>

<style scoped>
.dashboard { padding: 10px; }
h2 { margin-bottom: 20px; }
.stat-card { text-align: center; }
.stat-number { font-size: 36px; font-weight: bold; color: #409eff; }
.stat-label { color: #666; margin-top: 8px; }
</style>
