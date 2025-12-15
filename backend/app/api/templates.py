from fastapi import APIRouter, HTTPException
from typing import List
import os
import yaml

router = APIRouter()

TEMPLATES_DIR = "templates"


@router.get("/")
async def get_templates():
    """获取所有模板列表"""
    templates = []
    if os.path.exists(TEMPLATES_DIR):
        for filename in os.listdir(TEMPLATES_DIR):
            if filename.endswith(".yaml") or filename.endswith(".yml"):
                templates.append({
                    "id": filename[:-5] if filename.endswith(".yaml") else filename[:-4],
                    "name": filename[:-5] if filename.endswith(".yaml") else filename[:-4]
                })
    return {"templates": templates}


@router.get("/{template_id}")
async def get_template(template_id: str):
    """获取指定模板"""
    filepath = os.path.join(TEMPLATES_DIR, f"{template_id}.yaml")
    if not os.path.exists(filepath):
        filepath = os.path.join(TEMPLATES_DIR, f"{template_id}.yml")
        if not os.path.exists(filepath):
            raise HTTPException(status_code=404, detail="Template not found")
    
    with open(filepath, "r", encoding="utf-8") as f:
        template_data = yaml.safe_load(f)
    
    return template_data

