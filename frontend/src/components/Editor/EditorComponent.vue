<template>
  <div class="editor-container">
    <div class="editor-toolbar">
      <span class="editor-title">PRD文档编辑</span>
      <div class="toolbar-actions">
        <button @click="toggleView" class="toolbar-btn">
          {{ viewMode === 'edit' ? '预览' : '编辑' }}
        </button>
      </div>
    </div>
    <div class="editor-content">
      <textarea
        v-if="viewMode === 'edit'"
        v-model="localContent"
        @input="handleInput"
        class="text-editor"
        placeholder="在此输入PRD文档内容（支持Markdown格式）..."
      ></textarea>
      <div
        v-else
        class="preview"
        v-html="renderedContent"
      ></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { marked } from 'marked'

const props = defineProps<{
  modelValue: string
}>()

const emit = defineEmits<{
  'update:modelValue': [value: string]
  'update': [value: string]
}>()

const viewMode = ref<'edit' | 'preview'>('edit')
const localContent = ref(props.modelValue || '')

watch(() => props.modelValue, (newValue) => {
  localContent.value = newValue
})

const handleInput = () => {
  emit('update:modelValue', localContent.value)
  emit('update', localContent.value)
}

const toggleView = () => {
  viewMode.value = viewMode.value === 'edit' ? 'preview' : 'edit'
}

const renderedContent = computed(() => {
  return marked(localContent.value || '')
})
</script>

<style scoped>
.editor-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: #fff;
}

.editor-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 1rem;
  background: #f8f9fa;
  border-bottom: 1px solid #e0e0e0;
}

.editor-title {
  font-size: 0.9rem;
  color: #333;
  font-weight: 500;
}

.toolbar-actions {
  display: flex;
  gap: 0.5rem;
}

.toolbar-btn {
  padding: 0.25rem 0.75rem;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 3px;
  cursor: pointer;
  font-size: 0.85rem;
}

.toolbar-btn:hover {
  background: #0056b3;
}

.editor-content {
  flex: 1;
  overflow: hidden;
}

.text-editor {
  width: 100%;
  height: 100%;
  padding: 1rem;
  border: none;
  outline: none;
  font-family: 'Courier New', monospace;
  font-size: 14px;
  line-height: 1.6;
  resize: none;
  background: #fff;
  color: #333;
}

.preview {
  padding: 1.5rem;
  background: white;
  height: 100%;
  overflow-y: auto;
  color: #333;
  line-height: 1.6;
}

.preview :deep(h1) {
  font-size: 2rem;
  margin-bottom: 1rem;
  padding-bottom: 0.5rem;
  border-bottom: 2px solid #e0e0e0;
}

.preview :deep(h2) {
  font-size: 1.5rem;
  margin-top: 1.5rem;
  margin-bottom: 0.75rem;
}

.preview :deep(h3) {
  font-size: 1.25rem;
  margin-top: 1rem;
  margin-bottom: 0.5rem;
}

.preview :deep(p) {
  margin-bottom: 1rem;
}

.preview :deep(ul), .preview :deep(ol) {
  margin-bottom: 1rem;
  padding-left: 2rem;
}

.preview :deep(code) {
  background: #f4f4f4;
  padding: 0.2rem 0.4rem;
  border-radius: 3px;
  font-family: 'Courier New', monospace;
}

.preview :deep(pre) {
  background: #f4f4f4;
  padding: 1rem;
  border-radius: 4px;
  overflow-x: auto;
  margin-bottom: 1rem;
}

.preview :deep(pre code) {
  background: transparent;
  padding: 0;
}
</style>
