<template>
  <div class="dashboard">
    <el-card class="welcome-card">
      <div class="hero">
        <h2>欢迎回来, {{ userStore.username }}</h2>
        <p class="hint">
          您当前以
          <el-tag :type="userStore.isAdmin ? 'danger' : 'success'" size="small">
            {{ userStore.isAdmin ? '管理员' : '学生' }}
          </el-tag>
          身份登录系统
        </p>
      </div>
    </el-card>

    <el-row :gutter="20" class="stats">
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num">{{ classCount }}</div>
          <div class="stat-label">班级数量</div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num">{{ studentCount }}</div>
          <div class="stat-label">学生数量{{ userStore.isAdmin ? '' : ' (本人)' }}</div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num">{{ userStore.isAdmin ? '全部' : '只读' }}</div>
          <div class="stat-label">数据权限</div>
        </el-card>
      </el-col>
    </el-row>

    <el-card class="info-card">
      <template #header>系统说明</template>
      <ul class="info-list">
        <li>本系统提供班级与学生信息的管理功能</li>
        <li>管理员账号可以增删改查全部数据</li>
        <li>学生账号仅能查看与自己绑定的学籍信息</li>
        <li>所有接口使用 JWT 鉴权, 退出后 token 立即失效</li>
      </ul>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useUserStore } from '@/stores/user'
import { listClassesApi } from '@/api/class'
import { listStudentsApi } from '@/api/student'

const userStore = useUserStore()
const classCount = ref(0)
const studentCount = ref(0)

onMounted(async () => {
  try {
    const [c, s] = await Promise.all([listClassesApi(), listStudentsApi()])
    classCount.value = c.data?.length || 0
    studentCount.value = s.data?.length || 0
  } catch (e) {
    // 错误已在拦截器提示
  }
})
</script>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.welcome-card .hero h2 {
  margin: 0 0 6px;
  color: #303133;
}

.hint {
  color: #909399;
  font-size: 14px;
  margin: 0;
}

.stats .stat-card {
  text-align: center;
}

.stat-num {
  font-size: 28px;
  font-weight: 600;
  color: #409eff;
}

.stat-label {
  color: #909399;
  font-size: 13px;
  margin-top: 6px;
}

.info-list {
  margin: 0;
  padding-left: 20px;
  color: #606266;
  line-height: 2;
}
</style>
