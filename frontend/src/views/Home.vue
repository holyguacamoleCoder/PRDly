<template>
  <div class="home-container">
    <header class="header">
      <h1>结构化 PRD 生成系统</h1>
      <div class="header-actions">
        <label class="btn btn-secondary" style="cursor: pointer;">
          <input
            type="file"
            accept=".json,.yaml,.yml"
            @change="handleImport"
            style="display: none;"
          />
          导入文件
        </label>
        <button @click="handleSave" class="btn btn-primary" :disabled="isSaving">
          {{ isSaving ? '保存中...' : '保存' }}
        </button>
      </div>
    </header>
    <div class="main-content">
      <!-- 浮动书签导航 -->
      <div class="floating-steps">
        <StepWizard
          :current-step="prdStore.currentStep"
          :step-completion="prdStore.stepCompletion"
          @step-change="handleStepChange"
        />
      </div>
      
      <!-- 主内容区 -->
      <div class="content-panel">
        <!-- 左侧：业务流程回顾（可拖拽调整宽度） -->
        <div 
          class="left-panel" 
          :class="{ resizing: isResizing }"
          :style="{ width: leftPanelWidth + 'px' }"
        >
          <div class="left-panel-content">
            <BusinessFlowReview :prd-data="currentPRD" />
          </div>
        </div>
        
        <!-- 可拖拽分隔条 -->
        <div 
          class="resizer"
          @mousedown="startResize"
        ></div>
        
        <!-- 右侧：当前步骤表单 -->
        <div class="right-panel">
          <div class="step-content">
            <!-- Step 1: 业务实体 -->
            <Step1Entities
              v-if="prdStore.currentStep === 0"
              :prd-data="currentPRD"
              @update="handleFormUpdate"
              @complete="handleStepComplete"
            />
            
            <!-- Step 2: 工作流 -->
            <Step2Workflow
              v-if="prdStore.currentStep === 1"
              :prd-data="currentPRD"
              @update="handleFormUpdate"
              @complete="handleStepComplete"
            />
            
            <!-- Step 3: 系统实现 -->
            <Step3Implementation
              v-if="prdStore.currentStep === 2"
              :prd-data="currentPRD"
              @update="handleFormUpdate"
              @complete="handleStepComplete"
              @export="handleExport"
            />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { usePRDStore } from '../stores/prd'
import StepWizard from '../components/StepWizard/StepWizard.vue'
import BusinessFlowReview from '../components/BusinessFlowReview/BusinessFlowReview.vue'
import Step1Entities from '../components/Steps/Step1Entities.vue'
import Step2Workflow from '../components/Steps/Step2Workflow.vue'
import Step3Implementation from '../components/Steps/Step3Implementation.vue'
import { exportApi, importApi } from '../services/api'
import type { PRDData } from '../types/prd'

const prdStore = usePRDStore()
const isSaving = ref(false)
const leftPanelWidth = ref(400) // 左侧面板宽度
const isResizing = ref(false) // 是否正在调整大小

const startResize = (e: MouseEvent) => {
  e.preventDefault()
  isResizing.value = true
  const startX = e.clientX
  const startWidth = leftPanelWidth.value
  
  const doResize = (e: MouseEvent) => {
    if (!isResizing.value) return
    const diff = e.clientX - startX
    const newWidth = startWidth + diff
    // 限制最小和最大宽度
    if (newWidth >= 200 && newWidth <= 800) {
      leftPanelWidth.value = newWidth
    }
  }
  
  const stopResize = () => {
    isResizing.value = false
    document.removeEventListener('mousemove', doResize)
    document.removeEventListener('mouseup', stopResize)
    document.body.style.cursor = ''
    document.body.style.userSelect = ''
  }
  
  document.body.style.cursor = 'col-resize'
  document.body.style.userSelect = 'none'
  document.addEventListener('mousemove', doResize)
  document.addEventListener('mouseup', stopResize)
}

const currentPRD = computed(() => prdStore.currentPRD || {
  product_name: '新PRD',
  description: '',
  tech_stack: {
    backend_framework: 'FastAPI',
    backend_language: 'Python',
    frontend_framework: 'Vue 3',
    frontend_language: 'TypeScript',
    state_management: 'Pinia',
    database_orm: 'SQLAlchemy',
    database_type: 'PostgreSQL',
    api_style: 'REST'
  },
  entities: [],
  apis: [],
  ui_events: [],
  data_relations: [],
  state_machines: [],
  roles: [],
  step_completion: {
    step1: false,
    step2: false,
    step3: false
  }
})

onMounted(() => {
  prdStore.initNewPRD()
})

const handleStepChange = (step: number) => {
  prdStore.setCurrentStep(step)
}

