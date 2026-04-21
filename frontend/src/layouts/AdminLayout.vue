<template>
  <el-container class="admin-layout">
    <el-aside width="200px" class="admin-aside">
      <div class="admin-logo">管理后台</div>
      <el-menu :default-active="route.path" router class="admin-menu">
        <el-menu-item index="/admin">仪表盘</el-menu-item>
        <el-menu-item index="/admin/sessions">开本管理</el-menu-item>
        <el-menu-item index="/admin/bookings">预约管理</el-menu-item>
        <el-menu-item index="/admin/rooms">房间管理</el-menu-item>
        <el-menu-item index="/admin/dm">DM管理</el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="admin-header">
        <el-button type="text" @click="$router.push('/')">返回前台</el-button>
        <span>{{ auth.user?.nickname }}</span>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const route = useRoute()
const auth = useAuthStore()
</script>

<style scoped>
.admin-layout { min-height: 100vh; }
.admin-aside { background: #001529; }
.admin-logo {
  color: #fff;
  font-size: 18px;
  font-weight: bold;
  text-align: center;
  padding: 20px 0;
  border-bottom: 1px solid #333;
}
.admin-menu { background: #001529; border-right: none; }
:deep(.admin-menu .el-menu-item) { color: #fff; }
:deep(.admin-menu .el-menu-item.is-active) { background: #409eff; }
.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #eee;
}
</style>
