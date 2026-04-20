<template>
  <div class="plan-page">
    <van-nav-bar title="飞行计划" fixed placeholder />

    <!-- 状态筛选 -->
    <div class="filter-tabs">
      <van-tabs v-model:active="activeStatus" sticky offset-top="46" @change="onTabChange">
        <van-tab title="全部" :name="undefined" />
        <van-tab title="待审核" :name="1" />
        <van-tab title="已通过" :name="2" />
        <van-tab title="已拒绝" :name="3" />
        <van-tab title="已取消" :name="4" />
      </van-tabs>
    </div>

    <div class="plan-content">
      <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
        <van-list
          v-model:loading="flightStore.loading"
          :finished="flightStore.finished"
          finished-text="没有更多了"
          @load="onLoad"
        >
          <div v-if="flightStore.planList.length === 0 && !flightStore.loading" class="empty-state">
            <van-empty description="暂无飞行计划">
              <van-button round type="primary" size="small" to="/plan/create">
                创建飞行计划
              </van-button>
            </van-empty>
          </div>

          <plan-card
            v-for="plan in flightStore.planList"
            :key="plan.planId"
            :plan="plan"
            @click="goToDetail(plan)"
            @activate="goToActivation(plan)"
          />
        </van-list>
      </van-pull-refresh>
    </div>

    <!-- 添加按钮 -->
    <div class="add-btn">
      <van-button round type="primary" icon="plus" to="/plan/create">
        新建计划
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
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useFlightStore } from '@/stores/flight'
import PlanCard from '@/components/PlanCard.vue'
import type { FlightPlan } from '@/types'

const router = useRouter()
const flightStore = useFlightStore()

const activeTab = ref(2)
const activeStatus = ref<number | undefined>(undefined)
const refreshing = ref(false)

const onLoad = () => {
  flightStore.fetchPlans(false, { status: activeStatus.value })
}

const onRefresh = async () => {
  refreshing.value = true
  await flightStore.fetchPlans(true, { status: activeStatus.value })
  refreshing.value = false
}

const onTabChange = () => {
  flightStore.fetchPlans(true, { status: activeStatus.value })
}

const goToDetail = (plan: FlightPlan) => {
  router.push(`/plan/${plan.planId}`)
}

const goToActivation = (plan: FlightPlan) => {
  router.push(`/plan/${plan.planId}/activation`)
}

onMounted(() => {
  flightStore.fetchPlans(true)
})
</script>

<style scoped lang="scss">
.plan-page {
  min-height: 100vh;
  background: #f7f8fa;
  padding-bottom: 100px;
}

.filter-tabs {
  :deep(.van-tabs__wrap) {
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  }
}

.plan-content {
  padding: 12px;
}

.empty-state {
  padding: 64px 0;
}

.add-btn {
  position: fixed;
  bottom: 70px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 100;
}
</style>
