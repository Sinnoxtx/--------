<template>
  <el-card>
    <div class="toolbar">
      <el-input
        v-model="keyword"
        placeholder="按班级名称或班主任搜索"
        clearable
        :prefix-icon="Search"
        style="width: 280px"
      />
      <el-button type="primary" :icon="Plus" @click="onAdd">新增班级</el-button>
    </div>

    <el-table :data="filteredList" v-loading="loading" border stripe>
      <el-table-column prop="id" label="ID" width="80" align="center" />
      <el-table-column prop="className" label="班级名称" />
      <el-table-column prop="teacher" label="班主任" />
      <el-table-column prop="createdAt" label="创建时间" />
      <el-table-column label="操作" width="180" align="center">
        <template #default="{ row }">
          <el-button size="small" type="primary" link @click="onEdit(row)">编辑</el-button>
          <el-popconfirm title="确认删除该班级吗?" @confirm="onDelete(row)">
            <template #reference>
              <el-button size="small" type="danger" link>删除</el-button>
            </template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog
      v-model="dialogVisible"
      :title="form.id ? '编辑班级' : '新增班级'"
      width="420px"
      @closed="resetForm"
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="80px"
      >
        <el-form-item label="班级名称" prop="className">
          <el-input v-model="form.className" placeholder="如: 计科2105" />
        </el-form-item>
        <el-form-item label="班主任" prop="teacher">
          <el-input v-model="form.teacher" placeholder="请输入班主任姓名" />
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
import {
  listClassesApi,
  createClassApi,
  updateClassApi,
  deleteClassApi
} from '@/api/class'

const list = ref([])
const loading = ref(false)
const keyword = ref('')

const dialogVisible = ref(false)
const submitting = ref(false)
const formRef = ref(null)
const form = reactive({ id: null, className: '', teacher: '' })
const rules = {
  className: [{ required: true, message: '请输入班级名称', trigger: 'blur' }],
  teacher: [{ required: true, message: '请输入班主任', trigger: 'blur' }]
}

const filteredList = computed(() => {
  const kw = keyword.value.trim().toLowerCase()
  if (!kw) return list.value
  return list.value.filter(
    (i) =>
      i.className.toLowerCase().includes(kw) ||
      i.teacher.toLowerCase().includes(kw)
  )
})

const fetchList = async () => {
  loading.value = true
  try {
    const res = await listClassesApi()
    list.value = res.data || []
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  form.id = null
  form.className = ''
  form.teacher = ''
  formRef.value?.clearValidate()
}

const onAdd = () => {
  resetForm()
  dialogVisible.value = true
}

const onEdit = (row) => {
  form.id = row.id
  form.className = row.className
  form.teacher = row.teacher
  dialogVisible.value = true
}

const onSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    submitting.value = true
    try {
      const payload = { className: form.className, teacher: form.teacher }
      if (form.id) {
        await updateClassApi(form.id, payload)
        ElMessage.success('修改成功')
      } else {
        await createClassApi(payload)
        ElMessage.success('添加成功')
      }
      dialogVisible.value = false
      fetchList()
    } catch (e) {
      // ignored, intercepted
    } finally {
      submitting.value = false
    }
  })
}

const onDelete = async (row) => {
  try {
    await deleteClassApi(row.id)
    ElMessage.success('删除成功')
    fetchList()
  } catch (e) {
    // ignored
  }
}

onMounted(fetchList)
</script>

<style scoped>
.toolbar {
  display: flex;
  justify-content: space-between;
  margin-bottom: 16px;
}
</style>
