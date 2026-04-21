<template>
  <div class="page-container">
    <h2>剧本库</h2>

    <el-form :inline="true" :model="filters" class="filter-form">
      <el-form-item label="名称">
        <el-input v-model="filters.name" placeholder="搜索剧本" clearable @clear="handleSearch" @keyup.enter="handleSearch" />
      </el-form-item>
      <el-form-item label="难度">
        <el-select v-model="filters.difficulty" placeholder="全部" clearable @change="handleSearch">
          <el-option v-for="i in 5" :key="i" :label="`${i}星`" :value="String(i)" />
        </el-select>
      </el-form-item>
      <el-form-item label="人数">
        <el-select v-model="filters.player_count" placeholder="全部" clearable @change="handleSearch">
          <el-option label="2-3人" value="2" />
          <el-option label="4-5人" value="4" />
          <el-option label="6-7人" value="6" />
          <el-option label="8人以上" value="8" />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="handleSearch">搜索</el-button>
      </el-form-item>
    </el-form>

    <el-row :gutter="20" v-loading="loading">
      <el-col :xs="24" :sm="12" :md="8" :lg="6" v-for="script in scripts" :key="script.id">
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

    <el-pagination
      v-if="total > pageSize"
      layout="prev, pager, next"
      :total="total"
      :page-size="pageSize"
      :current-page="currentPage"
      @current-change="handlePageChange"
      class="pagination"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { User, Clock, Star } from '@element-plus/icons-vue'
import { getScripts } from '@/api/scripts'

const scripts = ref([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = 12
const filters = ref({ name: '', difficulty: '', player_count: '' })

function getDifficultyType(d) {
  if (d <= 2) return 'success'
  if (d <= 3) return 'warning'
  return 'danger'
}

async function fetchScripts() {
  loading.value = true
  try {
    const params = { page: currentPage.value, page_size: pageSize }
    if (filters.value.name) params.name = filters.value.name
    if (filters.value.difficulty) params.difficulty = filters.value.difficulty
    if (filters.value.player_count) params.player_count = filters.value.player_count
    const { data } = await getScripts(params)
    scripts.value = data.results || data
    total.value = data.count || data.length || 0
  } finally {
    loading.value = false
  }
}

function handleSearch() {
  currentPage.value = 1
  fetchScripts()
}

function handlePageChange(page) {
  currentPage.value = page
  fetchScripts()
}

onMounted(fetchScripts)
</script>

<style scoped>
.page-container { max-width: 1200px; margin: 0 auto; padding: 20px; }
h2 { margin-bottom: 20px; }
.filter-form { margin-bottom: 20px; }
.script-card { margin-bottom: 20px; cursor: pointer; }
.card-header { display: flex; justify-content: space-between; align-items: center; }
.script-name { font-weight: bold; font-size: 16px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.script-info { display: flex; justify-content: space-around; margin: 10px 0; color: #666; font-size: 14px; }
.script-info p { margin: 4px 0; display: flex; align-items: center; gap: 4px; }
.script-tags { margin: 10px 0; display: flex; gap: 6px; flex-wrap: wrap; }
.script-price { font-size: 18px; color: #f56c6c; font-weight: bold; text-align: right; }
.pagination { margin-top: 20px; display: flex; justify-content: center; }
</style>
