<template>
  <div class="devices-container">
    <!-- 搜索栏 -->
    <el-card class="search-card" shadow="never">
      <el-form :model="searchForm" inline>
        <el-form-item label="SN码">
          <el-input v-model="searchForm.snCode" placeholder="请输入SN码" clearable />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="全部" clearable>
            <el-option label="正常" :value="1" />
            <el-option label="禁用" :value="0" />
          </el-select>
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
          <span>设备列表</span>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="deviceList"
        stripe
        border
      >
        <el-table-column prop="deviceNo" label="设备编号" width="140" />
        <el-table-column prop="snCode" label="SN码" width="140" />
        <el-table-column prop="productModel" label="产品型号" width="120" />
        <el-table-column prop="productName" label="产品名称" show-overflow-tooltip />
        <el-table-column prop="manufacturer" label="制造商" width="100" />
        <el-table-column prop="uavTypeName" label="类型" width="100" />
        <el-table-column prop="weight" label="重量" width="80">
          <template #default="{ row }">
            {{ row.weight ? `${row.weight}kg` : '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="registrationNo" label="登记号" width="140">
          <template #default="{ row }">
            {{ row.registrationNo || '未绑定' }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'">
              {{ row.status === 1 ? '正常' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.createTime) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleView(row)">
              查看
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
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search } from '@element-plus/icons-vue'
import { getDeviceList } from '@/api/admin'
import type { Device, PageResult } from '@/types'
import dayjs from 'dayjs'

const loading = ref(false)
const deviceList = ref<Device[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)

const searchForm = reactive({
  snCode: '',
  status: undefined as number | undefined,
})

const formatDate = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const fetchData = async () => {
  loading.value = true
  try {
    const res: PageResult<Device> = await getDeviceList({
      page: page.value,
      size: size.value,
      snCode: searchForm.snCode,
      status: searchForm.status,
    })
    deviceList.value = res.list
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
  searchForm.snCode = ''
  searchForm.status = undefined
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

const handleView = (row: Device) => {
  // 查看设备详情
}

const handleToggleStatus = async (row: Device) => {
  const action = row.status === 1 ? '禁用' : '启用'
  try {
    await ElMessageBox.confirm(`确定要${action}该设备吗？`, '提示', {
      type: 'warning',
    })
    ElMessage.success(`${action}成功`)
    fetchData()
  } catch {
    // 取消
  }
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
.devices-container {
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
