import os
from typing import List, Dict, Any
from openai import AsyncOpenAI
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = ""
    openai_model: str = "gpt-4"
    api_host: str = "0.0.0.0"  # 允许但不使用
    api_port: int = 8000  # 允许但不使用
    
    class Config:
        env_file = ".env"
        extra = "ignore"  # 忽略额外的环境变量

settings = Settings()

class LLMService:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY") or settings.openai_api_key
        model = os.getenv("OPENAI_MODEL") or settings.openai_model
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY not configured")
        
        self.client = AsyncOpenAI(api_key=api_key)
        self.model = model
    
    async def chat(
        self,
        messages: List[Dict[str, str]],
        prd_context: Dict[str, Any] = {},
        module: str = "general"
    ) -> Dict[str, Any]:
        """与LLM对话，生成业务相关回复"""
        
        # 根据模块构建不同的Prompt
        system_prompt = self._build_system_prompt(module, prd_context)
        
        # 构建完整消息列表
        full_messages = [
            {"role": "system", "content": system_prompt},
            *messages
        ]
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=full_messages,
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            
            # 尝试提取建议（如果有结构化输出）
            suggestions = self._extract_suggestions(content)
            
            return {
                "message": content,
                "suggestions": suggestions
            }
        except Exception as e:
            raise Exception(f"LLM服务错误: {str(e)}")
    
    async def generate_questions(
        self,
        prd_context: Dict[str, Any],
        module: str = "general"
    ) -> List[str]:
        """生成业务反问问题"""
        
        prompt = self._build_question_prompt(module, prd_context)
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "你是一个专业的业务需求分析师，擅长通过提问来帮助业务专家完善需求。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8
            )
            
            content = response.choices[0].message.content
            # 解析问题列表
            questions = self._parse_questions(content)
            return questions
        except Exception as e:
            raise Exception(f"生成问题失败: {str(e)}")
    
    def _build_system_prompt(self, module: str, prd_context: Dict[str, Any]) -> str:
        """构建系统Prompt"""
        # 检测当前步骤
        step = self._detect_current_step(prd_context)
        
        base_prompt = """你是一个专业的业务需求分析师，帮助业务专家完善产品需求文档（PRD）。
你的任务是：
1. 用通俗易懂的业务语言与用户交流，避免使用技术术语
2. 根据用户的回答，生成符合PRD模板结构的结构化内容
3. 确保生成的内容严格符合PRD模板要求

当前步骤："""
        
        # 根据步骤添加特定指导
        step_guides = {
            1: """
Step 1: 定义核心对象（业务实体）
请专注于：
- 帮助用户识别和定义核心业务对象（如合同、履约单等）
- 引导用户描述对象的 key 属性（如合同编号、金额等）
- 帮助用户定义业务规则（如"履约必须关联有效合同"）
- 使用业务语言，避免技术术语
- 不要提及数据库、表结构等技术概念
""",
            2: """
Step 2: 描述业务流程（工作流与事件）
请专注于：
- 帮助用户描述业务流程的完整生命周期
- 引导用户定义状态转换（起始状态 → 触发事件 → 执行角色 → 目标状态）
- 帮助用户识别用户角色和权限
- 使用业务语言描述事件（如"用户点击提交按钮"），不要提及技术实现
- 不要提及API、前端组件等技术细节
""",
            3: """
Step 3: 确认系统能力（技术实现）
此时系统已自动推导出技术实现，请专注于：
- 帮助用户理解和确认自动生成的技术实现
- 回答用户关于技术实现的疑问（但用业务语言解释）
- 帮助用户微调技术实现细节
- 可以适当提及技术概念，但要以业务价值为导向
"""
        }
        
        # 根据模块添加特定指导（兼容旧逻辑）
        module_guides = {
            "api": """
当前模块：后端API设计（Step 3阶段）
请关注：
- 业务操作和流程
- 谁可以执行什么操作
- 操作的前置条件和后置结果
- 状态变化
避免直接提及RESTful、HTTP方法等技术细节，用业务语言描述。
""",
            "ui": """
当前模块：前端交互设计（Step 3阶段）
请关注：
- 用户角色和职责
- 用户需要看到什么信息
- 用户需要执行什么操作
- 操作后的反馈和跳转
避免提及组件、框架等技术细节。
""",
            "data": """
当前模块：数据模型设计（Step 1阶段）
请关注：
- 业务实体和属性
- 实体之间的关系
- 数据约束和规则
避免直接提及数据库、表结构等技术细节。
""",
            "general": """
当前模块：通用需求
请关注业务目标、用户价值、业务流程等整体性问题。
"""
        }
        
        context_str = self._format_prd_context(prd_context)
        
        # 优先使用步骤指导
        if step in step_guides:
            return base_prompt + f"Step {step}\n" + step_guides[step] + "\n当前PRD上下文：\n" + context_str
        else:
            # 回退到模块指导
            return base_prompt + "通用\n" + module_guides.get(module, module_guides["general"]) + "\n当前PRD上下文：\n" + context_str
    
    def _detect_current_step(self, prd_context: Dict[str, Any]) -> int:
        """检测当前处于哪个步骤"""
        step_completion = prd_context.get("step_completion", {})
        
        # 如果Step 1未完成，返回1
        if not step_completion.get("step1", False):
            return 1
        
        # 如果Step 2未完成，返回2
        if not step_completion.get("step2", False):
            return 2
        
        # 否则返回3
        return 3
    
    def _build_question_prompt(self, module: str, prd_context: Dict[str, Any]) -> str:
        """构建问题生成Prompt"""
        step = self._detect_current_step(prd_context)
        
        step_focus = {
            1: "业务实体和对象定义",
            2: "业务流程和工作流",
            3: "技术实现确认"
        }
        
        module_focus = {
            "api": "后端业务操作和流程",
            "ui": "前端用户交互和界面",
            "data": "数据实体和关系",
            "general": "整体业务需求"
        }
        
        focus = step_focus.get(step, module_focus.get(module, "整体业务需求"))
        
        return f"""基于以下PRD内容，生成3-5个业务相关问题，帮助完善{focus}。

当前步骤：Step {step}
PRD内容：
{self._format_prd_context(prd_context)}

请生成的问题：
1. 用业务语言，避免技术术语
2. 针对当前步骤和PRD的空白或模糊点
3. 每个问题一行，用数字编号
4. 问题要符合当前步骤的焦点
"""
    
    def _format_prd_context(self, prd_context: Dict[str, Any]) -> str:
        """格式化PRD上下文为文本"""
        if not prd_context:
            return "暂无PRD内容"
        
        lines = []
        if "product_name" in prd_context:
            lines.append(f"产品名称: {prd_context['product_name']}")
        if "entities" in prd_context:
            lines.append(f"业务实体: {len(prd_context.get('entities', []))}个")
        if "apis" in prd_context:
            lines.append(f"API接口: {len(prd_context.get('apis', []))}个")
        if "ui_events" in prd_context:
            lines.append(f"UI事件: {len(prd_context.get('ui_events', []))}个")
        
        return "\n".join(lines) if lines else "PRD内容较少"
    
    def _extract_suggestions(self, content: str) -> List[str]:
        """从LLM回复中提取建议"""
        # 简单实现：查找列表项
        suggestions = []
        lines = content.split("\n")
        for line in lines:
            line = line.strip()
            if line and (line.startswith("-") or line.startswith("*") or 
                        (line[0].isdigit() and "." in line[:3])):
                suggestions.append(line.lstrip("-* ").lstrip("0123456789. "))
        return suggestions[:5]  # 最多返回5个
    
    def _parse_questions(self, content: str) -> List[str]:
        """解析问题列表"""
        questions = []
        lines = content.split("\n")
        for line in lines:
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith("-") or line.startswith("*")):
                # 移除编号和符号
                question = line.lstrip("0123456789.-* ").strip()
                if question and question.endswith("?") or len(question) > 10:
                    questions.append(question)
        return questions[:5] if questions else ["请描述一下你的业务需求？"]

