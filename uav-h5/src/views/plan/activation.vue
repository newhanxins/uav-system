<template>
  <div class="activation-page">
    <van-nav-bar title="飞行激活" left-arrow @click-left="$router.back()" />

    <div v-if="code" class="activation-content">
      <!-- 激活码展示 -->
      <div class="code-card">
        <h3>飞行激活码</h3>
        <div class="code-display">
          <span v-for="(digit, index) in code.activationCode.split('')" :key="index" class="digit">
            {{ digit }}
          </span>
        </div>
        <p class="code-tip">请在遥控器上输入此激活码</p>
      </div>

      <!-- 有效期信息 -->
      <div class="info-card">
        <div class="info-item">
          <span class="label">有效开始时间</span>
          <span class="value">{{ formatDateTime(code.validStartTime) }}</span>
        </div>
        <div class="info-item">
          <span class="label">有效结束时间</span>
          <span class="value">{{ formatDateTime(code.validEndTime) }}</span>
        </div>
        <div class="info-item">
          <span class="label">剩余时间</span>
          <van-count-down :time="code.remainingSeconds * 1000" format="HH:mm:ss" class="countdown" />
        </div>
        <div class="info-item">
          <span class="label">刷新次数</span>
          <span class="value">{{ code.refreshCount }} / {{ code.maxRefreshCount }}</span>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <van-button
          round
          block
          type="primary"
          :disabled="code.refreshCount >= code.maxRefreshCount"
          @click="onRefresh"
        >
          刷新激活码
          <span v-if="code.refreshCount >= code.maxRefreshCount">（已达上限）</span>
        </van-button>
        <van-button round block plain @click="copyCode">
          复制激活码
        </van-button>
      </div>

      <!-- 使用说明 -->
      <div class="tips-card">
        <h4>使用说明</h4>
        <ol>
          <li>在遥控器设备上选择"飞行激活"功能</li>
          <li>输入上方显示的6位数字激活码</li>
          <li>等待系统验证通过后即可开始飞行</li>
          <li>激活码有效期为飞行计划时间段</li>
        </ol>
      </div>
    </div>

    <van-skeleton v-else title :row="10" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { showToast, showConfirmDialog } from 'vant'
import dayjs from 'dayjs'
import { useFlightStore } from '@/stores/flight'
import { getActivationCode, refreshActivationCode } from '@/api/flight'
import type { ActivationCode } from '@/types'

const route = useRoute()
const flightStore = useFlightStore()
const code = ref<ActivationCode | null>(null)

const formatDateTime = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const onRefresh = async () => {
  if (!code.value) return

  if (code.value.refreshCount >= code.value.maxRefreshCount) {
    showToast('已达到最大刷新次数')
    return
  }

  try {
    await showConfirmDialog({
      title: '确认刷新',
      message: '刷新后原激活码将失效，确定要继续吗？',
    })

    const planId = route.params.id as string
    const newCode = await refreshActivationCode(planId)
    code.value = newCode
    showToast('刷新成功')
  } catch {
    // 取消刷新
  }
}

const copyCode = () => {
  if (!code.value) return

  // 复制到剪贴板
  if (navigator.clipboard) {
    navigator.clipboard.writeText(code.value.activationCode)
    showToast('已复制到剪贴板')
  } else {
    // 降级方案
    const input = document.createElement('input')
    input.value = code.value.activationCode
    document.body.appendChild(input)
    input.select()
    document.execCommand('copy')
    document.body.removeChild(input)
    showToast('已复制到剪贴板')
  }
}

onMounted(async () => {
  const planId = route.params.id as string
  try {
    code.value = await getActivationCode(planId)
  } catch (error) {
    // 错误已在拦截器处理
  }
})
</script>

<style scoped lang="scss">
.activation-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.activation-content {
  padding: 16px;
}

.code-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16px;
  padding: 32px;
  text-align: center;
  color: #fff;
  margin-bottom: 16px;

  h3 {
    font-size: 16px;
    margin-bottom: 20px;
    opacity: 0.9;
  }

  .code-display {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin-bottom: 16px;

    .digit {
      width: 48px;
      height: 64px;
      background: rgba(255, 255, 255, 0.2);
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 32px;
      font-weight: 600;
      font-family: monospace;
    }
  }

  .code-tip {
    font-size: 13px;
    opacity: 0.8;
  }
}

.info-card {
  background: #fff;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 16px;

  .info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 0;
    border-bottom: 1px solid #f0f0f0;

    &:last-child {
      border-bottom: none;
    }

    .label {
      font-size: 14px;
      color: #969799;
    }

    .value {
      font-size: 14px;
      color: #323233;
    }

    .countdown {
      font-size: 14px;
      color: #ff976a;
      font-weight: 600;
    }
  }
}

.action-buttons {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 16px;
}

.tips-card {
  background: #fff;
  border-radius: 12px;
  padding: 16px;

  h4 {
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 12px;
    color: #323233;
  }

  ol {
    padding-left: 16px;

    li {
      font-size: 13px;
      color: #666;
      margin-bottom: 8px;
      line-height: 1.5;
    }
  }
}
</style>
