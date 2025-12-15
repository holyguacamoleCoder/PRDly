import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { PRDData } from '../types/prd'
import { prdApi } from '../services/api'

export const usePRDStore = defineStore('prd', () => {
  const currentPRD = ref<PRDData | null>(null)
  const isLoading = ref(false)
  const error = ref<string | null>(null)
  const currentStep = ref(0) // 0: Step1, 1: Step2, 2: Step3

  // 初始化默认PRD
  const initDefaultPRD = (): PRDData => {
    return {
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
    }
  }

  // 步骤完成状态
  const stepCompletion = computed(() => {
    if (!currentPRD.value) {
      return { step1: false, step2: false, step3: false }
    }
    return currentPRD.value.step_completion || { step1: false, step2: false, step3: false }
  })

  // 验证步骤
  const validateStep = (step: number): boolean => {
    if (!currentPRD.value) return false
    
    switch (step) {
      case 0: // Step 1: 至少一个实体，且实体有字段
        return currentPRD.value.entities.length > 0 &&
               currentPRD.value.entities.some(e => e.fields.length > 0)
      case 1: // Step 2: 至少一个状态机，且状态机有转换
        return currentPRD.value.state_machines.length > 0 &&
               currentPRD.value.state_machines.some(sm => sm.transitions.length > 0)
      case 2: // Step 3: 至少确认一个推导项
        return (currentPRD.value.apis?.some(a => !a.auto_generated || a.source) ||
                currentPRD.value.ui_events?.some(u => !u.auto_generated || u.source)) || false
      default:
        return false
    }
  }

  // 更新步骤完成状态
  const updateStepCompletion = (step: number, completed: boolean) => {
    if (!currentPRD.value) return
    
    if (!currentPRD.value.step_completion) {
      currentPRD.value.step_completion = { step1: false, step2: false, step3: false }
    }
    
    if (step === 0) {
      currentPRD.value.step_completion.step1 = completed
    } else if (step === 1) {
      currentPRD.value.step_completion.step2 = completed
    } else if (step === 2) {
      currentPRD.value.step_completion.step3 = completed
    }
  }

  // 设置当前步骤
  const setCurrentStep = (step: number) => {
    if (step < 0 || step > 2) return
    
    // 检查是否可以切换到该步骤
    if (step === 1 && !stepCompletion.value.step1) return
    if (step === 2 && !stepCompletion.value.step2) return
    
    currentStep.value = step
  }

  // 解锁下一步
  const unlockNextStep = () => {
    const isValid = validateStep(currentStep.value)
    if (isValid) {
      updateStepCompletion(currentStep.value, true)
      if (currentStep.value < 2) {
        currentStep.value++
      }
    }
  }

  // 加载PRD
  const loadPRD = async (id: string) => {
    isLoading.value = true
    error.value = null
    try {
      const response = await prdApi.get(id)
      currentPRD.value = response.data
    } catch (err: any) {
      error.value = err.message || '加载PRD失败'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  // 创建新PRD
  const createPRD = async (prdData: PRDData) => {
    isLoading.value = true
    error.value = null
    try {
      const response = await prdApi.create(prdData)
      currentPRD.value = { ...prdData, id: response.data.id }
      return response.data.id
    } catch (err: any) {
      error.value = err.message || '创建PRD失败'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  // 更新PRD
  const updatePRD = async (prdData: PRDData) => {
    if (!prdData.id) {
      throw new Error('PRD ID不存在')
    }
    isLoading.value = true
    error.value = null
    try {
      await prdApi.update(prdData.id, prdData)
      currentPRD.value = prdData
    } catch (err: any) {
      error.value = err.message || '更新PRD失败'
      throw err
    } finally {
      isLoading.value = false
    }
  }

  // 保存PRD（自动判断创建或更新）
  const savePRD = async (prdData: PRDData) => {
    if (prdData.id) {
      return updatePRD(prdData)
    } else {
      return createPRD(prdData)
    }
  }

  // 设置当前PRD
  const setCurrentPRD = (prd: PRDData | null) => {
    currentPRD.value = prd
  }

  // 初始化新PRD
  const initNewPRD = () => {
    currentPRD.value = initDefaultPRD()
  }

  return {
    currentPRD,
    isLoading,
    error,
    currentStep,
    stepCompletion,
    loadPRD,
    createPRD,
    updatePRD,
    savePRD,
    setCurrentPRD,
    initNewPRD,
    validateStep,
    updateStepCompletion,
    setCurrentStep,
    unlockNextStep
  }
})

