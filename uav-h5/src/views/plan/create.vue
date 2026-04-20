<template>
  <div class="plan-create-page">
    <van-nav-bar title="创建飞行计划" left-arrow @click-left="$router.back()" />

    <div class="form-container">
      <van-form @submit="onSubmit">
        <van-cell-group inset title="基本信息">
          <van-field
            v-model="deviceText"
            name="deviceId"
            label="选择无人机"
            placeholder="请选择无人机"
            readonly
            :rules="[{ required: true, message: '请选择无人机' }]"
            @click="showDevicePicker = true"
          />

          <van-field
            v-model="form.flightPurpose"
            name="flightPurpose"
            label="飞行目的"
            placeholder="请输入飞行目的"
            :rules="[{ required: true, message: '请输入飞行目的' }]"
          />

          <van-field
            v-model="flightTypeText"
            name="flightType"
            label="飞行类型"
            placeholder="请选择飞行类型"
            readonly
            :rules="[{ required: true, message: '请选择飞行类型' }]"
            @click="showFlightTypePicker = true"
          />
        </van-cell-group>

        <van-cell-group inset title="飞行时间">
          <van-field
            v-model="startTimeText"
            name="startTime"
            label="开始时间"
            placeholder="请选择开始时间"
            readonly
            :rules="[{ required: true, message: '请选择开始时间' }]"
            @click="showStartTimePicker = true"
          />

          <van-field
            v-model="endTimeText"
            name="endTime"
            label="结束时间"
            placeholder="请选择结束时间"
            readonly
            :rules="[{ required: true, message: '请选择结束时间' }]"
            @click="showEndTimePicker = true"
          />
        </van-cell-group>

        <van-cell-group inset title="飞行参数">
          <van-field
            v-model.number="form.maxHeight"
            name="maxHeight"
            label="最大高度(m)"
            placeholder="默认120米"
            type="digit"
            :rules="[{ required: true, message: '请输入最大高度' }]"
          />

          <van-field
            v-model.number="form.flightSpeed"
            name="flightSpeed"
            label="飞行速度(m/s)"
            placeholder="请输入飞行速度"
            type="number"
          />
        </van-cell-group>

        <van-cell-group inset title="飞行区域">
          <van-field
            v-model="form.address"
            name="address"
            label="地址描述"
            placeholder="请输入地址描述"
          />
          <div class="map-placeholder">
            <van-icon name="location-o" size="48" color="#1989fa" />
            <p>地图选点功能（需接入地图SDK）</p>
            <p class="sub">点击选择飞行区域</p>
          </div>
        </van-cell-group>

        <div class="submit-btn">
          <van-button round block type="primary" native-type="submit" :loading="loading">
            创建计划
          </van-button>
        </div>
      </van-form>
    </div>

    <!-- 设备选择器 -->
    <van-popup v-model:show="showDevicePicker" position="bottom">
      <van-picker
        :columns="deviceColumns"
        @confirm="onDeviceConfirm"
        @cancel="showDevicePicker = false"
      />
    </van-popup>

    <!-- 飞行类型选择器 -->
    <van-popup v-model:show="showFlightTypePicker" position="bottom">
      <van-picker
        :columns="flightTypeColumns"
        @confirm="onFlightTypeConfirm"
        @cancel="showFlightTypePicker = false"
      />
    </van-popup>

    <!-- 时间选择器 -->
    <van-popup v-model:show="showStartTimePicker" position="bottom">
      <van-datetime-picker
        v-model="startTime"
        type="datetime"
        title="选择开始时间"
        :min-date="minDate"
        :max-date="maxDate"
        @confirm="onStartTimeConfirm"
        @cancel="showStartTimePicker = false"
      />
    </van-popup>

    <van-popup v-model:show="showEndTimePicker" position="bottom">
      <van-datetime-picker
        v-model="endTime"
        type="datetime"
        title="选择结束时间"
        :min-date="minDate"
        :max-date="maxDate"
        @confirm="onEndTimeConfirm"
        @cancel="showEndTimePicker = false"
      />
    </van-popup>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import dayjs from 'dayjs'
import { useFlightStore } from '@/stores/flight'
import { useDeviceStore } from '@/stores/device'
import { FlightType } from '@/types'

const router = useRouter()
const flightStore = useFlightStore()
const deviceStore = useDeviceStore()

const loading = ref(false)
const showDevicePicker = ref(false)
const showFlightTypePicker = ref(false)
const showStartTimePicker = ref(false)
const showEndTimePicker = ref(false)

