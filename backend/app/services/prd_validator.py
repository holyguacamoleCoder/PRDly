from typing import Dict, Any, List, Tuple

class PRDValidator:
    """PRD一致性检查器"""
    
    def validate(self, prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """执行所有一致性检查"""
        issues = []
        
        issues.extend(self._check_api_ui_consistency(prd_data))
        issues.extend(self._check_entity_data_consistency(prd_data))
        issues.extend(self._check_state_machine_consistency(prd_data))
        issues.extend(self._check_role_permission_consistency(prd_data))
        
        return issues
    
    def _check_api_ui_consistency(self, prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """检查API与前端事件的一致性"""
        issues = []
        
        apis = prd_data.get("apis", [])
        ui_events = prd_data.get("ui_events", [])
        
        # 收集所有被前端调用的API
        called_apis = set()
        for ui_event in ui_events:
            events = ui_event.get("events", [])
            for event in events:
                if isinstance(event, str) and "→" in event:
                    parts = event.split("→")
                    for part in parts:
                        part = part.strip()
                        # 查找API调用
                        for api in apis:
                            api_name = api.get("name", "")
                            if api_name in part or api.get("path", "") in part:
                                called_apis.add(api_name)
        
        # 检查未使用的API
        for api in apis:
            api_name = api.get("name", "")
            if api_name not in called_apis:
                issues.append({
                    "type": "warning",
                    "module": "api_ui",
                    "message": f"API '{api_name}' 未在前端事件中被调用",
                    "severity": "low"
                })
        
        # 检查前端调用了不存在的API
        for ui_event in ui_events:
            events = ui_event.get("events", [])
            for event in events:
                if isinstance(event, str):
                    # 简单检查：查找可能的API名称
                    for api in apis:
                        api_name = api.get("name", "")
                        if api_name in event:
                            break
                    else:
                        # 如果事件中包含"call"或"api"但找不到对应API
                        if "call" in event.lower() or "api" in event.lower():
                            issues.append({
                                "type": "error",
                                "module": "api_ui",
                                "message": f"前端事件 '{event}' 可能调用了不存在的API",
                                "severity": "medium"
                            })
        
        return issues
    
    def _check_entity_data_consistency(self, prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """检查实体与数据模型的一致性"""
        issues = []
        
        entities = prd_data.get("entities", [])
        data_relations = prd_data.get("data_relations", [])
        
        # 检查数据关系中引用的实体是否存在
        entity_names = {e.get("name", "") for e in entities}
        
        for relation in data_relations:
            if isinstance(relation, str):
                # 简单解析关系字符串，如 "Contract 1 → N Fulfillment"
                parts = relation.split()
                for part in parts:
                    if part.isalpha() and part[0].isupper():
                        if part not in entity_names:
                            issues.append({
                                "type": "error",
                                "module": "data",
                                "message": f"数据关系 '{relation}' 中引用的实体 '{part}' 不存在",
                                "severity": "high"
                            })
        
        return issues
    
    def _check_state_machine_consistency(self, prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """检查状态机的一致性"""
        issues = []
        
        state_machines = prd_data.get("state_machines", [])
        apis = prd_data.get("apis", [])
        
        for sm in state_machines:
            states = set(sm.get("states", []))
            transitions = sm.get("transitions", [])
            
            # 检查转换中的状态是否存在
            for trans in transitions:
                from_state = trans.get("from", "")
                to_state = trans.get("to", "")
                
                if from_state and from_state not in states:
                    issues.append({
                        "type": "error",
                        "module": "state_machine",
                        "message": f"状态机 '{sm.get('name', '')}' 中转换的起始状态 '{from_state}' 不存在",
                        "severity": "high"
                    })
                
                if to_state and to_state not in states:
                    issues.append({
                        "type": "error",
                        "module": "state_machine",
                        "message": f"状态机 '{sm.get('name', '')}' 中转换的目标状态 '{to_state}' 不存在",
                        "severity": "high"
                    })
            
            # 检查API触发的状态是否在状态机中
            for api in apis:
                triggers = api.get("triggers", [])
                for trigger in triggers:
                    if isinstance(trigger, str) and "state_change" in trigger:
                        # 提取状态名称
                        if ":" in trigger:
                            state = trigger.split(":")[-1].strip()
                            if state not in states:
                                issues.append({
                                    "type": "warning",
                                    "module": "state_machine",
                                    "message": f"API '{api.get('name', '')}' 触发的状态 '{state}' 不在状态机中",
                                    "severity": "medium"
                                })
        
        return issues
    
    def _check_role_permission_consistency(self, prd_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """检查角色权限的一致性"""
        issues = []
        
        roles = prd_data.get("roles", [])
        apis = prd_data.get("apis", [])
        
        # 收集所有角色名称
        role_names = {r.get("name", "") for r in roles}
        
        # 检查API中引用的角色是否存在
        for api in apis:
            permissions = api.get("permissions", [])
            if isinstance(permissions, list):
                for perm in permissions:
                    if isinstance(perm, str) and perm not in role_names:
                        issues.append({
                            "type": "warning",
                            "module": "permission",
                            "message": f"API '{api.get('name', '')}' 引用的角色 '{perm}' 未定义",
                            "severity": "medium"
                        })
        
        return issues

