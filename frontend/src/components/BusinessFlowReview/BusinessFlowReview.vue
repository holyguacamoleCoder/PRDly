<template>
  <div class="business-review">
    <div class="review-header">
      <h3>业务流程回顾</h3>
      <span class="read-only-badge">只读</span>
    </div>
    
    <div class="review-content">
      <!-- 业务实体 -->
      <div v-if="prdData.entities && prdData.entities.length > 0" class="review-section">
        <h4>业务实体</h4>
        <div class="entities-list">
          <div
            v-for="(entity, index) in prdData.entities"
            :key="index"
            class="entity-item"
          >
            <div class="entity-name">{{ entity.name }}</div>
            <div v-if="entity.description" class="entity-desc">{{ entity.description }}</div>
            <div class="entity-fields">
              <span
                v-for="(field, fIndex) in entity.fields"
                :key="fIndex"
                class="field-tag"
              >
                {{ field.name }}: {{ field.type }}
              </span>
            </div>
            <div v-if="entity.business_rules && entity.business_rules.length > 0" class="entity-rules">
              <div class="rules-title">业务规则：</div>
              <div
                v-for="(rule, rIndex) in entity.business_rules"
                :key="rIndex"
                class="rule-item"
              >
                {{ rule.description }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 工作流状态机 -->
      <div v-if="prdData.state_machines && prdData.state_machines.length > 0" class="review-section">
        <h4>工作流状态机</h4>
        <div
          v-for="(sm, index) in prdData.state_machines"
          :key="index"
          class="state-machine-item"
        >
          <div class="sm-name">{{ sm.name }}</div>
          <div v-if="sm.description" class="sm-desc">{{ sm.description }}</div>
          <StateMachineVisualizer :state-machine="sm" />
        </div>
      </div>

      <!-- 角色 -->
      <div v-if="prdData.roles && prdData.roles.length > 0" class="review-section">
        <h4>用户角色</h4>
        <div class="roles-list">
          <div
            v-for="(role, index) in prdData.roles"
            :key="index"
            class="role-item"
          >
            <div class="role-name">{{ role.name }}</div>
            <div v-if="role.description" class="role-desc">{{ role.description }}</div>
          </div>
        </div>
      </div>

      <!-- 空状态 -->
      <div v-if="!hasContent" class="empty-state">
        <p>暂无业务定义</p>
        <p class="hint">完成 Step 1 和 Step 2 后，这里将显示业务回顾</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { PRDData } from '../../types/prd'
import StateMachineVisualizer from '../StateMachineVisualizer/StateMachineVisualizer.vue'

const props = defineProps<{
  prdData: PRDData
}>()

const hasContent = computed(() => {
  return (
    (props.prdData.entities && props.prdData.entities.length > 0) ||
    (props.prdData.state_machines && props.prdData.state_machines.length > 0) ||
    (props.prdData.roles && props.prdData.roles.length > 0)
  )
})
</script>

<style scoped>
.business-review {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: #f8f9fa;
}

.review-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 1.5rem;
  background: white;
  border-bottom: 1px solid #e0e0e0;
}

.review-header h3 {
  font-size: 1.1rem;
  margin: 0;
  color: #333;
}

.read-only-badge {
  padding: 0.25rem 0.5rem;
  background: #6c757d;
  color: white;
  border-radius: 4px;
  font-size: 0.75rem;
}

.review-content {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
}

.review-section {
  margin-bottom: 2rem;
}

.review-section h4 {
  font-size: 1rem;
  color: #333;
  margin-bottom: 1rem;
  padding-bottom: 0.5rem;
  border-bottom: 1px solid #e0e0e0;
}

.entities-list,
.roles-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.entity-item,
.role-item {
  background: white;
  padding: 1rem;
  border-radius: 6px;
  border: 1px solid #e0e0e0;
}

.entity-name,
.role-name {
  font-weight: 600;
  font-size: 0.95rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.entity-desc,
.role-desc {
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.75rem;
}

.entity-fields {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.field-tag {
  padding: 0.25rem 0.5rem;
  background: #e7f3ff;
  color: #007bff;
  border-radius: 4px;
  font-size: 0.8rem;
}

.entity-rules {
  margin-top: 0.75rem;
  padding-top: 0.75rem;
  border-top: 1px solid #e0e0e0;
}

.rules-title {
  font-size: 0.85rem;
  font-weight: 500;
  color: #666;
  margin-bottom: 0.5rem;
}

.rule-item {
  font-size: 0.85rem;
  color: #333;
  padding: 0.5rem;
  background: #fff3cd;
  border-left: 3px solid #ffc107;
  margin-bottom: 0.5rem;
  border-radius: 3px;
}

.state-machine-item {
  background: white;
  padding: 1rem;
  border-radius: 6px;
  border: 1px solid #e0e0e0;
  margin-bottom: 1rem;
}

.sm-name {
  font-weight: 600;
  font-size: 0.95rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.sm-desc {
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 1rem;
}

.empty-state {
  text-align: center;
  padding: 3rem 1rem;
  color: #666;
}

.empty-state .hint {
  font-size: 0.85rem;
  margin-top: 0.5rem;
  color: #999;
}
</style>

