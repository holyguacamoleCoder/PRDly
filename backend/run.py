import uvicorn
import os
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

if __name__ == "__main__":
    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")
    uvicorn.run("app.main:app", host=host, port=port, reload=True)

