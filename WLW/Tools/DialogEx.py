# -*- coding: utf-8 -*-
"""统一的应用内弹出提示框。"""
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QDialog, QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget,
)

_KINDS = {
    'info': ('i', '#2F6BFF'),
    'success': ('✓', '#16A34A'),
    'warning': ('!', '#D97706'),
    'error': ('×', '#DC2626'),
    'question': ('?', '#2F6BFF'),
}


def _resolve_parent(parent):
    """兼容动作层传入 Ui_WLW 界面对象的情况，取它内部的真实 QWidget。"""
    if parent is None or isinstance(parent, QWidget):
        return parent
    for name in ('mainWindow', 'window', 'widget', 'formLayoutWidget',
                 'tabWidget', 'centralwidget', 'parentWidget'):
        candidate = getattr(parent, name, None)
        if callable(candidate):
            try:
                candidate = candidate()
            except TypeError:
                continue
        if isinstance(candidate, QWidget):
            return candidate
    return None


class MessageDialog(QDialog):
    """白卡片 + 彩色类型徽标 + 右对齐按钮，与主界面主题一致。"""

    def __init__(self, parent, title, text, kind='info', confirm=False,
                 ok_text='确定', cancel_text='取消'):
        parent = _resolve_parent(parent)
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setFixedWidth(470)
        if parent is not None:
            self.setWindowIcon(parent.windowIcon())

        mark, color = _KINDS.get(kind, _KINDS['info'])
        self.setStyleSheet(f"""
            QDialog {{ background: #F4F6FB; }}
            QFrame#msgCard {{
                background: #FFFFFF;
                border: 1px solid #E4EAF2;
                border-radius: 12px;
            }}
            QLabel#msgTitle {{
                color: #1F2A44;
                font-family: "Microsoft YaHei UI", "微软雅黑";
                font-size: 15px;
                font-weight: 600;
            }}
            QLabel#msgText {{
                color: #334155;
                font-family: "Microsoft YaHei UI", "微软雅黑";
                font-size: 10.5pt;
            }}
            QLabel#msgIcon {{
                background: {color};
                border-radius: 18px;
                color: #FFFFFF;
                font-size: 18px;
                font-weight: 700;
            }}
            QPushButton {{
                background: #EEF2F8;
                color: #1F2937;
                border: 1px solid transparent;
                border-radius: 8px;
                padding: 5px 16px;
                min-width: 78px;
                min-height: 28px;
                font-weight: 600;
            }}
            QPushButton:hover {{ background: #E3EAF6; }}
            QPushButton:pressed {{ background: #D6E0EF; }}
            QPushButton[kind="primary"] {{ background: #2F6BFF; color: #FFFFFF; }}
            QPushButton[kind="primary"]:hover {{ background: #245BE0; }}
            QPushButton[kind="primary"]:pressed {{ background: #1D4FC8; }}
            QPushButton[kind="ghost"] {{ background: transparent; border: 1px solid #DCE3ED; color: #475569; }}
            QPushButton[kind="ghost"]:hover {{ background: #F3F7FD; border-color: #C7D4E6; }}
        """)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(12, 12, 12, 12)
        outer.setSpacing(0)

        card = QFrame(self)
        card.setObjectName('msgCard')
        outer.addWidget(card)
        body = QVBoxLayout(card)
        body.setContentsMargins(24, 20, 24, 18)
        body.setSpacing(16)

        head = QHBoxLayout()
        head.setSpacing(12)
        badge = QLabel(mark, card)
        badge.setObjectName('msgIcon')
        badge.setFixedSize(36, 36)
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        head.addWidget(badge, 0, Qt.AlignmentFlag.AlignVCenter)
        title_label = QLabel(title, card)
        title_label.setObjectName('msgTitle')
        title_label.setWordWrap(True)
        head.addWidget(title_label, 1, Qt.AlignmentFlag.AlignVCenter)
        body.addLayout(head)

        text_label = QLabel(text, card)
        text_label.setObjectName('msgText')
        text_label.setWordWrap(True)
        text_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        text_label.setMinimumWidth(380)
        body.addWidget(text_label)

        actions = QHBoxLayout()
        actions.setSpacing(10)
        actions.addStretch(1)
        if confirm:
            cancel = QPushButton(cancel_text, card)
            cancel.setProperty('kind', 'ghost')
            cancel.clicked.connect(self.reject)
            actions.addWidget(cancel)
        ok = QPushButton(ok_text, card)
        ok.setProperty('kind', 'primary')
        ok.setDefault(True)
        ok.clicked.connect(self.accept)
        actions.addWidget(ok)
        body.addLayout(actions)

        ok.setFocus()


def show_message(parent, title, text, kind='info', confirm=False,
                 ok_text='确定', cancel_text='取消'):
    """显示统一样式的提示框；确认框点击确定返回 True。"""
    dialog = MessageDialog(parent, title, text, kind, confirm, ok_text, cancel_text)
    return dialog.exec() == QDialog.DialogCode.Accepted
