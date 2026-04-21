<template>
  <div class="page-container">
    <div class="page-header">
      <h2>开本管理</h2>
      <el-button type="primary" @click="showCreateDialog">新建开本</el-button>
    </div>

    <el-table :data="sessions" v-loading="loading" stripe>
      <el-table-column prop="script_detail.name" label="剧本" />
      <el-table-column prop="dm_detail.nickname" label="DM" width="100" />
      <el-table-column prop="room_detail.name" label="房间" width="100" />
      <el-table-column label="时间" width="200">
        <template #default="{ row }">
          {{ formatTime(row.start_time) }} ~ {{ formatTime(row.end_time) }}
        </template>
      </el-table-column>
      <el-table-column label="人数" width="100">
        <template #default="{ row }">{{ row.current_player_count }}/{{ row.script_detail?.player_count }}</template>
      </el-table-column>
      <el-table-column label="费用" width="80">
        <template #default="{ row }">¥{{ row.cost }}</template>
      </el-table-column>
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="160">
        <template #default="{ row }">
          <el-button size="small" @click="showEditDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑开本' : '新建开本'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="剧本" required>
          <el-select v-model="form.script" filterable placeholder="选择剧本">
            <el-option v-for="s in scripts" :key="s.id" :label="s.name" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="DM" required>
          <el-select v-model="form.dm" filterable placeholder="选择DM">
            <el-option v-for="dm in dms" :key="dm.id" :label="dm.nickname" :value="dm.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="房间" required>
          <el-select v-model="form.room" placeholder="选择房间">
            <el-option v-for="r in rooms" :key="r.id" :label="r.name" :value="r.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="开始时间" required>
          <el-date-picker v-model="form.start_time" type="datetime" value-format="YYYY-MM-DDTHH:mm:ss" />
        </el-form-item>
        <el-form-item label="结束时间" required>
          <el-date-picker v-model="form.end_time" type="datetime" value-format="YYYY-MM-DDTHH:mm:ss" />
        </el-form-item>
        <el-form-item label="费用">
          <el-input-number v-model="form.cost" :min="0" :precision="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSessions, createSession, updateSession, deleteSession, getRooms } from '@/api/sessions'
import { getDMs } from '@/api/users'
import { getScripts } from '@/api/scripts'
import { ElMessage, ElMessageBox } from 'element-plus'

const sessions = ref([])
const scripts = ref([])
const dms = ref([])
const rooms = ref([])
const loading = ref(false)
const saving = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const form = ref({ script: '', dm: '', room: '', start_time: '', end_time: '', cost: 0 })

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

function statusType(s) {
  return { pending: 'warning', in_progress: '', completed: 'success', cancelled: 'info' }[s] || ''
}

function statusLabel(s) {
  return { pending: '待开本', in_progress: '进行中', completed: '已完成', cancelled: '已取消' }[s] || s
}

async function fetchAll() {
  loading.value = true
  try {
    const [sess, scr, dm, rm] = await Promise.all([
      getSessions(),
      getScripts(),
      getDMs(),
      getRooms(),
    ])
    sessions.value = sess.data.results || sess.data
    scripts.value = scr.data.results || scr.data
    dms.value = dm.data.results || dm.data
    rooms.value = rm.data.results || rm.data
  } finally {
    loading.value = false
  }
}

function showCreateDialog() {
  isEdit.value = false
  form.value = { script: '', dm: '', room: '', start_time: '', end_time: '', cost: 0 }
  dialogVisible.value = true
}

function showEditDialog(row) {
  isEdit.value = true
  editId.value = row.id
  form.value = {
    script: row.script,
    dm: row.dm,
    room: row.room,
    start_time: row.start_time,
    end_time: row.end_time,
    cost: parseFloat(row.cost),
  }
  dialogVisible.value = true
}

async function handleSave() {
  if (!form.value.script || !form.value.dm || !form.value.room) {
    ElMessage.warning('请填写必填项')
    return
  }
  saving.value = true
  try {
    if (isEdit.value) {
      await updateSession(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await createSession(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    fetchAll()
  } catch (e) {
    ElMessage.error('保存失败')
  } finally {
    saving.value = false
  }
}

async function handleDelete(row) {
  try {
    await ElMessageBox.confirm('确定删除此开本记录？', '确认')
    await deleteSession(row.id)
    ElMessage.success('删除成功')
    fetchAll()
  } catch {}
}

onMounted(fetchAll)
</script>

<style scoped>
.page-container { padding: 10px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
h2 { margin: 0; }
</style>
