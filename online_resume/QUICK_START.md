# 🚀 快速开始指南

## 1. 启动应用

```bash
cd online_resume
python start.py
```

## 2. 配置GitHub（重要）

### 获取GitHub Token
1. 访问: https://github.com/settings/tokens
2. 生成新的Personal Access Token
3. 权限选择: `repo` (完整仓库访问权限)

### 配置仓库
1. 访问: http://localhost:5000/edit
2. 点击 "GitHub设置" 按钮
3. 填入信息:
   - **仓库URL**: `https://github.com/erdayi/resume.git`
   - **GitHub Token**: 你的token
4. 点击 "保存配置"

### 测试推送
1. 点击 "测试推送" 按钮
2. 确认推送成功

## 3. 开始编辑简历

1. 在编辑页面修改简历内容
2. 点击 "保存并推送"
3. 查看GitHub仓库的自动更新

## 🎯 完成！

现在每次编辑简历都会自动推送到 https://github.com/erdayi/resume 仓库！
