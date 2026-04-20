<template>
  <div class="plan-card" @click="$emit('click')">
    <div class="plan-header">
      <div class="plan-no">{{ plan.planNo }}</div>
      <van-tag :type="statusType">{{ plan.planStatusName }}</van-tag>
    </div>
    <div class="plan-body">
      <div class="plan-info">
        <div class="info-item">
          <van-icon name="guide-o" />
          <span>{{ plan.flightPurpose }}</span>
        </div>
        <div class="info-item">
          <van-icon name="clock-o" />
          <span>{{ formatDateTime(plan.startTime) }}</span>
        </div>
        <div class="info-item">
          <van-icon name="location-o" />
          <span class="address">{{ plan.address || '未设置地址' }}</span>
        </div>
      </div>
      <div class="plan-device">
        <van-icon name="cluster-o" />
        <span>{{ plan.deviceModel }}</span>
      </div>
    </div>
    <div v-if="plan.canActivate" class="plan-footer">
      <van-button size="small" type="primary" round @click.stop="$emit('activate')">
        获取激活码
      </van-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import dayjs from 'dayjs'
import type { FlightPlan } from '@/types'

interface Props {
  plan: FlightPlan
}

const props = defineProps<Props>()
defineEmits<{
  click: []
  activate: []
}>()

const statusType = computed(() => {
  const statusMap: Record<number, string> = {
    0: 'default',    // 草稿
    1: 'warning',    // 待审核
    2: 'success',    // 审核通过
    3: 'danger',     // 审核拒绝
    4: 'default',    // 已取消
    5: 'default',    // 已过期
    6: 'primary',    // 飞行中
    7: 'success',    // 已完成
  }
  return statusMap[props.plan.planStatus] || 'default'
})

const formatDateTime = (date: string) => {
  return dayjs(date).format('MM-DD HH:mm')
}
</script>

<style scoped lang="scss">
.plan-card {
  background: #f7f8fa;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 12px;

  .plan-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;

    .plan-no {
      font-size: 13px;
      color: #969799;
      font-family: monospace;
    }
  }

  .plan-body {
    .plan-info {
      margin-bottom: 8px;

      .info-item {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 14px;
        color: #323233;
        margin-bottom: 6px;

        .van-icon {
          color: #1989fa;
          font-size: 16px;
        }

        .address {
          overflow: hidden;
          text-overflow: ellipsis;
          white-space: nowrap;
          max-width: 240px;
        }
      }
    }

    .plan-device {
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 13px;
      color: #969799;
      padding-top: 8px;
      border-top: 1px solid #ebedf0;

      .van-icon {
        font-size: 14px;
      }
    }
  }

  .plan-footer {
    display: flex;
    justify-content: flex-end;
    margin-top: 12px;
    padding-top: 12px;
    border-top: 1px solid #ebedf0;
  }
}
</style>
