<template>
  <div class="llm-chat">
    <div class="chat-header">
      <h3>LLM智能对话</h3>
      <div class="module-selector">
        <label>模块：</label>
        <select v-model="selectedModule" @change="handleModuleChange">
          <option value="general">通用</option>
          <option value="api">后端API</option>
          <option value="ui">前端交互</option>
          <option value="data">数据模型</option>
        </select>
      </div>
    </div>
    
    <div class="chat-messages" ref="messagesRef">
      <div
        v-for="(message, index) in messages"
        :key="index"
        :class="['message', message.role]"
      >
        <div class="message-header">
          <span class="role-label">{{ message.role === 'user' ? '你' : 'AI助手' }}</span>
          <span class="message-time">{{ formatTime(message.timestamp) }}</span>
        </div>
        <div class="message-content">{{ message.content }}</div>
        <div v-if="message.suggestions && message.suggestions.length > 0" class="suggestions">
          <div class="suggestions-title">建议：</div>
          <div
            v-for="(suggestion, sIndex) in message.suggestions"
            :key="sIndex"
            class="suggestion-item"
            @click="applySuggestion(suggestion)"
          >
            {{ suggestion }}
          </div>
        </div>
      </div>
      
      <div v-if="isLoading" class="message assistant">
        <div class="message-content">思考中...</div>
      </div>
    </div>
    
    <div class="suggested-questions" v-if="suggestedQuestions.length > 0">
      <div class="suggested-title">推荐问题：</div>
      <div
        v-for="(question, index) in suggestedQuestions"
        :key="index"
        class="suggested-question"
        @click="sendQuestion(question)"
      >
        {{ question }}
      </div>
    </div>
    
    <div class="chat-input">
      <textarea
        v-model="inputText"
        placeholder="输入你的问题或需求..."
        rows="3"
        @keydown.enter.exact.prevent="handleSend"
        @keydown.enter.shift.exact="inputText += '\n'"
      ></textarea>
      <div class="input-actions">
        <button @click="loadSuggestedQuestions" class="btn-suggest">获取建议问题</button>
        <button @click="handleSend" :disabled="!inputText.trim() || isLoading" class="btn-send">
          发送
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import { llmApi } from '../../services/api'
import type { PRDData } from '../../types/prd'

const props = defineProps<{
  prdContext: PRDData
}>()

const emit = defineEmits<{
  'suggestion': [suggestion: any]
}>()

interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
  timestamp: number
  suggestions?: string[]
}

const messages = ref<ChatMessage[]>([])
const inputText = ref('')
const isLoading = ref(false)
const selectedModule = ref('general')
const suggestedQuestions = ref<string[]>([])
const messagesRef = ref<HTMLElement>()

onMounted(() => {
  addWelcomeMessage()
  loadSuggestedQuestions()
})

const addWelcomeMessage = () => {
  messages.value.push({
    role: 'assistant',
    content: '你好！我是你的业务需求分析助手。我可以帮助你完善PRD文档，用业务语言交流，避免技术术语。',
    timestamp: Date.now()
  })
}

const handleSend = async () => {
  if (!inputText.value.trim() || isLoading.value) return
  
  const userMessage: ChatMessage = {
    role: 'user',
    content: inputText.value,
    timestamp: Date.now()
  }
  
  messages.value.push(userMessage)
  const question = inputText.value
  inputText.value = ''
  isLoading.value = true
  
  try {
    const response = await llmApi.chat(
      messages.value.map(m => ({ role: m.role, content: m.content })),
      props.prdContext,
      selectedModule.value
    )
    
    messages.value.push({
      role: 'assistant',
      content: response.data.message,
      suggestions: response.data.suggestions || [],
      timestamp: Date.now()
    })
    
    scrollToBottom()
  } catch (error: any) {
    messages.value.push({
      role: 'assistant',
      content: '抱歉，发生了错误：' + (error.message || '未知错误'),
      timestamp: Date.now()
    })
  } finally {
    isLoading.value = false
    scrollToBottom()
  }
}

