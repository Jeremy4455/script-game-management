<template>
  <el-container class="main-layout">
    <el-header class="header">
      <div class="header-left">
        <router-link to="/" class="logo">剧本杀管理系统</router-link>
      </div>
      <el-menu mode="horizontal" :default-active="route.path" class="nav-menu" router>
        <el-menu-item index="/">首页</el-menu-item>
        <el-menu-item index="/scripts">剧本库</el-menu-item>
        <el-menu-item index="/sessions">拼本场次</el-menu-item>
        <el-sub-menu v-if="auth.isLoggedIn" index="player">
          <template #title>我的</template>
          <el-menu-item index="/player/bookings">我的预约</el-menu-item>
          <el-menu-item index="/player/records">我的记录</el-menu-item>
        </el-sub-menu>
        <el-menu-item v-if="auth.role === 'admin'" index="/admin">管理后台</el-menu-item>
      </el-menu>
      <div class="header-right">
        <el-button v-if="!auth.isLoggedIn" type="primary" @click="$router.push('/login')">登录</el-button>
        <el-button v-if="!auth.isLoggedIn" @click="$router.push('/register')">注册</el-button>
        <template v-else>
          <el-dropdown>
            <span class="user-info">{{ auth.user?.nickname || auth.user?.username }}</span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="$router.push('/customer-service')">智能客服</el-dropdown-item>
                <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </template>
      </div>
    </el-header>
    <el-main>
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const route = useRoute()
const auth = useAuthStore()

function handleLogout() {
  auth.logout()
  window.location.href = '/'
}
</script>

<style scoped>
.main-layout { min-height: 100vh; }
.header {
  display: flex;
  align-items: center;
  padding: 0 20px;
  border-bottom: 1px solid #eee;
}
.header-left { margin-right: 20px; }
.logo {
  font-size: 20px;
  font-weight: bold;
  color: #409eff;
  text-decoration: none;
}
.nav-menu { flex: 1; border-bottom: none; }
.header-right { display: flex; align-items: center; gap: 10px; }
.user-info { cursor: pointer; color: #409eff; }
</style>
