<template>
  <div class="step2-workflow">
    <div class="step-header">
      <h2>Step 2: 描述业务流程</h2>
      <p class="step-guide">请描述履约申请的完整生命周期</p>
    </div>

    <!-- 工作流状态机定义 -->
    <div class="form-section">
      <div class="section-header">
        <h3>工作流状态机</h3>
        <button @click="addStateMachine" class="btn-add">+ 添加状态机</button>
      </div>
      <div
        v-for="(sm, index) in localPRD.state_machines"
        :key="index"
        class="state-machine-card"
      >
        <div class="card-header">
          <input
            v-model="sm.name"
            placeholder="状态机名称（如：履约申请流程）"
            @input="handleUpdate"
          />
          <button @click="removeStateMachine(index)" class="btn-remove">删除</button>
        </div>
        <textarea
          :ref="el => setTextareaRef(el, `sm-${index}`)"
          v-model="sm.description"
          placeholder="状态机描述"
          rows="2"
          @input="(e) => { handleTextareaInput(e); handleUpdate(); }"
          class="auto-resize-textarea"
        ></textarea>
        
        <!-- 状态定义 -->
        <div class="states-section">
          <div class="section-title">状态列表：</div>
          <div class="states-list">
            <div
              v-for="(state, stateIndex) in sm.states"
              :key="stateIndex"
              class="state-item"
            >
              <input
                v-model="sm.states[stateIndex]"
                placeholder="状态名称（如：草稿、待审批）"
                @input="handleUpdate"
              />
              <button @click="removeState(index, stateIndex)" class="btn-remove-small">×</button>
            </div>
            <button @click="addState(index)" class="btn-add-field">+ 添加状态</button>
          </div>
        </div>

        <!-- 状态转换定义 -->
        <div class="transitions-section">
          <div class="section-title">状态转换：</div>
          <div
            v-for="(transition, transIndex) in sm.transitions"
            :key="transIndex"
            class="transition-item"
          >
            <div class="transition-form">
              <div class="transition-header">
                <div class="state-select-group">
                  <label>起始状态</label>
                  <select v-model="transition.from_state" @change="handleUpdate">
                    <option value="">请选择</option>
                    <option v-for="state in sm.states" :key="state" :value="state">{{ state }}</option>
                  </select>
                </div>
                <span class="arrow-horizontal">→</span>
                <div class="state-select-group">
                  <label>目标状态</label>
                  <select v-model="transition.to_state" @change="handleUpdate">
                    <option value="">请选择</option>
                    <option v-for="state in sm.states" :key="state" :value="state">{{ state }}</option>
                  </select>
                </div>
                <button @click="removeTransition(index, transIndex)" class="btn-remove-small">×</button>
              </div>
              <div class="transition-actions">
                <div class="action-group">
                  <label>触发事件</label>
                  <input
                    v-model="transition.trigger_event"
                    placeholder="如：用户点击提交按钮"
                    @input="handleUpdate"
                  />
                </div>
                <div class="action-group">
                  <label>执行角色</label>
                  <select v-model="transition.role" @change="handleUpdate">
                    <option value="">请选择</option>
                    <option v-for="role in localPRD.roles" :key="role.name" :value="role.name">{{ role.name }}</option>
                  </select>
                </div>
              </div>
            </div>
          </div>
          <button @click="addTransition(index)" class="btn-add-field">+ 添加状态转换</button>
        </div>

        <!-- 状态图预览 -->
        <div v-if="sm.states.length > 0" class="state-diagram">
          <div class="section-title">状态图预览：</div>
          <StateMachineVisualizer :state-machine="sm" />
        </div>
      </div>
    </div>

    <!-- 角色定义 -->
    <div class="form-section">
      <div class="section-header">
        <h3>用户角色</h3>
        <button @click="addRole" class="btn-add">+ 添加角色</button>
      </div>
      <div
        v-for="(role, index) in localPRD.roles"
        :key="index"
        class="role-card"
      >
        <div class="card-header">
          <input
            v-model="role.name"
            placeholder="角色名称（如：申请人、审批人）"
            @input="handleUpdate"
          />
          <button @click="removeRole(index)" class="btn-remove">删除</button>
        </div>
        <textarea
          :ref="el => setTextareaRef(el, `role-${index}`)"
          v-model="role.description"
          placeholder="角色描述（如：只有法务能审批）"
          rows="2"
          @input="(e) => { handleTextareaInput(e); handleUpdate(); }"
          class="auto-resize-textarea"
        ></textarea>
      </div>
    </div>

    <div class="step-actions">
      <button @click="handleComplete" class="btn-complete" :disabled="!canComplete">
        完成 Step 2
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, nextTick } from 'vue'
import type { PRDData, StateMachine, Role } from '../../types/prd'
import StateMachineVisualizer from '../StateMachineVisualizer/StateMachineVisualizer.vue'
import { useAutoResizeTextarea } from '../../composables/useAutoResizeTextarea'

const props = defineProps<{
  prdData: PRDData
}>()

const emit = defineEmits<{
  'update': [prd: PRDData]
  'complete': []
}>()

const localPRD = ref<PRDData>({ ...props.prdData })
const { setTextareaRef, handleTextareaInput, resizeAllTextareas } = useAutoResizeTextarea()

watch(() => props.prdData, (newData) => {
  localPRD.value = { ...newData }
  resizeAllTextareas()
}, { deep: true })

