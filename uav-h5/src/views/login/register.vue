<template>
  <div class="register-page">
    <van-nav-bar title="注册账号" left-arrow @click-left="$router.back()" />

    <div class="register-form">
      <van-form @submit="onSubmit">
        <van-cell-group inset>
          <van-field
            v-model="form.phone"
            name="phone"
            label="手机号"
            placeholder="请输入手机号"
            maxlength="11"
            :rules="[{ required: true, message: '请输入手机号' }, { validator: validatePhone, message: '手机号格式错误' }]"
          >
            <template #left-icon>
              <van-icon name="phone-o" />
            </template>
          </van-field>

          <van-field
            v-model="form.verifyCode"
            name="verifyCode"
            label="验证码"
            placeholder="请输入验证码"
            maxlength="6"
            :rules="[{ required: true, message: '请输入验证码' }]"
          >
            <template #left-icon>
              <van-icon name="shield-o" />
            </template>
            <template #button>
              <van-button
                size="small"
                type="primary"
                :disabled="countdown > 0"
                @click="sendCode"
              >
                {{ countdown > 0 ? `${countdown}s` : '获取验证码' }}
              </van-button>
            </template>
          </van-field>

          <van-field
            v-model="form.password"
            name="password"
            label="密码"
            placeholder="请设置密码（选填）"
            :type="showPassword ? 'text' : 'password'"
            maxlength="32"
          >
            <template #left-icon>
              <van-icon name="lock" />
            </template>
            <template #right-icon>
              <van-icon
                :name="showPassword ? 'eye-o' : 'closed-eye'"
                @click="showPassword = !showPassword"
              />
            </template>
          </van-field>
        </van-cell-group>

        <div class="agreement">
          <van-checkbox v-model="agreed" shape="square">
            我已阅读并同意
            <a href="#" @click.prevent>用户协议</a>
            和
            <a href="#" @click.prevent>隐私政策</a>
          </van-checkbox>
        </div>

        <div class="submit-btn">
          <van-button round block type="primary" native-type="submit" :loading="loading" :disabled="!agreed">
            注册
          </van-button>
        </div>

        <div class="login-link">
          <span>已有账号？</span>
          <router-link to="/login">立即登录</router-link>
        </div>
      </van-form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { useUserStore } from '@/stores/user'
import { register, sendSmsCode } from '@/api/auth'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const showPassword = ref(false)
const countdown = ref(0)
const agreed = ref(false)

const form = reactive({
  phone: '',
  verifyCode: '',
  password: '',
})

const validatePhone = (val: string) => {
  return /^1[3-9]\d{9}$/.test(val)
}

const sendCode = async () => {
  if (!validatePhone(form.phone)) {
    showToast('请输入正确的手机号')
    return
  }

  try {
    await sendSmsCode({
      phone: form.phone,
      bizType: 'REGISTER',
    })
    showToast('验证码已发送')
    countdown.value = 60
    const timer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) {
        clearInterval(timer)
      }
    }, 1000)
  } catch (error) {
    // 错误已在拦截器处理
  }
}

const onSubmit = async () => {
  if (!agreed.value) {
    showToast('请同意用户协议和隐私政策')
    return
  }

  loading.value = true
  try {
    const data = await register({
      phone: form.phone,
      verifyCode: form.verifyCode,
      password: form.password || undefined,
    })

    userStore.setToken(data.accessToken, data.refreshToken)
    await userStore.fetchUserInfo()

    showToast('注册成功')
    router.replace('/home')
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.register-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.register-form {
  padding: 24px 0;

  .agreement {
    margin: 16px 32px;
    font-size: 13px;

    a {
      color: #1989fa;
    }

    :deep(.van-checkbox__label) {
      color: #666;
    }
  }

  .submit-btn {
    margin: 24px 32px;
  }

  .login-link {
    text-align: center;
    font-size: 14px;
    color: #666;

    a {
      color: #1989fa;
      margin-left: 4px;
    }
  }
}
</style>
