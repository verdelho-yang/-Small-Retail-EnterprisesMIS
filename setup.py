# setup.py - 安装和初始化脚本
import subprocess
import sys
import os
from pathlib import Path


def print_header():
    """打印漂亮的标题"""
    print("=" * 60)
    print("           🏪 Python商店系统安装器 🏪")
    print("=" * 60)
    print()


def check_python_version():
    """检查Python版本"""
    print("🔍 检查Python版本...")
    if sys.version_info < (3, 8):
        print("❌ Python版本太低！需要3.8或更高版本")
        print(f"当前版本：{sys.version}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    return True


def install_requirements():
    """安装依赖包"""
    print("\n📦 安装依赖包...")
    print("-" * 40)

    # 尝试安装完整版本，如果失败则安装简化版
    requirements_file = "requirements.txt"
    simple_file = "requirements_simple.txt"

    # 创建简化版requirements
    if not os.path.exists(simple_file):
        with open(simple_file, 'w', encoding='utf-8') as f:
            f.write("""# 简化的依赖列表，兼容Python 3.13
mysql-connector-python==8.2.0
customtkinter==5.2.0
Pillow==10.1.0
""")

    try:
        print("1. 安装基本依赖...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])

        # 先安装简化版
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", simple_file])
        print("✅ 基本依赖安装完成！")

        # 尝试安装pandas，如果失败也没关系
        try:
            print("2. 尝试安装pandas（可选）...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas==2.1.4"])
            print("✅ pandas安装完成！")
        except:
            print("⚠️ pandas安装失败，系统仍可正常运行")

        return True

    except subprocess.CalledProcessError as e:
        print(f"❌ 安装失败：{e}")
        return False

def setup_database():
    """设置数据库"""
    print("\n💾 设置数据库...")
    print("-" * 40)

    try:
        # 导入数据库设置模块
        from database.setup_database import setup_store_database
        return setup_store_database()
    except ImportError as e:
        print(f"❌ 无法导入数据库模块：{e}")
        return False


def main():
    """主函数"""
    print_header()

    # 检查Python版本
    if not check_python_version():
        return

    while True:
        print("\n请选择操作：")
        print("1. 安装依赖包")
        print("2. 设置数据库（第一次运行需要）")
        print("3. 启动商店系统")
        print("4. 退出")

        choice = input("\n请输入选项 (1-4): ").strip()

        if choice == '1':
            install_requirements()
        elif choice == '2':
            if setup_database():
                print("\n🎉 数据库设置完成！")
        elif choice == '3':
            print("\n🚀 启动商店系统...")
            try:
                from gui.main_window import StoreApp
                app = StoreApp()
                app.run()
            except ImportError as e:
                print(f"❌ 启动失败：{e}")
                print("请先安装依赖包和设置数据库")
        elif choice == '4':
            print("\n👋 再见！")
            break
        else:
            print("❌ 无效选项，请重新输入")


if __name__ == "__main__":
    main()