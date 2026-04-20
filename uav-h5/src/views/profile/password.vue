<template>
  <div class="password-page">
    <van-nav-bar title="修改密码" left-arrow @click-left="$router.back()" />

    <div class="form-container">
      <van-form @submit="onSubmit">
        <van-cell-group inset>
          <van-field
            v-model="form.oldPassword"
            name="oldPassword"
            label="原密码"
            placeholder="请输入原密码"
            :type="showOldPassword ? 'text' : 'password'"
            :rules="[{ required: true, message: '请输入原密码' }]"
          >
            <template #right-icon>
              <van-icon
                :name="showOldPassword ? 'eye-o' : 'closed-eye'"
                @click="showOldPassword = !showOldPassword"
              />
            </template>
          </van-field>

          <van-field
            v-model="form.newPassword"
            name="newPassword"
            label="新密码"
            placeholder="请输入新密码（6-32位）"
            :type="showNewPassword ? 'text' : 'password'"
            maxlength="32"
            :rules="[
              { required: true, message: '请输入新密码' },
              { validator: validatePassword, message: '密码长度需在6-32位之间' }
            ]"
          >
            <template #right-icon>
              <van-icon
                :name="showNewPassword ? 'eye-o' : 'closed-eye'"
                @click="showNewPassword = !showNewPassword"
              />
            </template>
          </van-field>

          <van-field
            v-model="form.confirmPassword"
            name="confirmPassword"
            label="确认密码"
            placeholder="请再次输入新密码"
            :type="showConfirmPassword ? 'text' : 'password'"
            :rules="[
              { required: true, message: '请确认密码' },
              { validator: validateConfirm, message: '两次输入的密码不一致' }
            ]"
          >
            <template #right-icon>
              <van-icon
                :name="showConfirmPassword ? 'eye-o' : 'closed-eye'"
                @click="showConfirmPassword = !showConfirmPassword"
              />
            </template>
          </van-field>
        </van-cell-group>

        <div class="tips">
          <p>密码要求：</p>
          <ul>
            <li>长度6-32位</li>
            <li>建议包含字母和数字</li>
          </ul>
        </div>

        <div class="submit-btn">
          <van-button round block type="primary" native-type="submit" :loading="loading">
            确认修改
          </van-button>
        </div>
      </van-form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import { changePassword } from '@/api/user'

const router = useRouter()

const loading = ref(false)
const showOldPassword = ref(false)
const showNewPassword = ref(false)
const showConfirmPassword = ref(false)

const form = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: '',
})

const validatePassword = (val: string) => {
  return val.length >= 6 && val.length <= 32
}

const validateConfirm = (val: string) => {
  return val === form.newPassword
}

const onSubmit = async () => {
  loading.value = true
  try {
    await changePassword({
      oldPassword: form.oldPassword,
      newPassword: form.newPassword,
    })

    showToast('密码修改成功')
    router.back()
  } catch (error) {
    // 错误已在拦截器处理
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.password-page {
  min-height: 100vh;
  background: #f7f8fa;
}

.form-container {
  padding: 16px 0;
}

.tips {
  margin: 16px 32px;
  font-size: 13px;
  color: #969799;

  p {
    margin-bottom: 8px;
  }

  ul {
    padding-left: 16px;

    li {
      margin-bottom: 4px;
    }
  }
}

.submit-btn {
  margin: 24px 32px;
}
</style>
