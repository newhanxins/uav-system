<template>
  <div class="dashboard-container">
    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stat-cards">
      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-icon user">
            <el-icon size="32"><User /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ statistics?.userStats.total || 0 }}</div>
            <div class="stat-label">总用户数</div>
          </div>
          <div class="stat-trend">
            <span>今日新增 +{{ statistics?.userStats.todayNew || 0 }}</span>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-icon device">
            <el-icon size="32"><SetUp /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ statistics?.deviceStats.total || 0 }}</div>
            <div class="stat-label">设备总数</div>
          </div>
          <div class="stat-trend">
            <span>今日新增 +{{ statistics?.deviceStats.todayNew || 0 }}</span>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-icon plan">
            <el-icon size="32"><MapLocation /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ statistics?.planStats.total || 0 }}</div>
            <div class="stat-label">飞行计划</div>
          </div>
          <div class="stat-trend">
            <span>待审核 {{ statistics?.planStats.pending || 0 }}</span>
          </div>
        </el-card>
      </el-col>

      <el-col :span="6">
        <el-card class="stat-card" shadow="hover">
          <div class="stat-icon flight">
            <el-icon size="32"><Promotion /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ statistics?.flightStats.todayFlights || 0 }}</div>
            <div class="stat-label">今日飞行</div>
          </div>
          <div class="stat-trend">
            <span>{{ formatDuration(statistics?.flightStats.todayDuration || 0) }}</span>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 图表区域 -->
    <el-row :gutter="20" class="chart-row">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>用户增长趋势</span>
            </div>
          </template>
          <v-chart class="chart" :option="userChartOption" autoresize />
        </el-card>
      </el-col>

      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>飞行计划状态分布</span>
            </div>
          </template>
          <v-chart class="chart" :option="planChartOption" autoresize />
        </el-card>
      </el-col>
    </el-row>

    <!-- 待办事项 -->
    <el-row :gutter="20" class="todo-row">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>待审核实名认证</span>
              <el-button type="primary" link @click="$router.push('/users')">
                查看全部
              </el-button>
            </div>
          </template>
          <el-table :data="pendingRealNameList" style="width: 100%">
            <el-table-column prop="realName" label="姓名" width="100" />
            <el-table-column prop="idCard" label="身份证号" show-overflow-tooltip>
              <template #default="{ row }">
                {{ maskIdCard(row.idCard) }}
              </template>
            </el-table-column>
            <el-table-column prop="submitTime" label="提交时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.submitTime) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" link size="small" @click="handleAudit(row)">
                  审核
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>

      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>待审核飞行计划</span>
              <el-button type="primary" link @click="$router.push('/plans')">
                查看全部
              </el-button>
            </div>
          </template>
          <el-table :data="pendingPlanList" style="width: 100%">
            <el-table-column prop="planNo" label="计划编号" width="140" />
            <el-table-column prop="flightPurpose" label="飞行目的" show-overflow-tooltip />
            <el-table-column prop="startTime" label="开始时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.startTime) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" link size="small" @click="handlePlanAudit(row)">
                  审核
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, PieChart } from 'echarts/charts'
import {
  GridComponent,
  TooltipComponent,
  LegendComponent,
  TitleComponent,
} from 'echarts/components'
import VChart from 'vue-echarts'
import { User, SetUp, MapLocation, Promotion } from '@element-plus/icons-vue'
import { getStatistics } from '@/api/admin'
import type { StatisticsOverview, RealNameInfo, FlightPlan } from '@/types'
import dayjs from 'dayjs'

use([
  CanvasRenderer,
  LineChart,
  PieChart,
  GridComponent,
  TooltipComponent,
  LegendComponent,
  TitleComponent,
])

const statistics = ref<StatisticsOverview | null>(null)
const pendingRealNameList = ref<RealNameInfo[]>([])
const pendingPlanList = ref<FlightPlan[]>([])

const formatDuration = (seconds: number) => {
  const hours = Math.floor(seconds / 3600)
  const minutes = Math.floor((seconds % 3600) / 60)
  return `${hours}小时${minutes}分钟`
}

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const maskIdCard = (idCard: string) => {
  return idCard.replace(/(\d{4})\d{10}(\d{4})/, '$1**********$2')
}

// 用户增长趋势图
const userChartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
  },
  xAxis: {
    type: 'category',
    data: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
  },
  yAxis: {
    type: 'value',
  },
  series: [
    {
      data: [120, 132, 101, 134, 90, 230, 210],
      type: 'line',
      smooth: true,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            { offset: 0, color: 'rgba(64, 158, 255, 0.3)' },
            { offset: 1, color: 'rgba(64, 158, 255, 0.05)' },
          ],
        },
      },
      itemStyle: {
        color: '#409EFF',
      },
    },
  ],
}))

// 飞行计划状态分布图
const planChartOption = computed(() => ({
  tooltip: {
    trigger: 'item',
  },
  legend: {
    orient: 'vertical',
    right: 10,
    top: 'center',
  },
  series: [
    {
      type: 'pie',
      radius: ['40%', '70%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 10,
        borderColor: '#fff',
        borderWidth: 2,
      },
      label: {
        show: false,
      },
      data: [
        { value: statistics.value?.planStats.pending || 0, name: '待审核' },
        { value: statistics.value?.planStats.approved || 0, name: '已通过' },
        { value: statistics.value?.planStats.rejected || 0, name: '已拒绝' },
        { value: statistics.value?.planStats.cancelled || 0, name: '已取消' },
      ],
    },
  ],
}))

const handleAudit = (row: RealNameInfo) => {
  // 跳转到用户管理页面
}

const handlePlanAudit = (row: FlightPlan) => {
  // 跳转到飞行计划页面
}

onMounted(async () => {
  try {
    statistics.value = await getStatistics()
  } catch (error) {
    // 错误已在拦截器处理
  }
})
</script>

<style scoped lang="scss">
.dashboard-container {
  .stat-cards {
    margin-bottom: 20px;

    .stat-card {
      position: relative;
      overflow: hidden;

      .stat-icon {
        position: absolute;
        right: 20px;
        top: 20px;
        width: 64px;
        height: 64px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #fff;

        &.user {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        &.device {
          background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        }

        &.plan {
          background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }

        &.flight {
          background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        }
      }

      .stat-info {
        padding-right: 80px;

        .stat-value {
          font-size: 28px;
          font-weight: 600;
          color: #303133;
          margin-bottom: 8px;
        }

        .stat-label {
          font-size: 14px;
          color: #909399;
        }
      }

      .stat-trend {
        margin-top: 12px;
        padding-top: 12px;
        border-top: 1px solid #ebeef5;
        font-size: 13px;
        color: #67c23a;
      }
    }
  }

  .chart-row {
    margin-bottom: 20px;

    .chart {
      height: 300px;
    }
  }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
</style>
