# _*_ coding: utf-8 _*_
# @File : UiTheme.py
# @desc : 全局视觉主题：统一配色、控件样式与表格观感
from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QTableView, QTreeView, QTabWidget,
    QLineEdit, QComboBox, QAbstractSpinBox, QDateEdit, QGroupBox, QHeaderView,
    QAbstractScrollArea, QAbstractItemView, QTextEdit, QPlainTextEdit,
)
from PyQt6.QtCore import QEvent, QObject, Qt, QTimer, QTranslator, QLibraryInfo
from PyQt6.QtGui import QFont, QFontMetrics

from .AppPaths import resolvePath

ACCENT = '#2F6BFF'
BG = '#F4F6FB'
CARD = '#FFFFFF'
TEXT = '#1F2937'
MUTED = '#64748B'
BORDER = '#E4EAF2'

# 下拉框向下箭头（绝对路径，避免 Qt 相对路径解析失败后回退成实心三角）
CHEVRON_PATH = resolvePath('_internal/image/chevron-down.svg').replace('\\', '/')

QSS = f"""
QWidget {{
    color: {TEXT};
    font-family: "Microsoft YaHei UI", "Segoe UI", "微软雅黑";
    font-size: 10pt;
}}
QMainWindow, QDialog {{ background: {BG}; }}
QLabel[heading="true"] {{ font-size: 17px; font-weight: 600; color: #1F2A44; }}
QLabel[subheading="true"] {{ color: {MUTED}; }}
QLabel[chip="true"] {{
    background: #F4F6FB;
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 7px 12px;
    color: #55627A;
    font-weight: 600;
}}

QTabWidget::pane {{
    border: none;
    background: transparent;
    border-radius: 0;
    top: 0;
}}
QTabBar {{
    background: transparent;
    border: none;
    outline: none;
}}
QTabBar::tab {{
    background: transparent;
    color: {MUTED};
    border: none;
    border-bottom: 2px solid transparent;
    padding: 9px 20px;
    margin-right: 2px;
    font-weight: 600;
}}
QTabBar::tab:selected {{
    color: {ACCENT};
    border-bottom: 2px solid {ACCENT};
}}
QTabBar::tab:hover:!selected {{ color: {TEXT}; }}

QGroupBox {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 10px;
    margin-top: 9px;
    padding: 8px 8px 8px 8px;
    font-weight: 600;
}}
QFrame[card="true"] {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 12px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    left: 14px;
    top: 1px;
    padding: 0 6px;
    color: {MUTED};
    font-size: 9pt;
    font-weight: 600;
}}

QLineEdit, QComboBox, QDateEdit, QAbstractSpinBox {{
    background: {CARD};
    border: 1px solid #DCE3ED;
    border-radius: 8px;
    padding: 4px 9px;
    min-height: 22px;
    selection-background-color: {ACCENT};
    selection-color: #FFFFFF;
}}
QTextEdit, QPlainTextEdit {{
    background: #FBFCFE;
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 6px;
    selection-background-color: {ACCENT};
    selection-color: #FFFFFF;
}}
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QAbstractSpinBox:focus {{
    border: 1px solid {ACCENT};
}}
QLineEdit:disabled, QComboBox:disabled, QDateEdit:disabled {{ background: #F1F5FA; color: #94A3B8; }}
QComboBox::drop-down, QDateEdit::drop-down {{ border: none; width: 22px; }}
QComboBox::down-arrow, QDateEdit::down-arrow {{ image: url("{CHEVRON_PATH}");
    width: 12px; height: 12px; margin-right: 7px; }}
QComboBox QAbstractItemView {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 4px;
    outline: none;
    selection-background-color: #EAF0FF;
    selection-color: {TEXT};
}}

QPushButton {{
    background: #EEF2F8;
    color: {TEXT};
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 5px 14px;
    min-height: 22px;
    font-weight: 600;
}}
QPushButton:hover {{ background: #E3EAF6; }}
QPushButton:pressed {{ background: #D6E0EF; }}
QPushButton:disabled {{ background: #F1F5FA; color: #A3B0C2; }}
QPushButton[kind="primary"] {{ background: {ACCENT}; color: #FFFFFF; }}
QPushButton[kind="primary"]:hover {{ background: #245BE0; }}
QPushButton[kind="primary"]:pressed {{ background: #1D4FC8; }}
QPushButton[kind="primary"]:disabled {{ background: #A9C1FF; color: #F5F8FF; }}
QPushButton[kind="ghost"] {{ background: transparent; border: 1px solid #DCE3ED; color: #475569; }}
QPushButton[kind="ghost"]:hover {{ background: #F3F7FD; border-color: #C7D4E6; }}
QPushButton[kind="soft"] {{ background: {CARD}; color: {ACCENT}; border: 1px solid #D7E2F5; }}
QPushButton[kind="soft"]:hover {{ background: #F1F6FF; border-color: #B9CCEE; }}
QPushButton[kind="icon"] {{
    padding: 2px;
    border-radius: 6px;
    min-width: 24px; max-width: 24px;
    min-height: 22px; max-height: 24px;
    background: #F2F6FC;
}}
QPushButton[kind="icon"]:hover {{ background: #E4EDFF; }}

QTableView, QTreeView {{
    background: {CARD};
    border: none;
    border-radius: 8px;
    gridline-color: #EDF1F6;
    alternate-background-color: #FAFBFD;
    selection-background-color: #E8F0FF;
    selection-color: #1242A8;
    outline: none;
}}
QTableView::item {{ padding: 2px 3px; }}
QHeaderView::section:horizontal {{
    background: #F7F9FC;
    color: #475569;
    border: none;
    border-bottom: 1px solid {BORDER};
    padding: 6px 6px;
    font-weight: 600;
}}
QHeaderView::section:vertical {{
    background: #F7F9FC;
    color: #94A3B8;
    border: none;
    border-right: 1px solid #EDF1F6;
    padding: 0 4px;
}}
QTableCornerButton::section {{ background: #F7F9FC; border: none; }}

QScrollBar:vertical {{ background: transparent; width: 8px; margin: 2px 1px 2px 0; }}
QScrollBar::handle:vertical {{ background: transparent; border-radius: 4px; min-height: 30px; }}
QScrollBar:horizontal {{ background: transparent; height: 8px; margin: 0 2px 1px 2px; }}
QScrollBar::handle:horizontal {{ background: transparent; border-radius: 4px; min-width: 30px; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ width: 0; }}

QStatusBar {{ background: {CARD}; border-top: 1px solid {BORDER}; color: {MUTED}; }}
QStatusBar::item {{ border: none; }}
QProgressBar {{ background: #EAF0F8; border: none; border-radius: 6px; height: 8px; }}
QProgressBar::chunk {{ background: {ACCENT}; border-radius: 6px; }}

QMenuBar {{ background: {CARD}; border: none; }}
QMenuBar::item {{ background: transparent; padding: 6px 12px; }}
QMenuBar::item:selected {{ background: #EAF0FF; border-radius: 6px; }}
QMenu {{ background: {CARD}; border: 1px solid {BORDER}; padding: 6px; }}
QMenu::item {{ padding: 6px 24px; border-radius: 6px; }}
QMenu::item:selected {{ background: #EAF0FF; color: #1F4FD8; }}
QMenu::separator {{ height: 1px; background: {BORDER}; margin: 4px 8px; }}

QScrollArea {{ border: none; background: transparent; }}
QScrollArea > QWidget > QWidget {{ background: transparent; }}
QStackedWidget, QSplitter {{ border: none; }}
QSplitter::handle {{ background: {BORDER}; }}
QToolTip {{ background: {CARD}; color: {TEXT}; border: 1px solid {BORDER}; padding: 4px 8px; }}
"""


