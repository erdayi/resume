from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os
import git
from datetime import datetime
import subprocess
import urllib.parse

app = Flask(__name__)
CORS(app)

# 简历数据文件路径
RESUME_FILE = 'resume_data.json'
GIT_REPO_PATH = '.'
GITHUB_CONFIG_FILE = 'github_config.json'

# 加载GitHub配置
def load_github_config():
    """加载GitHub配置"""
    if os.path.exists(GITHUB_CONFIG_FILE):
        with open(GITHUB_CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {
        "github_repo_url": "https://github.com/erdayi/resume.git",
        "github_token": None,
        "git_remote_name": "origin",
        "git_branch": "main",
        "auto_push": True,
        "commit_message_template": "Update resume via web interface - {timestamp}"
    }

# GitHub配置
GITHUB_CONFIG = load_github_config()

# 默认简历数据结构
DEFAULT_RESUME = {
    "personal_info": {
        "name": "您的姓名",
        "email": "your.email@example.com",
        "phone": "138-0000-0000",
        "location": "城市, 国家",
        "website": "",
        "linkedin": "",
        "github": ""
    },
    "summary": "在这里写一段简短的个人简介...",
    "experience": [
        {
            "company": "公司名称",
            "position": "职位名称",
            "start_date": "2020-01-01",
            "end_date": "至今",
            "description": "工作职责和成就描述...",
            "technologies": ["技术栈1", "技术栈2"]
        }
    ],
    "education": [
        {
            "school": "学校名称",
            "degree": "学位",
            "field": "专业",
            "start_date": "2016-09-01",
            "end_date": "2020-06-01",
            "description": "相关课程或成就..."
        }
    ],
    "skills": {
        "technical": ["Python", "JavaScript", "HTML/CSS"],
        "soft": ["团队协作", "问题解决", "沟通能力"]
    },
    "projects": [
        {
            "name": "项目名称",
            "description": "项目描述...",
            "technologies": ["技术栈"],
            "url": "项目链接",
            "github": "GitHub链接"
        }
    ],
    "certifications": [
        {
            "name": "证书名称",
            "issuer": "发证机构",
            "date": "获得日期",
            "url": ""
        }
    ]
}

def load_resume():
    """加载简历数据"""
    if os.path.exists(RESUME_FILE):
        with open(RESUME_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_RESUME

def save_resume(data):
    """保存简历数据"""
    with open(RESUME_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def git_commit_and_push(message=None):
    """提交并推送Git更改到GitHub"""
    try:
        repo = git.Repo(GIT_REPO_PATH)

        # 生成提交信息
        if message is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message = GITHUB_CONFIG["commit_message_template"].format(timestamp=timestamp)

        # 检查是否有更改
        if not repo.is_dirty() and len(repo.untracked_files) == 0:
            return True, "No changes to commit"

        # 添加所有更改
        repo.git.add('.')

        # 提交更改
        repo.index.commit(message)

        # 配置远程仓库
        remote_name = GITHUB_CONFIG["git_remote_name"]
        repo_url = GITHUB_CONFIG["github_repo_url"]

        # 如果提供了GitHub token，修改URL以包含认证信息
        if GITHUB_CONFIG["github_token"]:
            # 解析URL并添加token认证
            parsed_url = urllib.parse.urlparse(repo_url)
            if parsed_url.scheme in ['http', 'https']:
                # 对于HTTPS URL，添加token到URL中
                auth_url = repo_url.replace('https://', f'https://{GITHUB_CONFIG["github_token"]}@')
                repo_url = auth_url

        try:
            # 检查远程仓库是否存在
            if remote_name in [r.name for r in repo.remotes]:
                remote = repo.remote(remote_name)
                # 更新远程URL
                remote.set_url(repo_url)
            else:
                # 添加新的远程仓库
                remote = repo.create_remote(remote_name, repo_url)

            # 推送到远程仓库
            push_result = remote.push(GITHUB_CONFIG["git_branch"])
            push_success = all(ref.flags & git.PushInfo.ERROR == 0 for ref in push_result)

            if push_success:
                return True, f"Successfully committed and pushed to GitHub: {message}"
            else:
                return False, "Push failed - check your GitHub token and repository permissions"

        except git.GitCommandError as git_error:
            return False, f"Git push error: {str(git_error)}"

    except Exception as e:
        return False, f"Error: {str(e)}"

@app.route('/')
def index():
    """简历展示页面"""
    resume_data = load_resume()
    return render_template('resume.html', resume=resume_data)

@app.route('/edit')
def edit():
    """简历编辑页面"""
    resume_data = load_resume()
    return render_template('edit.html', resume=resume_data)

@app.route('/api/resume', methods=['GET'])
def get_resume():
    """获取简历数据"""
    return jsonify(load_resume())

@app.route('/api/resume', methods=['POST'])
def update_resume():
    """更新简历数据"""
    try:
        data = request.get_json()
        save_resume(data)

        # 自动提交到Git
        success, message = git_commit_and_push("Update resume via web interface")

        return jsonify({
            "success": success,
            "message": message
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/git/status')
def git_status():
    """获取Git状态"""
    try:
        repo = git.Repo(GIT_REPO_PATH)
        status = repo.git.status()

        # 获取远程仓库信息
        remotes = {}
        for remote in repo.remotes:
            remotes[remote.name] = {
                "url": remote.url,
                "fetch_url": remote.fetch_url
            }

        # 获取最后一次提交信息
        try:
            last_commit = repo.head.commit
            commit_info = {
                "message": last_commit.message.strip(),
                "author": last_commit.author.name,
                "date": last_commit.committed_datetime.isoformat(),
                "hexsha": last_commit.hexsha[:8]
            }
        except:
            commit_info = None

        return jsonify({
            "status": "success",
            "git_status": status,
            "remotes": remotes,
            "last_commit": commit_info,
            "branch": repo.active_branch.name if not repo.head.is_detached else "detached"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })

@app.route('/api/git/init', methods=['POST'])
def init_git_repo():
    """初始化Git仓库"""
    try:
        if not os.path.exists('.git'):
            repo = git.Repo.init(GIT_REPO_PATH)

            # 创建初始提交
            save_resume(DEFAULT_RESUME)
            repo.index.add(['.'])
            repo.index.commit("Initial resume setup")

            return jsonify({
                "success": True,
                "message": "Git repository initialized"
            })
        else:
            return jsonify({
                "success": False,
                "message": "Git repository already exists"
            })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        })

@app.route('/api/github/config', methods=['GET'])
def get_github_config():
    """获取GitHub配置"""
    # 不返回token信息以确保安全
    config = GITHUB_CONFIG.copy()
    config["github_token"] = "****" if config["github_token"] else None
    return jsonify(config)

@app.route('/api/github/config', methods=['POST'])
def update_github_config():
    """更新GitHub配置"""
    try:
        new_config = request.get_json()

        # 验证必需字段
        required_fields = ["github_repo_url"]
        for field in required_fields:
            if field not in new_config:
                return jsonify({
                    "success": False,
                    "message": f"Missing required field: {field}"
                }), 400

        # 更新配置
        global GITHUB_CONFIG
        GITHUB_CONFIG.update(new_config)

        # 保存到文件
        with open(GITHUB_CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(GITHUB_CONFIG, f, indent=2, ensure_ascii=False)

        return jsonify({
            "success": True,
            "message": "GitHub configuration updated successfully"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route('/api/github/test-push', methods=['POST'])
def test_github_push():
    """测试GitHub推送功能"""
    try:
        # 创建一个小的测试更改
        test_data = load_resume()
        test_data["_test_timestamp"] = datetime.now().isoformat()

        # 保存测试数据
        save_resume(test_data)

        # 尝试推送
        success, message = git_commit_and_push("Test push to GitHub - " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        # 恢复原始数据
        del test_data["_test_timestamp"]
        save_resume(test_data)

        return jsonify({
            "success": success,
            "message": message
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

if __name__ == '__main__':
    # 确保简历数据文件存在
    if not os.path.exists(RESUME_FILE):
        save_resume(DEFAULT_RESUME)

    app.run(debug=True, host='0.0.0.0', port=5000)
