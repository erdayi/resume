# GitHub自动推送设置指南

本指南将帮助您配置在线简历系统，使其能够在修改简历后自动提交并推送到GitHub仓库。

## 🔑 获取GitHub Personal Access Token

### 步骤1: 访问GitHub Token设置页面
1. 打开浏览器，访问: https://github.com/settings/tokens
2. 点击 "Generate new token (classic)"

### 步骤2: 配置Token权限
在创建Token时，需要选择以下权限：
- ✅ `repo` - Full control of private repositories
  - 或者如果使用公共仓库，也可以选择:
  - ✅ `public_repo` - Access public repositories

### 步骤3: 生成并保存Token
1. 点击 "Generate token"
2. **重要**: 复制生成的token并保存好（页面关闭后将无法再次查看）

## ⚙️ 配置简历系统

### 方法1: 通过Web界面配置（推荐）
1. 启动简历系统: `python start.py`
2. 访问编辑页面: http://localhost:5000/edit
3. 点击 "GitHub设置" 按钮
4. 填入以下信息：
   - **GitHub仓库URL**: `https://github.com/erdayi/resume.git`
   - **GitHub Token**: 刚才生成的token
   - **远程仓库名称**: `origin` (默认)
   - **分支名称**: `main` (或 `master`)
5. 点击 "保存配置"

### 方法2: 直接编辑配置文件
编辑 `github_config.json` 文件：

```json
{
  "github_repo_url": "https://github.com/erdayi/resume.git",
  "github_token": "ghp_your_token_here",
  "git_remote_name": "origin",
  "git_branch": "main",
  "auto_push": true,
  "commit_message_template": "Update resume via web interface - {timestamp}"
}
```

## 🧪 测试推送功能

配置完成后，点击编辑页面上的 "测试推送" 按钮来验证配置是否正确。

测试成功后，您每次保存简历时都会自动：
1. 提交更改到本地Git仓库
2. 推送到GitHub仓库
3. 生成带时间戳的提交信息

## 📝 提交信息格式

默认提交信息格式：`Update resume via web interface - {timestamp}`

您可以在GitHub设置中自定义提交信息模板。

## 🔍 故障排除

### 问题: 推送失败 - Authentication failed
**解决方案**:
- 检查GitHub Token是否正确
- 确认Token有适当的权限
- 检查Token是否过期

### 问题: Repository not found
**解决方案**:
- 确认仓库URL格式正确
- 检查仓库是否存在且可访问
- 确认用户名和仓库名拼写正确

### 问题: Push rejected - non-fast-forward
**解决方案**:
- 本地仓库可能与远程仓库不同步
- 尝试手动拉取最新更改: `git pull origin main`

### 查看Git状态
访问 `http://localhost:5000/api/git/status` 可以查看当前Git状态和远程仓库信息。

## 🔒 安全注意事项

1. **不要分享您的GitHub Token**
2. **定期轮换Token**: 建议每3-6个月更换一次
3. **限制Token权限**: 只给予必要权限
4. **监控使用情况**: 在GitHub设置中查看Token使用情况

## 🎯 使用流程

1. **配置GitHub** (一次性设置)
2. **编辑简历** (在Web界面中)
3. **自动保存** (系统自动提交并推送)
4. **查看更新** (在GitHub仓库中查看最新提交)

现在您的简历系统已经完全配置为自动推送到GitHub了！🎉
