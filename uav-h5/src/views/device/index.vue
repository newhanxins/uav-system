<template>
  <div class="device-page">
    <van-nav-bar title="我的设备" fixed placeholder />

    <div class="device-content">
      <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
        <van-list
          v-model:loading="deviceStore.loading"
          :finished="deviceStore.finished"
          finished-text="没有更多了"
          @load="onLoad"
        >
          <div v-if="deviceStore.deviceList.length === 0 && !deviceStore.loading" class="empty-state">
            <van-empty description="暂无设备">
              <van-button round type="primary" size="small" to="/device/add">
                添加设备
              </van-button>
            </van-empty>
          </div>

          <van-swipe-cell
            v-for="device in deviceStore.deviceList"
            :key="device.deviceId"
          >
            <div class="device-card" @click="goToDetail(device)">
              <div class="device-header">
                <div class="device-model">{{ device.productModel }}</div>
                <van-tag :type="device.status === 1 ? 'success' : 'danger'">
                  {{ device.status === 1 ? '正常' : '禁用' }}
                </van-tag>
              </div>
              <div class="device-body">
                <div class="device-info">
                  <div class="info-row">
                    <span class="label">SN码：</span>
                    <span class="value">{{ device.snCode }}</span>
                  </div>
                  <div class="info-row">
                    <span class="label">类型：</span>
                    <span class="value">{{ device.uavTypeName }}</span>
                  </div>
                  <div class="info-row">
                    <span class="label">登记号：</span>
                    <span class="value">{{ device.registrationNo || '未绑定' }}</span>
                  </div>
                </div>
              </div>
            </div>

            <template #right>
              <van-button
                square
                text="删除"
                type="danger"
                class="delete-btn"
                @click="onDelete(device)"
              />
            </template>
          </van-swipe-cell>
        </van-list>
      </van-pull-refresh>
    </div>

    <!-- 添加按钮 -->
    <div class="add-btn">
      <van-button round type="primary" icon="plus" to="/device/add">
        添加设备
      </van-button>
    </div>

    <!-- 底部导航 -->
    <van-tabbar v-model="activeTab" route>
      <van-tabbar-item to="/home" icon="home-o">首页</van-tabbar-item>
      <van-tabbar-item to="/device" icon="cluster-o">设备</van-tabbar-item>
      <van-tabbar-item to="/plan" icon="records-o">计划</van-tabbar-item>
      <van-tabbar-item to="/profile" icon="user-o">我的</van-tabbar-item>
    </van-tabbar>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { showConfirmDialog, showToast } from 'vant'
import { useDeviceStore } from '@/stores/device'
import type { Device } from '@/types'

const router = useRouter()
const deviceStore = useDeviceStore()

const activeTab = ref(1)
const refreshing = ref(false)

const onLoad = () => {
  deviceStore.fetchDevices()
}

const onRefresh = async () => {
  refreshing.value = true
  await deviceStore.fetchDevices(true)
  refreshing.value = false
}

const goToDetail = (device: Device) => {
  router.push(`/device/${device.deviceId}`)
}

const onDelete = async (device: Device) => {
  try {
    await showConfirmDialog({
      title: '确认删除',
      message: `确定要删除设备 ${device.productModel} 吗？`,
    })

    await deviceStore.removeDevice(device.deviceId)
    showToast('删除成功')
  } catch {
    // 取消删除
  }
}
</script>

<style scoped lang="scss">
.device-page {
  min-height: 100vh;
  background: #f7f8fa;
  padding-bottom: 100px;
}

.device-content {
  padding: 12px;
}

.empty-state {
  padding: 64px 0;
}

.device-card {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;

  .device-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;

    .device-model {
      font-size: 16px;
      font-weight: 600;
      color: #323233;
    }
  }

  .device-body {
    .device-info {
      .info-row {
        display: flex;
        margin-bottom: 8px;
        font-size: 13px;

        &:last-child {
          margin-bottom: 0;
        }

        .label {
          color: #969799;
          width: 60px;
        }

        .value {
          color: #323233;
          flex: 1;
        }
      }
    }
  }
}

.delete-btn {
  height: 100%;
}

.add-btn {
  position: fixed;
  bottom: 70px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 100;
}
</style>
