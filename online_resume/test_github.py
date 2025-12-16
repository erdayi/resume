#!/usr/bin/env python3
"""
测试GitHub推送功能
"""
import sys
import os
import json

# 添加当前目录到Python路径
sys.path.insert(0, os.getcwd())

def test_github_config():
    """测试GitHub配置加载"""
    try:
        # 模拟加载配置的逻辑
        config_file = 'github_config.json'
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            print("✅ GitHub配置文件加载成功")
            print(f"   仓库URL: {config.get('github_repo_url')}")
            print(f"   远程名称: {config.get('git_remote_name')}")
            print(f"   分支: {config.get('git_branch')}")
            print(f"   自动推送: {config.get('auto_push')}")
            return True
        else:
            print("❌ GitHub配置文件不存在")
            return False
    except Exception as e:
        print(f"❌ GitHub配置测试失败: {e}")
        return False

def test_app_import():
    """测试应用导入"""
    try:
        from app import app, git_commit_and_push, GITHUB_CONFIG
        print("✅ Flask应用导入成功")
        print(f"   GitHub配置已加载: {GITHUB_CONFIG['github_repo_url']}")
        return True
    except ImportError as e:
        print(f"❌ 应用导入失败: {e}")
        return False

def test_git_repo():
    """测试Git仓库状态"""
    try:
        import git
        repo = git.Repo('.')
        print("✅ Git仓库检测成功")
        print(f"   当前分支: {repo.active_branch.name}")
        print(f"   远程仓库: {len(repo.remotes)} 个")
        for remote in repo.remotes:
            print(f"   - {remote.name}: {remote.url}")
        return True
    except Exception as e:
        print(f"❌ Git仓库测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 GitHub推送功能测试")
    print("=" * 50)

    tests = [
        ("GitHub配置测试", test_github_config),
        ("应用导入测试", test_app_import),
        ("Git仓库测试", test_git_repo)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        if test_func():
            passed += 1

    print(f"\n📊 测试结果: {passed}/{total} 通过")

    if passed == total:
        print("🎉 GitHub推送功能配置正确！")
        print("\n🚀 下一步:")
        print("1. 获取GitHub Personal Access Token")
        print("2. 在编辑页面配置GitHub设置")
        print("3. 测试推送功能")
        print("4. 开始编辑简历")
        return 0
    else:
        print("❌ 部分测试失败，请检查配置")
        return 1

if __name__ == '__main__':
    sys.exit(main())
