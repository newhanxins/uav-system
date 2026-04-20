<template>
  <div class="users-container">
    <!-- 搜索栏 -->
    <el-card class="search-card" shadow="never">
      <el-form :model="searchForm" inline>
        <el-form-item label="手机号">
          <el-input v-model="searchForm.phone" placeholder="请输入手机号" clearable />
        </el-form-item>
        <el-form-item label="实名状态">
          <el-select v-model="searchForm.realNameStatus" placeholder="全部" clearable>
            <el-option label="未认证" :value="0" />
            <el-option label="审核中" :value="1" />
            <el-option label="已认证" :value="2" />
            <el-option label="已拒绝" :value="3" />
          </el-select>
        </el-form-item>
        <el-form-item label="注册时间">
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
          <span>用户列表</span>
          <el-button type="primary" @click="handleExport">
            <el-icon><Download /></el-icon>导出
          </el-button>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="userList"
        stripe
        border
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="userNo" label="用户编号" width="140" />
        <el-table-column prop="phone" label="手机号" width="120">
          <template #default="{ row }">
            {{ maskPhone(row.phone) }}
          </template>
        </el-table-column>
        <el-table-column prop="nickname" label="昵称" width="120" />
        <el-table-column prop="userType" label="用户类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.userType === 2 ? 'primary' : 'info'">
              {{ row.userType === 2 ? '企业' : '个人' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="realNameStatus" label="实名状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getRealNameStatusType(row.realNameStatus)">
              {{ getRealNameStatusText(row.realNameStatus) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'">
              {{ row.status === 1 ? '正常' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="注册时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.createTime) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleView(row)">
              查看
            </el-button>
            <el-button
              v-if="row.realNameStatus === 1"
              type="primary"
              link
              size="small"
              @click="handleAudit(row)"
            >
              审核
            </el-button>
            <el-button
              :type="row.status === 1 ? 'danger' : 'success'"
              link
              size="small"
              @click="handleToggleStatus(row)"
            >
              {{ row.status === 1 ? '禁用' : '启用' }}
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
    <el-dialog v-model="auditDialogVisible" title="实名认证审核" width="500px">
      <el-form :model="auditForm" label-width="80px">
        <el-form-item label="用户编号">
          <span>{{ currentUser?.userNo }}</span>
        </el-form-item>
        <el-form-item label="手机号">
          <span>{{ currentUser?.phone }}</span>
        </el-form-item>
        <el-form-item label="审核结果">
          <el-radio-group v-model="auditForm.auditResult">
            <el-radio :label="2">通过</el-radio>
            <el-radio :label="3">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item v-if="auditForm.auditResult === 3" label="拒绝原因">
          <el-input
            v-model="auditForm.rejectReason"
            type="textarea"
            rows="3"
            placeholder="请输入拒绝原因"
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
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Download } from '@element-plus/icons-vue'
import { getUserList, auditRealName } from '@/api/admin'
import type { UserInfo, PageResult } from '@/types'
import dayjs from 'dayjs'

const loading = ref(false)
const userList = ref<UserInfo[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)
const selectedUsers = ref<UserInfo[]>([])

const searchForm = reactive({
  phone: '',
  realNameStatus: undefined as number | undefined,
  startDate: '',
  endDate: '',
})

const dateRange = ref<string[]>([])

// 审核对话框
const auditDialogVisible = ref(false)
const auditLoading = ref(false)
const currentUser = ref<UserInfo | null>(null)
const auditForm = reactive({
  auditResult: 2,
  rejectReason: '',
})

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const maskPhone = (phone: string) => {
  return phone.replace(/(\d{3})\d{4}(\d{4})/, '$1****$2')
}

const getRealNameStatusType = (status: number) => {
  const typeMap: Record<number, string> = {
    0: 'info',
    1: 'warning',
    2: 'success',
    3: 'danger',
  }
  return typeMap[status] || 'info'
}

const getRealNameStatusText = (status: number) => {
  const textMap: Record<number, string> = {
    0: '未认证',
    1: '审核中',
    2: '已认证',
    3: '已拒绝',
  }
  return textMap[status] || '未知'
}

const fetchData = async () => {
  loading.value = true
  try {
    const res: PageResult<UserInfo> = await getUserList({
      page: page.value,
      size: size.value,
      phone: searchForm.phone,
      realNameStatus: searchForm.realNameStatus,
      startDate: dateRange.value[0],
      endDate: dateRange.value[1],
    })
    userList.value = res.list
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
  searchForm.phone = ''
  searchForm.realNameStatus = undefined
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

const handleSelectionChange = (val: UserInfo[]) => {
  selectedUsers.value = val
}

const handleView = (row: UserInfo) => {
  // 查看用户详情
}

const handleAudit = (row: UserInfo) => {
  currentUser.value = row
  auditForm.auditResult = 2
  auditForm.rejectReason = ''
  auditDialogVisible.value = true
}

const submitAudit = async () => {
  if (!currentUser.value) return

  if (auditForm.auditResult === 3 && !auditForm.rejectReason) {
    ElMessage.warning('请输入拒绝原因')
    return
  }

  auditLoading.value = true
  try {
    await auditRealName({
      userId: currentUser.value.userId,
      auditResult: auditForm.auditResult,
      rejectReason: auditForm.rejectReason,
    })
    ElMessage.success('审核成功')
    auditDialogVisible.value = false
    fetchData()
  } finally {
    auditLoading.value = false
  }
}

const handleToggleStatus = async (row: UserInfo) => {
  const action = row.status === 1 ? '禁用' : '启用'
  try {
    await ElMessageBox.confirm(`确定要${action}该用户吗？`, '提示', {
      type: 'warning',
    })
    // 调用API
    ElMessage.success(`${action}成功`)
    fetchData()
  } catch {
    // 取消
  }
}

const handleExport = () => {
  ElMessage.success('导出成功')
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
.users-container {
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
