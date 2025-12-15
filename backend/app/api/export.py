from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from typing import Dict, Any
from app.services.export_service import ExportService

router = APIRouter()
export_service = ExportService()


@router.post("/json")
async def export_json(prd_data: Dict[str, Any]):
    """导出为JSON格式"""
    try:
        json_content = export_service.to_json(prd_data)
        return Response(
            content=json_content,
            media_type="application/json",
            headers={"Content-Disposition": "attachment; filename=prd.json"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/yaml")
async def export_yaml(prd_data: Dict[str, Any]):
    """导出为YAML格式"""
    try:
        yaml_content = export_service.to_yaml(prd_data)
        return Response(
            content=yaml_content,
            media_type="application/x-yaml",
            headers={"Content-Disposition": "attachment; filename=prd.yaml"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/cursor-prompt")
async def export_cursor_prompt(prd_data: Dict[str, Any]):
    """导出为Cursor Prompt格式"""
    try:
        prompt = export_service.to_cursor_prompt(prd_data)
        return Response(
            content=prompt,
            media_type="text/plain",
            headers={"Content-Disposition": "attachment; filename=cursor_prompt.txt"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

