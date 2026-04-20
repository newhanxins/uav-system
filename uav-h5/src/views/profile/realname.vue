<template>
  <div class="realname-page">
    <van-nav-bar title="实名认证" left-arrow @click-left="$router.back()" />

    <div class="realname-content">
      <!-- 已认证状态 -->
      <div v-if="userStore.hasRealName" class="verified-status">
        <van-icon name="certificate" size="64" color="#07c160" />
        <h3>已完成实名认证</h3>
        <p>您已通过实名认证，可以进行飞行计划申请</p>
      </div>

      <!-- 未认证状态 -->
      <template v-else>
        <div class="tips-card">
          <van-icon name="info-o" />
          <div class="tips-content">
            <p>根据《无人驾驶航空器飞行管理暂行条例》要求，申请飞行计划需要先完成实名认证。</p>
          </div>
        </div>

        <van-form @submit="onSubmit">
          <van-cell-group inset>
            <van-field
              v-model="form.realName"
              name="realName"
              label="真实姓名"
              placeholder="请输入真实姓名"
              maxlength="20"
              :rules="[{ required: true, message: '请输入真实姓名' }]"
            />

            <van-field
              v-model="form.idCard"
              name="idCard"
              label="身份证号"
              placeholder="请输入18位身份证号"
              maxlength="18"
              :rules="[
                { required: true, message: '请输入身份证号' },
                { validator: validateIdCard, message: '身份证号格式错误' }
              ]"
            />
          </van-cell-group>

          <div class="submit-btn">
            <van-button round block type="primary" native-type="submit" :loading="loading">
              提交认证
            </van-button>
          </div>
        </van-form>
      </template>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { useUserStore } from '@/stores/user'
import { submitRealName } from '@/api/user'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)

const form = reactive({
  realName: '',
  idCard: '',
})

const validateIdCard = (val: string) => {
  // 简单的身份证格式校验
  return /^[1-9]\d{5}(18|19|20)\d{2}((0[1-9])|(1[0-2]))(([0-2][1-9])|10|20|30|31)\d{3}[0-9Xx]$/.test(val)
}

const onSubmit = async () => {
  loading.value = true
  try {
    await submitRealName({
      realName: form.realName,
      idCard: form.idCard,
    })

    // 更新用户信息
    await userStore.fetchUserInfo()

    showToast('提交成功，等待审核')
    router.back()
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.realname-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.realname-content {
  padding: 16px;
}

.verified-status {
  text-align: center;
  padding: 64px 32px;
  background: #fff;
  border-radius: 12px;

  h3 {
    font-size: 18px;
    font-weight: 600;
    color: #07c160;
    margin: 16px 0 8px;
  }

  p {
    font-size: 14px;
    color: #969799;
  }
}

.tips-card {
  display: flex;
  gap: 12px;
  padding: 16px;
  background: #fffbe8;
  border-radius: 12px;
  margin-bottom: 16px;

  .van-icon {
    font-size: 20px;
    color: #ff976a;
    flex-shrink: 0;
  }

  .tips-content {
    font-size: 13px;
    color: #666;
    line-height: 1.6;
  }
}

.submit-btn {
  margin: 24px 16px;
}
</style>
