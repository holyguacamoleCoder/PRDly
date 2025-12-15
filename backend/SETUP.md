# 后端环境配置说明

## 环境变量配置

### 1. 创建.env文件

**方法一：使用配置脚本（推荐）**
```bash
cd backend
python setup_env.py
```

**方法二：手动创建**
```bash
cd backend
# 如果存在 .env.example，复制它
cp .env.example .env
# 如果不存在，手动创建 .env 文件
```

**方法三：直接创建**
在 `backend` 目录下创建 `.env` 文件，内容如下：
```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4
API_HOST=0.0.0.0
API_PORT=8000
```

### 2. 配置OpenAI API

编辑 `.env` 文件，填入你的 OpenAI API Key：

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_MODEL=gpt-4
```

**获取API Key：**
1. 访问 https://platform.openai.com/api-keys
2. 登录你的OpenAI账号
3. 创建新的API Key
4. 将API Key复制到 `.env` 文件中

### 3. 配置服务器（可选）

如果需要修改服务器配置，可以编辑以下变量：

```env
API_HOST=0.0.0.0
API_PORT=8000
```

### 4. 环境变量说明

| 变量名 | 说明 | 默认值 | 必填 |
|--------|------|--------|------|
| `OPENAI_API_KEY` | OpenAI API密钥 | - | 是 |
| `OPENAI_MODEL` | 使用的模型 | `gpt-4` | 否 |
| `API_HOST` | API服务器地址 | `0.0.0.0` | 否 |
| `API_PORT` | API服务器端口 | `8000` | 否 |

### 5. 安装依赖

确保已安装所有依赖，包括 `python-dotenv`：

```bash
pip install -r requirements.txt
```

### 6. 验证配置

启动服务器后，如果配置正确，LLM服务将正常工作。如果API Key未配置或无效，会在启动时或调用LLM服务时抛出错误。

## 注意事项

1. **安全提示**：`.env` 文件已添加到 `.gitignore`，不会被提交到版本控制
2. **API Key保护**：不要将API Key分享给他人或提交到代码仓库
3. **模型选择**：`gpt-4` 功能更强但成本更高，`gpt-3.5-turbo` 更经济实惠
4. **环境变量优先级**：系统环境变量 > .env文件 > 默认值

