# 导入功能调试指南

## 问题：导入文件后显示网络错误，后端没有任何打印

## 调试步骤

### 1. 检查后端是否运行

在浏览器中访问：http://localhost:8000/

应该看到：
```json
{"message":"PRD交互生成系统API"}
```

### 2. 检查导入API端点

在浏览器中访问：http://localhost:8000/api/import/test

应该看到：
```json
{"message":"Import API is working","status":"ok"}
```

### 3. 检查浏览器控制台

打开浏览器开发者工具（F12），查看：
- **Console标签**：查看是否有错误信息
- **Network标签**：查看请求是否发送，状态码是什么

### 4. 检查后端日志

查看后端控制台输出，应该能看到：
- 服务器启动信息
- 请求日志（如果请求到达了后端）

### 5. 常见问题

#### 问题1：后端没有运行
**解决**：在 `backend` 目录运行 `python run.py`

#### 问题2：端口不匹配
**检查**：
- 前端请求的URL：`http://localhost:8000`
- 后端运行的端口：默认是8000

#### 问题3：CORS错误
**检查**：浏览器控制台是否有CORS相关错误
**解决**：确保 `backend/app/main.py` 中的CORS配置包含前端地址

#### 问题4：请求根本没有发送
**检查**：
- 浏览器Network标签中是否有 `/api/import/json` 或 `/api/import/yaml` 的请求
- 如果没有，说明前端代码有问题

### 6. 手动测试

使用curl命令测试后端：

```bash
# 测试导入端点
curl http://localhost:8000/api/import/test

# 测试文件上传（需要准备一个test.json文件）
curl -X POST -F "file=@IMPORT_EXAMPLE.json" http://localhost:8000/api/import/json
```

### 7. 查看详细错误信息

现在前端已经添加了详细的错误日志，在浏览器控制台中应该能看到：
- `[Import] 发送JSON导入请求: ...`
- `[Import] JSON导入成功: ...` 或 `[Import] JSON导入失败: ...`

### 8. 检查文件格式

确保导入的文件：
- 是有效的JSON或YAML格式
- 文件大小不超过限制
- 文件编码是UTF-8

## 如果仍然无法解决

请提供以下信息：
1. 浏览器控制台的完整错误信息
2. 浏览器Network标签中请求的详细信息（URL、状态码、响应内容）
3. 后端控制台的输出
4. 后端是否成功启动（能看到启动信息）