def _clear_legacy_styles(root: QWidget):
    """清掉 Ui 文件里写死的按钮/表头/标签栏样式，交给全局主题接管。"""
    for w in root.findChildren(QWidget):
        ss = w.styleSheet()
        if ss and ('QPushButton' in ss or 'QTabBar' in ss or 'QTreeView' in ss
                   or 'QLineEdit' in ss or 'QTextEdit' in ss):
            w.setStyleSheet('')


def _mark_button_roles(root: QWidget):
    for btn in root.findChildren(QPushButton):
        name = btn.objectName().lower()
        kind = 'neutral'
        if 'submit' in name:
            kind = 'primary'
        elif 'clear' in name:
            kind = 'ghost'
        elif 'dialog' in name or 'preview' in name or 'print' in name:
            kind = 'soft'
        elif 'page' in name and not btn.text():
            kind = 'icon'
        elif 'activate' in name or 'myself' in name:
            kind = 'soft'
        btn.setProperty('kind', kind)
        btn.style().unpolish(btn)
        btn.style().polish(btn)


class _ColumnFitter(QObject):
    """按窗口宽度等比缩放所有列：放大时铺满不留白，缩小时整体收窄，
    保证任何宽度下都不出现横向滚动条、也不裁掉末列。"""

    MIN_WIDTH = 36

    def __init__(self, view: QTableView):
        super().__init__(view)
        self.view = view
        self.base = []
        self._hh = view.horizontalHeader()
        self._hh.setStretchLastSection(False)
        self._hh.setMinimumSectionSize(20)
        self._hh.sectionCountChanged.connect(lambda *_: QTimer.singleShot(0, self.capture))
        view.viewport().installEventFilter(self)
        self.capture()

    def capture(self):
        try:
            self._capture()
        except RuntimeError:
            return

    def _capture(self):
        hh = self._hh
        n = hh.count()
        if n == 0:
            return
        self.base = [hh.sectionSize(i) for i in range(n)]
        for i in range(n):
            if not self.view.isColumnHidden(i):
                # 列宽只由程序按窗口宽度统一缩放，禁止鼠标拖动单列
                hh.setSectionResizeMode(i, QHeaderView.ResizeMode.Fixed)
        QTimer.singleShot(0, self.apply)

    def apply(self):
        try:
            self._apply()
        except RuntimeError:
            # 窗口关闭后表格已销毁，延迟任务直接放弃
            return

    def _min_width(self, index):
        try:
            model = self._hh.model()
            text = str(model.headerData(index, Qt.Orientation.Horizontal,
                                        Qt.ItemDataRole.DisplayRole) or '')
        except Exception:
            text = ''
        header_font = QFont(self._hh.font())
        header_font.setWeight(QFont.Weight.DemiBold)
        header_fm = QFontMetrics(header_font)
        body_fm = QFontMetrics(self._hh.font())
        # 表头文字必须完整显示（QSS 里表头是半粗体，需按粗体宽度测量）
        need = header_fm.horizontalAdvance(text) + 14
        if '交易日' in text or '日期' in text or '时间' in text:
            need = max(need, body_fm.horizontalAdvance('2026-11-27') + 14)
        # 短内容也必须完整显示；过长的文本列仍允许省略，避免把整行挤爆
        try:
            content_need = 0
            too_long = False
            for row in range(min(20, model.rowCount())):
                value = str(model.index(row, index).data(Qt.ItemDataRole.DisplayRole) or '')
                width = body_fm.horizontalAdvance(value) + 8
                content_need = max(content_need, width)
                if width > 100:
                    too_long = True
            if not too_long:
                need = max(need, content_need)
        except Exception:
            pass
        try:
            visible = [i for i in range(self._hh.count())
                       if not self.view.isColumnHidden(i)]
            if visible and index == visible[-1]:
                # 最后一列右侧紧邻竖向滚动条，额外留 5px 呼吸位
                need += 5
        except Exception:
            pass
        return max(self.MIN_WIDTH, min(need, 180))

    def _apply(self):
        hh = self._hh
        n = hh.count()
        if n == 0 or len(self.base) != n:
            self.capture()
            return
        total = sum(self.base[i] for i in range(n)
                    if not self.view.isColumnHidden(i) and self.base[i] > 0)
        avail = self.view.viewport().width()
        if total <= 0 or avail <= 0:
            return
        factor = avail / total
        mins = [self._min_width(i) for i in range(n)]
        # 所有可见列按同一比例一起缩放，避免只把某一列拉宽
        widths = [max(mins[i], int(self.base[i] * factor)) for i in range(n)]
        visible = [i for i in range(n) if not self.view.isColumnHidden(i)]
        diff = avail - sum(widths[i] for i in visible)
        if diff > 0:
            # 取整误差逐像素补到各列，保证刚好铺满
            step = 0
            while diff > 0 and visible:
                widths[visible[step % len(visible)]] += 1
                diff -= 1
                step += 1
        elif diff < 0:
            # 缩小时若因最小宽度限制而超宽，从余量最大的列继续收
            over = -diff
            for i in sorted(visible, key=lambda k: widths[k] - mins[k], reverse=True):
                if over <= 0:
                    break
                take = min(over, widths[i] - mins[i])
                widths[i] -= take
                over -= take
        for i in range(n):
            if self.view.isColumnHidden(i) or self.base[i] <= 0:
                continue
            if hh.sectionSize(i) != widths[i]:
                hh.resizeSection(i, widths[i])

    def eventFilter(self, obj, event):
        try:
            if obj is self.view.viewport() and event.type() == QEvent.Type.Resize:
                QTimer.singleShot(0, self.apply)
        except RuntimeError:
            return False
        return False


