from typing import Dict, Any, List
from app.schemas.prd import PRDSchema, API, UIEvent, Entity

class AutoGenerator:
    """自动推导服务：从业务定义生成技术实现"""
    
    def generate_from_prd(self, prd_data: Dict[str, Any]) -> Dict[str, Any]:
        """从PRD数据生成技术实现"""
        result = {
            "apis": [],
            "ui_events": [],
            "data_relations": []
        }
        
        # 从工作流生成API和UI事件
        if "state_machines" in prd_data and prd_data["state_machines"]:
            for sm in prd_data["state_machines"]:
                apis = self.generate_apis_from_workflow(sm, prd_data)
                ui_events = self.generate_ui_events_from_workflow(sm, prd_data)
                result["apis"].extend(apis)
                result["ui_events"].extend(ui_events)
        
        # 从实体生成数据关系
        if "entities" in prd_data and prd_data["entities"]:
            result["data_relations"] = self.generate_data_relations_from_entities(prd_data["entities"])
        
        return result
    
    def generate_apis_from_workflow(self, state_machine: Dict[str, Any], prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """从工作流生成API"""
        apis = []
        
        if "transitions" not in state_machine:
            return apis
        
        for transition in state_machine["transitions"]:
            trigger_event = transition.get("trigger_event", "")
            from_state = transition.get("from_state", "")
            to_state = transition.get("to_state", "")
            
            if not trigger_event or not from_state or not to_state:
                continue
            
            # 根据触发事件生成API
            api_name = self._extract_action_from_event(trigger_event)
            if not api_name:
                continue
            
            # 生成API路径（基于状态机名称和操作）
            sm_name = state_machine.get("name", "").lower().replace(" ", "_")
            path = f"/{sm_name}/{api_name}"
            
            # 确定HTTP方法
            method = self._determine_http_method(trigger_event, from_state, to_state)
            
            api = {
                "name": api_name,
                "method": method,
                "path": path,
                "description": f"{trigger_event} - 从 {from_state} 转换到 {to_state}",
                "triggers": [f"state_change:{to_state}"],
                "permissions": [transition.get("role", "")] if transition.get("role") else [],
                "auto_generated": True,
                "source": f"基于工作流：{trigger_event}"
            }
            
            apis.append(api)
        
        return apis
    
    def generate_ui_events_from_workflow(self, state_machine: Dict[str, Any], prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """从工作流生成前端事件"""
        ui_events = []
        
        if "transitions" not in state_machine:
            return ui_events
        
        # 按页面分组事件
        page_events: Dict[str, List[str]] = {}
        
        for transition in state_machine["transitions"]:
            trigger_event = transition.get("trigger_event", "")
            if not trigger_event:
                continue
            
            # 提取页面名称（假设从状态机名称推导）
            sm_name = state_machine.get("name", "")
            page_name = self._derive_page_name(sm_name, transition)
            
            if page_name not in page_events:
                page_events[page_name] = []
            
            # 生成事件描述
            api_name = self._extract_action_from_event(trigger_event)
            event_desc = f"点击{trigger_event.replace('用户点击', '').replace('按钮', '')} → 调用{api_name} API → 跳转到详情页"
            
            page_events[page_name].append(event_desc)
        
        # 转换为UIEvent格式
        for page, events in page_events.items():
            ui_event = {
                "page": page,
                "description": f"{state_machine.get('name', '')}相关页面",
                "events": events,
                "auto_generated": True,
                "source": f"基于工作流：{state_machine.get('name', '')}"
            }
            ui_events.append(ui_event)
        
        return ui_events
    
    def generate_data_relations_from_entities(self, entities: List[Dict[str, Any]]) -> List[str]:
        """从实体生成数据关系"""
        relations = []
        entity_names = [e.get("name", "") for e in entities if e.get("name")]
        
        for entity in entities:
            entity_name = entity.get("name", "")
            if not entity_name:
                continue
                
            business_rules = entity.get("business_rules", [])
            fields = entity.get("fields", [])
            
            # 从业务规则中提取关系
            for rule in business_rules:
                if rule.get("type") == "relation":
                    desc = rule.get("description", "")
                    # 简单解析：如"履约必须关联有效合同"
                    if "关联" in desc or "关联到" in desc:
                        # 尝试提取关联的实体名称
                        for other_entity in entity_names:
                            if other_entity != entity_name and other_entity in desc:
                                relations.append(f"{entity_name} 关联到 {other_entity}")
                                break
                        else:
                            relations.append(f"{entity_name} 关联到其他实体")
            
            # 从字段中提取外键关系（如 contract_id, user_id 等）
            for field in fields:
                field_name = field.get("name", "").lower()
                field_type = field.get("type", "").lower()
                
                # 检测外键字段（如 contract_id, user_id）
                if field_name.endswith("_id") and field_type in ["integer", "string", "uuid"]:
                    # 尝试从字段名提取关联实体名
                    related_entity = field_name.replace("_id", "").title()
                    # 检查是否存在对应的实体
                    if related_entity in entity_names or any(
                        e.lower() == related_entity.lower() for e in entity_names
                    ):
                        relations.append(f"{entity_name} 1 → N {related_entity}")
                    else:
                        # 即使找不到对应实体，也记录关系
                        relations.append(f"{entity_name} 关联到 {related_entity} (通过 {field_name})")
        
        # 如果没有生成任何关系，至少为每个实体生成一个基本描述
        if not relations and entity_names:
            relations.append(f"定义了 {len(entity_names)} 个业务实体: {', '.join(entity_names)}")
        
        return relations
    
    def _extract_action_from_event(self, event: str) -> str:
        """从事件描述中提取操作名称"""
        # 简单提取：如"用户点击提交按钮" -> "submit"
        event_lower = event.lower()
        if "提交" in event or "submit" in event_lower:
            return "submit"
        elif "审批" in event or "approve" in event_lower:
            return "approve"
        elif "拒绝" in event or "reject" in event_lower:
            return "reject"
        elif "创建" in event or "create" in event_lower:
            return "create"
        elif "更新" in event or "update" in event_lower:
            return "update"
        elif "删除" in event or "delete" in event_lower:
            return "delete"
        else:
            # 默认：提取关键词
            return "action"
    
    def _determine_http_method(self, event: str, from_state: str, to_state: str) -> str:
        """根据事件和状态确定HTTP方法"""
        event_lower = event.lower()
        
        if "创建" in event or "create" in event_lower or from_state == "":
            return "POST"
        elif "更新" in event or "update" in event_lower or "审批" in event:
            return "PATCH"
        elif "删除" in event or "delete" in event_lower:
            return "DELETE"
        else:
            return "POST"
    
    def _derive_page_name(self, sm_name: str, transition: Dict[str, Any]) -> str:
        """从状态机名称和转换推导页面名称"""
        # 简化：基于状态机名称
        if "履约" in sm_name:
            trigger = transition.get("trigger_event", "")
            if "提交" in trigger:
                return "fulfillment_form"
            elif "审批" in trigger:
                return "approval_modal"
            else:
                return "fulfillment_list"
        else:
            return sm_name.lower().replace(" ", "_") + "_page"