const sendQuestion = (question: string) => {
  inputText.value = question
  handleSend()
}

const loadSuggestedQuestions = async () => {
  try {
    const response = await llmApi.suggestQuestions(props.prdContext, selectedModule.value)
    suggestedQuestions.value = response.data.questions || []
  } catch (error) {
    console.error('加载建议问题失败', error)
  }
}

const handleModuleChange = () => {
  loadSuggestedQuestions()
}

const applySuggestion = (suggestion: string) => {
  emit('suggestion', {
    type: 'text',
    content: suggestion
  })
}

const formatTime = (timestamp: number) => {
  const date = new Date(timestamp)
  return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesRef.value) {
      messagesRef.value.scrollTop = messagesRef.value.scrollHeight
    }
  })
}
</script>

<style scoped>
.llm-chat {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: white;
}

.chat-header {
  padding: 1rem;
  border-bottom: 1px solid #e0e0e0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chat-header h3 {
  font-size: 1.1rem;
  color: #333;
  margin: 0;
}

.module-selector {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.module-selector label {
  font-size: 0.9rem;
  color: #666;
}

.module-selector select {
  padding: 0.4rem 0.6rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.85rem;
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  background: #f8f9fa;
}

.message {
  margin-bottom: 1rem;
  animation: fadeIn 0.3s;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.message.user {
  text-align: right;
}

.message.assistant {
  text-align: left;
}

.message-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 0.25rem;
  font-size: 0.8rem;
  color: #666;
}

.message.user .message-header {
  flex-direction: row-reverse;
}

.role-label {
  font-weight: 500;
}

.message-content {
  display: inline-block;
  max-width: 80%;
  padding: 0.75rem 1rem;
  border-radius: 12px;
  line-height: 1.5;
  word-wrap: break-word;
}

.message.user .message-content {
  background: #007bff;
  color: white;
  border-bottom-right-radius: 4px;
}

.message.assistant .message-content {
  background: white;
  color: #333;
  border: 1px solid #e0e0e0;
  border-bottom-left-radius: 4px;
}

.suggestions {
  margin-top: 0.5rem;
  padding: 0.5rem;
  background: #fff3cd;
  border-radius: 6px;
  border: 1px solid #ffc107;
}

.suggestions-title {
  font-size: 0.85rem;
  font-weight: 500;
  margin-bottom: 0.5rem;
  color: #856404;
}

.suggestion-item {
  padding: 0.4rem 0.6rem;
  margin-bottom: 0.25rem;
  background: white;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
  transition: background 0.2s;
}

.suggestion-item:hover {
  background: #ffe69c;
}

.suggested-questions {
  padding: 1rem;
  border-top: 1px solid #e0e0e0;
  background: #f8f9fa;
  max-height: 150px;
  overflow-y: auto;
}

.suggested-title {
  font-size: 0.85rem;
  font-weight: 500;
  margin-bottom: 0.5rem;
  color: #666;
}

.suggested-question {
  padding: 0.5rem;
  margin-bottom: 0.5rem;
  background: white;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s;
}

.suggested-question:hover {
  background: #e7f3ff;
  border-color: #007bff;
}

.chat-input {
  padding: 1rem;
  border-top: 1px solid #e0e0e0;
  background: white;
}

.chat-input textarea {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 0.9rem;
  font-family: inherit;
  resize: none;
  margin-bottom: 0.5rem;
}

.chat-input textarea:focus {
  outline: none;
  border-color: #007bff;
}

.input-actions {
  display: flex;
  justify-content: space-between;
  gap: 0.5rem;
}

.btn-suggest {
  padding: 0.5rem 1rem;
  background: #6c757d;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.85rem;
}

.btn-suggest:hover {
  background: #545b62;
}

.btn-send {
  padding: 0.5rem 1.5rem;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 500;
}

.btn-send:hover:not(:disabled) {
  background: #0056b3;
}

.btn-send:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>

