import json
import yaml
from typing import Dict, Any

class ExportService:
    def to_json(self, prd_data: Dict[str, Any]) -> str:
        """导出为JSON格式"""
        return json.dumps(prd_data, ensure_ascii=False, indent=2)
    
    def to_yaml(self, prd_data: Dict[str, Any]) -> str:
        """导出为YAML格式"""
        return yaml.dump(prd_data, allow_unicode=True, default_flow_style=False, sort_keys=False)
    
    def to_cursor_prompt(self, prd_data: Dict[str, Any]) -> str:
        """转换为Cursor Prompt格式 - 详细且确定的技术规范"""
        prompt_parts = []
        
        # 产品概述
        product_name = prd_data.get("product_name", "未命名产品")
        description = prd_data.get("description", "")
        prompt_parts.append(f"# 产品需求文档（PRD）\n")
        prompt_parts.append(f"**产品名称**: {product_name}")
        if description:
            prompt_parts.append(f"**产品描述**: {description}")
        prompt_parts.append("")
        
        # 业务实体（详细字段定义）
        if "entities" in prd_data and prd_data["entities"]:
            prompt_parts.append("## 1. 数据模型定义（数据库表结构）\n")
            for entity in prd_data["entities"]:
                entity_name = entity.get("name", "")
                entity_desc = entity.get("description", "")
                prompt_parts.append(f"### 实体：{entity_name}")
                if entity_desc:
                    prompt_parts.append(f"**描述**: {entity_desc}")
                
                # 字段定义
                if "fields" in entity and entity["fields"]:
                    prompt_parts.append("**字段定义**:")
                    for field in entity["fields"]:
                        field_name = field.get("name", "")
                        field_type = field.get("type", "string")
                        field_desc = field.get("description", "")
                        field_required = field.get("required", False)
                        required_str = "必填" if field_required else "可选"
                        prompt_parts.append(f"- `{field_name}` ({field_type}, {required_str})")
                        if field_desc:
                            prompt_parts.append(f"  - {field_desc}")
                
                # 业务规则
                if "business_rules" in entity and entity["business_rules"]:
                    prompt_parts.append("**业务规则**:")
                    for rule in entity["business_rules"]:
                        rule_type = rule.get("type", "")
                        rule_desc = rule.get("description", "")
                        prompt_parts.append(f"- [{rule_type}] {rule_desc}")
                
                prompt_parts.append("")
        
        # 数据关系（明确的外键关系）
        if "data_relations" in prd_data and prd_data["data_relations"]:
            prompt_parts.append("## 2. 数据关系（外键约束）\n")
            for relation in prd_data["data_relations"]:
                prompt_parts.append(f"- {relation}")
            prompt_parts.append("")
        
        # 状态机（完整的状态转换逻辑）
        if "state_machines" in prd_data and prd_data["state_machines"]:
            prompt_parts.append("## 3. 业务流程（状态机）\n")
            for sm in prd_data["state_machines"]:
                name = sm.get("name", "")
                desc = sm.get("description", "")
                states = sm.get("states", [])
                prompt_parts.append(f"### 状态机：{name}")
                if desc:
                    prompt_parts.append(f"**描述**: {desc}")
                prompt_parts.append(f"**状态列表**: {', '.join(states)}")
                
                # 状态转换（完整信息）
                if "transitions" in sm and sm["transitions"]:
                    prompt_parts.append("**状态转换规则**:")
                    for trans in sm["transitions"]:
                        from_state = trans.get("from_state", "")
                        to_state = trans.get("to_state", "")
                        trigger = trans.get("trigger_event", "")
                        role = trans.get("role", "")
                        condition = trans.get("condition", "")
                        
                        trans_line = f"- `{from_state}` → `{to_state}`"
                        if trigger:
                            trans_line += f" | 触发事件: {trigger}"
                        if role:
                            trans_line += f" | 执行角色: {role}"
                        if condition:
                            trans_line += f" | 条件: {condition}"
                        prompt_parts.append(trans_line)
                prompt_parts.append("")
        
        # 角色和权限
        if "roles" in prd_data and prd_data["roles"]:
            prompt_parts.append("## 4. 用户角色和权限\n")
            for role in prd_data["roles"]:
                role_name = role.get("name", "")
                role_desc = role.get("description", "")
                permissions = role.get("permissions", [])
                prompt_parts.append(f"### 角色：{role_name}")
                if role_desc:
                    prompt_parts.append(f"**描述**: {role_desc}")
                if permissions:
                    prompt_parts.append(f"**权限**: {', '.join(permissions)}")
                prompt_parts.append("")
        
        # API接口（详细的接口规范）
        if "apis" in prd_data and prd_data["apis"]:
            prompt_parts.append("## 5. API接口规范（后端）\n")
            prompt_parts.append("**要求**: 所有API必须严格遵循以下定义，包括HTTP方法、路径、输入输出格式、权限控制。\n")
            for api in prd_data["apis"]:
                method = api.get("method", "POST")
                path = api.get("path", "")
                name = api.get("name", "")
                description = api.get("description", "")
                prompt_parts.append(f"### {method} {path}")
                prompt_parts.append(f"**名称**: {name}")
                if description:
                    prompt_parts.append(f"**描述**: {description}")
                
                # 输入参数
                if "input" in api and api["input"]:
                    prompt_parts.append(f"**请求体**:")
                    prompt_parts.append("```json")
                    prompt_parts.append(json.dumps(api["input"], ensure_ascii=False, indent=2))
                    prompt_parts.append("```")
                
                # 输出格式
                if "output" in api and api["output"]:
                    prompt_parts.append(f"**响应格式**:")
                    prompt_parts.append("```json")
                    prompt_parts.append(json.dumps(api["output"], ensure_ascii=False, indent=2))
                    prompt_parts.append("```")
                
                # 权限要求
                if "permissions" in api and api["permissions"]:
                    prompt_parts.append(f"**权限要求**: {', '.join(api['permissions'])}")
                
                # 触发事件
                if "triggers" in api and api["triggers"]:
                    prompt_parts.append(f"**触发事件**: {', '.join(api['triggers'])}")
                
                prompt_parts.append("")
        
        # UI事件（前端交互规范）
        if "ui_events" in prd_data and prd_data["ui_events"]:
            prompt_parts.append("## 6. 前端页面和交互（事件驱动）\n")
            prompt_parts.append("**要求**: 实现以下所有页面和交互事件，确保用户操作能正确触发对应的API调用。\n")
            for ui_event in prd_data["ui_events"]:
                page = ui_event.get("page", "")
                page_desc = ui_event.get("description", "")
                prompt_parts.append(f"### 页面：{page}")
                if page_desc:
                    prompt_parts.append(f"**描述**: {page_desc}")
                
                if "events" in ui_event and ui_event["events"]:
                    prompt_parts.append("**交互事件**:")
                    for event in ui_event["events"]:
                        prompt_parts.append(f"- {event}")
                prompt_parts.append("")
        
        # 技术栈和架构要求（基于用户选择）
        tech_stack = prd_data.get("tech_stack", {})
        backend_framework = tech_stack.get("backend_framework", "FastAPI")
        backend_language = tech_stack.get("backend_language", "Python")
        frontend_framework = tech_stack.get("frontend_framework", "Vue 3")
        frontend_language = tech_stack.get("frontend_language", "TypeScript")
        state_management = tech_stack.get("state_management", "Pinia")
        database_orm = tech_stack.get("database_orm", "SQLAlchemy")
        database_type = tech_stack.get("database_type", "PostgreSQL")
        api_style = tech_stack.get("api_style", "REST")
        
        prompt_parts.append("## 7. 技术栈和架构要求\n")
        prompt_parts.append(f"**技术栈配置**（用户选择）：")
        prompt_parts.append(f"- 后端: {backend_framework} + {backend_language}")
        prompt_parts.append(f"- 前端: {frontend_framework} + {frontend_language}")
        prompt_parts.append(f"- 状态管理: {state_management}")
        prompt_parts.append(f"- 数据库: {database_type} (ORM: {database_orm})")
        prompt_parts.append(f"- API风格: {api_style}")
        prompt_parts.append("")
        
        # 后端要求（根据选择的框架动态生成）
        prompt_parts.append(f"### 后端（{backend_framework} + {backend_language}）")
        if backend_framework == "FastAPI":
            prompt_parts.append("- 使用 FastAPI 框架")
            prompt_parts.append("- 使用 Pydantic 进行数据验证")
        elif backend_framework == "Flask":
            prompt_parts.append("- 使用 Flask 框架")
            prompt_parts.append("- 使用 Flask-RESTful 或 Flask-RESTX 构建API")
        elif backend_framework == "Django":
            prompt_parts.append("- 使用 Django REST Framework (DRF)")
            prompt_parts.append("- 使用 Django Models 进行数据建模")
        elif backend_framework == "Express":
            prompt_parts.append("- 使用 Express.js 框架")
            prompt_parts.append("- 使用 Joi 或 Zod 进行数据验证")
        
        if database_orm:
            prompt_parts.append(f"- 使用 {database_orm} ORM 进行数据库操作")
        
        prompt_parts.append("- API 路由必须严格按照上述定义实现")
        prompt_parts.append("- 实现状态机流转逻辑，确保状态转换符合业务规则")
        prompt_parts.append("- 实现权限控制，根据角色限制API访问")
        if api_style == "REST":
            prompt_parts.append("- 所有API必须返回标准JSON格式，包含错误处理")
        elif api_style == "GraphQL":
            prompt_parts.append("- 使用 GraphQL Schema 定义API，实现查询和变更")
        elif api_style == "gRPC":
            prompt_parts.append("- 使用 Protocol Buffers 定义服务接口")
        prompt_parts.append("")
        
        # 前端要求（根据选择的框架动态生成）
        prompt_parts.append(f"### 前端（{frontend_framework} + {frontend_language}）")
        if frontend_framework == "Vue 3":
            prompt_parts.append("- 使用 Vue 3 Composition API")
            prompt_parts.append("- 使用 TypeScript 确保类型安全" if frontend_language == "TypeScript" else "- 使用 JavaScript")
            if state_management == "Pinia":
                prompt_parts.append("- 使用 Pinia 进行状态管理")
        elif frontend_framework == "React":
            prompt_parts.append("- 使用 React Hooks")
            prompt_parts.append("- 使用 TypeScript 确保类型安全" if frontend_language == "TypeScript" else "- 使用 JavaScript")
            if state_management == "Redux":
                prompt_parts.append("- 使用 Redux Toolkit 进行状态管理")
            elif state_management == "Zustand":
                prompt_parts.append("- 使用 Zustand 进行状态管理")
        elif frontend_framework == "Angular":
            prompt_parts.append("- 使用 Angular 框架")
            prompt_parts.append("- 使用 TypeScript")
            if state_management == "NgRx":
                prompt_parts.append("- 使用 NgRx 进行状态管理")
        
        prompt_parts.append("- 实现所有定义的页面和交互事件")
        prompt_parts.append("- 前端事件必须正确调用对应的后端API")
        prompt_parts.append("- 实现状态机UI，显示当前状态并允许状态转换")
        prompt_parts.append("- 实现权限控制，根据用户角色显示/隐藏功能")
        prompt_parts.append("")
        
        # 数据库设计
        prompt_parts.append(f"### 数据库设计（{database_type}）")
        prompt_parts.append("- 根据实体定义创建数据库表")
        prompt_parts.append("- 实现数据关系（外键约束）")
        prompt_parts.append("- 字段类型必须与定义一致")
        prompt_parts.append("- 必填字段设置 NOT NULL 约束")
        prompt_parts.append("- 实现业务规则约束（如唯一性、范围检查等）")
        if database_type == "MongoDB":
            prompt_parts.append("- 使用 MongoDB 文档模型，合理设计集合结构")
        prompt_parts.append("")
        
        # 开发要求
        prompt_parts.append("## 8. 开发要求和约束\n")
        prompt_parts.append("### 代码生成要求")
        prompt_parts.append("1. **严格遵循PRD定义**: 所有API路径、方法、输入输出必须与PRD完全一致")
        prompt_parts.append("2. **完整实现**: 必须实现所有定义的实体、API、UI页面和交互")
        prompt_parts.append("3. **状态机逻辑**: 状态转换必须严格按照状态机定义，包括触发条件、角色权限检查")
        prompt_parts.append("4. **数据验证**: 实现所有业务规则和数据验证，包括必填字段、数据类型、关联关系")
        prompt_parts.append("5. **权限控制**: 所有API和UI功能必须根据角色权限进行访问控制")
        prompt_parts.append("6. **错误处理**: 实现完整的错误处理，返回明确的错误信息")
        prompt_parts.append("7. **代码质量**: 代码结构清晰，有完整注释，遵循最佳实践")
        prompt_parts.append("")
        
        prompt_parts.append("### 禁止事项")
        prompt_parts.append("- 不要添加PRD中未定义的功能")
        prompt_parts.append("- 不要修改API路径、方法或参数定义")
        prompt_parts.append("- 不要跳过任何业务规则或验证逻辑")
        prompt_parts.append("- 不要忽略状态机的转换规则")
        prompt_parts.append("")
        
        prompt_parts.append("### 输出要求")
        prompt_parts.append("请生成完整的、可运行的前后端代码，包括：")
        
        # 根据技术栈动态生成输出要求
        if database_orm:
            orm_name = database_orm
            if database_orm == "SQLAlchemy":
                prompt_parts.append(f"- 数据库模型定义（{orm_name} Models）")
            elif database_orm == "Prisma":
                prompt_parts.append(f"- 数据库模型定义（Prisma Schema）")
            elif database_orm == "TypeORM":
                prompt_parts.append(f"- 数据库模型定义（TypeORM Entities）")
            else:
                prompt_parts.append(f"- 数据库模型定义（{orm_name}）")
        
        if backend_framework:
            if backend_framework == "FastAPI":
                prompt_parts.append("- API路由实现（FastAPI Routers）")
            elif backend_framework == "Flask":
                prompt_parts.append("- API路由实现（Flask Blueprints）")
            elif backend_framework == "Django":
                prompt_parts.append("- API视图实现（Django REST Framework ViewSets）")
            elif backend_framework == "Express":
                prompt_parts.append("- API路由实现（Express Routers）")
            else:
                prompt_parts.append(f"- API路由实现（{backend_framework}）")
        
        if frontend_framework:
            if frontend_framework == "Vue 3":
                prompt_parts.append("- 前端页面组件（Vue 3 Components）")
            elif frontend_framework == "React":
                prompt_parts.append("- 前端页面组件（React Components）")
            elif frontend_framework == "Angular":
                prompt_parts.append("- 前端页面组件（Angular Components）")
            else:
                prompt_parts.append(f"- 前端页面组件（{frontend_framework} Components）")
        
        if state_management:
            prompt_parts.append(f"- 状态管理（{state_management} Stores）")
        
        prompt_parts.append("- API服务封装（HTTP Client Services）")
        
        if frontend_language == "TypeScript":
            prompt_parts.append("- 类型定义（TypeScript Interfaces）")
        
        prompt_parts.append("")
        
        return "\n".join(prompt_parts)

