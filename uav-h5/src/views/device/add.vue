<template>
  <div class="device-add-page">
    <van-nav-bar title="添加设备" left-arrow @click-left="$router.back()" />

    <div class="form-container">
      <van-form @submit="onSubmit">
        <van-cell-group inset>
          <van-field
            v-model="form.snCode"
            name="snCode"
            label="SN码"
            placeholder="请输入设备SN码"
            maxlength="32"
            :rules="[{ required: true, message: '请输入SN码' }]"
          />

          <van-field
            v-model="form.productModel"
            name="productModel"
            label="产品型号"
            placeholder="请输入产品型号"
            :rules="[{ required: true, message: '请输入产品型号' }]"
          />

          <van-field
            v-model="form.productName"
            name="productName"
            label="产品名称"
            placeholder="请输入产品名称"
          />

          <van-field
            v-model="form.manufacturer"
            name="manufacturer"
            label="制造商"
            placeholder="请输入制造商"
          />

          <van-field
            v-model.number="form.weight"
            name="weight"
            label="重量(kg)"
            placeholder="请输入重量"
            type="number"
          />

          <van-field
            v-model="uavTypeText"
            name="uavType"
            label="无人机类型"
            placeholder="请选择类型"
            readonly
            :rules="[{ required: true, message: '请选择类型' }]"
            @click="showTypePicker = true"
          />

          <van-field
            v-model="uavCategoryText"
            name="uavCategory"
            label="类别"
            placeholder="请选择类别"
            readonly
            :rules="[{ required: true, message: '请选择类别' }]"
            @click="showCategoryPicker = true"
          />

          <van-field
            v-model.number="form.maxFlightHeight"
            name="maxFlightHeight"
            label="最大高度(m)"
            placeholder="默认120米"
            type="digit"
          />

          <van-field
            v-model="form.registrationNo"
            name="registrationNo"
            label="实名登记号"
            placeholder="请输入实名登记号"
          />
        </van-cell-group>

        <div class="tips">
          <van-icon name="info-o" />
          <span>SN码一般在无人机机身或包装盒上可以找到</span>
        </div>

        <div class="submit-btn">
          <van-button round block type="primary" native-type="submit" :loading="loading">
            添加设备
          </van-button>
        </div>
      </van-form>
    </div>

    <!-- 类型选择器 -->
    <van-popup v-model:show="showTypePicker" position="bottom">
      <van-picker
        :columns="uavTypeColumns"
        @confirm="onTypeConfirm"
        @cancel="showTypePicker = false"
      />
    </van-popup>

    <!-- 类别选择器 -->
    <van-popup v-model:show="showCategoryPicker" position="bottom">
      <van-picker
        :columns="uavCategoryColumns"
        @confirm="onCategoryConfirm"
        @cancel="showCategoryPicker = false"
      />
    </van-popup>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { useDeviceStore } from '@/stores/device'
import { UavType, UavCategory } from '@/types'

const router = useRouter()
const deviceStore = useDeviceStore()

const loading = ref(false)
const showTypePicker = ref(false)
const showCategoryPicker = ref(false)

const form = reactive({
  snCode: '',
  productModel: '',
  productName: '',
  manufacturer: '',
  weight: undefined as number | undefined,
  uavType: undefined as number | undefined,
  uavCategory: undefined as number | undefined,
  maxFlightHeight: 120,
  registrationNo: '',
})

const uavTypeColumns = [
  { text: '微型 (<250g)', value: UavType.MICRO },
  { text: '轻型 (250g-4kg)', value: UavType.LIGHT },
  { text: '小型 (4kg-15kg)', value: UavType.SMALL },
  { text: '中型 (15kg-116kg)', value: UavType.MEDIUM },
  { text: '大型 (>116kg)', value: UavType.LARGE },
]

const uavCategoryColumns = [
  { text: '多旋翼', value: UavCategory.MULTIROTOR },
  { text: '固定翼', value: UavCategory.FIXED_WING },
  { text: '直升机', value: UavCategory.HELICOPTER },
  { text: '其他', value: UavCategory.OTHER },
]

const uavTypeText = computed(() => {
  const item = uavTypeColumns.find((c) => c.value === form.uavType)
  return item?.text || ''
})

const uavCategoryText = computed(() => {
  const item = uavCategoryColumns.find((c) => c.value === form.uavCategory)
  return item?.text || ''
})

const onTypeConfirm = ({ selectedOptions }: { selectedOptions: Array<{ text: string; value: number }> }) => {
  form.uavType = selectedOptions[0].value
  showTypePicker.value = false
}

const onCategoryConfirm = ({ selectedOptions }: { selectedOptions: Array<{ text: string; value: number }> }) => {
  form.uavCategory = selectedOptions[0].value
  showCategoryPicker.value = false
}

const onSubmit = async () => {
  if (!form.uavType || !form.uavCategory) {
    showToast('请完整填写信息')
    return
  }

  loading.value = true
  try {
    await deviceStore.createDevice({
      snCode: form.snCode,
      productModel: form.productModel,
      productName: form.productName || undefined,
      manufacturer: form.manufacturer || undefined,
      weight: form.weight,
      uavType: form.uavType,
      uavCategory: form.uavCategory,
      maxFlightHeight: form.maxFlightHeight,
      registrationNo: form.registrationNo || undefined,
    })

    showToast('添加成功')
    router.back()
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.device-add-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.form-container {
  padding: 16px 0;
}

.tips {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 16px 32px;
  padding: 12px;
  background: #e6f7ff;
  border-radius: 8px;
  font-size: 13px;
  color: #096dd9;

  .van-icon {
    font-size: 16px;
  }
}

.submit-btn {
  margin: 24px 32px;
}
</style>