def fit_table_columns(view: QTableView):
    """给业务表格安装等比列宽适配器（seting*Table 末尾调用）。"""
    hh = view.horizontalHeader()
    hh.setStretchLastSection(False)
    hh.setSectionsMovable(False)
    hh.setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
    model = hh.model()
    if model is not None:
        for col in range(model.columnCount()):
            model.setHeaderData(
                col, Qt.Orientation.Horizontal,
                Qt.AlignmentFlag.AlignCenter,
                Qt.ItemDataRole.TextAlignmentRole)
    fitter = getattr(view, '_column_fitter', None)
    if fitter is None:
        view._column_fitter = _ColumnFitter(view)
    else:
        fitter.capture()


def _tune_tables(root: QWidget):
    for view in root.findChildren(QTableView) + root.findChildren(QTreeView):
        view.setAlternatingRowColors(True)
        view.setWordWrap(False)
        hh = view.horizontalHeader() if isinstance(view, QTableView) else view.header()
        hh.setStretchLastSection(False)
        hh.setSectionsMovable(False)
        hh.setMinimumSectionSize(24)
        if isinstance(view, QTableView):
            hh.setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
            # 表头与业务数据统一居中，避免最后一列标题/内容各自偏移
            model = hh.model()
            if model is not None:
                for col in range(model.columnCount()):
                    model.setHeaderData(
                        col, Qt.Orientation.Horizontal,
                        Qt.AlignmentFlag.AlignCenter,
                        Qt.ItemDataRole.TextAlignmentRole)
        vh = view.verticalHeader() if isinstance(view, QTableView) else None
        if vh is not None:
            vh.setDefaultSectionSize(28)
            vh.setMinimumSectionSize(24)
        if isinstance(view, QTableView):
            view.setVerticalScrollMode(QTableView.ScrollMode.ScrollPerPixel)
            view.setHorizontalScrollMode(QTableView.ScrollMode.ScrollPerPixel)


