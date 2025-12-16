#!/usr/bin/env python3
"""
测试应用是否能正常运行
"""
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.getcwd())

def test_imports():
    """测试导入"""
    try:
        from app import app, load_resume, save_resume
        print("✅ Flask应用导入成功")
        return True
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        return False

def test_resume_data():
    """测试简历数据"""
    try:
        from app import load_resume
        resume = load_resume()
        required_fields = ['personal_info', 'summary', 'experience', 'education', 'skills']
        for field in required_fields:
            if field not in resume:
                print(f"❌ 简历数据缺少字段: {field}")
                return False
        print("✅ 简历数据结构正确")
        return True
    except Exception as e:
        print(f"❌ 简历数据测试失败: {e}")
        return False

def test_flask_context():
    """测试Flask上下文"""
    try:
        from app import app
        with app.app_context():
            print("✅ Flask上下文测试成功")
        return True
    except Exception as e:
        print(f"❌ Flask上下文测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 测试在线简历系统")
    print("=" * 40)

    tests = [
        ("导入测试", test_imports),
        ("简历数据测试", test_resume_data),
        ("Flask上下文测试", test_flask_context)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        if test_func():
            passed += 1

    print(f"\n📊 测试结果: {passed}/{total} 通过")

    if passed == total:
        print("🎉 所有测试通过！应用可以正常运行")
        print("\n🚀 启动命令:")
        print("   python start.py         # 推荐")
        print("   python app.py          # 直接启动")
        print("   ./run.bat             # Windows批处理")
        return 0
    else:
        print("❌ 部分测试失败，请检查配置")
        return 1

if __name__ == '__main__':
    sys.exit(main())
