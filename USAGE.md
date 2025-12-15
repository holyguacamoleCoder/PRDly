# PRD交互生成系统 - 使用说明

## 项目概述

PRD交互生成系统是一个帮助业务专家通过对话、表单和可视化方式生成结构化PRD文档的工具。生成的PRD文档可以直接用于Cursor等AI工具生成代码。

## 快速开始

### 1. 后端设置

```bash
cd backend
pip install -r requirements.txt
```

配置环境变量：
```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 OPENAI_API_KEY
```

启动后端：
```bash
python run.py
```

后端将在 http://localhost:8000 启动

### 2. 前端设置

```bash
cd frontend
npm install
```

启动前端：
```bash
npm run dev
```

前端将在 http://localhost:3000 启动

## 功能说明

### 1. PRD文档编辑

- **左侧面板**：Markdown文本编辑器
  - 支持Markdown语法
  - 实时预览功能
  - 自动保存

### 2. 结构化表单

- **右侧面板 - 结构化表单标签页**：
  - 基本信息：产品名称、描述
  - 业务实体（数据驱动）：定义数据模型
  - API接口（API驱动）：定义后端接口
  - UI事件（事件驱动）：定义前端交互

### 3. LLM智能对话

- **右侧面板 - LLM对话标签页**：
  - 选择模块（通用/后端API/前端交互/数据模型）
  - 与AI助手对话，完善需求
  - 获取业务反问建议
  - AI生成的内容会自动对齐PRD模板结构

### 4. 一致性检查

- **右侧面板 - 一致性检查标签页**：
  - 检查API与前端事件的一致性
  - 检查实体与数据关系的一致性
  - 检查状态机流转的合理性
  - 检查角色权限的一致性

### 5. 导出功能

- **顶部工具栏**：
  - 导出JSON：机器可读的JSON格式
  - 导出YAML：YAML格式
  - 导出Cursor Prompt：直接用于Cursor的提示词格式

## PRD模板结构

基于"三个驱动"思想：

1. **API驱动（后端）**
   - 实体定义
   - API列表
   - 状态机

2. **事件驱动（前端）**
   - 用户角色
   - 页面定义
   - 事件流

3. **数据驱动（数据库）**
   - 数据表
   - 关系
   - 约束

## 使用流程

1. **创建新PRD**：系统自动初始化空白PRD
2. **填写基本信息**：在结构化表单中填写产品名称和描述
3. **定义业务实体**：添加实体和字段
4. **定义API接口**：添加后端API
5. **定义UI事件**：添加前端页面和事件
6. **使用LLM对话**：与AI助手对话，完善需求
7. **运行一致性检查**：检查PRD的完整性和一致性
8. **导出PRD**：导出为所需格式，供Cursor使用

## 注意事项

1. **LLM配置**：确保在 `.env` 文件中配置了正确的 `OPENAI_API_KEY`
2. **业务语言**：LLM对话使用业务语言，避免技术术语
3. **模板对齐**：LLM生成的内容会自动对齐PRD模板结构
4. **数据持久化**：PRD数据保存在 `backend/data/prds/` 目录

## API端点

- `GET /api/prd/` - 获取PRD列表
- `GET /api/prd/{id}` - 获取指定PRD
- `POST /api/prd/` - 创建新PRD
- `PUT /api/prd/{id}` - 更新PRD
- `DELETE /api/prd/{id}` - 删除PRD
- `POST /api/llm/chat` - LLM对话
- `POST /api/llm/suggest` - 获取建议问题
- `POST /api/validation/validate` - 验证PRD一致性
- `POST /api/export/json` - 导出JSON
- `POST /api/export/yaml` - 导出YAML
- `POST /api/export/cursor-prompt` - 导出Cursor Prompt
- `GET /api/templates/` - 获取模板列表
- `GET /api/templates/{id}` - 获取指定模板

## 技术栈

- **前端**: Vue 3 + TypeScript + Vite + Pinia
- **后端**: FastAPI + Python
- **LLM**: OpenAI API

## 开发

### 前端开发
```bash
cd frontend
npm run dev
```

### 后端开发
```bash
cd backend
python run.py
```

### 代码检查
```bash
# 前端
cd frontend
npm run lint

# 后端
# 使用 pylint 或 black
```

