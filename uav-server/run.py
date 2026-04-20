"""
开发环境启动脚本

本脚本用于在开发环境中快速启动 FastAPI 服务
自动处理虚拟环境检查和依赖安装

使用方法:
    python run.py

功能:
    1. 检查虚拟环境是否存在
    2. 自动创建虚拟环境（如果不存在）
    3. 自动安装依赖（如果未安装）
    4. 启动 FastAPI 开发服务器
"""

import os
import sys
import subprocess
import venv
from pathlib import Path


def get_venv_path() -> Path:
    """获取虚拟环境路径"""
    return Path(__file__).parent / "venv"


def get_python_executable() -> str:
    """获取虚拟环境中的 Python 可执行文件路径"""
    venv_path = get_venv_path()
    
    if sys.platform == "win32":
        return str(venv_path / "Scripts" / "python.exe")
    else:
        return str(venv_path / "bin" / "python")


def get_pip_executable() -> str:
    """获取虚拟环境中的 pip 可执行文件路径"""
    venv_path = get_venv_path()
    
    if sys.platform == "win32":
        return str(venv_path / "Scripts" / "pip.exe")
    else:
        return str(venv_path / "bin" / "pip")


def check_venv_exists() -> bool:
    """检查虚拟环境是否存在"""
    venv_path = get_venv_path()
    python_exe = get_python_executable()
    return venv_path.exists() and os.path.exists(python_exe)


def create_venv():
    """创建虚拟环境"""
    print("📦 创建虚拟环境...")
    venv_path = get_venv_path()
    venv.create(venv_path, with_pip=True)
    print("✅ 虚拟环境创建成功")


def install_dependencies():
    """安装依赖"""
    print("📦 安装依赖...")
    pip_exe = get_pip_executable()
    
    # 升级 pip
    subprocess.run([pip_exe, "install", "--upgrade", "pip"], check=True)
    
    # 安装依赖
    subprocess.run(
        [pip_exe, "install", "-r", "requirements.txt"],
        check=True
    )
    print("✅ 依赖安装成功")


def check_dependencies_installed() -> bool:
    """检查依赖是否已安装"""
    pip_exe = get_pip_executable()
    try:
        result = subprocess.run(
            [pip_exe, "show", "fastapi"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except Exception:
        return False


def start_server():
    """启动 FastAPI 服务器"""
    print("🚀 启动 FastAPI 服务器...")
    print("📚 API 文档地址: http://localhost:8000/docs")
    print("📚 ReDoc 地址: http://localhost:8000/redoc")
    print("🛑 按 Ctrl+C 停止服务器\n")
    
    python_exe = get_python_executable()
    
    # 使用 uvicorn 启动
    subprocess.run([
        python_exe, "-m", "uvicorn",
        "app.main:app",
        "--reload",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--log-level", "info"
    ])


def main():
    """主函数"""
    print("=" * 50)
    print("无人机飞行申请系统 - 开发环境启动脚本")
    print("=" * 50 + "\n")
    
    # 检查虚拟环境
    if not check_venv_exists():
        print("⚠️ 虚拟环境不存在")
        create_venv()
        install_dependencies()
    else:
        print("✅ 虚拟环境已存在")
        
        # 检查依赖
        if not check_dependencies_installed():
            print("⚠️ 依赖未安装")
            install_dependencies()
        else:
            print("✅ 依赖已安装")
    
    print()
    
    # 启动服务器
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n\n👋 服务器已停止")
        sys.exit(0)


if __name__ == "__main__":
    main()
