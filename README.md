# 结构化 PRD 生成系统（面向 AI 代码生成）

一个帮助业务专家通过对话、表单和可视化方式生成**结构化、可执行的技术规范文档**的系统。生成的文档包含详细的数据模型、API规范、前端交互和业务流程定义，可直接用于 Cursor 等 AI 工具生成确定性高的前后端代码。

> **定位说明**：本系统生成的不是传统意义上的 PRD（产品需求文档），而是**面向 AI 代码生成的技术规范文档**，包含足够详细和确定的实现细节，确保 AI 工具能够生成符合预期的代码。

## 技术栈

- **前端**: Vue 3 + TypeScript + Vite
- **后端**: FastAPI + Python
- **LLM**: OpenAI API

## 项目结构

```
PRDly/
├── frontend/          # Vue前端应用
├── backend/           # FastAPI后端服务
├── templates/         # PRD模板定义
└── README.md
```

## 快速开始

### 后端设置

1. 进入后端目录：
```bash
cd backend
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 配置环境变量：
```bash
# 方法一：使用配置脚本（推荐）
python setup_env.py

# 方法二：手动创建
cp .env.example .env  # 如果存在 .env.example

# 然后编辑 .env 文件，填入你的 OPENAI_API_KEY
```

**重要**：
- `.env` 文件已配置为自动加载，启动时会自动读取环境变量
- 详细配置说明请参考 `backend/SETUP.md`

4. 启动后端服务：
```bash
python run.py
```

后端将在 http://localhost:8000 启动

### 前端设置

1. 进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动开发服务器：
```bash
npm run dev
```

前端将在 http://localhost:3000 启动

## 核心功能

1. **三阶段渐进式定义**：
   - Step 1: 定义业务实体（What）- 数据模型和业务规则
   - Step 2: 定义业务流程（How）- 状态机和工作流
   - Step 3: 确认系统能力（Implementation）- API、前端事件、数据关系

2. **自动技术推导**：从业务定义自动推导出 API、前端事件和数据关系

3. **结构化技术规范生成**：
   - 详细的数据模型定义（字段类型、约束、业务规则）
   - 完整的 API 规范（方法、路径、输入输出、权限）
   - 明确的前端交互定义（页面、事件、状态管理）
   - 完整的状态机转换逻辑（触发条件、角色权限）

4. **AI 代码生成就绪**：导出的 Cursor Prompt 包含足够详细和确定的技术规范，确保 AI 工具能够生成符合预期的代码

5. **LLM 智能辅助**：业务需求反问和需求完善建议

6. **一致性检查**：自动检测前后端、数据模型等一致性

## 开发计划

详细开发计划请参考 `prd.plan.md`

