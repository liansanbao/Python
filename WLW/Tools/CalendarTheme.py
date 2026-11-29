# _*_ coding: utf-8 _*_
# @File : CalendarTheme.py
# @desc : 日期下拉日历的白卡片样式；日期控件创建后自动生效，无需逐页修改
from PyQt6.QtCore import QEvent, QObject, Qt, QTimer
from PyQt6.QtGui import QColor, QFont, QIcon, QTextCharFormat
from PyQt6.QtWidgets import (
    QApplication, QCalendarWidget, QDateEdit, QHeaderView, QTableView,
    QToolButton, QWidget,
)

CALENDAR_QSS = """
QCalendarWidget {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 12px;
    color: #1F2937;
    font-family: "Microsoft YaHei UI", "Segoe UI", "微软雅黑";
}
QCalendarWidget QWidget#qt_calendar_navigationbar {
    background: #F8FAFE;
    border: none;
    border-bottom: 1px solid #EEF1F7;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
}
QCalendarWidget QToolButton {
    background: transparent;
    border: none;
    border-radius: 6px;
    color: #1F2937;
    font-size: 10.5pt;
    font-weight: 600;
    padding: 2px 8px;
}
QCalendarWidget QToolButton:hover { background: #EAF1FF; color: #1F4FD8; }
QCalendarWidget QToolButton:pressed { background: #DCE8FF; }
QCalendarWidget QToolButton::menu-indicator { image: none; width: 0px; }
QCalendarWidget QSpinBox {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 6px;
    color: #1F2937;
    padding: 2px 6px;
}
QCalendarWidget QAbstractItemView:enabled {
    background: #FFFFFF;
    color: #334155;
    border: none;
    outline: 0px;
    selection-background-color: #2F6BFF;
    selection-color: #FFFFFF;
    gridline-color: #F1F4F9;
    font-size: 10pt;
}
QCalendarWidget QAbstractItemView:disabled { color: #C2CAD6; }
QCalendarWidget QMenu {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 8px;
    padding: 4px;
}
QCalendarWidget QMenu::item {
    padding: 7px 22px;
    border-radius: 6px;
    color: #334155;
}
QCalendarWidget QMenu::item:selected { background: #EAF1FF; color: #1F4FD8; }
"""


def polish_calendar(calendar: QCalendarWidget):
    """把 Qt 原生日历改成与主界面一致的白卡片。"""
    try:
        if calendar.property('wlwCalendarThemed'):
            return
        calendar.setProperty('wlwCalendarThemed', True)

        calendar.setStyleSheet(CALENDAR_QSS)
        calendar.setGridVisible(False)
        calendar.setMinimumSize(306, 292)

        header_format = QTextCharFormat()
        header_format.setForeground(QColor('#7A879C'))
        header_format.setBackground(QColor('#FFFFFF'))
        header_format.setFontWeight(QFont.Weight.DemiBold)
        header_format.setFontPointSize(9.5)
        calendar.setHeaderTextFormat(header_format)

        nav = calendar.findChild(QWidget, 'qt_calendar_navigationbar')
        if nav is not None:
            nav.setFixedHeight(42)

        for name, text in (('qt_calendar_prevmonth', '‹'),
                           ('qt_calendar_nextmonth', '›')):
            button = calendar.findChild(QToolButton, name)
            if button is not None:
                button.setIcon(QIcon())
                button.setText(text)
                button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
                button.setFixedSize(32, 30)
                button.setCursor(Qt.CursorShape.PointingHandCursor)

        for name in ('qt_calendar_monthbutton', 'qt_calendar_yearbutton'):
            button = calendar.findChild(QToolButton, name)
            if button is not None:
                button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
                button.setCursor(Qt.CursorShape.PointingHandCursor)

        table = calendar.findChild(QTableView, 'qt_calendar_calendarview')
        if table is not None:
            table.setShowGrid(False)
            table.setStyleSheet("""
                QTableView {
                    background: #FFFFFF;
                    border: none;
                    border-bottom-left-radius: 12px;
                    border-bottom-right-radius: 12px;
                }
                QTableView::item:selected {
                    background: #2F6BFF;
                    color: #FFFFFF;
                    border-radius: 6px;
                }
                QTableView::item:hover { background: #F0F5FF; }
            """)
            table.verticalHeader().setDefaultSectionSize(30)
            table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
            table.horizontalHeader().setDefaultSectionSize(40)
    except RuntimeError:
        pass


class _CalendarThemeFilter(QObject):
    def eventFilter(self, obj, event):
        if event.type() in (QEvent.Type.Show, QEvent.Type.Polish) and obj.isWidgetType():
            try:
                if isinstance(obj, QCalendarWidget):
                    calendar = obj
                elif obj.isWindow():
                    calendar = obj.findChild(QCalendarWidget)
                else:
                    calendar = None
                if calendar is not None and not calendar.property('wlwCalendarThemed'):
                    QTimer.singleShot(0, lambda c=calendar: polish_calendar(c))
            except RuntimeError:
                pass
        return False


def install_calendar_theme(app: QApplication):
    if getattr(app, '_wlw_calendar_filter', None) is not None:
        return
    app._wlw_calendar_filter = _CalendarThemeFilter(app)
    app.installEventFilter(app._wlw_calendar_filter)


def apply_calendar_theme(root: QWidget):
    """界面创建完成后调用：立即美化已有日历，并接管之后弹出的日历。"""
    app = QApplication.instance()
    if isinstance(app, QApplication):
        install_calendar_theme(app)
    for edit in root.findChildren(QDateEdit):
        try:
            if edit.calendarPopup():
                calendar = edit.calendarWidget()
                if calendar is not None:
                    polish_calendar(calendar)
        except RuntimeError:
            continue
    for calendar in root.findChildren(QCalendarWidget):
        polish_calendar(calendar)
