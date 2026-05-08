<template>
  <el-card>
    <div class="toolbar">
      <div class="filters">
        <el-input
          v-model="keyword"
          placeholder="按姓名/电话搜索"
          clearable
          :prefix-icon="Search"
          style="width: 220px"
        />
        <el-select
          v-model="classFilter"
          placeholder="按班级筛选"
          clearable
          style="width: 200px"
        >
          <el-option
            v-for="c in classes"
            :key="c.id"
            :label="c.className"
            :value="c.id"
          />
        </el-select>
      </div>
      <el-button
        v-if="userStore.isAdmin"
        type="primary"
        :icon="Plus"
        @click="onAdd"
      >
        新增学生
      </el-button>
    </div>

    <el-table :data="filteredList" v-loading="loading" border stripe>
      <el-table-column prop="id" label="ID" width="70" align="center" />
      <el-table-column prop="studentName" label="姓名" width="100" />
      <el-table-column prop="gender" label="性别" width="70" align="center" />
      <el-table-column prop="age" label="年龄" width="70" align="center" />
      <el-table-column prop="className" label="班级" />
      <el-table-column prop="phone" label="联系电话" width="160" />
      <el-table-column prop="createdAt" label="创建时间" width="180" />
      <el-table-column
        v-if="userStore.isAdmin"
        label="操作"
        width="180"
        align="center"
        fixed="right"
      >
        <template #default="{ row }">
          <el-button size="small" type="primary" link @click="onEdit(row)">编辑</el-button>
          <el-popconfirm title="确认删除该学生吗?" @confirm="onDelete(row)">
            <template #reference>
              <el-button size="small" type="danger" link>删除</el-button>
            </template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog
      v-model="dialogVisible"
      :title="form.id ? '编辑学生' : '新增学生'"
      width="480px"
      @closed="resetForm"
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="80px"
      >
        <el-form-item label="姓名" prop="studentName">
          <el-input v-model="form.studentName" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-radio-group v-model="form.gender">
            <el-radio value="男">男</el-radio>
            <el-radio value="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="年龄" prop="age">
          <el-input-number v-model="form.age" :min="1" :max="150" />
        </el-form-item>
        <el-form-item label="班级" prop="classId">
          <el-select v-model="form.classId" placeholder="请选择班级" clearable>
            <el-option
              v-for="c in classes"
              :key="c.id"
              :label="c.className"
              :value="c.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="电话" prop="phone">
          <el-input v-model="form.phone" placeholder="选填" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="onSubmit">保存</el-button>
      </template>
    </el-dialog>
  </el-card>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { Plus, Search } from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/user'
import {
  listStudentsApi,
  createStudentApi,
  updateStudentApi,
  deleteStudentApi
} from '@/api/student'
import { listClassesApi } from '@/api/class'

const userStore = useUserStore()

const list = ref([])
const classes = ref([])
const loading = ref(false)
const keyword = ref('')
const classFilter = ref(null)

const dialogVisible = ref(false)
const submitting = ref(false)
const formRef = ref(null)
const form = reactive({
  id: null,
  studentName: '',
  gender: '男',
  age: 18,
  classId: null,
  phone: ''
})
const rules = {
  studentName: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  gender: [{ required: true, message: '请选择性别', trigger: 'change' }],
  age: [{ required: true, message: '请输入年龄', trigger: 'blur' }],
  classId: [{ required: true, message: '请选择班级', trigger: 'change' }]
}

const filteredList = computed(() => {
  const kw = keyword.value.trim().toLowerCase()
  return list.value.filter((row) => {
    const matchKw =
      !kw ||
      row.studentName.toLowerCase().includes(kw) ||
      (row.phone || '').includes(kw)
    const matchClass = !classFilter.value || row.classId === classFilter.value
    return matchKw && matchClass
  })
})

const fetchAll = async () => {
  loading.value = true
  try {
    const [s, c] = await Promise.all([listStudentsApi(), listClassesApi()])
    list.value = s.data || []
    classes.value = c.data || []
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  form.id = null
  form.studentName = ''
  form.gender = '男'
  form.age = 18
  form.classId = null
  form.phone = ''
  formRef.value?.clearValidate()
}

const onAdd = () => {
  resetForm()
  dialogVisible.value = true
}

const onEdit = (row) => {
  form.id = row.id
  form.studentName = row.studentName
  form.gender = row.gender
  form.age = row.age
  form.classId = row.classId
  form.phone = row.phone || ''
  dialogVisible.value = true
}

const onSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    submitting.value = true
    try {
      const payload = {
        studentName: form.studentName,
        gender: form.gender,
        age: form.age,
        classId: form.classId,
        phone: form.phone
      }
      if (form.id) {
        await updateStudentApi(form.id, payload)
        ElMessage.success('修改成功')
      } else {
        await createStudentApi(payload)
        ElMessage.success('添加成功')
      }
      dialogVisible.value = false
      fetchAll()
    } catch (e) {
      // ignored
    } finally {
      submitting.value = false
    }
  })
}

const onDelete = async (row) => {
  try {
    await deleteStudentApi(row.id)
    ElMessage.success('删除成功')
    fetchAll()
  } catch (e) {
    // ignored
  }
}

onMounted(fetchAll)
</script>

<style scoped>
.toolbar {
  display: flex;
  justify-content: space-between;
  margin-bottom: 16px;
}

.filters {
  display: flex;
  gap: 12px;
}
</style>
