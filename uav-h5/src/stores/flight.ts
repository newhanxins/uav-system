import { defineStore } from 'pinia'
import { ref } from 'vue'
import {
  getFlightPlanList,
  createFlightPlan,
  submitFlightPlan,
  cancelFlightPlan,
  getActivationCode,
  refreshActivationCode,
} from '@/api/flight'
import type { FlightPlan, ActivationCode, PageResult, GeoJSONPolygon, GeoJSONPoint } from '@/types'

export const useFlightStore = defineStore('flight', () => {
  // State
  const planList = ref<FlightPlan[]>([])
  const loading = ref(false)
  const finished = ref(false)
  const page = ref(1)
  const size = ref(20)
  const total = ref(0)
  const currentPlan = ref<FlightPlan | null>(null)
  const activationCode = ref<ActivationCode | null>(null)

  // Actions
  const fetchPlans = async (refresh = false, params?: { status?: number }) => {
    if (refresh) {
      page.value = 1
      planList.value = []
      finished.value = false
    }

    if (finished.value || loading.value) return

    loading.value = true
    try {
      const res: PageResult<FlightPlan> = await getFlightPlanList({
        page: page.value,
        size: size.value,
        ...params,
      })

      planList.value.push(...res.list)
      total.value = res.total

      if (planList.value.length >= res.total) {
        finished.value = true
      } else {
        page.value++
      }
    } finally {
      loading.value = false
    }
  }

  const createPlan = async (data: {
    deviceId: string
    flightPurpose: string
    flightType: number
    startTime: string
    endTime: string
    maxHeight: number
    flightSpeed?: number
    flightArea: GeoJSONPolygon
    center: GeoJSONPoint
    address?: string
  }) => {
    const result = await createFlightPlan(data)
    return result
  }

  const submitPlan = async (planId: string) => {
    const result = await submitFlightPlan(planId)
    // 更新本地状态
    const plan = planList.value.find((p) => p.planId === planId)
    if (plan) {
      plan.planStatus = result.planStatus
    }
    return result
  }

  const cancelPlan = async (planId: string, cancelReason?: string) => {
    const result = await cancelFlightPlan(planId, { cancelReason })
    // 更新本地状态
    const plan = planList.value.find((p) => p.planId === planId)
    if (plan) {
      plan.planStatus = result.planStatus
    }
    return result
  }

  const fetchActivationCode = async (planId: string) => {
    const code = await getActivationCode(planId)
    activationCode.value = code
    return code
  }

  const refreshCode = async (planId: string) => {
    const code = await refreshActivationCode(planId)
    activationCode.value = code
    return code
  }

  const setCurrentPlan = (plan: FlightPlan | null) => {
    currentPlan.value = plan
  }

  const reset = () => {
    planList.value = []
    loading.value = false
    finished.value = false
    page.value = 1
    total.value = 0
    currentPlan.value = null
    activationCode.value = null
  }

  return {
    planList,
    loading,
    finished,
    total,
    currentPlan,
    activationCode,
    fetchPlans,
    createPlan,
    submitPlan,
    cancelPlan,
    fetchActivationCode,
    refreshCode,
    setCurrentPlan,
    reset,
  }
})
