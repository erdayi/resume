# 在线简历系统

一个基于Python Flask和Git仓库的实时更新在线简历系统。

## 功能特性

- 📄 **美观的简历展示** - 响应式设计，支持移动端访问
- ✏️ **实时编辑** - Web界面在线编辑简历内容
- 🔄 **自动同步** - 编辑后自动提交到Git仓库
- 📊 **数据持久化** - JSON格式存储简历数据
- 🌐 **一键部署** - 支持GitHub Pages等静态托管

## 技术栈

- **后端**: Python Flask
- **前端**: HTML/CSS/JavaScript + Bootstrap
- **数据存储**: JSON文件
- **版本控制**: Git + GitPython
- **部署**: 可部署到任何支持Python的应用服务器

## 快速开始

### 1. 环境准备

确保安装了Python 3.7+：

```bash
python --version
```

### 2. 安装依赖

```bash
cd online_resume
pip install -r requirements.txt
```

### 3. 初始化Git仓库

```bash
git init
git add .
git commit -m "Initial commit"
```

### 4. 运行应用

```bash
python app.py
```

访问 `http://localhost:5000` 查看简历，访问 `http://localhost:5000/edit` 编辑简历。

## 使用说明

### 编辑简历

1. 访问 `/edit` 页面
2. 在表单中修改简历信息
3. 点击"保存"按钮自动保存并同步到Git

### 数据结构

简历数据以JSON格式存储在 `resume_data.json` 文件中：

```json
{
  "personal_info": {
    "name": "姓名",
    "email": "邮箱",
    "phone": "电话",
    "location": "地址"
  },
  "summary": "个人简介",
  "experience": [...],
  "education": [...],
  "skills": {...},
  "projects": [...],
  "certifications": [...]
}
```

## 部署方式

### 方案1: 传统服务器部署

```bash
# 使用Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### 方案2: Docker部署

创建 `Dockerfile`：

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "app.py"]
```

### 方案3: 云平台部署

- **Heroku**: 添加 `Procfile` 文件
- **Vercel**: 配置Python runtime
- **Railway**: 自动检测Flask应用

## Git集成说明

### 自动提交功能

每次保存简历时，系统会：

1. 更新 `resume_data.json` 文件
2. 添加文件到Git暂存区
3. 提交更改到本地仓库
4. 推送到远程仓库（如果配置了）

### 配置远程仓库

```bash
# 添加远程仓库
git remote add origin https://github.com/yourusername/your-resume-repo.git

# 推送初始版本
git push -u origin main
```

## API接口

### 获取简历数据
```
GET /api/resume
```

### 更新简历数据
```
POST /api/resume
Content-Type: application/json

{
  "personal_info": {...},
  "summary": "...",
  ...
}
```

### Git状态查询
```
GET /api/git/status
```

### 初始化Git仓库
```
POST /api/git/init
```

## 自定义配置

### 修改端口
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)  # 修改端口
```

### 添加环境变量
```python
import os
GIT_REMOTE_URL = os.getenv('GIT_REMOTE_URL', 'origin')
```

## 安全建议

1. **生产环境关闭调试模式**
2. **配置HTTPS**
3. **添加用户认证**
4. **限制API访问频率**
5. **备份数据**

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！
