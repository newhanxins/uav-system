<template>
  <div class="device-detail-page">
    <van-nav-bar title="设备详情" left-arrow @click-left="$router.back()" />

    <div v-if="device" class="device-content">
      <div class="device-header">
        <h2 class="device-model">{{ device.productModel }}</h2>
        <van-tag :type="device.status === 1 ? 'success' : 'danger'" size="large">
          {{ device.status === 1 ? '正常' : '禁用' }}
        </van-tag>
      </div>

      <van-cell-group inset>
        <van-cell title="设备编号" :value="device.deviceNo" />
        <van-cell title="SN码" :value="device.snCode" />
        <van-cell title="产品名称" :value="device.productName || '-'" />
        <van-cell title="制造商" :value="device.manufacturer || '-'" />
        <van-cell title="重量" :value="device.weight ? `${device.weight} kg` : '-'" />
        <van-cell title="无人机类型" :value="device.uavTypeName" />
        <van-cell title="实名登记号" :value="device.registrationNo || '未绑定'" />
        <van-cell title="最大飞行高度" :value="`${device.maxFlightHeight} m`" />
        <van-cell title="创建时间" :value="formatDate(device.createTime)" />
      </van-cell-group>
    </div>

    <van-skeleton v-else title :row="10" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import dayjs from 'dayjs'
import { getDeviceDetail } from '@/api/device'
import type { Device } from '@/types'

const route = useRoute()
const device = ref<Device | null>(null)

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

onMounted(async () => {
  const deviceId = route.params.id as string
  try {
    device.value = await getDeviceDetail(deviceId)
  } catch (error) {
    // 错误已在拦截器处理
  }
})
</script>

<style scoped lang="scss">
.device-detail-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.device-content {
  padding: 16px;

  .device-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px;
    background: #fff;
    border-radius: 12px;
    margin-bottom: 12px;

    .device-model {
      font-size: 20px;
      font-weight: 600;
    }
  }
}
</style>