const handleFormUpdate = (updatedPRD: PRDData) => {
  prdStore.setCurrentPRD(updatedPRD)
  // 自动验证并更新步骤完成状态
  const isValid = prdStore.validateStep(prdStore.currentStep)
  prdStore.updateStepCompletion(prdStore.currentStep, isValid)
}

const handleStepComplete = () => {
  prdStore.unlockNextStep()
}

const handleSave = async () => {
  isSaving.value = true
  try {
    await prdStore.savePRD(currentPRD.value)
    alert('保存成功！')
  } catch (error: any) {
    alert('保存失败：' + error.message)
  } finally {
    isSaving.value = false
  }
}

const handleImport = async (event: Event) => {
  const target = event.target as HTMLInputElement
  const file = target.files?.[0]
  if (!file) return

  try {
    const fileName = file.name.toLowerCase()
    let response

    if (fileName.endsWith('.json')) {
      response = await importApi.importJson(file)
    } else if (fileName.endsWith('.yaml') || fileName.endsWith('.yml')) {
      response = await importApi.importYaml(file)
    } else {
      alert('不支持的文件格式，请使用 .json 或 .yaml 文件')
      return
    }

    const importedData = response.data
    
    // 更新PRD数据
    prdStore.setCurrentPRD(importedData)
    
    // 根据导入的数据设置当前步骤
    if (importedData.step_completion) {
      if (importedData.step_completion.step3) {
        prdStore.setCurrentStep(2)
      } else if (importedData.step_completion.step2) {
        prdStore.setCurrentStep(1)
      } else if (importedData.step_completion.step1) {
        prdStore.setCurrentStep(0)
      }
    }
    
    // 更新步骤完成状态
    if (importedData.step_completion) {
      prdStore.updateStepCompletion(0, importedData.step_completion.step1)
      prdStore.updateStepCompletion(1, importedData.step_completion.step2)
      prdStore.updateStepCompletion(2, importedData.step_completion.step3)
    }
    
    alert('导入成功！数据已自动填充到表单中。')
    
    // 清空文件输入，以便可以重复选择同一文件
    target.value = ''
  } catch (error: any) {
    console.error('导入错误详情:', error)
    console.error('错误响应:', error.response)
    console.error('错误消息:', error.message)
    console.error('请求URL:', error.config?.url)
    const errorMsg = error.response?.data?.detail || error.message || error.toString() || '未知错误'
    alert(`导入失败：${errorMsg}\n\n请检查：\n1. 后端服务是否运行在 http://localhost:8000\n2. 浏览器控制台是否有更多错误信息`)
    target.value = ''
  }
}

const handleExport = async (format: 'json' | 'yaml' | 'cursor') => {
  try {
    let response
    if (format === 'json') {
      response = await exportApi.exportJson(currentPRD.value)
    } else if (format === 'yaml') {
      response = await exportApi.exportYaml(currentPRD.value)
    } else {
      response = await exportApi.exportCursorPrompt(currentPRD.value)
    }
    
    const blob = new Blob([response.data])
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `prd.${format === 'cursor' ? 'txt' : format}`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (error: any) {
    alert('导出失败：' + error.message)
  }
}
</script>


<style scoped>
.home-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 2rem;
  background: #fff;
  border-bottom: 1px solid #e0e0e0;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  flex-shrink: 0;
}

.header h1 {
  font-size: 1.5rem;
  font-weight: 600;
  color: #333;
}

.header-actions {
  display: flex;
  gap: 0.5rem;
}

.btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.btn-primary {
  background: #007bff;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background: #0056b3;
}

.btn-secondary {
  background: #6c757d;
  color: white;
}

.btn-secondary:hover {
  background: #545b62;
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.main-content {
  position: relative;
  display: flex;
  flex: 1;
  overflow: hidden;
}

.floating-steps {
  position: fixed;
  bottom: 20px;
  left: 5px;
  z-index: 100;
  background: transparent;
  max-width: calc(100vw - 40px);
}

.content-panel {
  display: flex;
  flex: 1;
  overflow: hidden;
  margin-left: 0;
}

.left-panel {
  position: relative;
  border-right: 1px solid #e0e0e0;
  overflow: hidden;
  flex-shrink: 0;
  background: white;
  min-width: 200px;
  max-width: 800px;
  transition: width 0.2s ease;
}

.left-panel.resizing {
  transition: none;
}

.left-panel-content {
  width: 100%;
  height: 100%;
  overflow-y: auto;
}

.resizer {
  width: 4px;
  background: #e0e0e0;
  cursor: col-resize;
  flex-shrink: 0;
  position: relative;
  transition: background 0.2s;
}

.resizer:hover {
  background: #007bff;
}

.resizer::before {
  content: '';
  position: absolute;
  left: -2px;
  right: -2px;
  top: 0;
  bottom: 0;
  cursor: col-resize;
}

.right-panel {
  flex: 1;
  overflow-y: auto;
  background: #f8f9fa;
}

.step-content {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}
</style>