const minDate = new Date()
const maxDate = dayjs().add(30, 'day').toDate()

const form = reactive({
  deviceId: '',
  flightPurpose: '',
  flightType: undefined as number | undefined,
  startTime: '',
  endTime: '',
  maxHeight: 120,
  flightSpeed: undefined as number | undefined,
  address: '',
})

const startTime = ref(new Date())
const endTime = ref(dayjs().add(2, 'hour').toDate())

const deviceColumns = ref<Array<{ text: string; value: string }>>([])

const flightTypeColumns = [
  { text: '测试', value: FlightType.TEST },
  { text: '作业', value: FlightType.OPERATION },
  { text: '培训', value: FlightType.TRAINING },
  { text: '娱乐', value: FlightType.ENTERTAINMENT },
  { text: '其他', value: FlightType.OTHER },
]

const deviceText = computed(() => {
  const item = deviceColumns.value.find((c) => c.value === form.deviceId)
  return item?.text || ''
})

const flightTypeText = computed(() => {
  const item = flightTypeColumns.find((c) => c.value === form.flightType)
  return item?.text || ''
})

const startTimeText = computed(() => {
  return form.startTime ? dayjs(form.startTime).format('YYYY-MM-DD HH:mm') : ''
})

const endTimeText = computed(() => {
  return form.endTime ? dayjs(form.endTime).format('YYYY-MM-DD HH:mm') : ''
})

const onDeviceConfirm = ({ selectedOptions }: { selectedOptions: Array<{ text: string; value: string }> }) => {
  form.deviceId = selectedOptions[0].value
  showDevicePicker.value = false
}

const onFlightTypeConfirm = ({ selectedOptions }: { selectedOptions: Array<{ text: string; value: number }> }) => {
  form.flightType = selectedOptions[0].value
  showFlightTypePicker.value = false
}

const onStartTimeConfirm = () => {
  form.startTime = dayjs(startTime.value).format('YYYY-MM-DDTHH:mm:ss')
  showStartTimePicker.value = false
}

const onEndTimeConfirm = () => {
  form.endTime = dayjs(endTime.value).format('YYYY-MM-DDTHH:mm:ss')
  showEndTimePicker.value = false
}

const onSubmit = async () => {
  if (!form.deviceId || !form.flightType) {
    showToast('请完整填写信息')
    return
  }

  if (!form.startTime || !form.endTime) {
    showToast('请选择飞行时间')
    return
  }

  if (dayjs(form.endTime).isBefore(form.startTime)) {
    showToast('结束时间不能早于开始时间')
    return
  }

  loading.value = true
  try {
    // 模拟飞行区域数据（实际应通过地图选择）
    const mockFlightArea = {
      type: 'Polygon' as const,
      coordinates: [
        [
          [116.397428, 39.90923],
          [116.397428, 39.91923],
          [116.407428, 39.91923],
          [116.407428, 39.90923],
          [116.397428, 39.90923],
        ],
      ],
    }

    const mockCenter = {
      type: 'Point' as const,
      coordinates: [116.402428, 39.91423],
    }

    await flightStore.createPlan({
      deviceId: form.deviceId,
      flightPurpose: form.flightPurpose,
      flightType: form.flightType,
      startTime: form.startTime,
      endTime: form.endTime,
      maxHeight: form.maxHeight,
      flightSpeed: form.flightSpeed,
      flightArea: mockFlightArea,
      center: mockCenter,
      address: form.address,
    })

    showToast('创建成功')
    router.replace('/plan')
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  await deviceStore.fetchDevices(true)
  deviceColumns.value = deviceStore.deviceList.map((d) => ({
    text: `${d.productModel} (${d.snCode})`,
    value: d.deviceId,
  }))
})
</script>

<style scoped lang="scss">
.plan-create-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.form-container {
  padding: 16px 0;

  :deep(.van-cell-group__title) {
    font-size: 14px;
    font-weight: 600;
    color: #323233;
    padding: 16px 32px 8px;
  }
}

.map-placeholder {
  margin: 16px 32px;
  padding: 48px;
  background: #f7f8fa;
  border-radius: 12px;
  text-align: center;
  border: 2px dashed #dcdee0;

  p {
    margin-top: 12px;
    font-size: 14px;
    color: #323233;

    &.sub {
      font-size: 12px;
      color: #969799;
      margin-top: 4px;
    }
  }
}

.submit-btn {
  margin: 24px 32px;
}
</style>
