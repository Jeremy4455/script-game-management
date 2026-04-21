<template>
  <div class="page-container">
    <div class="page-header">
      <h2>房间管理</h2>
      <el-button type="primary" @click="showCreateDialog">添加房间</el-button>
    </div>

    <el-table :data="rooms" v-loading="loading" stripe>
      <el-table-column prop="name" label="房间名称" />
      <el-table-column prop="capacity" label="容量" width="80" />
      <el-table-column prop="facilities" label="设施" />
      <el-table-column label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === '空闲' ? 'success' : 'warning'">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="160">
        <template #default="{ row }">
          <el-button size="small" @click="showEditDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑房间' : '添加房间'" width="400px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称" required>
          <el-input v-model="form.name" placeholder="房间名称" />
        </el-form-item>
        <el-form-item label="容量" required>
          <el-input-number v-model="form.capacity" :min="2" :max="20" />
        </el-form-item>
        <el-form-item label="设施">
          <el-input v-model="form.facilities" type="textarea" placeholder="设施描述" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.status">
            <el-option label="空闲" value="空闲" />
            <el-option label="占用" value="占用" />
          </el-select>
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
import { getRooms, createRoom, updateRoom, deleteRoom } from '@/api/sessions'
import { ElMessage, ElMessageBox } from 'element-plus'

const rooms = ref([])
const loading = ref(false)
const saving = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref(null)
const form = ref({ name: '', capacity: 6, facilities: '', status: '空闲' })

async function fetchRooms() {
  loading.value = true
  try {
    const { data } = await getRooms()
    rooms.value = data.results || data
  } finally {
    loading.value = false
  }
}

function showCreateDialog() {
  isEdit.value = false
  form.value = { name: '', capacity: 6, facilities: '', status: '空闲' }
  dialogVisible.value = true
}

function showEditDialog(row) {
  isEdit.value = true
  editId.value = row.id
  form.value = { name: row.name, capacity: row.capacity, facilities: row.facilities, status: row.status }
  dialogVisible.value = true
}

async function handleSave() {
  if (!form.value.name) {
    ElMessage.warning('请输入房间名称')
    return
  }
  saving.value = true
  try {
    if (isEdit.value) {
      await updateRoom(editId.value, form.value)
    } else {
      await createRoom(form.value)
    }
    dialogVisible.value = false
    fetchRooms()
  } finally {
    saving.value = false
  }
}

async function handleDelete(row) {
  try {
    await ElMessageBox.confirm('确定删除此房间？')
    await deleteRoom(row.id)
    fetchRooms()
  } catch {}
}

onMounted(fetchRooms)
</script>

<style scoped>
.page-container { padding: 10px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
h2 { margin: 0; }
</style>
