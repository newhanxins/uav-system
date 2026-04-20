<template>
  <div class="home-page">
    <!-- 顶部用户信息 -->
    <div class="user-header">
      <div class="user-info">
        <van-image
          round
          width="56"
          height="56"
          :src="userStore.userInfo?.avatar || defaultAvatar"
        />
        <div class="user-meta">
          <h3 class="nickname">{{ userStore.userInfo?.nickname || '飞手' }}</h3>
          <p class="phone">{{ maskPhone(userStore.userInfo?.phone) }}</p>
        </div>
      </div>
      <div class="realname-badge" :class="{ verified: userStore.hasRealName }">
        <van-icon :name="userStore.hasRealName ? 'certificate' : 'warning-o'" />
        {{ userStore.hasRealName ? '已实名' : '未实名' }}
      </div>
    </div>

    <!-- 快捷入口 -->
    <div class="quick-actions">
      <van-grid :column-num="4" :border="false">
        <van-grid-item to="/plan/create">
          <template #icon>
            <div class="action-icon bg-blue">
              <van-icon name="add-o" size="24" />
            </div>
          </template>
          <template #text>
            <span class="action-text">申请飞行</span>
          </template>
        </van-grid-item>
        <van-grid-item to="/device/add">
          <template #icon>
            <div class="action-icon bg-green">
              <van-icon name="add-o" size="24" />
            </div>
          </template>
          <template #text>
            <span class="action-text">添加设备</span>
          </template>
        </van-grid-item>
        <van-grid-item to="/plan">
          <template #icon>
            <div class="action-icon bg-orange">
              <van-icon name="records-o" size="24" />
            </div>
          </template>
          <template #text>
            <span class="action-text">飞行记录</span>
          </template>
        </van-grid-item>
        <van-grid-item to="/profile">
          <template #icon>
            <div class="action-icon bg-purple">
              <van-icon name="user-o" size="24" />
            </div>
          </template>
          <template #text>
            <span class="action-text">个人中心</span>
          </template>
        </van-grid-item>
      </van-grid>
    </div>

    <!-- 统计卡片 -->
    <div class="stats-cards">
      <div class="stats-card">
        <div class="stats-value">{{ stats.deviceCount }}</div>
        <div class="stats-label">我的设备</div>
      </div>
      <div class="stats-card">
        <div class="stats-value">{{ stats.planCount }}</div>
        <div class="stats-label">飞行计划</div>
      </div>
      <div class="stats-card">
        <div class="stats-value">{{ stats.pendingCount }}</div>
        <div class="stats-label">待审核</div>
      </div>
    </div>

    <!-- 最近飞行计划 -->
    <div class="recent-plans">
      <div class="section-header">
        <h3>最近飞行计划</h3>
        <router-link to="/plan">查看全部</router-link>
      </div>

      <van-pull-refresh v-model="refreshing" @refresh="onRefresh">
        <van-list
          v-model:loading="flightStore.loading"
          :finished="flightStore.finished"
          finished-text="没有更多了"
          @load="onLoad"
        >
          <div v-if="flightStore.planList.length === 0 && !flightStore.loading" class="empty-state">
            <van-empty description="暂无飞行计划" />
            <van-button round type="primary" size="small" to="/plan/create">
              创建飞行计划
            </van-button>
          </div>

          <plan-card
            v-for="plan in flightStore.planList.slice(0, 5)"
            :key="plan.planId"
            :plan="plan"
            @click="goToDetail(plan)"
          />
        </van-list>
      </van-pull-refresh>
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
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useFlightStore } from '@/stores/flight'
import { useDeviceStore } from '@/stores/device'
import PlanCard from '@/components/PlanCard.vue'
import type { FlightPlan } from '@/types'

const router = useRouter()
const userStore = useUserStore()
const flightStore = useFlightStore()
const deviceStore = useDeviceStore()

const activeTab = ref(0)
const refreshing = ref(false)
const defaultAvatar = 'https://img.yzcdn.cn/vant/cat.jpeg'

const stats = computed(() => ({
  deviceCount: deviceStore.total,
  planCount: flightStore.total,
  pendingCount: flightStore.planList.filter((p) => p.planStatus === 1).length,
}))

const maskPhone = (phone?: string) => {
  if (!phone) return ''
  return phone.replace(/(\d{3})\d{4}(\d{4})/, '$1****$2')
}

const onLoad = () => {
  flightStore.fetchPlans()
}

const onRefresh = async () => {
  refreshing.value = true
  await Promise.all([
    flightStore.fetchPlans(true),
    deviceStore.fetchDevices(true),
  ])
  refreshing.value = false
}

const goToDetail = (plan: FlightPlan) => {
  router.push(`/plan/${plan.planId}`)
}

onMounted(() => {
  flightStore.fetchPlans(true)
  deviceStore.fetchDevices(true)
})
</script>

<style scoped lang="scss">
.home-page {
  min-height: 100vh;
  background: #f7f8fa;
  padding-bottom: 60px;
}

.user-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 24px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;

  .user-info {
    display: flex;
    align-items: center;
    gap: 12px;

    .user-meta {
      color: #fff;

      .nickname {
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 4px;
      }

      .phone {
        font-size: 13px;
        opacity: 0.9;
      }
    }
  }

  .realname-badge {
    display: flex;
    align-items: center;
    gap: 4px;
    padding: 4px 12px;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 12px;
    color: #fff;
    font-size: 12px;

    &.verified {
      background: rgba(255, 255, 255, 0.3);
    }
  }
}

.quick-actions {
  background: #fff;
  padding: 16px 0;
  margin-bottom: 12px;

  .action-icon {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    margin-bottom: 8px;

    &.bg-blue {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    &.bg-green {
      background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    }

    &.bg-orange {
      background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }

    &.bg-purple {
      background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
  }

  .action-text {
    font-size: 12px;
    color: #323233;
  }
}

.stats-cards {
  display: flex;
  gap: 12px;
  padding: 0 16px;
  margin-bottom: 12px;

  .stats-card {
    flex: 1;
    background: #fff;
    border-radius: 12px;
    padding: 16px;
    text-align: center;

    .stats-value {
      font-size: 24px;
      font-weight: 600;
      color: #323233;
      margin-bottom: 4px;
    }

    .stats-label {
      font-size: 12px;
      color: #969799;
    }
  }
}

.recent-plans {
  background: #fff;
  padding: 16px;

  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;

    h3 {
      font-size: 16px;
      font-weight: 600;
    }

    a {
      font-size: 13px;
      color: #1989fa;
    }
  }

  .empty-state {
    text-align: center;
    padding: 32px 0;

    .van-button {
      margin-top: 16px;
    }
  }
}
</style>
