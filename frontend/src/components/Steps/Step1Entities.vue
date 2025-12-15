<template>
  <div class="step1-entities">
    <div class="step-header">
      <h2>Step 1: 定义核心对象</h2>
      <p class="step-guide">请列出本系统需要管理的核心对象</p>
    </div>

    <!-- 基本信息和技术栈配置 -->
    <div class="form-section">
      <div class="section-header">
        <h3>基本信息</h3>
      </div>
      <div class="basic-info-card">
        <div class="info-field">
          <label>产品名称 *</label>
          <input
            v-model="localPRD.product_name"
            placeholder="请输入产品名称"
            @input="handleUpdate"
          />
        </div>
        <div class="info-field">
          <label>产品描述</label>
          <textarea
            :ref="el => setTextareaRef(el, 'description')"
            v-model="localPRD.description"
            placeholder="简要描述产品的功能和用途"
            rows="2"
            @input="(e) => { handleTextareaInput(e); handleUpdate(); }"
            class="auto-resize-textarea"
          ></textarea>
        </div>
      </div>
    </div>

    <!-- 技术栈配置 -->
    <div class="form-section">
      <TechStackConfig
        :tech-stack="localPRD.tech_stack"
        @update="handleTechStackUpdate"
      />
    </div>

    <div class="form-section">
      <div class="section-header">
        <h3>业务实体</h3>
        <button @click="addEntity" class="btn-add">+ 添加实体</button>
      </div>
      <div
        v-for="(entity, index) in localPRD.entities"
        :key="index"
        class="entity-card"
      >
        <div class="card-header">
          <input
            v-model="entity.name"
            placeholder="对象名称（如：合同、履约单）"
            @input="handleUpdate"
          />
          <button @click="removeEntity(index)" class="btn-remove">删除</button>
        </div>
        <textarea
          :ref="el => setTextareaRef(el, index)"
          v-model="entity.description"
          placeholder="对象描述：包含哪些关键信息？（如合同编号、客户名称…）"
          rows="2"
          @input="(e) => { handleTextareaInput(e); handleUpdate(); }"
          class="auto-resize-textarea"
        ></textarea>
        <div class="fields-list">
          <div class="fields-title">关键属性：</div>
          <div
            v-for="(field, fieldIndex) in entity.fields"
            :key="fieldIndex"
            class="field-item"
          >
            <input
              v-model="field.name"
              placeholder="属性名称"
              @input="handleUpdate"
            />
            <select v-model="field.type" @change="handleUpdate">
              <option value="string">文本</option>
              <option value="number">数字</option>
              <option value="date">日期</option>
              <option value="boolean">是/否</option>
              <option value="array">列表</option>
            </select>
            <button @click="removeField(index, fieldIndex)" class="btn-remove-small">×</button>
          </div>
          <button @click="addField(index)" class="btn-add-field">+ 添加属性</button>
        </div>
        
        <!-- 业务规则 -->
        <div class="business-rules">
          <div class="rules-title">业务规则：</div>
          <div
            v-for="(rule, ruleIndex) in entity.business_rules || []"
            :key="ruleIndex"
            class="rule-item"
          >
            <select v-model="rule.type" @change="handleUpdate">
              <option value="relation">关联规则</option>
              <option value="constraint">约束规则</option>
              <option value="validation">验证规则</option>
            </select>
            <input
              v-model="rule.description"
              placeholder="规则描述（如：履约必须关联有效合同）"
              @input="handleUpdate"
            />
            <button @click="removeRule(index, ruleIndex)" class="btn-remove-small">×</button>
          </div>
          <button @click="addRule(index)" class="btn-add-field">+ 添加业务规则</button>
        </div>
      </div>
    </div>

    <div class="step-actions">
      <button @click="handleComplete" class="btn-complete" :disabled="!canComplete">
        完成 Step 1
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import type { PRDData, Entity, TechStack } from '../../types/prd'
import { useAutoResizeTextarea } from '../../composables/useAutoResizeTextarea'
import TechStackConfig from '../TechStackConfig/TechStackConfig.vue'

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
  return localPRD.value.entities.length > 0 &&
         localPRD.value.entities.some(e => e.fields.length > 0)
})

const handleUpdate = () => {
  emit('update', { ...localPRD.value })
}

const addEntity = () => {
  if (!localPRD.value.entities) {
    localPRD.value.entities = []
  }
  localPRD.value.entities.push({
    name: '',
    description: '',
    fields: [],
    business_rules: []
  })
  handleUpdate()
}

const removeEntity = (index: number) => {
  localPRD.value.entities.splice(index, 1)
  handleUpdate()
}

const addField = (entityIndex: number) => {
  localPRD.value.entities[entityIndex].fields.push({
    name: '',
    type: 'string',
    required: true
  })
  handleUpdate()
}

const removeField = (entityIndex: number, fieldIndex: number) => {
  localPRD.value.entities[entityIndex].fields.splice(fieldIndex, 1)
  handleUpdate()
}

const addRule = (entityIndex: number) => {
  if (!localPRD.value.entities[entityIndex].business_rules) {
    localPRD.value.entities[entityIndex].business_rules = []
  }
  localPRD.value.entities[entityIndex].business_rules!.push({
    type: 'constraint',
    description: ''
  })
  handleUpdate()
}

const removeRule = (entityIndex: number, ruleIndex: number) => {
  localPRD.value.entities[entityIndex].business_rules!.splice(ruleIndex, 1)
  handleUpdate()
}

const handleTechStackUpdate = (techStack: TechStack) => {
  localPRD.value.tech_stack = techStack
  handleUpdate()
}

const handleComplete = () => {
  if (canComplete.value) {
    emit('complete')
  }
}
</script>

<style scoped>
.step1-entities {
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

.entity-card {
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

.fields-list {
  margin-top: 0.75rem;
}

.fields-title {
  font-size: 0.9rem;
  font-weight: 500;
  color: #666;
  margin-bottom: 0.5rem;
}

.field-item {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  align-items: center;
}

.field-item input {
  flex: 1;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}

.field-item select {
  width: 120px;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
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

.business-rules {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #e0e0e0;
}

.rules-title {
  font-size: 0.9rem;
  font-weight: 500;
  color: #666;
  margin-bottom: 0.5rem;
}

.rule-item {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  align-items: center;
}

.rule-item select {
  width: 120px;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}

.rule-item input {
  flex: 1;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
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

.basic-info-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 1rem;
  margin-bottom: 1rem;
}

.info-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.info-field:last-child {
  margin-bottom: 0;
}

.info-field label {
  font-size: 0.9rem;
  font-weight: 500;
  color: #333;
}

.info-field input {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
}

.info-field input:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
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

