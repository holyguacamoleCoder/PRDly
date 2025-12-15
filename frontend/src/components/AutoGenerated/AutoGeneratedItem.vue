<template>
  <div class="auto-generated-item" :class="{ confirmed: isConfirmed }">
    <div class="item-header">
      <div class="item-source">
        <span class="source-icon">🤖</span>
        <span class="source-text">{{ item.source || '自动生成' }}</span>
      </div>
      <div class="item-actions">
        <button
          v-if="!isConfirmed"
          @click="handleConfirm"
          class="btn-confirm"
        >
          确认
        </button>
        <button
          v-if="!isConfirmed"
          @click="handleReject"
          class="btn-reject"
        >
          拒绝
        </button>
        <button
          v-if="isConfirmed"
          @click="isEditing = !isEditing"
          class="btn-edit"
        >
          {{ isEditing ? '取消编辑' : '编辑' }}
        </button>
      </div>
    </div>
    
    <div v-if="isConfirmed && isEditing" class="item-edit">
      <slot name="edit-form"></slot>
    </div>
    
    <div v-else class="item-content">
      <slot></slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const props = defineProps<{
  item: {
    source?: string
    auto_generated?: boolean
  }
  defaultConfirmed?: boolean
}>()

const emit = defineEmits<{
  'confirm': []
  'reject': []
}>()

const isConfirmed = ref(props.defaultConfirmed || false)
const isEditing = ref(false)

const handleConfirm = () => {
  isConfirmed.value = true
  emit('confirm')
}

const handleReject = () => {
  emit('reject')
}
</script>

<style scoped>
.auto-generated-item {
  background: #fff3cd;
  border: 2px solid #ffc107;
  border-radius: 6px;
  padding: 1rem;
  margin-bottom: 1rem;
}

.auto-generated-item.confirmed {
  background: white;
  border-color: #28a745;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.75rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid #e0e0e0;
}

.item-source {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.source-icon {
  font-size: 1.2rem;
}

.source-text {
  font-size: 0.85rem;
  color: #666;
  font-style: italic;
}

.item-actions {
  display: flex;
  gap: 0.5rem;
}

.btn-confirm,
.btn-reject,
.btn-edit {
  padding: 0.4rem 0.8rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
}

.btn-confirm {
  background: #28a745;
  color: white;
}

.btn-confirm:hover {
  background: #218838;
}

.btn-reject {
  background: #dc3545;
  color: white;
}

.btn-reject:hover {
  background: #c82333;
}

.btn-edit {
  background: #007bff;
  color: white;
}

.btn-edit:hover {
  background: #0056b3;
}

.item-content {
  color: #333;
}

.item-edit {
  margin-top: 0.75rem;
}
</style>

