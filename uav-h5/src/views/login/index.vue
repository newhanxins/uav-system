<template>
  <div class="login-page">
    <div class="login-header">
      <div class="logo">
        <van-icon name="guide-o" size="64" color="#1989fa" />
      </div>
      <h1 class="title">无人机飞行申请系统</h1>
      <p class="subtitle">安全飞行，从申请开始</p>
    </div>

    <div class="login-form">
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
            v-if="loginType === 'sms'"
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
            v-else
            v-model="form.password"
            name="password"
            label="密码"
            placeholder="请输入密码"
            :type="showPassword ? 'text' : 'password'"
            :rules="[{ required: true, message: '请输入密码' }]"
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

        <div class="login-type-switch">
          <span @click="toggleLoginType">
            {{ loginType === 'sms' ? '密码登录' : '验证码登录' }}
          </span>
        </div>

        <div class="submit-btn">
          <van-button round block type="primary" native-type="submit" :loading="loading">
            登录
          </van-button>
        </div>

        <div class="register-link">
          <span>还没有账号？</span>
          <router-link to="/register">立即注册</router-link>
        </div>

        <div class="debug-login">
          <van-button
            round
            block
            type="default"
            size="small"
            :loading="loading"
            @click="debugLogin"
          >
            调试账号登录
          </van-button>
          <p class="debug-hint">开发测试专用，一键快速登录</p>
        </div>
      </van-form>
    </div>

    <div class="login-footer">
      <p>登录即表示您同意 <a href="#">用户协议</a> 和 <a href="#">隐私政策</a></p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { useUserStore } from '@/stores/user'
import { login, sendSmsCode } from '@/api/auth'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const loginType = ref<'sms' | 'password'>('sms')
const showPassword = ref(false)
const countdown = ref(0)

const form = reactive({
  phone: '',
  verifyCode: '',
  password: '',
})

const validatePhone = (val: string) => {
  return /^1[3-9]\d{9}$/.test(val)
}

const toggleLoginType = () => {
  loginType.value = loginType.value === 'sms' ? 'password' : 'sms'
  form.verifyCode = ''
  form.password = ''
}

const sendCode = async () => {
  if (!validatePhone(form.phone)) {
    showToast('请输入正确的手机号')
    return
  }

  try {
    await sendSmsCode({
      phone: form.phone,
      bizType: 'LOGIN',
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
  loading.value = true
  try {
    const data = await login({
      phone: form.phone,
      ...(loginType.value === 'sms'
        ? { verifyCode: form.verifyCode }
        : { password: form.password }),
    })

    userStore.setToken(data.accessToken, data.refreshToken)
    await userStore.fetchUserInfo()

    showToast('登录成功')
    router.replace('/home')
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}

// 调试账号登录
const debugLogin = async () => {
  loading.value = true
  try {
    const data = await login({
      phone: '13800138000',
      password: 'debug123',
    })

    userStore.setToken(data.accessToken, data.refreshToken)
    await userStore.fetchUserInfo()

    showToast('调试账号登录成功')
    router.replace('/home')
  } catch (error) {
    showToast('调试账号登录失败，请检查服务端配置')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  flex-direction: column;
}

.login-header {
  padding: 60px 20px 40px;
  text-align: center;
  color: #fff;

  .logo {
    margin-bottom: 16px;
  }

  .title {
    font-size: 24px;
    font-weight: 600;
    margin-bottom: 8px;
  }

  .subtitle {
    font-size: 14px;
    opacity: 0.9;
  }
}

.login-form {
  flex: 1;
  background: #fff;
  border-radius: 24px 24px 0 0;
  padding: 32px 0;

  .login-type-switch {
    text-align: right;
    padding: 12px 32px;
    color: #1989fa;
    font-size: 14px;

    span {
      cursor: pointer;
    }
  }

  .submit-btn {
    margin: 24px 32px;
  }

  .register-link {
    text-align: center;
    font-size: 14px;
    color: #666;

    a {
      color: #1989fa;
      margin-left: 4px;
    }
  }

  .debug-login {
    margin: 16px 32px;

    .debug-hint {
      text-align: center;
      font-size: 12px;
      color: #999;
      margin-top: 8px;
    }
  }
}

.login-footer {
  background: #fff;
  padding: 16px;
  text-align: center;
  font-size: 12px;
  color: #999;

  a {
    color: #1989fa;
  }
}
</style>
