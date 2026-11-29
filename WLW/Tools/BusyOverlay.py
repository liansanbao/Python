# _*_ coding: utf-8 _*_
# @File : BusyOverlay.py
# @desc : 检索/加载遮罩：显示运行状态并阻断窗口操作
import functools
import inspect

from PyQt6.QtCore import QObject, QEvent, QRectF, QTimer, Qt
from PyQt6.QtGui import QColor, QPainter, QPen, QBrush
from PyQt6.QtWidgets import (
    QApplication, QWidget, QFrame, QLabel, QVBoxLayout, QHBoxLayout, QGraphicsDropShadowEffect,
)


class _Spinner(QWidget):
    """轻量旋转环，不依赖图片资源。"""

    def __init__(self, parent=None, size=46):
        super().__init__(parent)
        self._angle = 0
        self._size = size
        self.setFixedSize(size, size)
        self._timer = QTimer(self)
        self._timer.setInterval(16)
        self._timer.timeout.connect(self._tick)

    def start(self):
        self._timer.start()

    def stop(self):
        self._timer.stop()

    def _tick(self):
        self._angle = (self._angle + 12) % 360
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(3, 3, self._size - 6, self._size - 6)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor(47, 107, 255, 40), 5))
        p.drawEllipse(rect)
        pen = QPen(QColor('#2F6BFF'), 5)
        p.setPen(pen)
        p.drawArc(rect, -self._angle * 16, 110 * 16)


class _InputGuard(QObject):
    """遮罩期间吞掉全局鼠标/键盘事件，确保界面不可操作。"""

    BLOCKED = {
        QEvent.Type.MouseButtonPress,
        QEvent.Type.MouseButtonRelease,
        QEvent.Type.MouseButtonDblClick,
        QEvent.Type.MouseMove,
        QEvent.Type.Wheel,
        QEvent.Type.KeyPress,
        QEvent.Type.KeyRelease,
        QEvent.Type.ContextMenu,
        QEvent.Type.DragEnter,
        QEvent.Type.DragMove,
        QEvent.Type.Drop,
        QEvent.Type.ShortcutOverride,
    }

    def eventFilter(self, obj, event):
        return event.type() in self.BLOCKED


class BusyOverlay(QWidget):
    """覆盖整个主窗口的半透明遮罩，带卡片与旋转进度。"""

    def __init__(self, parent, title='正在检索数据', subtitle='请稍候，界面暂时不可操作'):
        super().__init__(parent)
        self.setObjectName('busyOverlay')
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet('#busyOverlay { background: rgba(15, 23, 42, 0.42); }')

        card = QFrame(self)
        card.setObjectName('busyCard')
        card.setStyleSheet(
            '#busyCard { background: #FFFFFF; border-radius: 14px; }'
            'QLabel#busyTitle { color: #1F2937; font-size: 15pt; font-weight: 700; }'
            'QLabel#busySub { color: #64748B; font-size: 9.5pt; }'
        )
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(28)
        shadow.setColor(QColor(15, 23, 42, 60))
        shadow.setOffset(0, 8)
        card.setGraphicsEffect(shadow)

        self._spinner = _Spinner(card)
        title_label = QLabel(title, card)
        title_label.setObjectName('busyTitle')
        sub_label = QLabel(subtitle, card)
        sub_label.setObjectName('busySub')

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        text_layout.addWidget(title_label)
        text_layout.addWidget(sub_label)

        card_layout = QHBoxLayout(card)
        card_layout.setContentsMargins(24, 20, 28, 20)
        card_layout.setSpacing(18)
        card_layout.addWidget(self._spinner)
        card_layout.addLayout(text_layout)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        row = QHBoxLayout()
        row.addStretch(1)
        row.addWidget(card)
        row.addStretch(1)
        outer.addStretch(1)
        outer.addLayout(row)
        outer.addStretch(1)

        self._guard = None
        self._depth = 0
        self.hide()

    def show_overlay(self):
        parent = self.parentWidget()
        if parent is None:
            return
        self._depth += 1
        if self._depth > 1:
            return
        self.setGeometry(parent.rect())
        self.raise_()
        self.show()
        self._spinner.start()
        if self._guard is None:
            self._guard = _InputGuard(self)
            QApplication.instance().installEventFilter(self._guard)
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        QApplication.processEvents()

    def hide_overlay(self):
        self._depth = max(0, self._depth - 1)
        if self._depth:
            return
        self._spinner.stop()
        if self._guard is not None:
            QApplication.instance().removeEventFilter(self._guard)
            self._guard = None
        QApplication.restoreOverrideCursor()
        self.hide()
        self.deleteLater()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        parent = self.parentWidget()
        if parent is not None:
            self.setGeometry(parent.rect())


def _resolve_window(first_arg):
    """从 LWLW 实例或任意控件找到主窗口。"""
    win = getattr(first_arg, 'mainWindow', None)
    if win is not None and isinstance(win, QWidget):
        return win
    form = getattr(first_arg, 'window', None)
    if callable(form):
        try:
            w = first_arg.window()
            if isinstance(w, QWidget) and w.isWindow():
                return w
        except Exception:
            return None
    active = QApplication.activeWindow()
    return active


def busy_action(title='正在检索数据', subtitle='请稍候，界面暂时不可操作'):
    """给检索类函数加遮罩：显示状态、阻断输入，异常时也保证关闭。"""

    def decorator(func):
        params = list(inspect.signature(func).parameters.values())
        has_varargs = any(p.kind is inspect.Parameter.VAR_POSITIONAL for p in params)
        max_args = sum(1 for p in params
                       if p.kind in (inspect.Parameter.POSITIONAL_ONLY,
                                     inspect.Parameter.POSITIONAL_OR_KEYWORD))

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # PyQt 会把 clicked(bool) 一并传入；这里按原函数签名裁掉多余实参
            if not has_varargs and len(args) > max_args:
                args = args[:max_args]
            window = _resolve_window(args[0] if args else None)
            overlay = None
            if window is not None:
                overlay = BusyOverlay(window, title, subtitle)
                overlay.show_overlay()
            try:
                return func(*args, **kwargs)
            finally:
                if overlay is not None:
                    overlay.hide_overlay()
                    QApplication.processEvents()
        return wrapper
    return decorator
