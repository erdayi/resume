#!/usr/bin/env python3
"""
在线简历系统启动脚本
"""
import os
import sys
import subprocess
import json

def check_requirements():
    """检查依赖是否已安装"""
    try:
        import flask
        import git
        print("✅ 依赖检查通过")
        return True
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("请运行: pip install -r requirements.txt")
        return False

def init_git_repo():
    """初始化Git仓库"""
    if not os.path.exists('.git'):
        print("📁 初始化Git仓库...")
        try:
            import git
            repo = git.Repo.init('.')
            print("✅ Git仓库初始化成功")
            return True
        except Exception as e:
            print(f"❌ Git仓库初始化失败: {e}")
            return False
    else:
        print("✅ Git仓库已存在")
        return True

def create_initial_commit():
    """创建初始提交"""
    try:
        import git
        repo = git.Repo('.')

        # 检查是否有未提交的更改
        if repo.is_dirty() or len(repo.untracked_files) > 0:
            repo.git.add('.')
            repo.index.commit("Initial resume setup")
            print("✅ 初始提交创建成功")
        else:
            print("✅ 仓库已是最新状态")
        return True
    except Exception as e:
        print(f"⚠️ 初始提交创建失败: {e}")
        return True  # 不影响启动

def check_git_remote():
    """检查Git远程仓库配置"""
    try:
        import git
        repo = git.Repo('.')
        remotes = repo.remotes
        if remotes:
            print(f"✅ 已配置远程仓库: {remotes[0].url}")
        else:
            print("⚠️ 未配置远程仓库，请运行以下命令配置:")
            print("   git remote add origin https://github.com/yourusername/your-resume-repo.git")
        return True
    except Exception as e:
        print(f"⚠️ Git远程仓库检查失败: {e}")
        return True

def start_server():
    """启动Flask服务器"""
    print("\n🚀 启动在线简历系统...")
    print("📱 简历展示: http://localhost:5000")
    print("✏️ 简历编辑: http://localhost:5000/edit")
    print("按 Ctrl+C 停止服务器\n")

    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except Exception as e:
        print(f"❌ 服务器启动失败: {e}")
        return False

    return True

def main():
    """主函数"""
    print("🎯 在线简历系统启动器")
    print("=" * 40)

    # 检查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return 1

    # 检查依赖
    if not check_requirements():
        return 1

    # 初始化Git仓库
    if not init_git_repo():
        return 1

    # 创建初始提交
    create_initial_commit()

    # 检查Git远程仓库
    check_git_remote()

    # 启动服务器
    if not start_server():
        return 1

    return 0

if __name__ == '__main__':
    sys.exit(main())
