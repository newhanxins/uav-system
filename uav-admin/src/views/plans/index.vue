<template>
  <div class="plans-container">
    <!-- 搜索栏 -->
    <el-card class="search-card" shadow="never">
      <el-form :model="searchForm" inline>
        <el-form-item label="计划编号">
          <el-input v-model="searchForm.planNo" placeholder="请输入计划编号" clearable />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="全部" clearable>
            <el-option label="草稿" :value="0" />
            <el-option label="待审核" :value="1" />
            <el-option label="已通过" :value="2" />
            <el-option label="已拒绝" :value="3" />
            <el-option label="已取消" :value="4" />
          </el-select>
        </el-form-item>
        <el-form-item label="飞行时间">
          <el-date-picker
            v-model="dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>查询
          </el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 数据表格 -->
    <el-card shadow="never">
      <template #header>
        <div class="card-header">
          <span>飞行计划列表</span>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="planList"
        stripe
        border
      >
        <el-table-column prop="planNo" label="计划编号" width="140" />
        <el-table-column prop="userPhone" label="申请人" width="120">
          <template #default="{ row }">
            {{ maskPhone(row.userPhone) }}
          </template>
        </el-table-column>
        <el-table-column prop="deviceModel" label="设备型号" width="120" />
        <el-table-column prop="flightPurpose" label="飞行目的" show-overflow-tooltip />
        <el-table-column prop="planStatus" label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.planStatus)">
              {{ row.planStatusName }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="startTime" label="开始时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.startTime) }}
          </template>
        </el-table-column>
        <el-table-column prop="endTime" label="结束时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.endTime) }}
          </template>
        </el-table-column>
        <el-table-column prop="address" label="飞行区域" show-overflow-tooltip />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleView(row)">
              查看
            </el-button>
            <el-button
              v-if="row.planStatus === 1"
              type="primary"
              link
              size="small"
              @click="handleAudit(row)"
            >
              审核
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="pagination-container">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="size"
          :page-sizes="[10, 20, 50, 100]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </el-card>

    <!-- 审核对话框 -->
    <el-dialog v-model="auditDialogVisible" title="飞行计划审核" width="500px">
      <el-form :model="auditForm" label-width="80px">
        <el-form-item label="计划编号">
          <span>{{ currentPlan?.planNo }}</span>
        </el-form-item>
        <el-form-item label="飞行目的">
          <span>{{ currentPlan?.flightPurpose }}</span>
        </el-form-item>
        <el-form-item label="飞行时间">
          <span>{{ formatDate(currentPlan?.startTime || '') }} 至 {{ formatDate(currentPlan?.endTime || '') }}</span>
        </el-form-item>
        <el-form-item label="审核结果">
          <el-radio-group v-model="auditForm.auditResult">
            <el-radio :label="2">通过</el-radio>
            <el-radio :label="3">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审核备注">
          <el-input
            v-model="auditForm.auditRemark"
            type="textarea"
            rows="3"
            placeholder="请输入审核备注"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="auditDialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="auditLoading" @click="submitAudit">
          确认
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Search } from '@element-plus/icons-vue'
import { getPlanList, auditPlan } from '@/api/admin'
import type { FlightPlan, PageResult } from '@/types'
import dayjs from 'dayjs'

const loading = ref(false)
const planList = ref<FlightPlan[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)

const searchForm = reactive({
  planNo: '',
  status: undefined as number | undefined,
  startDate: '',
  endDate: '',
})

const dateRange = ref<string[]>([])

// 审核对话框
const auditDialogVisible = ref(false)
const auditLoading = ref(false)
const currentPlan = ref<FlightPlan | null>(null)
const auditForm = reactive({
  auditResult: 2,
  auditRemark: '',
})

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const maskPhone = (phone: string) => {
  return phone.replace(/(\d{3})\d{4}(\d{4})/, '$1****$2')
}

const getStatusType = (status: number) => {
  const typeMap: Record<number, string> = {
    0: 'info',
    1: 'warning',
    2: 'success',
    3: 'danger',
    4: 'info',
    5: 'info',
    6: 'primary',
    7: 'success',
  }
  return typeMap[status] || 'info'
}

const fetchData = async () => {
  loading.value = true
  try {
    const res: PageResult<FlightPlan> = await getPlanList({
      page: page.value,
      size: size.value,
      status: searchForm.status,
      startDate: dateRange.value[0],
      endDate: dateRange.value[1],
    })
    planList.value = res.list
    total.value = res.total
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  page.value = 1
  fetchData()
}

const handleReset = () => {
  searchForm.planNo = ''
  searchForm.status = undefined
  dateRange.value = []
  page.value = 1
  fetchData()
}

const handleSizeChange = (val: number) => {
  size.value = val
  fetchData()
}

const handleCurrentChange = (val: number) => {
  page.value = val
  fetchData()
}

const handleView = (row: FlightPlan) => {
  // 查看计划详情
}

const handleAudit = (row: FlightPlan) => {
  currentPlan.value = row
  auditForm.auditResult = 2
  auditForm.auditRemark = ''
  auditDialogVisible.value = true
}

const submitAudit = async () => {
  if (!currentPlan.value) return

  auditLoading.value = true
  try {
    await auditPlan({
      planId: currentPlan.value.planId,
      auditResult: auditForm.auditResult,
      auditRemark: auditForm.auditRemark,
    })
    ElMessage.success('审核成功')
    auditDialogVisible.value = false
    fetchData()
  } finally {
    auditLoading.value = false
  }
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
.plans-container {
  .search-card {
    margin-bottom: 20px;
  }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .pagination-container {
    display: flex;
    justify-content: flex-end;
    margin-top: 20px;
  }
}
</style>
