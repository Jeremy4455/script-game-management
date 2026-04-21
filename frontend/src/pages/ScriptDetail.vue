<template>
  <div class="page-container" v-loading="loading">
    <template v-if="script">
      <el-page-header @back="$router.back()" :title="script.name" />

      <el-row :gutter="30" style="margin-top: 20px;">
        <el-col :span="16">
          <el-descriptions title="剧本详情" :column="2" border>
            <el-descriptions-item label="作者">{{ script.author || '-' }}</el-descriptions-item>
            <el-descriptions-item label="发行">{{ script.publisher || '-' }}</el-descriptions-item>
            <el-descriptions-item label="人数">{{ script.player_count }}人</el-descriptions-item>
            <el-descriptions-item label="时长">{{ script.duration }}小时</el-descriptions-item>
            <el-descriptions-item label="难度">{{ '★'.repeat(script.difficulty) }}</el-descriptions-item>
            <el-descriptions-item label="价格">¥{{ script.price }}</el-descriptions-item>
            <el-descriptions-item label="评分">{{ script.average_rating?.toFixed(1) || '暂无' }}</el-descriptions-item>
            <el-descriptions-item label="库存">{{ script.stock }}</el-descriptions-item>
          </el-descriptions>

          <el-divider />
          <h3>简介</h3>
          <p class="description">{{ script.description || '暂无简介' }}</p>

          <el-divider />
          <h3>标签</h3>
          <el-tag v-for="tag in (script.tags || [])" :key="tag" style="margin: 5px;">{{ tag }}</el-tag>
        </el-col>

        <el-col :span="8">
          <el-card>
            <template #header>操作</template>
            <el-button type="primary" style="width: 100%; margin-bottom: 10px;" @click="$router.push('/sessions')">查看拼本场次</el-button>
            <el-button style="width: 100%;" @click="handleFavorite">
              <el-icon><Star /></el-icon> 收藏
            </el-button>
          </el-card>
        </el-col>
      </el-row>

      <el-divider />
      <h3>评论 ({{ reviews.length }})</h3>
      <el-form v-if="auth.isLoggedIn" @submit.prevent="submitReview" style="margin-bottom: 20px;">
        <el-form-item>
          <el-rate v-model="reviewForm.rating" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="reviewForm.comment" type="textarea" :rows="3" placeholder="写下你的评价..." />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="submitReview">提交评价</el-button>
        </el-form-item>
      </el-form>
      <el-empty v-else description="登录后才能发表评论" />

      <el-timeline>
        <el-timeline-item v-for="review in reviews" :key="review.id" :timestamp="formatTime(review.created_at)" placement="top">
          <el-card>
            <div style="display: flex; justify-content: space-between;">
              <strong>{{ review.player_name }}</strong>
              <el-rate v-model="review.rating" disabled />
            </div>
            <p style="margin-top: 8px;">{{ review.comment }}</p>
          </el-card>
        </el-timeline-item>
      </el-timeline>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { Star } from '@element-plus/icons-vue'
import { getScript, favoriteScript, getScriptReviews, createScriptReview } from '@/api/scripts'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'

const route = useRoute()
const auth = useAuthStore()
const script = ref(null)
const loading = ref(false)
const reviews = ref([])
const reviewForm = ref({ rating: 5, comment: '' })

function formatTime(time) {
  return new Date(time).toLocaleString('zh-CN')
}

async function fetchScript() {
  loading.value = true
  try {
    const { data } = await getScript(route.params.id)
    script.value = data
  } finally {
    loading.value = false
  }
}

async function fetchReviews() {
  try {
    const { data } = await getScriptReviews(route.params.id)
    reviews.value = data.results || data
  } catch {}
}

async function handleFavorite() {
  if (!auth.isLoggedIn) {
    ElMessage.warning('请先登录')
    return
  }
  try {
    await favoriteScript(route.params.id)
    ElMessage.success('收藏成功')
  } catch (e) {
    ElMessage.error('收藏失败')
  }
}

async function submitReview() {
  if (!reviewForm.value.comment) {
    ElMessage.warning('请输入评论内容')
    return
  }
  try {
    await createScriptReview(route.params.id, {
      rating: reviewForm.value.rating,
      comment: reviewForm.value.comment,
    })
    ElMessage.success('评价提交成功')
    reviewForm.value = { rating: 5, comment: '' }
    fetchReviews()
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '提交失败')
  }
}

onMounted(() => {
  fetchScript()
  fetchReviews()
})
</script>

<style scoped>
.page-container { max-width: 1000px; margin: 0 auto; padding: 20px; }
.description { line-height: 1.8; color: #555; }
</style>
