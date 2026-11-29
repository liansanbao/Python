# _*_ coding: utf-8 _*_
# @File : PopupMenu.py
# @desc : 与主界面白卡片风格一致的右键菜单
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QGraphicsDropShadowEffect, QMenu

from .UiTheme import ACCENT, BORDER, CARD, MUTED, TEXT

MENU_QSS = f"""
QMenu {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 10px;
    padding: 6px;
    color: {TEXT};
    font-family: "Microsoft YaHei UI", "Segoe UI", "微软雅黑";
    font-size: 10.5pt;
}}
QMenu::item {{
    background: transparent;
    color: {TEXT};
    padding: 9px 32px 9px 14px;
    border-radius: 7px;
    min-width: 118px;
}}
QMenu::item:selected {{
    background: #EAF1FF;
    color: #1F4FD8;
}}
QMenu::item:disabled {{
    color: {MUTED};
}}
QMenu::separator {{
    height: 1px;
    background: #EEF1F6;
    margin: 5px 8px;
}}
"""


class CardMenu(QMenu):
    """圆角白卡片右键菜单，透明窗口让圆角外不出现灰底。"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setStyleSheet(MENU_QSS)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(31, 41, 55, 60))
        self.setGraphicsEffect(shadow)