class _ScrollbarHover(QObject):
    """滚动条平时透明，鼠标进入滚动条区域时才显示滑块。"""

    def __init__(self, bar):
        super().__init__(bar)
        self.bar = bar
        self.vertical = bar.orientation() == Qt.Orientation.Vertical
        bar.installEventFilter(self)

    def eventFilter(self, obj, event):
        try:
            if event.type() == QEvent.Type.Enter:
                if not self.bar.isEnabled() or self.bar.maximum() <= self.bar.minimum():
                    self.bar.setStyleSheet('')
                    return False
                if self.vertical:
                    self.bar.setStyleSheet(
                        'QScrollBar::handle:vertical{background:#B4C6DA;border-radius:4px;}'
                        'QScrollBar::handle:vertical:hover{background:#9FB2CC;}')
                else:
                    self.bar.setStyleSheet(
                        'QScrollBar::handle:horizontal{background:#B4C6DA;border-radius:4px;}'
                        'QScrollBar::handle:horizontal:hover{background:#9FB2CC;}')
            elif event.type() == QEvent.Type.Leave:
                self.bar.setStyleSheet('')
        except RuntimeError:
            return False
        return False


def _setup_scrollbars(root: QWidget):
    """所有滚动区都不显示滚动条，滚轮/键盘/拖拽仍可正常滚动。"""
    for area in root.findChildren(QAbstractScrollArea):
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # 兼容仍在运行旧逻辑的窗口：清掉悬停样式，避免残留可见滑块
        for bar in (area.verticalScrollBar(), area.horizontalScrollBar()):
            if getattr(bar, '_hover_filter', None) is not None:
                bar.removeEventFilter(bar._hover_filter)
                bar._hover_filter = None
            bar.setStyleSheet('')


def apply_theme(window: QWidget):
    """在 setupUi 之后调用一次即可。"""
    _clear_legacy_styles(window)
    _mark_button_roles(window)
    _tune_tables(window)
    _setup_scrollbars(window)
    window.setStyleSheet(QSS)
    window.setProperty('themed', True)
    # 日期下拉日历同步白卡片样式
    from .CalendarTheme import apply_calendar_theme
    apply_calendar_theme(window)


def prepare_application(app: QApplication):
    """进程级设置：统一控件风格与字体，开启高 DPI 下的清晰渲染。"""
    app.setStyle('Fusion')
    font = app.font()
    font.setFamily('Microsoft YaHei UI')
    font.setPointSizeF(9.8)
    app.setFont(font)
    # 标准按钮等 Qt 内置文案使用中文
    translations = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
    app._zh_translators = []
    for name in ('qtbase_zh_CN', 'qt_zh_CN'):
        tr = QTranslator(app)
        if tr.load(name, translations):
            app.installTranslator(tr)
            app._zh_translators.append(tr)
    # 日期下拉日历统一成白卡片样式
    from .CalendarTheme import install_calendar_theme
    install_calendar_theme(app)
