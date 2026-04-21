<template>
  <div class="register-container">
    <el-card class="register-card">
      <h2>注册</h2>
      <el-form @submit.prevent="handleRegister">
        <el-form-item>
          <el-input v-model="form.username" placeholder="用户名" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="form.nickname" placeholder="昵称" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="form.password" type="password" placeholder="密码" show-password />
        </el-form-item>
        <el-form-item>
          <el-input v-model="form.phone" placeholder="手机号（选填）" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" style="width: 100%" @click="handleRegister" :loading="loading">注册</el-button>
        </el-form-item>
        <div class="footer-link">
          已有账号？<router-link to="/login">去登录</router-link>
        </div>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { createPlayer } from '@/api/users'
import { ElMessage } from 'element-plus'

const router = useRouter()
const form = ref({ username: '', nickname: '', password: '', phone: '' })
const loading = ref(false)

async function handleRegister() {
  if (!form.value.username || !form.value.nickname || !form.value.password) {
    ElMessage.warning('请填写必填项')
    return
  }
  loading.value = true
  try {
    await createPlayer(form.value)
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } catch (e) {
    const msg = e.response?.data?.username?.[0] || e.response?.data?.detail || '注册失败'
    ElMessage.error(msg)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: #f5f7fa;
}
.register-card { width: 400px; }
.register-card h2 { text-align: center; margin-bottom: 30px; }
.footer-link { text-align: center; margin-top: 10px; color: #666; }
.footer-link a { color: #409eff; }
</style>
