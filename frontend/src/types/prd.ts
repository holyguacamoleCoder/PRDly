// PRD数据模型类型定义

export interface EntityField {
  name: string
  type: string
  description?: string
  required?: boolean
}

export interface BusinessRule {
  type: 'relation' | 'constraint' | 'validation'
  description: string
}

export interface Entity {
  name: string
  description?: string
  fields: EntityField[]
  business_rules?: BusinessRule[]
}

export interface API {
  name: string
  method: string
  path: string
  description?: string
  input?: Record<string, any>
  output?: Record<string, any>
  triggers?: string[]
  permissions?: string[]
  auto_generated?: boolean
  source?: string // 推导来源，如"基于工作流：提交履约申请"
}

export interface UIEvent {
  page: string
  description?: string
  events: string[]
  auto_generated?: boolean
  source?: string // 推导来源
}

export interface TriggerEvent {
  business_description: string
  associated_transition?: string
  role?: string
}

export interface StateTransition {
  from_state: string
  to_state: string
  condition?: string
  trigger_event?: string
  role?: string
}

export interface StateMachine {
  name: string
  description?: string
  states: string[]
  transitions: StateTransition[]
  trigger_events?: TriggerEvent[]
}

export interface Role {
  name: string
  description?: string
  permissions: string[]
}

export interface TechStack {
  backend_framework?: string // 如 "FastAPI", "Flask", "Django"
  backend_language?: string // 如 "Python", "Node.js", "Go"
  frontend_framework?: string // 如 "Vue 3", "React", "Angular"
  frontend_language?: string // 如 "TypeScript", "JavaScript"
  state_management?: string // 如 "Pinia", "Redux", "Zustand"
  database_orm?: string // 如 "SQLAlchemy", "Prisma", "TypeORM"
  database_type?: string // 如 "PostgreSQL", "MySQL", "MongoDB"
  api_style?: string // 如 "REST", "GraphQL", "gRPC"
}

export interface PRDData {
  id?: string
  product_name: string
  description?: string
  tech_stack?: TechStack // 技术栈配置
  entities: Entity[]
  apis: API[]
  ui_events: UIEvent[]
  data_relations: string[]
  state_machines: StateMachine[]
  roles: Role[]
  metadata?: Record<string, any>
  // 步骤完成状态
  step_completion?: {
    step1: boolean
    step2: boolean
    step3: boolean
  }
}

export interface ConsistencyIssue {
  type: 'error' | 'warning'
  module: string
  message: string
  severity: 'low' | 'medium' | 'high'
}

