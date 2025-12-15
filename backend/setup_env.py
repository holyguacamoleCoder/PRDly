#!/usr/bin/env python3
"""
环境配置脚本
自动创建 .env 文件（如果不存在）
"""
import os
from pathlib import Path

def create_env_file():
    """创建.env文件"""
    env_file = Path(__file__).parent / ".env"
    env_example = Path(__file__).parent / ".env.example"
    
    if env_file.exists():
        print("✓ .env 文件已存在")
        return
    
    # 如果.env.example存在，复制它
    if env_example.exists():
        with open(env_example, 'r', encoding='utf-8') as f:
            content = f.read()
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✓ 已从 .env.example 创建 .env 文件")
    else:
        # 创建默认的.env文件
        default_content = """# OpenAI API配置
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# API服务器配置
API_HOST=127.0.0.1
API_PORT=8000
"""
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(default_content)
        print("✓ 已创建默认 .env 文件")
    
    print("\n⚠️  请编辑 .env 文件，填入你的 OpenAI API Key")
    print("   获取API Key: https://platform.openai.com/api-keys")

if __name__ == "__main__":
    create_env_file()

