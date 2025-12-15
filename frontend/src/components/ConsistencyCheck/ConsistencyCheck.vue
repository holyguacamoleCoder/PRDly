<template>
  <div class="consistency-check">
    <div class="check-header">
      <h3>一致性检查</h3>
      <button @click="runCheck" :disabled="isChecking" class="btn-check">
        {{ isChecking ? '检查中...' : '运行检查' }}
      </button>
    </div>
    
    <div v-if="checkResult" class="check-result">
      <div class="result-summary">
        <div class="summary-item">
          <span class="summary-label">总计：</span>
          <span class="summary-value">{{ checkResult.summary.total }}</span>
        </div>
        <div class="summary-item error">
          <span class="summary-label">错误：</span>
          <span class="summary-value">{{ checkResult.summary.errors }}</span>
        </div>
        <div class="summary-item warning">
          <span class="summary-label">警告：</span>
          <span class="summary-value">{{ checkResult.summary.warnings }}</span>
        </div>
        <div class="summary-item valid" v-if="checkResult.valid">
          <span class="summary-label">状态：</span>
          <span class="summary-value">✓ 通过</span>
        </div>
        <div class="summary-item invalid" v-else>
          <span class="summary-label">状态：</span>
          <span class="summary-value">✗ 未通过</span>
        </div>
      </div>
      
      <div class="issues-list">
        <div
          v-for="(issue, index) in checkResult.issues"
          :key="index"
          :class="['issue-item', issue.type, `severity-${issue.severity}`]"
        >
          <div class="issue-icon">
            <span v-if="issue.type === 'error'">✗</span>
            <span v-else>⚠</span>
          </div>
          <div class="issue-content">
            <div class="issue-module">{{ issue.module }}</div>
            <div class="issue-message">{{ issue.message }}</div>
          </div>
        </div>
        
        <div v-if="checkResult.issues.length === 0" class="no-issues">
          ✓ 未发现任何问题
        </div>
      </div>
    </div>
    
    <div v-else class="check-placeholder">
      <p>点击"运行检查"按钮开始检查PRD的一致性</p>
      <p class="hint">检查内容包括：</p>
      <ul>
        <li>API与前端事件的一致性</li>
        <li>实体与数据关系的一致性</li>
        <li>状态机流转的合理性</li>
        <li>角色权限的一致性</li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { validationApi } from '../../services/api'
import type { PRDData, ConsistencyIssue } from '../../types/prd'

const props = defineProps<{
  prdData: PRDData
}>()

interface CheckResult {
  valid: boolean
  issues: ConsistencyIssue[]
  summary: {
    total: number
    errors: number
    warnings: number
  }
}

const checkResult = ref<CheckResult | null>(null)
const isChecking = ref(false)

const runCheck = async () => {
  isChecking.value = true
  try {
    const response = await validationApi.validate(props.prdData)
    checkResult.value = response.data
  } catch (error: any) {
    alert('检查失败：' + (error.response?.data?.detail || error.message || '未知错误'))
  } finally {
    isChecking.value = false
  }
}
</script>

<style scoped>
.consistency-check {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: white;
}

.check-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  border-bottom: 1px solid #e0e0e0;
}

.check-header h3 {
  font-size: 1.1rem;
  color: #333;
  margin: 0;
}

.btn-check {
  padding: 0.5rem 1rem;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-check:hover:not(:disabled) {
  background: #0056b3;
}

.btn-check:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.check-result {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
}

.result-summary {
  display: flex;
  gap: 1rem;
  margin-bottom: 1.5rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 6px;
  flex-wrap: wrap;
}

.summary-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  background: white;
  border-radius: 4px;
  border: 1px solid #ddd;
}

.summary-item.error {
  border-color: #dc3545;
}

.summary-item.warning {
  border-color: #ffc107;
}

.summary-item.valid {
  border-color: #28a745;
  background: #d4edda;
}

.summary-item.invalid {
  border-color: #dc3545;
  background: #f8d7da;
}

.summary-label {
  font-size: 0.9rem;
  color: #666;
}

.summary-value {
  font-size: 1rem;
  font-weight: 600;
  color: #333;
}

.issues-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.issue-item {
  display: flex;
  gap: 0.75rem;
  padding: 1rem;
  border-radius: 6px;
  border-left: 4px solid;
  background: #f8f9fa;
}

.issue-item.error {
  border-left-color: #dc3545;
  background: #fff5f5;
}

.issue-item.warning {
  border-left-color: #ffc107;
  background: #fffbf0;
}

.issue-icon {
  font-size: 1.5rem;
  line-height: 1;
}

.issue-item.error .issue-icon {
  color: #dc3545;
}

.issue-item.warning .issue-icon {
  color: #ffc107;
}

.issue-content {
  flex: 1;
}

.issue-module {
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.25rem;
  text-transform: uppercase;
  font-weight: 500;
}

.issue-message {
  font-size: 0.9rem;
  color: #333;
  line-height: 1.5;
}

.no-issues {
  padding: 2rem;
  text-align: center;
  color: #28a745;
  font-size: 1.1rem;
  font-weight: 500;
}

.check-placeholder {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 2rem;
  color: #666;
  text-align: center;
}

.check-placeholder p {
  margin-bottom: 1rem;
  font-size: 1rem;
}

.check-placeholder .hint {
  margin-top: 1.5rem;
  font-weight: 500;
  color: #333;
}

.check-placeholder ul {
  text-align: left;
  margin-top: 0.5rem;
  list-style-position: inside;
}

.check-placeholder li {
  margin-bottom: 0.5rem;
  color: #666;
}
</style>

