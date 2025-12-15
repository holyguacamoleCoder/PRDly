from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class EntityField(BaseModel):
    name: str
    type: str = "string"
    description: Optional[str] = None
    required: bool = True

class BusinessRule(BaseModel):
    type: str  # "relation", "constraint", "validation"
    description: str

class Entity(BaseModel):
    name: str
    description: Optional[str] = None
    fields: List[EntityField] = []
    business_rules: Optional[List[BusinessRule]] = []

class APIInput(BaseModel):
    field_name: str
    field_type: str
    required: bool = True

class API(BaseModel):
    name: str
    method: str = "POST"
    path: str
    description: Optional[str] = None
    input: Optional[Dict[str, Any]] = None
    output: Optional[Dict[str, Any]] = None
    triggers: List[str] = []
    permissions: List[str] = []
    auto_generated: Optional[bool] = False
    source: Optional[str] = None

class UIEvent(BaseModel):
    page: str
    description: Optional[str] = None
    events: List[str] = []
    auto_generated: Optional[bool] = False
    source: Optional[str] = None

class DataRelation(BaseModel):
    from_entity: str
    to_entity: str
    relation_type: str  # "1:1", "1:N", "N:N"

class TriggerEvent(BaseModel):
    business_description: str
    associated_transition: Optional[str] = None
    role: Optional[str] = None

class StateTransition(BaseModel):
    from_state: str
    to_state: str
    condition: Optional[str] = None
    trigger_event: Optional[str] = None
    role: Optional[str] = None

class StateMachine(BaseModel):
    name: str
    description: Optional[str] = None
    states: List[str] = []
    transitions: List[StateTransition] = []
    trigger_events: Optional[List[TriggerEvent]] = []

class Role(BaseModel):
    name: str
    description: Optional[str] = None
    permissions: List[str] = []

class TechStack(BaseModel):
    """技术栈配置"""
    backend_framework: Optional[str] = "FastAPI"  # FastAPI, Flask, Django, Express
    backend_language: Optional[str] = "Python"  # Python, Node.js, Go, Java
    frontend_framework: Optional[str] = "Vue 3"  # Vue 3, React, Angular
    frontend_language: Optional[str] = "TypeScript"  # TypeScript, JavaScript
    state_management: Optional[str] = "Pinia"  # Pinia, Redux, Zustand
    database_orm: Optional[str] = "SQLAlchemy"  # SQLAlchemy, Prisma, TypeORM
    database_type: Optional[str] = "PostgreSQL"  # PostgreSQL, MySQL, MongoDB
    api_style: Optional[str] = "REST"  # REST, GraphQL, gRPC

class PRDSchema(BaseModel):
    """PRD数据模型"""
    id: Optional[str] = None
    product_name: str
    description: Optional[str] = None
    tech_stack: Optional[TechStack] = None
    entities: List[Entity] = []
    apis: List[API] = []
    ui_events: List[UIEvent] = []
    data_relations: List[str] = []  # 简化为字符串列表
    state_machines: List[StateMachine] = []
    roles: List[Role] = []
    metadata: Optional[Dict[str, Any]] = None
    step_completion: Optional[Dict[str, bool]] = None

