from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from app.services.auto_generator import AutoGenerator

router = APIRouter()
generator = AutoGenerator()


@router.post("/generate")
async def generate_implementation(prd_data: Dict[str, Any]):
    """从PRD数据自动生成技术实现"""
    try:
        print(f"[AutoGenerate] 收到PRD数据，实体数量: {len(prd_data.get('entities', []))}")
        print(f"[AutoGenerate] 状态机数量: {len(prd_data.get('state_machines', []))}")
        result = generator.generate_from_prd(prd_data)
        print(f"[AutoGenerate] 生成结果 - APIs: {len(result.get('apis', []))}, UI Events: {len(result.get('ui_events', []))}, Data Relations: {len(result.get('data_relations', []))}")
        print(f"[AutoGenerate] 返回数据: {result}")
        return result
    except Exception as e:
        print(f"[AutoGenerate] 生成失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

