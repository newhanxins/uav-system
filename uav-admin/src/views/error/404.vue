<template>
  <div class="error-page">
    <div class="error-content">
      <el-icon size="120" color="#409EFF"><Warning /></el-icon>
      <h1>404</h1>
      <p>抱歉，您访问的页面不存在</p>
      <el-button type="primary" @click="$router.push('/dashboard')">
        返回首页
      </el-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Warning } from '@element-plus/icons-vue'
</script>

<style scoped lang="scss">
.error-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f0f2f5;

  .error-content {
    text-align: center;

    h1 {
      font-size: 72px;
      font-weight: 600;
      color: #303133;
      margin: 24px 0 16px;
    }

    p {
      font-size: 16px;
      color: #606266;
      margin-bottom: 24px;
    }
  }
}
</style>
