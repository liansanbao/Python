# _*_ coding: utf-8 _*_
# @File : ResponsiveLayout.py
# @desc : 把 Designer 里的绝对坐标界面转换成可伸缩布局，保证放大/缩小不变形
from collections import namedtuple

from PyQt6.QtWidgets import (
    QWidget, QGroupBox, QTabWidget, QVBoxLayout, QHBoxLayout, QAbstractScrollArea,
    QTableView, QTreeView, QTextEdit, QPlainTextEdit, QPushButton, QLabel,
    QLineEdit, QComboBox, QDateEdit, QAbstractSpinBox, QSizePolicy, QStackedWidget,
    QScrollArea, QSplitter,
)
from PyQt6.QtCore import Qt

_Box = namedtuple('_Box', 'x y w h')

_EXPANDING_WIDGETS = (
    QTableView, QTreeView, QTextEdit, QPlainTextEdit, QAbstractScrollArea,
    QTabWidget,
)
_INPUT_WIDGETS = (QLineEdit, QComboBox, QDateEdit, QAbstractSpinBox)
# 这些控件内部结构由 Qt 自己管理，不能给它们加布局
_SKIP_SELF = (
    QAbstractScrollArea, QComboBox, QAbstractSpinBox, QTabWidget,
    QStackedWidget, QSplitter, QScrollArea,
)


def _snapshot(widget):
    g = widget.geometry()
    return _Box(g.x(), g.y(), g.width(), g.height())


def _rows(boxes):
    """按纵向重叠把控件归成行。"""
    rows = []
    for box in sorted(boxes, key=lambda b: (b.y, b.x)):
        placed = False
        for row in rows:
            overlap = min(box.y + box.h, row['bottom']) - max(box.y, row['top'])
            if overlap > 0.5 * min(box.h, row['bottom'] - row['top']):
                row['items'].append(box)
                row['top'] = min(row['top'], box.y)
                row['bottom'] = max(row['bottom'], box.y + box.h)
                placed = True
                break
        if not placed:
            rows.append({'top': box.y, 'bottom': box.y + box.h, 'items': [box]})
    return rows


def _is_expanding(widget, box=None):
    if isinstance(widget, _EXPANDING_WIDGETS):
        return True
    # 卡片（QGroupBox）横向始终铺满；运行后才填内容的空卡片也一样
    if isinstance(widget, QGroupBox):
        return True
    if widget.layout() is not None:
        return box is not None and box.h >= 150
    return False


def _relayout(container):
    if container.layout() is not None:
        return False
    kids = [w for w in container.findChildren(QWidget, options=Qt.FindChildOption.FindDirectChildrenOnly)
            if not w.isWindow() and w.width() > 0 and w.height() > 0]
    if not kids:
        return False

    boxes = [(_snapshot(w), w) for w in kids]
    by_widget = {w: b for b, w in boxes}

    if len(kids) == 1:
        box, only = boxes[0]
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(only)
        only.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        return True

    rows = _rows([b for b, _ in boxes])

    if isinstance(container, QGroupBox):
        margins = (12, 26, 12, 10)
    elif container.parentWidget() is not None and isinstance(container.parentWidget(), QTabWidget):
        margins = (6, 8, 6, 6)
    else:
        margins = (4, 4, 4, 4)

    vbox = QVBoxLayout(container)
    vbox.setContentsMargins(*margins)
    vbox.setSpacing(8)

    design_width = max((b.x + b.w for b, _ in boxes), default=container.width()) or container.width()

    for row in sorted(rows, key=lambda r: r['top']):
        items = sorted(row['items'], key=lambda b: b.x)
        hbox = QHBoxLayout()
        hbox.setSpacing(8)
        hbox.setContentsMargins(0, 0, 0, 0)

        stretch_added = False
        for i, box in enumerate(items):
            widget = next(w for b, w in boxes if b is box)
            # 分页/操作按钮组靠右：位于右侧 72% 之后的第一个按钮前插入弹簧
            if (not stretch_added and isinstance(widget, QPushButton)
                    and box.x >= 0.72 * design_width):
                hbox.addStretch(1)
                stretch_added = True

            if _is_expanding(widget, box):
                hbox.addWidget(widget, 1)
            elif isinstance(widget, _INPUT_WIDGETS):
                max_w = max(120, int(box.w * 1.6))
                widget.setMaximumWidth(max_w)
                hbox.addWidget(widget, max(1, box.w // 40))
            else:
                hbox.addWidget(widget, 0)

        row_expands = any(_is_expanding(next(w for b, w in boxes if b is box), box) for box in items)
        if not stretch_added and not row_expands:
            hbox.addStretch(1)

        vbox.addLayout(hbox)
        tall = max(b.h for b in items) >= 150
        stretch = max(1, int(max(b.h for b in items) // 100)) if tall else 0
        if stretch == 0:
            max_h = max(b.h for b in items)
            for box in items:
                w = next(w for b, w in boxes if b is box)
                if isinstance(w, (QLabel, QPushButton)):
                    w.setMaximumHeight(max(24, min(max_h, 34)))
        vbox.setStretch(vbox.count() - 1, stretch)

    # 让每行控件高度自然，表格类占满剩余空间
    for box, w in boxes:
        if _is_expanding(w, box) or box.h >= 150:
            w.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        elif isinstance(w, _INPUT_WIDGETS):
            w.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        elif isinstance(w, (QLabel, QPushButton)):
            w.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

    return True


def _walk(container):
    """自底向上处理：先处理子容器，再装父容器。"""
    if isinstance(container, QStackedWidget):
        for i in range(container.count()):
            page = container.widget(i)
            if page is not None:
                _walk(page)
        return
    if isinstance(container, QScrollArea):
        inner = container.widget()
        if inner is not None:
            _walk(inner)
        return
    if isinstance(container, _SKIP_SELF):
        return

    for child in container.findChildren(QWidget, options=Qt.FindChildOption.FindDirectChildrenOnly):
        if child.isWindow():
            continue
        _walk(child)
    _relayout(container)


def make_responsive(window):
    """主窗口入口：centralwidget 用布局托管 Tab，所有页面/分组框自适应。"""
    central = window.centralWidget()
    if central is None:
        return
    tab = central.findChild(QTabWidget)
    if tab is not None:
        for i in range(tab.count()):
            page = tab.widget(i)
            if page is not None:
                _walk(page)
        outer = QVBoxLayout(central)
        outer.setContentsMargins(10, 6, 10, 8)
        outer.setSpacing(0)
        outer.addWidget(tab)
        tab.setDocumentMode(True)
        tab.tabBar().setDrawBase(False)
        tab.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
