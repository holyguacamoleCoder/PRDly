from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Dict, Any
import json
import yaml
import io

router = APIRouter()


@router.get("/test")
async def test_import():
    """测试导入端点是否可用"""
    print("[Import] 测试端点被调用")
    return {"message": "Import API is working", "status": "ok"}


class ImportTextRequest(BaseModel):
    content: str


@router.post("/json")
async def import_json(file: UploadFile = File(...)):
    """从JSON文件导入PRD数据"""
    try:
        print(f"[Import] 收到JSON文件导入请求，文件名: {file.filename}")
        content = await file.read()
        text = content.decode('utf-8')
        print(f"[Import] 文件内容长度: {len(text)} 字符")
        prd_data = json.loads(text)
        print(f"[Import] JSON解析成功，产品名称: {prd_data.get('product_name', 'N/A')}")
        
        # 验证和规范化数据
        normalized_data = normalize_prd_data(prd_data)
        print(f"[Import] 数据规范化完成，实体数量: {len(normalized_data.get('entities', []))}")
        
        return normalized_data
    except json.JSONDecodeError as e:
        print(f"[Import] JSON解析失败: {str(e)}")
        raise HTTPException(status_code=400, detail=f"JSON解析失败: {str(e)}")
    except Exception as e:
        print(f"[Import] 导入失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


@router.post("/yaml")
async def import_yaml(file: UploadFile = File(...)):
    """从YAML文件导入PRD数据"""
    try:
        print(f"[Import] 收到YAML文件导入请求，文件名: {file.filename}")
        content = await file.read()
        text = content.decode('utf-8')
        print(f"[Import] 文件内容长度: {len(text)} 字符")
        prd_data = yaml.safe_load(text)
        
        if not prd_data:
            raise HTTPException(status_code=400, detail="YAML文件为空")
        
        print(f"[Import] YAML解析成功，产品名称: {prd_data.get('product_name', 'N/A')}")
        
        # 验证和规范化数据
        normalized_data = normalize_prd_data(prd_data)
        print(f"[Import] 数据规范化完成，实体数量: {len(normalized_data.get('entities', []))}")
        
        return normalized_data
    except yaml.YAMLError as e:
        print(f"[Import] YAML解析失败: {str(e)}")
        raise HTTPException(status_code=400, detail=f"YAML解析失败: {str(e)}")
    except Exception as e:
        print(f"[Import] 导入失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


@router.post("/text")
async def import_text(request: ImportTextRequest):
    """从文本内容导入PRD数据（支持JSON或YAML）"""
    try:
        # 尝试解析为JSON
        try:
            prd_data = json.loads(request.content)
        except json.JSONDecodeError:
            # 如果不是JSON，尝试解析为YAML
            prd_data = yaml.safe_load(request.content)
            if not prd_data:
                raise HTTPException(status_code=400, detail="无法解析内容")
        
        # 验证和规范化数据
        normalized_data = normalize_prd_data(prd_data)
        
        return normalized_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


def normalize_prd_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """规范化PRD数据，确保所有必需字段存在"""
    # 技术栈默认值
    default_tech_stack = {
        "backend_framework": "FastAPI",
        "backend_language": "Python",
        "frontend_framework": "Vue 3",
        "frontend_language": "TypeScript",
        "state_management": "Pinia",
        "database_orm": "SQLAlchemy",
        "database_type": "PostgreSQL",
        "api_style": "REST"
    }
    
    # 合并用户选择的技术栈和默认值
    tech_stack = data.get("tech_stack", {})
    if isinstance(tech_stack, dict):
        tech_stack = {**default_tech_stack, **tech_stack}
    else:
        tech_stack = default_tech_stack
    
    normalized = {
        "product_name": data.get("product_name", "导入的PRD"),
        "description": data.get("description", ""),
        "tech_stack": tech_stack,
        "entities": data.get("entities", []),
        "apis": data.get("apis", []),
        "ui_events": data.get("ui_events", []),
        "data_relations": data.get("data_relations", []),
        "state_machines": data.get("state_machines", []),
        "roles": data.get("roles", []),
        "metadata": data.get("metadata", {})
    }
    
    # 确保每个实体有business_rules字段
    for entity in normalized["entities"]:
        if "business_rules" not in entity:
            entity["business_rules"] = []
        # 确保business_rules是列表格式，且每个规则都是对象
        if isinstance(entity.get("business_rules"), list):
            normalized_rules = []
            for rule in entity["business_rules"]:
                if isinstance(rule, str):
                    # 如果是字符串，转换为对象
                    normalized_rules.append({"type": "constraint", "description": rule})
                elif isinstance(rule, dict):
                    # 确保有type和description字段
                    normalized_rules.append({
                        "type": rule.get("type", "constraint"),
                        "description": rule.get("description", "")
                    })
            entity["business_rules"] = normalized_rules
    
    # 确保每个状态机有transitions字段
    for sm in normalized["state_machines"]:
        if "transitions" not in sm:
            sm["transitions"] = []
        if "trigger_events" not in sm:
            sm["trigger_events"] = []
    
    # 确保每个API有auto_generated字段
    for api in normalized["apis"]:
        if "auto_generated" not in api:
            api["auto_generated"] = False
    
    # 确保每个UI事件有auto_generated字段
    for ui_event in normalized["ui_events"]:
        if "auto_generated" not in ui_event:
            ui_event["auto_generated"] = False
    
    # 计算步骤完成状态
    normalized["step_completion"] = {
        "step1": len(normalized["entities"]) > 0 and 
                 any(e.get("fields") and len(e["fields"]) > 0 for e in normalized["entities"]),
        "step2": len(normalized["state_machines"]) > 0 and 
                 any(sm.get("transitions") and len(sm["transitions"]) > 0 for sm in normalized["state_machines"]),
        "step3": len(normalized["apis"]) > 0 or len(normalized["ui_events"]) > 0
    }
    
    return normalized

