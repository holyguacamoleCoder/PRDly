from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.api import prd, llm, export, validation, templates, auto_generate, import_api

# 加载.env文件
load_dotenv()

app = FastAPI(title="结构化PRD生成系统API（面向AI代码生成）", version="0.1.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # 支持两种localhost格式
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(prd.router, prefix="/api/prd", tags=["PRD"])
app.include_router(llm.router, prefix="/api/llm", tags=["LLM"])
app.include_router(export.router, prefix="/api/export", tags=["Export"])
app.include_router(validation.router, prefix="/api/validation", tags=["Validation"])
app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
app.include_router(auto_generate.router, prefix="/api/auto-generate", tags=["AutoGenerate"])
app.include_router(import_api.router, prefix="/api/import", tags=["Import"])


@app.get("/")
async def root():
    return {"message": "结构化PRD生成系统API（面向AI代码生成）"}

