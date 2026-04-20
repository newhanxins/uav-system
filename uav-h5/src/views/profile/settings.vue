<template>
  <div class="settings-page">
    <van-nav-bar title="设置" left-arrow @click-left="$router.back()" />

    <div class="settings-content">
      <van-cell-group inset>
        <van-cell title="清除缓存" is-link @click="clearCache">
          <template #value>
            <span class="cache-size">{{ cacheSize }}</span>
          </template>
        </van-cell>
        <van-cell title="关于我们" is-link />
        <van-cell title="用户协议" is-link />
        <van-cell title="隐私政策" is-link />
      </van-cell-group>

      <div class="version-info">
        <p>当前版本 v1.0.0</p>
        <p>无人机飞行申请系统</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { showToast, showConfirmDialog } from 'vant'

const cacheSize = ref('0 MB')

const clearCache = async () => {
  try {
    await showConfirmDialog({
      title: '清除缓存',
      message: '确定要清除所有缓存数据吗？',
    })

    // 清除本地存储（保留登录信息）
    const keys = Object.keys(localStorage)
    keys.forEach((key) => {
      if (!key.startsWith('uav_')) {
        localStorage.removeItem(key)
      }
    })

    cacheSize.value = '0 MB'
    showToast('清除成功')
  } catch {
    // 取消
  }
}
</script>

<style scoped lang="scss">
.settings-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.settings-content {
  padding: 16px 0;
}

.cache-size {
  color: #969799;
}

.version-info {
  text-align: center;
  padding: 32px;
  color: #969799;
  font-size: 13px;

  p {
    margin-bottom: 8px;
  }
}
</style>
