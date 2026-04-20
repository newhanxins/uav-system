<template>
  <div class="profile-page">
    <!-- 用户信息卡片 -->
    <div class="user-card">
      <div class="user-header">
        <van-image
          round
          width="72"
          height="72"
          :src="userStore.userInfo?.avatar || defaultAvatar"
        />
        <div class="user-info">
          <h3 class="nickname">{{ userStore.userInfo?.nickname || '飞手' }}</h3>
          <p class="user-no">ID: {{ userStore.userInfo?.userNo }}</p>
          <div class="badges">
            <van-tag :type="userStore.hasRealName ? 'success' : 'warning'" size="medium">
              <van-icon :name="userStore.hasRealName ? 'certificate' : 'warning-o'" />
              {{ userStore.hasRealName ? '已实名' : '未实名' }}
            </van-tag>
            <van-tag type="primary" size="medium">
              {{ userStore.userInfo?.userType === 2 ? '企业用户' : '个人用户' }}
            </van-tag>
          </div>
        </div>
      </div>
    </div>

    <!-- 功能菜单 -->
    <div class="menu-list">
      <van-cell-group inset>
        <van-cell title="实名认证" is-link to="/profile/realname">
          <template #icon>
            <div class="menu-icon bg-orange">
              <van-icon name="certificate" />
            </div>
          </template>
          <template #value>
            <span :class="{ 'text-warning': !userStore.hasRealName }">
              {{ userStore.hasRealName ? '已认证' : '未认证' }}
            </span>
          </template>
        </van-cell>

        <van-cell title="修改密码" is-link to="/profile/password">
          <template #icon>
            <div class="menu-icon bg-blue">
              <van-icon name="lock" />
            </div>
          </template>
        </van-cell>

        <van-cell title="我的设备" is-link to="/device">
          <template #icon>
            <div class="menu-icon bg-green">
              <van-icon name="cluster-o" />
            </div>
          </template>
        </van-cell>

        <van-cell title="飞行记录" is-link to="/plan">
          <template #icon>
            <div class="menu-icon bg-purple">
              <van-icon name="records-o" />
            </div>
          </template>
        </van-cell>
      </van-cell-group>

      <van-cell-group inset>
        <van-cell title="设置" is-link to="/profile/settings">
          <template #icon>
            <div class="menu-icon bg-gray">
              <van-icon name="setting-o" />
            </div>
          </template>
        </van-cell>

        <van-cell title="帮助与反馈" is-link>
          <template #icon>
            <div class="menu-icon bg-cyan">
              <van-icon name="question-o" />
            </div>
          </template>
        </van-cell>

        <van-cell title="关于我们" is-link>
          <template #icon>
            <div class="menu-icon bg-pink">
              <van-icon name="info-o" />
            </div>
          </template>
        </van-cell>
      </van-cell-group>

      <div class="logout-btn">
        <van-button round block type="danger" plain @click="onLogout">
          退出登录
        </van-button>
      </div>
    </div>

    <!-- 底部导航 -->
    <van-tabbar v-model="activeTab" route>
      <van-tabbar-item to="/home" icon="home-o">首页</van-tabbar-item>
      <van-tabbar-item to="/device" icon="cluster-o">设备</van-tabbar-item>
      <van-tabbar-item to="/plan" icon="records-o">计划</van-tabbar-item>
      <van-tabbar-item to="/profile" icon="user-o">我的</van-tabbar-item>
    </van-tabbar>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { showConfirmDialog, showToast } from 'vant'
import { useUserStore } from '@/stores/user'

const router = useRouter()
const userStore = useUserStore()

const activeTab = ref(3)
const defaultAvatar = 'https://img.yzcdn.cn/vant/cat.jpeg'

const onLogout = async () => {
  try {
    await showConfirmDialog({
      title: '确认退出',
      message: '确定要退出登录吗？',
    })

    userStore.logout()
    showToast('已退出登录')
    router.replace('/login')
  } catch {
    // 取消退出
  }
}
</script>

<style scoped lang="scss">
.profile-page {
  min-height: 100vh;
  background: #f7f8fa;
  padding-bottom: 80px;
}

.user-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 32px 20px;

  .user-header {
    display: flex;
    align-items: center;
    gap: 16px;

    .user-info {
      color: #fff;

      .nickname {
        font-size: 20px;
        font-weight: 600;
        margin-bottom: 4px;
      }

      .user-no {
        font-size: 13px;
        opacity: 0.9;
        margin-bottom: 8px;
        font-family: monospace;
      }

      .badges {
        display: flex;
        gap: 8px;
      }
    }
  }
}

.menu-list {
  padding: 16px 0;

  .van-cell-group {
    margin-bottom: 12px;
  }

  .menu-icon {
    width: 32px;
    height: 32px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 12px;
    color: #fff;

    &.bg-orange {
      background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }

    &.bg-blue {
      background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }

    &.bg-green {
      background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    }

    &.bg-purple {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    &.bg-gray {
      background: linear-gradient(135deg, #868f96 0%, #596164 100%);
    }

    &.bg-cyan {
      background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    }

    &.bg-pink {
      background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
    }
  }

  .text-warning {
    color: #ff976a;
  }

  .logout-btn {
    margin: 24px 16px;
  }
}
</style>
