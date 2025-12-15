from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import json
import os

router = APIRouter()

# PRD数据存储路径
PRD_STORAGE_DIR = "data/prds"
os.makedirs(PRD_STORAGE_DIR, exist_ok=True)


@router.get("/")
async def get_prd_list():
    """获取PRD列表"""
    prds = []
    if os.path.exists(PRD_STORAGE_DIR):
        for filename in os.listdir(PRD_STORAGE_DIR):
            if filename.endswith(".json"):
                prds.append({"id": filename[:-5], "name": filename[:-5]})
    return {"prds": prds}


@router.get("/{prd_id}")
async def get_prd(prd_id: str):
    """获取指定PRD"""
    filepath = os.path.join(PRD_STORAGE_DIR, f"{prd_id}.json")
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="PRD not found")
    
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


@router.post("/")
async def create_prd(prd_data: Dict[str, Any]):
    """创建新PRD"""
    prd_id = prd_data.get("id", f"prd_{len(os.listdir(PRD_STORAGE_DIR)) + 1}")
    filepath = os.path.join(PRD_STORAGE_DIR, f"{prd_id}.json")
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(prd_data, f, ensure_ascii=False, indent=2)
    
    return {"id": prd_id, "message": "PRD created successfully"}


@router.put("/{prd_id}")
async def update_prd(prd_id: str, prd_data: Dict[str, Any]):
    """更新PRD"""
    filepath = os.path.join(PRD_STORAGE_DIR, f"{prd_id}.json")
    
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="PRD not found")
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(prd_data, f, ensure_ascii=False, indent=2)
    
    return {"message": "PRD updated successfully"}


@router.delete("/{prd_id}")
async def delete_prd(prd_id: str):
    """删除PRD"""
    filepath = os.path.join(PRD_STORAGE_DIR, f"{prd_id}.json")
    
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="PRD not found")
    
    os.remove(filepath)
    return {"message": "PRD deleted successfully"}

