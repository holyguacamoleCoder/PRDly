from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from app.services.prd_validator import PRDValidator

router = APIRouter()
validator = PRDValidator()


@router.post("/validate")
async def validate_prd(prd_data: Dict[str, Any]):
    """验证PRD一致性"""
    try:
        issues = validator.validate(prd_data)
        return {
            "valid": len([i for i in issues if i["type"] == "error"]) == 0,
            "issues": issues,
            "summary": {
                "total": len(issues),
                "errors": len([i for i in issues if i["type"] == "error"]),
                "warnings": len([i for i in issues if i["type"] == "warning"])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

