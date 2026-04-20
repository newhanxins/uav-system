<template>
  <div class="plan-detail-page">
    <van-nav-bar title="计划详情" left-arrow @click-left="$router.back()" />

    <div v-if="plan" class="plan-content">
      <!-- 状态卡片 -->
      <div class="status-card" :class="`status-${plan.planStatus}`">
        <div class="status-icon">
          <van-icon :name="statusIcon" size="32" />
        </div>
        <div class="status-info">
          <h3>{{ plan.planStatusName }}</h3>
          <p>{{ statusDesc }}</p>
        </div>
      </div>

      <!-- 基本信息 -->
      <van-cell-group inset title="基本信息">
        <van-cell title="计划编号" :value="plan.planNo" />
        <van-cell title="飞行目的" :value="plan.flightPurpose" />
        <van-cell title="无人机型号" :value="plan.deviceModel" />
        <van-cell title="创建时间" :value="formatDate(plan.createTime)" />
      </van-cell-group>

      <!-- 飞行时间 -->
      <van-cell-group inset title="飞行时间">
        <van-cell title="开始时间" :value="formatDateTime(plan.startTime)" />
        <van-cell title="结束时间" :value="formatDateTime(plan.endTime)" />
      </van-cell-group>

      <!-- 飞行参数 -->
      <van-cell-group inset title="飞行参数">
        <van-cell title="最大高度" :value="`${plan.maxHeight} m`" />
        <van-cell title="飞行速度" :value="plan.flightSpeed ? `${plan.flightSpeed} m/s` : '-'" />
      </van-cell-group>

      <!-- 飞行区域 -->
      <van-cell-group inset title="飞行区域">
        <van-cell title="地址" :value="plan.address || '未设置'" />
      </van-cell-group>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <template v-if="plan.planStatus === 0">
          <van-button round block type="primary" @click="onSubmit">
            提交审核
          </van-button>
        </template>

        <template v-if="plan.planStatus === 2 && plan.canActivate">
          <van-button round block type="primary" @click="goToActivation">
            获取激活码
          </van-button>
        </template>

        <template v-if="[0, 1, 2].includes(plan.planStatus)">
          <van-button round block type="danger" plain @click="onCancel">
            取消计划
          </van-button>
        </template>
      </div>
    </div>

    <van-skeleton v-else title :row="15" />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { showToast, showConfirmDialog } from 'vant'
import dayjs from 'dayjs'
import { getFlightPlanDetail, submitFlightPlan, cancelFlightPlan } from '@/api/flight'
import type { FlightPlan } from '@/types'

const route = useRoute()
const router = useRouter()
const plan = ref<FlightPlan | null>(null)

const statusIcon = computed(() => {
  const iconMap: Record<number, string> = {
    0: 'edit',
    1: 'clock-o',
    2: 'passed',
    3: 'close',
    4: 'revoke',
    5: 'clock-o',
    6: 'guide-o',
    7: 'success',
  }
  return iconMap[plan.value?.planStatus || 0]
})

const statusDesc = computed(() => {
  const descMap: Record<number, string> = {
    0: '计划已保存，请提交审核',
    1: '计划正在审核中，请耐心等待',
    2: '计划审核通过，可以获取激活码',
    3: '计划审核未通过，请重新申请',
    4: '计划已取消',
    5: '计划已过期',
    6: '飞行进行中',
    7: '飞行已完成',
  }
  return descMap[plan.value?.planStatus || 0]
})

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD')
}

const formatDateTime = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const onSubmit = async () => {
  if (!plan.value) return
  try {
    await submitFlightPlan(plan.value.planId)
    showToast('提交成功')
    // 刷新数据
    plan.value = await getFlightPlanDetail(plan.value.planId)
  } catch (error) {
    // 错误已在拦截器处理
  }
}

const onCancel = async () => {
  if (!plan.value) return
  try {
    await showConfirmDialog({
      title: '确认取消',
      message: '确定要取消这个飞行计划吗？',
    })

    await cancelFlightPlan(plan.value.planId)
    showToast('取消成功')
    // 刷新数据
    plan.value = await getFlightPlanDetail(plan.value.planId)
  } catch {
    // 取消操作
  }
}

const goToActivation = () => {
  if (!plan.value) return
  router.push(`/plan/${plan.value.planId}/activation`)
}

onMounted(async () => {
  const planId = route.params.id as string
  try {
    plan.value = await getFlightPlanDetail(planId)
  } catch (error) {
    // 错误已在拦截器处理
  }
})
</script>

<style scoped lang="scss">
.plan-detail-page {
  min-height: 100vh;
  background: #f7f8fa;
  padding-bottom: 24px;
}

.plan-content {
  padding: 16px;
}

.status-card {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px;
  border-radius: 12px;
  margin-bottom: 16px;

  &.status-0 {
    background: #e6f7ff;
    color: #096dd9;
  }

  &.status-1 {
    background: #fff7e6;
    color: #d46b08;
  }

  &.status-2 {
    background: #f6ffed;
    color: #389e0d;
  }

  &.status-3, &.status-4 {
    background: #fff1f0;
    color: #cf1322;
  }

  .status-icon {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.5);
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .status-info {
    h3 {
      font-size: 18px;
      font-weight: 600;
      margin-bottom: 4px;
    }

    p {
      font-size: 13px;
      opacity: 0.8;
    }
  }
}

.action-buttons {
  margin: 24px 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
</style>
