<template>
  <div class="step-wizard">
    <div class="step-items">
      <div
        v-for="(step, index) in steps"
        :key="index"
        :class="['step-item', getStepClass(step, index), { collapsed: collapsedSteps[index] }]"
        @click="handleStepClick(step, index)"
      >
        <div class="step-number">
          <span v-if="step.status === 'completed'">✓</span>
          <span v-else>{{ index + 1 }}</span>
        </div>
        <div v-if="!collapsedSteps[index]" class="step-content">
          <div class="step-title">{{ step.title.split(':')[0] }}</div>
          <div class="step-description">{{ step.description }}</div>
        </div>
        <button 
          v-if="!collapsedSteps[index]"
          class="step-toggle"
          @click.stop="toggleStep(index)"
          :title="'收缩'"
        >
          <span class="toggle-icon">◀</span>
        </button>
        <button 
          v-else
          class="step-toggle"
          @click.stop="toggleStep(index)"
          :title="step.title"
        >
          <span class="toggle-icon">▶</span>
        </button>
        <div v-if="step.status === 'locked' && !collapsedSteps[index]" class="step-lock">🔒</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'

interface Step {
  title: string
  description: string
  status: 'pending' | 'active' | 'completed' | 'locked'
}

const props = defineProps<{
  currentStep: number
  stepCompletion: {
    step1: boolean
    step2: boolean
    step3: boolean
  }
}>()

const emit = defineEmits<{
  'step-change': [step: number]
}>()

// 每个书签的独立展开/收缩状态
const collapsedSteps = ref<boolean[]>([false, false, false])

const toggleStep = (index: number) => {
  collapsedSteps.value[index] = !collapsedSteps.value[index]
}

const steps = computed<Step[]>(() => [
  {
    title: 'Step 1: 定义核心对象',
    description: '业务实体和规则',
    status: getStepStatus(0)
  },
  {
    title: 'Step 2: 描述业务流程',
    description: '工作流与事件',
    status: getStepStatus(1)
  },
  {
    title: 'Step 3: 确认系统能力',
    description: '自动推导与确认',
    status: getStepStatus(2)
  }
])

function getStepStatus(index: number): Step['status'] {
  if (index === props.currentStep) {
    return 'active'
  }
  if (index < props.currentStep) {
    return 'completed'
  }
  // 检查是否可以解锁
  if (index === 1 && props.stepCompletion.step1) {
    return 'pending'
  }
  if (index === 2 && props.stepCompletion.step2) {
    return 'pending'
  }
  return 'locked'
}

function getStepClass(step: Step, index: number) {
  return {
    active: step.status === 'active',
    completed: step.status === 'completed',
    locked: step.status === 'locked',
    pending: step.status === 'pending'
  }
}

function handleStepClick(step: Step, index: number) {
  if (step.status === 'locked') {
    return
  }
  emit('step-change', index)
}
</script>

<style scoped>
.step-wizard {
  position: relative;
  background: transparent;
  overflow: visible;
}

.step-items {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
  padding: 0.4rem;
}

.step-item {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  min-width: 140px;
  width: fit-content;
  border-radius: 0 6px 6px 0;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
  border-left: none;
  background: white;
  position: relative;
  box-shadow: -2px 0 6px rgba(0, 0, 0, 0.08);
  z-index: 1;
}

.step-item.collapsed {
  min-width: 40px;
  width: 40px;
  padding: 0.5rem;
  justify-content: center;
}

.step-item:hover:not(.locked) {
  transform: translateX(2px);
  box-shadow: -4px 0 12px rgba(0, 0, 0, 0.15);
  z-index: 2;
}

.step-item.active {
  background: #e7f3ff;
  border-color: #007bff;
  border-left: 2px solid #007bff;
  z-index: 3;
}

.step-item.completed {
  background: #f0f9f4;
  border-color: #28a745;
}

.step-item.locked {
  opacity: 0.5;
  cursor: not-allowed;
  background: #f5f5f5;
}

.step-item.collapsed:hover:not(.locked) {
  transform: translateX(2px);
  box-shadow: -4px 0 12px rgba(0, 0, 0, 0.15);
  z-index: 2;
}

.step-item.collapsed.active {
  background: #e7f3ff;
  border-color: #007bff;
  border-left: 2px solid #007bff;
  z-index: 3;
}

.step-item.collapsed.completed {
  background: #f0f9f4;
  border-color: #28a745;
}

.step-item.collapsed.locked {
  opacity: 0.5;
  cursor: not-allowed;
  background: #f5f5f5;
}

.step-toggle {
  margin-left: auto;
  width: 18px;
  height: 18px;
  background: #f8f9fa;
  border: 1px solid #e0e0e0;
  border-radius: 3px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: all 0.2s;
  padding: 0;
}

.step-toggle:hover {
  background: #e9ecef;
}

.step-item.collapsed .step-toggle {
  margin-left: 0;
}

.toggle-icon {
  font-size: 0.6rem;
  color: #666;
  font-weight: bold;
}

.step-number {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 0.75rem;
  flex-shrink: 0;
}

.step-item.active .step-number {
  background: #007bff;
  color: white;
}

.step-item.completed .step-number {
  background: #28a745;
  color: white;
}

.step-item.pending .step-number,
.step-item.locked .step-number {
  background: #6c757d;
  color: white;
}

.step-content {
  flex: 1;
  text-align: left;
  min-width: 0;
}

.step-title {
  font-weight: 600;
  font-size: 0.8rem;
  color: #333;
  margin-bottom: 0.1rem;
  line-height: 1.2;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.step-description {
  font-size: 0.7rem;
  color: #666;
  line-height: 1.2;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.step-lock {
  font-size: 0.75rem;
  margin-left: 0.3rem;
  flex-shrink: 0;
}
</style>

