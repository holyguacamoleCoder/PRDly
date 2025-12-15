import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '', // 使用相对路径，让Vite代理处理
  headers: {
    'Content-Type': 'application/json'
  }
})

// PRD API
export const prdApi = {
  getList: () => api.get('/api/prd/'),
  get: (id: string) => api.get(`/api/prd/${id}`),
  create: (data: any) => api.post('/api/prd/', data),
  update: (id: string, data: any) => api.put(`/api/prd/${id}`, data),
  delete: (id: string) => api.delete(`/api/prd/${id}`)
}

// LLM API
export const llmApi = {
  chat: (messages: any[], prdContext: any, module: string = 'general') =>
    api.post('/api/llm/chat', { messages, prd_context: prdContext, module }),
  suggestQuestions: (prdContext: any, module: string = 'general') =>
    api.post('/api/llm/suggest', { prd_context: prdContext, module })
}

// Export API
export const exportApi = {
  exportJson: (prdData: any) =>
    api.post('/api/export/json', prdData, { responseType: 'blob' }),
  exportYaml: (prdData: any) =>
    api.post('/api/export/yaml', prdData, { responseType: 'blob' }),
  exportCursorPrompt: (prdData: any) =>
    api.post('/api/export/cursor-prompt', prdData, { responseType: 'blob' })
}

// Validation API
export const validationApi = {
  validate: (prdData: any) => api.post('/api/validation/validate', prdData)
}

// Auto Generate API
export const autoGenerateApi = {
  generate: (prdData: any) => api.post('/api/auto-generate/generate', prdData)
}

// Import API
export const importApi = {
  importJson: (file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    // 使用相对路径，让Vite代理处理（代理到8006端口）
    const url = '/api/import/json'
    console.log('[Import] 发送JSON导入请求:', url, '文件名:', file.name)
    // 使用独立的axios实例，不设置Content-Type，让浏览器自动设置（包括boundary）
    return axios.post(url, formData).then(response => {
      console.log('[Import] JSON导入成功:', response.data)
      return response
    }).catch(error => {
      console.error('[Import] JSON导入失败:', error)
      throw error
    })
  },
  importYaml: (file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    // 使用相对路径，让Vite代理处理（代理到8006端口）
    const url = '/api/import/yaml'
    console.log('[Import] 发送YAML导入请求:', url, '文件名:', file.name)
    // 使用独立的axios实例，不设置Content-Type，让浏览器自动设置（包括boundary）
    return axios.post(url, formData).then(response => {
      console.log('[Import] YAML导入成功:', response.data)
      return response
    }).catch(error => {
      console.error('[Import] YAML导入失败:', error)
      throw error
    })
  },
  importText: (content: string) => api.post('/api/import/text', { content })
}

export default api

