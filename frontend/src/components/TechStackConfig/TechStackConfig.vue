<template>
  <div class="tech-stack-config">
    <div class="config-header">
      <h3>技术栈配置</h3>
      <p class="config-desc">选择项目使用的技术栈，这将影响生成的代码结构</p>
    </div>
    
    <div class="config-sections">
      <!-- 后端技术栈 -->
      <div class="config-section">
        <h4>后端技术栈</h4>
        <div class="config-row">
          <div class="config-field">
            <label>后端框架</label>
            <select v-model="localTechStack.backend_framework">
              <option value="FastAPI">FastAPI</option>
              <option value="Flask">Flask</option>
              <option value="Django">Django</option>
              <option value="Express">Express (Node.js)</option>
              <option value="Spring Boot">Spring Boot (Java)</option>
            </select>
          </div>
          <div class="config-field">
            <label>编程语言</label>
            <select v-model="localTechStack.backend_language">
              <option value="Python">Python</option>
              <option value="Node.js">Node.js</option>
              <option value="Go">Go</option>
              <option value="Java">Java</option>
              <option value="C#">C#</option>
            </select>
          </div>
        </div>
      </div>
      
      <!-- 前端技术栈 -->
      <div class="config-section">
        <h4>前端技术栈</h4>
        <div class="config-row">
          <div class="config-field">
            <label>前端框架</label>
            <select v-model="localTechStack.frontend_framework">
              <option value="Vue 3">Vue 3</option>
              <option value="React">React</option>
              <option value="Angular">Angular</option>
              <option value="Svelte">Svelte</option>
            </select>
          </div>
          <div class="config-field">
            <label>编程语言</label>
            <select v-model="localTechStack.frontend_language">
              <option value="TypeScript">TypeScript</option>
              <option value="JavaScript">JavaScript</option>
            </select>
          </div>
          <div class="config-field">
            <label>状态管理</label>
            <select v-model="localTechStack.state_management">
              <option value="Pinia">Pinia (Vue)</option>
              <option value="Redux">Redux (React)</option>
              <option value="Zustand">Zustand (React)</option>
              <option value="NgRx">NgRx (Angular)</option>
            </select>
          </div>
        </div>
      </div>
      
      <!-- 数据库技术栈 -->
      <div class="config-section">
        <h4>数据库技术栈</h4>
        <div class="config-row">
          <div class="config-field">
            <label>数据库类型</label>
            <select v-model="localTechStack.database_type">
              <option value="PostgreSQL">PostgreSQL</option>
              <option value="MySQL">MySQL</option>
              <option value="MongoDB">MongoDB</option>
              <option value="SQLite">SQLite</option>
            </select>
          </div>
          <div class="config-field">
            <label>ORM框架</label>
            <select v-model="localTechStack.database_orm">
              <option value="SQLAlchemy">SQLAlchemy (Python)</option>
              <option value="Prisma">Prisma (Node.js)</option>
              <option value="TypeORM">TypeORM (TypeScript)</option>
              <option value="Sequelize">Sequelize (Node.js)</option>
              <option value="Mongoose">Mongoose (MongoDB)</option>
            </select>
          </div>
        </div>
      </div>
      
      <!-- API风格 -->
      <div class="config-section">
        <h4>API设计</h4>
        <div class="config-row">
          <div class="config-field">
            <label>API风格</label>
            <select v-model="localTechStack.api_style">
              <option value="REST">REST API</option>
              <option value="GraphQL">GraphQL</option>
              <option value="gRPC">gRPC</option>
            </select>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import type { TechStack } from '../../types/prd'

const props = defineProps<{
  techStack?: TechStack
}>()

const emit = defineEmits<{
  'update': [techStack: TechStack]
}>()

const localTechStack = ref<TechStack>({
  backend_framework: props.techStack?.backend_framework || 'FastAPI',
  backend_language: props.techStack?.backend_language || 'Python',
  frontend_framework: props.techStack?.frontend_framework || 'Vue 3',
  frontend_language: props.techStack?.frontend_language || 'TypeScript',
  state_management: props.techStack?.state_management || 'Pinia',
  database_orm: props.techStack?.database_orm || 'SQLAlchemy',
  database_type: props.techStack?.database_type || 'PostgreSQL',
  api_style: props.techStack?.api_style || 'REST'
})

watch(localTechStack, (newStack) => {
  emit('update', { ...newStack })
}, { deep: true })

watch(() => props.techStack, (newStack) => {
  if (newStack) {
    localTechStack.value = { ...newStack }
  }
}, { deep: true })
</script>

<style scoped>
.tech-stack-config {
  padding: 1.5rem;
  background: white;
  border-radius: 8px;
  border: 1px solid #e0e0e0;
}

.config-header {
  margin-bottom: 1.5rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid #e0e0e0;
}

.config-header h3 {
  font-size: 1.2rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.config-desc {
  font-size: 0.9rem;
  color: #666;
}

.config-sections {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.config-section {
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 6px;
}

.config-section h4 {
  font-size: 1rem;
  color: #333;
  margin-bottom: 1rem;
  font-weight: 600;
}

.config-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.config-field {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.config-field label {
  font-size: 0.85rem;
  color: #666;
  font-weight: 500;
}

.config-field select {
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
  background: white;
  cursor: pointer;
}

.config-field select:focus {
  outline: none;
  border-color: #007bff;
  box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
}
</style>

