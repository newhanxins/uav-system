import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getDeviceList, addDevice, deleteDevice } from '@/api/device'
import type { Device, PageResult } from '@/types'

export const useDeviceStore = defineStore('device', () => {
  // State
  const deviceList = ref<Device[]>([])
  const loading = ref(false)
  const finished = ref(false)
  const page = ref(1)
  const size = ref(20)
  const total = ref(0)

  // Actions
  const fetchDevices = async (refresh = false) => {
    if (refresh) {
      page.value = 1
      deviceList.value = []
      finished.value = false
    }

    if (finished.value || loading.value) return

    loading.value = true
    try {
      const res: PageResult<Device> = await getDeviceList({
        page: page.value,
        size: size.value,
      })

      deviceList.value.push(...res.list)
      total.value = res.total

      if (deviceList.value.length >= res.total) {
        finished.value = true
      } else {
        page.value++
      }
    } finally {
      loading.value = false
    }
  }

  const createDevice = async (data: {
    snCode: string
    productModel: string
    productName?: string
    manufacturer?: string
    weight?: number
    uavType: number
    uavCategory: number
    maxFlightHeight?: number
    registrationNo?: string
  }) => {
    const device = await addDevice(data)
    deviceList.value.unshift(device)
    total.value++
    return device
  }

  const removeDevice = async (deviceId: string) => {
    await deleteDevice(deviceId)
    const index = deviceList.value.findIndex((d) => d.deviceId === deviceId)
    if (index > -1) {
      deviceList.value.splice(index, 1)
      total.value--
    }
  }

  const reset = () => {
    deviceList.value = []
    loading.value = false
    finished.value = false
    page.value = 1
    total.value = 0
  }

  return {
    deviceList,
    loading,
    finished,
    total,
    fetchDevices,
    createDevice,
    removeDevice,
    reset,
  }
})
