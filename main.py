# main.py - 完整版商店系统主入口
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    """主函数"""
    try:
        from gui.main_window import StoreApp
        app = StoreApp()
        app.run()
    except Exception as e:
        print(f"启动失败：{e}")
        print("\n请确保：")
        print("1. MySQL数据库服务已启动")
        print("2. 已安装所有依赖包（运行 python setup.py）")
        print("3. 已设置数据库（选择选项2）")
        input("\n按回车键退出...")


if __name__ == "__main__":
    main()