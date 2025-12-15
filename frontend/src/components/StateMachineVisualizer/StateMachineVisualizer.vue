<template>
  <div class="state-machine-viz">
    <div ref="mermaidContainer" class="mermaid-container"></div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch, nextTick } from 'vue'
import type { StateMachine } from '../../types/prd'

const props = defineProps<{
  stateMachine: StateMachine
}>()

const mermaidContainer = ref<HTMLElement>()

onMounted(async () => {
  await nextTick()
  await loadMermaid()
  renderDiagram()
})

watch(() => props.stateMachine, () => {
  renderDiagram()
}, { deep: true })

async function loadMermaid() {
  try {
    const mermaid = await import('mermaid')
    mermaid.default.initialize({ 
      startOnLoad: false, 
      theme: 'default',
      securityLevel: 'loose'
    })
  } catch (err) {
    console.error('加载Mermaid失败:', err)
  }
}

async function renderDiagram() {
  if (!mermaidContainer.value || !props.stateMachine || props.stateMachine.states.length === 0) {
    return
  }

  try {
    const mermaid = await import('mermaid')
    const diagram = generateMermaidDiagram(props.stateMachine)
    mermaidContainer.value.innerHTML = ''
    
    const id = `state-diagram-${Date.now()}`
    const { svg } = await mermaid.default.render(id, diagram)
    if (mermaidContainer.value) {
      mermaidContainer.value.innerHTML = svg
    }
  } catch (err) {
    console.error('Mermaid渲染失败:', err)
    if (mermaidContainer.value) {
      mermaidContainer.value.innerHTML = '<p style="color: #dc3545; padding: 1rem;">状态图渲染失败</p>'
    }
  }
}

function generateMermaidDiagram(sm: StateMachine): string {
  let diagram = 'stateDiagram-v2\n'
  
  // 添加状态
  for (const state of sm.states) {
    diagram += `    ${state}\n`
  }
  
  // 添加起始状态
  if (sm.states.length > 0) {
    diagram += `    [*] --> ${sm.states[0]}\n`
  }
  
  // 添加转换
  for (const transition of sm.transitions) {
    const label = transition.condition || transition.trigger_event || ''
    diagram += `    ${transition.from_state} --> ${transition.to_state}`
    if (label) {
      diagram += ` : ${label}`
    }
    diagram += '\n'
  }
  
  return diagram
}
</script>

<style scoped>
.state-machine-viz {
  width: 100%;
  overflow-x: auto;
}

.mermaid-container {
  min-height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.mermaid-container :deep(svg) {
  max-width: 100%;
  height: auto;
}
</style>

