<template>
  <div class="structured-form">
    <div class="form-section">
      <h3>基本信息</h3>
      <div class="form-group">
        <label>产品名称 *</label>
        <input
          v-model="localPRD.product_name"
          type="text"
          placeholder="请输入产品名称"
          @input="handleUpdate"
        />
      </div>
      <div class="form-group">
        <label>产品描述</label>
        <textarea
          v-model="localPRD.description"
          placeholder="请输入产品描述"
          rows="3"
          @input="handleUpdate"
        ></textarea>
      </div>
    </div>

    <div class="form-section">
      <div class="section-header">
        <h3>业务实体（数据驱动）</h3>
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
            placeholder="实体名称"
            @input="handleUpdate"
          />
          <button @click="removeEntity(index)" class="btn-remove">删除</button>
        </div>
        <textarea
          v-model="entity.description"
          placeholder="实体描述"
          rows="2"
          @input="handleUpdate"
        ></textarea>
        <div class="fields-list">
          <div
            v-for="(field, fieldIndex) in entity.fields"
            :key="fieldIndex"
            class="field-item"
          >
            <input
              v-model="field.name"
              placeholder="字段名"
              @input="handleUpdate"
            />
            <select v-model="field.type" @change="handleUpdate">
              <option value="string">字符串</option>
              <option value="number">数字</option>
              <option value="date">日期</option>
              <option value="boolean">布尔值</option>
              <option value="array">数组</option>
            </select>
            <button @click="removeField(index, fieldIndex)" class="btn-remove-small">×</button>
          </div>
          <button @click="addField(index)" class="btn-add-field">+ 添加字段</button>
        </div>
      </div>
    </div>

    <div class="form-section">
      <div class="section-header">
        <h3>API接口（API驱动）</h3>
        <button @click="addAPI" class="btn-add">+ 添加API</button>
      </div>
      <div
        v-for="(api, index) in localPRD.apis"
        :key="index"
        class="api-card"
      >
        <div class="card-header">
          <input
            v-model="api.name"
            placeholder="API名称"
            @input="handleUpdate"
          />
          <button @click="removeAPI(index)" class="btn-remove">删除</button>
        </div>
        <div class="form-row">
          <select v-model="api.method" @change="handleUpdate">
            <option value="GET">GET</option>
            <option value="POST">POST</option>
            <option value="PUT">PUT</option>
            <option value="PATCH">PATCH</option>
            <option value="DELETE">DELETE</option>
          </select>
          <input
            v-model="api.path"
            placeholder="/api/path"
            @input="handleUpdate"
          />
        </div>
        <textarea
          v-model="api.description"
          placeholder="API描述"
          rows="2"
          @input="handleUpdate"
        ></textarea>
      </div>
    </div>

    <div class="form-section">
      <div class="section-header">
        <h3>UI事件（事件驱动）</h3>
        <button @click="addUIEvent" class="btn-add">+ 添加页面</button>
      </div>
      <div
        v-for="(uiEvent, index) in localPRD.ui_events"
        :key="index"
        class="ui-event-card"
      >
        <div class="card-header">
          <input
            v-model="uiEvent.page"
            placeholder="页面名称"
            @input="handleUpdate"
          />
          <button @click="removeUIEvent(index)" class="btn-remove">删除</button>
        </div>
        <div
          v-for="(event, eventIndex) in uiEvent.events"
          :key="eventIndex"
          class="event-item"
        >
          <input
            v-model="uiEvent.events[eventIndex]"
            placeholder="事件描述，如：点击提交 → 调用API → 跳转"
            @input="handleUpdate"
          />
          <button @click="removeEvent(index, eventIndex)" class="btn-remove-small">×</button>
        </div>
        <button @click="addEvent(index)" class="btn-add-field">+ 添加事件</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import type { PRDData, Entity, API, UIEvent } from '../../types/prd'

const props = defineProps<{
  prdData: PRDData
}>()

const emit = defineEmits<{
  'update': [prd: PRDData]
}>()

const localPRD = ref<PRDData>({ ...props.prdData })

watch(() => props.prdData, (newData) => {
  localPRD.value = { ...newData }
}, { deep: true })

const handleUpdate = () => {
  emit('update', { ...localPRD.value })
}

const addEntity = () => {
  localPRD.value.entities.push({
    name: '',
    description: '',
    fields: []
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

const addAPI = () => {
  localPRD.value.apis.push({
    name: '',
    method: 'POST',
    path: '',
    description: ''
  })
  handleUpdate()
}

const removeAPI = (index: number) => {
  localPRD.value.apis.splice(index, 1)
  handleUpdate()
}

const addUIEvent = () => {
  localPRD.value.ui_events.push({
    page: '',
    description: '',
    events: []
  })
  handleUpdate()
}

const removeUIEvent = (index: number) => {
  localPRD.value.ui_events.splice(index, 1)
  handleUpdate()
}

const addEvent = (uiEventIndex: number) => {
  localPRD.value.ui_events[uiEventIndex].events.push('')
  handleUpdate()
}

const removeEvent = (uiEventIndex: number, eventIndex: number) => {
  localPRD.value.ui_events[uiEventIndex].events.splice(eventIndex, 1)
  handleUpdate()
}
</script>

<style scoped>
.structured-form {
  padding: 0;
}

.form-section {
  margin-bottom: 2rem;
}

.form-section h3 {
  font-size: 1.1rem;
  margin-bottom: 1rem;
  color: #333;
  font-weight: 600;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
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

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
  color: #555;
  font-weight: 500;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
  font-family: inherit;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #007bff;
}

.entity-card,
.api-card,
.ui-event-card {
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

.form-row {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.form-row select {
  width: 100px;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
}

.form-row input {
  flex: 1;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
}

.event-item {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  align-items: center;
}

.event-item input {
  flex: 1;
  padding: 0.4rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}
</style>

