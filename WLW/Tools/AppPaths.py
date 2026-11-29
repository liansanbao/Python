# _*_ coding: utf-8 _*_
# @File : AppPaths.py
# @desc : 统一解析应用安装根目录，避免因启动目录不同找不到 config/日志/数据库
import os
import sys


def installRoot() -> str:
    """返回包含 _internal 目录的根目录。

    依次尝试：当前工作目录、exe 所在目录、_MEIPASS 及其父目录、源码项目根。
    """
    roots = [os.getcwd()]

    if getattr(sys, 'frozen', False):
        roots.append(os.path.dirname(os.path.abspath(sys.executable)))

    meipass = getattr(sys, '_MEIPASS', '')
    if meipass:
        # onedir 打包时 _MEIPASS 指向 exe 同级的 _internal，其父目录才是安装根
        roots.append(os.path.dirname(meipass))
        roots.append(meipass)

    # Tools/AppPaths.py -> WLW
    roots.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    for root in roots:
        if root and os.path.isdir(os.path.join(root, '_internal')):
            return root

    return roots[0]


def configPath() -> str:
    return os.path.join(installRoot(), '_internal', 'config', 'config.ini')


def dbPath() -> str:
    return os.path.join(installRoot(), '_internal', 'config', 'wlw.db')


def resolvePath(path: str) -> str:
    """相对路径按安装根目录解析"""
    if not path:
        return path
    if os.path.isabs(path):
        return path
    return os.path.join(installRoot(), path)