const canComplete = computed(() => {
  return localPRD.value.state_machines.length > 0 &&
         localPRD.value.state_machines.some(sm => sm.transitions.length > 0)
})

const handleUpdate = () => {
  emit('update', { ...localPRD.value })
}

const addStateMachine = () => {
  if (!localPRD.value.state_machines) {
    localPRD.value.state_machines = []
  }
  localPRD.value.state_machines.push({
    name: '',
    description: '',
    states: [],
    transitions: []
  })
  handleUpdate()
}

const removeStateMachine = (index: number) => {
  localPRD.value.state_machines.splice(index, 1)
  handleUpdate()
}

const addState = (smIndex: number) => {
  localPRD.value.state_machines[smIndex].states.push('')
  handleUpdate()
}

const removeState = (smIndex: number, stateIndex: number) => {
  const state = localPRD.value.state_machines[smIndex].states[stateIndex]
  // 移除相关的转换
  localPRD.value.state_machines[smIndex].transitions = 
    localPRD.value.state_machines[smIndex].transitions.filter(
      t => t.from_state !== state && t.to_state !== state
    )
  localPRD.value.state_machines[smIndex].states.splice(stateIndex, 1)
  handleUpdate()
}

const addTransition = (smIndex: number) => {
  localPRD.value.state_machines[smIndex].transitions.push({
    from_state: '',
    to_state: '',
    trigger_event: ''
  })
  handleUpdate()
}

const removeTransition = (smIndex: number, transIndex: number) => {
  localPRD.value.state_machines[smIndex].transitions.splice(transIndex, 1)
  handleUpdate()
}

const addRole = () => {
  if (!localPRD.value.roles) {
    localPRD.value.roles = []
  }
  localPRD.value.roles.push({
    name: '',
    description: '',
    permissions: []
  })
  handleUpdate()
}

const removeRole = (index: number) => {
  localPRD.value.roles.splice(index, 1)
  handleUpdate()
}

const handleComplete = () => {
  if (canComplete.value) {
    emit('complete')
  }
}
</script>

<style scoped>
.step2-workflow {
  padding: 0;
}

.step-header {
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #e0e0e0;
}

.step-header h2 {
  font-size: 1.5rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.step-guide {
  font-size: 1rem;
  color: #666;
  font-style: italic;
}

.form-section {
  margin-bottom: 2rem;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.section-header h3 {
  font-size: 1.1rem;
  color: #333;
}

.btn-add {
  padding: 0.4rem 0.8rem;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
}

.btn-add:hover {
  background: #0056b3;
}

.state-machine-card,
.role-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 1rem;
  margin-bottom: 1rem;
}

.card-header {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.card-header input {
  flex: 1;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
}

.btn-remove {
  padding: 0.4rem 0.8rem;
  background: #dc3545;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
}

.btn-remove:hover {
  background: #c82333;
}

.section-title {
  font-size: 0.9rem;
  font-weight: 500;
  color: #666;
  margin-bottom: 0.5rem;
}

.states-list {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.state-item {
  display: flex;
  gap: 0.5rem;
  align-items: center;
}

.state-item input {
  flex: 1;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}

.transition-item {
  margin-bottom: 1rem;
  padding: 0.75rem;
  background: #f8f9fa;
  border-radius: 6px;
  border: 1px solid #e0e0e0;
}

.transition-form {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.transition-header {
  display: flex;
  align-items: flex-end;
  gap: 1rem;
  position: relative;
}

.state-select-group {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  flex: 1;
}

.state-select-group label {
  font-size: 0.75rem;
  color: #666;
  font-weight: 500;
}

.state-select-group select {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
  background: white;
}

.arrow-horizontal {
  color: #007bff;
  font-weight: 600;
  font-size: 1.2rem;
  margin-bottom: 0.25rem;
  flex-shrink: 0;
}

.transition-header .btn-remove-small {
  margin-left: auto;
  margin-bottom: 0.25rem;
}

.transition-actions {
  display: flex;
  gap: 1rem;
  padding-left: 0;
}

.action-group {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  flex: 1;
}

.action-group label {
  font-size: 0.75rem;
  color: #666;
  font-weight: 500;
}

.action-group input,
.action-group select {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
  background: white;
}

.action-group input {
  width: 100%;
}

.btn-remove-small {
  width: 24px;
  height: 24px;
  padding: 0;
  background: #dc3545;
  color: white;
  border: none;
  border-radius: 50%;
  cursor: pointer;
  font-size: 1rem;
  line-height: 1;
}

.btn-remove-small:hover {
  background: #c82333;
}

.btn-add-field {
  padding: 0.3rem 0.6rem;
  background: #28a745;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.8rem;
  margin-top: 0.5rem;
}

.btn-add-field:hover {
  background: #218838;
}

.state-diagram {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #e0e0e0;
}

.step-actions {
  margin-top: 2rem;
  padding-top: 1rem;
  border-top: 1px solid #e0e0e0;
  text-align: right;
}

.btn-complete {
  padding: 0.75rem 2rem;
  background: #28a745;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
}

.btn-complete:hover:not(:disabled) {
  background: #218838;
}

.btn-complete:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.auto-resize-textarea {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
  font-family: inherit;
  resize: none;
  overflow: hidden;
  line-height: 1.5;
  min-height: calc(1.5em * 2 + 1rem);
}

.auto-resize-textarea:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
}
</style>

